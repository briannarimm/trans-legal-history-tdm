#!/usr/bin/env python3
"""Draw a hand-coding sample from a cleaned result file.

Usage:
    python3 make_audit_sample.py clean.csv [--n 200] [--min-per-code 30]
                                 [--seed 20261212] [--field code] [--prefix audit]

Reads the file written by summarize_run.py --clean-out and uses only rows with
keep = 1. Writes two files:

    <prefix>_blind.csv   What the researcher codes. No GPT code in it.
                         Columns: sample_id, GOID, Title, Date, Publication Title,
                         URL, hand_code, hand_notes
    <prefix>_key.csv     Keep away from the coder until the coding is done.
                         Columns: sample_id, GOID, gpt_code, stratum

Sampling:
    1. A simple random sample of --n rows (stratum = random). It gives unbiased
       agreement, kappa and recall.
    2. A top-up so that each GPT code has at least --min-per-code rows
       (stratum = topup). Top-up rows are used only for per-code precision.

--field chooses the column to treat as the GPT code: "code" (default) or a
field column such as f_S for stance.
"""
import argparse
import collections
import csv
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from runlib import read_rows  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("clean")
    ap.add_argument("--n", type=int, default=200)
    ap.add_argument("--min-per-code", type=int, default=30)
    ap.add_argument("--seed", type=int, default=20261212)
    ap.add_argument("--field", default="code")
    ap.add_argument("--prefix", default="audit")
    args = ap.parse_args()

    rows = [r for r in read_rows(args.clean) if r.get("keep") == "1" and (r.get(args.field) or "").strip()]
    if not rows:
        sys.exit("No rows with keep = 1. Run summarize_run.py --clean-out first.")
    rng = random.Random(args.seed)
    rng.shuffle(rows)

    picked = rows[: args.n]
    for r in picked:
        r["_stratum"] = "random"
    rest = rows[args.n:]
    have = collections.Counter(r[args.field] for r in picked)
    pool = collections.defaultdict(list)
    for r in rest:
        pool[r[args.field]].append(r)
    short = {}
    for code in sorted(set(r[args.field] for r in rows)):
        need = args.min_per_code - have[code]
        if need > 0:
            extra = pool[code][:need]
            for r in extra:
                r["_stratum"] = "topup"
            picked += extra
            if len(extra) < need:
                short[code] = have[code] + len(extra)

    rng.shuffle(picked)
    for i, r in enumerate(picked, 1):
        r["_sid"] = f"S{i:04d}"

    blind, key = f"{args.prefix}_blind.csv", f"{args.prefix}_key.csv"
    with open(blind, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sample_id", "GOID", "Title", "Date", "Publication Title", "URL", "hand_code", "hand_notes"])
        for r in picked:
            w.writerow([r["_sid"], r["GOID"], r["Title"], r["Date"], r["Publication Title"], r["URL"], "", ""])
    with open(key, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sample_id", "GOID", "gpt_code", "stratum"])
        for r in picked:
            w.writerow([r["_sid"], r["GOID"], r[args.field], r["_stratum"]])

    final = collections.Counter(r[args.field] for r in picked)
    print(f"Population (keep = 1): {len(rows):,} rows")
    print(f"Sample: {len(picked)} rows = {sum(1 for r in picked if r['_stratum'] == 'random')} random "
          f"+ {sum(1 for r in picked if r['_stratum'] == 'topup')} top-up")
    print("Rows per GPT code in the sample: " + ", ".join(f"{k}={v}" for k, v in sorted(final.items())))
    for code, got in short.items():
        print(f"Note: code {code} has only {got} rows in the population sample; fewer than --min-per-code.")
    print(f"Wrote {blind} and {key}")


if __name__ == "__main__":
    main()
