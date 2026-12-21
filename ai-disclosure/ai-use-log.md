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

## AI-033

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** Claude sent the author 11 questions on the findings of the literature review (AI-030). From the answers of the author, Claude wrote a new version of the blog post (v3). Claude wrote the footnotes to the secondary literature, one new table (label shares for the queer press and the core newspapers), the list of query gaps and the reading list. Claude also wrote the sentences that put the notes of the author into the text. Claude wrote `literature_checks.py` and ran it on the local derived data. Claude checked each fact from the secondary literature against the page of the PDF, and one newspaper headline against the live page.
- **Human role:** The author answered each question, decided which findings go into the post and gave the wording for the commentary. The author reviews and rewrites all new commentary.
- **Output:** `drafts/blog-post/trans-legal-history-press-data-v3-articles.md`, `drafts/blog-post/analysis/literature_checks.py`, `drafts/blog-post/analysis/out/lit_*.csv`, additions to `drafts/blog-post/number-check.md` (local only, git-ignored).
- **Status:** Draft. The new commentary sentences are a first version from the notes of the author. One case citation (Peipho v. Peipho) is not checked against the reporter. Numbers from GPT codes are machine coding data and are not human-reviewed.

## AI-034

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** The author approved v3 of the blog post (AI-033). Claude put the v3 changes into the Markdown of the live post from the blog editor and kept the image and the three embeds. Claude corrected seven errors of grammar and punctuation and gave the author a list of them. On the instruction of the author, Claude changed each bare web address in the footnotes to linked text. Claude also put the same text in the draft file of the private blog repository and updated one test for the new title.
- **Human role:** The author approved v3, asked for the grammar check and pastes the file into the blog editor. The author decides the final text.
- **Output:** `drafts/blog-post/trans-legal-history-press-data-v3-paste.md` (local only, git-ignored). No change to the scripts or the data. No article text is in a tracked file.
- **Status:** Complete. One case citation (Peipho v. Peipho) is not checked against the reporter. Numbers from GPT codes are machine coding data and are not human-reviewed.

## AI-035

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude made a word cloud of the labels for the section "The words the press used to talk about trans people". Claude wrote `make_wordcloud.py`. The script uses the exact string-match label counts, not GPT codes. It makes one panel for each of four eras. The size of a word grows with the number of documents in the era that use it. Claude also wrote the alt text, the caption and the place in the post for the image.
- **Human role:** The author asked for the figure and decides if and where it goes in the post.
- **Output:** `drafts/blog-post/figures/label-wordcloud-eras.png`, `drafts/blog-post/figures/label-wordcloud-eras-counts.csv`, `drafts/blog-post/figures/label-wordcloud-insert.md`, `drafts/blog-post/analysis/make_wordcloud.py` (local only, git-ignored).
- **Status:** Draft, for review by the author. The 103 matches for "trans woman" or "trans man" in 1950 to 1979 are not checked.

## AI-036

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude did a copy edit of the final Markdown of the blog post from the blog editor. Claude compared the text with v3 (AI-034) to find the new parts, and checked the new numbers (the word cloud alt text and the two bar charts) against the analysis outputs. Claude made 22 small edits for clarity and grammar, changed straight quotes and apostrophes in the prose to curly marks, removed three em dashes, and removed one list of query gaps that occurred two times. Claude also put the same text in the draft file of the private blog repository.
- **Human role:** The author wrote the new text, asked for the copy edit and decides the final text. The author pastes the file into the blog editor.
- **Output:** `drafts/blog-post/trans-legal-history-press-data-final-paste.md` (local only, git-ignored). No change to the scripts or the data. No article text is in a tracked file.
- **Status:** Complete. Numbers from GPT codes are machine coding data and are not human-reviewed. The statement "Use of AI in this project" in the post does not name the drafting and editing help in AI-031, AI-033, AI-034 and this entry. The author decides that wording.

## AI-037

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** On the request of the author, Claude put the new figure blocks of the blog into the final Markdown of the post (AI-036). Claude changed the label curve image to a line chart block, and added a line chart (core newspapers and queer press), a dot plot (civil-rights frame before and after each event), a stacked bar chart (stance by decade) and a row of four numbers. Each value comes from a table or a sentence of the post. Claude made five tables sortable and made one image and the three interactive elements wide. Claude changed the style of the three interactive pages and of `build_embeds.py` to the new look of the blog (white page, Libre Franklin). Claude wrote the captions, subtitles and notes of the new blocks from words of the post. No sentence of the post is changed.
- **Human role:** The author gave the list of new blocks and the instruction not to change the text. The author reviews the blocks, publishes the pages and pastes the file into the blog editor.
- **Output:** `drafts/blog-post/trans-legal-history-press-data-features-paste.md`, `drafts/blog-post/embeds-v2/` (local only, git-ignored), `scripts/blog-post/build_embeds.py` (style values only).
- **Status:** For review by the author. Numbers from GPT codes are machine coding data and are not human-reviewed.

