# Part 1 protocol: law of the label (data mining)

Version: 1.3 FINAL (21 Dec 2026; version 1.0 of 20 Dec 2026 was frozen at tracker step P0-02, before the collection of new data). Each later change gets a new version number and a row in the change log at the end, with the date and the reason.

## 1. Research questions

Main question (H6). When law names trans people, does the choice of label follow position: the direction of the law and the side of the speaker?

Sub-questions:

1. Timing. For each label, when does it first occur, and when does it become the main label, in each institution?
2. Direction (H5). Do changes in press usage come before changes in legal usage, after them, or at the same time? Did the direction change at one point in time?
3. Path. Do oral arguments, hearings and agency rules carry press terms into opinions and statutes?
4. Position (H6). Does the choice of label go with the appointing party of the judge, the vote in the case, or the direction of the law?

## 2. Hypotheses

- H1. Medical words ("transsexual", "gender dysphoria") enter law through medical witnesses in hearings and through agency rules, not through the press.
- H2. "Transgender" enters law after the press. The queer press leads the core press, and the core press leads the courts.
- H3. After 2016, law leads: "biological sex" and "gender identity" occur in bills before the press uses them at scale.
- H4. "Gender critical" moves from feminist periodicals to hearings and bills, and the core press follows.
- H5 (synthesis of H2 and H3). The direction turns over: the press leads until a break year, and law leads after it. The break year is estimated from the data (search 2005 to 2020), not fixed.
- H6 (lead hypothesis). Label choice follows position: restrictive laws and justices and judges appointed by Republican presidents use "biological sex" and delegitimizing markers more often; protective laws and justices and judges appointed by Democratic presidents use "gender identity", "transgender" and affirming markers more often.

## 3. Labels and markers

- Label map: docs/part1/label-map.csv, version 1.0, frozen 20 Dec 2026. In-scope labels (in_scope = 1): transvestite, transsexual, transgender and transgendered, gender identity, gender dysphoria and gender identity disorder, biological sex, gender critical.
- Query-gap labels added for recall: cross_dress, transexual (one s), trans_people.
- Denominator of the share: all labels with in_denominator = 1 (not the umbrella terms GLBT/LGBT and not the name Christine Jorgensen).
- Marker dictionary: docs/part1/marker-dictionary.csv, version 1.0, final 20 Dec 2026. Markers with status "candidate" are used only after the marker check (P4-05).
- Count unit: a document counts once for each label (documents with a use). Total uses are kept for a robustness check where the full text is available (not for court opinions: see 4.1).

## 4. Corpora and end date

Fixed end date for all corpora: 31 Dec 2026. Counts for the year 2026 that are made before 1 Jan 2027 are partial: the last collection run for each corpus is made after that date, or the year 2026 is marked as partial in each table and chart.

