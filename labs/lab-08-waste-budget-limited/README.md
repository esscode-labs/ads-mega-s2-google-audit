# Lab 8: budget and 'limited by budget'

Lesson 2.8 of the course 'Read-Only Audit and Account Security'. About 8 minutes. Work in this folder; run commands from the playground root.

## Task

1. Run `python -m gaql_engine queries/q06_budget_limited.gaql`. Compute the cost per conversion of each search campaign (cost_micros / 1,000,000 / conversions).
2. Fill `answer.csv` (one row per search campaign): `budget_limited` = `yes` when a large share of impressions is lost to budget (10% or more here), otherwise `no`.
3. For the not-limited group write one sentence: why more budget will not fix a loss to rank (`rank_sentence`).
4. Add the caveat that cost per conversion is not final until tracking is checked (`caveat`).

## Expected result

One campaign is budget-limited; the campaign with the worst cost per conversion loses to rank, not to budget.

## Check yourself

```
python -m checks lab-08
```

The reference solution is in `solutions/lab-08-waste-budget-limited/`: open it after you pass the check.
