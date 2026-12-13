# Scripts

The scripts in this folder use the Python standard library only. They need Python 3.9 or later. The scripts in `blog-post/` also need pandas, NumPy and Matplotlib.

| Script | Use |
| --- | --- |
| `summarize_run.py` | Clean one result file from the Research Assistant. Print a report. |
| `make_audit_sample.py` | Draw a sample of clean rows for hand coding. Write a blind sheet and a key. |
| `agreement.py` | Compare hand codes with GPT codes. Calculate kappa, precision and recall. |
| `runlib.py` | Functions that the other scripts use. |
| `blog-post/analyze.py` | Calculate the numbers of the blog post from the clean R03 file and the label counts: label shares, frame shares by decade, and comparisons of 180 days before and after each legal event with bootstrap intervals. Write tables and `results.json` to `data/processed/blog-post/` (local only). |
| `blog-post/make_figure.py` | Make the label-curve figure of the blog post. |
| `blog-post/build_embeds.py` | Make the three interactive pages of the blog post from `results.json`. The pages hold counts and codes only. |

## Commands

```
python3 scripts/summarize_run.py RESULTS.csv --clean-out clean.csv --report report.md
python3 scripts/make_audit_sample.py clean.csv --n 200 --min-per-code 30
python3 scripts/agreement.py BLIND_SHEET_WITH_HAND_CODES.csv KEY.csv
```

The blog post did not use the audit sample or the agreement script: the author decided not to validate the GPT codes for the post.

Commands for the blog post (run from the top of the repository):

```
python3 scripts/blog-post/analyze.py
python3 scripts/blog-post/make_figure.py
python3 scripts/blog-post/build_embeds.py data/processed/blog-post/results.json OUT_FOLDER
```

Keep the key file away from the coder until the hand coding is complete.

The sample uses a fixed random seed. Thus, the same command gives the same sample.

Licence: MIT. See [../LICENSE](../LICENSE).
