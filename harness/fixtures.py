"""Loaders for the synthetic Lumen Tea Co. fixtures. Later sections of the course reuse and extend this module.

Shapes are "API-shaped, not the real API". Search-ads style money is in micros (a whole number, 1,000,000 = 1 unit).
Social-ads style numbers are strings and the list of actions must be flattened. Standard library only.
"""

import csv
import json
from decimal import Decimal
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent.parent / "data" / "fixtures"


def accounts():
    return {a["alias"]: a for a in json.loads((FIXTURES / "accounts.json").read_text(encoding="utf-8"))}


def search_rows():
    with (FIXTURES / "google" / "performance_7d.csv").open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def social_rows():
    """Follow the paging from the first page to the last and return every row."""
    rows, page = [], "insights_page1.json"
    seen = set()
    while page and page not in seen:
        seen.add(page)
        doc = json.loads((FIXTURES / "meta" / page).read_text(encoding="utf-8"))
        rows += doc["data"]
        page = "insights_page2.json" if doc.get("paging", {}).get("next") else None
    return rows


def search_spend():
    """Total search-ads spend in account currency units (micros divided out), as a Decimal."""
    return sum(
        (Decimal(int(r["cost_micros"])) / Decimal(1_000_000) for r in search_rows()),
        Decimal(0),
    )


def social_spend():
    """Total social-ads spend in account currency units (strings parsed), as a Decimal."""
    return sum((Decimal(r["spend"]) for r in social_rows()), Decimal(0))


def money(d):
    return f"{Decimal(d):.2f}"
