# Lab 4: filters, files, paging and quota

Lesson 2.4 of the course 'Read-Only Audit and Account Security'. About 10 minutes. Work in this folder; run commands from the playground root.

## Task

1. Run `python -m gaql_engine queries/q05_search_terms_waste.gaql --format csv --out out/terms.csv` (or open `data/search_terms.csv`). In code or a spreadsheet keep the terms with cost 40 or more and zero conversions: how many (`before_count`)? How many remain after you drop the terms with conversions in `conversions_180d` (`after_count`)?
2. Add up the cost in dollars (micros / 1,000,000) of the 10 most expensive rows (`sum_first10`) and of all rows (`sum_all`). How much does the truncated sum understate (`understated_by`)?
3. For each condition write `WHERE` or `code`: campaign status; period; zero conversions and 25+ clicks; the cost threshold of 40.
4. Open `query_log.csv`. Add one row for each CSV file in `data/` (9 files): `result_file` = `data/<name>.csv`, `rows` = number of data rows without the header.
5. Think of a query with a segment that would return more than 10,000 rows on a real account. Write two ways to shrink it (`shrink_1`, `shrink_2`), and a command that saves a result to a file named by query and period (`command`).

## Expected result

6 terms before the 180-day check, 5 after; the top-10 sum understates the total; a log with 9 rows whose counts match the files.

## Check yourself

```
python -m checks lab-04
```

The reference solution is in `solutions/lab-04-gaql-filters-files-paging/`: open it after you pass the check.
