#!/usr/bin/env python3
"""Sweep for the Original-Planck-units migration.

    python3 articles_internal/migration_sweep.py FILE [FILE ...]
    python3 articles_internal/migration_sweep.py --all [--json OUT] [--strict]
    python3 articles_internal/migration_sweep.py --scope

Exit 0 when every file is clean, 1 otherwise.  Every hit is printed with its
line and its shape: a hit is a question, not a verdict.

Shapes it reads:
  1  token        \\mathrm{unit} or \\text{unit}, including compound units
  2  bare         a unit right after a math span:  $420$ MeV
  3  hybrid       a unit with a $^{-2}$ exponent:  GeV$^{-2}$
  4  word         a unit word in prose:  in kilograms, a few metres
  5  header       a unit in a table header or a caption
  6  symbol       a per-unit symbol in a display:  l_P, m_P, \\ell_P
  7  quotient     a denominator that is a Planck unit:  m/m_P, \\frac{r}{l_P}
  8  hbar         \\hbar or h/2\\pi, which is 1/2\\pi when h is 1
  9  sentence     the convention sentence: exactly once, and only if needed
 10  mixed        a row or display holding both a Planck number and an SI one
 11  markup       a `$` parity break in prose, or an inline `$$`: the page
                  prints its own LaTeX, so no unit count can call it migrated
 12  empty        a `\\frac` with an empty numerator or denominator, left by a
                  substitution that deleted the constant and kept the fraction

What it cannot see, and the reader must: a column headed "length in metres"
whose cells are already numbers, a quantity whose dimension is named nowhere, a
wrong Planck energy, and whether the prose still makes its claim.  Markup is
half a render check: a lost brace (`j{:}+`) and a command glued to a capital
(`16\\piM`) pass shape 11 and fail only KaTeX.
"""
import json
import pathlib
import re
import sys

# ---------------------------------------------------------------- vocabulary

UNITS = set("""
m cm mm nm pm fm km s ms ns ps fs min h hr yr K J eV keV MeV GeV TeV Hz kHz
MHz GHz kg g mg ug t C V W N Pa Wb dyn rad sr atm barn nb pb fb mb mol AU pc
kpc Mpc ly kyr Myr Gyr
""".split())

# An angle is a ratio of two lengths, so "rad" (and the steradian) labels a pure
# number, not a physics unit: the corpus keeps it.  Reported as "angle", never
# hard -- see physics-units-and-the-original-planck-units.md.
DIMENSIONLESS = {"rad", "mrad", "urad", "sr"}
AUX = {"c"}          # allowed inside a compound unit, never a unit on its own
UNIT_ALT = "|".join(sorted(UNITS | AUX, key=len, reverse=True))
UNIT_ALT_ONLY = "|".join(sorted(UNITS, key=len, reverse=True))

# A page whose subject *is* the dimensional bookkeeping -- the anchors, the six
# conversions, the statement that nothing is set to one -- cannot be written in
# the units it audits without deleting its own argument.  Such a page carries
# this comment as its second line and both instruments report it, with its hits
# as questions, never as a failure.
EXEMPT_MARK = re.compile(r"<!--\s*migration:\s*dimensional audit\b")
SENTENCE = (
    "We work in the Original Planck Units, so every equation is written in "
    "dimensionless ratios in those units, with the ratio implicit in the "
    "letter, and no dimensionful number survives."
)

