> **Note (added 2026-12-12).** Claude (Anthropic) suggested the codes in this report from the ProQuest pages. The author checked and confirmed the coding. The codes are not a blind validation sample, because the coder saw the GPT codes. They do not replace the blind hand coding of the audit sample. The open questions from this report are in [../codebook.md](../codebook.md), section "Open questions".

# Run 02 small test: manual review of GPT relevance codes

## Purpose of this report

This report is for a research assistant LLM. Use it for post-hoc analysis **after the full Run 2 is complete**. It records what a manual check of the Run 02 small test (about 200 documents) found. Use it to predict and check error patterns in the full Run 2 output.

Do not treat the suggested codes in this report as validated hand codes. An assistant made them from the ProQuest pages, and the researcher (Bri) makes the final call on each one. Validation of the full run still needs a blind hand-coded sample (see `references/validation.md` in the project skill).

## Source files

| Item | Value |
|---|---|
| Result file | `run02-small_50621-test-200_project_results.csv` |
| Rows in file | 198 |
| Rows kept after `summarize_run.py` | 93 (US publisher, not a repeat, not noise) |
| Rows checked by hand | 114 of 198 (file rows 1–114). Rows 115–198 were not checked |
| Date range of documents | June 2024 |
| Prompt for the small test | An earlier P/L/G/O/N prompt (P2.1). The full Run 2 uses the revised prompt below |

## Prompt for the full Run 2

Bri started the full analysis with this prompt:

> You are coding a news document for a research study. Read the document and choose the ONE code that fits best. P = A transgender person who works in law is a subject of the document (e.g., a transgender lawyer, judge, law professor, law student or paralegal). L = An individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter, and no transgender person who works in law is a subject. G = The document is about a bill, statute, regulation, court ruling or policy that concerns transgender people as a group, and no individual transgender person is in focus. O = Transgender people or issues are a real subject of the document, but there is no legal matter. N = None of the above. Use N for a passing mention, for an advertisement, an index, a correction or a listing, and when the document is not about transgender people. A lawyer or judge who is not transgender does not make the code P. If two codes fit, choose the one that comes first in this order: P, L, G, O, N. Respond with exactly one capital letter: P, L, G, O or N. No other words. No punctuation.

Log this prompt as a new prompt version in the run log before analysis (rule 7).

## Data cleanup before any count

Cleanup removes international sources. The study is United States only (locked scope). Do these steps on the full Run 2 file:

1. Run `summarize_run.py`. Keep only rows with `keep = 1`.
2. **Remove international sources.** In the small test, 103 of 198 rows (52.0%) had a publisher that was not in the US. These rows came from the UK, Canada, Australia, New Zealand, India, Pakistan and others.
3. **Check the US filter by hand, because it uses publisher location and not story location.** Two error types occurred:
   - **US sources removed in error.** Publisher Province is empty for some US publishers. For example, TCA Regional News (Chicago, no state) had 6 rows removed. One of them is the only probable US P candidate on its title alone, and it is not P (row 104). Before you drop rows, list the publications that have an empty province and make a list of the US ones to keep.
   - **International stories kept in error.** Aggregators with a US address carry foreign stories: AllAfrica.com (Camden, DE), AFP International Text Wire (Washington, DC), Targeted News Service (Springfield, VA, reposts from foreign NGOs), Yerepouni Daily News (Camden, DE), Asia News Monitor. Decide with Bri whether the rule is "US publisher" or "US story," and log the decision.
4. Mark repeat rows (same title and date) and syndicated copies. The small test had 8 repeat groups. 1 group (12.5%) had different codes in its copies.

## Results of the manual check (rows 1–114)

Counts come from the review log. Each suggested code is the assistant's first choice. If a suggestion had two options ("N or O"), the first option is counted.

| Measure | Value |
|---|---|
| Rows checked | 114 |
| GPT code = suggested code | 75 (65.8%) |
| Clear disagreement | 34 |
| Uncertain disagreement (marked "?" or two options) | 5 |
| Checked rows that are also kept rows (US, not repeat) | 53, of which 38 agree (71.7%) |

These are unvalidated numbers. The agreement figure is not kappa, and the suggestion is not a hand code.

### Confusion table (rows: GPT code; columns: suggested code)

| GPT \ Suggested | P | L | G | O | N |
|---|---|---|---|---|---|
| P | 2 | 0 | 0 | 0 | **16** |
| L | 0 | 14 | 0 | 0 | 2 |
| G | 0 | 3 | 23 | 2 | **11** |
| O | 0 | 0 | 0 | 0 | 1 |
| N | 0 | 1 | 3 | 0 | 36 |

