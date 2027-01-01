# Ads Operator, Section 2: read-only audit and account security playground

For use with the course 'Read-Only Audit and Account Security' (Section 2 of the mega course). Synthetic data, fictional brand.

Practice repository for Section 2. You run the course's real `.gaql` query files **offline**, on the synthetic Google-style account of a fictional tea brand (Lumen Tea Co.), review a synthetic access export and a synthetic change history, and check your own answers with one command. No ad account, no keys, no network. Nothing here talks to any ad platform. Field names, export shapes and limits are "API-shaped, not the real API" and UNVERIFIED against a live account: check the docs for your version.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs the requirements by itself).
3. In the terminal run `python -m gaql_engine queries/q03_first_report.gaql`. You should see a table of 6 campaigns.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m gaql_engine queries/q03_first_report.gaql`.

## How it works

- `queries/`: the 24 course queries (`q02_` to `q08_`; the prefix is a stable topic code). `python -m gaql_engine queries/<file>.gaql [--format table|csv|json] [--out file]`. `gaql_engine/MAPPING.md` lists what the engine supports. The engine is read-only by construction: it refuses anything that does not start with `SELECT`.
- `data/`: the account export (CSV, money in micros), `access_export.json`, `change_history.csv` and `approvals.json` (labs 10 and 11), `accounts_s2.json` (the account map used by the evidence lint), and `fixtures/` (shared with Section 1: do not edit).
- `harness/` and `templates/evidence.md`, `templates/session-log.md`: copied from Section 1 and kept byte-identical by a test. `evidence.py` is the evidence-file lint that lab 12 uses.
- `labs/lab-NN-slug/`: one folder per lesson (NN is the lesson number). Each has a `README.md` with the task and the starter files.
- `checks/`: `python -m checks lab-07` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `python -m checks score` prints the graded checklist of lab 12. `--solutions` runs the same on the reference solutions.
- `hunt/seeded.pack`: the planted findings and decoys, packed so they are not browsable as text. A courtesy against casual spoilers, not security; unpacking it before lab 12 only spoils the lab.
- `snapshots/`: the frozen output of every query; a test compares it with the engine.
- `solutions/`: reference answers. Open after submitting. `ANSWER_KEY.md` is for lab 12: not before you submit.
- `tests/`: `pytest -q` tests the repository itself (starters fail with a message, solutions pass, shared files and snapshots do not drift).

## Labs

| Lab | Lesson | Folder | Check |
|---|---|---|---|
| 1 | 2.1 | `labs/lab-01-account-map/` | `python -m checks lab-01` |
| 2 | 2.2 | `labs/lab-02-gaql-resources-fields-periods/` | `python -m checks lab-02` |
| 3 | 2.3 | `labs/lab-03-gaql-micros-and-compatibility/` | `python -m checks lab-03` |
| 4 | 2.4 | `labs/lab-04-gaql-filters-files-paging/` | `python -m checks lab-04` |
| 5 | 2.5 | `labs/lab-05-waste-search-terms/` | `python -m checks lab-05` |
| 6 | 2.6 | `labs/lab-06-waste-keywords-negatives/` | `python -m checks lab-06` |
| 7 | 2.7 | `labs/lab-07-waste-device-schedule-geo/` | `python -m checks lab-07` |
| 8 | 2.8 | `labs/lab-08-waste-budget-limited/` | `python -m checks lab-08` |
| 9 | 2.9 | `labs/lab-09-ads-assets-landing-pages/` | `python -m checks lab-09` |
| 10 | 2.10 | `labs/lab-10-access-review/` | `python -m checks lab-10` |
| 11 | 2.11 | `labs/lab-11-change-history/` | `python -m checks lab-11` |
| 12 | 2.12 | `labs/lab-12-findings-fix-list-report/` | `python -m checks lab-12`, `python -m checks score` |

Lab 12 is the graded checkpoint: it runs on the same data as labs 1 to 11 and passes with 80 of 100 points, no decoy listed as a finding and no full e-mail address in the report.

## Troubleshooting

- `No module named gaql_engine`: run commands from the playground root folder (the one with this README).
- `error: Unsupported field ...`: the engine names the field and lists the supported ones. The course query pack uses only supported fields.
- `error: Invalid date range LAST_90_DAYS`: expected in lab 2. Use `segments.date BETWEEN 'YYYY-MM-DD' AND 'YYYY-MM-DD'`.
- A lab starter fails with a message: that is the starting point. Read the hint and the lab README.

Honest limits: a lint and a checklist reduce risk; they do not replace a person who reads the access list and the change history in the real account. Use only synthetic data here, and never paste a real export into an assistant.
