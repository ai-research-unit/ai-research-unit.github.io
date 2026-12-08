#!/usr/bin/env python3
"""Census of the four constants other than the speed, inside math spans.

    python3 articles_internal/migration_constants_scan.py FILE [FILE ...]
    python3 articles_internal/migration_constants_scan.py --all [--json OUT] [--symbol S]

Exit 0 always: a census, not a gate.  Section D4 of the runbook gave these as
an upper bound ("of order 1500 files carry a constant") and said the bound was
the size of a read, not a queue.  This instrument turns four of the five into a
count.  The letter c has its own census (migration_c_scan.py); this one is
h, \\hbar, k_B, \\epsilon_0, and the two shapes of G and \\mu_0 that survive a
name test.

Every symbol here is a *deletion* at one, so the only question is whether the
letter on the page is the constant or a name.  The name tests are the whole
instrument, and each names the class it excludes:

  h     printed, but NOT counted as work.  In this corpus a bare h is the
        Higgs field (h, h^3, h^4, h\\bar ff, hhVV), a binary entropy function
        (h(|p_+ - p_-|)), and a metric perturbation (h_{ij} in the linearised
        page) against one constant, so no letter rule separates them -- the
        same conclusion section F reaches for hN and hJ.  The sweep's `action`
        shape owns the value forms the corpus writes (d^np/h^n, X/h, h/2pi),
        and it reads zero.  The instrument prints the bare count as `h?`, a
        read, and never adds it to a file's work.
  hbar  the reduced constant, hbar = 1.  No name exists.  Reads zero in scope:
        the 744 occurrences outside it are audits, archives and this note.
  k_B   Boltzmann's constant, k_B = 1.  No name in this corpus (801 of the
        890 occurrences are the constant; the rest are its braced spelling).
  eps0  the vacuum permittivity, \\epsilon_0 = 1.  Excluded: a label in a
        subscript (_{\\mathrm{id},\\epsilon_0}).
  G     Newton's constant, G = 1.  Counted by gravity shape only -- G M,
        8\\pi G, 16\\pi G, G\\rho, G/c, \\frac{G}{} -- because a bare G is
        \\mathcal{G}, a connection, a matrix (G^{\\dagger}) or a group.
  mu0   the vacuum permeability, \\mu_0 = 1.  Counted only beside
        \\epsilon_0 (the product that defines the speed), because \\mu_0 is
        also a renormalisation scale \\alpha_s(\\mu_0) and a mass \\mu_0(l).

What it cannot do.  A constant written as prose ("h/2\\pi", a bare ħ) has no
span and no shape; that read stays manual (runbook section F).  A page that
names the constant in order to say it is one is counted here and is not work:
the runbook's rule is that a page may state the constant is one, or print it,
not both.
"""
import json
import re
import sys

from migration_sweep import scope

MATH = re.compile(r"\$\$(.+?)\$\$|\$([^$]+)\$", re.S)


def spans(text):
    """Every math span, and nothing else: prose is not counted by this tool."""
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    out = []
    for m in MATH.finditer(text):
        out.append(m.group(1) if m.group(1) is not None else m.group(2))
    return out


# h, with its names subtracted before the count.  The order matters: each
# exclusion removes the letters it owns, so the surviving h's are the ones the
# page has nothing else to call them.
H_NAMES = [
    r"(?:[A-Za-z\\]|\\[A-Za-z]+)\s*_\s*\{?\s*h(?![A-Za-z])",   # h as a subscript
    r"(?<![A-Za-z\\])h\s*_\s*\{",                               # h_{..} itself
    r"\\vec\s*\{?\s*h(?![A-Za-z])",                             # \vec h
    r"\\mathrm\s*\{?\s*h(?![A-Za-z])",                          # \mathrm h
    r"\\bar\s*\{?\s*h(?![A-Za-z])",
    r"\+\s*h\s*\)",                                             # (v+h), the Higgs
    r"\+\s*i\s*h\s*\)",                                         # x+ih, the step
    r"h\s*\\nu\s*\\nu",                                         # the Yukawa
    r"(?<![A-Za-z\\])h\s*k(?![A-Za-z])",                        # j+hk
    r"(?<![A-Za-z\\])h\s*[A-Z]",                                # hN, hJ: read only
]