## AI-038

- **Date:** 2026-12-13
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** On the request of the author, Claude made the two static figures of the post again in the new look of the blog (white page, Libre Franklin, blue for "transgender", pink for "transsexual", grey for the other labels). Claude changed `make_figure.py` and `make_wordcloud.py` for this. The data and the counts are the same. In the word cloud, the positions of the words changed with the font: "nonbinary" (2 documents, 1950 to 1979) is now shown, and "gender identity disorder" (32 documents, 1980 to 1999) is now too small to show.
- **Human role:** The author asked for the new images and uploads them in place of the old files.
- **Output:** `drafts/blog-post/figures-v2/label-curve-5yr.png`, `drafts/blog-post/figures-v2/label-wordcloud-eras.png` and its counts file (local only, git-ignored), `scripts/blog-post/make_figure.py`.
- **Status:** For review by the author. The figures use string-match counts, not GPT codes.

## AI-039

- **Date:** 2026-12-15
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude proposed legal angles for a law review article from the project data. The author chose "law of the label". Claude checked candidate corpora on the web (CourtListener bulk data, Caselaw Access Project, LegiScan, ConvoKit Supreme Court corpus, BYU SCOTUS corpus) and wrote an article prospectus.
- **Human role:** The author chose the angle, gave the ProQuest database list and the target journal, and reviewed the prospectus.
- **Output:** Prospectus as a Claude Doc (not in the repo).
- **Status:** Superseded by AI-040 and AI-043.

## AI-040

- **Date:** 2026-12-16
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude divided the project into two articles. Part 1 (data mining, no GPT codes) has a new prospectus with the author's notes (position from the party of the appointing president, a hand code of law direction, the marker dictionary, H5 as a synthesis of H2 and H3). Part 2 (GPT model as a measure) has a separate plan that is on hold.
- **Human role:** The author decided the split and the content of each part, and wrote the notes that Claude put into the documents.
- **Output:** Part 1 prospectus and Part 2 plan as Claude Docs (not in the repo).
- **Status:** For review by the author.

## AI-041

- **Date:** 2026-12-16
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude made a step tracker for Part 1 (a Claude Sheet with instructions, reasons and completion conditions for each step) and a kanban board in Markdown. Claude answered questions on the ConvoKit download, the bulk download of court data, Google Colab and the run time on the local machine.
- **Human role:** The author fixed the final corpora, corrected the scope (regulations are part of ProQuest Congressional), and asked for the board format.
- **Output:** Tracker (Claude Sheet) and `law-of-the-label-part1-kanban.md` (project files, not in the repo).
- **Status:** Superseded in part by AI-043.

## AI-042

- **Date:** 2026-12-16
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude read the comments that the author wrote in the tracker and the prospectus, and did what each comment asked. Changes: the Caselaw Access Project and LegiScan are removed; court opinions come from COLD Cases (CourtListener on Hugging Face); state bills come from the Trans Legislation Tracker list; H6 is the lead hypothesis; the common-cause check is firm; steps on dataset slots, disk space, CourtListener terms and the database picker are removed. The tracker has 78 steps now. Claude made the kanban board again.
- **Human role:** The author wrote the instructions as comments in the two documents.
- **Output:** Tracker, prospectus and kanban board (not in the repo).
- **Status:** For review by the author.

## AI-043

- **Date:** 2026-12-16
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude wrote the Part 1 kit: `docs/part1/protocol.md` (draft 1.0), `label-map.csv` (version 1.0 draft, with the query-gap labels), `marker-dictionary.csv` (skeleton), the corpus register and run log (headers), templates (Supreme Court case list, state bills, justices, first use, precision, ProQuest totals), `data-dictionary.md` (skeleton), `scripts/part1/part1_lib.py` (count code for TDM Studio and the local machine), `test_part1_lib.py` (20 test sentences), `cold_count.py` (count of COLD Cases with checkpoints), `part1_analysis.py` (shares, crossover, midpoint, Toda-Yamamoto test, break year, Wilson intervals), `requirements.txt`, and the notebooks `notebooks/part1/data-collection.ipynb` and `notebooks/part1/local-data-processing.ipynb`. Claude tested the code on small sample files that Claude made (not real data): 20 of 20 test sentences pass. Download, ConvoKit and judge-file cells need the network and were not run.
- **Human role:** The author asked for the files and the notebook names, and decides the protocol, the patterns and the in-scope labels at the freeze (steps P0-02, P0-06, P0-07).
- **Output:** The files above (not committed).
- **Status:** For review by the author. No real data was counted.