WORD_SAFE = (
    r"(?:kilograms?|grammes?|grams?|metres?|meters?|centimetres?|centimeters?|"
    r"millimetres?|millimeters?|nanometres?|nanometers?|femtometres?|"
    r"femtometers?|kilometres?|kilometers?|kelvins?|joules?|coulombs?|"
    r"amperes?|volts?|watts?|newtons?|pascals?|fermis?|barns?|solar masses?)"
)
WORD_SEC = r"(?:seconds?)"
WORD_UNAMB = (
    r"(?:electronvolts?|kiloelectronvolts?|megaelectronvolts?|"
    r"gigaelectronvolts?|teraelectronvolts?)"
)
# "a second" is the ordinal as often as the unit: only a number or a
# preposition licenses it as a unit.
# A hyphen closes a unit word's licence: "in second-hand accounts" is prose,
# "a 10-metre rod" is not a quantity statement either.  The corpus does not
# print compound unit adjectives, so the hyphen is read as a word boundary.
WORD_CTX = [
    re.compile(r"\b(?:in|per|into|from|expressed in|measured in)\s+" + WORD_SAFE + r"(?!-?[A-Za-z])", re.I),
    re.compile(r"\b(?:in|per)\s+" + WORD_SEC + r"(?!-?[A-Za-z])", re.I),
    re.compile(r"\b(a|an|one|two|three|four|five|six|seven|eight|nine|ten|"
               r"few|several|many)\s+(" + WORD_SAFE + r")(?!-?[A-Za-z])", re.I),
    re.compile(r"\b\d[\d.,]*\s*(?:\\times\s*10\^\{?-?\d+\}?)?\s*(?:" + WORD_SAFE +
               r"|" + WORD_SEC + r")(?!-?[A-Za-z])", re.I),
    re.compile(r"\b" + WORD_UNAMB + r"(?![A-Za-z])", re.I),
    # A unit symbol in prose: "5 GeV", "at a GeV".  The eV family and the few
    # unambiguous length symbols only; a bare "g" or "T" would be a letter.
    re.compile(r"(?<![\w$\\])\d[\d.,]*(?:\s*\\times\s*10\^\{?-?\d+\}?)?\s*"
               r"(?:GeV|MeV|TeV|keV|eV|fm|kg|nm|cm|mm|km|Hz)(?![A-Za-z])"),
    re.compile(r"\b(?:a|an|one|per|in)\s+(?:GeV|MeV|TeV|keV|eV)(?![A-Za-z])"),
]

# A unit followed by _ , ^, { or a closing $ is inside math, so it is a letter
# (the m of m_{\text{IR}}, the m of $m$), not a metre.
BARE_TAIL = re.compile(r"\s*(?:\\,)?\s*(" + UNIT_ALT + r")(?![A-Za-z_^{$=(])")
HYBRID = re.compile(r"(?<![A-Za-z0-9])(" + UNIT_ALT + r")\s*\$\s*\^\s*\{?\s*[-−]?\d")
# M_{P} is the Planck mass, a scale name like M_X; the rest are units.
# S is a unit (siemens) but S_{\mathrm{P}} in this corpus is a spin vector with a
# polarisation label; the per-Planck letter set stops at R.
SYMBOL = re.compile(r"\\ell_\{?P\}?|(?<![A-Za-z\\])(?:l|t|m|E|T|q|p|F|A|B|H)_\{?P\}?|(?<![A-Za-z\\])[A-LN-RT-Z]_\{?\\mathrm\{P\}")
QUOTIENT = re.compile(
    r"(?:\\frac\{[^{}]*\}\{\s*|(?<![A-Za-z0-9])[A-Za-z0-9}\]]*\s*/\s*\(?\s*)"
    r"(?:\\ell_\{?P\}?|(?:l|t|m|E|T|q|p|A|F|B|H)_\{?P\}?)"
)
HBAR = re.compile(r"\\hbar|\\frac\{\s*h\s*\}\{\s*2\s*\\pi(?:\s*\})?|h\s*/\s*\(?\s*2\s*\\pi")
# The action constant written plainly.  h = 1 in these units, so a surviving h is
# as much a failure as \hbar: E=hf reads E=f.  Only positions where h can be the
# constant are read -- a product with c, \nu or f, a numerator over \pi, a value --
# because the biquaternion component h and the Lie algebra \mathfrak h are letters
# too.  Spans already claimed by HBAR are skipped, so nothing is counted twice.
ACTION = re.compile(
    r"\\frac\{\s*h\s*\}\{\s*\d*\s*\\pi"
    # h^n over pi^n: the square and cube of h/2pi, written as a fraction.  The
    # exponents must match, which is what keeps the Higgs field and the
    # quaternion unit h out -- neither is ever divided by pi^n.
    r"|\\frac\{\s*(?:[\d.]+\s*\\?,?\s*)?h\s*\^\s*\{?\s*(\d)\s*\}?\s*\}\{\s*(?:[\d.]+\s*\\?,?\s*)?\\pi\s*\^\s*\{?\s*\1\s*\}?"
    # the phase-space cell: d^n p / h^n
    r"|(?<![A-Za-z\\_^])[dD]\s*\^\s*\{?\s*(\d)\s*\}?\s*p\s*/\s*h\s*\^\s*\{?\s*\2"
    # h alone in a denominator: 2\pi/h, the phase e^{2\pi iS/h}, mc/h.  The
    # letter after h is barred so the biquaternion component h_x and \partial h
    # are not read as the constant; a numerator holding a step h in parentheses
    # -- (x+h), (x+ih) -- is a difference quotient, and /h after a closing
    # parenthesis is that step divided out, so both are left to the reader.
    r"|\\frac\{(?![^{}]*h\s*\))[^{}]{1,40}\}\{\s*h\s*\}"
    r"|(?<!\))/\s*h(?:\s*\^\s*\{?\s*\d+\s*\}?)?(?![A-Za-z_])"
    r"|(?<![A-Za-z\\_^'])(?<!\\mathrm\{)h\s*(?:\\,)?\s*c(?![A-Za-z])"
    # h times a frequency is the constant; h\nu\nu is the Dirac Yukawa coupling,
    # three field names in a row, and is not.
    r"|(?<![A-Za-z\\_^'])(?<!\\mathrm\{)h\s*(?:\\,)?\s*\\nu(?!\s*\\nu)"
    r"|(?<![A-Za-z\\_^'])(?<!\\mathrm\{)h\s*(?:\\,)?\s*f(?![A-Za-z])"
    # h times any other symbol over a multiple of pi: \frac{h\,N}{4\pi},
    # \frac{h^{2}\,J}{16\pi^{2}}, \frac{h\,\kappa}{4\pi}.  The structure is
    # what makes this safe -- neither the quaternion component h nor the Higgs
    # field is ever divided by pi -- so the partner letter need not be listed.
    r"|\\frac\{\s*(?<![A-Za-z\\])h(?:\s*\^\s*\{?\s*\d\s*\}?)?\s*(?:\\,\s*)?[A-Za-z\\][^{}]*\}\{\s*(?:[\d.]+\s*\\?,?\s*)?\\pi"
    r"|2\s*\\pi\s*\\?,?\s*h(?![A-Za-z_])")
