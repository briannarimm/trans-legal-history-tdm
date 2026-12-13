# Codebook

Version 2.0, 12 December 2026. Change the version number when a rule changes, and log it.

Two instruments:

- **Relevance (R)**: five codes. Used in Run 2 and as the first field of every later run.
- **Tone**: stance, frame, trans voice, name practice. Used on the legal datasets.

Labels used and label voice are not GPT codes. The notebook finds labels by string match.

## Relevance: five codes

Give each document one code. If two codes fit, the one higher in the table wins.

| Code | Name | Use when |
| --- | --- | --- |
| P | Trans legal professional | A transgender person who works in law is a subject of the document: lawyer, judge, magistrate, law professor, law student, paralegal, legal advocate employed as counsel |
| L | Trans party in a legal matter | A named or individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter, and code P does not apply |
| G | Law or policy about trans persons | The document is about a bill, statute, regulation, court ruling or policy that concerns transgender persons as a group, and no individual transgender party is in focus |
| O | Other trans coverage | Transgender persons or issues are a real subject, but there is no legal matter |
| N | Not relevant | Passing mention only, a different meaning of the search word, or an advertisement, index, correction, listing |

Decision rules:

1. A lawyer who represents a trans client is not code P unless the lawyer is trans.
   The document is L (client in focus) or G.
2. A judge who rules in a case about trans persons is not code P unless the judge is
   trans.
3. A ruling in a case with a named trans party is L when the story is about that person,
   and G when the story is about the rule and its effect on the group. If unsure, L.
4. A trans person who is a law student, bar applicant or legal scholar is P.
5. An obituary or profile of a trans lawyer is P.
6. A story about a gay, lesbian or bisexual legal professional with no transgender
   person is N for this project, or O if transgender issues are a real subject.
7. A review of a book, film or play is O, or N if the trans content is a passing mention.

Run 1 note: the Yes/No prompt asked about "a trans person practicing law". Its Yes rows
hold P and L mixed together, and some G.

## Tone instrument

Apply only to documents with relevance P, L or G, where the trans subject is the main
subject (M) or a substantial part (S) of the document.

| Variable | Field | Values |
| --- | --- | --- |
| Relevance | R | P, L, G, O, N |
| Centrality | C | M main subject; S substantial part; B brief mention |
| Stance | S | H hostile; M mocking or sensational; N neutral; Y sympathetic; X mixed |
| Frame | F | MED medical; CRI crime or deviance; SPE spectacle or curiosity; CIV civil rights; MOR moral or religious; CHI child protection; SPO fairness in sport; PRI privacy or safety; LEG legal-technical |
| Trans voice | V | Y a trans person is quoted or is the author; N not |
| Name practice | P | F follows the person's stated name and pronouns; D does not; X mixed; NA no named trans person |

### Stance

Stance is the position of the article's own voice toward its trans subject. It is not
the emotion of the words and not the outcome of the legal event.

- **H hostile.** The article voice presents trans persons or the trans subject as
  illegitimate, deceptive, dangerous or disordered.
- **M mocking or sensational.** The article voice treats the subject as a joke, a shock
  or a spectacle. Typical signs: pun headlines, stress on the body or on "before and
  after".
- **N neutral.** The article reports events and positions without taking one.
- **Y sympathetic.** The article voice treats the trans subject's position as legitimate
  and gives it human detail.
- **X mixed.** Two or more of the above in real balance, or not possible to decide.

Rules:

1. Judge the reporter's voice and the headline. Do not judge the quoted sources. A
   neutral report of a hostile speech is N.
2. An editorial, column or letter has the stance of its author.
3. A sympathetic article about a hostile law is Y. A hostile article about a friendly
   ruling is H.
4. Period vocabulary alone does not make an article hostile. A 1970 report that uses
   "transsexual" in a plain account of a court case is N.
5. Use X rarely. If X is over 15% of a sample, the definitions need work.

### Frame

One primary frame: the idea that organizes the article. Ask "what kind of problem does
this article say it is?"

| Code | The article treats the matter as |
| --- | --- |
| MED | a medical or psychological condition or treatment |
| CRI | crime, fraud, vice or deviance |
| SPE | a curiosity, a celebrity story or entertainment |
| CIV | discrimination, equality, civil rights |
| MOR | sin, morality, religious teaching, tradition |
| CHI | a risk to children, or parents' rights |
| SPO | fairness or safety in sport |
| PRI | privacy or safety in sex-separated spaces |
| LEG | a technical legal question: procedure, jurisdiction, statutory construction |

The frame list is a hypothesis. After the first 50 hand-coded documents, the author decides if
a frame is missing or two frames must merge. A change makes codebook version 2.1.

### Name practice

Applies when a named trans person is a subject. F: the article uses the name and
pronouns the person uses. D: the article uses a former name or other pronouns as its
own usage. X: both. NA: no named person. This variable describes practice. It applies a
present-day standard to past texts, so report it as description, not as blame.
