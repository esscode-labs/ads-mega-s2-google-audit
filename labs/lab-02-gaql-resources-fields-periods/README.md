# Lab 2: resources, fields and periods

Lesson 2.2 of the course 'Read-Only Audit and Account Security'. About 8 minutes. Work in this folder; run commands from the playground root.

## Task

1. Run `python -m gaql_engine queries/q03_first_report.gaql` and match every SELECT field to a column of `data/campaigns.csv`.
2. Predict the row count if you add `segments.device` for 5 campaigns and 3 device types (`device_rows`), and if you add `segments.date` over 30 days (`date_rows`). Confirm the second with `python -m gaql_engine queries/q03_daily_trend.gaql`.
3. Run `python -m gaql_engine labs/lab-02-gaql-resources-fields-periods/my_90d.gaql`. It uses LAST_90_DAYS: read the error text and copy it into `last_90_days_error`.
4. Fix `my_90d.gaql` with an explicit BETWEEN window of 90 days ending 2026-12-24 and run it again. Write the filter in `explicit_90_day_filter`.

## Expected result

15 device rows, 150 date rows, an error for LAST_90_DAYS that you read instead of guessing.

## Check yourself

```
python -m checks lab-02
```

The reference solution is in `solutions/lab-02-gaql-resources-fields-periods/`: open it after you pass the check.
