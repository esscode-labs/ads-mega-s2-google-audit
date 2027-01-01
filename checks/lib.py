"""Small helpers shared by the lab checks. Plain Python, no test framework needed."""

import csv
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


class Fail(Exception):
    def __init__(self, msg, hint=""):
        super().__init__(msg)
        self.hint = hint


def need(cond, msg, hint=""):
    if not cond:
        raise Fail(msg, hint)


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def data(name):
    return read_csv(DATA / name)


def money(micros):
    return round(int(micros) / 1_000_000, 2)


def num(text):
    """First number in a text: '$367.35' -> 367.35, '1,430' -> 1430."""
    m = re.search(r"-?\d[\d,]*(?:\.\d+)?", str(text))
    return float(m.group(0).replace(",", "")) if m else None


def file(d, name, hint=None):
    p = Path(d) / name
    need(p.is_file(), f"missing file {name}", hint or f"create {name} in the lab folder (see the lab README)")
    return p


def text(d, name):
    return file(d, name).read_text(encoding="utf-8")


def answers(d, name="answers.txt"):
    """Parse 'key: value' lines. Lines starting with # are ignored."""
    out = {}
    for ln in text(d, name).splitlines():
        if ln.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s*([A-Za-z0-9_]+)\s*:\s*(.*)$", ln)
        if m:
            out[m.group(1).lower()] = m.group(2).strip()
    return out


def ans(a, key, hint=""):
    need(key in a, f"answers.txt has no line '{key}:'", hint or f"add a line '{key}: <your answer>'")
    need(a[key] != "", f"'{key}:' is empty", hint or f"write your answer after '{key}:'")
    return a[key]


def ans_num(a, key, expect, tol=0.01, hint=""):
    v = num(ans(a, key, hint))
    need(v is not None and abs(v - expect) <= tol, f"{key}: expected {expect}, got {a.get(key)!r}", hint)


def ans_has(a, key, *words, hint=""):
    v = ans(a, key, hint).lower()
    need(
        any(w.lower() in v for w in words), f"{key}: expected it to mention {' or '.join(words)}, got {a[key]!r}", hint
    )


def md_rows(md):
    """Rows of the first markdown tables whose first cell is a number: list of cell lists."""
    rows = []
    for ln in md.splitlines():
        if ln.strip().startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if cells and re.match(r"^\d+$", cells[0]):
                rows.append(cells)
    return rows


def section(md, title_regex):
    """Text of a '## ' section whose heading matches the regex (until the next '## ')."""
    parts = re.split(r"(?m)^## ", md)
    for p in parts:
        head = p.split("\n", 1)[0]
        if re.search(title_regex, head, re.I):
            return p.split("\n", 1)[1] if "\n" in p else ""
    return None


def bullets(sec):
    return [ln for ln in (sec or "").splitlines() if re.match(r"^\s*([-*]|\d+\.)\s+\S", ln) and "<" not in ln]


def data_json(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def load_module(d, name):
    """Import a student's .py file by path; a syntax or import error becomes a hint, not a traceback."""
    p = file(d, name)
    spec = importlib.util.spec_from_file_location("lab_" + p.stem + "_" + p.parent.name.replace("-", "_"), p)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as e:
        raise Fail(f"{name} does not load: {type(e).__name__}: {e}", "fix the error above and run the check again")
    return mod
