# Lab 3: micros and field compatibility

Lesson 2.3 of the course 'Read-Only Audit and Account Security'. About 8 minutes. Work in this folder; run commands from the playground root.

## Task

1. Open `cost_per_conv.py` in this folder and complete the four TODOs. It reads the campaigns through the offline engine.
2. Run `python labs/lab-03-gaql-micros-and-compatibility/cost_per_conv.py`. It writes `cost_per_conv.csv`: cost in dollars and cost per conversion of the 4 search campaigns.
3. Write a query that selects `segments.conversion_action_name` and `metrics.cost_micros` together and run it with `python -m gaql_engine`. Read the error: which rule does it break? Write it in `rule_broken`.
4. Run `python -m gaql_engine queries/q03_daily_trend.gaql`. In `broken_tag_pattern` write one sentence: which pattern in the daily rows makes you suspect a broken tag?

## Expected result

A CSV with four cost-per-conversion rows computed from micros, and the compatibility rule in your own words.

## Check yourself

```
python -m checks lab-03
```

The reference solution is in `solutions/lab-03-gaql-micros-and-compatibility/`: open it after you pass the check.
