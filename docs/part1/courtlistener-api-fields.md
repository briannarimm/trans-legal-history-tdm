# Court opinion fields

Checked 2026-12-21.

## COLD Cases

Dataset harvard-lil/cold-cases, revision 5d8d0d8457ef63b6463af9737da21d3badd924ad, 32 parquet files.

Fields kept for each opinion with a label: opinion_id, cluster_id, case_name, date_filed, year, court_id, court_short_name, court_group, precedential_status, op_type, op_group, author_id, judge, citation, cite_count, scdb_id, url, source, op_index, date_approx, per_curiam, words, X_press

## CourtListener API

Search API v4, type=o, with filed_after.

Cluster fields: absolute_url, attorney, caseName, caseNameFull, citation, citeCount, cluster_id, court, court_citation_string, court_id, court_jurisdiction, dateArgued, dateFiled, dateReargued, dateReargumentDenied, docketNumber, docket_id, judge, lexisCite, meta, neutralCite, non_participating_judge_ids, opinions, panel_ids, panel_names, posture, procedural_history, scdb_id, sibling_ids, source, status, suitNature, syllabus

Opinion fields: author_id, cites, download_url, id, joined_by_ids, local_path, meta, ordering_key, per_curiam, sha1, snippet, type

Results on one page: 20.
