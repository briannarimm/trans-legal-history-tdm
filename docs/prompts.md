# Prompt templates for the Research Assistant tool

The Research Assistant applies one prompt to each document and writes the answer in the
`Analysis` column. Three design rules follow from Run 1:

1. **Closed answers.** Name every permitted answer. Free text cannot be counted.
2. **One line, fixed format.** State the exact output form and forbid other words and
   punctuation. Run 1 returned "Yes" and "Yes." for the same answer.
3. **Definitions inside the prompt.** The model sees only the prompt and the document.
   It does not see the codebook.

Every prompt has a version. A changed word makes a new version.

## Format rules for the Research Assistant

Learned from P2 (2026-12-12). Write every prompt for the tool in this form:

1. One paragraph of plain text. No line breaks, no empty lines.
2. No Markdown: no headings, no list markers, no tables, no bold.
3. Put the code definitions in the prompt, in the sentences (for example "P = ...").
4. Put the decision rules as plain sentences.
5. End with the exact answer form: one fixed code, no other words, no punctuation.
6. For a multi-field answer (P3), give the answer form as an example in the same paragraph (for example `R=L;C=M;S=N;F=CIV;V=Y;P=F`). Test this on the small dataset first.

The tool did not give a reason when it refused P2. The cause can be the line breaks, the heading or the list markers. The rules above remove all three. Test each version on the
small test dataset first (rule 6).

## P1 (Run 1, archived)

```
based on this document, respond with a yes or no answer on whether the document addresses a trans person practicing law
```

Problem: "addresses" and "practicing law" left litigants, clients and rulings open.

## P2 Relevance, five codes (archived: not accepted by the tool)

```
You are coding a news document for a research study. Read the document and choose the ONE code that fits best.

P = A transgender person who works in law is a subject of the document. Examples: a transgender lawyer, judge, law professor, law student or paralegal.
L = An individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter, and no transgender person who works in law is a subject.
G = The document is about a bill, statute, regulation, court ruling or policy that concerns transgender people as a group, and no individual transgender person is in focus.
O = Transgender people or issues are a real subject of the document, but there is no legal matter.
N = None of the above. Use N for a passing mention, for an advertisement, an index, a correction or a listing, and when the document is not about transgender people.

Rules:
- A lawyer or judge who is not transgender does not make the code P.
- If two codes fit, choose the one that comes first in this order: P, L, G, O, N.

Respond with exactly one capital letter: P, L, G, O or N. No other words. No punctuation.
```

## P2.1 Relevance, five codes (Run 2 test, accepted)

Date: 2026-12-12. The Research Assistant did not accept P2. The author changed the layout of P2 to P2.1. The tool accepted P2.1.

```
You are coding a news document for a research study. Read the document and choose the ONE code that fits best. P = A transgender person who works in law is a subject of the document. Examples: a transgender lawyer, judge, law professor, law student or paralegal. L = An individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter, and no transgender person who works in law is a subject. G = The document is about a bill, statute, regulation, court ruling or policy that concerns transgender people as a group, and no individual transgender person is in focus. O = Transgender people or issues are a real subject of the document, but there is no legal matter. N = None of the above. Use N for a passing mention, for an advertisement, an index, a correction or a listing, and when the document is not about transgender people. A lawyer or judge who is not transgender does not make the code P. If two codes fit, choose the one that comes first in this order: P, L, G, O, N. Respond with exactly one capital letter: P, L, G, O or N. No other words. No punctuation.
```

Changes from P2 to P2.1:

1. All text is in one paragraph. P2 had line breaks and empty lines.
2. The heading "Rules:" is removed.
3. The list markers ("- ") before the two rules are removed.

The words of the instructions, the code definitions and the answer format did not change. Thus, P2 and P2.1 ask the same question. Results are comparable.

## P2.2 Relevance, five codes (Run 2, full run)

Date: 2026-12-12. The author used P2.2 for the full Run 2. P2.1 was used for the test run R02-test.

```
You are coding a news document for a research study. Read the document and choose the ONE code that fits best. P = A transgender person who works in law is a subject of the document (e.g., a transgender lawyer, judge, law professor, law student or paralegal). L = An individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter, and no transgender person who works in law is a subject. G = The document is about a bill, statute, regulation, court ruling or policy that concerns transgender people as a group, and no individual transgender person is in focus. O = Transgender people or issues are a real subject of the document, but there is no legal matter. N = None of the above. Use N for a passing mention, for an advertisement, an index, a correction or a listing, and when the document is not about transgender people. A lawyer or judge who is not transgender does not make the code P. If two codes fit, choose the one that comes first in this order: P, L, G, O, N. Respond with exactly one capital letter: P, L, G, O or N. No other words. No punctuation.
```

Change from P2.1 to P2.2: in the definition of P, the examples are in parentheses after "e.g.,". P2.1 had a separate sentence that starts with "Examples:". No other word changed. The meaning of the codes is the same.

Limit: the test run used P2.1, not P2.2. The change is small, but the full run used a prompt that was not tested first (rule 6).

