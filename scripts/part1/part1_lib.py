"""part1_lib: shared code for Part 1 (law of the label).

One file for TDM Studio and for the local machine. Standard library only, so it
runs in the offline Workbench. Copy this file, label-map.csv and
marker-dictionary.csv to the same folder in the Workbench.

Main functions
- detect_env(), paths(): where the notebook runs and where the folders are.
- load_label_map(), load_markers(): read the frozen word lists.
- clean_text(): remove HTML and XML tags, unescape entities, collapse spaces.
- Counter (class): count labels and markers in one text, with the same rules
  for every corpus.
- read_proquest_xml(): read one TDM Studio XML file.
- register_file(), log_run(): add rows to the corpus register and the run log.
"""
from __future__ import annotations

import bisect
import csv
import datetime as _dt
import hashlib
import html
import os
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

LIB_VERSION = "1.0"
TDM_ROOT = Path("/home/ec2-user/SageMaker")

# ---------------------------------------------------------------- environment


def detect_env() -> str:
    """Return "tdm" in the TDM Studio Workbench, otherwise "local"."""
    if os.environ.get("PART1_ENV"):
        return os.environ["PART1_ENV"]
    return "tdm" if TDM_ROOT.exists() else "local"


def find_repo_root(start: Path | None = None) -> Path:
    """Walk up from start (default: the working folder) to the folder that holds docs/part1."""
    if os.environ.get("PART1_ROOT"):
        return Path(os.environ["PART1_ROOT"]).expanduser()
    p = (start or Path.cwd()).resolve()
    for q in [p, *p.parents]:
        if (q / "docs" / "part1").is_dir():
            return q
    return p


def paths() -> dict:
    """Folder map. In TDM Studio, the word lists and this file go in SageMaker/part1/."""
    env = detect_env()
    if env == "tdm":
        root = TDM_ROOT
        kit = root / "part1"
        d = {
            "env": env,
            "root": root,
            "datasets": root / "data",          # TDM Studio dataset folders
            "label_map": kit / "label-map.csv",
            "markers": kit / "marker-dictionary.csv",
            "work": kit / "work",               # stays in the Workbench (may hold GOIDs)
            "export": kit / "export",           # counts only; checked before export
            "uploads": kit / "uploads",         # small open files uploaded from the Mac
            "run_log": kit / "run-log.csv",
            "register": kit / "corpus-register.csv",
        }
    else:
        root = find_repo_root()
        d = {
            "env": env,
            "root": root,
            "raw": root / "data" / "raw",
            "processed": root / "data" / "processed" / "part1",
            "label_map": root / "docs" / "part1" / "label-map.csv",
            "markers": root / "docs" / "part1" / "marker-dictionary.csv",
            "docs": root / "docs" / "part1",
            "templates": root / "docs" / "part1" / "templates",
            "run_log": root / "docs" / "part1" / "run-log.csv",
            "register": root / "docs" / "part1" / "corpus-register.csv",
            "checkpoints": root / "data" / "processed" / "part1" / "checkpoints",
            "upload_out": root / "data" / "processed" / "part1" / "upload-to-tdm",
            # for a local test of data-collection.ipynb on a few XML files:
            "datasets": root / "data" / "raw" / "tdm-sample",
            "work": root / "data" / "processed" / "part1" / "tdm-test-work",
            "export": root / "data" / "processed" / "part1" / "tdm-test-export",
            "uploads": root / "data" / "processed" / "part1" / "upload-to-tdm",
        }
    for k, v in d.items():
        if k in {"work", "export", "uploads", "processed", "checkpoints", "upload_out"} and Path(v).parent.exists():
            Path(v).mkdir(parents=True, exist_ok=True)
    return d


# ---------------------------------------------------------------- word lists