## AI-044

- **Date:** 2026-12-16
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** On the request of the author, Claude wrote a research guide in HTML for phases 0 to 6: the dataset queries in copy boxes, the notebook code in copy boxes, the local Jupyter setup that mirrors the TDM Studio environment, and checklists for each step.
- **Human role:** The author asked for the guide and its features.
- **Output:** `docs/part1/research-guide.html` (not committed).
- **Status:** For review by the author. The queries must be tested in TDM Studio before the datasets are built.

## AI-045

- **Date:** 2026-12-20
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** On the request of the author, Claude made the Part 1 setup final. (1) Protocol: Claude read `docs/part1/protocol.md` and made small changes (section 4.1 for court opinions through the CourtListener API, a search-check rule, a note on the partial year 2026, a change-log row) and set it to version 1.0 final. (2) Claude set the header of `label-map.csv` to frozen 1.0 and of `marker-dictionary.csv` to final 1.0. No pattern was changed. (3) The author decided that court opinions come directly from the CourtListener API. Claude wrote `scripts/part1/cl_api.py` (search queries, response cache, request budget) and `docs/part1/courtlistener-queries.csv` (one query for each label and marker), and changed the three notebooks, the data dictionary and the research guide to this design. The earlier script for a copy of the data on another site was removed from the kit. (4) Claude wrote skeleton record files in `docs/part1/` (README, datasets, search log, totals, notebook tags, API fields, first use, justices, votes, law-direction rule, recall notes, Tracker correspondence, number check). (5) Claude updated the article tracker, the kanban file and the prospectus.
- **Human role:** The author reviewed and approved the label map and the marker dictionary, decided that the protocol and the plan are final, decided the CourtListener API route, and reviews the commit before the push.
- **Output:** The files above. Checks: `test_part1_lib.py` passes (20 of 20). The notebooks ran on synthetic data with a simulated API. No request was made with the new code to the real API, and no real data was counted. One test search was made through a CourtListener connector to read the response fields.
- **Status:** For review by the author. Because of the request limits, the court counts come from the CourtListener search index and not from a full-text count: the search check (step P4-01) must confirm that the queries and the label-map patterns agree.

## AI-046

- **Date:** 2026-12-20
- **Tool:** Claude (Claude Fable 5.2), Anthropic, with the Claude in Chrome extension.
- **Task:** On the request of the author, Claude made the three Part 1 datasets in the TDM Studio dataset builder through the browser of the author: `womens-studies-labels` (82,905 documents), `congress-labels` (1,683 documents) and `press-legal-v2` (104,790 documents). Claude typed the queries of the research guide, set the database and the date filter (1950-01-01 to 2026-12-31), and submitted each dataset. For `press-legal-v2`, Claude put the publication titles in the query with `PUBID()` (the 106 ProQuest IDs in `docs/publication-sources.csv`) and did not use the title picker. Claude recorded the queries and counts in `docs/part1/datasets.md`.
- **Human role:** The author asked for the datasets and decided the queries, the sources and the dataset names.
- **Output:** Three datasets in TDM Studio; `docs/part1/datasets.md` (not committed).
- **Status:** For review by the author. Claude did not read or export document text. The `congress-labels` results showed only Congressional hearings. The `PUBID()` title list was tested with one title only.

## AI-047

- **Date:** 2026-12-21
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** On the instruction of the author, Claude changed the court source of Part 1. COLD Cases (the Harvard Library Innovation Lab export of CourtListener data on Hugging Face) is the first source: a new script, `scripts/part1/cold_cases.py`, counts the label-map patterns and the markers in the full text of each opinion, one data file at a time, with checkpoints. The CourtListener API is the second source: `scripts/part1/cl_api.py` collects only the opinions filed after the last full month of COLD Cases (with a 12-month overlap), and an API row is kept only if COLD Cases does not have the decision. Claude changed the three notebooks (sections 2, 4, 5, 6, 12, 13, 15 and 18 of `local-data-processing.ipynb`), `requirements.txt` (adds `pyarrow` and `huggingface_hub`), the protocol (version 1.1, with a change-log row), the data dictionary, the folder index and the research guide. Claude used the notebooks of the author in a different folder as the example for the COLD Cases access pattern.
- **Human role:** The author decided the change of source and gave the example.
- **Output:** The files above (not committed). Checks: `test_part1_lib.py` passes (20 of 20). The new code ran on synthetic data files and a simulated API: the fast filter and a full count of each text gave the same 1,064 opinions with a label.
- **Status:** For review by the author. Claude did not run the code on a real COLD Cases file or make a request to the real API. Not verified: the real column layout of COLD Cases (for example the author identifier), the run time, the `filed_after` date filter of the API, and the default status filter of the API search. The tests used pandas 3.0, and the environment of the author has pandas 2.3.

