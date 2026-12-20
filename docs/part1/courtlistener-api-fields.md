# CourtListener API fields

Skeleton. Cell 4.2 of local-data-processing.ipynb writes this file again from a real response (step P1-04).

Checked 20 Dec 2026 (documentation and one test search): REST API version 4; each request needs a token; search with type=o gives decisions (clusters) with a nested list of opinions; `highlight=on` gives a text extract with the matches; the `next` field gives the address of the next page.

Cluster fields used: cluster_id, caseName, dateFiled, court_id, court_citation_string, status, judge, citation, citeCount, scdb_id, absolute_url, opinions.

Opinion fields used: id, type, author_id, snippet.

To check at P1-04: results on one page; that the nested list has only the opinions that match.
