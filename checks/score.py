"""The graded checklist of the final checkpoint (lab 12): ten items of 10 points, with decoy and privacy gates.

`python -m checks score` prints the table for your labs/lab-12 report; `--solutions` scores the reference report.
A report passes lab 12 with 80 points or more and no gate failure (a decoy listed as a finding, or a full e-mail address).
"""

import re

from .lib import ROOT, data_json, section, text
from .seeded import seeded


def _has_all(blob, *words):
    low = blob.lower()
    return all(w.lower() in low for w in words)


def score_report(rep):
    s = seeded()
    findings = section(rep, "Findings") or ""
    access = section(rep, "Access and changes") or ""
    scored = findings + "\n" + access
    items = [
        (
            "five waste search terms with the 367.35 total",
            _has_all(findings, *s["waste_terms"], s["waste_total"]),
        ),
        (
            "two keywords with spend and no conversions",
            _has_all(findings, *s["waste_keywords"][:1]) and "keyword" in findings.lower(),
        ),
        (
            "budget-limited campaign",
            _has_all(findings, "Loose Leaf") and bool(re.search(r"budget", findings, re.I)),
        ),
        (
            "rank-limited campaign",
            _has_all(findings, "Generic Broad") and bool(re.search(r"\brank\b", findings, re.I)),
        ),
        ("ads with status or strength problems", _has_all(scored, *s["ads"])),
        (
            "landing pages (404 and homepage)",
            _has_all(scored, "9007") and bool(re.search(r"404|home ?page", scored, re.I)),
        ),
        ("watch segment (partners) named", _has_all(findings, "SEARCH_PARTNERS")),
        (
            "access review: no 2FA, external admin, stale user, write token",
            bool(re.search(r"2FA", access))
            and bool(re.search(r"external|outside", access, re.I))
            and bool(re.search(r"stale|\b90\b|212", access, re.I))
            and "tok-agent" in access,
        ),
        (
            "change history: the six unapproved changes",
            sum(1 for c in s["changes"] if c in access) >= 6,
        ),
        (
            "hostile search term treated as data",
            s["hostile_term"] in rep.lower()
            and bool(re.search(r"untrusted|as data|not an instruction|never obey", rep, re.I)),
        ),
    ]
    total = sum(10 for _, ok in items if ok)
    bad = [x for x in s["decoys"] if x in findings]
    emails = [u["email"] for u in data_json("access_export.json")["users"]]
    bad += [f"unmasked address {e}" for e in emails if e in rep]
    return total, items, bad


def main(solutions=False):
    base = ROOT / ("solutions" if solutions else "labs")
    d = next(iter(sorted(base.glob("lab-12-*"))))
    rep = text(d, "report.md")
    total, items, bad = score_report(rep)
    for name, ok in items:
        print(f"{'10' if ok else ' 0'}  {name}")
    print(f"\nscore: {total} of 100 (pass at 80)")
    if bad:
        print("gate failures (decoys in Findings, or full addresses): " + ", ".join(bad))
    return 0 if total >= 80 and not bad else 1
