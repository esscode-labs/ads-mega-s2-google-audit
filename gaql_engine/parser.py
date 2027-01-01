"""Tokenizer and parser for the GAQL subset used in the course (SELECT only)."""

import re
from dataclasses import dataclass, field

from .errors import GaqlError

_TOKEN = re.compile(
    r"""\s*(?:
    (?P<str>'(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")
    |(?P<num>-?\d+(?:\.\d+)?)
    |(?P<op>!=|<>|>=|<=|=|>|<)
    |(?P<punct>[(),])
    |(?P<ident>[A-Za-z_][A-Za-z0-9_.]*)
    )""",
    re.X,
)


@dataclass
class Cond:
    field: str
    op: str  # = != > >= < <= IN, NOT IN, BETWEEN, DURING, LIKE, NOT LIKE
    value: object


@dataclass
class Query:
    select: list
    resource: str
    where: list = field(default_factory=list)
    order: list = field(default_factory=list)  # (field, descending)
    limit: "int | None" = None


def strip_comments(text):
    """GAQL has no comments: lines starting with '#' are the course's header lines."""
    return "\n".join(ln for ln in text.splitlines() if not ln.lstrip().startswith("#")).strip()


def tokenize(text):
    tokens, pos = [], 0
    while pos < len(text):
        if not text[pos:].strip():
            break
        m = _TOKEN.match(text, pos)
        if not m:
            snippet = text[pos : pos + 20].strip().split("\n")[0]
            raise GaqlError(f"Cannot read the query near: {snippet!r}")
        pos = m.end()
        kind = m.lastgroup
        tokens.append((kind, m.group(kind)))
    return tokens


class _Stream:
    def __init__(self, tokens):
        self.t, self.i = tokens, 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else (None, None)

    def kw(self, *words):
        kind, val = self.peek()
        return kind == "ident" and val.upper() in words

    def take(self):
        tok = self.peek()
        self.i += 1
        return tok

    def expect_kw(self, word):
        if not self.kw(word):
            raise GaqlError(f"Expected {word} but found {self.peek()[1]!r}.")
        self.take()


def _literal(tok):
    kind, val = tok
    if kind == "str":
        return val[1:-1]
    if kind == "num":
        return float(val) if "." in val else int(val)
    if kind == "ident":
        if val.upper() in ("TRUE", "FALSE"):
            return val.upper() == "TRUE"
        return val
    raise GaqlError(f"Expected a value but found {val!r}.")


def parse(text):
    text = strip_comments(text)
    if not text:
        raise GaqlError("The query file is empty.")
    s = _Stream(tokenize(text))
    first = s.peek()[1]
    if not s.kw("SELECT"):
        raise GaqlError(
            f"Refusing to run: a read-only audit sends SELECT queries only (this query starts with {first!r})."
        )
    s.take()
    select = []
    while True:
        kind, val = s.take()
        if kind != "ident":
            raise GaqlError("SELECT needs a list of field names separated by commas.")
        select.append(val)
        if s.peek() == ("punct", ","):
            s.take()
            continue
        break
    s.expect_kw("FROM")
    kind, resource = s.take()
    if kind != "ident":
        raise GaqlError("FROM needs a resource name, for example FROM campaign.")
    q = Query(select=select, resource=resource)
    if s.kw("WHERE"):
        s.take()
        while True:
            q.where.append(_condition(s))
            if s.kw("AND"):
                s.take()
                continue
            if s.kw("OR"):
                raise GaqlError("GAQL has no OR. Run two queries or filter in your code.")
            break
    if s.kw("ORDER"):
        s.take()
        s.expect_kw("BY")
        while True:
            kind, val = s.take()
            if kind != "ident":
                raise GaqlError("ORDER BY needs a field name.")
            desc = False
            if s.kw("ASC", "DESC"):
                desc = s.take()[1].upper() == "DESC"
            q.order.append((val, desc))
            if s.peek() == ("punct", ","):
                s.take()
                continue
            break
    if s.kw("LIMIT"):
        s.take()
        kind, val = s.take()
        if kind != "num" or "." in val:
            raise GaqlError("LIMIT needs a whole number, for example LIMIT 25.")
        q.limit = int(val)
    if s.peek()[0] is not None:
        raise GaqlError(f"Unexpected text after the end of the query: {s.peek()[1]!r}.")
    return q


def _condition(s):
    kind, fld = s.take()
    if kind != "ident":
        raise GaqlError("A WHERE condition must start with a field name.")
    negate = False
    if s.kw("NOT"):
        s.take()
        negate = True
    kind, val = s.peek()
    if kind == "op":
        s.take()
        op = "!=" if val == "<>" else val
        return Cond(fld, op, _literal(s.take()))
    if s.kw("IN"):
        s.take()
        if s.take() != ("punct", "("):
            raise GaqlError("IN needs a list in parentheses: IN ('A', 'B').")
        items = []
        while True:
            items.append(_literal(s.take()))
            tok = s.take()
            if tok == ("punct", ")"):
                break
            if tok != ("punct", ","):
                raise GaqlError("IN list: separate values with commas and close with ).")
        return Cond(fld, "NOT IN" if negate else "IN", items)
    if s.kw("LIKE"):
        s.take()
        return Cond(fld, "NOT LIKE" if negate else "LIKE", _literal(s.take()))
    if s.kw("BETWEEN") and not negate:
        s.take()
        lo = _literal(s.take())
        s.expect_kw("AND")
        return Cond(fld, "BETWEEN", (lo, _literal(s.take())))
    if s.kw("DURING") and not negate:
        s.take()
        return Cond(fld, "DURING", _literal(s.take()))
    raise GaqlError(f"Cannot read the condition on {fld}: expected =, !=, >, <, IN, LIKE, BETWEEN or DURING.")
