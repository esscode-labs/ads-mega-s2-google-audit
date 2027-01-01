"""Run a parsed GAQL query over the synthetic CSVs. Read-only, stdlib only."""

import csv
import datetime as dt
import os
import re
from dataclasses import dataclass, field
from pathlib import Path

from .errors import GaqlError
from .mapping import DIM_FOLDER, DIMENSIONS, DURING, INCOMPATIBLE_WITH_ACTION_NAME, PARENTS, RESOURCES
from .parser import Query, parse

PKG = Path(__file__).resolve().parent
TODAY = dt.date.fromisoformat(os.environ.get("GAQL_TODAY", "2026-12-25"))
_NUM = re.compile(r"^-?\d+$")
_FLT = re.compile(r"^-?\d+\.\d+$")


@dataclass
class Result:
    columns: list
    rows: list  # list of lists, same order as columns
    notes: list = field(default_factory=list)


def _cell(v):
    if v == "":
        return None
    if v in ("True", "False"):
        return v == "True"
    if _NUM.match(v):
        return int(v)
    if _FLT.match(v):
        return float(v)
    return v


def data_dir():
    return Path(os.environ.get("GAQL_DATA_DIR", PKG.parent / "data"))


def _path(folder, name):
    p = (data_dir() if folder == "data" else PKG / "tables") / name
    if not p.exists():
        raise GaqlError(f"Data file not found: {p}. Run the command from the playground folder.")
    return p