## AI-048

- **Date:** 2026-12-21
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** On the request of the author, Claude read the outputs of `local-data-processing.ipynb` (sections 0 to 9) and the data files in `data/processed/part1/`, and updated the records. Claude filled `docs/part1/scotus-trans-cases.csv` from the notes of the author: 33 candidate cases, 7 included. Claude added to each row the case details (docket number, dates, citation, ConvoKit case ID, CourtListener cluster ID, the side of the trans party) from the candidate tables, the three transcripts that the author gave, and public web pages. Claude put the three transcripts in `data/raw/scotus-transcripts/` (not in the repository) and changed cell 10.1 of the notebook: the three files are in `TRANSCRIPTS`, the count stops before the word index of the transcript, each advocate has a side code, and each justice has the ConvoKit speaker ID. Claude changed the protocol to version 1.2 (the ConvoKit corpus ends with the 2019 term, not 2023), the data dictionary, the folder index, the research guide, the tracker, the kanban board and the prospectus.
- **Human role:** The author ran the notebook, decided which cases are included and gave the reason for each decision, and supplied the three transcripts.
- **Output:** The files above (not committed). Check: Claude ran the new cell 10.1 on the three transcripts in a test folder: 55, 16 and 51 turns with an in-scope label. The author must run the cell in the notebook.
- **Status:** For review by the author. The author must check the columns `side_for_trans_party` and `citation`, the case names of the four candidates from oral argument, and the two decision dates of 2026. The cluster IDs of the three cases after 2023 are not yet known. An earlier copy of the research guide (AI-047) showed the step list of 20 Dec 2026; this copy shows the current list.

## AI-049

- **Date:** 2026-12-21
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** The author gave the transcript of 303 Creative LLC v. Elenis (No. 21-476, argued 5 Dec 2022). Claude put the file in `data/raw/scotus-transcripts/` (not in the repository), added it to `TRANSCRIPTS` in cell 10.1 of `local-data-processing.ipynb` with the side of each advocate, and updated the case list, the research guide, the tracker and the kanban board.
- **Human role:** The author supplied the transcript.
- **Output:** The files above (not committed). Check: a test run of cell 10.1 found 6 turns with a label of the label map in this transcript, and 0 uses of an in-scope label.
- **Status:** For review by the author. The author must run cell 10.1.

## AI-050

- **Date:** 2026-12-21
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** The author gave a list of 414 bills from the Trans Legislation Tracker (bills that passed or were vetoed, 2022 to 2026) and 278 bill texts as PDF files. Claude put the files in `data/raw/tlt/` (not in the repository) and made `tlt-bills.csv` in the column layout of notebook section 11 (state, year, bill number, title, category, status, source address, collection date, notes, and the outcome columns). Claude did not change a value of the list. Claude ran the count function on the titles and on the bill texts in a test folder, and updated the data dictionary, the research guide, the tracker and the kanban board.
- **Human role:** The author collected the list and the bill texts.
- **Output:** `data/raw/tlt/tlt-bills.csv` and the record files above (not committed). Test counts: 49 of 414 titles have a label of the label map (44 an in-scope label); 176 of the 278 bill texts have a label (165 an in-scope label).
- **Status:** For review by the author. The protocol counts bill titles only: the author decides whether the bill texts are counted. The author must run cell 11.1. The list has no bills before 2022 and no bills that failed. 86 bill texts that the list names were not supplied.

## AI-051

- **Date:** 2026-12-21
- **Tool:** Claude (Claude Fable 5.2), Anthropic.
- **Task:** The author decided to count the bill texts beside the bill titles. Claude wrote cell 11.2 of `local-data-processing.ipynb` (count of the full text of each bill with a PDF file; output `tlt_text_hits.csv` and `tlt_text_label_counts.csv`), added the series `state_bill_texts` to the master table (section 14) and to the lead-lag and law-direction cells of `analysis.ipynb`, and changed the protocol to version 1.3 (with a change-log row), the data dictionary, the folder index, the research guide, the tracker and the kanban board.
- **Human role:** The author made the decision on a choice of three options that Claude gave.
- **Output:** The files above (not committed). Check: a test run of cell 11.2 on the 278 PDF files found 277 usable texts (1 file is a scan with no text), 175 with a label and 164 with an in-scope label. The run took about 3 minutes.
- **Status:** For review by the author. The author must run cells 11.1 and 11.2. 136 of the 414 bills have no text file here, thus the text series covers 277 bills.
