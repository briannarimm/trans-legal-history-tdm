#!/usr/bin/env python3
"""Static label-curve figure for the blog post (PNG), in the newspaper look of the blog.
    python3 make_figure.py [label_share_5yr.csv] [output folder]
Default input: data/processed/blog-post/label_share_5yr.csv (made by analyze.py). Counts only.
Font: Libre Franklin if it is installed or in a "fonts" folder beside this script."""
import glob
import os
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "data", "processed", "blog-post", "label_share_5yr.csv")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "..", "data", "processed", "blog-post", "figures")
for f in glob.glob(os.path.join(HERE, "fonts", "*.ttf")):
    font_manager.fontManager.addfont(f)
d = pd.read_csv(SRC)
PCOL = "p5" if "p5" in d.columns else "p"
d = d[d[PCOL] >= 1965]
PAPER, FG, MUTED, RULE = "#ffffff", "#121212", "#5a5a5a", "#dfdfdf"
BLUE, PINK, GREY, LIGHT = "#365f86", "#94475f", "#5a5a5a", "#9a9a9a"
# Blue = the main series, pink = the one highlight, grey = context (blog guide, section 8.5).
SERIES = [("transvestite", "“transvestite”", GREY, 1.8, "-"), ("sex_change", "“sex change”", LIGHT, 1.8, "-"),
          ("gender_identity", "“gender identity”", GREY, 1.8, (0, (4, 2))), ("nonbinary", "“nonbinary”", LIGHT, 1.8, (0, (4, 2))),
          ("transsexual", "“transsexual”", PINK, 2.4, "-"), ("transgender", "“transgender”", BLUE, 3.0, "-")]
plt.rcParams["font.family"] = ["Libre Franklin", "DejaVu Sans"]


def draw(path, w, h, title):
    fig, ax = plt.subplots(figsize=(w / 100, h / 100), dpi=100)
    fig.patch.set_facecolor(PAPER); ax.set_facecolor(PAPER)
    x = d[PCOL] + 2.5
    for key, name, col, lw, ls in SERIES:
        ax.plot(x, d[key], color=col, lw=lw, ls=ls, marker="o", ms=3.5, solid_capstyle="butt")
    put = {"transgender": (2012, 80, "right"), "transsexual": (1977.5, 50, "center"), "transvestite": (1987.5, 52, "center"),
           "sex_change": (1971, 15, "left"), "gender_identity": (2024, 36, "right"), "nonbinary": (2026.5, 16, "right")}
    for key, name, col, lw, ls in SERIES:
        px, py, ha = put[key]
        ax.text(px, py, name, color=col if col != LIGHT else "#6f6f6f", fontsize=13, fontweight="bold", ha=ha, va="bottom")
    ax.set_xlim(1965, 2030); ax.set_ylim(0, 100)
    ax.set_xticks(range(1970, 2030, 10)); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_yticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.tick_params(colors=MUTED, labelsize=11, length=0)
    ax.grid(axis="y", color=RULE, lw=1); ax.set_axisbelow(True)
    for s in ax.spines.values(): s.set_visible(False)
    ax.axhline(0, color=FG, lw=1)
    if title:
        fig.text(.06, .93, "“Transgender” replaced “transsexual” and “transvestite” between 2000 and 2010", color=FG, fontsize=17, fontweight="bold", ha="left")
        fig.text(.06, .885, "Share of documents that use each label, in 5-year periods. Documents on trans people and law, United States press.", color=MUTED, fontsize=11.5, ha="left")
        fig.text(.06, .03, "Exact string matches in 95,394 documents (81,804 with one or more labels), ProQuest TDM Studio, 1950 to 12 Dec 2026. Periods before 1965 have fewer than 55\ndocuments and are not shown. The last period is 2025 to 2026. A document can use more than one label. n for each period: see Table.", color=MUTED, fontsize=9.5, ha="left", linespacing=1.4)
        fig.subplots_adjust(left=.06, right=.97, top=.85, bottom=.14)
    else:
        fig.subplots_adjust(left=.07, right=.97, top=.95, bottom=.09)
    fig.savefig(path, facecolor=PAPER); plt.close(fig)


os.makedirs(OUT, exist_ok=True)
draw(os.path.join(OUT, "label-curve-5yr.png"), 1400, 800, True)
print("ok")
