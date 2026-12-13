# AI use log

Newest entry at the bottom. See [README.md](README.md) for the rules and the fields.

---

## AI-001

- **Date:** 2026-12-09
- **Tool:** Research Assistant, ProQuest TDM Studio. Model name and version not known.
- **Task:** Run 1. The tool coded each document in the dataset "Trans lawyers in the news" (41,020 documents). The prompt was: "based on this document, respond with a yes or no answer on whether the document addresses a trans person practicing law".
- **Human role:** The author made the dataset, wrote the prompt and started the run.
- **Output:** One result file with 40,576 coded rows. 444 documents have no result.
- **Status:** Not validated. The codes are unvalidated run output.

## AI-002

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Method design. Claude helped to write the project rules, the scope decisions, the label map, the codebook (five relevance codes), the prompts and the legal event table. Claude also wrote the Python scripts in `scripts/` and the notebook code in `notebooks/`.
- **Human role:** The author made all scope decisions. The author checked the legal event table at the year level.
- **Output:** The project method documents and the scripts.
- **Status:** Reviewed by the author. The day-level dates in `docs/events.csv` come from Claude's general knowledge. The author has not checked them yet.

## AI-003

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Claude cleaned the Run 1 result file with `scripts/summarize_run.py`. The script made the codes uniform. It marked non-United States publishers, repeat title-and-date rows and noise titles.
- **Human role:** The author supplied the result file. The cleaning rules come from the project rules, which the author approved.
- **Output:** A clean file, `run1_clean.csv` (local only). Of 40,576 rows, 19,279 rows remain after cleaning. Filters: 16,708 rows not from a United States publisher; 5,370 repeat rows; 1,179 noise titles (a row can have more than one flag).
- **Status:** Done. On 2026-12-12 Claude ran the script again on the same file. The new clean file is identical to the first.

## AI-004

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Claude cleaned the citation list of the Run 1 dataset with the same filters.
- **Human role:** The author supplied the citation list.
- **Output:** A clean file, `citation_clean.csv` (local only). Of 41,018 rows, 19,439 rows remain.
- **Status:** Done.

## AI-005

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Claude added the label `gender_critical` (search strings "gender critical", "gender-critical"; 2020s era) to the label map.
- **Human role:** The author decided to add the label. This decision changes the scope. The change is logged.
- **Output:** A new row in the label map. Datasets made before this change do not include the label.
- **Status:** Done.

## AI-006

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude made the structure of this repository. Claude wrote the first versions of `README.md`, `NOTICE.md`, `LICENSE-CC-BY-4.0.md`, `CITATION.cff`, `.gitignore`, the files in `ai-disclosure/`, `docs/` and `data/README.md`. Claude copied the scripts and the notebook code into the repository.
- **Human role:** The author gave the structure and the licence choices. The author reviews all files before each commit.
- **Output:** The files listed above.
- **Status:** Draft. Waiting for review by the author.

## AI-007

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Corrections and additions to earlier entries.
  - AI-001: the "GPT settings" panel of the dataset shows the model and settings: gpt-4o-mini, temperature 0.1, top-p 1. The model version is not shown.
  - AI-002: the author confirms that Claude wrote the Python scripts in `scripts/` and the notebook code in `notebooks/`.
  - Claude added the GPT settings, the export limits and a prompt guidance source to `docs/method.md`, `docs/prompts.md` and `docs/run-log.csv`.
- **Human role:** The author read the GPT settings in TDM Studio and confirmed the AI-002 statement.
- **Output:** Changes to the files listed above.
- **Status:** Draft. Waiting for review by the author.

## AI-008

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude compared the author's prompt P2.1 with P2 and recorded the change. Claude wrote format rules for future Research Assistant prompts. Claude added facts from screenshots of the TDM Studio manual to `docs/method.md`.
- **Human role:** The author changed P2 to P2.1 so that the Research Assistant accepts it. The author supplied the manual screenshots.
- **Output:** Changes to `docs/prompts.md`, `docs/run-log.csv` and `docs/method.md`.
- **Status:** Draft. Waiting for review by the author.

