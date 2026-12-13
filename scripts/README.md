# Scripts

The scripts use the Python standard library only. They need Python 3.8 or later.

| Script | Use |
| --- | --- |
| `summarize_run.py` | Clean one result file from the Research Assistant. Print a report. |
| `make_audit_sample.py` | Draw a sample of clean rows for hand coding. Write a blind sheet and a key. |
| `agreement.py` | Compare hand codes with GPT codes. Calculate kappa, precision and recall. |
| `runlib.py` | Functions that the other scripts use. |

## Commands

```
python3 scripts/summarize_run.py RESULTS.csv --clean-out clean.csv --report report.md
python3 scripts/make_audit_sample.py clean.csv --n 200 --min-per-code 30
python3 scripts/agreement.py BLIND_SHEET_WITH_HAND_CODES.csv KEY.csv
```

Keep the key file away from the coder until the hand coding is complete.

The sample uses a fixed random seed. Thus, the same command gives the same sample.

Licence: MIT. See [../LICENSE](../LICENSE).
