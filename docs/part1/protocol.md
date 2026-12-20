# Part 1 protocol: law of the label (data mining)

Version: 1.0 FINAL (20 Dec 2026). Frozen at tracker step P0-02, before the collection of new data. Each later change gets a new version number and a row in the change log at the end, with the date and the reason.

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
| Federal and state courts; Supreme Court opinions | CourtListener, directly through its REST API (version 4): search index and opinion texts. CourtListener bulk files for judges and courts | Local |
| Supreme Court oral argument | ConvoKit supreme-corpus (1955 to 2023), Court website transcripts after 2023 | Local |
| State bills | Trans Legislation Tracker bill list (titles only) | Local |

Main court set: published opinions (precedential_status = Published). All opinions: robustness check only.

### 4.1 Court opinions through the CourtListener API

The API has request limits for each account. A download of the full text of all opinions is not possible inside those limits. Thus:

1. Counts come from the CourtListener search index: one query for each label and each marker (docs/part1/courtlistener-queries.csv, version 1.0). Each query has a query ID. A changed query gets a new ID.
2. The unit is the opinion (majority, concurrence, dissent) that matches the query. An opinion counts once for each label. Total uses in an opinion are not available.
3. The queries use exact phrases in quotation marks. The search index decides what a word is. This can differ from the label-map patterns in small ways (hyphens, punctuation). The query for "gender identity" also finds opinions that have only "gender identity disorder".
4. Markers in court opinions use the same-opinion rule: the marker phrase and 1 or more in-scope labels occur in the same opinion. The word window of the marker dictionary applies only where the full text is available (ProQuest, oral argument, bill titles). The marker quoted_label is not measured in court opinions.
5. Search check (P4-01): the full text of a random sample of hit opinions is fetched, and the label-map patterns are run on it. The agreement between the search result and the patterns is reported for each in-scope label.
6. Full text is fetched only for the search check, first-use confirmation and the Supreme Court case list.
7. Each API response is saved without change in data/raw/courtlistener/api-cache/. The date of each response is the access date. The API token is never put in the repo.
8. Totals for the rate check: the number of published opinions by year for three court sets (Supreme Court, federal courts of appeals, all courts), from the same search index.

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
- Search check (P4-01): 40 or more hit opinions, seed 20261216. If the search result and the pattern agree for fewer than 90% of the sample opinions for a label, report this next to each court result for that label and review the query.
- Judge party (P5-03): the author ID of the opinion is joined to the CourtListener judge files; a last-name match is used only if there is no author ID. Use a court group and decade only if 70% or more of hit opinions have a known appointing party. A match with judges of different parties is "ambiguous" and is not used.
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
