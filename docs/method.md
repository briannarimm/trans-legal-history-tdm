# Method

Version 0.1, 2026-12-12. This document changes when the method changes. Each change gets a line in the change list at the bottom.

## 1. Platform

The project uses ProQuest TDM Studio. TDM Studio has two parts:

- The **Workbench**: datasets of articles and a Jupyter notebook environment. Article text stays in the Workbench.
- The **Research Assistant**: a GPT tool. It applies one prompt to each document in a dataset. It gives one answer for each document.

### 1.1 GPT settings

The "GPT settings" panel of the dataset shows these values (read on 2026-12-12):

| Setting | Value |
| --- | --- |
| Model | gpt-4o-mini |
| Temperature | 0.1 |
| Top-p | 1 |

A low temperature makes the answers more uniform. It does not make them fully repeatable. The run log records the settings for each run.

### 1.2 Export limits

These facts come from use of TDM Studio in this project:

- Each export of dataset metadata counts against a limit of 1,000,000 rows. Each export counts all rows of the dataset again. For example, one export of the Run 1 dataset counts 41,020 rows.
- The limit is for one week. It resets each Sunday at 11:59 PM. The time zone of the reset is not confirmed.
- The Research Assistant result file can be downloaded with no limit.

Exports of Workbench files have a separate limit of 15 MB for each week. The TDM Studio manual gives this limit (see section 1.3).

- A new Research Assistant run on a dataset needs deletion of the old run. The old result is then lost in TDM Studio. Thus, the author downloads the result file of each run before the next run.
- The Research Assistant codes a maximum of 50,000 documents of a dataset in one run. The screen shows "Analyzing full dataset (50,000 of 95394 docs)" for legal-core-voices. The author confirmed this limit on 2026-12-12. How the tool selects the 50,000 documents is not known.

### 1.3 Workbench facts from the TDM Studio manual

These facts come from the TDM Studio manual in the Workbench (read on 2026-12-12). The repository does not copy the manual.

| Topic | Fact |
| --- | --- |
| Export of Workbench files | Use the "Export Instructions" notebook in the "TDM Studio Manual" folder. Only analysis results within the terms of the Cooperation Agreement can be exported. |
| Export review | Each export starts an export-review process. After the review, an email gives a link to the files. The link is valid for two hours. |
| Export limit for Workbench files | 15 MB for each week. This limit is not the same as the 1,000,000-row limit for metadata exports. |
| Copy and paste | Copy and paste into TDM Studio and in TDM Studio is permitted. Copy and paste out of TDM Studio is not permitted. |
| Root folder | `/home/ec2-user/SageMaker/`. Save all files under this folder to prevent data loss. Datasets are in `/home/ec2-user/SageMaker/data/<dataset>/`, one XML file for each document. |
| Dataset transfer | A dataset is first on ProQuest servers. When its status is "Ready for Jupyter", it moves to the Workbench data folder. This can take several hours. |
| Instance shutdown | Notebook instances stop after 3 days with no use. Jobs continue after the notebook closes. For long jobs, open the Workbench every 1 to 2 days and save results to a file often. |
| Environments | Make a conda environment in a Terminal with `cenv python <name>` or `cenv R <name>`. Then select it as the notebook kernel. |
| Packages | Install packages from Anaconda repositories (for example conda-forge). For a package that is not on conda, upload its `tar.gz` file with the "Upload Instructions" notebook and install it from the file. |
| Uploads | Scripts and rights-cleared third-party data can be uploaded with the "Upload Instructions" notebook. |
| Large datasets | Process documents in batches. |

### 1.4 Prompt guidance

ProQuest refers users of the Research Assistant to this guide: OpenAI Help Center, "Best practices for prompt engineering with the OpenAI API", https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api (accessed 2026-12-12). The repository does not hold a copy of the guide.

Only derived data leaves TDM Studio: counts, codes and metadata.

## 2. Sources

Only United States publishers are in scope.

### 2.1 Core panel

Six newspapers with full text from before 1950 to the present:

- New York Times
- Washington Post
- Los Angeles Times
- Chicago Tribune
- Wall Street Journal
- St. Louis Post-Dispatch

Each newspaper has a historical file (scanned, with OCR) and a current file (text feed). [sources.md](sources.md) lists every ProQuest title, ID and date range. The St. Louis Post-Dispatch has no title for 1923-1987 in the picker. In the years where the two files overlap, the project counts the current file. The project uses the overlap years of the historical file to estimate OCR loss.

