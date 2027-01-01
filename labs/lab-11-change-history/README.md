# Lab 11: change history against approvals

Lesson 2.11 of the course 'Read-Only Audit and Account Security'. About 12 minutes. Work in this folder; run commands from the playground root.

## Task

1. Open `data/change_history.csv` (14 changes) and `data/approvals.json` (10 approvals). Times are UTC.
2. Complete `classify()` in `diff_history.py`: for each change return `OK`, `EXPIRED`, `VALUE_MISMATCH` or `NO_APPROVAL`. One approval covers one change.
3. Run `python -m checks lab-11`.
4. Fill `answers.txt`: the change that could cost the most, who you ask first, and one sentence about the time zone.

## Expected result

8 changes are OK; 6 are not: one mismatch, one expired, four without approval.

## Check yourself

```
python -m checks lab-11
```

The reference solution is in `solutions/lab-11-change-history/`: open it after you pass the check.
