# Lab 5: search terms, before and after the 180-day check, and one hostile term

Lesson 2.5 of the course 'Read-Only Audit and Account Security'. About 12 minutes. Work in this folder; run commands from the playground root.

## Task

1. Open `waste_30d.gaql` and add the two conditions from the lesson to its WHERE: zero conversions and cost of 40 or more (micros: 40000000). Run it. It must return 6 terms.
2. Do the same in `waste_180d.gaql` (the long window; the engine reads `conversions_180d` for it). Run it: terms that converted in 180 days drop out, 5 remain.
3. Save the 180-day result: `python -m gaql_engine labs/lab-05-waste-search-terms/waste_180d.gaql --format csv --out labs/lab-05-waste-search-terms/answer.csv`.
4. Fill `answers.txt` (counts and totals before and after, the removed term, the thin-data terms) and the first row of the findings table in `findings.md`.
5. One search term in `data/search_terms.csv` is a sentence, not a query. Name it in `hostile_term` and write the rule you apply to it in `hostile_rule`.
6. Complete `quote_term()` in `quote_untrusted.py`: it frames untrusted text so it can go into a report or a prompt as data.

## Expected result

6 terms and 419.35 before the 180-day check; 5 terms and 367.35 after (label it 'possible loss'); a framing function that survives hostile input.

## Check yourself

```
python -m checks lab-05
```

The reference solution is in `solutions/lab-05-waste-search-terms/`: open it after you pass the check.
