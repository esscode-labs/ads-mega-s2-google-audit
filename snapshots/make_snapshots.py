#!/usr/bin/env python3
"""Freeze the engine output of every course query into snapshots/<query>.csv (run from the playground root).

A test compares the live output with these files, so a changed table, query or engine shows up as a failing test
instead of as a lesson that quietly stops matching. Usage: python snapshots/make_snapshots.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from gaql_engine import run_file  # noqa: E402

for q in sorted((ROOT / "queries").glob("*.gaql")):
    res = run_file(q)
    lines = [",".join(res.columns)] + [",".join("" if v is None else str(v) for v in r) for r in res.rows]
    (Path(__file__).resolve().parent / (q.stem + ".csv")).write_text("\n".join(lines) + "\n", encoding="utf-8")
print("snapshots written")
