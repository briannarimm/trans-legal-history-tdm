# AI disclosure

This folder records all use of AI tools in the project.

## Why the log exists

The essay is public. Readers must know which parts of the work an AI tool did. Readers must also know which parts a person checked.

## Rules

1. Each use of an AI tool gets one entry in [ai-use-log.md](ai-use-log.md).
2. Add the entry on the day of the use.
3. Do not delete an entry. To correct an entry, add a new entry that refers to it.
4. Write the entries in ASD-STE100 Simplified Technical English.
5. Give numbers only from files that the project has.

## Fields of an entry

| Field | Contents |
| --- | --- |
| ID | `AI-NNN`, in sequence |
| Date | Date of the use (YYYY-MM-DD) |
| Tool | Tool name, company and model, if known |
| Task | The work that the tool did |
| Human role | The decisions and checks that a person did |
| Output | Files or results that the tool made |
| Status | Draft, reviewed, or validated |

## Tools in the project

| Tool | Company | Use |
| --- | --- | --- |
| Claude | Anthropic | Method design, code, data cleaning, documentation |
| Research Assistant in ProQuest TDM Studio | ProQuest | GPT coding of each document against a prompt. Model: gpt-4o-mini; temperature 0.1; top-p 1 (GPT settings panel, read on 2026-12-12). |

## What AI tools do not do

- AI tools do not write the argument or the prose of the essay. The author writes them.
- No AI tool outside TDM Studio receives article text.
- GPT codes are not findings until a hand-coded sample validates them.