## AI-009

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude read 32 screenshots of the ProQuest TDM Studio publication-title picker. Claude recorded each title, ProQuest ID, date range, source type, subject and full-text status. Claude compared the list with the planned sources and identified coverage gaps.
- **Human role:** The author searched the picker and made the screenshots. The author reported that Missouri Lawyers Media is not in the picker.
- **Output:** `docs/sources.md` and `docs/publication-sources.csv` (106 ProQuest titles for 28 planned titles).
- **Status:** Draft. The author must check the values against the picker, because Claude read them from images.

## AI-010

- **Date:** 2026-12-12
- **Tool:** Research Assistant, ProQuest TDM Studio (gpt-4o-mini, temperature 0.1, top-p 1).
- **Task:** Run R02-test. The tool coded each document in the dataset "test-200" with prompt P2.1 (five relevance codes).
- **Human role:** The author made the dataset, changed the prompt so that the tool accepts it, and started the run.
- **Output:** One result file with 198 coded rows.
- **Status:** Not validated. The codes are unvalidated run output.

## AI-011

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude cleaned the R02-test result file with `scripts/summarize_run.py`. Claude recorded prompt P2.2, which the author used for the full Run 2, and updated the run log.
- **Human role:** The author supplied the result file and the prompt text.
- **Output:** A clean file and a report (local only). Of 198 rows, 93 rows remain after cleaning. Changes to `docs/prompts.md` and `docs/run-log.csv`.
- **Status:** Draft. Waiting for review by the author.

## AI-012

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude recorded a query test of the LABELS query in `docs/method.md`, from a screenshot of the dataset builder.
- **Human role:** The author ran the search and selected the sources.
- **Output:** A new section 3.1 in `docs/method.md`.
- **Status:** Draft. Waiting for review by the author.

## AI-013

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude recorded a filter test of the LEGAL filter in `docs/method.md` section 3.1, from a screenshot of the dataset builder.
- **Human role:** The author ran the search and selected the sources.
- **Output:** A new row in the query-test table.
- **Status:** Draft. Waiting for review by the author.

## AI-014

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude recorded a query test of the LABELS query without "GLBT" and "LGBT" in `docs/method.md` section 3.1, and calculated the difference from the full LABELS query.
- **Human role:** The author ran the search.
- **Output:** A new row in the query-test table.
- **Status:** Draft. Waiting for review by the author.

## AI-015

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude recorded two query tests of LABELS AND LEGAL (with and without "GLBT" and "LGBT") in `docs/method.md` section 3.1, and calculated the difference.
- **Human role:** The author ran the searches.
- **Output:** Two new rows in the query-test table.
- **Status:** Draft. Waiting for review by the author.

## AI-016

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude wrote the LABELS AND LEGAL query with "gender critical". Claude recorded the decision to use one dataset, `legal-core`, and its effects on the method, in `docs/method.md`, `docs/run-log.csv` and `README.md`.
- **Human role:** The author decided the scope change, made the dataset and started the export.
- **Output:** Section 3.1 of `docs/method.md`, a new run-log row (R03), a new limit in `README.md`.
- **Status:** Draft. Waiting for review by the author.

## AI-017

- **Date:** 2026-12-12
- **Tool:** Research Assistant, ProQuest TDM Studio (gpt-4o-mini, temperature 0.1, top-p 1).
- **Task:** Run 2. The tool coded each document in the dataset "Trans lawyers in the news" with prompt P2.2 (five relevance codes).
- **Human role:** The author wrote the prompt and started the run.
- **Output:** One result file with 40,575 coded rows.
- **Status:** Not validated. The codes are unvalidated run output.

## AI-018

- **Date:** 2026-12-12
- **Tool:** An AI assistant. The author must add the tool name.
- **Task:** The assistant checked rows 1 to 114 of the R02-test result against the ProQuest pages. It suggested a code for each row and listed error patterns and open questions.
- **Human role:** The author asked for the review. The author makes the final call on each code.
- **Output:** `docs/reviews/r02-test-review.md`.
- **Status:** The suggested codes are not hand codes and are not validated.