# A single letter in parentheses is a function argument or an enumeration label
# -- \beta(g), "kind (c)" -- so a parenthesised unit must be two characters or more.
HEADER_UNIT = re.compile(
    r"\(\s*(?:" + "|".join(u for u in sorted(UNITS) if len(u) > 1
                           and u not in DIMENSIONLESS) + r")\s*\)"
    r"|\b(?:in|per)\s+(?:" + UNIT_ALT + r")\b(?!\.\s*[A-Z])"
)
PLANCK_NUM = re.compile(r"\d(?:\.\d+)?\s*\\times\s*10\^\{?\s*(?:-(?:1[89]|[2-4]\d)|[3-9]\d)\s*\}?")  # -18..-49 and +30..+99; residuals excluded by has_quantity
# A number quoted as a numerical residual is a tolerance, not a quantity:
# "matched to 4e-18", "zero to 5e-12", "agreement to 1e-16".
RESIDUAL = re.compile(r"discrepanc|residual|matched|vanish|zero\s+to|agreement|tolerance|"
                      r"checks?\b[^.]{0,40}?\b(?:gave|give|agree)|agrees?\s+to|"
                      r"round[\s-]?off|precision|accura|holding|holds?\s+to|"
                      r"verified|reproduc|finite[\s-]differenc", re.I)


def residual_column(text, pos):
    """True when the number sits in a table whose header names a residual column.

    A tolerance table prints the header once ("| check | residual |") and then only
    bare cells ("| $3\times10^{-18}$ |"), so the word is not on the row.
    """
    line_start = text.rfind("\n", 0, pos) + 1
    start = line_start
    block = []
    while start > 0:
        prev_start = text.rfind("\n", 0, start - 1) + 1
        prev = text[prev_start:start]
        if not prev.lstrip().startswith("|"):
            break
        block.append(prev)
        start = prev_start
    return any(re.search(r"\|\s*\**\s*(?:residual|residue|error)\b", row, re.I) for row in block)


