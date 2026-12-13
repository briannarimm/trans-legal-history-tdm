#!/usr/bin/env python3
"""Compare hand codes with GPT codes.

Usage:
    python3 agreement.py audit_blind_with_hand_codes.csv audit_key.csv

The first file is the blind sheet after the researcher filled hand_code.
The second is the key written by make_audit_sample.py.

Reports, for the random stratum:
    n, observed agreement p_o, chance agreement p_e, Cohen's kappa,
    the confusion table (rows = hand code, columns = GPT code),
    recall for each code.
And for all coded rows (random + top-up):
    precision for each GPT code.

    kappa     = (p_o - p_e) / (1 - p_e)
    precision = of the rows GPT gave code c, the share the hand code agrees
    recall    = of the rows the hand code gave c, the share GPT found

Hand codes are compared after upper-casing and trimming. Rows with an empty
hand_code are skipped and counted.
"""
import argparse
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from runlib import read_rows  # noqa: E402


def kappa_stats(pairs):
    n = len(pairs)
    if n == 0:
        return 0, 0.0, 0.0, float("nan")
    po = sum(1 for h, g in pairs if h == g) / n
    hc = collections.Counter(h for h, _ in pairs)
    gc = collections.Counter(g for _, g in pairs)
    pe = sum(hc[c] * gc[c] for c in set(hc) | set(gc)) / (n * n)
    k = float("nan") if pe == 1 else (po - pe) / (1 - pe)
    return n, po, pe, k


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("blind")
    ap.add_argument("key")
    args = ap.parse_args()

    key = {r["sample_id"]: r for r in read_rows(args.key)}
    rows, skipped = [], 0
    for r in read_rows(args.blind):
        hand = (r.get("hand_code") or "").strip().upper().rstrip(".")
        k = key.get(r.get("sample_id"))
        if not hand or not k:
            skipped += 1
            continue
        rows.append((hand, k["gpt_code"].strip().upper(), k["stratum"]))
    if not rows:
        sys.exit("No hand codes found. Fill the hand_code column first.")

    rand = [(h, g) for h, g, s in rows if s == "random"]
    n, po, pe, k = kappa_stats(rand)
    codes = sorted({h for h, _, _ in rows} | {g for _, g, _ in rows})

    print(f"# Agreement report\n")
    print(f"Coded rows: {len(rows)} ({len(rand)} random, {len(rows) - len(rand)} top-up). Skipped (no hand code): {skipped}.\n")
    print("## Random sample\n")
    print(f"- n = {n}")
    print(f"- Observed agreement p_o = {po:.3f}")
    print(f"- Chance agreement p_e = {pe:.3f}")
    print(f"- Cohen's kappa = {k:.3f}\n")

    conf = collections.Counter(rand)
    print("Confusion table. Rows = hand code, columns = GPT code.\n")
    print("| hand \\ GPT | " + " | ".join(codes) + " | Total | Recall |")
    print("| --- | " + " | ".join("---" for _ in codes) + " | --- | --- |")
    for h in codes:
        tot = sum(conf[(h, g)] for g in codes)
        rec = f"{conf[(h, h)] / tot:.2f}" if tot else "n/a"
        print(f"| {h} | " + " | ".join(str(conf[(h, g)]) for g in codes) + f" | {tot} | {rec} |")

    print("\n## Precision for each GPT code (all coded rows)\n")
    print("| GPT code | Rows | Hand code agrees | Precision |")
    print("| --- | --- | --- | --- |")
    for g in codes:
        sub = [h for h, gg, _ in rows if gg == g]
        if sub:
            ok = sum(1 for h in sub if h == g)
            print(f"| {g} | {len(sub)} | {ok} | {ok / len(sub):.2f} |")

    print("\n## Decision rule\n")
    if k != k:
        print("Kappa is not defined (one code only). Sample more rows.")
    elif k >= 0.70:
        print("Kappa is 0.70 or above: accept the codes for analysis. Report kappa and the table in the methods note.")
    elif k >= 0.60:
        print("Kappa is between 0.60 and 0.70: revise the prompt or the codebook for the cells with the most "
              "disagreement, test on the small dataset, and run again.")
    else:
        print("Kappa is below 0.60: do not use these codes. Read the disagreements with the researcher and "
              "redesign the definitions.")
    print("Any code with precision below 0.80 must not carry a headline claim.")


if __name__ == "__main__":
    main()