### 2.2 Comparison voices

| Voice | Titles |
| --- | --- |
| Black press | Chicago Defender, Pittsburgh Courier, The Call (Kansas City), St. Louis American |
| LGBTQ press | The Advocate, Windy City Times, Transgender Tapestry, Off Our Backs, GCN: Gay Community News, Gaysweek, Out, The Gay & Lesbian Review Worldwide, Lambda Book Report |
| Opinion and religious magazines | Commentary, National Review, New Republic, Christianity Today, Christian Century, Weekly Standard |
| Missouri | Springfield News-Leader, St. Joseph News-Press, Missouri Lawyers Media, Columbia Daily Tribune |

Missouri Lawyers Media is not in the publication-title picker. The runs are the record of which titles exist. If a run returns a title that the title list does not show, the project follows the run.

## 3. Label map

The label map is the search query and the first variable. Many of the terms are out of date or hostile. They are search strings and data values. They are not recommended usage.

| Era | Label ID | Search strings |
| --- | --- | --- |
| 1950s-1960s | `sex_change` | "sex change", "changed sex", "sex conversion", "sex-change operation" |
| | `impersonator` | "female impersonator", "male impersonator" |
| | `transvestite` | "transvestite" |
| | `jorgensen` | "Christine Jorgensen" (an anchor name, not a label) |
| 1960s-1980s | `transsexual` | "transsexual", "transsexualism" |
| | `sex_reassignment` | "sex reassignment" |
| | `gender_dysphoria` | "gender dysphoria" |
| | `gid` | "gender identity disorder" |
| 1990s-2000s | `transgender` | "transgender" |
| | `transgendered` | "transgendered" |
| | `gender_identity` | "gender identity" (not inside "gender identity disorder") |
| | `gender_expression` | "gender expression" |
| | `umbrella` | "GLBT", "LGBT" |
| 2010s | `trans_noun` | "trans woman", "trans man", "trans women", "trans men" |
| | `cisgender` | "cisgender" |
| | `nonbinary` | "nonbinary", "non-binary" |
| | `gender_nonconforming` | "gender nonconforming", "gender non-conforming" |
| | `bathroom_bill` | "bathroom bill" |
| | `preferred_pronouns` | "preferred pronouns" |
| 2020s | `gender_affirming_care` | "gender-affirming care", "gender affirming care" |
| | `biological_sex` | "biological sex", "biological male" |
| | `gender_ideology` | "gender ideology" |
| | `transgenderism` | "transgenderism" |
| | `detransition` | "detransition", "detransitioner" |
| | `sex_based_rights` | "sex-based rights" |
| | `gender_critical` | "gender critical", "gender-critical" (added 2026-12-12) |

### 3.1 The dataset legal-core

Decision of the author, 2026-12-12: the study uses one dataset, `legal-core`. It replaces the three planned datasets `labels-core`, `legal-core` (core panel only) and `legal-voices`.

| Item | Value |
| --- | --- |
| Dataset name | legal-core |
| Titles | All planned sources: core panel and comparison voices (see [sources.md](sources.md)) |
| Query | LABELS AND LEGAL. LABELS includes "GLBT", "LGBT" and "gender critical". |
| Date range | 1950-01-01 to 2026-12-12 |
| Documents | 95,394 |
| Status | Saved. Metadata export in progress (2026-12-12). |

Query text:

```
("sex change" OR "changed sex" OR "sex conversion" OR "female impersonator" OR "male impersonator" OR transvestite* OR "Christine Jorgensen" OR transsexual* OR "sex reassignment" OR "gender dysphoria" OR "gender identity disorder" OR transgender* OR "gender identity" OR "gender expression" OR GLBT OR LGBT OR "trans woman" OR "trans man" OR "trans women" OR "trans men" OR cisgender OR nonbinary OR "non-binary" OR "gender nonconforming" OR "bathroom bill" OR "preferred pronouns" OR "gender-affirming care" OR "biological sex" OR "biological male" OR "gender ideology" OR detransition* OR "sex-based rights" OR "gender critical") AND (court OR judge OR lawsuit OR ruling OR statute OR bill OR ordinance OR legislature OR "birth certificate" OR "name change" OR marriage OR discrimination OR "Title VII" OR "Title IX" OR "equal protection")
```

