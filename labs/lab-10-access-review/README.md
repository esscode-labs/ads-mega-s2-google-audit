# Lab 10: review the access export

Lesson 2.10 of the course 'Read-Only Audit and Account Security'. About 12 minutes. Work in this folder; run commands from the playground root.

## Task

1. Open `data/access_export.json`: users with roles, 2FA flags and last logins, and API tokens with scope and purpose. It is synthetic; the field names are invented for the course.
2. Open `access_review.py`. The docstring lists the rules. Complete `mask_email`, `review` and `render`.
3. Run `python -m checks lab-10`. It compares your findings with the seeded ones: a missing finding and a false positive both fail.
4. Print your report with `python -c "import json, access_review as a; print(a.render(a.review(json.load(open('../../data/access_export.json')))))"` from this folder and read it as the owner would: no full addresses, tokens named by id.

## Expected result

11 findings: unknown 2FA is reported as unknown, never as missing; no full e-mail address in the printed report.

## Check yourself

```
python -m checks lab-10
```

The reference solution is in `solutions/lab-10-access-review/`: open it after you pass the check.
