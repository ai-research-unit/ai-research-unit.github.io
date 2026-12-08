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
from collections import Counter
import sys

import pathlib

from migration_c_scan import MATH, scan, body_of, NAME, SUB_C

NUM = (r'(?:m|p|E|q|j|L|I|F|V|A|S|T|r'
       r'|\\vec\s*\\?[A-Za-z]+'
       r'|\\tilde\s*[A-Za-z]'
       r'|\\[A-Za-z]+(?:_\{?[A-Za-z0-9{}]+\}?)?)')

RULES = (
    # a denominator that is the speed: dividing by one
    (re.compile(r'\\frac\{((?:[^{}]|\{[^{}]*\})*)\}\{\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))\s*\}'), r'\1 '),
    (re.compile(r'\\frac\{((?:[^{}]|\{[^{}]*\})*)\}\{\s*c\s*\}'), r'\1 '),
    (re.compile(r'\\frac\{\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))\s*\}\{((?:[^{}]|\{[^{}]*\})*)\}'), r'\\frac{1}{\1}'),
    (re.compile(r'\\frac\{\s*c\s*\}\{((?:[^{}]|\{[^{}]*\})*)\}'), r'\\frac{1}{\1}'),
    # m^N c^M is m^N: the speed's power goes, the mass's own power stays, so a
    # page that wrote m^4 c^4 keeps its exponent instead of being silently
    # corrected to the m^2 c^4 of the neighbouring display
    (re.compile(r'(?<![A-Za-z\\])m\s*\^\s*\{\s*([2-5])\s*\}\s*\\?,?\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))'), r'm^{\1}'),
    (re.compile(r'(?<![A-Za-z\\])m\s*\^\s*([2-5])(?!\d)\s*\\?,?\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))'), r'm^{\1}'),
    (re.compile(r'(?<![A-Za-z\\])p\s*\^\s*\{\s*([2-5])\s*\}\s*\\?,?\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))'), r'p^{\1}'),
    (re.compile(r'(?<![A-Za-z\\])p\s*\^\s*([2-5])(?!\d)\s*\\?,?\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))'), r'p^{\1}'),
    # i times the speed: the imaginary unit is never an index letter here, and
    # the left guard keeps a subscript pair (i,c) out
    (re.compile(r'(?<![A-Za-z\\_])(?<![_^]\{)i\s*c(?![A-Za-z])'), r'i'),
    # the same product before the time basis element, written c e_t
    (re.compile(r'(?<![A-Za-z\\_])(?<![_^]\{)i\s*c(?=\s*e[_\{]t)'), r'i'),
    (re.compile(r'(?<![A-Za-z\\])m\s*\\?,?\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))'), r'm'),
    (re.compile(r'(?<![A-Za-z\\])m\s*\\?,?\s*c(?![A-Za-z_^])'), r'm'),
    # an unbraced power that runs into a digit: c^24\pi^2 is the square of the
    # speed times four pi squared, read by any regex as c to the twenty-fourth
    (re.compile(r'(?<![A-Za-z\\^_])c\s*\^\s*2\s*(?=\d)'), ''),
    (re.compile(r'(?<![A-Za-z\\^_])c\s*\^\s*\{\s*2\s*\}\s*(?=\d)'), ''),
    # the curvature coupling: (c^4/16 pi G) R is (1/16 pi G) R
    (re.compile(r'(?<![A-Za-z\\^_])c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))\s*/\s*(?=\d|\\pi)'), '1/'),
    # a power at the head of a term
    (re.compile(r'(^|[=+\-(\[])\s*c\s*\^\s*\{\s*-\s*[1-5]\s*\}'), lambda m: m.group(1) + '1'),
    (re.compile(r'(^|[=\-(\[])\s*c\s*\^\s*(?:\{\s*2\s*\}|2(?!\d))(?![0-9])'), lambda m: m.group(1) + '1'),
    # a number times the square of the speed is that number
    (re.compile(r'(?<=[0-9\}])\s*c\s*\^\s*\{\s*[2-5]\s*\}'), ''),
    (re.compile(r'(?<=[0-9\}])\s*c\s*\^\s*[2-5](?!\d)'), ''),
    (re.compile(r'([A-Za-z])\s*\^\s*(?:\{\s*(\d)\s*\}|(\d)(?!\d))\s*c\s*\^\s*(?:\{\s*(\d)\s*\}|(\d)(?!\d))'),
     lambda m: m.group(1) + '^{' + (m.group(2) or m.group(3)) + '}'),
    # the speed as the last factor inside a group, including after a subscript sign
    # the speed as the last factor of a brace group; a letter before it is a
    # subscript, not a factor: S_{abc} and \text{cyclic} must keep the letter
    (re.compile(r'(?<=[0-9\)\}\]\}])\s*c(?=\s*\})'), ''),
    (re.compile(r'(?<=_[-+])\s*c(?=\s*\})'), ''),
    # a power-counting label: the small parameter of these expansions is the
    # velocity, so a term of order one over the speed squared is order v squared
    (re.compile(r'O\s*\(\s*c\s*\^\s*\{\s*-\s*(\d)\s*\}\s*\)'), lambda m: 'O(v^{' + m.group(1) + '})'),
    # the speed as the last factor of a span
    (re.compile(r'(\\rvert|\\rVert)\s*c(?![A-Za-z_^])'), r'\1'),
    (re.compile(r'(\\pm|\\mp|\\times|\\cdot)\s*c(?![A-Za-z_])'), r'\1 1'),
    # A bare letter before the speed is a product of two letters, not a
    # factor: the matrix entry a^{2}+bc is not a^{2}+b.
    (re.compile(r'(?<=[0-9\)\}\]\|\}])\s*c\s*$'), ''),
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
    # the power of the speed, as a factor
    (re.compile(r'(?<![A-Za-z\\_])c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))(?=\s*(?:[)\}\],;]|[A-Za-z]|\\[A-Za-z,;!]|\())'), ''),
    # a trailing factor after a group, a modulus or a digit: m_0 c, {..} c, |p| c
    (re.compile(r'(?<=[\}\|0-9])\s*\\?,?\s*c(?![A-Za-z_^])'), ''),
    # the speed before any macro
    # The macros that begin a term: a vector, a derivative, a Greek letter.  A
    # relation is not a term: c\neq 1 is a statement about the constant, and
    # deleting the letter leaves \neq 1, which says nothing.
    (re.compile(r'(?<![A-Za-z\\_])(?<![_^]\{)c(?=\\(?!\}|neq|ne|le|ge|leq|geq|ll|gg|lt|gt|to|rightarrow|leftarrow|pm|mp|times|cdot|approx|equiv|sim|simeq|cong|in|notin|subset|cup|cap|quad|qquad|text|mathrm|left|right|bigl|bigr|Big|big|lvert|rvert|vert|langle|rangle|label|tag|nonumber|notag|hspace))'), ''),
    # after a modulus, a thin space, or a coupling: a trailing factor
    (re.compile(r'(?<=[\|\}])\s*\\?,?\s*c(?![A-Za-z_^])'), ''),
    (re.compile(r'\\,\s*c(?![A-Za-z_])'), ' '),
    (re.compile(r'Z\s*\\alpha\s*c(?![A-Za-z_])'), r'Z\\alpha'),
    # A comparison with the speed is a statement about a velocity: v<c, |p|<c.
    # b<c compares two indices, and a<b<c is a chain of them; both keep the
    # letter.  The left side must be a velocity, an energy-like symbol or a
    # modulus, never a bare index.
    (re.compile(r'((?<![A-Za-z\\])[vur](?![A-Za-z])|\\rvert|\||\d|\))(<|>|\\le|\\ge|\\lt|\\gt)\s*c(?![A-Za-z_])'),
     lambda m: m.group(1) + m.group(2) + '1'),
    # the square at the end of an expression
    (re.compile(r'(^|[=+\-])\s*c\s*\^\s*(?:\{\s*[2-5]\s*\}|[2-5](?!\d))\s*$'), lambda m: m.group(1) + '1'),
    # a coefficient that ends in pi, and the speed before a modulus
    (re.compile(r'\\pi\s*c(?![A-Za-z_])'), r'\\pi'),
    (re.compile(r'(?<![A-Za-z\\_])c\s*(?=\|)'), ''),
    # a comparison with the speed: the fraction is one
    (re.compile(r'(\\ll|\\gg|\\lll|\\lesssim|\\gtrsim|\\sim|\\approx|\\simeq)\s*c(?![A-Za-z_])'), r'\1 1'),
    # the speed multiplying a bracket that opens an expression
    (re.compile(r'(?<=[=+\-])\s*c\s*(?=\()'), ''),
    # a quantity over the speed
    (re.compile(r'([\)\}\]])?\s*/\s*c\s*\^\s*(?:\{\s*[24]\s*\}|[24](?!\d))'), r'\1'),
    (re.compile(r'/\s*c(?![A-Za-z_])'), ''),
    (re.compile(r'\\cdot\s*c(?![A-Za-z_])'), ''),
    # the speed multiplying a differential operator, a derivative or a vector
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\,\s*(?=\\(?:partial|nabla|sum|int|frac|dfrac|tfrac|tilde|mathcal)(?![A-Za-z]))'), ' '),
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\,\s*(?=d(?:\\)?[A-Za-z])'), ' '),
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\(?:vec|tilde|partial|nabla|pi|omega|kappa|tanh|omicron|dot|mathfrak|mathcal|sum|int)(?![A-Za-z])'), ''),
    (re.compile(r'(?<![A-Za-z\\_])c\s*\\,(?=\\|[0-9A-Za-z])'), ' '),
    (re.compile(r'\\to\s*c(?![A-Za-z_])'), r'\\to 1'),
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

# A conversion that leaves one of these has broken the page while removing the
# letter, and no census can see it, because the letter is gone.
DAMAGE = (
    re.compile(r'\^\s*\{?\s*\d+\s*\}?\s*\^\s*\{?\s*\d'),
    re.compile(r'\\frac\s*\{[^{}]*\}\s*\{\s*\}'),
    re.compile(r'\\frac\s*\{\s*\}\s*\{'),
    re.compile(r'\(\s*\)'),
)


# A group is an index or a word, never a unit. Losing one is invisible to every
# shape and validity test: \varepsilon_{abc} and \varepsilon_{ab} both parse and
# both read as converted, so the guard is on the tokens themselves.
GROUP = re.compile(r'_\{[^{}]{1,24}\}|\\text\{[^{}]{1,24}\}|\\\{[^{}]{1,24}\\}')


def unfaithful(before, after):
    """Groups the conversion dropped -- the one change no other test can see."""
    return sorted(Counter(GROUP.findall(before)) - Counter(GROUP.findall(after)))


def damaged(text):
    # An emptied span is the one break the patterns below cannot see from the
    # text alone: it turns $x$ into $$, which the sweep reads as a delimiter.
    for m in MATH.finditer(text):
        if not (m.group(1) if m.group(1) is not None else m.group(2)).strip():
            return ["empty span"]
    for line in text.splitlines():
        if line.count("$") % 2:
            return ["odd dollar count"]
    for m in re.finditer(r'\\(?:mathrm|text|mathbf|mathcal|bm)\\s*(?=[}_,;:=)])', text):
        return ["argless font macro: " + m.group(0)]
    return [d.pattern for d in DAMAGE if d.search(text)]



def _group(s, i):
    """The text of the brace group that opens at s[i], and the index after it."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
    return None, i


PURE_SPEED = re.compile(r'^c(?:\s*\^\s*(?:\{\s*-?\s*[2-5]\s*\}|-?[2-5]))?$')
DECLARATION = re.compile(r'^c\s*=\s*1$')
C_TERM = r'c(?:\s*\^\s*\{?\s*\d+\s*\}?)?'
# shapes in which the letter is a scalar field, a coefficient, a bound or a
# state scalar rather than the speed; the substitution list must not touch them
COEF_GUARD = re.compile(
    r'(?<![A-Za-z\\_])c\s*\(\s*t\s*\)'          # c(t), a function of time
    r'|c\s*\\,?\s*\\mathbb'                      # c 1, a multiple of the identity
    r'|\\Box\s*c(?![A-Za-z])'                    # the second derivative of c
    r'|(?<![A-Za-z\\_])c\s*(?:\\ge|\\le|\\geq|\\leq|<|>|\\ne|\\neq|\\in)'
    r'|(?<![A-Za-z\\_])c\s*\\,?\s*(?:\\lvert|\\psi|U(?![A-Za-z]))'
    r'|\\frac\{\s*1\s*\}\{\s*c\s*\}'             # the 1/c of a dimension bookkeeping
    r'|(?<![A-Za-z\\_])c\s*\\gamma_5'            # the shift of the root
    r'|(?<![A-Za-z\\_])c\s*\(\s*(?:e_\{?t|\\vec|\\tilde|\\mathbb|\\mathcal)'
    r'|(?<![A-Za-z\\_])c\s*\\,?\s*\\mathrm'      # c Vect, a dimensionful factor
)
SELF_DEFINITION = re.compile(
    r'^\s*' + C_TERM + r'\s*\\?=\s*' + C_TERM + r'\s*$'
    r'|^\s*' + C_TERM + r'\s*\\in\s*\\\{\s*[^}]*\\\}\s*$')


def self_definition(span):
    """A relation whose two sides are the letter alone defines the letter.

    c^{2}=c and c in {0,1} are the idempotent projector of the informational
    pages, not the speed; the power rule would read them as 1=c.  A dispersion
    relation is not this: there the letter appears as c^{2} inside a longer
    expression on each side, and the rules must reach it.
    """
    return bool(SELF_DEFINITION.match(span))
PURE_POWER = re.compile(r'^c\s*\^\s*(?:\{\s*-?\s*[2-5]\s*\}|-?[2-5])$')


def defrac(span):
    """A fraction whose numerator or denominator is the speed alone.

    Parentheses are balanced by the caller's regex, braces are not: a numerator
    can hold a nested \\sqrt{m^{2}-E^{2}}, so the groups are read by hand rather
    than by a pattern with a fixed nesting depth.
    """
    for _ in range(8):
        for m in re.finditer(r'\\[dt]?frac\s*\{', span):
            num, after = _group(span, span.index("{", m.start()))
            if num is None:
                continue
            k = after
            while k < len(span) and span[k] == " ":
                k += 1
            if k >= len(span) or span[k] != "{":
                continue
            den, end = _group(span, k)
            if den is None:
                continue
            if PURE_SPEED.match(den.strip()):
                span = span[:m.start()] + num + " " + span[end:]
                break
            if PURE_SPEED.match(num.strip()):
                span = span[:m.start()] + "\\frac{1}{" + den + "}" + span[end:]
                break
        else:
            break
    return span


# a bare list of single letters is a set of index labels, not a product
INDEX_LIST_LOCAL = re.compile(
    r'^\s*[\(\[]?\s*[a-z](?:\s*,\s*[a-z])+\s*[\)\]]?\s*$'
    r'|^\s*\\\{[a-z](?:\s*,\s*[a-z])+\\\}(?:\s*=\s*\\\{[a-z](?:\s*,\s*[a-z])+\\\})?\s*$')


def convert_span(span):
    if INDEX_LIST_LOCAL.match(span):
        return span
    if PURE_POWER.match(span.strip()):
        return "1"
    # a span that is only the declaration loses its whole content; the sentence
    # around it has to be rewritten, which no substitution can do
    if DECLARATION.match(span.strip()):
        return span
    # the same letter also names a scalar field and a coefficient, and no shape
    # below separates it from the speed: c(t) is a function, c 1 multiplies the
    # identity, Box c is its second derivative, c>=0 and c|psi> are a parameter.
    # Such a span is left whole for a reader.
    if COEF_GUARD.search(span):
        return span
    # a relation that defines the letter leaves it alone
    if self_definition(span):
        return span
    # a font-switched or operator-bound letter is a label, not the speed: the
    # critical field F_{\mathrm c}, the transpose Q_{\mathrm c}, the matrix
    # whose determinant is written \det c must keep their letter
    held = []
    def hold(m):
        held.append(m.group(0))
        return '\x01%d\x02' % (len(held) - 1)
    span = re.sub(r'\\(?:mathrm|det|mathbf)\s*c(?![A-Za-z])', hold, span)
    span = defrac(span)
    for rx, rep in RULES:
        span = rx.sub(rep, span)
    span = re.sub(r'(?<=[A-Za-z\u03d9}])\s+1\s*/', '/', span)
    # the removals leave a space before a closer and a thin space after a
    # relation; both are valid TeX and both are noise
    # \ ] is a thin space before a bracket, not a display delimiter: a space
    # that follows a backslash is never free to remove.  A brace is left alone:
    # inside \text{...} the space is part of the text.
    span = re.sub(r'(?<!\\)\s+([)\]])', r'\1', span)
    span = re.sub(r'\s+(\\(?:right|bigr|Bigr|biggr))\b', r'\1', span)
    # a literal one left in front of a symbol is not a coefficient: 1\vec,
    # 1\,4\pi, -1 \left( all read as the symbol itself
    span = re.sub(r'(?<![0-9.\\_^{])1\s*\\,(?=\S)', '', span)
    span = re.sub(r'(?<![0-9.\\_^{])1\s*(?=\\(?:vec|left|frac|mathbf|boldsymbol|psi|Xi|Phi|'
                  r'Upsilon|kappa|nu|omega|sigma|pi|partial|nabla|Box|lvert|langle|'
                  r'mathrm|operatorname|det|boxed|mathcal|hat|tilde|bar|exp|sqrt|cdot))', '', span)
    span = re.sub(r'([-=+])\s*\\,(?=\S)', r'\1', span)
    span = re.sub(r'([-=+])\s+\\left', r'\1\\left', span)
    return re.sub(r'\x01(\d+)\x02', lambda m: held[int(m.group(1))], span)



# Prose, outside the spans. A page that lists "c the speed of light" among its
# symbols is declaring the constant, and the entry is the declaration; with the
# speed one the entry is removed. The rest are sentences that count powers of a
# quantity that is now one: the count survives as a count of the speed, which
# is what the sentence was about.
PROSE = (
    (re.compile(r',\s*\$c\$\s+the speed of light\b'), ''),
    (re.compile(r'\$c\$\s+the speed of light\s*,\s*'), ''),
    (re.compile(r'\$c\$\s+the speed of light\b'), 'the speed'),
    (re.compile(r'\s+in units of \$c\$'), ''),
    (re.compile(r'\$G\$ and \$c\$ divided out'), '$G$ divided out'),
    (re.compile(r'[Ww]ith \$c\$, \$G\$ and the action constant'), 'With $G$ and the action constant'),
    (re.compile(r'moves at \$c\$'), 'moves at the speed of light'),
    (re.compile(r'speed below \$c\$'), 'subluminal speed'),
    (re.compile(r'\$r_s\$ and \$c\$'), '$r_s$'),
    # the symbol list: "$c$ the light speed" is the entry, and the entry is the
    # declaration; the words stay, the letter goes
    (re.compile(r'\$c\$\s+(?:the\s+)?(?:local\s+)?(?:light|lighting)\s*speed'), 'the light speed'),
    (re.compile(r'\$c\$\s+(?:the\s+)?limiting\s+speed'), 'the limiting speed'),
    (re.compile(r'the\s+(?:local\s+)?light\s+speed\s+\$c\$'), 'the light speed'),
    (re.compile(r'the\s+speed\s+\$c\$'), 'the speed'),
    (re.compile(r'the factor \$c\$'), 'the factor of the speed'),
    (re.compile(r'\$c\$ is in the arena'), 'the speed is in the arena'),
    (re.compile(r'at fixed \$c\$ and \$e\$'), 'at fixed speed and charge'),
    (re.compile(r'power of \$c\$'), 'power of the speed'),
    (re.compile(r'factors of \$c\$'), 'factors of the speed'),
    (re.compile(r'\$h\$ and \$c\$ multiply no row, so they are not parameters\.'),
     'The action quantum and the speed multiply no row, so with both set to one they are not parameters.'),
)


ROW_SPEED = re.compile(r'^[^\n]*\|\s*\$c(?:=1)?\$\s*\|\s*[^|\n]*(?:[Ss]peed of light|light speed|limiting speed)[^|\n]*\|[^\n]*\n', re.M)
ROW_CELL = re.compile(r'\|\s*\$c(?:=1)?\$\s*,\s*')
ROW_TAIL = re.compile(r',\s*\$c(?:=1)?\$\s*(?=\|)')


def prose(text):
    # a symbol-table row whose entry *is* the constant: with the speed one the
    # row is the declaration and goes; a row that also names an object keeps it
    text = ROW_SPEED.sub('', text)
    text = ROW_CELL.sub('| ', text)
    text = ROW_TAIL.sub(' ', text)
    for rx, rep in PROSE:
        text = rx.sub(rep, text)
    return text


def convert(text):
    out, last = [], 0
    for m in MATH.finditer(text):
        out.append(text[last:m.start()])
        group = 1 if m.group(1) is not None else 2
        delim = "$$" if group == 1 else "$"
        before = m.group(group)
        after = convert_span(before)
        # a rule that drops an index or a word has broken the span; the span is
        # then left as it stands, so a latent defect cannot travel into a page
        out.append(delim + (before if unfaithful(before, after) else after) + delim)
        last = m.end()
    out.append(text[last:])
    return prose("".join(out))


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
        rows.append((left if (left or damaged(candidate)) else 0, str(p), text, candidate))
    return rows


def main(argv):
    # Frozen.  Reading the queue showed that no substitution can tell the speed
    # from a component, a cosine, a coefficient or a scalar field: c^{3} became
    # 1 and b^2+c^2 became b^2+1.  The module stays as the census and suggestion
    # tool it is; a page is edited by a reader, one span at a time.
    print("migration_c_apply is frozen: no page is written by substitution.")
    print("convert_span() may be consulted for a single span; a verdict is a")
    print("reader's.  See the runbook, section 'The freeze'.")
    return 3


def _retired_main(argv):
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
            if candidate != text and work(candidate) == 0 and not damaged(candidate):
                pathlib.Path(p).write_text(candidate, encoding="utf-8")
                print("converted", p)
            else:
                print("left", p)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
