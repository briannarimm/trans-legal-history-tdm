#!/usr/bin/env python3
"""Analysis for the blog post. Reads only local derived data (codes, counts, metadata).

Run from the repository root:
    python3 scripts/blog-post/analyze.py

Inputs:
    data/processed/R03/r03_clean.csv              (Research Assistant run R03, cleaned)
    data/processed/label-counts/legal_core_label_counts.csv
    docs/events.csv
Outputs (data/processed/blog-post/, local only): CSV tables and results.json.

All R03 numbers: Machine coding data. Not human-reviewed.
"""
import json, os
import numpy as np
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "data", "processed", "blog-post")
os.makedirs(OUT, exist_ok=True)
SEED = 20261212
N_BOOT = 2000
WINDOW = 180
MIN_N = 30

FRAMES = ["CIV", "SPE", "CRI", "MED", "MOR", "CHI", "SPO", "PRI", "LEG"]
STANCES = ["H", "M", "N", "Y", "X"]
LABELS = ["sex_change", "impersonator", "transvestite", "transsexual", "sex_reassignment",
          "gender_dysphoria", "gid", "transgender", "transgendered", "transgenderism",
          "gender_identity", "gender_expression", "trans_noun", "cisgender", "nonbinary",
          "gender_nonconforming", "bathroom_bill", "preferred_pronouns",
          "gender_affirming_care", "biological_sex", "gender_ideology", "gender_critical",
          "detransition", "sex_based_rights"]
SEPARATE = ["umbrella", "jorgensen"]  # reported separately, not in N(t)

LGBTQ = ["Windy City Times", "The Advocate", "Gay & Lesbian Review", "Out", "Tapestry",
         "Lambda Book Report", "Off Our Backs", "Gaysweek", "Gay Community News", "GCN"]
BLACK = ["Defender", "Courier", "The Call", "St. Louis American"]
OPINION = ["Commentary", "National Review", "New Republic", "Christianity Today",
           "Christian Century", "Weekly Standard"]
MISSOURI = ["Springfield News", "St. Joseph News", "Columbia Daily Tribune", "Missouri Lawyers"]
CORE = ["New York Times", "Washington Post", "Los Angeles Times", "Chicago Tribune",
        "Chicago Daily Tribune", "Wall Street Journal", "St. Louis Post", "Herald Tribune"]


def voice(title):
    t = str(title)
    if t.strip() == "Out" or any(k in t for k in LGBTQ if k != "Out"):
        return "LGBTQ press"
    for name, keys in (("Black press", BLACK), ("Opinion and religious magazines", OPINION),
                       ("Missouri", MISSOURI), ("Core panel", CORE)):
        if any(k in t for k in keys):
            return name
    return "Other"


def share_table(df, by, col, codes):
    rows = []
    for key, g in df.groupby(by):
        g = g[g[col].isin(codes)]
        n = len(g)
        row = {by: key, "n": n}
        for c in codes:
            k = int((g[col] == c).sum())
            row[c + "_n"] = k
            row[c] = round(100 * k / n, 1) if n else None
        rows.append(row)
    return pd.DataFrame(rows)


def boot_diff(a, b, rng):
    """95% bootstrap interval for mean(b) - mean(a), in percentage points."""
    a = np.asarray(a, float); b = np.asarray(b, float)
    da = rng.choice(a, (N_BOOT, len(a))).mean(1)
    db = rng.choice(b, (N_BOOT, len(b))).mean(1)
    lo, hi = np.percentile(100 * (db - da), [2.5, 97.5])
    return round(float(lo), 1), round(float(hi), 1)


