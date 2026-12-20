# ProQuest datasets (TDM Studio)

One section for each dataset (steps P2-01 to P2-03). The three datasets were made in the TDM Studio dataset builder on 2026-12-20 (AI log AI-046). The document counts are the counts that the builder showed at the time of submission.

| Dataset | Database | Query ID | Date made | Documents | Date range | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| press-legal-v2 | All databases, limited to 106 publication titles by `PUBID()` (see docs/sources.md) | Q1 | 2026-12-20 | 104,790 | Filter 1950-01-01 to 2026-12-31. Results 1950-01-01 to 2026-12-20. | The titles are in the query (`PUBID`), not in the title picker. The list is each ProQuest ID in docs/publication-sources.csv. |
| congress-labels | Congressional Publications | Q2 | 2026-12-20 | 1,683 | Filter 1950-01-01 to 2026-12-31. Results 1959-04-27 to 2025-09-30. | The builder showed only "ProQuest Congressional Hearings" as the publication. No Federal Register or CFR documents were seen. The description in TDM Studio says "Query Q3": the text of Q2 and Q3 is the same. |
| womens-studies-labels | ProQuest One Women's Studies | Q3 | 2026-12-20 | 82,905 | Filter 1950-01-01 to 2026-12-31. Results 1950-01-01 to 2026-12-18. | Without the date filter: 83,153. The description in TDM Studio says "Query Q2": the text of Q2 and Q3 is the same. |

## Query text as used

### Q1 press-legal-v2

```
("sex change" OR "changed sex" OR "sex conversion" OR "female impersonator" OR "male impersonator" OR transvestite* OR transvestism OR crossdress* OR "cross dresser" OR "cross dressers" OR "cross dressing" OR "Christine Jorgensen" OR transsexual* OR transexual* OR "sex reassignment" OR "gender dysphoria" OR "gender identity disorder" OR transgender* OR "gender identity" OR "gender expression" OR GLBT OR LGBT OR "trans woman" OR "trans man" OR "trans women" OR "trans men" OR "trans people" OR "trans person" OR "trans persons" OR cisgender OR nonbinary OR "non-binary" OR "gender nonconforming" OR "bathroom bill" OR "preferred pronouns" OR "gender-affirming care" OR "biological sex" OR "biological male" OR "gender ideology" OR detransition* OR "sex-based rights" OR "gender critical") AND (court OR judge OR lawsuit OR ruling OR statute OR bill OR ordinance OR legislature OR "birth certificate" OR "name change" OR marriage OR discrimination OR "Title VII" OR "Title IX" OR "equal protection") AND PUBID(508 OR 841 OR 5512 OR 9197 OR 10327 OR 10328 OR 10482 OR 11558 OR 11561 OR 11562 OR 25533 OR 26879 OR 26880 OR 28476 OR 28657 OR 28728 OR 28729 OR 28730 OR 28731 OR 28806 OR 29169 OR 29170 OR 29627 OR 30237 OR 30464 OR 30747 OR 31786 OR 32281 OR 33003 OR 38413 OR 40926 OR 41005 OR 41164 OR 41165 OR 41582 OR 45131 OR 45441 OR 45545 OR 45547 OR 45902 OR 45917 OR 46176 OR 46177 OR 46178 OR 46776 OR 46777 OR 46848 OR 46849 OR 46850 OR 46851 OR 46852 OR 46853 OR 46854 OR 46913 OR 46998 OR 46999 OR 47000 OR 47001 OR 47009 OR 47011 OR 47012 OR 47014 OR 47066 OR 47130 OR 50817 OR 50818 OR 52351 OR 54814 OR 55361 OR 55409 OR 55410 OR 55428 OR 60400 OR 105983 OR 446299 OR 1816534 OR 1816616 OR 1818404 OR 2027631 OR 2032768 OR 2032819 OR 2032855 OR 2037333 OR 2042186 OR 2044479 OR 2044847 OR 2044848 OR 2045914 OR 2045988 OR 2048941 OR 2048945 OR 2059537 OR 2068913 OR 2068923 OR 3882637 OR 4413466 OR 4413470 OR 4789735 OR 4911622 OR 4913651 OR 5013120 OR 5426904 OR 6425710 OR 6571354 OR 6614096 OR 7704769)
```

### Q2 congress-labels

```
("sex change" OR "changed sex" OR "sex conversion" OR "female impersonator" OR "male impersonator" OR transvestite* OR transvestism OR crossdress* OR "cross dresser" OR "cross dressers" OR "cross dressing" OR "Christine Jorgensen" OR transsexual* OR transexual* OR "sex reassignment" OR "gender dysphoria" OR "gender identity disorder" OR transgender* OR "gender identity" OR "gender expression" OR "trans woman" OR "trans man" OR "trans women" OR "trans men" OR "trans people" OR "trans person" OR "trans persons" OR cisgender OR nonbinary OR "non-binary" OR "gender nonconforming" OR "bathroom bill" OR "preferred pronouns" OR "gender-affirming care" OR "biological sex" OR "biological male" OR "gender ideology" OR detransition* OR "sex-based rights" OR "gender critical")
```

### Q3 womens-studies-labels

```
("sex change" OR "changed sex" OR "sex conversion" OR "female impersonator" OR "male impersonator" OR transvestite* OR transvestism OR crossdress* OR "cross dresser" OR "cross dressers" OR "cross dressing" OR "Christine Jorgensen" OR transsexual* OR transexual* OR "sex reassignment" OR "gender dysphoria" OR "gender identity disorder" OR transgender* OR "gender identity" OR "gender expression" OR "trans woman" OR "trans man" OR "trans women" OR "trans men" OR "trans people" OR "trans person" OR "trans persons" OR cisgender OR nonbinary OR "non-binary" OR "gender nonconforming" OR "bathroom bill" OR "preferred pronouns" OR "gender-affirming care" OR "biological sex" OR "biological male" OR "gender ideology" OR detransition* OR "sex-based rights" OR "gender critical")
```
