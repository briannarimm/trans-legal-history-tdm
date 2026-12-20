# Part 1 data dictionary (skeleton, 20 Dec 2026)

Complete at step P3-07. All files are in data/processed/part1/ (git-ignored) unless the path says otherwise.

## master_counts.csv (local-data-processing.ipynb section 14)

| Column | Meaning |
| --- | --- |
| institution | press_core, press_queer, periodicals, scholarly, congress, agencies, federal_courts, state_courts, scotus_opinions, scotus_oral, state_bills |
| subgroup | Opinion group (lead, concurrence, dissent), speaker type (J, A), bill status, publication group or content type |
| year | Year of the document (opinion: date filed; bill: session year) |
| item | label_id or marker_id from the word lists |
| kind | label or marker |
| docs_with_use | Documents (opinions, utterances, bills, articles) with 1 or more uses |
| uses | Total uses (court opinions: equal to docs_with_use, because the search index gives no use count) |
| total_docs | Documents in the group and year (ProQuest: documents in the dataset; use proquest_totals.csv for the rate. Court opinions: empty; use cl_totals.csv) |

## Other files

| File | Made by | Holds |
| --- | --- | --- |
| data/raw/courtlistener/api-cache/ | cl_api.py | One JSON file for each API response (not changed), a request log and one state file for each query |
| cl_hits.csv | section 6 (cl_api.build_hits) | One row for each opinion that matched 1 or more queries: opinion_id, cluster_id, case_name, date_filed, year, court_id, court_short_name, court_group, precedential_status, op_type, op_group, author_id, judge, citation, cite_count, scdb_id, url, then L_ (label), M_ (marker) and X_ (other) columns with 1 or 0 |
| cl_contexts.csv | section 6 | The text extract of the search result for each opinion and label (public-domain text), with the URL |
| cl_totals.csv | section 6.3 | Published opinions by year and court set (scotus, federal_appeals, all_courts) |
| cl_search_check.csv | section 15.3 | Sample opinions: search result against the label-map pattern on the full text, for each in-scope label |
| cl_label_counts.csv | section 6 | Long counts for the courts by year, court group, opinion group and status |
| scotus_oral_hits.csv, scotus_oral_totals.csv | sections 8, 10 | Utterances with hits; totals by year and speaker type |
| tlt_label_counts.csv | section 11 | State bill titles: counts by state, year, status |
| judge_party.csv, judge_party_coverage.csv | section 18 | Appointing party for each hit opinion; coverage table |
| tdm-exports/counts_<dataset>.csv | data-collection.ipynb section 6 | ProQuest counts (no GOID, no text) |
| tdm-exports/link_counts.csv | data-collection.ipynb section 9 | Press articles that name or quote each case, by year |
| docs/part1/precision.csv | section 16 | Precision, Wilson interval and decision for each label, marker and corpus |
