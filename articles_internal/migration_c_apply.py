#!/usr/bin/env python3
"""Whole-expression conversion of the letter c, accepted one file at a time.

    python3 articles_internal/migration_c_apply.py --dry
    python3 articles_internal/migration_c_apply.py --queue
    python3 articles_internal/migration_c_apply.py --apply PATH [PATH ...]

`migration_c_scan.py` counts the letter; this tool writes the one substitution
the census cannot write, and refuses to write it halfway.

The rules are the factor class of the ninth pass, stated as whole expressions
so that a substitution cannot eat a subscript: a mass times the speed, a mass
shell, a velocity ratio, a number times the speed, the clock, a dimensional
quantity over the speed.  They are applied inside math spans only.

The acceptance rule is atomic: a file is written only if, after the rules, the
census finds no working site left in it.  A file with one unread c anywhere is
left exactly as it was, and appears in `--queue` with its count.  That is the
whole safety argument --- a file is either converted or untouched, never half
converted with the remainder hidden.

What the rules cannot do: they cannot tell a coefficient named c from the
constant, so a page that spends c as a name keeps its c and stays in the queue.
The queue is a reading list, not a work estimate.
"""
import re
import sys

import pathlib

from migration_c_scan import MATH, scan, body_of, NAME, SUB_C

NUM = (r'(?:m|p|E|q|j|L|I|F|V|A|S|T|r'
       r'|\\vec\s*\\?[A-Za-z]+'
       r'|\\tilde\s*[A-Za-z]'
       r'|\\[A-Za-z]+(?:_\{?[A-Za-z0-9{}]+\}?)?)')

RULES = (
    # the mass shell and the mass-times-speed family
    (re.compile(r'(?<![A-Za-z\\])m\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))\s*\\?,?\s*c\s*\^\s*(?:\{\s*4\s*\}|4(?!\d))'), r'm^{2}'),
    (re.compile(r'(?<![A-Za-z\\])m\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))\s*\\?,?\s*c\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))'), r'm^{2}'),
    (re.compile(r'(?<![A-Za-z\\])p\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))\s*\\?,?\s*c\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))'), r'p^{2}'),
    (re.compile(r'(?<![A-Za-z\\])m\s*\\?,?\s*c\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))'), r'm'),
    (re.compile(r'(?<![A-Za-z\\])m\s*\\?,?\s*c(?![A-Za-z_^])'), r'm'),
    # the ratios
    (re.compile(r'(?<![A-Za-z\\])v\s*/\s*c(?![A-Za-z_])'), r'v'),
    (re.compile(r'(?<![A-Za-z\\_])c\s*/\s*v(?![A-Za-z_])'), r'1/v'),
    (re.compile(r'\\omega\s*/\s*c(?![A-Za-z_])'), r'\\omega'),
    # a number times the speed
    (re.compile(r'(?<![\w.])(\d+(?:\.\d+)?)\s*\\?,?\s*c(?![A-Za-z_^])'), r'\1'),
    # the clock
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\?,?\s*t(?![A-Za-z_])'), r't'),
    # the declaration
    (re.compile(r'\s*c\s*=\s*1\s*'), r''),
    # c multiplying a differential operator or a derivative
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\,\s*(?=\\(?:partial|nabla|sum|int|frac|dfrac|tfrac|tilde|mathcal)(?![A-Za-z]))'), ''),
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\,\s*(?=d(?:\\)?[A-Za-z])'), ''),
    # the inverse of the speed
    (re.compile(r'\\frac\{\s*1\s*\}\{\s*c\s*\}'), '1'),
    (re.compile(r'\\dfrac\{\s*1\s*\}\{\s*c\s*\}'), '1'),
    (re.compile(r'\\frac\{\s*1\s*\}\{\s*2\s*c\s*\}'), r'\\frac{1}{2}'),
    # a dimensional quantity over the speed
    (re.compile(r'\\frac\{\s*(' + NUM + r')\s*\}\{\s*c\s*\}'), r'\1'),
    (re.compile(r'\\dfrac\{\s*(' + NUM + r')\s*\}\{\s*c\s*\}'), r'\1'),
    (re.compile(r'(?<![A-Za-z\\])(' + NUM + r')\s*/\s*c(?![A-Za-z_])'), r'\1'),
    (re.compile(r'(?<![A-Za-z\\_])c\s*/\s*(' + NUM + r')(?![A-Za-z_])'), r'1/\1'),
)


def convert_span(span):
    for rx, rep in RULES:
        span = rx.sub(rep, span)
    return re.sub(r'(?<=[A-Za-z\u03d9}])\s+1\s*/', '/', span)


def convert(text):
    out, last = [], 0
    for m in MATH.finditer(text):
        out.append(text[last:m.start()])
        group = 1 if m.group(1) is not None else 2
        delim = "$$" if group == 1 else "$"
        out.append(delim + convert_span(m.group(group)) + delim)
        last = m.end()
    out.append(text[last:])
    return "".join(out)


def work(text):
    body = body_of(text)
    from migration_c_scan import SHAPES
    counts = {k: len(p.findall(body)) for k, p in SHAPES}
    counts["named"] = len(NAME.findall(text)) + len(SUB_C.findall(text))
    return sum(counts.values()) - counts["named"]


def queue_of(paths):
    rows = []
    for p in paths:
        text = pathlib.Path(p).read_text(encoding="utf-8")
        candidate = convert(text)
        if candidate == text:
            continue
        left = work(candidate)
        rows.append((left, str(p), text, candidate))
    return rows


def main(argv):
    if "--queue" in argv or "--dry" in argv:
        from migration_sweep import scope
        paths = [p for p in scope() if "archives" in str(p)]
        rows = [r for r in queue_of(paths) if scan(r[1]) and scan(r[1])["role"] == "open"]
        ready = [r for r in rows if r[0] == 0]
        print(f"{len(ready)} open files convert atomically, {len(rows) - len(ready)} stay in the queue")
        for left, p, _, _ in sorted(rows):
            if left:
                print(f"{left:5d}  {p}")
        return 0
    if "--apply" in argv:
        paths = [a for a in argv[argv.index("--apply") + 1:] if not a.startswith("--")]
        for p in paths:
            text = pathlib.Path(p).read_text(encoding="utf-8")
            candidate = convert(text)
            if candidate != text and work(candidate) == 0:
                pathlib.Path(p).write_text(candidate, encoding="utf-8")
                print("converted", p)
            else:
                print("left", p)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