## P3 Tone, one line (legal datasets)

Before use, put P3 into one paragraph. Follow the format rules above.

Use after P2 works. One run returns all fields.

```
You are coding a news document for a research study on press coverage of transgender people. Read the document. Answer six fields.

R (relevance): P = a transgender person who works in law is a subject. L = an individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter. G = the document is about a law, ruling or policy on transgender people as a group. O = transgender people are a real subject but there is no legal matter. N = none of these, or an advertisement, index, correction or listing. If two fit, choose the first in the order P, L, G, O, N.

C (centrality): M = transgender people or a transgender person are the main subject. S = a substantial part. B = a brief mention.

S (stance of the article's own voice toward its transgender subject; judge the reporter's voice and the headline, not the quoted sources): H = hostile: presents the subject as illegitimate, deceptive, dangerous or disordered. M = mocking or sensational: treats the subject as a joke, a shock or a spectacle. N = neutral: reports without taking a position. Y = sympathetic: treats the subject's position as legitimate. X = mixed or not possible to decide. Old vocabulary alone does not make a document hostile.

F (main frame: what kind of problem the document says this is): MED = medical or psychological. CRI = crime or deviance. SPE = curiosity, celebrity or entertainment. CIV = discrimination and civil rights. MOR = morality or religion. CHI = risk to children or parents' rights. SPO = fairness in sport. PRI = privacy or safety in sex-separated spaces. LEG = technical legal question.

V (voice): Y = a transgender person is quoted or is the author. N = not.

P (names): F = the document uses the name and pronouns that the transgender person uses. D = it does not. X = both. NA = no named transgender person.

If R is N, answer the other fields with NA.

Respond with exactly one line in this form and nothing else:
R=L;C=M;S=N;F=CIV;V=Y;P=F
```

## P3.1 Tone, one line (Run 3, full run)

- **Date:** 2026-12-12.
- **Dataset:** legal-core-voices (95,394 documents).
- **Run:** R03. No small test run.
- **Change from P3:** The text is the same as P3, word for word. The only change is the form: one paragraph, as the format rules above require.
- **Tool note:** The screen showed "Analyzing full dataset (50,000 of 95394 docs)". The author confirmed that the tool analyzes a maximum of 50,000 documents in one run. How the tool selects the documents is not known.

```
You are coding a news document for a research study on press coverage of transgender people. Read the document. Answer six fields. R (relevance): P = a transgender person who works in law is a subject. L = an individual transgender person is a party, defendant, complainant, prisoner or witness in a legal matter. G = the document is about a law, ruling or policy on transgender people as a group. O = transgender people are a real subject but there is no legal matter. N = none of these, or an advertisement, index, correction or listing. If two fit, choose the first in the order P, L, G, O, N. C (centrality): M = transgender people or a transgender person are the main subject. S = a substantial part. B = a brief mention. S (stance of the article's own voice toward its transgender subject; judge the reporter's voice and the headline, not the quoted sources): H = hostile: presents the subject as illegitimate, deceptive, dangerous or disordered. M = mocking or sensational: treats the subject as a joke, a shock or a spectacle. N = neutral: reports without taking a position. Y = sympathetic: treats the subject's position as legitimate. X = mixed or not possible to decide. Old vocabulary alone does not make a document hostile. F (main frame: what kind of problem the document says this is): MED = medical or psychological. CRI = crime or deviance. SPE = curiosity, celebrity or entertainment. CIV = discrimination and civil rights. MOR = morality or religion. CHI = risk to children or parents' rights. SPO = fairness in sport. PRI = privacy or safety in sex-separated spaces. LEG = technical legal question. V (voice): Y = a transgender person is quoted or is the author. N = not. P (names): F = the document uses the name and pronouns that the transgender person uses. D = it does not. X = both. NA = no named transgender person. If R is N, answer the other fields with NA. Respond with exactly one line in this form and nothing else: R=L;C=M;S=N;F=CIV;V=Y;P=F
```

## P3 split (fallback)

If the test run shows that the one-line form breaks (missing fields, added words, fields
out of order in more than 2% of rows), run one variable for each run. Keep the
definitions and end each prompt with a single-code instruction, for example:

```
Respond with exactly one capital letter: H, M, N, Y or X. No other words. No punctuation.
```

A split costs more runs but gives cleaner output. Log each as P3-S, P3-F, P3-V, P3-P.

## Checklist for a new prompt

- [ ] Every permitted answer is named and defined in the prompt.
- [ ] A tie rule says which code wins.
- [ ] The last line fixes the output form.
- [ ] The prompt has a version label and is saved in the run log word for word.
- [ ] The test dataset run returned the fixed form in 98% or more of rows.
- [ ] The author read ten test results against their documents.

## Source

General prompt guidance: OpenAI Help Center, "Best practices for prompt engineering with the OpenAI API", https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-the-openai-api (accessed 2026-12-12). ProQuest refers Research Assistant users to this guide. The Research Assistant uses gpt-4o-mini, temperature 0.1, top-p 1 (see [method.md](method.md), section 1.1).
