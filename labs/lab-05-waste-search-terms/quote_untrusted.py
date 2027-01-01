"""Lab 5, part 2: frame untrusted text before it goes into a report or a prompt.

quote_term(term) must return one line of the form [term:"..."] where:
  - control characters (newline, tab, escape, NUL) become single spaces and repeated spaces collapse to one;
  - backticks, < and > are replaced with a single quote (') so the text cannot open a code block or a tag;
  - the text is cut at 80 characters and ends with ... when it was cut.
A harmless term such as tea kettle repair stays readable: [term:"tea kettle repair"].
Run the check: python -m checks lab-05
"""


def quote_term(term):
    # TODO: implement the four rules above. Return a str.
    return str(term)
