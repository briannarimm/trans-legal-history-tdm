# Data dictionary

This file describes the columns of the project's data files. The files stay in the local `data/` folder. See [../data/README.md](../data/README.md).

## Result file from the Research Assistant

File name: `<number>-<DatasetName>_project_results.csv`. One row for each coded document.

| Column | Contents |
| --- | --- |
| `Analysis` | The answer of the Research Assistant, as free text |
| `GOID` | ProQuest document ID |
| `Title` | Article title |
| `Date` | Publication date (YYYY-MM-DD) |
| `Source Type` | For example: Newspapers, Magazines, Scholarly Journals |
| `Authors` | Author names, as a list |
| `Publication ID` | ProQuest publication ID |
| `Publication Title` | Name of the publication |
| `Publisher City` | City of the publisher |
| `Publisher Province` | State or province of the publisher. Can be empty. |
| `ISBN` | Usually empty |
| `URL` | `https://www.proquest.com/docview/<GOID>` |

## Clean file

`scripts/summarize_run.py --clean-out` writes all columns of the result file, plus these columns:

| Column | Contents |
| --- | --- |
| `code` | The answer in a uniform form (for example, "Yes." becomes `YES`) |
| `parsed_ok` | 1 if the answer has a permitted form, else 0 |
| `year` | Year from `Date` |
| `is_us` | 1 if `Publisher Province` is a United States state code or state name, else 0 |
| `is_noise` | 1 if the title shows an advertisement, correction, index or similar item, else 0 |
| `is_dup` | 1 if the row repeats the title and date of an earlier row, else 0 |
| `keep` | 1 if `is_us = 1`, `is_dup = 0`, `is_noise = 0` and `parsed_ok = 1`, else 0 |
| `f_<FIELD>` | One column for each field of a multi-field answer (for example `f_S` for stance) |

## Citation list

The citation list has the same metadata columns as the result file, without `Analysis` and `URL`. The clean citation list adds `year`, `is_us`, `is_noise`, `is_dup` and `keep`.

## Label counts (planned)

The Workbench notebook in `notebooks/` writes one row for each year and publication. It has one column for each label ID in [method.md](method.md), plus `n_docs` and `n_any_label`.

## Legal events

[events.csv](events.csv) has these columns:

| Column | Contents |
| --- | --- |
| `event_id` | E01, E02, and so on |
| `date` | Event date |
| `date_precision` | `day` or `year` |
| `event` | Name of the case, statute or action |
| `type` | Case, statute, ordinance, guidance, executive action, and so on |
| `relevance` | Why the event is in the table |
| `date_checked` | Empty until the author checks the day-level date |
