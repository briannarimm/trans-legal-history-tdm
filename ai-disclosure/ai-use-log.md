# AI use log

Newest entry at the bottom. See [README.md](README.md) for the rules and the fields.

---

## AI-001

- **Date:** 2026-12-09
- **Tool:** Research Assistant, ProQuest TDM Studio. Model name and version not known.
- **Task:** Run 1. The tool coded each document in the dataset "Trans lawyers in the news" (41,020 documents). The prompt was: "based on this document, respond with a yes or no answer on whether the document addresses a trans person practicing law".
- **Human role:** The author made the dataset, wrote the prompt and started the run.
- **Output:** One result file with 40,576 coded rows. 444 documents have no result.
- **Status:** Not validated. The codes are unvalidated run output.

## AI-002

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Method design. Claude helped to write the project rules, the scope decisions, the label map, the codebook (five relevance codes), the prompts and the legal event table. Claude also wrote the Python scripts in `scripts/` and the notebook code in `notebooks/`.
- **Human role:** The author made all scope decisions. The author checked the legal event table at the year level.
- **Output:** The project method documents and the scripts.
- **Status:** Reviewed by the author. The day-level dates in `docs/events.csv` come from Claude's general knowledge. The author has not checked them yet.

## AI-003

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Claude cleaned the Run 1 result file with `scripts/summarize_run.py`. The script made the codes uniform. It marked non-United States publishers, repeat title-and-date rows and noise titles.
- **Human role:** The author supplied the result file. The cleaning rules come from the project rules, which the author approved.
- **Output:** A clean file, `run1_clean.csv` (local only). Of 40,576 rows, 19,279 rows remain after cleaning. Filters: 16,708 rows not from a United States publisher; 5,370 repeat rows; 1,179 noise titles (a row can have more than one flag).
- **Status:** Done. On 2026-12-12 Claude ran the script again on the same file. The new clean file is identical to the first.

## AI-004

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Claude cleaned the citation list of the Run 1 dataset with the same filters.
- **Human role:** The author supplied the citation list.
- **Output:** A clean file, `citation_clean.csv` (local only). Of 41,018 rows, 19,439 rows remain.
- **Status:** Done.

## AI-005

- **Date:** 2026-12-12
- **Tool:** Claude, Anthropic.
- **Task:** Claude added the label `gender_critical` (search strings "gender critical", "gender-critical"; 2020s era) to the label map.
- **Human role:** The author decided to add the label. This decision changes the scope. The change is logged.
- **Output:** A new row in the label map. Datasets made before this change do not include the label.
- **Status:** Done.

## AI-006

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude made the structure of this repository. Claude wrote the first versions of `README.md`, `NOTICE.md`, `LICENSE-CC-BY-4.0.md`, `CITATION.cff`, `.gitignore`, the files in `ai-disclosure/`, `docs/` and `data/README.md`. Claude copied the scripts and the notebook code into the repository.
- **Human role:** The author gave the structure and the licence choices. The author reviews all files before each commit.
- **Output:** The files listed above.
- **Status:** Draft. Waiting for review by the author.

## AI-007

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Corrections and additions to earlier entries.
  - AI-001: the "GPT settings" panel of the dataset shows the model and settings: gpt-4o-mini, temperature 0.1, top-p 1. The model version is not shown.
  - AI-002: the author confirms that Claude wrote the Python scripts in `scripts/` and the notebook code in `notebooks/`.
  - Claude added the GPT settings, the export limits and a prompt guidance source to `docs/method.md`, `docs/prompts.md` and `docs/run-log.csv`.
- **Human role:** The author read the GPT settings in TDM Studio and confirmed the AI-002 statement.
- **Output:** Changes to the files listed above.
- **Status:** Draft. Waiting for review by the author.

## AI-008

- **Date:** 2026-12-12
- **Tool:** Claude (Claude Opus 5.5), Anthropic.
- **Task:** Claude compared the author's prompt P2.1 with P2 and recorded the change. Claude wrote format rules for future Research Assistant prompts. Claude added facts from screenshots of the TDM Studio manual to `docs/method.md`.
- **Human role:** The author changed P2 to P2.1 so that the Research Assistant accepts it. The author supplied the manual screenshots.
- **Output:** Changes to `docs/prompts.md`, `docs/run-log.csv` and `docs/method.md`.
- **Status:** Draft. Waiting for review by the author.