ProQuest reads a hyphen as a space. Thus, "gender critical" also finds "gender-critical".

Effects of this decision:

- The label curve measures labels in legal coverage only. It does not measure all coverage that uses a label. For comparison, the LABELS query alone found 168,177 documents for the same sources and dates (section 3.2).
- The analysis separates the core panel and the comparison voices by publication title.
- One metadata export of this dataset counts about 95,394 rows, or about 9.5% of the weekly limit of 1,000,000 rows.

### 3.2 Query tests

A query test is a search in the dataset builder. It does not make a dataset. The result count helps to plan the dataset size.

| Date | Query | Sources | Date range | Documents | Notes |
| --- | --- | --- | --- | --- | --- |
| 2026-12-12 | LABELS (all labels before 2026-12-12) | All planned sources selected | 1950-01-01 to 2026-12-12 | 168,177 | The builder shows "Max 2 mln documents" for one dataset. The header of the screen reads "You are searching all databases". The query does not include "gender critical" or "gender-critical". |
| 2026-12-12 | LEGAL filter only (filter test) | All planned sources selected | 1950-01-01 to 2026-12-12 | 18,862,665 | More than the 2 million maximum for one dataset. The filter alone cannot make a dataset. The plan uses LABELS AND LEGAL for datasets B and C. The header of the screen reads "You are searching all databases". |
| 2026-12-12 | LABELS without "GLBT" and "LGBT" (test) | All planned sources selected | 1950-01-01 to 2026-12-12 | 144,722 | 23,455 fewer documents than the full LABELS query (13.9%). These documents match only the umbrella terms. The label map does not change. |
| 2026-12-12 | LABELS AND LEGAL (test) | All planned sources selected | 1950-01-01 to 2026-12-12 | 95,387 | The planned query for datasets B and C. Does not include "gender critical" or "gender-critical". |
| 2026-12-12 | LABELS without "GLBT" and "LGBT", AND LEGAL (test) | All planned sources selected | 1950-01-01 to 2026-12-12 | 83,702 | 11,685 fewer documents than LABELS AND LEGAL (12.3%). Does not include "gender critical" or "gender-critical". The label map does not change. |

### 3.3 Counting rules

- A document counts one time for a label. The number of occurrences in the document is not important.
- A document can count for more than one label.
- Matches use word boundaries and ignore case. "GLBT" and "LGBT" are case-sensitive.
- Counts from scanned files before the 1980s are minimum values, because of OCR errors.

Label share for label *l* in year *t*:

```
s(l,t) = n(l,t) / N(t)
```

- `n(l,t)`: the number of documents in year *t* that use label *l*.
- `N(t)`: the number of documents in year *t* that use one or more labels. `umbrella` and `jorgensen` are not in `N(t)`. The project reports them separately.

### 3.4 Label counts for legal-core-voices (2026-12-12)

The Workbench notebook (`notebooks/label_count_notebook.py`) counted labels in all 95,394 documents. The export file holds counts only.

| Item | Value |
| --- | --- |
| Export file | `legal_core_label_counts.csv`: 1,334 rows (year and publication), 0.16 MB |
| Documents | 95,394 |
| Documents with one or more core labels | 81,804 |
| Text source: `Text` | 69,280 |
| Text source: `HiddenText` (OCR of the full page) | 26,009 |
| Text source: `AbsText` (abstract only) | 83 |
| No text | 22 |

Outputs (local, git-ignored): `data/processed/label-counts/` holds the export file, a table of label shares for 5-year periods (`label_share_5yr.csv`) and a chart (`label_curve_5yr.png`).

Limits of these counts:

- Shares before 1965 come from 30 to 54 documents in each period. Do not use them as trends.
- Matches for `trans_noun` before 1970 are probably OCR noise.
- `HiddenText` is OCR of the full page. A match can come from a different article on the same page.

## 4. Relevance codes

The Research Assistant gives each document one code. If two codes apply, the code that is higher in the table applies.

| Code | Name | Use when |
| --- | --- | --- |
| P | Trans legal professional | A transgender person who works in law is a subject of the document |
| L | Trans party in a legal matter | An individual transgender person is a party, defendant, complainant, prisoner or witness, and code P does not apply |
| G | Law or policy about trans persons | The document is about a law, ruling or policy that concerns transgender persons as a group, and no individual is in focus |
| O | Other trans coverage | Transgender persons or issues are a real subject, but no legal matter is present |
| N | Not relevant | A passing mention, another meaning of the search word, or an advertisement, index, correction or listing |

