#!/usr/bin/env python3
"""Static label-curve figure for the blog post (PNG). Run from the repository root:
    python3 scripts/blog-post/make_figure.py
Reads data/processed/blog-post/label_share_5yr.csv (made by analyze.py). Counts only."""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "processed", "blog-post")
d = pd.read_csv(os.path.join(DATA, "label_share_5yr.csv"))
d = d[d["p5"] >= 1965]
PAPER, FG, MUTED = "#fffdf8", "#15181d", "#5d6670"
SERIES = [("transgender", "“transgender”", "#365f86", 2.8), ("transsexual", "“transsexual”", "#94475f", 2.2),
          ("transvestite", "“transvestite”", "#6e4f0b", 2.2), ("sex_change", "“sex change”", "#2f5d40", 2.2),
          ("gender_identity", "“gender identity”", "#3a4aa6", 2.2), ("nonbinary", "“nonbinary”", MUTED, 2.2)]
plt.rcParams["font.family"] = ["Lato", "DejaVu Sans"]


def draw(path, w, h, title):
    fig, ax = plt.subplots(figsize=(w / 100, h / 100), dpi=100)
    fig.patch.set_facecolor(PAPER); ax.set_facecolor(PAPER)
    x = d["p5"] + 2.5
    for key, name, col, lw in SERIES:
        ax.plot(x, d[key], color=col, lw=lw, marker="o", ms=4, solid_capstyle="round")
    # direct labels at chosen points
    put = {"transgender": (2012, 80, "right"), "transsexual": (1977.5, 50, "center"), "transvestite": (1987.5, 52, "center"),
           "sex_change": (1971, 15, "left"), "gender_identity": (2024, 36, "right"), "nonbinary": (2026.5, 16, "right")}
    for key, name, col, lw in SERIES:
        px, py, ha = put[key]
        ax.text(px, py, name, color=col, fontsize=13, fontweight="bold", ha=ha, va="bottom")
    ax.set_xlim(1965, 2030); ax.set_ylim(0, 100)
    ax.set_xticks(range(1970, 2030, 10)); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.tick_params(colors=MUTED, labelsize=11, length=0)
    ax.grid(axis="y", color="#15181d", alpha=.10, lw=1)
    for s in ax.spines.values(): s.set_visible(False)
    if title:
        fig.text(.06, .93, "“Transgender” replaced “transsexual” and “transvestite” between 2000 and 2010", color=FG, fontsize=17, fontweight="bold", ha="left")
        fig.text(.06, .885, "Share of documents that use each label, in 5-year periods. Documents on trans people and law, United States press.", color=MUTED, fontsize=11.5, ha="left")
        fig.text(.06, .03, "Exact string matches in 95,394 documents (81,804 with one or more labels), ProQuest TDM Studio, 1950 to 12 Dec 2026. Periods before 1965 have fewer than 55\ndocuments and are not shown. The last period is 2025 to 2026. A document can use more than one label. n for each period: see Table.", color=MUTED, fontsize=9.5, ha="left", linespacing=1.4)
        fig.subplots_adjust(left=.06, right=.97, top=.85, bottom=.14)
    else:
        fig.subplots_adjust(left=.07, right=.97, top=.95, bottom=.09)
    fig.savefig(path, facecolor=PAPER); plt.close(fig)


out = os.path.join(DATA, "figures"); os.makedirs(out, exist_ok=True)
draw(os.path.join(out, "label-curve-5yr.png"), 1400, 800, True)
draw(os.path.join(out, "header-1200x630.png"), 1200, 630, False)
draw(os.path.join(out, "thumbnail-720x480.png"), 720, 480, False)
print("ok")
