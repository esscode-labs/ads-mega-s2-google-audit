"""Context file lint for an ads project: structure checks that a script can do. It cannot judge whether the content is true."""

import re

REQUIRED = ["what this is", "accounts", "commands", "never", "gotchas"]
VAGUE = [
    "be careful",
    "try to",
    "if possible",
    "as needed",
    "when appropriate",
    "good practice",
    "best practices",
]
TAGS = ("advice", "permission", "hook", "test")
CURRENCIES = {
    "USD",
    "EUR",
    "GBP",
    "CAD",
    "AUD",
    "ARS",
    "MXN",
    "BRL",
    "RUB",
    "CLP",
    "COP",
}
KEY_SHAPE = re.compile(r"\bEAA[A-Za-z0-9]{20,}|\bya29\.[A-Za-z0-9._-]{20,}|\bsk-[A-Za-z0-9]{16,}")
EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")
ID_SHAPE = re.compile(r"^[A-Z]-\d{4}$")
TZ_SHAPE = re.compile(r"^[A-Za-z]+/[A-Za-z_]+$")
NEEDED_COLUMNS = ["alias", "account id", "currency", "time zone", "access"]


def sections(text):
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            cur = m.group(1).lower()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def table_rows(lines):
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines if ln.strip().startswith("|")]
    rows = [r for r in rows if not all(set(c) <= set("-: ") for c in r)]
    return rows


def lint(text):
    problems = []
    secs = sections(text)
    for name in REQUIRED:
        if name not in secs:
            problems.append("missing section: ## " + ("What this is" if name == "what this is" else name.title()))
    if len(text.splitlines()) > 120:
        problems.append("longer than 120 lines: the agent reads all of it every session, cut it")
    if KEY_SHAPE.search(text):
        problems.append("a key-shaped string is in the file")
    if EMAIL.search(text):
        problems.append("an email address is in the file: personal data does not belong in a context file")
    low = text.lower()
    for v in VAGUE:
        if v in low:
            problems.append(f"vague wording: '{v}' (say exactly what to do or not do)")
    if "accounts" in secs:
        rows = table_rows(secs["accounts"])
        if not rows:
            problems.append("Accounts needs a table with the columns: Alias, Account id, Currency, Time zone, Access")
        else:
            head = [c.lower() for c in rows[0]]
            missing = [c for c in NEEDED_COLUMNS if c not in head]
            if missing:
                problems.append("Accounts table is missing columns: " + ", ".join(missing))
            else:
                idx = {c: head.index(c) for c in NEEDED_COLUMNS}
                body = rows[1:]
                if len(body) < 2:
                    problems.append("Accounts needs at least 2 rows (one per platform)")
                for r in body:
                    cell = lambda k: r[idx[k]] if len(r) > idx[k] else ""  # noqa: E731
                    who = cell("alias") or "?"
                    if not ID_SHAPE.match(cell("account id")):
                        problems.append(f"{who}: account id must be a placeholder like G-0001, never a real id")
                    if cell("currency") not in CURRENCIES:
                        problems.append(f"{who}: currency must be a 3-letter code such as USD")
                    if not TZ_SHAPE.match(cell("time zone")):
                        problems.append(f"{who}: time zone must be an IANA name such as America/New_York")
                    if cell("access").lower() != "read-only":
                        problems.append(f"{who}: access must be read-only for the agent")
    cmds = secs.get("commands", [])
    code_lines = [
        ln
        for ln in cmds
        if ln.strip() and not ln.startswith("```") and not ln.startswith("#") and not ln.startswith("-")
    ]
    if "commands" in secs and len(code_lines) < 2:
        problems.append("Commands needs at least 2 real command lines in a code block (a read-only pull and a check)")
    if "never" in secs:
        bullets = [ln.strip() for ln in secs["never"] if ln.strip().startswith("- ")]
        if len(bullets) < 3:
            problems.append("Never needs at least 3 bullets")
        if any(not re.search(r"\[(%s)\]\s*$" % "|".join(TAGS), b) for b in bullets):
            problems.append(
                "every Never bullet must end with how it is enforced: [advice], [permission], [hook] or [test]"
            )
        if bullets and sum(1 for b in bullets if not b.endswith("[advice]")) < 2:
            problems.append("at least 2 Never bullets must be enforced by something other than advice")
        joined = " ".join(bullets).lower()
        if "token" not in joined:
            problems.append("Never must say what happens with tokens (the agent never sees or stores one)")
        if "customer" not in joined:
            problems.append("Never must say what happens with customer lists and personal data")
    return problems
