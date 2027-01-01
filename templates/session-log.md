# Session log: <task>

Format: one line per step, appended BEFORE the step (started) and AFTER it (done). Never edit old lines.
Write what was run and which file came out, never a token or a customer value.

| Time | Step | What was run | Output file | Status |
|---|---|---|---|---|
| <time zone-aware time> | 1 | <read-only pull of the last 7 days> | <reports/pull-1.csv> | done |
| <time> | 2 | <check that the totals tie out> | <evidence/e1.md> | started |

Resume rule: find the last `started` without a `done`, check the real state, then continue.
