"""cl_api: court opinions that COLD Cases does not have, through the CourtListener REST API (v4).
Steps P1-01 to P1-07.

Division of work (protocol 4.1, version 1.1):

- COLD Cases (cold_cases.py) gives the full text of the opinions to about early 2024, with no
  request limit. Those opinions are counted with the label-map patterns.
- This file gets the remainder from the CourtListener API: opinions filed after the last COLD
  date (search queries with a filed_after date), single decisions that COLD does not have,
  and the totals for the years after COLD.

The API has request limits for each account (free account on 20 Dec 2026: 5 each minute,
50 each hour, 125 each day; a membership gives more). A full-text download of every new
opinion is not possible inside those limits. Thus the API part uses the search index:

- one search query for each label and each marker (docs/part1/courtlistener-queries.csv);
- each result page gives the opinions that match, with date, court, status, opinion type,
  author ID and a snippet;
- a document counts once for each label (the count unit of the protocol);
- full text is fetched only for small samples (the search check, the Supreme Court case list).

Every response is saved in data/raw/courtlistener/api-cache/ and is never fetched two times.
A run stops when the hour or day limit is reached and continues on the next run.

Token: put it in the environment variable COURTLISTENER_TOKEN, or in the file
~/.courtlistener_token (one line). Never put the token in the repo.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlencode

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import part1_lib as P  # noqa: E402

API = "https://www.courtlistener.com/api/rest/v4"
LIMITS = {"minute": (60, 5), "hour": (3600, 50), "day": (86400, 125)}  # window seconds, requests

JURIS = {  # CourtListener court jurisdiction codes -> court group
    "F": "federal_appeals", "FD": "federal_trial", "FB": "federal_trial", "FBP": "federal_trial",
    "FS": "federal_special", "S": "state_high", "SA": "state_appeals", "ST": "state_trial",
    "SS": "state_special", "SAG": "state_special", "MA": "military", "MT": "military",
}
OP_GROUP = {  # opinion type (search API words and database codes) -> group
    "combined-opinion": "lead", "unanimous-opinion": "lead", "lead-opinion": "lead",
    "plurality-opinion": "lead", "on-the-merits": "lead", "concurrence-opinion": "concurrence",
    "in-part-opinion": "concurrence", "dissent": "dissent",
    "010combined": "lead", "015unamimous": "lead", "020lead": "lead", "025plurality": "lead",
    "080onthemerits": "lead", "030concurrence": "concurrence", "035concurrenceinpart": "concurrence",
    "040dissent": "dissent",
}


class BudgetStop(Exception):
    """The hour or day limit is reached. Run again at the time in the message."""


def token() -> str:
    t = os.environ.get("COURTLISTENER_TOKEN", "").strip()
    f = Path.home() / ".courtlistener_token"
    if not t and f.exists():
        t = f.read_text().strip()
    if not t:
        raise SystemExit("No CourtListener token. Set COURTLISTENER_TOKEN or make ~/.courtlistener_token.")
    return t


class Client:
    def __init__(self, cache_dir, limits=None, session=None, clock=time.time, sleep=time.sleep, tok=None):
        self.cache = Path(cache_dir)
        self.cache.mkdir(parents=True, exist_ok=True)
        self.limits = dict(limits or LIMITS)
        self.log_path = self.cache / "_request_log.json"
        self.log = json.loads(self.log_path.read_text()) if self.log_path.exists() else []
        self.clock, self.sleep = clock, sleep
        if session is None:
            import requests
            session = requests.Session()
            session.headers["Authorization"] = f"Token {tok or token()}"
        self.session = session

    # ---- budget
    def used(self, window):
        now = self.clock()
        return [t for t in self.log if now - t < window]

    def budget(self) -> dict:
        return {k: {"used": len(self.used(w)), "limit": n} for k, (w, n) in self.limits.items()}

    def _reserve(self):
        for name in ("day", "hour"):
            w, n = self.limits[name]
            u = self.used(w)
            if len(u) >= n:
                at = time.strftime("%Y-%m-%d %H:%M", time.localtime(min(u) + w + 5))
                raise BudgetStop(f"{name} limit reached ({n}). Run again after {at}.")
        w, n = self.limits["minute"]
        u = self.used(w)
        if len(u) >= n:
            self.sleep(max(0.0, min(u) + w + 1 - self.clock()))

    # ---- requests with a cache
    def _key(self, url):
        return self.cache / (hashlib.sha1(url.encode()).hexdigest() + ".json")

    def get(self, url, params=None, use_cache=True) -> dict:
        if params:
            url = url + ("&" if "?" in url else "?") + urlencode(params)
        f = self._key(url)
        if use_cache and f.exists():
            return json.loads(f.read_text())["body"]
        self._reserve()
        r = self.session.get(url, timeout=120)
        self.log.append(self.clock())
        self.log = [t for t in self.log if self.clock() - t < 86400]
        self.log_path.write_text(json.dumps(self.log))
        if r.status_code == 429:
            raise BudgetStop(f"The server answered 429 (limit). Retry-After: {r.headers.get('Retry-After', '?')} s.")
        r.raise_for_status()
        body = r.json()
        f.write_text(json.dumps({"url": url, "fetched": time.strftime("%Y-%m-%dT%H:%M:%S"), "body": body}))
        return body

    # ---- search
    def search_pages(self, qid: str, q: str, extra=None, max_pages=None, tag: str = ""):
        """Yield each result page of one query. Follows `next` until the end. Safe to run again.
        tag names a second harvest of the same query with other filters (for example "@2023-03-01")."""
        params = {"q": q, "type": "o", "order_by": "dateFiled asc", "highlight": "on"}
        params.update(extra or {})
        state_f = self.cache / f"_state_{qid}{tag}.json"
        state = json.loads(state_f.read_text()) if state_f.exists() else {"urls": [], "done": False, "q": q}
        if state.get("q") != q:
            raise SystemExit(f"Query {qid} changed after the harvest started. Use a new query ID or delete {state_f}.")
        for u in state["urls"]:
            yield self.get(u)
        if state["done"]:
            return
        url = state.get("next") or (f"{API}/search/?" + urlencode(params))
        n = len(state["urls"])
        while url and (max_pages is None or n < max_pages):
            body = self.get(url)
            state["urls"].append(url)
            url = body.get("next")
            state["next"], state["count"] = url, body.get("count")
            state["done"] = not url
            state_f.write_text(json.dumps(state))
            n += 1
            yield body

    def count(self, q: str, extra=None) -> int:
        params = {"q": q, "type": "o"}
        params.update(extra or {})
        return int(self.get(f"{API}/search/", params)["count"])

    def opinion_text(self, opinion_id) -> dict:
        """Full text of one opinion (1 request). Use for samples only."""
        b = self.get(f"{API}/opinions/{opinion_id}/")
        for k in ("html_with_citations", "plain_text", "html", "html_lawbox", "html_columbia", "xml_harvard"):
            if b.get(k):
                return {"opinion_id": opinion_id, "text": P.clean_text(b[k]), "text_field": k,
                        "type": b.get("type", ""), "author_id": b.get("author_id")}
        return {"opinion_id": opinion_id, "text": "", "text_field": "", "type": b.get("type", ""),
                "author_id": b.get("author_id")}

    def cluster(self, cluster_id) -> dict:
        return self.get(f"{API}/clusters/{cluster_id}/")


# ---------------------------------------------------------------- queries


def load_queries(path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
    return [r for r in rows if r["query"].strip()]


def tag_of(filed_after: str = "") -> str:
    return f"@{filed_after}" if filed_after else ""


def harvest(client: Client, queries: list[dict], only=None, status_published_only=False, verbose=True,
            filed_after: str = "") -> dict:
    """Run the queries in order until all are complete or the budget stops the run.
    filed_after (YYYY-MM-DD) limits the harvest to the opinions that COLD Cases does not have."""
    extra = {"stat_Published": "on"} if status_published_only else {}
    if filed_after:
        extra["filed_after"] = filed_after
    tag = tag_of(filed_after)
    summary = {}
    try:
        for r in queries:
            if only and r["item"] not in only:
                continue
            pages = hits = 0
            for body in client.search_pages(r["qid"], r["query"], extra, tag=tag):
                pages += 1
                hits += len(body.get("results", []))
            summary[r["qid"]] = {"pages": pages, "hits": hits, "done": True}
            if verbose:
                print(f"{r['qid']:32s} complete: {hits:6,} results, {pages} pages", flush=True)
    except BudgetStop as e:
        print("STOP:", e, "| budget:", client.budget())
        summary["_stopped"] = str(e)
    return summary


def status(client: Client, queries: list[dict], filed_after: str = "") -> list[dict]:
    out = []
    for r in queries:
        f = client.cache / f"_state_{r['qid']}{tag_of(filed_after)}.json"
        s = json.loads(f.read_text()) if f.exists() else {}
        out.append({"qid": r["qid"], "kind": r["kind"], "pages": len(s.get("urls", [])),
                    "count": s.get("count"), "done": bool(s.get("done"))})
    return out


def load_courts(courts_csv) -> dict:
    """court_id -> court group, from the CourtListener bulk courts file (small; not an API request)."""
    import bz2
    op = bz2.open if str(courts_csv).endswith(".bz2") else open
    out = {}
    with op(courts_csv, "rt", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            out[r["id"]] = "scotus" if r["id"] == "scotus" else JURIS.get(r.get("jurisdiction", ""), "other")
    return out


def build_hits(client: Client, queries: list[dict], court_group: dict, filed_after: str = ""):
    """From the saved pages: one row for each opinion that matched 1 or more queries. Returns (rows, columns).
    filed_after selects the harvest with that date filter ("" = the harvest of all years)."""
    ops = {}
    cols = []
    for r in queries:
        col = {"label": "L_", "marker": "M_", "other": "X_"}[r["kind"]] + r["item"]
        if col not in cols:
            cols.append(col)
        f = client.cache / f"_state_{r['qid']}{tag_of(filed_after)}.json"
        if not f.exists():
            continue
        for u in json.loads(f.read_text())["urls"]:
            for c in client.get(u).get("results", []):
                matched = c.get("opinions") or [{"id": None, "type": "", "author_id": None, "snippet": ""}]
                for o in matched:
                    key = (c["cluster_id"], o.get("id"))
                    d = ops.setdefault(key, {
                        "opinion_id": o.get("id"), "cluster_id": c["cluster_id"],
                        "case_name": c.get("caseName", ""), "date_filed": c.get("dateFiled", ""),
                        "year": int(c["dateFiled"][:4]) if c.get("dateFiled") else None,
                        "court_id": c.get("court_id", ""), "court_short_name": c.get("court_citation_string", ""),
                        "court_group": court_group.get(c.get("court_id", ""), "other"),
                        "precedential_status": c.get("status", ""), "op_type": o.get("type", ""),
                        "op_group": OP_GROUP.get(o.get("type", ""), "other"), "author_id": o.get("author_id"),
                        "judge": c.get("judge", ""), "citation": "; ".join(c.get("citation") or []),
                        "cite_count": c.get("citeCount", ""), "scdb_id": c.get("scdb_id", ""),
                        "url": "https://www.courtlistener.com" + (c.get("absolute_url") or ""), "_snip": {}})
                    d[col] = 1
                    if r["kind"] == "label" and o.get("snippet"):
                        d["_snip"].setdefault(r["item"], re.sub(r"\s+", " ", P.clean_text(o["snippet"])).strip())
    rows = []
    for d in ops.values():
        for c in cols:
            d.setdefault(c, 0)
        rows.append(d)
    rows.sort(key=lambda d: (d["date_filed"] or "", d["cluster_id"], d["opinion_id"] or 0))
    return rows, cols


def write_hits(rows, cols, processed: Path, prefix: str = "api"):
    """Write <prefix>_hits.csv and <prefix>_contexts.csv. cold_cases.merge_sources() makes cl_hits.csv."""
    meta = [k for k in rows[0] if k != "_snip" and k not in cols] if rows else []
    with open(processed / f"{prefix}_hits.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=meta + cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    with open(processed / f"{prefix}_contexts.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["opinion_id", "cluster_id", "year", "court_group", "label_id", "context", "url"])
        for d in rows:
            for lab, s in d["_snip"].items():
                w.writerow([d["opinion_id"], d["cluster_id"], d["year"], d["court_group"], lab, s, d["url"]])
    return len(rows)


COURT_SETS = {  # for the totals (denominators of the rate check)
    "scotus": "scotus",
    "federal_appeals": "ca1 ca2 ca3 ca4 ca5 ca6 ca7 ca8 ca9 ca10 ca11 cadc cafc",
    "all_courts": "",
}


def totals(client: Client, years, sets=None, published_only=True) -> list[dict]:
    """Published opinions (clusters) for each year and court set: 1 request each. Stops at the budget."""
    out = []
    try:
        for name, courts in (sets or COURT_SETS).items():
            for y in years:
                extra = {"filed_after": f"{y}-01-01", "filed_before": f"{y}-12-31"}
                if courts:
                    extra["court"] = courts
                if published_only:
                    extra["stat_Published"] = "on"
                out.append({"year": y, "court_set": name, "total_docs": client.count("*", extra), "source": "api"})
    except BudgetStop as e:
        print("STOP:", e)
    return out


if __name__ == "__main__":
    paths = P.paths()
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--filed-after", default="", help="YYYY-MM-DD: only opinions filed after this date (API_FROM of the notebook)")
    a = ap.parse_args()
    cl = Client(paths["raw"] / "courtlistener" / "api-cache")
    qs = load_queries(paths["docs"] / "courtlistener-queries.csv")
    harvest(cl, qs, filed_after=a.filed_after)
    for s in status(cl, qs, a.filed_after):
        print(s)
