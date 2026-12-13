# Trans legal history in the United States press

Status: work in progress. This file changes when the project is complete.

This project studies how the United States press writes about trans persons, from the 1950s to the present. It uses text and data mining (TDM) in ProQuest TDM Studio.

## Research question

How do the labels for trans persons and the tone of United States press coverage change together from the 1950s to the present? How do the labels and the tone move at major legal events?

Each era uses different words for trans persons. Thus, the label is a variable in the study. The label is also a search problem: one fixed query finds only one era.

## End product

The end product is a blog post or a data essay with charts. The repository holds the method, the code and the documentation for that essay.

## Scope

| Item | Decision |
| --- | --- |
| Period | 1950s to the present |
| Geography | United States publishers only |
| Sources | A core panel of six newspapers, plus comparison voices (Black press, LGBTQ press, opinion and religious magazines, Missouri press) |
| Labels | A fixed label map of search strings by era (see [docs/method.md](docs/method.md)) |
| Legal events | A fixed table of cases, statutes and executive actions (see [docs/events.csv](docs/events.csv)) |
| Relevance coding | Five codes: P, L, G, O, N (see [docs/method.md](docs/method.md)) |

## Method in short

1. Make datasets in ProQuest TDM Studio from selected titles and a label query.
2. Count labels by year and publication in a Workbench notebook. Export the counts only.
3. Code each document with the TDM Studio Research Assistant (a GPT tool). The prompt asks for a relevance code. Later prompts ask for tone codes.
4. Clean each result file with `scripts/summarize_run.py`. The script keeps United States publishers only. It marks repeat rows and noise items (advertisements, corrections, indexes).
5. Draw a sample of 200 or more rows with `scripts/make_audit_sample.py`. A person codes the sample by hand.
6. Compare hand codes and GPT codes with `scripts/agreement.py`. The script calculates Cohen's kappa and precision for each code.
7. Use GPT codes as findings only after validation.

Each run has a row in [docs/run-log.csv](docs/run-log.csv). The full method is in [docs/method.md](docs/method.md).

## Status of the runs

| Run | Status |
| --- | --- |
| Run 1: "Trans lawyers in the news" | Complete. Cleaned. Not validated. |
| Run 2: five relevance codes on the Run 1 dataset | Planned. A test on a small dataset comes first. |

The numbers from Run 1 are unvalidated run output. They are not findings.

## Repository contents

| Path | Contents |
| --- | --- |
| `README.md` | This file |
| `LICENSE` | MIT License for code |
| `LICENSE-CC-BY-4.0.md` | Creative Commons Attribution 4.0 notice for text |
| `NOTICE.md` | Which licence applies to which file. Third-party terms, including ProQuest TDM Studio |
| `CITATION.cff` | How to cite this project |
| `ai-disclosure/` | A log of all AI use in the project |
| `docs/` | Method, codebook, prompts, sources, data dictionary, run log, legal event table |
| `scripts/` | Python scripts that clean, sample and check result files |
| `notebooks/` | Code for the TDM Studio Workbench notebook |
| `data/` | Local data folder. The repository holds only its README. |

## Data

This repository does not hold article text. The TDM Studio terms permit export of derived data only. Derived data are summaries and factual extracts that cannot replace the full text.

The repository does not hold the result files from TDM Studio at this time. A result file holds document metadata and GPT codes, one row for each document. Release of these files needs a separate decision. See [data/README.md](data/README.md).

To read an article, open its ProQuest URL (`https://www.proquest.com/docview/<GOID>`). Access needs a ProQuest subscription.

## Requirements

- Python 3.9 or later. The scripts use the Python standard library only.
- Access to ProQuest TDM Studio, for new runs only.

## Use the scripts

Clean a result file:

```
python3 scripts/summarize_run.py data/raw/RUN_ID/RESULTS.csv --clean-out data/processed/RUN_ID/clean.csv --report data/processed/RUN_ID/report.md
```

Draw a sample for hand coding:

```
python3 scripts/make_audit_sample.py data/processed/RUN_ID/clean.csv --n 200 --min-per-code 30
```

Calculate agreement:

```
python3 scripts/agreement.py BLIND_SHEET.csv KEY.csv
```

## Terms

Historical and hostile terms for trans persons occur in queries, label names and code values. The project uses them as data only. They are in quotation marks. The project's own text uses current terms: trans person, transgender, trans woman, trans man.

## Limits

- Optical character recognition (OCR) errors occur in scanned newspapers. Label counts before the 1980s are minimum values.
- A label search cannot find coverage that uses no label.
- GPT can read period vocabulary as hostility.
- The core panel has five national newspapers and one Missouri newspaper.
- Some legal events occur in the same year.
- The dataset uses LABELS AND LEGAL. Thus, label counts describe legal coverage only, not all coverage that uses a label.
- The GPT codes are not validated. Each number that comes from GPT codes is machine coding data and is not human-reviewed.

## AI use

This project uses AI tools. The log in [ai-disclosure/ai-use-log.md](ai-disclosure/ai-use-log.md) records each use.

## Licence

- Code: MIT License. See [LICENSE](LICENSE).
- Text and documentation: CC BY 4.0. See [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md).
- Third-party material and ProQuest TDM Studio data: see [NOTICE.md](NOTICE.md).

## Author

Brianna R. Imm.
