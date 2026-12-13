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

The columns are in [../docs/data-dictionary.md](../docs/data-dictionary.md).

## Make the clean file again

```
python3 scripts/summarize_run.py data/raw/R01/50621-Translawyersinthenews_project_results.csv --clean-out data/processed/R01/run1_clean.csv --report data/processed/R01/run1_report.md
```
