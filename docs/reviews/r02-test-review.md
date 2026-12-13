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

## Appendix: review log (rows 1–114)

"US kept" = `keep` flag from `summarize_run.py`. "?" = uncertain suggestion.

| Row | GOID | Title (short) | Publication | US kept | GPT | Suggested | Note |
|---|---|---|---|---|---|---|---|
| 1 | 3015045443 | So Many Challenges, So Many Regrets: Motherhood Decisions of | Gender Issues | 0 | N | N | PDF; abstract no trans subject |
| 2 | 3052307505 | José Medina, The epistemology of protest: silencing, epistem | Contemporary Political Theory | 0 | N | N | PDF book review symposium |
| 3 | 3062732424 | THE BLUEPRINT | New York Times Magazine | 1 | N | N | Project 2025; passing |
| 4 | 3062773765 | Mystery involving judge's $5 million stock holding solved | The Washington Post | 1 | N | N | judge stock; background |
| 5 | 3062789871 | Making amends for my grievous error | Winnipeg Free Press | 0 | G | N | Adler; one passing mention Manitoba bill |
| 6 | 3062854249 | Making amends for my grievous error | Winnipeg Free Press (Online) | 0 | G | N | same column online |
| 7 | 3062857956 | Talking Points Memo: Texas Ken Paxton Is Increasingly Using  | Talking Points Memo Blog | 1 | G | G | Paxton investigations |
| 8 | 3063194534 | Celebrate #PrideMonth with films, shows on Netflix | Manila Bulletin | 0 | N | N | Netflix listing |
| 9 | 3063299362 | Florida Politics: Sunburn The morning read of whats hot in F | Florida Politics | 1 | N | N? | digest; G possible |
| 10 | 3063331594 | Global Voices - Global Voices Online: Peru: Trans people off | Global Voices [Blog] | 1 | G | G | Peru decree |
| 11 | 3063813180 | First transgender judge hits out at ‘trans-hostile’ conspira | Telegraph.co.uk | 0 | P | P | McCloud |
| 12 | 3063814492 | Oil price slumps by 4pc despite Opec cuts | Telegraph.co.uk | 0 | P | N? | business live blog with McCloud entry |
| 13 | 3063946344 | Trans judge quits with parting shot at LGBT conspiracy theor | The Daily Telegraph | 0 | P | P | McCloud print |
| 14 | 3064045960 | Sorry, but this growing apology culture tells us all we need | Daily Mail | 0 | N | N | apology column; passing |
| 15 | 3064052107 | The Verdict Is In on the Supreme Court | New York Times (Online) | 1 | N | N | Dowd; passing |
| 16 | 3064159201 | Hillsborough teacher’s pronoun case gets federal hearing dat | Tampa Bay Times (Online) | 1 | G | L | trans teacher plaintiff |
| 17 | 3064220213 | Mom of Monarch High transgender athlete is recommended for f | TCA Regional News | 0 | L | L? | trans student focus; mother disciplined; G possible |
| 18 | 3064256063 | World: LGBTQ+ Pride Month starting to show its colors around | Asia News Monitor | 0 | G | G | Pride explainer; O possible |
| 19 | 3064458139 | Florida briefs | Orlando Sentinel | 1 | G | L | briefs; teacher case |
| 20 | 3064465068 | Mom of trans athlete could be fired | South Florida Sun - Sentinel | 1 | L | L? | Monarch copy |
| 21 | 3064685962 | Florida Politics: Jacksonville Bold for 6.5.24: Shes a rainb | Florida Politics | 1 | N | N | Jax digest passing |
| 22 | 3064706633 | Rainbow rally urges government for action on global 2SLGBTQI | University Wire | 1 | G | G | Vancouver rally; O possible |
| 23 | 3064707457 | Florida Politics: Diagnosis for 6.5.24: Checking the pulse o | Florida Politics | 1 | G | G | FL health digest; 1557 rule item + trans candidate |
| 24 | 3064719303 | AAP Rolling News Bulletin Jun 06, 1200 | AAP General News Wire | 0 | G | N? | AAP bulletin NSW item one mention |
| 25 | 3064724595 | AAP Rolling News Bulletin Jun 06, 1230 | AAP General News Wire | 0 | N | N? | AAP same item |
| 26 | 3064725702 | AAP Rolling News Bulletin Jun 06, 1300 | AAP General News Wire | 0 | N | N? | AAP same item |
| 27 | 3064729719 | AAP Rolling News Bulletin Jun 06, 1330 | AAP General News Wire | 0 | N | N? | AAP same item |
| 28 | 3064765190 | Trump backs mail-in voting. Will it last? | The Washington Post (Online) | 1 | N | N | WaPo newsletter passing |
| 29 | 3064823890 | Florida Politics: Sunburn The morning read of whats hot in F | Florida Politics | 1 | N | N | FL digest |
| 30 | 3064847001 | District panel recommended a suspension Committee did not as | South Florida Sun - Sentinel | 1 | G | L? | Monarch committee; inconsistent with copies |
| 31 | 3064861840 | Mom of transgender athlete is recommended for termination | Orlando Sentinel | 1 | L | L? | Monarch Orlando copy |
| 32 | 3064875135 | At 58, the oldest Miss Universe Canada contestant ever is pu | The Toronto Star (Online) | 0 | P | N | Miss Universe Canada; no trans legal professional; O possible |
| 33 | 3064917202 | Vancouver teen prodigy sues after his chess tournament win s | The Vancouver Sun (Online) | 0 | N | N | chess; related link |
| 34 | 3064923004 | National AIDS Trust: Qatar - Quash Conviction of British-Mex | Targeted News Service | 1 | L | N | Qatar; sexual orientation not trans |
| 35 | 3064953034 | Down: Verdict in on Supreme Court; and voters get last word | The Daily Herald (Online) | 0 | N | N | Dowd copy |
| 36 | 3065023302 | Campaigners mount legal challenge against puberty blockers b | The Guardian | 0 | G | G | UK puberty blocker challenge |
| 37 | 3065023334 | Qatar: Quash conviction of British-Mexican national sentence | Asia News Monitor | 0 | L | N | Qatar copy |
| 38 | 3065044415 | All the rage | The New Criterion | 1 | N | N | New Criterion passing |
| 39 | 3065092900 | 50 Cent Jokes About Not Catching Chlamydia After Lauren Boeb | Westword (Online) | 1 | N | N | 50 Cent passing |
| 40 | 3065346673 | Trans protester admits throwing bottle tomato juice over Pos | The Press | 0 | L | L | trans protester guilty plea NZ |
| 41 | 3065467231 | At 58, the oldest Miss Universe Canada contestant ever is pu | Guelph Mercury Tribune | 0 | P | N | Miss Universe copy |
| 42 | 3065467252 | At 58, the oldest Miss Universe Canada contestant ever is pu | DurhamRegion.com | 0 | P | N | Miss Universe copy |
| 43 | 3065467348 | At 58, the oldest Miss Universe Canada contestant ever is pu | The Brampton Guardian | 0 | P | N | Miss Universe copy |
| 44 | 3065467363 | At 58, the oldest Miss Universe Canada contestant ever is pu | DurhamRegion.com | 0 | P | N | Miss Universe copy |
| 45 | 3065467364 | At 58, the oldest Miss Universe Canada contestant ever is pu | MuskokaRegion.com | 0 | P | N | Miss Universe copy |
| 46 | 3065467391 | At 58, the oldest Miss Universe Canada contestant ever is pu | InsideHalton.com | 0 | P | N | Miss Universe copy |
| 47 | 3065467421 | At 58, the oldest Miss Universe Canada contestant ever is pu | MuskokaRegion.com | 0 | P | N | Miss Universe copy |
| 48 | 3065467531 | At 58, the oldest Miss Universe Canada contestant ever is pu | InsideOttawaValley.com | 0 | P | N | Miss Universe copy |
| 49 | 3065467549 | At 58, the oldest Miss Universe Canada contestant ever is pu | InsideToronto.com | 0 | P | N | Miss Universe copy |
| 50 | 3065467725 | At 58, the oldest Miss Universe Canada contestant ever is pu | YorkRegion.com | 0 | P | N | Miss Universe copy |
| 51 | 3065467733 | At 58, the oldest Miss Universe Canada contestant ever is pu | Mississauga News | 0 | P | N | Miss Universe copy |
| 52 | 3065477015 | International Bar Association: Economic Impact of the Legal  | Targeted News Service | 1 | G | N | IBA study passing |
| 53 | 3065478182 | Boston Foundation: The Equality Fund Announces $372,500 in G | Targeted News Service | 1 | G | O? | Boston Equality Fund grants; N possible |
| 54 | 3065504277 | A transgender man was in mental distress. Police wound up ki | The Washington Post (Online) | 1 | L | L | trans man killed by police; parents sue |
| 55 | 3065590674 | Sindh Human Rights Defenders Network holds a seminar on huma | The Regional Times of Sindh | 0 | G | N | Sindh seminar list |
| 56 | 3065601423 | ‘Baby Reindeer’ star Jessica Gunning on understanding Martha | Screen International | 0 | N | N | Baby Reindeer passing |
| 57 | 3065615057 | Government of New Brunswick applying for intervener status i | The Leader Post (Online) | 0 | G | G | NB intervener Bill 137 |
| 58 | 3065621154 | IS DONALD TRUMP DRIVING AMERICA TOWARDS CIVIL WAR? | The Sunday Guardian | 0 | N | N | civil war essay passing |
| 59 | 3065654375 | The Verdict Is In on the Supreme Court | New York Times | 1 | N | N | Dowd print |
| 60 | 3065693731 | 10 years of NALSA judgement: What has changed for transgende | Indian Express | 0 | G | G | NALSA 10 years |
| 61 | 3065764176 | US supreme court is corrupt and rotten | Irish Times | 0 | N | N | Irish Times passing |
| 62 | 3065770065 | Rogers playing keep-away for GOP nomination | Detroit Free Press | 1 | N | N | Rogers passing |
| 63 | 3065809980 | Mike Rogers playing keep-away for GOP nomination | Lansing State Journal | 1 | N | N | Rogers copy |
| 64 | 3065862149 | Anger as trans police can still subject women to strip-searc | Daily Mail | 0 | G | G | UK police strip-search policy |
| 65 | 3065866548 | Assistant A.G. Clarke Delivers Remarks at R.I. Attorney Gene | Targeted News Service | 1 | G | G? | DOJ hate crime remarks LGBTQI+ broad; N possible |
| 66 | 3065884161 | Meet our 2024 Maine Graduates to Watch | TCA Regional News | 0 | N | N or O | Maine grads; one profiled student trans |
| 67 | 3065896586 | Pageant queen | Toronto Star | 0 | P | N | Pageant queen same text |
| 68 | 3065925710 | Off the Kuff: Fifth Circuit partially upholds ruling that or | Off the Kuff [Blog] | 1 | G | N | Llano books; list mention |
| 69 | 3066061743 | United States: Assistant Attorney General Kristen Clarke Del | Asia News Monitor | 0 | G | G? | DOJ remarks copy |
| 70 | 3066095856 | Know your ABC: Australian media's big wake-up call | The Canberra Times | 0 | N | N | ABC column passing |
| 71 | 3066146979 | N.B. wants to be intervener in pronoun law court case; Sask. | Star - Phoenix | 0 | G | G | NB Bill 137 |
| 72 | 3066146981 | N.B. wants to be intervener in pronoun law court case; Sask. | Leader Post | 0 | G | G | NB Bill 137 copy |
| 73 | 3066194216 | OPINION: Meet our 2024 Maine Graduates to Watch | TCA Regional News | 0 | N | N or O | Maine grads opinion copy |
| 74 | 3066383405 | Judge Strikes Down Florida’s Ban on Transgender Care for Min | New York Times (Online) | 1 | G | G | FL ruling NYT online |
| 75 | 3066470867 | Federal judge strikes Florida ban on gender-affirming care f | Politico | 1 | G | G | FL ruling Politico |
| 76 | 3066558454 | Ahead of meeting, Superintendent Kent Pekel issues statement | TCA Regional News | 0 | G | G | district transgender guidelines |
| 77 | 3066559108 | At 58, the oldest Miss Universe Canada contestant ever is pu | NiagaraThisWeek.com (Online) | 0 | P | N | Miss Universe copy |
| 78 | 3066570779 | Gender diversity a ‘normal variation’ | The Australian | 0 | L | L | Australian family court trans child |
| 79 | 3066570796 | Gender diversity a ‘normal variation’ | The Australian | 0 | L | L | copy |
| 80 | 3066571988 | Congressman Wins G.O.P. Nomination for North Dakota Governor | New York Times (Online) | 1 | N | N | ND governor passing |
| 81 | 3066575731 | CBS EVENING NEWS for June 10, 2024, CBS | CBS Evening News | 1 | N | G | CBS segment Nassau trans athlete ban |
| 82 | 3066576107 | Hamas Sympathizers Face No Consequences; Biden Admin Is Lett | Ingraham Angle | 1 | N | G | Ingraham segments trans care minors |
| 83 | 3066618001 | Thug who assaulted shopkeeper charged under hate crime act | Glasgow Times | 1 | N | N | Glasgow act definition |
| 84 | 3066618727 | Florida Cannot Deny Minors Transgender Care | New York Times | 1 | G | G | FL ruling NYT print |
| 85 | 3066622579 | Florida Politics: Sunburn The morning read of whats hot in F | Florida Politics | 1 | G | G | FL digest full item on ruling |
| 86 | 3066624105 | Jury convicts Neenah man of killing Cashay Henderson | The Post - Crescent | 1 | L | L | Cashay Henderson victim |
| 87 | 3066644042 | Jury convicts Neenah man of killing Cashay Henderson | Oshkosh Northwestern | 0 | L | L | copy |
| 88 | 3066647636 | Judge calls DeSantis ban on transgender care unconstitutiona | The Washington Post (Online) | 1 | G | G | FL ruling WaPo |
| 89 | 3066721131 | News Decoder: A network of journalists across the world | News Decoder [BLOG] | 1 | O | N | News Decoder passing |
| 90 | 3066743886 | Gender diversity a ‘normal variation’, doctor tells court | The Australian (Online) | 0 | L | L | Aus family court online |
| 91 | 3066744592 | QUICK HITS | The Atlanta Journal - Constitution | 1 | G | G | AJC quick hits lead item FL ruling |
| 92 | 3066787686 | Judge hears case against Arizona birth certificates law | Arizona Daily Star | 1 | N | G? | citation only in ProQuest; subject terms trans/birth cert; L possible |
| 93 | 3066848246 | Jury finds Hunter Biden guilty on all charges in gun trial / | USA Today (Online) | 1 | G | G or N | USA Today podcast roundup item |
| 94 | 3066955433 | Rep. Becca Balint and Rep. Lizzie Fletcher Introduce Legisla | Targeted News Service | 1 | G | G | jury bill |
| 95 | 3066955901 | NEET UG Result 2024 Live Updates: FAIMA helds NTA responsibl | Indian Express | 0 | N | N | NEET applicant category |
| 96 | 3067013354 | PBS NewsHour for June 11, 2024 | PBS Newshour | 1 | N | N or G | PBS roundup item; set roundup rule |
| 97 | 3067020456 | Congresswoman Lizzie Fletcher and Congresswoman Becca Balint | Targeted News Service | 1 | G | G | jury bill copy |
| 98 | 3067103844 | The courts have become too politicized. Congress can help. | The Washington Post (Online) | 1 | G | N | WaPo editorial passing |
| 99 | 3067108421 | Is there a legislative fix for judicial overreach? | The Washington Post | 1 | G | N | print copy |
| 100 | 3067108469 | Family of man slain by Fairfax police files wrongful-death l | The Washington Post (Online) | 1 | L | L | Fairfax suit |
| 101 | 3067151523 | Armstrong Wins Primary For N. Dakota Governor | New York Times | 1 | N | N | ND passing |
| 102 | 3067247857 | AAP Rolling News Bulletin Jun 13, 2000 | AAP General News Wire | 0 | N | N | AAP netball passing |
| 103 | 3067267015 | False Claims, Real Harm - LGBT Ugandans Shut Out From Asylum | AllAfrica.com | 1 | L | L | Uganda asylum trans claimant; G possible |
| 104 | 3067286290 | Attorney Patricia Bolen named new Public Defender for Freder | TCA Regional News | 0 | P | N | public defender not identified as trans |
| 105 | 3067380645 | Unanimous Supreme Court preserves access to widely used abor | Sun Journal | 1 | N | N | related link |
| 106 | 3067432216 | Candidates Talk Trump, Social Media in A.G. Primary Debate | University Wire | 1 | G | N | Utah AG debate passing |
| 107 | 3067487848 | The left power list | New Statesman | 0 | N | N | NS list passing |
| 108 | 3067504343 | Why Domestic Violence Survivors Serve Time for Their Abusers | The Marshall Project | 1 | N | L | Marshall Project trans man prisoner |
| 109 | 3067536047 | Labour’s manifesto puts Starmer in spending ‘straitjacket’,  | Telegraph.co.uk | 0 | N | N | Labour manifesto blog passing Cass |
| 110 | 3067581818 | After years of turmoil, a fatal night | The Washington Post | 1 | L | L | Fairfax print feature |
| 111 | 3067617262 | Rally called to protest Victoria event featuring convoy orga | Times - Colonist | 0 | G | O | Victoria rally no law/policy |
| 112 | 3067843356 | (NATIONAL) Law-and-order crisis and other violations in Sind | Pakistan Press International | 0 | G | N | Pakistan HRPC passing |
| 113 | 3068028024 | Pickton gone, but evidence tied to notorious killer should r | The News (Online) | 0 | G | N | Pickton passing |
| 114 | 3068031111 | Port Townsend, YMCA sued over 2022 pool ban | Peninsula Daily News (Online) | 0 | L | L? | Port Townsend; trans employee central not party; G possible |