def main():
    rng = np.random.default_rng(SEED)
    res = {"caveat": "Machine coding data. Not human-reviewed.", "window_days": WINDOW,
           "min_n": MIN_N, "n_boot": N_BOOT, "seed": SEED}

    # ---------- R03 ----------
    d = pd.read_csv(os.path.join(ROOT, "data/processed/R03/r03_clean.csv"), dtype=str)
    d["date"] = pd.to_datetime(d["Date"])
    d["yr"] = d["date"].dt.year
    d["decade"] = (d["yr"] // 10 * 10).astype(str) + "s"
    d["voice"] = d["Publication Title"].map(voice)
    res["r03_rows_kept"] = len(d)
    rel = d[d["R"] != "N"].copy()
    res["r03_relevant_rows"] = len(rel)
    relF = rel[rel["F"].isin(FRAMES)]
    res["r03_relevant_valid_frame"] = len(relF)
    res["r03_relevance"] = {k: int(v) for k, v in d["R"].value_counts().items()}
    res["r03_voice_relevant"] = {k: int(v) for k, v in rel["voice"].value_counts().items()}

    f_dec = share_table(rel, "decade", "F", FRAMES); f_dec.to_csv(f"{OUT}/frame_by_decade.csv", index=False)
    f_yr = share_table(rel, "yr", "F", FRAMES); f_yr.to_csv(f"{OUT}/frame_by_year.csv", index=False)
    s_dec = share_table(rel, "decade", "S", STANCES); s_dec.to_csv(f"{OUT}/stance_by_decade.csv", index=False)
    r_dec = share_table(d, "decade", "R", ["P", "L", "G", "O", "N"]); r_dec.to_csv(f"{OUT}/relevance_by_decade.csv", index=False)
    v_dec = share_table(rel, "decade", "V", ["Y", "N"]); v_dec.to_csv(f"{OUT}/voice_field_by_decade.csv", index=False)
    p_dec = share_table(rel, "decade", "P", ["F", "D", "X"]); p_dec.to_csv(f"{OUT}/names_by_decade.csv", index=False)
    rows = []
    for (vc, dec), g in rel.groupby(["voice", "decade"]):
        g = g[g["F"].isin(FRAMES)]
        row = {"voice": vc, "decade": dec, "n": len(g)}
        for c in FRAMES:
            row[c] = round(100 * (g["F"] == c).mean(), 1) if len(g) else None
        rows.append(row)
    pd.DataFrame(rows).to_csv(f"{OUT}/frame_by_voice_decade.csv", index=False)
    # checks on the frame result
    legal = rel[rel["R"].isin(["P", "L", "G"])]
    fl = share_table(legal, "decade", "F", FRAMES); fl.to_csv(f"{OUT}/frame_by_decade_legal_only.csv", index=False)
    other = rel[rel["R"] == "O"]
    fo = share_table(other, "decade", "F", FRAMES); fo.to_csv(f"{OUT}/frame_by_decade_other_only.csv", index=False)
    NT = r"No Title|\(Page \d+ of \d+\)"   # items with no headline: listings, full pages
    nt = rel["Title"].str.contains(NT, na=False)
    res["no_title_relevant_rows"] = int(nt.sum())
    res["no_title_frames"] = {k: int(v) for k, v in rel[nt]["F"].value_counts().items()}
    fnt = share_table(rel[~nt], "decade", "F", FRAMES); fnt.to_csv(f"{OUT}/frame_by_decade_without_no_title.csv", index=False)
    t99 = pd.Timestamp("1999-10-27"); chk = {}
    for tag, w in (("before", rel[(rel["date"] >= t99 - pd.Timedelta(days=WINDOW)) & (rel["date"] < t99)]),
                   ("after", rel[(rel["date"] >= t99) & (rel["date"] < t99 + pd.Timedelta(days=WINDOW))])):
        w = w[w["F"].isin(FRAMES)]; spe = w[w["F"] == "SPE"]; m = w["Title"].str.contains(NT, na=False)
        w2 = w[~m]
        chk[tag] = {"n": len(w), "SPE_n": len(spe), "SPE_no_title": int(spe["Title"].str.contains(NT, na=False).sum()),
                    "SPE_R_O": int((spe["R"] == "O").sum()), "n_without_no_title": len(w2),
                    "CIV_without": round(100 * (w2["F"] == "CIV").mean(), 1), "SPE_without": round(100 * (w2["F"] == "SPE").mean(), 1),
                    "titles_with_Littleton": int(w["Title"].str.contains("Littleton", case=False, na=False).sum())}
    res["check_1999"] = chk
    res["frame_by_decade_legal_only"] = json.loads(fl.to_json(orient="records"))
    res["relevance_by_decade"] = json.loads(r_dec.to_json(orient="records"))
    print(fl[["decade", "n"] + FRAMES].to_string(index=False)); print(r_dec.to_string(index=False)); print(chk)
    # stance overall
    sv = rel[rel["S"].isin(STANCES)]
    res["stance_overall"] = {c: round(100 * (sv["S"] == c).mean(), 1) for c in STANCES}
    res["stance_overall_n"] = len(sv)

    # ---------- label counts ----------
    lc = pd.read_csv(os.path.join(ROOT, "data/processed/label-counts/legal_core_label_counts.csv"))
    cols = ["n_docs", "n_any_core"] + LABELS + SEPARATE
    ly = lc.groupby("year")[cols].sum().reset_index()
    ly.to_csv(f"{OUT}/label_counts_by_year.csv", index=False)
    ly["p5"] = ly["year"] // 5 * 5
    l5 = ly.groupby("p5")[cols].sum().reset_index()
    l5s = l5[["p5", "n_docs", "n_any_core"]].copy()
    for c in LABELS + SEPARATE:
        l5s[c] = (100 * l5[c] / l5["n_any_core"]).round(1)
    l5s.to_csv(f"{OUT}/label_share_5yr.csv", index=False)
    res["label_docs_total"] = int(ly["n_docs"].sum())
    res["label_docs_any_core"] = int(ly["n_any_core"].sum())
    # first year a label has the largest share (annual), crossings
    ys = ly.set_index("year")
    lead = {}
    for y, r in ys.iterrows():
        if r["n_any_core"] >= 30:
            lead[int(y)] = max(LABELS, key=lambda c: r[c])
    res["leading_label_by_year"] = lead

    # ---------- events ----------
    ev = pd.read_csv(os.path.join(ROOT, "docs/events.csv"), dtype=str)
    ev_path_local = os.path.join(os.path.dirname(__file__), "events_checked.csv")
    if os.path.exists(ev_path_local):
        ev = pd.read_csv(ev_path_local, dtype=str)
    out_rows, ev_json = [], []
    dmax = d["date"].max()
    for _, e in ev.iterrows():
        rec = {"event_id": e["event_id"], "date": e["date"], "precision": e["date_precision"],
               "event": e["event"], "type": e["type"]}
        if e["date_precision"] == "day":
            t = pd.Timestamp(e["date"])
            b = rel[(rel["date"] >= t - pd.Timedelta(days=WINDOW)) & (rel["date"] < t)]
            a = rel[(rel["date"] >= t) & (rel["date"] < t + pd.Timedelta(days=WINDOW))]
            ball = d[(d["date"] >= t - pd.Timedelta(days=WINDOW)) & (d["date"] < t)]
            aall = d[(d["date"] >= t) & (d["date"] < t + pd.Timedelta(days=WINDOW))]
            rec["after_window_complete"] = bool(t + pd.Timedelta(days=WINDOW) <= dmax + pd.Timedelta(days=1))
            yb, ya = t.year - 1, t.year + 1
        else:
            y = int(e["date"])
            b = rel[rel["yr"] == y - 1]; a = rel[rel["yr"] == y + 1]
            ball = d[d["yr"] == y - 1]; aall = d[d["yr"] == y + 1]
            rec["after_window_complete"] = True
            yb, ya = y - 1, y + 1
        b = b[b["F"].isin(FRAMES)]; a = a[a["F"].isin(FRAMES)]
        rec.update(n_before=len(b), n_after=len(a), kept_before=len(ball), kept_after=len(aall))
        rec["too_few"] = bool(len(b) < MIN_N or len(a) < MIN_N)
        rec["frames_before"] = {c: int((b["F"] == c).sum()) for c in FRAMES}
        rec["frames_after"] = {c: int((a["F"] == c).sum()) for c in FRAMES}
        rec["R_before"] = {c: int((b["R"] == c).sum()) for c in ["P", "L", "G", "O"]}
        rec["R_after"] = {c: int((a["R"] == c).sum()) for c in ["P", "L", "G", "O"]}
        if not rec["too_few"]:
            for c in ["CIV", "SPE"]:
                pb = 100 * (b["F"] == c).mean(); pa = 100 * (a["F"] == c).mean()
                lo, hi = boot_diff(b["F"] == c, a["F"] == c, rng)
                rec[c + "_before"] = round(pb, 1); rec[c + "_after"] = round(pa, 1)
                rec[c + "_diff"] = round(pa - pb, 1); rec[c + "_ci"] = [lo, hi]
            gb = 100 * (b["R"] == "G").mean(); ga = 100 * (a["R"] == "G").mean()
            lo, hi = boot_diff(b["R"] == "G", a["R"] == "G", rng)
            rec.update(G_before=round(gb, 1), G_after=round(ga, 1), G_diff=round(ga - gb, 1), G_ci=[lo, hi])
        # labels: calendar year before against calendar year after
        lab = {}
        for tag, yy in (("before", yb), ("after", ya)):
            if yy in ys.index:
                r = ys.loc[yy]
                lab[tag] = {"year": int(yy), "n": int(r["n_any_core"]), "n_docs": int(r["n_docs"]),
                            "counts": {c: int(r[c]) for c in LABELS if r[c] > 0}}
        rec["labels"] = lab
        ev_json.append(rec)
        flat = {k: v for k, v in rec.items() if not isinstance(v, (dict, list))}
        for c in ("CIV_ci", "SPE_ci", "G_ci"):
            if c in rec: flat[c] = f"{rec[c][0]} to {rec[c][1]}"
        out_rows.append(flat)
    pd.DataFrame(out_rows).to_csv(f"{OUT}/event_windows.csv", index=False)
    res["events"] = ev_json

    # combined periods: events whose 180-day windows overlap.
    # before = 180 days before the first event; after = 180 days after the last event.
    comb = []
    evd = ev.set_index("event_id")
    for pid, ids in (("P2016", ["E16", "E17"]), ("P2020", ["E19", "E20"]), ("P2025", ["E23", "E24"])):
        t1 = pd.Timestamp(evd.loc[ids[0], "date"]); t2 = pd.Timestamp(evd.loc[ids[-1], "date"])
        b = rel[(rel["date"] >= t1 - pd.Timedelta(days=WINDOW)) & (rel["date"] < t1) & rel["F"].isin(FRAMES)]
        a = rel[(rel["date"] >= t2) & (rel["date"] < t2 + pd.Timedelta(days=WINDOW)) & rel["F"].isin(FRAMES)]
        rec = {"period_id": pid, "events": "+".join(ids), "first": str(t1.date()), "last": str(t2.date()),
               "n_before": len(b), "n_after": len(a),
               "frames_before": {c: int((b["F"] == c).sum()) for c in FRAMES},
               "frames_after": {c: int((a["F"] == c).sum()) for c in FRAMES}}
        for c, colname in (("CIV", "F"), ("SPE", "F"), ("G", "R")):
            pb = 100 * (b[colname] == c).mean(); pa = 100 * (a[colname] == c).mean()
            lo, hi = boot_diff(b[colname] == c, a[colname] == c, rng)
            rec[c + "_before"] = round(pb, 1); rec[c + "_after"] = round(pa, 1)
            rec[c + "_diff"] = round(pa - pb, 1); rec[c + "_ci"] = [lo, hi]
        comb.append(rec)
    res["combined_periods"] = comb
    pd.DataFrame([{k: (f"{v[0]} to {v[1]}" if isinstance(v, list) else v) for k, v in r.items() if not isinstance(v, dict)} for r in comb]).to_csv(f"{OUT}/combined_periods.csv", index=False)
    print(pd.DataFrame(comb).drop(columns=["frames_before", "frames_after"]).to_string(index=False))

    # compact data for the embeds
    res["frame_by_decade"] = json.loads(f_dec.to_json(orient="records"))
    res["frame_by_year"] = json.loads(f_yr.to_json(orient="records"))
    res["stance_by_decade"] = json.loads(s_dec.to_json(orient="records"))
    res["label_by_year"] = json.loads(ly.drop(columns=["p5"]).to_json(orient="records"))
    with open(f"{OUT}/results.json", "w") as fh:
        json.dump(res, fh, indent=1)
    print("rows kept", len(d), "relevant", len(rel), "valid frame", len(relF))
    print(f_dec[["decade", "n"] + FRAMES].to_string(index=False))
    print(s_dec[["decade", "n"] + STANCES].to_string(index=False))
    print(v_dec.to_string(index=False)); print(p_dec.to_string(index=False))
    print(pd.DataFrame(rows).pivot(index="decade", columns="voice", values="n").to_string())
    print(pd.DataFrame(rows).pivot(index="decade", columns="voice", values="CIV").to_string())
    print(pd.DataFrame(rows).pivot(index="decade", columns="voice", values="SPE").to_string())
    e = pd.DataFrame(out_rows)
    print(e[["event_id", "date", "n_before", "n_after", "kept_before", "kept_after", "too_few", "CIV_before", "CIV_after", "CIV_diff", "CIV_ci", "SPE_diff", "SPE_ci", "G_before", "G_after", "G_diff", "G_ci", "after_window_complete"]].to_string(index=False))
    print(l5s[["p5", "n_any_core", "sex_change", "transvestite", "transsexual", "transgender", "transgendered", "gender_identity", "trans_noun", "nonbinary", "cisgender", "biological_sex", "gender_affirming_care", "bathroom_bill", "gender_ideology", "detransition", "gender_dysphoria", "umbrella"]].to_string(index=False))
    print(res["leading_label_by_year"])


if __name__ == "__main__":
    main()
