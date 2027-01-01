# Lab 7: device, schedule and geography

Lesson 2.7 of the course 'Read-Only Audit and Account Security'. About 8 minutes. Work in this folder; run commands from the playground root.

## Task

1. Open `zero_conv_segments.gaql`, add the condition for zero conversions, run it and save: `python -m gaql_engine labs/lab-07-waste-device-schedule-geo/zero_conv_segments.gaql --format csv --out labs/lab-07-waste-device-schedule-geo/answer.csv`.
2. For each segment decide: real waste or noise? Criteria: clicks and share of spend (compare with `data/devices.csv`). Fill `noise_segment`, `watch_segment` and `why`.
3. Also run `python -m gaql_engine queries/q06_hour_of_day.gaql` and `queries/q06_day_of_week.gaql`. Write one sentence for the report about the account and client time zone difference and what it does to hourly data (`time_zone_sentence`).

## Expected result

2 zero-conversion segments: Tea Subscriptions / TABLET is noise, Generic Broad / SEARCH_PARTNERS is one to watch.

## Check yourself

```
python -m checks lab-07
```

The reference solution is in `solutions/lab-07-waste-device-schedule-geo/`: open it after you pass the check.