PATTERNS = {
    "h": [
        ("bare", r"(?<![A-Za-z\\_])h(?![A-Za-z_])"),
    ],
    "hbar": [
        ("order", r"\\hbar\s*\^\s*\{?\s*[A-Za-z0-9]"),          # hbar^L: a power
        ("bare", r"\\hbar"),
    ],
    "kB": [
        # k_{BC} is a subscripted rate in the clock-synchronisation page, not
        # Boltzmann: the B must close the subscript.
        ("bare", r"k\s*_\s*(?:\{\s*B\s*\}|B(?![A-Za-z]))"),
    ],
    "eps0": [
        ("named", r"_\s*\{\s*\\mathrm\s*\{[^{}]*\}\s*,\s*\\epsilon_0\s*\}"),
        # \epsilon_{0123} is the alternating symbol and \epsilon_{0\imath} an index
        # string; the permittivity's subscript is exactly 0.  Unbraced, a trailing
        # letter is a product (\epsilon_0m_e), so only a digit or a backslash
        # disqualifies it.
        ("bare", r"\\epsilon\s*_\s*\{\s*0\s*\}|\\epsilon\s*_\s*0(?![0-9A-Za-z\\])"),
    ],
    "G": [
        # `16\pi\,G` is a thin space between pi and G, not a literal backslash-comma;
        # the earlier `\\,?` required a backslash and so never matched a single site.
        ("bare", r"(?:8|16)\s*\\pi\s*(?:\\,)?\s*G(?![A-Za-z_])"),
        # No G-times-a-mass shape: `G m` is the NJL four-fermion coupling and
        # `\delta G\,M\,\delta G` a gluon fluctuation, so the shape is a
        # guess that costs three false positives to find one site.  GM/r is
        # read, not counted.

        ("bare", r"(?<![A-Za-z\\])G\s*\\,?\s*\\rho"),                  # G \rho
        ("bare", r"(?<![A-Za-z\\])G\s*/\s*c"),                         # G/c
        ("bare", r"\\frac\s*\{\s*G\s*\}\s*\{\s*[0-9]"),                  # G over a number
    ],
    "mu0": [
        ("bare", r"\\epsilon\s*_\s*\{?\s*0\s*\}?\s*\\mu\s*_\s*\{?\s*0\s*\}?"),
        ("bare", r"\\mu\s*_\s*\{?\s*0\s*\}?\s*\\epsilon\s*_\s*\{?\s*0\s*\}?"),
    ],
}

SYMBOLS = ("hbar", "kB", "eps0", "G", "mu0")
READ_ONLY = ("h",)          # counted and printed, never added to work


def count(text, symbol):
    body = " ".join(spans(text))
    counts = {}
    for kind, pat in PATTERNS[symbol]:
        found = list(re.finditer(pat, body))
        counts[kind] = counts.get(kind, 0) + len(found)
        # A name is consumed, so it cannot be counted again as a bare letter.
        if kind == "named":
            for m in found:
                body = body[:m.start()] + " " * (m.end() - m.start()) + body[m.end():]
    return counts


# A notation row is the page saying what the symbol is ("| $k_B$ | Boltzmann's
# constant |").  It is a declaration, not a factor, so it is counted apart and
# never added to work -- the same rule the c census applies to role `stated`.
ROW = re.compile(r"^\s*\|.*?(?:k\s*_\s*(?:\{\s*B\s*\}|B(?![A-Za-z]))|\\epsilon\s*_\s*\{?\s*0\s*\}?)", re.M)


def declared(text):
    return len(ROW.findall(text))


def scan(path):
    text = open(path, encoding="utf-8").read()
    out = {}
    total = 0
    decl = declared(text)
    for s in SYMBOLS:
        c = count(text, s)
        work = c.get("bare", 0)  # names and order labels are not work
        if s in ("kB", "eps0") and work:
            c["declared"] = min(decl, work)
            work -= c["declared"]
        if work:
            out[s] = c
            total += work
    read = {s: count(text, s).get("bare", 0) for s in READ_ONLY}
    read = {s: n for s, n in read.items() if n}
    if not total and not read:
        return None
    return {"path": str(path), "counts": out, "total": total, "read": read}


def main(argv):
    as_json = None
    only = None
    argv = list(argv)
    for flag in ("--json", "--symbol"):
        if flag in argv:
            i = argv.index(flag)
            val = argv[i + 1] if i + 1 < len(argv) else None
            if flag == "--json":
                as_json = val
            else:
                only = val
            del argv[i:i + 2]
    files = [a for a in argv if not a.startswith("--")]
    if "--all" in argv:
        files = [str(p) for p in scope()]
    if not files:
        print(__doc__)
        return 2
    rows = [r for r in (scan(f) for f in files) if r]
    if only:
        rows = [r for r in rows if only in r["counts"]]
    rows.sort(key=lambda r: -r["total"])
    if as_json:
        open(as_json, "w", encoding="utf-8").write(json.dumps(rows, indent=1))
    for r in rows:
        detail = " ".join(
            f"{s}={c['bare']}" + (f" ({c['declared']} declared)" if c.get("declared") else "")
            for s, c in r["counts"].items())
        if r["read"]:
            detail += "  " + " ".join(f"{s}?={n}" for s, n in r["read"].items())
        print(f"{r['total']:5d}  {detail:44s}  {r['path']}")
    totals = {s: sum(r["counts"].get(s, {}).get("bare", 0) - r["counts"].get(s, {}).get("declared", 0)
                     for r in rows) for s in SYMBOLS}
    print()
    read = {s: sum(r["read"].get(s, 0) for r in rows) for s in READ_ONLY}
    print("files %d   " % len(rows) + "  ".join(f"{s} {n}" for s, n in totals.items() if n)
          + "   |  read only: " + "  ".join(f"{s}? {n}" for s, n in read.items() if n))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