| Institution | Source | Where |
| --- | --- | --- |
| Core press; queer press | press-legal-v2 (ProQuest, rebuild of legal-core-voices) | TDM Studio |
| Congress; agencies (Federal Register, CFR) | congress-labels (ProQuest Congressional) | TDM Studio |
| Feminist and queer periodicals; scholarly journals | womens-studies-labels (ProQuest One Women's Studies) | TDM Studio |
| Federal and state courts; Supreme Court opinions | COLD Cases (Harvard Library Innovation Lab export of the CourtListener opinions; full text to about early 2024). CourtListener REST API (version 4) for the opinions that COLD Cases does not have. CourtListener bulk files for judges and courts | Local |
| Supreme Court oral argument | ConvoKit supreme-corpus (1955 to 2019 terms), Court website transcripts for later terms | Local |
| State bills | Trans Legislation Tracker bill list, 2022 to 2026, bills that passed or were vetoed. Two series: bill titles (all bills in the list) and bill texts (the bills with a text file) | Local |

Main court set: published opinions (precedential_status = Published). All opinions: robustness check only.

### 4.1 Court opinions: COLD Cases first, then the CourtListener API

Two sources give the court opinions. Each row of the court files has a `source` column (`cold` or `api`).

A. COLD Cases (dataset harvard-lil/cold-cases on Hugging Face). It has the full text of the CourtListener opinions to about early 2024 and no request limit.

1. All files of one dataset revision are scanned. The revision (commit hash) is in the corpus register and in cl_sources.json.
2. Counts use the label-map patterns and the marker dictionary on the full text, the same as for the other full-text corpora. Total uses and the word window of each marker are available.
3. The unit is the opinion (majority, concurrence, dissent, or a combined text). A decision is one CourtListener cluster.
4. The last full month of COLD Cases is found from the data: the last month with 50% or more of the median number of decisions of the 24 months before it.
5. The parquet files are not kept. The checkpoint files (counts, short contexts, totals) are kept. The texts of Supreme Court decisions with a label are kept (public domain).

B. CourtListener API, only for what COLD Cases does not have: decisions filed from 12 months before the last full month of COLD Cases (CourtListener adds opinions with a delay), single decisions that are not in COLD Cases, and the totals for the last years. The API has request limits for each account, thus a download of the full text of these opinions is not possible. Thus, for these opinions:

1. Counts come from the CourtListener search index: one query for each label and each marker (docs/part1/courtlistener-queries.csv, version 1.0), with a filed-after date. Each query has a query ID. A changed query gets a new ID.
2. An opinion counts once for each label. Total uses in an opinion are not available. The analysis of the courts uses documents with a use, which is the same unit in the two sources.
3. The queries use exact phrases in quotation marks. The search index decides what a word is. This can differ from the label-map patterns in small ways (hyphens, punctuation). The query for "gender identity" also finds opinions that have only "gender identity disorder".
4. Markers use the same-opinion rule: the marker phrase and 1 or more in-scope labels occur in the same opinion. The marker quoted_label is not measured in these opinions.
5. An API result stays only if COLD Cases does not have the decision. If COLD Cases has the decision, the full-text count of COLD Cases is the result.
6. Search check (P4-01): the full text of a random sample of API hit opinions is fetched, and the label-map patterns are run on it. The agreement between the search result and the patterns is reported for each in-scope label.
7. Source check (P4-01): for the period that the two sources cover, the decisions that each source finds are compared for each label (cl_source_check.csv). Each court result that includes the years after COLD Cases is also reported with the COLD Cases rows only.
8. Full text from the API is fetched only for the search check, first-use confirmation and Supreme Court decisions that are not in COLD Cases.
9. Each API response is saved without change in data/raw/courtlistener/api-cache/. The date of each response is the access date. The API token is never put in the repo.

Totals for the rate check: the number of published decisions by year for three court sets (Supreme Court, federal courts of appeals, all courts). Years before the API start date come from COLD Cases. Later years come from the search index.

## 5. Measures

1. Share: documents with label / documents with any denominator label, by institution and year. Periods of 5 years where a year has fewer than 30 label documents.
2. First use: the earliest document with the label for a person or group, confirmed by a human reading in the source.
3. Crossover year: first year in which label A has a larger share than label B and keeps it for 3 years. Pairs: transgender against transsexual; transsexual against transvestite; gender identity against biological sex; gender dysphoria against gender identity disorder.
4. Adoption midpoint: logistic fit of the yearly share; 95% interval by a bootstrap of 2,000 resamples of years; seed 20261216. No fit for series with fewer than 15 years.
5. Lead-lag: Toda-Yamamoto test. Integration order from ADF and KPSS tests (alpha 0.05). VAR with p + d lags, p = 1, 2, 3. Wald test on the first p lags. All lag lengths are reported.
6. Break year (H5): search 2005 to 2020; best fit of the law equation with separate coefficients before and after; moving window of 25 years for a chart.
7. Register splits: justices against advocates; lead opinion against concurrence and dissent; members against witnesses (only if the speaker test in P2-05 passes); agencies against Congress.
8. Position tests (H6): logistic regression of label or marker use on (a) appointing party, (b) vote for the trans party, (c) law direction (P against R), with year as a control. Cluster-robust standard errors by case (courts) or by state (bills).
9. Document links: press articles that name a case; press articles that share 8 or more words in sequence with an opinion; opinions that name a corpus newspaper.

## 6. Decision rules

- Precision (P4-06): 0.90 or more: use. 0.75 to 0.89: use, and report the precision next to each result. Under 0.75: change the pattern or drop the label. Wilson 95% intervals.
- Samples: 100 hits for transvestite, transsexual, transgender and gender identity; 50 for the other labels and for each marker; all hits if there are fewer. Seed 20261216.
- Speaker split in hearings (P2-05): go if the pattern finds the speaker for 90% or more of turns in a sample of 20 hearings.
- Search check (P4-01): 40 or more API hit opinions, seed 20261216. If the search result and the pattern agree for fewer than 90% of the sample opinions for a label, report this next to each court result for that label and review the query.
- Judge party (P5-03): the author ID of the opinion is joined to the CourtListener judge files; a last-name match on the author name is used only if there is no author ID (COLD Cases rows often have the name only). Use a court group and decade only if 70% or more of hit opinions have a known appointing party. A match with judges of different parties is "ambiguous" and is not used.
- Law-direction code (P5-04 to P5-07): repeat-code 20% after 2 weeks or more; kappa 0.80 or more, otherwise revise the rule and code again.
- Robustness: rate for each 1,000 documents; each corpus left out; crossover at 2 and 5 years; labels with precision under 0.90 left out; published opinions against all opinions.

## 7. Data rules

- ProQuest text, titles and GOIDs stay in the Workbench. Only count tables and codes with sample numbers leave it, after the export check (data-collection.ipynb section 10).
- Open data (court opinions, oral argument, bill titles) stays in data/raw/ and data/processed/, which are not in the repo. The CourtListener API token is never written to the repo, a notebook or a log.
- Raw files in data/raw/ never change. Each output has a run-log row (docs/part1/run-log.csv). Each downloaded file has a corpus-register row with its checksum.
- Overlap rule: Part 1 does not argue the meaning of "sex". Bostock is an event marker only. Method citations for TDM Studio go to the textualism article.

## 8. Change log

| Date | Version | Change | Reason |
| --- | --- | --- | --- |
| 2026-12-16 | 1.0 draft | First draft. H6 is the lead hypothesis. | Choice of 16 Dec 2026 (P0-01). |
| 2026-12-20 | 1.0 final | Protocol final. Label map frozen and marker dictionary final (both 1.0, no pattern changed). Court opinions come directly from the CourtListener API, not from a copy on another site: section 4.1 added (search-index counts, same-opinion rule for markers, search check, author-ID join for judge party). Note on the partial year 2026. | Author's decisions of 20 Dec 2026, before the collection of new data. The API request limits make a full-text download not possible. |
| 2026-12-21 | 1.1 final | Court opinions: COLD Cases is the first source (full-text count with the label-map patterns, to its last full month). The CourtListener API is the second source, only for decisions that COLD Cases does not have. Section 4.1 changed; source check added; totals from COLD Cases for the years that it covers. No pattern, label or query was changed. | Author's decision of 21 Dec 2026. On 20 Dec the API limits (125 requests each day) stopped the collection after 3 of 39 queries. COLD Cases has no request limit and permits a full-text count. No court count was used in an analysis before this change. |
| 2026-12-21 | 1.2 final | Oral argument: the ConvoKit corpus ends with the 2019 term (not 2023). Transcripts from the Court website are used for the included cases of later terms. No rule, pattern, label or query changed. | The downloaded corpus (21 Dec 2026) has the terms 1955 to 2019. |
| 2026-12-21 | 1.3 final | State bills: a second series counts the full text of each bill that has a text file, beside the title series. The two series are reported separately (institutions `state_bills` and `state_bill_texts`), and each test with state bills runs on the two. The list covers 2022 to 2026 and only bills that passed or were vetoed. No pattern, label or query changed. | Author's decision of 21 Dec 2026. A test showed an in-scope label in 44 of 414 titles and in 165 of 278 bill texts: the title is a weak measure of the language of a bill. No state bill count was used in an analysis before this change. |
