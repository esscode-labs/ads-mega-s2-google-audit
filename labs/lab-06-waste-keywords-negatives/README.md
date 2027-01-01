# Lab 6: keywords and negatives

Lesson 2.6 of the course 'Read-Only Audit and Account Security'. About 8 minutes. Work in this folder; run commands from the playground root.

## Task

1. Open `waste_keywords.gaql` and add the conditions: zero conversions and cost of 100 or more (micros: 100000000) in WHERE. Run it and save the rows: `python -m gaql_engine labs/lab-06-waste-keywords-negatives/waste_keywords.gaql --format csv --out labs/lab-06-waste-keywords-negatives/answer.csv`.
2. In `data/keywords.csv` find a keyword with a low quality score that is not waste, and a keyword with an empty quality score that is not waste. Write both in `answers.txt` with the reason.
3. Which match type are the waste keywords, and how do they connect to the five terms from lab 5? Run `python -m gaql_engine queries/q05_existing_negatives.gaql` to see what is already blocked.
4. Write one negative keyword proposal in `negative.md`: the word, the match type, how you checked it over 180 days. Mark it a proposal.

## Expected result

The query returns 2 keywords: cheap tea and tea, both BROAD; a proposal that is not an action.

## Check yourself

```
python -m checks lab-06
```

The reference solution is in `solutions/lab-06-waste-keywords-negatives/`: open it after you pass the check.