## AI-019

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude cleaned the Run 2 result file with `scripts/summarize_run.py` and drew a blind audit sample with `scripts/make_audit_sample.py`. Claude added the R02-test review to `docs/reviews/` and its open questions to `docs/codebook.md`. Claude updated the run log.
- **Human role:** The author supplied the result file and the review.
- **Output:** A clean file, a report and an audit sample of 233 rows (local only). Changes to `docs/codebook.md`, `docs/run-log.csv` and `data/README.md`.
- **Status:** Draft. Waiting for review by the author. Run 2 codes are not validated until the author hand-codes the sample.

## AI-020

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Correction to AI-018. The AI assistant in AI-018 is Claude (Anthropic). The author confirmed the suggested codes in the review.
- **Human role:** The author gave the tool name and confirmed the coding.
- **Output:** This entry and a changed note at the top of `docs/reviews/r02-test-review.md`.
- **Status:** The review codes are confirmed by the author, but they are not a blind validation sample, because the GPT codes were visible during the review.

## AI-021

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude recorded the author's decision not to audit the GPT codes for the blog article. Claude changed `docs/method.md`, `README.md` and `docs/run-log.csv`. Claude changed `notebooks/label_count_notebook.py` to agree with the version of the author in the Workbench.
- **Human role:** The author made the decision and gave the notebook changes.
- **Output:** Section 6.1 in `docs/method.md`, a new limit in `README.md`, a note on R02 in `docs/run-log.csv` and a changed notebook.
- **Status:** The GPT codes of all runs are machine coding data and are not human-reviewed. This entry replaces the "waiting for hand coding" status in AI-017 and AI-019.

## AI-022

- **Date:** 2026-12-12
- **Tool:** ProQuest TDM Studio Research Assistant (OpenAI GPT model).
- **Task:** The tool coded the documents of the dataset legal-core-voices (95,394 documents) with prompt P3.1. P3.1 has six fields: relevance, centrality, stance, frame, voice and names. The screen showed "50,000 of 95394 docs". Thus, the tool can possibly code only 50,000 documents. This is not confirmed.
- **Human role:** The author started the run. Claude (Anthropic) wrote the P3 text before this run. The author put it into one paragraph.
- **Output:** Run R03. The result file is not available yet.
- **Status:** No small test run. No audit (see AI-021). The codes are machine coding data and are not human-reviewed.

## AI-023

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude copied prompt P3.1 from a screenshot into `docs/prompts.md` and compared it with P3. Claude added R03 to `docs/run-log.csv` and a line to the change list in `docs/method.md`.
- **Human role:** The author supplied the screenshot.
- **Output:** Changes to `docs/prompts.md`, `docs/run-log.csv` and `docs/method.md`.
- **Status:** Draft. Waiting for review by the author.

## AI-024

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Correction to AI-022. The limit of 50,000 documents is confirmed. The Research Assistant codes a maximum of 50,000 documents of a dataset in one run. R03 codes 50,000 of 95,394 documents. How the tool selects the documents is not known. Claude recorded this in `docs/method.md` (section 1.2), `docs/prompts.md` and `docs/run-log.csv`.
- **Human role:** The author confirmed the limit.
- **Output:** Changes to the three files above.
- **Status:** Draft. Waiting for review by the author.

## AI-025

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude made a table of label shares for 5-year periods and a chart from the label-count export of legal-core-voices. Claude recorded the counts and their limits in `docs/method.md` (section 3.4). Claude changed the text tags in `notebooks/label_count_notebook.py` to agree with the Workbench version (`Text`, `HiddenText`, `AbsText`).
- **Human role:** The author ran the notebook in the Workbench and exported the counts.
- **Output:** `label_share_5yr.csv` and `label_curve_5yr.png` (local only). Changes to `docs/method.md`, `data/README.md` and the notebook.
- **Status:** The counts come from pattern matches, not from AI coding. Shares before 1965 rest on few documents.

## AI-026

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude cleaned the R03 result file (prompt P3.1, six fields) and wrote a report. Claude removed 43 rows with no valid relevance code and removed title+date repeats. Claude compared the coverage of the 50,000-document limit by decade with the full dataset.
- **Human role:** The author supplied the result file.
- **Output:** `r03_clean.csv` and `r03_report.md` (local only). Changes to `docs/run-log.csv` and `data/README.md`.
- **Status:** No audit (see AI-021). All R03 numbers are machine coding data and are not human-reviewed.

