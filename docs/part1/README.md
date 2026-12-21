# docs/part1: records for Part 1 (law of the label, data mining)

Status on 20 Dec 2026: phase 0 is complete up to step P0-07. The next step is P0-08 (local Jupyter environment).

| File | Purpose | Step | Status |
| --- | --- | --- | --- |
| protocol.md | Questions, hypotheses, measures, decision rules, change log | P0-02 | Final 1.3 (21 Dec 2026) |
| label-map.csv | Label patterns | P0-06 | Frozen 1.0 |
| marker-dictionary.csv | Marker patterns | P0-07 | Final 1.0 |
| courtlistener-queries.csv | One CourtListener search query for each label and marker (for the opinions that COLD Cases does not have) | P1-06 | 1.0 |
| corpus-register.csv | One row for each downloaded file or dataset, with checksum | P0-04, P1-03 | Skeleton |
| run-log.csv | One row for each run that makes an output | P0-05 | Skeleton |
| datasets.md | ProQuest datasets: query, date, document count | P2-01 to P2-03 | Skeleton |
| search-log.csv | Each literature search (database, query, date, result count) | P7-01 | Skeleton |
| proquest-totals.csv | Total documents by source group and year (rate check) | P2-07 | Skeleton |
| notebook-tags.md | XML tags found in each ProQuest dataset | P2-04 | Skeleton |
| courtlistener-api-fields.md | Fields of the COLD Cases rows and of the CourtListener API responses | P1-04 | The notebook fills it (cell 4.3) |
| scotus-trans-cases.csv | Supreme Court cases on the subject | P1-10 | 33 cases decided by the author on 21 Dec 2026 (7 included) |
| first-use.csv | First confirmed use of each label in each corpus | P3-04, P6-02 | Skeleton |
| recall-notes.md | Recall checks and missed variants | P4-03 | Skeleton |
| precision.csv | Precision, interval and decision (made by the notebook) | P4-06 | Not made yet |
| justices.csv | Justices: speaker ID, appointing president, party | P5-01 | Skeleton |
| scotus-votes.csv | Vote of each justice in each included case | P5-02 | Skeleton |
| law-direction-rule.md | Coding rule for the direction of a bill or law | P5-04 | Skeleton |
| tlt-correspondence.md | Contact with the Trans Legislation Tracker | P1-12 | Skeleton |
| number-check.md | Each number that the article states, with its output file and notebook section | P6-12 | Skeleton |
| data-dictionary.md | Columns of each output file | P3-07 | Skeleton |
| research-guide.html | Step-by-step guide with copy boxes (open in a browser) | all | Current |
| templates/ | Empty tables that the notebooks copy | all | Final |

Rules: no ProQuest text, title or GOID in this folder. No API token in this folder.