def _read_csv_skip_comments(path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def file_version(path) -> str:
    """Read 'version: X' from the first comment line of a word-list file."""
    with open(path, encoding="utf-8") as f:
        first = f.readline()
    m = re.search(r"version:\s*([^\s(]+)", first)
    return m.group(1) if m else "unknown"


def load_label_map(path) -> list[dict]:
    rows = _read_csv_skip_comments(path)
    for r in rows:
        flags = 0 if r["case_sensitive"] == "1" else re.I
        r["re"] = re.compile(r["regex"], flags)
        r["in_scope"] = r["in_scope"] == "1"
        r["in_denominator"] = r["in_denominator"] == "1"
    return rows


def load_markers(path, labels: list[dict]) -> list[dict]:
    scope = "|".join(f"(?:{r['regex']})" for r in labels if r["in_scope"])
    rows = _read_csv_skip_comments(path)
    for r in rows:
        pat = r["regex"].replace("{LABEL}", scope)
        flags = 0 if r["case_sensitive"] == "1" else re.I
        r["re"] = re.compile(pat, flags)
        r["window_words"] = int(r["window_words"] or 0)
    return rows


# ---------------------------------------------------------------- text

_TAG = re.compile(r"<[^>]+>")
_WS = re.compile(r"\s+")
_HYPH = re.compile(r"(\w)-\s*\n\s*(\w)")


def clean_text(text: str | None, dehyphenate: bool = False) -> str:
    """Unescape entities, remove tags, collapse spaces.

    dehyphenate=True joins words broken at a line end ("trans-\\nsexual"). Use
    it only for OCR text, and record the choice in the run log.
    """
    if not text:
        return ""
    t = html.unescape(text)
    if dehyphenate:
        t = _HYPH.sub(r"\1\2", t)
    t = _TAG.sub(" ", t)
    t = html.unescape(t)  # double-escaped text
    return _WS.sub(" ", t).strip()


def word_count(text: str) -> int:
    return len(text.split())


# ---------------------------------------------------------------- counting


class Counter:
    """Count labels and markers with the frozen word lists.

    c = Counter(label_map_path, marker_path)
    res = c.count(text)  # {'labels': {id: n}, 'markers': {id: n}, 'words': n}
    """

    def __init__(self, label_map_path, marker_path=None):
        self.labels = load_label_map(label_map_path)
        self.label_ids = [r["label_id"] for r in self.labels]
        self.markers = load_markers(marker_path, self.labels) if marker_path else []
        self.marker_ids = [r["marker_id"] for r in self.markers]
        self.label_map_version = file_version(label_map_path)
        self.marker_version = file_version(marker_path) if marker_path else "none"
        # one combined pattern: a fast first filter
        ci = "|".join(f"(?:{r['regex']})" for r in self.labels if r["case_sensitive"] != "1")
        cs = "|".join(f"(?:{r['regex']})" for r in self.labels if r["case_sensitive"] == "1")
        self._any_ci = re.compile(ci, re.I) if ci else None
        self._any_cs = re.compile(cs) if cs else None
        self._scope = [r for r in self.labels if r["in_scope"]]

    def has_any(self, text: str) -> bool:
        return bool((self._any_ci and self._any_ci.search(text)) or (self._any_cs and self._any_cs.search(text)))

    def count_labels(self, text: str) -> dict:
        return {r["label_id"]: len(r["re"].findall(text)) for r in self.labels}

    def count_markers(self, text: str) -> dict:
        if not self.markers:
            return {}
        out = {}
        word_starts = None
        scope_pos = None
        for m in self.markers:
            hits = list(m["re"].finditer(text))
            if not hits:
                out[m["marker_id"]] = 0
                continue
            if m["window_words"] == 0:
                out[m["marker_id"]] = len(hits)
                continue
            if word_starts is None:
                word_starts = [w.start() for w in re.finditer(r"\S+", text)]
                scope_pos = sorted(
                    bisect.bisect_right(word_starts, h.start()) - 1
                    for r in self._scope for h in r["re"].finditer(text)
                )
            n = 0
            for h in hits:
                wi = bisect.bisect_right(word_starts, h.start()) - 1
                lo = bisect.bisect_left(scope_pos, wi - m["window_words"])
                hi = bisect.bisect_right(scope_pos, wi + m["window_words"])
                # a label hit that is the marker itself does not count (biological_sex)
                near = [p for p in scope_pos[lo:hi] if p != wi]
                if near:
                    n += 1
            out[m["marker_id"]] = n
        return out

    def count(self, text: str, clean: bool = True) -> dict:
        t = clean_text(text) if clean else text
        if not self.has_any(t):
            return {"labels": {k: 0 for k in self.label_ids},
                    "markers": {k: 0 for k in self.marker_ids},
                    "words": word_count(t), "any": False}
        labels = self.count_labels(t)
        any_label = any(labels.values())
        markers = self.count_markers(t) if any_label else {k: 0 for k in self.marker_ids}
        return {"labels": labels, "markers": markers, "words": word_count(t),
                "any": any(labels.values())}

    def contexts(self, text: str, width: int = 200, max_per_label: int = 1) -> dict:
        """Short passages around the first hits of each label (open corpora only)."""
        t = clean_text(text)
        out = {}
        for r in self.labels:
            ms = list(r["re"].finditer(t))[:max_per_label]
            if ms:
                out[r["label_id"]] = [t[max(0, m.start() - width): m.end() + width] for m in ms]
        return out

    def flat(self, res: dict) -> dict:
        """One flat row: L_<label>, M_<marker>, words, any."""
        row = {f"L_{k}": v for k, v in res["labels"].items()}
        row.update({f"M_{k}": v for k, v in res["markers"].items()})
        row["words"] = res["words"]
        return row

    def share_denominator(self, labels: dict) -> int:
        return sum(labels[r["label_id"]] > 0 for r in self.labels if r["in_denominator"])


# ---------------------------------------------------------------- ProQuest XML

TEXT_TAGS = ["Text", "HiddenText", "AbsText"]
META_TAGS = ["GOID", "NumericDate", "SortTitle", "Title", "MpubId", "Province",
             "Country", "SourceRollupType", "ObjectType", "mstar"]


def read_proquest_xml(path, text_tags=None, meta_tags=None) -> dict:
    """Read one TDM Studio XML file. Return the metadata and the first non-empty text tag."""
    text_tags = text_tags or TEXT_TAGS
    meta_tags = meta_tags or META_TAGS
    root = ET.parse(path).getroot()
    rec = {}
    for tag in meta_tags:
        el = root.find(f".//{tag}")
        rec[tag] = ("".join(el.itertext()).strip() if el is not None else "")
    rec["text_source"] = ""
    rec["text"] = ""
    for tag in text_tags:
        el = root.find(f".//{tag}")
        if el is not None:
            t = clean_text("".join(el.itertext()))
            if t:
                rec["text"], rec["text_source"] = t, tag
                break
    return rec


def proquest_year(numeric_date: str):
    m = re.match(r"(\d{4})", numeric_date or "")
    return int(m.group(1)) if m else None


def xml_tag_inventory(path) -> dict:
    """Tag name -> number of times in one XML file (step P2-04)."""
    root = ET.parse(path).getroot()
    inv = {}
    for el in root.iter():
        inv[el.tag] = inv.get(el.tag, 0) + 1
    return inv


# ---------------------------------------------------------------- records


def sha256(path, block=1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(block):
            h.update(chunk)
    return h.hexdigest()


def _append_row(path, header, row):
    new = not Path(path).exists() or Path(path).stat().st_size == 0
    with open(path, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in header})


REGISTER_COLS = ["corpus", "source", "access_date", "version_or_revision", "file_name",
                 "bytes", "sha256", "licence", "citation", "notes"]
RUNLOG_COLS = ["run_id", "date", "notebook_or_script", "section", "git_commit", "env",
               "inputs", "outputs", "label_map_version", "marker_version", "notes"]


def register_file(register_path, file_path, corpus, source, version, licence="", citation="",
                  notes="", checksum=True):
    p = Path(file_path)
    _append_row(register_path, REGISTER_COLS, {
        "corpus": corpus, "source": source, "access_date": _dt.date.today().isoformat(),
        "version_or_revision": version, "file_name": p.name, "bytes": p.stat().st_size,
        "sha256": sha256(p) if checksum else "", "licence": licence, "citation": citation,
        "notes": notes})


def git_commit(root) -> str:
    try:
        return subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"],
                                       text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return ""


def log_run(run_log_path, run_id, notebook, section, inputs, outputs, counter=None, notes="",
            root=None):
    _append_row(run_log_path, RUNLOG_COLS, {
        "run_id": run_id, "date": _dt.datetime.now().isoformat(timespec="minutes"),
        "notebook_or_script": notebook, "section": section,
        "git_commit": git_commit(root) if root else "", "env": detect_env(),
        "inputs": "; ".join(map(str, inputs)), "outputs": "; ".join(map(str, outputs)),
        "label_map_version": counter.label_map_version if counter else "",
        "marker_version": counter.marker_version if counter else "", "notes": notes})


# ---------------------------------------------------------------- export check

GOID_LIKE = re.compile(r"^\d{8,12}$")
COUNT_COL = re.compile(r"^(?:n_|total|words|L_|M_|year|docs|uses)", re.I)


def export_check(csv_path, max_cell_chars=120) -> list[str]:
    """Return problems: GOID-like columns or values, text or title columns, long cells."""
    problems = []
    bad_cols = {"goid", "title", "text", "sorttitle", "abstract", "abstext", "context"}
    with open(csv_path, encoding="utf-8", newline="") as f:
        r = csv.reader(f)
        header = next(r, [])
        for c in header:
            if c.strip().lower() in bad_cols:
                problems.append(f"column '{c}' is not permitted in an export")
        for i, row in enumerate(r, start=2):
            for c, v in zip(header, row):
                if GOID_LIKE.match(v.strip()) and not COUNT_COL.match(c):
                    problems.append(f"row {i}, column '{c}': value looks like a GOID")
                if len(v) > max_cell_chars:
                    problems.append(f"row {i}, column '{c}': cell has {len(v)} characters")
            if len(problems) > 50:
                problems.append("more than 50 problems: stop")
                return problems
    return problems


# ---------------------------------------------------------------- hand coding


def code_sheet(sheet_path, code_col="code", show_cols=("label_or_marker", "decade", "context"),
               allowed=("1", "0"), stop_word="q"):
    """Code a sample sheet in the notebook, one row at a time, with input().

    The sheet is saved after each code, so you can stop (type q) and continue later.
    1 = the label names a person, a group or their legal status; 0 = another sense.
    """
    with open(sheet_path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("empty sheet")
        return
    header = list(rows[0].keys())
    if code_col not in header:
        header.append(code_col)
    todo = [r for r in rows if not (r.get(code_col) or "").strip()]
    print(f"{len(rows) - len(todo)} of {len(rows)} coded. Type {'/'.join(allowed)}, or {stop_word} to stop.")
    for r in todo:
        print("-" * 70)
        for c in show_cols:
            print(f"{c}: {r.get(c, '')}")
        while True:
            a = input("code> ").strip().lower()
            if a == stop_word or a in allowed:
                break
        if a == stop_word:
            break
        r[code_col] = a
        with open(sheet_path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=header)
            w.writeheader()
            w.writerows(rows)
    left = sum(1 for r in rows if not (r.get(code_col) or "").strip())
    print(f"saved. {left} rows still to code.")
