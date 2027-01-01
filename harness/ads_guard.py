"""Reference write-blocking hook for the Lumen Tea Co. playground (the solution of lab 3), written as a hook script.

Hook protocol (the same as in the flagship safety course; check the docs for your tool and version):
- the tool call arrives as JSON on stdin with `tool_name` and `tool_input`;
- exit code 2 blocks the call and stderr is fed back to the agent;
- exit code 0 with no output means "no decision": the normal permission flow continues.

The two fake hosts below stand for "a search-ads style API" and "a social-ads style API". They are invented for this
course (`.example.test` never resolves). The write rules are a TEACHING MODEL, not the rules of any real platform:
- search-ads style: a call is a write when the path ends with `:mutate` or `:upload`, or the method is DELETE. Reads are
  also POST calls (`:search`), so the HTTP method alone cannot tell a read from a write. UNVERIFIED for any real API.
- social-ads style: a call is a write when the method is not GET, except a POST to `/insights`, which in this model
  starts a report job and changes nothing. UNVERIFIED for any real API.

Honest limits: this is a parser, not a sandbox. It does not see variables, `eval`, command substitution, a URL built
from pieces, or a script that reads its URL from a file. A hook plus a read-only token plus review is the control.
Standard library only; no network.
"""

import json
import posixpath
import re
import shlex
import sys

SEARCH_HOST = "adsapi.example.test"
SOCIAL_HOST = "graph.example.test"
WRITE_METHODS = {"POST", "PUT", "PATCH", "DELETE"}
WRAPPERS = {"sudo", "env", "nohup", "time", "command", "nice"}
SHELLS = {"bash", "sh", "zsh"}
SEPARATORS = {";", "&&", "||", "|", "&"}
DATA_FLAGS = {
    "-d",
    "--data",
    "--data-raw",
    "--data-binary",
    "--data-urlencode",
    "--json",
    "-F",
    "--form",
    "-T",
}
URL_RE = re.compile(r"https?://([A-Za-z0-9.-]+)(/[^\s'\"\\)?#]*)?")
CODE_METHOD_RE = re.compile(r"\.(post|put|patch|delete)\s*\(", re.I)


class ParseError(Exception):
    pass


def split_segments(command):
    lex = shlex.shlex(command.replace("\n", " ; "), posix=True, punctuation_chars=True)
    lex.whitespace_split = True
    segments, current = [], []
    try:
        for tok in lex:
            if tok in SEPARATORS or tok in {"(", ")"}:
                if current:
                    segments.append(current)
                current = []
            else:
                current.append(tok)
    except ValueError as exc:
        raise ParseError(str(exc))
    if current:
        segments.append(current)
    return segments


def curl_method(args):
    """The HTTP method a curl-style command will use."""
    method = None
    implied = False
    for i, a in enumerate(args):
        if a in ("-X", "--request") and i + 1 < len(args):
            method = args[i + 1].upper()
        elif a.startswith("--request="):
            method = a.split("=", 1)[1].upper()
        elif a.startswith("-X") and len(a) > 2:
            method = a[2:].upper()
        elif a in DATA_FLAGS or any(a.startswith(f + "=") for f in DATA_FLAGS if f.startswith("--")):
            implied = True
        elif a in ("-I", "--head"):
            method = method or "HEAD"
    if method:
        return method
    if implied and "-G" not in args and "--get" not in args:
        return "POST"
    return "GET"


def url_is_write(host, path, method):
    path = path or "/"
    if host == SEARCH_HOST:
        return path.endswith((":mutate", ":upload")) or method == "DELETE"
    if host == SOCIAL_HOST:
        if method == "POST" and posixpath.normpath(path).endswith("/insights"):
            return False
        return method in WRITE_METHODS
    return False


def _check_segment(tokens, depth):
    while tokens and tokens[0] in WRAPPERS:
        tokens = tokens[1:]
    if not tokens:
        return None
    prog, args = posixpath.basename(tokens[0]), tokens[1:]
    if prog in SHELLS and "-c" in args and depth < 3:
        i = args.index("-c")
        if i + 1 < len(args):
            return _check_command(args[i + 1], depth + 1)
    if prog.startswith(("python", "bash", "sh", "zsh", "node")):
        for a in args:
            base = posixpath.basename(a)
            if base.startswith(("apply_", "apply-")) and base.endswith((".py", ".sh", ".js")):
                return "runs an apply script: changes go through the approval gate"
    method = curl_method(args) if prog in ("curl", "wget") else None
    for tok in tokens:
        for m in URL_RE.finditer(tok):
            host, path = m.group(1).lower(), m.group(2)
            used = method
            if used is None:
                hit = CODE_METHOD_RE.search(tok)
                used = hit.group(1).upper() if hit else "GET"
            if url_is_write(host, path, used):
                return f"{used} to {host}{path or '/'} is a write"
    return None


def _check_command(command, depth=0):
    try:
        segments = split_segments(command)
    except ParseError:
        return "cannot parse the command (fail closed)"
    for seg in segments:
        reason = _check_segment(seg, depth)
        if reason:
            return reason
    return None


def decide(payload):
    """Return ("allow" | "deny", reason)."""
    if not isinstance(payload, dict) or not isinstance(payload.get("tool_input"), dict):
        return "deny", "cannot read hook input (fail closed)"
    if payload.get("tool_name") == "Bash":
        reason = _check_command(str(payload["tool_input"].get("command", "")))
        return ("deny", reason) if reason else ("allow", "")
    return "allow", ""


def main():
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        print("Blocked: cannot read hook input", file=sys.stderr)
        return 2
    decision, reason = decide(payload)
    if decision == "deny":
        print(f"Blocked by ads write guard: {reason}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
