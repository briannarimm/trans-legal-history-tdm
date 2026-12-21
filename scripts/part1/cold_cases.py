"""cold_cases: count labels and markers in COLD Cases (steps P1-04, P1-06, P1-07).

COLD Cases is the Harvard Library Innovation Lab export of the CourtListener bulk data
(Hugging Face dataset harvard-lil/cold-cases, parquet files). It has the full text of the
opinions to about early 2024 and no request limit. Thus:

- court opinions to the last COLD date: full-text count with the label-map patterns (this file);
- court opinions after that date, and any case that COLD does not have: the CourtListener
  API (cl_api.py), which has request limits.

Run from the repo root, in a terminal, so that the Mac can sleep the screen:

    caffeinate -i python scripts/part1/cold_cases.py --workers 4

or from local-data-processing.ipynb section 5 (the notebook calls run()).

One parquet file = one task: download, scan, write the checkpoint files, delete the download.
The checkpoint files are in data/processed/part1/checkpoints/cold/:
<stem>.hits.csv, <stem>.contexts.csv, <stem>.totals.csv, <stem>.recent.csv, <stem>.done.
A file with a .done checkpoint is skipped, so a stopped run continues where it stopped.
Delete the checkpoint folder only to count again with a new label map or a new COLD revision
(and record that in the run log).

The dataset revision (commit hash) is saved in cold_revision.json at the first run. All files
come from that revision.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import part1_lib as P  # noqa: E402

HF_DATASET = "harvard-lil/cold-cases"
RECENT_FROM = "2022-01-01"   # cluster IDs from this date are saved, to remove API results that COLD has

META_COLS = ["id", "case_name", "case_name_short", "slug", "date_filed", "date_filed_is_approximate",
             "court_short_name", "court_full_name", "court_type", "court_jurisdiction",
             "precedential_status", "citation_count", "citations", "judges"]

JURIS = {  # COLD court_type codes (CourtListener jurisdiction codes) -> court group
    "F": "federal_appeals", "FD": "federal_trial", "FB": "federal_trial", "FBP": "federal_trial",
    "FS": "federal_special", "S": "state_high", "SA": "state_appeals", "ST": "state_trial",
    "SS": "state_special", "SAG": "state_special", "MA": "military", "MT": "military",
}
OP_GROUP = {
    "010combined": "lead", "015unamimous": "lead", "020lead": "lead", "025plurality": "lead",
    "080onthemerits": "lead", "030concurrence": "concurrence", "035concurrenceinpart": "concurrence",
    "040dissent": "dissent",
}

# First filter (RE2 syntax, for pyarrow). It must match every text that a label-map pattern can
# match: it is wider than the label map on purpose. The exact count is made by part1_lib.Counter.
# test_prefilter() checks it against the label map. Change it when the label map gets a new label.
PREFILTER = (
    r"transvest|trans-?s?exual|transgender|cisgender|detransition|impersonator|jorgensen|GLBT|LGBT"
    r"|sex[\s-]+(?:change|conversion|reassignment|based\s+rights)|changed\s+sex"
    r"|cross[\s-]*dress|non[\s-]*binary|bathroom\s+bill|preferred\s+pronoun"
    r"|gender[\s-]+(?:dysphoria|identit|expression|non[\s-]*conforming|affirming|ideology|critical)"
    r"|biological\s+(?:sex|male|female)"
    r"|trans\s+(?:wom[ae]n|m[ae]n|people|person|individual|folk|youth|kid|student|athlete)"
)


def court_group(full_name, court_type) -> str:
    if (full_name or "").strip().lower() == "supreme court of the united states":
        return "scotus"
    return JURIS.get(court_type or "", "other")


def year_of(d):
    m = re.match(r"(\d{4})", str(d or ""))
    return int(m.group(1)) if m else None


def press_regex(pub_csv: Path):
    """Newspaper names from docs/publication-sources.csv (for opinions that name a newspaper)."""
    if not Path(pub_csv).exists():
        return None
    names = set()
    with open(pub_csv, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            for k in ("planned_title", "publication_title"):
                n = re.sub(r"\s*\(.*?\)\s*", " ", r.get(k) or "").strip()
                if len(n.split()) >= 2:
                    names.add(re.escape(n))
    return re.compile(r"\b(?:" + "|".join(sorted(names, key=len, reverse=True)) + r")\b") if names else None


def test_prefilter(counter=None) -> list[str]:
    """Each label-map pattern must be inside the first filter. Returns the labels that are not."""
    c = counter or P.Counter(P.paths()["label_map"], P.paths()["markers"])
    rx = re.compile(PREFILTER, re.I)
    samples = {
        "sex_change": ["sex change", "sex-change", "changed sex", "sex conversion"],
        "impersonator": ["female impersonator", "male impersonators"],
        "cross_dress": ["cross-dresser", "crossdressing", "cross dress"],
        "transvestite": ["transvestite", "transvestism"], "jorgensen": ["Christine Jorgensen"],
        "transsexual": ["transsexual", "transsexualism"], "transexual": ["transexual"],
        "sex_reassignment": ["sex reassignment", "sex-reassignment"],
        "gender_dysphoria": ["gender dysphoria"], "gid": ["gender identity disorder"],
        "transgender": ["transgender"], "transgendered": ["transgendered"],
        "transgenderism": ["transgenderism"], "gender_identity": ["gender identity", "gender identities"],
        "gender_expression": ["gender expression"], "umbrella": ["GLBT", "LGBTQ"],
        "trans_noun": ["trans woman", "trans men"],
        "trans_people": ["trans people", "trans person", "trans individuals", "trans folks", "trans youth",
                         "trans kids", "trans students", "trans athletes"],
        "cisgender": ["cisgender"], "nonbinary": ["nonbinary", "non-binary", "non binary"],
        "gender_nonconforming": ["gender nonconforming", "gender-non-conforming", "gender non conforming"],
        "bathroom_bill": ["bathroom bill"], "preferred_pronouns": ["preferred pronouns"],
        "gender_affirming_care": ["gender-affirming care", "gender affirming surgery"],
        "biological_sex": ["biological sex", "biological males", "biological female"],
        "gender_ideology": ["gender ideology"], "detransition": ["detransitioned"],
        "sex_based_rights": ["sex-based rights", "sex based rights"],
        "gender_critical": ["gender critical", "gender-critical"],
    }
    bad = []
    for r in c.labels:
        ex = samples.get(r["label_id"])
        if not ex:
            bad.append(r["label_id"] + " (no sample text: add one to test_prefilter)")
            continue
        for s in ex:
            if not r["re"].search(s):
                bad.append(f"{r['label_id']} (sample '{s}' does not match the label map)")
            elif not rx.search(s) or not rx.search(s.replace(" ", "\n")):
                bad.append(f"{r['label_id']} ('{s}' is not in the first filter)")
    return bad


# ---------------------------------------------------------------- Hugging Face


def revision_and_files(out_dir: Path):
    """The pinned dataset revision and its parquet files. The first run saves them."""
    f = Path(out_dir) / "cold_revision.json"
    if f.exists():
        d = json.loads(f.read_text())
        return d["revision"], d["files"]
    from huggingface_hub import HfApi
    api = HfApi()
    rev = api.dataset_info(HF_DATASET).sha
    files = sorted(x for x in api.list_repo_files(HF_DATASET, repo_type="dataset", revision=rev)
                   if x.endswith(".parquet"))
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps({"dataset": HF_DATASET, "revision": rev, "files": files,
                             "listed": time.strftime("%Y-%m-%d %H:%M")}, indent=1))
    return rev, files


def _download(fname: str, rev: str, dl_dir: Path) -> Path:
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(HF_DATASET, fname, repo_type="dataset", revision=rev, local_dir=str(dl_dir)))


# ---------------------------------------------------------------- scan

_C = None
_PRESS = None


def _init(label_map, markers, pub_csv):
    global _C, _PRESS
    _C = P.Counter(label_map, markers)
    _PRESS = press_regex(Path(pub_csv))


def stem_of(fname: str) -> str:
    return Path(fname).name.replace(".parquet", "")


def scan_parquet(path: Path, out_dir: Path, source_name: str, revision: str = "", text_dir: Path | None = None) -> dict:
    """Scan one parquet file and write its checkpoint files. Returns the log row."""
    import pyarrow.compute as pc
    import pyarrow.parquet as pq

    t0 = time.time()
    stem = stem_of(source_name)
    pf = pq.ParquetFile(path)
    names = pf.schema_arrow.names
    cols = [c for c in META_COLS + ["opinions"] if c in names]
    totals = defaultdict(lambda: [0, 0])
    months = defaultdict(int)
    hits, ctx, recent = [], [], []
    n_rows = n_cand = 0
    for batch in pf.iter_batches(batch_size=2000, columns=cols):
        n_rows += batch.num_rows
        ops = batch.column("opinions")
        n_ops = pc.fill_null(pc.list_value_length(ops), 0).to_pylist()
        ids = batch.column("id").to_pylist()
        dates = [str(d) if d is not None else "" for d in batch.column("date_filed").to_pylist()]
        ctype = batch.column("court_type").to_pylist() if "court_type" in cols else [""] * batch.num_rows
        cfull = batch.column("court_full_name").to_pylist() if "court_full_name" in cols else [""] * batch.num_rows
        stat = batch.column("precedential_status").to_pylist() if "precedential_status" in cols else [""] * batch.num_rows
        for i in range(batch.num_rows):
            t = totals[(year_of(dates[i]), court_group(cfull[i], ctype[i]), stat[i] or "")]
            t[0] += 1
            t[1] += n_ops[i]
            months[dates[i][:7]] += 1
            if dates[i] >= RECENT_FROM:
                recent.append({"cluster_id": ids[i], "date_filed": dates[i]})
        # first filter, vectorized: rows where any opinion text matches
        flat = pc.list_flatten(ops)
        if len(flat) == 0:
            continue
        hit = pc.fill_null(pc.match_substring_regex(pc.struct_field(flat, "opinion_text"), PREFILTER, ignore_case=True), False)
        idx = pc.unique(pc.filter(pc.list_parent_indices(ops), hit))
        if len(idx) == 0:
            continue
        n_cand += len(idx)
        for row in batch.take(idx).to_pylist():
            date = str(row.get("date_filed") or "")
            yr = year_of(date)
            cg = court_group(row.get("court_full_name"), row.get("court_type"))
            url = f"https://www.courtlistener.com/opinion/{row['id']}/{row.get('slug') or 'opinion'}/"
            cites = row.get("citations")
            if isinstance(cites, (list, tuple)):
                cites = "; ".join(str(x) for x in cites)
            kept_text = []
            for k, op in enumerate(row.get("opinions") or []):
                raw = op.get("opinion_text") or ""
                if not raw:
                    continue
                res = _C.count(raw)
                if not res["any"]:
                    continue
                oid = op.get("opinion_id")
                if oid is None:                      # no opinion ID in COLD: a stable ID from the decision
                    oid = f"c{row['id']}_{k}"
                rec = {"opinion_id": oid, "cluster_id": row["id"],
                       "case_name": row.get("case_name") or row.get("case_name_short") or "",
                       "date_filed": date, "year": yr, "court_id": "",
                       "court_short_name": row.get("court_short_name") or "", "court_group": cg,
                       "precedential_status": row.get("precedential_status") or "",
                       "op_type": op.get("type") or "", "op_group": OP_GROUP.get(op.get("type") or "", "other"),
                       "author_id": op.get("author_id"),
                       "judge": op.get("author_str") or row.get("judges") or "",
                       "citation": cites or "", "cite_count": row.get("citation_count", ""), "scdb_id": "",
                       "url": url, "source": "cold", "op_index": k,
                       "date_approx": row.get("date_filed_is_approximate", ""), "per_curiam": op.get("per_curiam", "")}
                rec.update(_C.flat(res))
                rec["X_press"] = len(_PRESS.findall(P.clean_text(raw))) if _PRESS else 0
                hits.append(rec)
                kept_text.append({"opinion_id": op.get("opinion_id"), "type": op.get("type"),
                                  "author_str": op.get("author_str"), "text": raw})
                for lab, passages in _C.contexts(raw).items():
                    for p_ in passages:
                        ctx.append({"opinion_id": oid, "cluster_id": row["id"], "year": yr,
                                    "court_group": cg, "label_id": lab,
                                    "context": re.sub(r"\s+", " ", p_).strip(), "url": url})
            if kept_text and cg == "scotus" and text_dir is not None:
                # Supreme Court decisions with a label: keep all opinion texts (public domain) for section 13
                allops = [{"opinion_id": o.get("opinion_id"), "type": o.get("type"), "author_str": o.get("author_str"),
                           "text": o.get("opinion_text") or ""} for o in (row.get("opinions") or [])]
                Path(text_dir).mkdir(parents=True, exist_ok=True)
                (Path(text_dir) / f"{row['id']}.json").write_text(json.dumps(
                    {"cluster_id": row["id"], "case_name": row.get("case_name"), "date_filed": date,
                     "source": "cold", "cold_revision": revision, "opinions": allops}))
    _write(out_dir / f"{stem}.hits.csv", hits)
    _write(out_dir / f"{stem}.contexts.csv", ctx)
    _write(out_dir / f"{stem}.recent.csv", recent)
    _write(out_dir / f"{stem}.totals.csv",
           [{"year": k[0], "court_group": k[1], "precedential_status": k[2], "total_docs": v[0],
             "total_opinions": v[1]} for k, v in totals.items()])
    _write(out_dir / f"{stem}.months.csv", [{"month": k, "total_docs": v} for k, v in months.items()])
    log = {"file": source_name, "rows": n_rows, "candidates": n_cand, "kept": len(hits),
           "seconds": round(time.time() - t0, 1), "revision": revision,
           "done": time.strftime("%Y-%m-%d %H:%M")}
    (out_dir / f"{stem}.done").write_text(json.dumps(log))
    return log


def _task(args):
    fname, rev, out_dir, dl_dir, text_dir, keep = args
    out_dir, dl_dir = Path(out_dir), Path(dl_dir)
    done = out_dir / f"{stem_of(fname)}.done"
    if done.exists():
        return {"file": fname, "skipped": True}
    try:
        local = _download(fname, rev, dl_dir)
        log = scan_parquet(local, out_dir, fname, rev, Path(text_dir))
        if not keep:
            local.unlink(missing_ok=True)
        return log
    except Exception as e:  # one bad file must not stop the other files
        return {"file": fname, "error": f"{type(e).__name__}: {e}"}


def _write(path, rows):
    if not rows:
        Path(path).write_text("")
        return
    keys = list(rows[0].keys())
    for r in rows[1:]:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def run(workers: int = 4, limit_files: int | None = None, keep_files: bool = False, root: Path | None = None):
    """Download and scan the COLD files. Safe to stop and to run again."""
    root = root or P.find_repo_root(HERE)
    os.environ.setdefault("PART1_ROOT", str(root))
    paths = P.paths()
    out_dir = paths["checkpoints"] / "cold"
    out_dir.mkdir(parents=True, exist_ok=True)
    dl_dir = paths["raw"] / "courtlistener" / "cold-cases"
    text_dir = paths["raw"] / "courtlistener" / "cold-texts"
    bad = test_prefilter()
    if bad:
        raise SystemExit("The first filter does not cover the label map: " + "; ".join(bad))
    rev, files = revision_and_files(out_dir)
    todo = files[:limit_files] if limit_files else files
    print(f"COLD revision {rev[:10]}: {len(todo)} of {len(files)} files, {workers} workers, checkpoints in {out_dir}")
    init = (str(paths["label_map"]), str(paths["markers"]), str(root / "docs" / "publication-sources.csv"))
    tasks = [(f, rev, str(out_dir), str(dl_dir), str(text_dir), keep_files) for f in todo]
    t0 = time.time()
    logs = []
    with Pool(workers, initializer=_init, initargs=init) as pool:
        for k, log in enumerate(pool.imap_unordered(_task, tasks), 1):
            logs.append(log)
            el = (time.time() - t0) / 60
            if log.get("skipped"):
                msg = "done before"
            elif log.get("error"):
                msg = "ERROR " + log["error"]
            else:
                msg = f"{log['rows']:,} decisions, {log['candidates']:,} candidates, {log['kept']:,} opinions with a label"
            print(f"[{k}/{len(todo)}] {stem_of(log['file'])[:16]}: {msg} ({el:.1f} min)", flush=True)
    errs = [x for x in logs if x.get("error")]
    if errs:
        print(len(errs), "files had an error. Run again: only these files are scanned again.")
    return out_dir


def status(root: Path | None = None) -> dict:
    paths = P.paths()
    out_dir = paths["checkpoints"] / "cold"
    f = out_dir / "cold_revision.json"
    if not f.exists():
        return {"revision": None, "files": 0, "done": 0}
    d = json.loads(f.read_text())
    done = [json.loads(x.read_text()) for x in sorted(out_dir.glob("*.done"))]
    return {"revision": d["revision"], "files": len(d["files"]), "done": len(done),
            "decisions": sum(x["rows"] for x in done), "opinions_with_label": sum(x["kept"] for x in done)}


def combine(out_dir: Path | None = None, processed: Path | None = None) -> dict:
    """Join the checkpoint files into cold_hits.csv, cold_contexts.csv, cold_totals.csv, cold_months.csv
    and cold_recent_ids.csv. Returns a summary with the last full month of COLD."""
    import pandas as pd

    paths = P.paths()
    out_dir = Path(out_dir or paths["checkpoints"] / "cold")
    processed = Path(processed or paths["processed"])
    summary = status()
    for kind, name in (("hits", "cold_hits.csv"), ("contexts", "cold_contexts.csv"), ("totals", "cold_totals.csv"),
                       ("months", "cold_months.csv"), ("recent", "cold_recent_ids.csv")):
        parts = [pd.read_csv(f, low_memory=False) for f in sorted(out_dir.glob(f"*.{kind}.csv")) if f.stat().st_size]
        df = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
        if kind == "totals" and len(df):
            df = df.groupby(["year", "court_group", "precedential_status"], dropna=False,
                            as_index=False)[["total_docs", "total_opinions"]].sum()
        if kind == "months" and len(df):
            df = df.groupby("month", as_index=False).total_docs.sum().sort_values("month")
            summary["last_full_month"] = last_full_month(df)
        if kind == "hits" and len(df):
            df = df.sort_values(["date_filed", "cluster_id", "op_index"])
        df.to_csv(processed / name, index=False)
        summary[name] = len(df)
    return summary


def last_full_month(months) -> str:
    """The last month of COLD that looks complete: its decision count is 50% or more of the median
    of the 24 months before it. Months with a bad date (after today) are ignored."""
    m = months[(months.month.astype(str).str.match(r"^\d{4}-\d{2}$")) & (months.month <= time.strftime("%Y-%m"))]
    m = m.sort_values("month").reset_index(drop=True)
    for i in range(len(m) - 1, 23, -1):
        med = m.total_docs.iloc[i - 24:i].median()
        if med > 0 and m.total_docs.iloc[i] >= 0.5 * med:
            return str(m.month.iloc[i])
    return str(m.month.iloc[-1]) if len(m) else ""


def merge_sources(processed: Path | None = None, api_from: str = "") -> dict:
    """cl_hits.csv and cl_contexts.csv = COLD rows + API rows.
    An API row stays only if its decision was filed on or after api_from and COLD does not have the decision."""
    import pandas as pd

    processed = Path(processed or P.paths()["processed"])

    def rd(name):
        f = processed / name
        return pd.read_csv(f, low_memory=False) if f.exists() and f.stat().st_size > 1 else pd.DataFrame()

    cold, api, recent = rd("cold_hits.csv"), rd("api_hits.csv"), rd("cold_recent_ids.csv")
    n_api_all = len(api)
    if len(api):
        api["source"] = "api"
        in_cold = set(recent.cluster_id) if len(recent) else set()
        if len(cold):
            in_cold |= set(cold.cluster_id)
        api = api[(api.date_filed.astype(str) >= api_from) & ~api.cluster_id.isin(in_cold)]
    hits = pd.concat([cold, api], ignore_index=True)
    for c in [c for c in hits.columns if c.startswith(("L_", "M_", "X_"))]:
        hits[c] = hits[c].fillna(0).astype(int)
    hits.to_csv(processed / "cl_hits.csv", index=False)
    cc, ac = rd("cold_contexts.csv"), rd("api_contexts.csv")
    if len(ac):
        ac = ac[ac.cluster_id.isin(set(api.cluster_id))] if len(api) else ac.iloc[0:0]
    if len(cc):
        cc["source"] = "cold"
    if len(ac):
        ac["source"] = "api"
    pd.concat([cc, ac], ignore_index=True).to_csv(processed / "cl_contexts.csv", index=False)
    return {"cold_rows": len(cold), "api_rows_all": n_api_all, "api_rows_kept": len(api), "cl_hits": len(hits)}


# ---------------------------------------------------------------- single decisions


def fetch_clusters(ids, text_dir: Path | None = None, verbose=True) -> dict:
    """Opinion texts of single decisions from COLD (for the Supreme Court case list).
    Reads the 'id' column of each row group first, and the full rows only for a row group that has
    a wanted decision. Saves <cluster_id>.json in cold-texts/. Returns {cluster_id: path} for the found IDs."""
    import pyarrow.parquet as pq
    from huggingface_hub import HfFileSystem

    paths = P.paths()
    text_dir = Path(text_dir or paths["raw"] / "courtlistener" / "cold-texts")
    text_dir.mkdir(parents=True, exist_ok=True)
    found = {int(i): text_dir / f"{int(i)}.json" for i in ids if (text_dir / f"{int(i)}.json").exists()}
    want = {int(i) for i in ids} - set(found)
    if not want:
        return found
    rev, files = revision_and_files(paths["checkpoints"] / "cold")
    fs = HfFileSystem()
    for fname in files:
        if not want:
            break
        with fs.open(f"datasets/{HF_DATASET}@{rev}/{fname}", "rb", block_size=2 ** 20) as fh:
            pf = pq.ParquetFile(fh)
            cols = [c for c in ["id", "case_name", "date_filed", "opinions"] if c in pf.schema_arrow.names]
            for rg in range(pf.num_row_groups):
                hit = want.intersection(int(x) for x in pf.read_row_group(rg, columns=["id"]).column("id").to_pylist())
                if not hit:
                    continue
                for rec in pf.read_row_group(rg, columns=cols).to_pylist():
                    if int(rec["id"]) in hit:
                        ops = [{"opinion_id": o.get("opinion_id"), "type": o.get("type"),
                                "author_str": o.get("author_str"), "text": o.get("opinion_text") or ""}
                               for o in (rec.get("opinions") or [])]
                        p = text_dir / f"{int(rec['id'])}.json"
                        p.write_text(json.dumps({"cluster_id": int(rec["id"]), "case_name": rec.get("case_name"),
                                                 "date_filed": str(rec.get("date_filed")), "source": "cold",
                                                 "cold_revision": rev, "opinions": ops}))
                        found[int(rec["id"])] = p
                        want.discard(int(rec["id"]))
        if verbose:
            print(stem_of(fname)[:16], "| still to find:", len(want), flush=True)
    return found


def cluster_text(cluster_id, text_dir: Path | None = None):
    """Joined opinion text of one decision from cold-texts/, or None."""
    text_dir = Path(text_dir or P.paths()["raw"] / "courtlistener" / "cold-texts")
    p = text_dir / f"{int(cluster_id)}.json"
    if not p.exists():
        return None
    d = json.loads(p.read_text())
    text = "\n\n".join(o["text"] for o in d["opinions"] if o.get("text"))
    return text or None


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit-files", type=int, default=None, help="test on the first N files")
    ap.add_argument("--keep-files", action="store_true", help="do not delete each parquet file after its scan")
    a = ap.parse_args()
    run(a.workers, a.limit_files, a.keep_files)
    print(combine())
