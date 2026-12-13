# Data folder

The repository holds only this file and the empty folders. Git ignores all data files in this folder. See `.gitignore`.

## Why the data is not in the repository

The data comes from ProQuest TDM Studio. The TDM Studio terms permit export of derived data only. Release of derived data in a public repository needs a decision from the author. Until that decision, all data files stay local. See [../NOTICE.md](../NOTICE.md).

This folder never holds article text.

## Folders

| Folder | Contents |
| --- | --- |
| `raw/<RUN_ID>/` | Files as they come from TDM Studio for one run: the result file from the Research Assistant, citation lists, label counts. Do not change or overwrite these files. |
| `processed/<RUN_ID>/` | Files that the scripts make for one run: clean files, reports, audit samples, hand-coded sheets |

Each run has its own folder. The folder name is the run ID from `docs/run-log.csv` (for example `R01`). A test run on the small dataset gets its own ID (for example `R02-test`). A new Research Assistant run deletes the old result in TDM Studio. Thus, the downloaded file in `raw/<RUN_ID>/` is the only copy.

## Archive of original downloads

The author keeps each original download from TDM Studio in `run-history/` at the top of the repository. The file name starts with the run number (for example `run01_`). Git ignores this folder. Do not change, move or delete files in it.

The files in `data/raw/<RUN_ID>/` are working copies. The scripts read them. For Run 1, the working copy and the archive copy are identical (same MD5 checksum).

## Files at this time

| File | Folder | Rows | Made by |
| --- | --- | --- | --- |
| `50621-Translawyersinthenews_project_results.csv` | `raw/R01/` | 40,576 | Research Assistant, Run 1 |
| `run1_clean.csv` | `processed/R01/` | 40,576 (19,279 with `keep = 1`) | `scripts/summarize_run.py` |
| `run1_report.md` | `processed/R01/` | Not applicable | `scripts/summarize_run.py` |
| `citation_clean.csv` | `processed/R01/` | 19,439 | Cleaning of the Run 1 citation list |
| `run02-small_50621-test-200_project_results.csv` | `raw/R02-test/` | 198 | Research Assistant, R02-test (P2.1) |
| `r02test_clean.csv`, `r02test_report.md` | `processed/R02-test/` | 198 (93 with `keep = 1`) | `scripts/summarize_run.py` |
| `run02-full_50621-Translawyersinthenews_project_results.csv` | `raw/R02/` | 40,575 | Research Assistant, Run 2 (P2.2) |
| `r02_clean.csv`, `r02_report.md` | `processed/R02/` | 40,575 (19,282 with `keep = 1`) | `scripts/summarize_run.py` |
| `r02_audit_blind.csv` | `processed/R02/` | 233 | `scripts/make_audit_sample.py`. The author codes this sheet. |
| `r02_audit_key.csv` | `processed/R02/key_do_not_open/` | 233 | GPT codes for the sample. Not used (no audit, author decision 2026-12-13). |
| `run03_50621-legal-core-voices_project_results.csv` | `raw/R03/` | 49,680 | Research Assistant, Run 3 (P3.1) |
| `r03_clean.csv`, `r03_report.md` | `processed/R03/` | 46,970 | Parse of the six fields; removal of invalid answers and repeats |
| `legal_core_label_counts.csv` | `processed/label-counts/` | 1,334 | Workbench notebook export (counts only) |
| `label_share_5yr.csv`, `label_curve_5yr.png` | `processed/label-counts/` | Not applicable | Label shares for 5-year periods and chart |

The columns are in [../docs/data-dictionary.md](../docs/data-dictionary.md).

## Make the clean file again

```
python3 scripts/summarize_run.py data/raw/R01/50621-Translawyersinthenews_project_results.csv --clean-out data/processed/R01/run1_clean.csv --report data/processed/R01/run1_report.md
```