def has_quantity(text):
    """True when some Planck-scale number in the text is a quantity and not a residual."""
    for m in PLANCK_NUM.finditer(text):
        before = text[max(0, m.start() - 8):m.start()]
        if re.search(r"\bto\s*\$?\s*$", before):
            continue                      # "vanishes to 4e-39", "1.0 to 1e-39"
        ls = text.rfind("\n", 0, m.start()) + 1
        le = text.find("\n", m.end())
        line = text[ls:le if le != -1 else len(text)]
        if RESIDUAL.search(line):
            continue
        if line.lstrip().startswith("|") and residual_column(text, m.start()):
            continue
        after = text[m.end():m.end() + 20]
        if re.match(r"\$?\s*(?:check|agreement|residual|tolerance|precision)\b", after):
            continue                  # "the 3.1e-42 check", a restated residual
        return True
    return False
BARE_MAG = re.compile(r"(?<![\\\w.^{])(?:[1-9]\d{1,6})(?:\.\d+)?(?![0-9}])(?!\s*\\(?:pi|times|alpha|gamma|beta|mu|Lambda))")

EXCLUDED_NAME = {"physics-units-and-the-original-planck-units.md",
                 "physics-units-and-the-original-planck-units_simplified.md"}
EXCLUDED_DIRS = {"migration-reports", "__pycache__"}


# ---------------------------------------------------------------- helpers

def split_math(text):
    """Return (spans, masked, no_displays).

    masked        both kinds of math blanked, for prose checks
    no_displays   only $$...$$ blanked, so inline $...$ survives
    """
    spans = []
    for m in re.finditer(r"\$\$(.+?)\$\$", text, re.S):
        spans.append((m.start(), m.end(), "display"))
    chars = list(text)
    for s, e, _ in spans:
        for i in range(s, e):
            if chars[i] != "\n":
                chars[i] = "\0"
    masked_inline = "".join(chars)
    for m in re.finditer(r"\$([^$\n\0]+?)\$", masked_inline):
        spans.append((m.start(), m.end(), "inline"))
    spans.sort()

    masked = list(text)
    no_displays = list(text)
    for s, e, kind in spans:
        for i in range(s, e):
            if text[i] == "\n":
                continue
            masked[i] = " "
            if kind == "display":
                no_displays[i] = " "
    return spans, "".join(masked), "".join(no_displays)


def unit_content(body):
    """True when the inside of \\mathrm{...} is a unit expression.

    'h.c.' is an abbreviation, not an hour and a c; a period therefore
    disqualifies the content, as does any word that is not a unit.
    """
    # "'s" is a possessive, not a second; "h.c." is an abbreviation, not an
    # hour and a c.
    if "." in body or "'" in body or "\u2019" in body:
        return False
    words = re.findall(r"[A-Za-z]+", body)
    if not words:
        return False
    if not all(w in UNITS or w in AUX for w in words):
        return False
    return any(w in UNITS for w in words)


def is_header_row(lines, i):
    """A table row is a header only when a separator line follows it."""
    if not lines[i].lstrip().startswith("|"):
        return False
    j = i + 1
    while j < len(lines) and not lines[j].strip():
        j += 1
    if j >= len(lines):
        return False
    nxt = lines[j]
    return "-" in nxt and bool(re.fullmatch(r"\s*\|?[\s:|-]*-[\s:|-]*\|?\s*", nxt))


def math_commands(text, spans, commands=("mathrm", "text")):
    """Yield (line, offset, rendered) for each \\mathrm{...}-like command in math."""
    for s, e, _ in spans:
        body = text[s:e]
        for m in re.finditer(r"\\(?:" + "|".join(commands) + r")\{", body):
            i = m.end()
            depth = 1
            while i < len(body) and depth:
                if body[i] == "{":
                    depth += 1
                elif body[i] == "}":
                    depth -= 1
                i += 1
            inner = body[m.end():i - 1]
            yield s + m.start(), s + i, inner, m.group(0)[1:-1]


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def lineno_table(text):
    return text.splitlines()


