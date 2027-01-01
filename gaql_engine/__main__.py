"""CLI:  python -m gaql_engine queries/q03_first_report.gaql [--format table|csv|json] [--out FILE]"""

import argparse
import csv
import io
import json
import sys

from .engine import run_file
from .errors import GaqlError


def _fmt(v):
    return "" if v is None else str(v)


def render(res, fmt):
    if fmt == "json":
        return json.dumps([dict(zip(res.columns, r)) for r in res.rows], indent=2, ensure_ascii=False) + "\n"
    if fmt == "csv":
        buf = io.StringIO()
        w = csv.writer(buf, lineterminator="\n")
        w.writerow(res.columns)
        w.writerows([[_fmt(v) for v in r] for r in res.rows])
        return buf.getvalue()
    cells = [[_fmt(v) for v in r] for r in res.rows]
    width = [max([len(c)] + [len(r[i]) for r in cells]) for i, c in enumerate(res.columns)]
    num = [
        all(isinstance(r[i], (int, float)) and not isinstance(r[i], bool) for r in res.rows if r[i] is not None)
        for i in range(len(res.columns))
    ]
    line = lambda row: "  ".join(c.rjust(w) if n else c.ljust(w) for c, w, n in zip(row, width, num))  # noqa: E731
    out = [line(res.columns), "  ".join("-" * w for w in width)] + [line(r) for r in cells]
    out.append(f"({len(res.rows)} row{'' if len(res.rows) == 1 else 's'})")
    return "\n".join(out) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="python -m gaql_engine", description="Run a read-only .gaql file over the synthetic CSVs."
    )
    p.add_argument("query_file")
    p.add_argument("--format", choices=["table", "csv", "json"], default="table")
    p.add_argument("--out", help="write the result to this file instead of the screen")
    args = p.parse_args(argv)
    try:
        res = run_file(args.query_file)
    except GaqlError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    text = render(res, args.format if not args.out or args.format != "table" else "csv")
    if args.out:
        from pathlib import Path

        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"wrote {len(res.rows)} rows to {args.out}")
    else:
        sys.stdout.write(text)
    for n in res.notes:
        print(f"note: {n}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