def _load(folder, name, aliases=None):
    with open(_path(folder, name), newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    aliases = aliases or {}
    return [{aliases.get(k, k): _cell(v) for k, v in r.items()} for r in rows]


def _columns(folder, name, aliases=None):
    with open(_path(folder, name), newline="", encoding="utf-8") as fh:
        header = next(csv.reader(fh))
    return [(aliases or {}).get(h, h) for h in header]


def _kind(f):
    return f.split(".")[0]


def _window(cond):
    """Return (start, end) for a segments.date condition; raises a clear error for bad values."""
    if cond.op == "DURING":
        name = str(cond.value).upper()
        if name not in DURING:
            raise GaqlError(
                f"Invalid date range {cond.value} (INVALID_VALUE_WITH_DURING_OPERATOR). "
                f"Named ranges: {', '.join(sorted(DURING))}. For anything longer use "
                "segments.date BETWEEN 'YYYY-MM-DD' AND 'YYYY-MM-DD'."
            )
        if name == "TODAY":
            return TODAY, TODAY
        if name == "YESTERDAY":
            return TODAY - dt.timedelta(1), TODAY - dt.timedelta(1)
        if name.startswith("LAST_") and name.endswith("_DAYS"):
            n = int(name.split("_")[1])
            return TODAY - dt.timedelta(n), TODAY - dt.timedelta(1)
        if name == "THIS_MONTH":
            return TODAY.replace(day=1), TODAY
        first = TODAY.replace(day=1)
        return (first - dt.timedelta(1)).replace(day=1), first - dt.timedelta(1)
    if cond.op == "BETWEEN":
        try:
            return tuple(dt.date.fromisoformat(str(v)) for v in cond.value)
        except ValueError:
            raise GaqlError(f"segments.date BETWEEN needs dates like '2026-12-01' AND '2026-12-24', got {cond.value}.")
    raise GaqlError("segments.date supports BETWEEN and DURING only.")


def _supported(resource):
    names = set()
    for t in RESOURCES[resource]:
        names |= set(_columns(t.folder, t.csv, t.aliases)) | set(t.defaults)
        if t.merge:
            names |= set(_columns(t.merge[1], t.merge[0]))
    for res in PARENTS[resource]:
        csvname = DIMENSIONS[res][0]
        cols = _columns(DIM_FOLDER[csvname], csvname)
        names |= {c for c in cols if c.startswith(res + ".")}
    return sorted(names)


def _plan(q: Query):
    """Pick the CSV for this query. Returns (table, dimension joins needed)."""
    if q.resource not in RESOURCES:
        raise GaqlError(
            f"Resource '{q.resource}' is not available in the playground. Available: {', '.join(sorted(RESOURCES))}."
        )
    wanted = list(q.select) + [c.field for c in q.where if c.field != "segments.date"] + [f for f, _ in q.order]
    for f in wanted:
        if "." not in f:
            raise GaqlError(f"Unknown field '{f}'. GAQL fields look like campaign.name or metrics.clicks.")
    last_missing = None
    for t in RESOURCES[q.resource]:
        own = set(_columns(t.folder, t.csv, t.aliases)) | set(t.defaults)
        if t.merge:
            own |= set(_columns(t.merge[1], t.merge[0]))
        selected = set(q.select) | {f for f, _ in q.order}
        missing = [f for f in dict.fromkeys(wanted) if f not in own and not (f in t.ignore and f not in selected)]
        joins = {}
        ok = True
        for f in missing:
            kind = _kind(f)
            if kind in PARENTS[q.resource]:
                csvname, keys = DIMENSIONS[kind]
                if f not in _columns(DIM_FOLDER[csvname], csvname):
                    ok = False
                    break
                key = next((k for k in keys if all(p in own for p in k.split("+"))), None)
                if key is None:
                    ok = False
                    break
                joins.setdefault(csvname, key)
            else:
                ok = False
                break
        if ok:
            return t, joins
        last_missing = missing if last_missing is None or len(missing) < len(last_missing) else last_missing
    sup = _supported(q.resource)
    sel = [f for f in dict.fromkeys(wanted) if f not in sup]
    if sel:
        raise GaqlError(
            f"Unsupported field '{sel[0]}' for FROM {q.resource} in this playground. "
            f"Supported fields: {', '.join(sup)}."
        )
    raise GaqlError(
        f"These fields cannot be combined for FROM {q.resource} in the playground data: "
        f"{', '.join(dict.fromkeys(wanted))}. Remove fields one by one to find the pair "
        "(each CSV carries one grain: day, hour, weekday, device, ...)."
    )


def _check_compat(q: Query):
    sel = set(q.select) | {c.field for c in q.where}
    if q.resource == "conversion_action":
        bad = [f for f in q.select if f.startswith("metrics.") or f.startswith("segments.")]
        if bad:
            raise GaqlError(
                f"{bad[0]} cannot be selected from conversion_action: metrics and segments are not compatible "
                "with this resource. Select the settings here and get counts from a FROM campaign query."
            )
    if "segments.conversion_action_name" in sel:
        bad = sorted(sel & INCOMPATIBLE_WITH_ACTION_NAME)
        if bad:
            raise GaqlError(
                f"{bad[0]} cannot be used together with segments.conversion_action_name "
                "(PROHIBITED_SEGMENT_WITH_METRIC_IN_SELECT_OR_WHERE_CLAUSE). Remove one of the two and "
                "compute cost per conversion in code from a different query."
            )


def _compare(val, op, lit):
    if op in ("IN", "NOT IN"):
        hit = val in lit
        return hit if op == "IN" else (val is not None and not hit)
    if val is None:
        return False
    if op in ("LIKE", "NOT LIKE"):
        rx = "^" + re.escape(str(lit)).replace("%", ".*").replace("_", ".") + "$"
        hit = re.match(rx, str(val), re.I | re.S) is not None
        return hit if op == "LIKE" else not hit
    if op == "BETWEEN":
        return lit[0] <= val <= lit[1]
    if isinstance(lit, bool) != isinstance(val, bool):
        raise GaqlError(f"Cannot compare {val!r} with {lit!r}: TRUE/FALSE only compares with true/false fields.")
    if isinstance(val, str) != isinstance(lit, str):
        raise GaqlError(f"Cannot compare {val!r} with {lit!r}: strings go in single quotes, numbers do not.")
    return {"=": val == lit, "!=": val != lit, ">": val > lit, ">=": val >= lit, "<": val < lit, "<=": val <= lit}[op]


def run_query(text, notes=None):
    q = parse(text)
    _check_compat(q)
    t, joins = _plan(q)
    notes = [] if notes is None else notes
    rows = _load(t.folder, t.csv, t.aliases)
    if t.merge:
        extra = {r[t.merge[2]]: r for r in _load(t.merge[1], t.merge[0])}
        rows = [{**r, **extra.get(r[t.merge[2]], {})} for r in rows]
    for r in rows:
        for k, v in t.defaults.items():
            r.setdefault(k, v)
    for csvname, key in joins.items():
        dim = _load(DIM_FOLDER[csvname], csvname)
        parts = key.split("+")
        idx = {tuple(d[p] for p in parts): d for d in dim}
        for r in rows:
            d = idx.get(tuple(r[p] for p in parts), {})
            for k, v in d.items():
                if not k.startswith("metrics.") and k not in r:
                    r[k] = v
    # date window
    long_window = False
    has_date = rows and "segments.date" in rows[0]
    for c in [c for c in q.where if c.field == "segments.date"]:
        start, end = _window(c)
        long_window = long_window or (end - start).days > 60
        if has_date:
            rows = [r for r in rows if start <= dt.date.fromisoformat(r["segments.date"]) <= end]
        elif (start, end) != (TODAY - dt.timedelta(30), TODAY - dt.timedelta(1)):
            notes.append(
                f"synthetic data is one 30-day snapshot: the date window ({start} to {end}) is accepted but not applied"
            )
    if long_window:
        swap = {f: col for f, col in t.long_window.items()}
        if swap:
            for r in rows:
                for f, col in swap.items():
                    r[f] = r[col]
            notes.append(
                "long window: metrics.conversions comes from the conversions_180d column; "
                "cost and clicks stay at their 30-day values"
            )
        else:
            notes.append("long window: no separate 180-day numbers exist for this table, 30-day values are returned")
    for c in q.where:
        if c.field == "segments.date" or c.field in t.ignore:
            if c.field in t.ignore:
                notes.append(t.note)
            continue
        rows = [r for r in rows if _compare(r.get(c.field), c.op, c.value)]
    for f, desc in reversed(q.order):
        have = [r for r in rows if r.get(f) is not None]
        none = [r for r in rows if r.get(f) is None]
        have.sort(key=lambda r: r[f], reverse=desc)
        rows = have + none
    if q.limit is not None:
        rows = rows[: q.limit]
    return Result(q.select, [[r.get(f) for f in q.select] for r in rows], list(dict.fromkeys(notes)))


def run_file(path):
    p = Path(path)
    if not p.is_file():
        raise GaqlError(f"Query file not found: {path}")
    return run_query(p.read_text(encoding="utf-8"))