# ---------------------------------------------------------------- the sweep

def sweep(path):
    p = pathlib.Path(path)
    text = p.read_text(encoding="utf-8", errors="replace")
    spans, masked, no_displays = split_math(text)
    lines = lineno_table(text)
    hits = []          # (line, shape, excerpt, hard)
    counts = {k: 0 for k in
              ("token", "bare", "hybrid", "word", "header", "symbol",
               "quotient", "hbar", "action", "mixed", "angle",
               "markup", "empty")}

    def add(line, shape, excerpt, hard=True):
        hits.append((line, shape, excerpt.strip()[:160], hard))
        counts[shape] += 1

    # 1. unit tokens inside math
    for off, end, inner, cmd in math_commands(text, spans):
        # A single letter in \text or a subscripted \mathrm is a label: the C of
        # the Coulomb channel, the K of the Keldysh kernel, not a coulomb or a kelvin.
        if cmd == "text" and re.fullmatch(r"\s*[A-Za-z]\s*", inner):
            continue
        # A subscript label is never a unit: S_{\text{min}} is the minimum, not a minute.
        if cmd == "text" and re.fullmatch(r"\s*[A-Za-z]+\s*", inner) and text[max(0, off - 2):off] in ("_{", "^{"):
            continue
        if re.fullmatch(r"\s*[A-Za-z]\s*", inner) and text[max(0, off - 2):off] in ("_{", "^{"):
            continue
        # A multi-letter word in a subscript names the quantity, not the unit:
        # t_{\mathrm{dyn}} is the dynamical time (not a dyne), r_{\mathrm{rad}}
        # the radiative radius (not radians), \mu_{\mathrm{mol}} the molecular
        # weight (not a mole).  Review, not hard: E_{\mathrm{GeV}} does name a
        # unit, and there the subscript is the ratio already.
        if (len(inner.strip()) > 1 and text[max(0, off - 2):off] in ("_{", "^{")
                and unit_content(inner)):
            ln = line_of(text, off)
            add(ln, "mixed", "subscript label " + inner.strip() + "  |  " + lines[ln - 1], hard=False)
            continue
        # A single letter followed by "(" is a function or kernel name: \mathrm{K}(X,Y).
        if re.fullmatch(r"\s*[A-Za-z]\s*", inner) and text[end:end + 1] == "(":
            continue
        # A single letter is a unit only when a number precedes it: 5\,\mathrm{J} is joules,
        # but the bare \mathrm{J} of a reflection operator is a label.
        if re.fullmatch(r"\s*[A-Za-z]\s*", inner):
            prev = text[max(0, off - 8):off]
            if not re.search(r"[}\d]\s*(?:\\[ ,;])?\s*$", prev):
                continue
        if unit_content(inner):
            ln = line_of(text, off)
            ctx = lines[ln - 1] if ln <= len(lines) else ""
            if inner.strip() in DIMENSIONLESS:
                add(ln, "angle", inner.strip() + "  |  " + ctx, hard=False)
            else:
                add(ln, "token", ctx or inner)

    # 2. bare unit right after a math span
    for s, e, _kind in spans:
        # "frame$'$s" is a possessive: a unit glued to the word before the span
        # is the tail of that word, not a unit.
        if s and no_displays[s - 1].isalpha():
            continue
        m = BARE_TAIL.match(no_displays, e)
        # "J. Fredsted" is an author's initial, not a joule.
        if m and re.fullmatch(r"[A-Z]", m.group(1)) and no_displays[m.end():m.end() + 1] == ".":
            m = None
        # "$\mathfrak{su}(2)$s" and "two $1$s" are plurals: a suffix glued to the
        # closing delimiter continues the word, it does not start one. A unit is
        # spaced ("5$ GeV") or carries a prefix of its own ("$\mu$s").
        if m and e < len(no_displays) and not no_displays[e].isspace():
            body = text[s:e].strip("$")
            if body.endswith(")") or re.fullmatch(r"[-+\d.]+", body):
                m = None
        if m:
            ln = line_of(text, e)
            tok = m.group(0).strip()
            ctx = lines[ln - 1] if ln <= len(lines) else ""
            if tok in DIMENSIONLESS:
                add(ln, "angle", tok + "  |  " + ctx, hard=False)
            else:
                add(ln, "bare", tok + "  |  " + ctx)

    # 3. hybrid unit
    for m in HYBRID.finditer(text):
        ln = line_of(text, m.start())
        add(ln, "hybrid", m.group(0) + "  |  " + (lines[ln - 1] if ln <= len(lines) else ""))

    # 4. unit word in prose
    for rx in WORD_CTX:
        for m in rx.finditer(masked):
            ln = line_of(text, m.start())
            # "### 3. Second result" is a heading's ordinal, not a duration.
            if lines[ln - 1].lstrip().startswith("#") and re.search(r"[A-Z]", m.group(0)):
                continue
            verdict = True
            # A capitalised *spelled* unit word is a proper name: "deviation
            # from Coulomb", "in Coulomb the virial". Symbols are exempt --
            # "in GeV" is capitalised and is a unit.
            tail = m.group(0).split()[-1]
            if tail[:1].isupper() and re.fullmatch(WORD_SAFE, tail.lower()):
                continue
            if m.re.groups >= 2:
                det, word = m.group(1), m.group(2)
                # "a Gram matrix" is a proper name, not a mass.
                if word[:1].isupper():
                    continue
                # "a meter of the content", "a fermi sea": singular with an
                # indefinite article reads as an instrument or a name, so it
                # is surfaced for review and does not gate.
                if det.lower() in ("a", "an") and not word.lower().endswith("s"):
                    verdict = False
                if word.lower() == "second":
                    verdict = False
            # "in second order" is an ordinal; only a clause-final "in second"
            # would be a duration.
            if re.search(r"\bsecond\b", m.group(0), re.I) and not re.match(
                    r"\s*(?:[.,;:)]|$|and\b|or\b)", masked[m.end():m.end() + 12]):
                verdict = False
            add(ln, "word", m.group(0) + "  |  " + (lines[ln - 1] if ln <= len(lines) else ""),
                hard=verdict)

    # 5. unit in a table header or a caption
    # A unit inside math is not a label: "(pb)" in $1/(pb)$ is momentum and an
    # impact parameter, not a picobarn.
    masked_lines = masked.split("\n")
    for i in range(len(lines)):
        bare_line = masked_lines[i] if i < len(masked_lines) else lines[i]
        if is_header_row(lines, i):
            line = lines[i]
            # A subscript names the quantity: n_{\mathrm{dyn}} is "dynamical", not a dyne.
            inner = re.findall(r"(?<![_^{])\\(?:mathrm|text)\{([^{}]*)\}", line)
            # A header cell naming a single letter is a symbol column, not a unit column:
            # "| Locus | Condition on $\tilde{U}_{\mathrm{C}}$ | Character |".
            inner = [x for x in inner if len(x.strip()) > 1]
            if any(unit_content(x) and x.strip() not in DIMENSIONLESS for x in inner):
                add(i + 1, "header", line)
            elif HEADER_UNIT.search(bare_line):
                add(i + 1, "header", line)
        elif lines[i].lstrip().startswith("**") and HEADER_UNIT.search(bare_line):
            add(i + 1, "header", lines[i])

    # 6. per-unit symbols in a display
    for s, e, kind in spans:
        body = text[s:e]
        for m in SYMBOL.finditer(body):
            ln = line_of(text, s + m.start())
            add(ln, "symbol", m.group(0) + "  |  " + (lines[ln - 1] if ln <= len(lines) else ""))

    # 7. quotient over a Planck unit
    for m in QUOTIENT.finditer(text):
        ln = line_of(text, m.start())
        add(ln, "quotient", m.group(0) + "  |  " + (lines[ln - 1] if ln <= len(lines) else ""))

    # 8. hbar and h/2pi
    claimed = []
    for m in HBAR.finditer(text):
        claimed.append((m.start(), m.end()))
        ln = line_of(text, m.start())
        add(ln, "hbar", m.group(0) + "  |  " + (lines[ln - 1] if ln <= len(lines) else ""))

    # 9. the action constant written as h, which is 1
    for m in ACTION.finditer(text):
        if any(s < m.end() and m.start() < e for s, e in claimed):
            continue
        ln = line_of(text, m.start())
        add(ln, "action", m.group(0) + "  |  " + (lines[ln - 1] if ln <= len(lines) else ""))

    # 10. a row, a display or a paragraph holding both a Planck number and an
    #     SI magnitude.  Review only: a ratio such as 1/137.036 is legitimate.
    for s, e, kind in spans:
        body = text[s:e]
        if PLANCK_NUM.search(body) and BARE_MAG.search(body):
            ln = line_of(text, s)
            add(ln, "mixed", body.strip()[:120], hard=False)
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("|"):
            if PLANCK_NUM.search(line) and BARE_MAG.search(line):
                add(i, "mixed", line, hard=False)
        elif PLANCK_NUM.search(line):
            for m in PLANCK_NUM.finditer(line):
                window = line[max(0, m.start() - 60):m.end() + 60]
                found = [b for b in BARE_MAG.finditer(window)
                         if not re.match(r"\s*\\?/", window[b.end():b.end() + 3])]
                if found:
                    add(i, "mixed", line, hard=False)
                    break

    # 11. markup: a `$` parity break in prose, or an inline `$$`.
    #     Both make the renderer swallow a paragraph; neither is a unit, so
    #     this shape is the file's, not a site's.
    fence = False
    display = False
    for i, line in enumerate(lines, 1):
        s = line.strip()
        core = s.lstrip("> ").strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if display:
            if core.endswith("$$") or core.count("$$") % 2:
                display = False
            continue
        if core.startswith("$$"):
            if core.endswith("$$") and len(core) > 4:
                continue
            display = True
            continue
        # A `$` inside an inline code span is a quotation of the character, not
        # a delimiter; strip the spans before counting.
        prose = re.sub(r"`[^`\n]*`", "", line)
        if "$$" in prose:
            add(i, "markup", "inline display delimiter | " + s)
            continue
        if len(re.findall(r"(?<!\\)\$", prose)) % 2:
            add(i, "markup", "odd $ in prose | " + s)

    # 12. a fraction an edit emptied: `\frac{X}{}` or `\frac{}{X}`.  A
    #     constant deleted from a numerator or a denominator leaves the
    #     fraction, and the page then prints a formula with a hole in it.
    for s, e, kind in spans:
        for m in re.finditer(r"\\[dt]?frac", text[s:e]):
            off = s + m.start()
            i = s + m.end()
            groups, ok = [], True
            for _ in range(2):
                while i < e and text[i] in " \t\n":
                    i += 1
                if i >= e or text[i] != "{":
                    ok = False
                    break
                depth, start = 0, i + 1
                while i < e:
                    if text[i] == "{":
                        depth += 1
                    elif text[i] == "}":
                        depth -= 1
                        if depth == 0:
                            break
                    i += 1
                groups.append(text[start:i])
                i += 1
            if ok and len(groups) == 2 and (not groups[0].strip() or not groups[1].strip()):
                add(line_of(text, off), "empty", text[off:i])

    # 9. the convention sentence
    present = text.count(SENTENCE)
    # Only a real unit, or a number already written in Planck units, calls for
    # the sentence; a review-level hit is a question, not a dimension.
    # Markup is not a unit: a `$` in the wrong place does not ask for the
    # convention sentence.
    needs = any(h[3] and h[1] not in ("mixed", "markup") for h in hits) or has_quantity(text)
    sentence_state = "once" if present == 1 else ("absent" if present == 0 else f"{present}x")

    bad_sentence = bool(needs) and present != 1
    exempt = bool(EXEMPT_MARK.search(text))
    return dict(path=str(p), hits=hits, counts=counts, present=present,
                needs=bool(needs), sentence=sentence_state, exempt=exempt,
                hard=sum(1 for h in hits if h[3]),
                review=sum(1 for h in hits if not h[3]),
                sentence_fail=bad_sentence,
                fail=not exempt and (bool(sum(1 for h in hits if h[3])) or bad_sentence))