## Error patterns to check in the full Run 2

The revised prompt addresses patterns 1–3 directly. For each pattern, test whether the full run still shows it.

1. **False P from a lawyer who is not trans, or a trans person who does not work in law.** In the small test, 16 of 18 P codes were wrong. Thirteen copies of one Canadian pageant story were coded P. The story mentions a lawyer who is not trans and says that trans women are now eligible. Also wrong: a business live blog with one entry on a trans judge, and a US public defender who is not identified as trans. The new prompt says that a lawyer or judge who is not transgender does not make P. **Check:** P precision in the full run. Read every P row if there are few.
2. **G for a passing mention.** 11 G codes were passing mentions: an opinion column with one example, a human rights report with one line, an LGBTQ+-wide item with one trans word, or a list of book subjects. The new prompt defines N for passing mentions. **Check:** the share of G rows that have only one or two trans mentions.
3. **G instead of L when an individual trans person is the party.** Examples: a pronoun case brought by a trans teacher (rows 16 and 19), and a trans man in prison in a domestic violence story (row 108). The new precedence order (L before G) helps. **Check:** court stories with a named plaintiff.
4. **Copies coded differently.** The Monarch High stories were coded L in some copies and G in others. Identical AAP bulletins were coded G in one copy and N in the next. Measure disagreement between copies in the full run. Above 5% means that the prompt leaves room for two readings (validation decision rule).
5. **Items in roundups, digests and broadcast transcripts.** No rule covers a multi-item document (Florida Politics "Sunburn," AAP bulletins, PBS NewsHour, USA Today "The Excerpt," Fox and CBS transcripts) with one trans item. The GPT codes were inconsistent: N for some, G for others. Two transcripts with full segments on trans policy were coded N (rows 81 and 82). **Ask Bri for a decision rule** (for example: code the trans item if it is a full item or segment, N if it is a headline only). Add the rule to the next codebook version.
6. **Cases where L and G are close.** Examples: a trans person who is central to a legal dispute but is not a party (Monarch High student, Port Townsend employee), a trans victim of a crime (Cashay Henderson, coded L), and an asylum seeker. The prompt lists "party, defendant, complainant, prisoner or witness." It does not name victims or central non-parties. Make the decision explicit in the codebook.
7. **LGBTQ+-wide content.** Pride explainers, hate crime remarks about LGBTQI+ communities, and grants to LGBTQ groups were coded G. Some of them have no trans-specific law or policy. Decide whether LGBTQ+-wide policy counts as G.
8. **Citation-only records.** Row 92 (Arizona birth certificate case) has no full text in ProQuest, only subject terms, and GPT coded it N. Check how many full-run rows have no text. Do not count them as true N.
9. **Scholarly PDFs.** Full text is a PDF in ProQuest. The check used the abstract only. Treat scholarly rows as low-confidence in both directions.

## Steps for post-hoc analysis after the full Run 2

1. Log the full run: prompt version, exact prompt text above, GPT settings (gpt-4o-mini, temperature 0.1, top-p 1), dataset, row count.
2. Run `summarize_run.py` on the full result. Apply the cleanup steps above, including removal of international sources. Report how many rows each filter removed.
3. Report the code distribution on kept rows. Compare the P and G shares with the small test. A large drop in P is the expected effect of the revised prompt.
4. Measure disagreement between repeat and syndicated copies.
5. Draw the blind validation sample (`make_audit_sample.py --n 200 --min-per-code 30`). The P top-up matters most because P is rare.
6. After Bri hand-codes, run `agreement.py`. Apply the decision rule (kappa ≥ 0.70 accept; precision < 0.80 means the code cannot carry a headline claim).
7. Check patterns 4–8 above against the confusion table. Propose codebook rules only for the cells with the most disagreement.

## Limits

- Only rows 1–114 were checked. Rows 115–198 have no manual check.
- The suggested codes come from keyword context on the ProQuest page, not from a full reading, and are not Bri's final calls.
- The small test used an earlier prompt. Its error rates do not transfer directly to the full run.
- All documents are from June 2024. Error patterns on period vocabulary in early eras are not tested here.

## Appendix: review log

The review log had one row for each of 114 documents, with the document ID, the title and the codes. It is not in the public repository. Document-level data from TDM Studio stays local. See [../../data/README.md](../../data/README.md).
