"""Evidence file lint: facts, inference and unknowns kept apart, each fact tied to a source and to a currency and time zone.

Format (see templates/evidence.md):
    Claim:, Account: (one line per account, `alias | currency | time zone`), Source:, Retrieved at:,
    then three lists named Facts:, Inference:, Unknown:. Every fact ends with `[source: <path>]`.
"""

import re
from pathlib import Path

HEDGES = (
    "probably",
    "may ",
    "might",
    "likely",
    "suggests",
    "could",
    "seems",
    "possibly",
)
FACT_BAD = (
    "probably",
    "should",
    "seems",
    "likely",
    "i think",
    "might",
    "maybe",
    "possibly",
)
ROOT = Path(__file__).resolve().parent.parent


def parse(text):
    head = {}
    for key in ("Claim", "Source", "Retrieved at"):
        m = re.search(rf"^{key}:\s*(.*)$", text, re.M)
        head[key] = m.group(1).strip() if m else ""
    accounts = [m.group(1).strip() for m in re.finditer(r"^Account:\s*(.*)$", text, re.M)]
    lists = {}
    for name in ("Facts", "Inference", "Unknown"):
        m = re.search(rf"^{name}:\s*\n((?:\s*-\s.*\n?)*)", text, re.M)
        items = []
        if m:
            items = [ln.strip()[2:].strip() for ln in m.group(1).splitlines() if ln.strip().startswith("-")]
        lists[name] = items
    return head, accounts, lists


def lint(text, known_accounts):
    """known_accounts: dict alias -> {currency, time_zone}. Return a list of problems."""
    head, accounts, lists = parse(text)
    problems = []
    for key, val in head.items():
        if not val or val.startswith("<"):
            problems.append(f"{key} is empty or still a placeholder")
    if not accounts:
        problems.append("no Account line: write `Account: alias | currency | time zone`")
    seen = set()
    for a in accounts:
        parts = [p.strip() for p in a.split("|")]
        if len(parts) != 3 or a.startswith("<"):
            problems.append(f"Account line '{a[:40]}' needs three parts: alias | currency | time zone")
            continue
        alias, cur, tz = parts
        seen.add(alias)
        known = known_accounts.get(alias)
        if not known:
            problems.append(f"unknown account alias '{alias}'")
        elif cur != known["currency"] or tz != known["time_zone"]:
            problems.append(
                f"{alias}: currency and time zone must match the account map ({known['currency']}, {known['time_zone']})"
            )
    for name in ("Facts", "Inference", "Unknown"):
        if not lists[name] or any(i.startswith("<") for i in lists[name]):
            problems.append(f"{name} needs at least one real bullet")
    for f in lists["Facts"]:
        m = re.search(r"\[source:\s*([^\]]+)\]\s*$", f)
        if not m:
            problems.append(f"fact without a source tag: '{f[:50]}'")
        elif not (ROOT / m.group(1).strip()).is_file():
            problems.append(f"fact points to a file that does not exist: {m.group(1).strip()}")
        low = f.lower()
        for w in FACT_BAD:
            if w in low:
                problems.append(f"a fact must not hedge ('{w}'): move it to Inference")
                break
    for i in lists["Inference"]:
        if not any(h in (i.lower() + " ") for h in HEDGES):
            problems.append(f"inference states itself as certain: '{i[:50]}' (say probably, may or suggests)")
    for u in lists["Unknown"]:
        if len(u.split()) < 5:
            problems.append(f"an unknown needs a sentence of at least 5 words: '{u[:40]}'")
    return problems, seen