def report(r, strict=False):
    print(f"== {r['path']}")
    agg = {}
    for line, shape, excerpt, hard in r["hits"]:
        key = (line, shape)
        if key in agg:
            agg[key][1] += 1
        else:
            agg[key] = [excerpt, 1, hard]
    for (line, shape), (excerpt, n, hard) in sorted(
            agg.items(), key=lambda x: (x[0][1] != "mixed", x[0][1], x[0][0])):
        mark = "" if hard else "  (review)"
        more = f"  x{n}" if n > 1 else ""
        print(f"   {shape:8s} {line:5d}: {excerpt}{more}{mark}")
    c = r["counts"]
    print(f"   [token {c['token']}  bare {c['bare']}  hybrid {c['hybrid']}  "
          f"word {c['word']}  header {c['header']}  symbol {c['symbol']}  "
          f"quotient {c['quotient']}  hbar {c['hbar']}  action {c['action']}  mixed {c['mixed']}  angle {c['angle']}  empty {c['empty']}]")
    state = r["sentence"]
    bad_sentence = (r["needs"] and state != "once")
    print(f"   sentence: {state}" + ("  NEEDED HERE" if bad_sentence else ""))
    rows = sum(1 for k, v in agg.items() if v[2])
    hard = rows + (1 if bad_sentence else 0) + (r["review"] if strict else 0)
    if r["exempt"]:
        print(f"   EXEMPT (dimensional audit; {hard} hard shapes read as questions)")
    print(f"   RESULT {'PASS' if not hard or r['exempt'] else 'FAIL'}"
          f"  ({hard} hard, {r['review']} review)")
    return hard


