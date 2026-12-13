#!/usr/bin/env python3
"""Summarize and clean one Research Assistant result file.

Usage:
    python3 summarize_run.py RESULTS.csv [--clean-out clean.csv] [--report report.md]

Prints a Markdown report: code distribution before and after cleaning, rows by
five-year period, source types, top publications, repeat rows and how often
repeats disagree, noise titles, parse failures and odd dates.

With --clean-out it also writes every row with added columns:
    code, parsed_ok, year, is_us, is_dup, is_noise, keep, and one f_<FIELD>
    column for each field of a multi-field answer (R=..;S=..).
keep = 1 means: United States publisher, first copy, not a noise title, parsed.
"""
import argparse
import collections
import csv
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from runlib import enrich, pct, read_rows  # noqa: E402


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results")
    ap.add_argument("--clean-out")
    ap.add_argument("--report")
    args = ap.parse_args()

    rows = read_rows(args.results)
    if not rows:
        sys.exit("No rows found.")
    rows, groups = enrich(rows)
    n = len(rows)
    kept = [r for r in rows if r["keep"]]
    codes = sorted({r["code"] for r in rows})
    this_year = datetime.date.today().year

    L = []
    L.append(f"# Run summary: {os.path.basename(args.results)}\n")
    L.append(f"Rows: **{n:,}**. Rows kept after cleaning: **{len(kept):,}** ({pct(len(kept), n)}).\n")

    L.append("## Cleaning filters\n")
    L.append(table(
        ["Filter", "Rows flagged", "Share of all rows"],
        [
            ["Not a United States publisher (is_us = 0)", f"{sum(1 for r in rows if not r['is_us']):,}", pct(sum(1 for r in rows if not r['is_us']), n)],
            ["Repeat of an earlier title and date (is_dup = 1)", f"{sum(r['is_dup'] for r in rows):,}", pct(sum(r['is_dup'] for r in rows), n)],
            ["Noise title (is_noise = 1)", f"{sum(r['is_noise'] for r in rows):,}", pct(sum(r['is_noise'] for r in rows), n)],
            ["Answer not in the fixed form (parsed_ok = 0)", f"{sum(1 for r in rows if not r['parsed_ok']):,}", pct(sum(1 for r in rows if not r['parsed_ok']), n)],
        ],
    ))
    empty_prov = sum(1 for r in rows if not (r.get("Publisher Province") or "").strip())
    L.append(f"\n{empty_prov:,} rows have an empty Publisher Province. They are counted as not United States. "
             "Check the largest publications among them by title.\n")

    L.append("## Codes\n")
    all_c = collections.Counter(r["code"] for r in rows)
    kept_c = collections.Counter(r["code"] for r in kept)
    L.append(table(
        ["Code", "All rows", "Share", "Kept rows", "Share"],
        [[c, f"{all_c[c]:,}", pct(all_c[c], n), f"{kept_c[c]:,}", pct(kept_c[c], len(kept))] for c in codes],
    ))
    raw_variants = collections.Counter((r.get("Analysis") or "").strip() for r in rows)
    if len(raw_variants) > len(codes):
        top = ", ".join(f'"{k}" ({v:,})' for k, v in raw_variants.most_common(8))
        L.append(f"\nRaw answer variants: {len(raw_variants)}. Most frequent: {top}.\n")

    field_names = sorted({k for r in rows for k in r["_fields"]})
    for fn in field_names:
        if fn == "R":
            continue
        fc = collections.Counter(r["_fields"].get(fn, "MISSING") for r in kept)
        L.append(f"\n### Field {fn} (kept rows)\n")
        L.append(table(["Value", "Rows", "Share"], [[k, f"{v:,}", pct(v, len(kept))] for k, v in fc.most_common()]))

    L.append("\n## Kept rows by five-year period\n")
    per = collections.defaultdict(collections.Counter)
    for r in kept:
        if r["year"]:
            per[r["year"] // 5 * 5][r["code"]] += 1
    kept_codes = sorted({r["code"] for r in kept})
    L.append(table(
        ["Period"] + kept_codes + ["Total"],
        [[f"{p}-{min(p + 4, this_year)}"] + [per[p][c] for c in kept_codes] + [sum(per[p].values())] for p in sorted(per)],
    ))
    odd = [r for r in rows if r["year"] is None or r["year"] < 1950 or r["year"] > this_year]
    L.append(f"\nRows with a date before 1950, after {this_year}, or unreadable: {len(odd)}.\n")

    L.append("## Source types (kept rows)\n")
    st = collections.Counter(r.get("Source Type", "") for r in kept)
    L.append(table(["Source type", "Rows"], [[k or "(empty)", f"{v:,}"] for k, v in st.most_common()]))

    L.append("\n## Top 15 publications (kept rows)\n")
    pub = collections.Counter(r.get("Publication Title", "") for r in kept)
    L.append(table(["Publication", "Rows"], [[k, f"{v:,}"] for k, v in pub.most_common(15)]))

    L.append("\n## Repeat rows as a reliability check\n")
    multi = [g for g in groups.values() if len(g) > 1]
    mixed = [g for g in multi if len({r["code"] for r in g}) > 1]
    L.append(f"Groups of rows that share a title and a date: **{len(multi):,}**. "
             f"Groups whose copies have different codes: **{len(mixed):,}** ({pct(len(mixed), len(multi))}).\n")
    L.append("Copies can differ in text between editions, so this is an upper estimate of coding noise. "
             "Above 5% means the prompt leaves room for two readings.\n")

    report = "\n".join(L)
    print(report)
    if args.report:
        with open(args.report, "w", encoding="utf-8") as f:
            f.write(report + "\n")

    if args.clean_out:
        base = [c for c in rows[0].keys() if c not in ("_fields",)]
        extra = [f"f_{fn}" for fn in field_names]
        with open(args.clean_out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=base + extra, extrasaction="ignore")
            w.writeheader()
            for r in rows:
                out = {k: r[k] for k in base}
                for fn in field_names:
                    out[f"f_{fn}"] = r["_fields"].get(fn, "")
                w.writerow(out)
        print(f"\nWrote {args.clean_out}", file=sys.stderr)


if __name__ == "__main__":
    main()
