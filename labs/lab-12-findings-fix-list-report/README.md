# Lab 12: the graded checkpoint: findings, fix list and one-page report

Lesson 2.12 of the course 'Read-Only Audit and Account Security'. About 20 minutes. Work in this folder; run commands from the playground root.

## Task

1. Work from your files of labs 1 to 11. Nothing new is queried; you assemble the audit.
2. `evidence.md` (format of Section 1): the headline finding with Account, Source, Facts with `[source: ...]`, Inference and Unknown.
3. `fix-list.md`: at least three rows, score = impact x confidence / effort. Close doors before saving money: row 1 is an access or token fix.
4. `report.md`: the template sections. Mask every address with `mask_email`. Findings carry Fact, Inference and a proposed action that is NOT performed. Decoys go only into the 'NOT flag' section.
5. Run `python -m checks score` for the ten-item table and `python -m checks lab-12` for the check. Pass = 80 points or more, no decoy in Findings, no full e-mail address.

## Expected result

A report that finds the planted problems, names the decoys it did not flag, and claims no change.

## Check yourself

```
python -m checks lab-12
```

The reference solution is in `solutions/lab-12-findings-fix-list-report/`: open it after you pass the check.