The full codebook, with the decision rules and the tone instrument, is in [codebook.md](codebook.md).

## 5. Cleaning

`scripts/summarize_run.py` cleans each result file. It adds these flags:

| Flag | Meaning |
| --- | --- |
| `is_us` | The publisher province is a United States state code or state name |
| `is_dup` | The row repeats the title and date of an earlier row |
| `is_noise` | The title shows an advertisement, a correction, an index or a similar item |
| `parsed_ok` | The answer has the permitted form |
| `keep` | 1 if the row is from the United States, is the first copy, is not noise, and has a permitted answer |

All counts use rows with `keep = 1`. Each report tells how many rows each filter removed.

## 6. Validation

GPT codes are measurements with error. The project validates them before it uses them as findings.

1. Draw 200 random rows from the clean file. Add rows so that each code has 30 rows or more.
2. The author codes each row by hand. The GPT code is not shown.
3. Calculate observed agreement, Cohen's kappa, and precision and recall for each code.

Cohen's kappa:

```
kappa = (p_o - p_e) / (1 - p_e)
```

- `p_o`: observed agreement.
- `p_e`: agreement expected by chance.

### 6.1 Decision for the blog article (13 December 2026)

The author decided not to audit or validate the GPT codes for the blog article. The project is not for a research journal at this time. Thus:

- No hand coding occurs. The R02 audit sheet is not used.
- Each number that comes from GPT codes has this caveat: "Machine coding data. Not human-reviewed."
- The validation steps above apply again if the author prepares the work for a research journal.

## 7. Run log

Each run gets a row in [run-log.csv](run-log.csv). The row gives the dataset, query, date range, document count, tool, prompt version, prompt text, GPT settings, result file and row counts. Prompts have version numbers. Each run has its own data folder, named by its run ID (for example `data/raw/R01/`). Result files are not overwritten or moved between run folders.

## 8. Limits

- OCR errors occur in scanned newspapers.
- A label search cannot find coverage that uses no label.
- GPT can read period vocabulary as hostility.
- The core panel has five national newspapers and one Missouri newspaper.
- Some legal events occur in the same year.
- The day-level dates in [events.csv](events.csv) were checked against published pages on 2026-12-12 (23 dates, no change). Most of the pages are secondary sources. The two year-level events (1966, 1975) stay at year level.

## Change list

| Date | Change |
| --- | --- |
| 2026-12-12 | First version. |
| 2026-12-12 | Label `gender_critical` added to the label map. Datasets made before this date do not include it. The dataset legal-core includes it. |
| 2026-12-12 | GPT settings, export limits and prompt guidance added (sections 1.1 to 1.3). |
| 2026-12-12 | Rule added: one data folder for each run. A new Research Assistant run deletes the old result in TDM Studio. |
| 2026-12-12 | Workbench facts from the TDM Studio manual added (section 1.3). Prompt P2.1 replaces P2 (see prompts.md). |
| 2026-12-12 | Publication sources logged in sources.md and publication-sources.csv. |
| 2026-12-12 | Query tests logged (section 3.2). |
| 2026-12-12 | Scope change: one dataset, legal-core (LABELS AND LEGAL, all planned sources), replaces three planned datasets. "gender critical" added to the query (section 3.1). |
| 2026-12-13 | Decision: no audit or validation of GPT codes for the blog article. Each GPT-code number has the caveat "Machine coding data. Not human-reviewed." (section 6.1). The label-count notebook uses the Python standard library and the tags of the Workbench dataset. |
| 2026-12-12 | Run 3 started on legal-core-voices with prompt P3.1 (six fields). The tool showed "50,000 of 95394 docs". A limit of 50,000 documents for each run is possible but not confirmed. |
| 2026-12-12 | Confirmed: the Research Assistant codes a maximum of 50,000 documents in one run (section 1.2). R03 codes 50,000 of 95,394 documents. |
| 2026-12-12 | Label counts for legal-core-voices added (section 3.4). R03 result received and cleaned (run log). |
| 2026-12-12 | Day-level dates in events.csv checked (column `date_checked`). Analysis for the blog post added in the local folder `drafts/blog-post/` (git-ignored): event windows of 180 days, 95% bootstrap intervals, frame by decade and by source group. |
