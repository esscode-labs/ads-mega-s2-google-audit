# Lab 1: build the account map

Lesson 2.1 of the course 'Read-Only Audit and Account Security'. About 8 minutes. Work in this folder; run commands from the playground root.

## Task

1. Run `python -m gaql_engine queries/q02_account_info.gaql` and `python -m gaql_engine queries/q02_campaign_map.gaql`. Open `data/account_info.csv` for the client time zone.
2. Write the currency, the account time zone and the client time zone in `answers.txt`.
3. Count the campaigns that belong in the audit, name the excluded ones and why, and write the bidding strategy of each campaign.
4. Write the first lines of your future report in `report_first_lines`.

## Expected result

Four campaigns in the audit; two excluded (Local Services, paused Winter Promo); the account zone differs from the client zone.

## Check yourself

```
python -m checks lab-01
```

The reference solution is in `solutions/lab-01-account-map/`: open it after you pass the check.
