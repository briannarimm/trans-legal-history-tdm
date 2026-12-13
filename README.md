# Trans legal history in the United States press

Status: complete for the blog post of December 2026. No more runs are planned at this time.

This project studies how the United States press writes about trans persons, from the 1950s to the present. It uses text and data mining (TDM) in ProQuest TDM Studio.

## Research question

How do the labels for trans persons and the tone of United States press coverage change together from the 1950s to the present? How do the labels and the tone move at major legal events?

Each era uses different words for trans persons. Thus, the label is a variable in the study. The label is also a search problem: one fixed query finds only one era.

## End product

The end product is a blog post with charts and interactive elements: "Analyzing how the news talks about trans issues: An experiment using ProQuest TDM Studio", <https://blog.briannaimm.com/posts/trans-legal-history-press-data>. The repository holds the method, the code and the documentation for that post.

The tone measure in the research question did not work: the model coded 95.2% of the relevant documents as neutral. The post reports this result as a failed measure.

## Scope

| Item | Decision |
| --- | --- |
| Period | 1 January 1950 to 12 December 2026 |
| Geography | United States publishers only |
| Sources | A core panel of six newspapers, plus comparison voices (Black press, LGBTQ press, opinion and religious magazines, Missouri press) |
| Labels | A fixed label map of search strings by era (see [docs/method.md](docs/method.md)) |
| Legal events | A fixed table of cases, statutes and executive actions (see [docs/events.csv](docs/events.csv)) |
| Dataset | `legal-core-voices`: 95,394 documents that have one or more labels and one or more legal words |
| Coding | Six fields for each document: relevance, centrality, stance, frame, voice and names (see [docs/prompts.md](docs/prompts.md)) |

## Method in short

1. Make a dataset in ProQuest TDM Studio from selected titles and a query (labels AND legal words).
2. Count labels by year and publication in a Workbench notebook (`notebooks/label_count_notebook.py`). Export the counts only.
3. Code documents with the TDM Studio Research Assistant (a GPT tool, model gpt-4o-mini). One prompt gives six fields for each document. The tool codes a maximum of 50,000 documents in one run.
4. Clean each result file with `scripts/summarize_run.py`. The script keeps United States publishers only. It marks repeat rows and noise items (advertisements, corrections, indexes).
5. Calculate label shares, frame shares and the comparisons near legal events with `scripts/blog-post/analyze.py`.

The project planned a hand-coded sample to validate the GPT codes (`scripts/make_audit_sample.py`, `scripts/agreement.py`). The author decided not to do this validation for the blog post. Thus, each number that comes from GPT codes is machine coding data and is not human-reviewed. See [docs/method.md](docs/method.md), section 6.1.

Each run has a row in [docs/run-log.csv](docs/run-log.csv). The full method is in [docs/method.md](docs/method.md).

## Status of the runs

| Run | Dataset and prompt | Status |
| --- | --- | --- |
| R01 | "Trans lawyers in the news" (41,020 documents), yes or no prompt | Complete. Not used in the blog post. |
| R02-test | A test dataset of 200 documents, five relevance codes | Complete. Not used in the blog post. |
| R02 | "Trans lawyers in the news", five relevance codes | Complete. Not used in the blog post, apart from one number on repeat rows. |
| R03 | `legal-core-voices` (95,394 documents), six fields | Complete. 49,680 answers, 46,970 rows after cleaning, 28,609 relevant. The blog post uses this run. |

No run is validated against hand codes.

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
| `scripts/blog-post/` | Python scripts that make the numbers, the figure and the interactive elements of the blog post |
| `notebooks/` | Code for the TDM Studio Workbench notebook |
| `data/` | Local data folder. The repository holds only its README. |

## Data

This repository does not hold article text. The TDM Studio terms permit export of derived data only. Derived data are summaries and factual extracts that cannot replace the full text.

The repository does not hold the result files from TDM Studio at this time. A result file holds document metadata and GPT codes, one row for each document. Release of these files needs a separate decision. See [data/README.md](data/README.md).

To read an article, open its ProQuest URL (`https://www.proquest.com/docview/<GOID>`). Access needs a ProQuest subscription.

## Requirements

- Python 3.9 or later. The scripts in `scripts/` use the Python standard library only. The scripts in `scripts/blog-post/` also need pandas, NumPy and Matplotlib.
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
- The Research Assistant coded 49,680 of the 95,394 documents. The tool has a limit of 50,000 documents for each run. How the tool selects the documents is not known.
- The stance (tone) measure did not work: 95.2% of the relevant documents have the code "neutral".
- The GPT codes are not validated. Each number that comes from GPT codes is machine coding data and is not human-reviewed.

## AI use

Two AI systems had a part in this project. The Research Assistant in TDM Studio (gpt-4o-mini) coded the documents. Claude (Anthropic) helped to design the method, wrote the scripts and the notebook code, cleaned the result files, and made the charts and the interactive elements for the blog post.

The log in [ai-disclosure/ai-use-log.md](ai-disclosure/ai-use-log.md) records each use.

## Licence

- Code: MIT License. See [LICENSE](LICENSE).
- Text and documentation: CC BY 4.0. See [LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md).
- Third-party material and ProQuest TDM Studio data: see [NOTICE.md](NOTICE.md).

## Author

Brianna R. Imm.
