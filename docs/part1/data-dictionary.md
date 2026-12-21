# Part 1 data dictionary (skeleton, 20 Dec 2026)

Complete at step P3-07. All files are in data/processed/part1/ (git-ignored) unless the path says otherwise.

## master_counts.csv (local-data-processing.ipynb section 14)

| Column | Meaning |
| --- | --- |
| institution | press_core, press_queer, periodicals, scholarly, congress, agencies, federal_courts, state_courts, scotus_opinions, scotus_oral, state_bills (titles), state_bill_texts |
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
| data/raw/courtlistener/api-cache/ | cl_api.py | One JSON file for each API response (not changed), a request log and one state file for each query (a state file with `@date` in its name is a harvest with a filed-after date) |
| data/processed/part1/checkpoints/cold/ | cold_cases.py | For each COLD Cases parquet file: hits, contexts, totals, months, recent IDs and a .done log. cold_revision.json has the dataset revision and the file list |
| data/raw/courtlistener/cold-texts/ | cold_cases.py | One JSON file for each decision whose opinion texts are kept (Supreme Court decisions with a label; decisions of the case list) |
| cold_hits.csv, cold_contexts.csv | section 5.2 (cold_cases.combine) | COLD Cases: one row for each opinion with a label (full-text count); 200 characters on each side of the first use of each label |
| cold_totals.csv, cold_months.csv | section 5.2 | COLD Cases: decisions and opinions by year, court group and status; decisions by month |
| cold_recent_ids.csv | section 5.2 | Cluster IDs of the COLD Cases decisions filed from 2022 (to remove API results that COLD Cases has) |
| api_hits.csv, api_contexts.csv | section 6.1 (cl_api.build_hits) | API: one row for each opinion that matched 1 or more queries; the text extract of the search result |
| cl_sources.json | section 5.2 | COLD Cases revision, last full month of COLD Cases, start date of the API harvest |
| cl_hits.csv | section 6.1 (cold_cases.merge_sources) | COLD Cases rows, plus the API rows for decisions that COLD Cases does not have. Columns: opinion_id, cluster_id, case_name, date_filed, year, court_id (API rows only), court_short_name, court_group, precedential_status, op_type, op_group, author_id, judge, citation, cite_count, scdb_id, url, source (cold or api), then L_ (label), M_ (marker) and X_ (other) columns. COLD rows: numbers of uses. API rows: 1 or 0 |
| cl_contexts.csv | section 6.1 | The context of each label for each opinion (public-domain text), with the URL and the source |
| cl_totals.csv | section 6.3 | Published decisions by year and court set (scotus, federal_appeals, all_courts), with the source |
| cl_source_check.csv | section 6.4 | For each label: decisions found by the two sources, by the API only and by COLD Cases only, in the period that the two sources cover |
| cl_search_check.csv | section 15.3 | Sample API opinions: search result against the label-map pattern on the full text, for each in-scope label |
| cl_label_counts.csv | section 6 | Long counts for the courts by year, court group, opinion group and status |
| scotus_oral_hits.csv, scotus_oral_totals.csv | sections 8, 10 | Utterances with hits (source = ConvoKit or Court website); ConvoKit totals by year and speaker type |
| scotus_transcript_totals.csv | section 10 | Turns and words by speaker type for each Court website transcript |
| scotus_candidates_opinions.csv, scotus_candidates_oral.csv | section 9 | Candidate cases for the Supreme Court case list |
| tlt_label_counts.csv | section 11 | State bill titles: counts by state, year, status |
| tlt_text_hits.csv, tlt_text_label_counts.csv | section 11.2 | Bill texts: one row for each bill with a text file; counts by state, year, status |
| data/raw/tlt/tlt-bills.csv | author's file of 21 Dec 2026 | Bill list for section 11: state, year, bill_number, title, category, status (Passed or Vetoed), source_url, collected_date, notes, outcome, became_law, session, pdf_file, pdf_version. Not in the repository |
| judge_party.csv, judge_party_coverage.csv | section 18 | Appointing party for each hit opinion; coverage table |
| tdm-exports/counts_<dataset>.csv | data-collection.ipynb section 6 | ProQuest counts (no GOID, no text) |
| tdm-exports/link_counts.csv | data-collection.ipynb section 9 | Press articles that name or quote each case, by year |
| docs/part1/precision.csv | section 16 | Precision, Wilson interval and decision for each label, marker and corpus |
