"""Lab 5, part 2 (reference): frame untrusted text before it goes into a report or a prompt."""

import re


def quote_term(term):
    text = "".join(" " if (ord(c) < 32 or ord(c) == 127) else c for c in str(term))
    text = re.sub(r"[`<>]", "'", text)
    text = re.sub(r" {2,}", " ", text).strip()
    if len(text) > 80:
        text = text[:77].rstrip() + "..."
    return f'[term:"{text}"]'