## AI-027

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5 and Claude Fable 5.2), Anthropic.
- **Task:** Claude wrote a plan for the blog post from the answers of the author. Claude checked the 23 day-level dates in `docs/events.csv` against published pages and filled the column `date_checked`. No date changed.
- **Human role:** The author answered the plan questions, approved the plan and approved the list of nine events for comparison.
- **Output:** Changes to `docs/events.csv` and `docs/method.md`.
- **Status:** Most source pages for the dates are secondary sources.

## AI-028

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** Claude wrote analysis scripts for the blog post and ran them on the local derived data (R03 codes and label counts). The scripts calculate label shares, frame shares by decade, event windows of 180 days with 95% bootstrap intervals, and checks on the frame result. Claude made one chart and three interactive HTML pages from the results.
- **Human role:** The author selected the scope of the analysis and the interactive elements.
- **Output:** `drafts/blog-post/analysis/`, `drafts/blog-post/embeds/`, `drafts/blog-post/figures/` (local only, git-ignored).
- **Status:** No audit (see AI-021). All numbers from GPT codes are machine coding data and are not human-reviewed.

## AI-029

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** Claude wrote the first version of these parts of the blog post: the method text, the limits, the tables, the captions, the footnotes and the sentences that state each number. Claude wrote notes for the parts that the author drafts. Claude did not write the opening, the interpretation or the end.
- **Human role:** The author decided which parts Claude drafts. The author drafts the opening, all interpretation and the end, and reviews all text.
- **Output:** `drafts/blog-post/trans-legal-history-press-data.md`, `drafting-notes.md`, `publication-sheet.md`, `number-check.md` (local only, git-ignored).
- **Status:** Draft. Some footnotes have a flag "not verified". The author must resolve each flag before publication.

## AI-030

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** Claude read the 22 PDF files of secondary literature in the local folder `trans-legal-history-journal-articles/` (20 different works). For each work, Claude read the abstract, the introduction, the structure and the conclusion, and searched for passages on labels, the press and the legal events. Claude did not read each page. Claude wrote a review that compares the works with the blog post draft and gives 16 suggestions for the post. Claude also ran two preliminary checks on the local derived data: label shares for the LGBTQ press and for the core newspapers, and a keyword search of the titles of crime-frame documents.
- **Human role:** The author collected the works and asked for the review. The author decides which suggestions to use and writes all interpretation.
- **Output:** A review document outside the repository. No change to the blog post draft, the scripts or the data. No article text is in a tracked file.
- **Status:** The two checks are not in the analysis script or the number check. The citations and the facts from the works are not verified against the page. Numbers from GPT codes are machine coding data and are not human-reviewed.

## AI-031

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** The author wrote the commentary of the blog post. Claude put the author's text in the post file and proposed wording and edits for some passages from the author's notes. On the author's instruction, Claude removed the summary box, changed the list of limits to one paragraph, and added the author's note that a split of the dataset by date could get around the limit of 50,000 documents. Claude also made a preview of the draft on the author's blog (an unpublished draft).
- **Human role:** The author wrote the notes and the commentary. The author accepted, changed or rejected each proposal and decided the final text. The commentary in the published post is the author's text.
- **Output:** A draft post file (local only, git-ignored). No change to the scripts or the data. No article text is in a tracked file.
- **Status:** Complete. Numbers from GPT codes are machine coding data and are not human-reviewed.

## AI-032

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** Claude read the final version of the blog post and compared it with the tables and the number check. Claude checked the citations in the footnotes against published pages (Federal Register, Supreme Court, state legislatures, SCOTUSblog, the Missouri governor's office) and gave the author the corrected footnote text. Claude wrote the credit line and the alternative text for the header image. Claude prepared the repository for public release: an update of `README.md`, `scripts/README.md` and `CITATION.cff`; the blog-post scripts in `scripts/blog-post/`; and removal of the document-level review log from `docs/reviews/r02-test-review.md`.
- **Human role:** The author selected the image, made each edit in the post and decided the final text. The author commits and publishes the repository.
- **Output:** The files named above. No article text and no document-level data is in a tracked file of this version.
- **Status:** Not verified: the legislature number of the Idaho citation, and the page numbers of the bound session laws. An earlier commit holds the review log with document IDs and titles.