def scope():
    """Every page the migration owns, in one order.

    The tree is walked once per directory and the result is sorted and
    de-duplicated, so two runs over the same disk print the same list.  A
    census is only comparable to another census that prints the same digest
    (see scope_digest): the earlier queue numbers drifted because they were
    quoted against a tree that had since changed.
    """
    root = pathlib.Path(".")
    seen = {}
    for d, pat in (("articles_physics", "*.md"),
                   ("articles_physics_simplified", "*.md"),
                   ("articles_internal", "**/*.md")):
        for p in sorted((root / d).glob(pat)):
            if p.name in EXCLUDED_NAME:
                continue
            if EXCLUDED_DIRS & set(p.parts):
                continue
            if p.name.startswith("migration-"):
                continue
            seen[str(p)] = p
    return [seen[k] for k in sorted(seen)]


def scope_digest(paths=None):
    """(count, sha256 prefix) of the scope, for the census header."""
    import hashlib
    paths = [str(p) for p in (scope() if paths is None else paths)]
    h = hashlib.sha256("\n".join(sorted(paths)).encode()).hexdigest()[:12]
    return len(paths), h


def main(argv):
    if "--scope" in argv:
        for p in scope():
            print(p)
        n, h = scope_digest()
        print(f"# tree {n} files sha256={h}", file=sys.stderr)
        return 0
    as_json = None
    argv = list(argv)
    if "--json" in argv:
        i = argv.index("--json")
        as_json = argv[i + 1] if i + 1 < len(argv) else None
        del argv[i:i + 2]
    files = [a for a in argv if not a.startswith("--")]
    strict = "--strict" in argv
    if "--all" in argv:
        files = [str(p) for p in scope()]
    if not files:
        print(__doc__)
        return 2
    results = []
    failed = 0
    hits = 0
    for f in files:
        r = sweep(f)
        results.append(r)
        hard = report(r, strict)
        if not r["exempt"]:
            hits += hard
            if hard:
                failed += 1
    # The records carry the pre-migration text on purpose; their counts are the
    # subject of the record, so they are reported apart and not summed with the
    # pages the migration is about.
    live = [r for r in results if not r["exempt"]]
    tot = {k: sum(r["counts"][k] for r in live) for k in results[0]["counts"]}
    print("\nTOTAL " + " ".join(f"{k}={v}" for k, v in tot.items()))
    print(f"files {len(results)}  exempt {len(results) - len(live)}  failing {failed}  "
          f"hard hits {hits}  with sentence {sum(1 for r in live if r['present'])}")
    if as_json:
        pathlib.Path(as_json).write_text(json.dumps(results, indent=1))
        print(f"written {as_json}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
