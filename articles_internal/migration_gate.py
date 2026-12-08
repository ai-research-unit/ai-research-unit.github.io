#!/usr/bin/env python3
"""Gate for the Original-Planck-ratio migration.  One file per run.

    python3 articles_internal/migration_gate.py articles_physics/<slug>.md

Exit 0 = every check passed, exit 1 = at least one hard failure.
Every hit is printed with its line number: a hit is a question, not a verdict.
"""
import re
import sys
import pathlib

UNITS = ("kg g mg ug t km cm mm nm pm fm m s ms ns us ps fs min h yr kyr Myr Gyr "
         "pc kpc Mpc Gpc ly AU K J eV keV MeV GeV TeV Hz kHz MHz GHz mol C V W N "
         "Pa Wb dyn rad sr atm barn nb pb fb mb").split()

# A radian is an arc over a radius: a ratio of two lengths, so it labels a pure
# number rather than a physics unit, and the corpus keeps it.  Not a unit here.
DIMENSIONLESS = {"rad", "mrad", "urad", "sr"}
UNITS = [u for u in UNITS if u not in DIMENSIONLESS]

TOKEN = re.compile(r"(?<![_^{])\\mathrm\{(" + "|".join(UNITS) + r")\}")
# An operator named in a roman letter is not a unit: `\\mathrm{J}_{0}` and `\\mathrm{J}(T)`
# are the involution, while `\mathrm{J}` after a number is the joule.  Measured: eight files in
# the corpus carry the subscripted form, and every unsubscripted `\mathrm{J}` is a joule.
SCRIPT_J = re.compile(r"\\mathrm\{J\}(?=[_(])")
# The same rule for the V: a roman V that no number precedes is the pure-vector
# part of an element (_{\\mathrm{V}}) or the quaternion's V symbol, not the volt.
# A volt always follows a number or a display, and BARE owns that shape.
SCRIPT_V = re.compile(r"(?<![0-9\ue000])\\mathrm\{V\}")
PLACEHOLDER = "\ue000"
BARE = re.compile(r"(?:" + PLACEHOLDER + r"|[0-9])\s*(" + "|".join(UNITS) + r")\b")
# A section label is not a number and a unit: `§5C` is five-C-the-section, and
# `#4` is item four.  The labels are masked before BARE runs, so a note that
# cites §5C is not read as five coulombs.
SECTION = re.compile(r"[§#]\s*[0-9]+(?:\.[0-9]+)*[A-Za-z]?")
# A line that quotes a banned shape on purpose (a before/after table, a cited
# gate hit) carries the marker; the shape is the subject of the sentence.
QUOTE = re.compile(r"<!--\s*migration:\s*quote\b")
SCALE = re.compile(r"\b(l|t|m|E|T|q|p|A|F|B|H)_[P]\b")
QUOTIENT = re.compile(r"[A-Za-z0-9}\]]\s*/\s*\(?\s*(l|t|m|E|T|q|p|A|F|B|H)_\{?P\}?")
# The same exemption the sweep honours: a page whose subject is the dimensional
# bookkeeping carries the marker and its hits are questions, not failures.
EXEMPT = re.compile(r"<!--\s*migration:\s*dimensional audit\b")
MANTISSA = re.compile(r"\d(?:\.\d+)?\s*\\times\s*10\^")
SUSPECT = [
    # One symbol squared, not a product: `/(m\gamma^{2})` is a quotient by gamma
    # squared with an m in front, and no factor of c was lost from it.  A bracket
    # before the slash is a quotient ring, \mathbb{C}[\epsilon]/(\epsilon^{2}).
    (re.compile(r"(?<![\]])\/(\s*)\(\s*(?:[A-Za-z]|\\[A-Za-z]+)\^\{?2\}?\s*\)"), "a quotient by a square: did the base lose a factor?"),
    (re.compile(r"\\hbar"), "\\hbar is banned: the corpus writes h"),
    (re.compile(r"\\frac\{\s*h\s*\}\{\s*\d*\s*\\pi"), "the action constant written as h: h=1, so the h goes and the pi stays"),
    (re.compile(r"(?<![A-Za-z\\])h\s*/\s*\(?2\\pi"), "h/2pi: the reduced constant is not written"),
    # A letter glued to \pi with no space and no macro is a lost multiplication,
    # 2\pix.  The corpus writes both 2\pi i and 2\pi\nu, so a space or a
    # backslash after \pi is the idiom, not a defect.
    (re.compile(r"\\pi(?=[a-zA-Z])"), "a letter glued to \\pi: check the multiplication"),
    (re.compile(r"\^\{\}\^|\^\^"), "double superscript"),
    (re.compile(r"\\frac\{(?:[^{}]|\{[^{}]*\})*\}\{\s*\}"), "empty denominator"),
    (re.compile(r"\\frac\{\s*\}\{(?:[^{}]|\{[^{}]*\})*\}"), "empty numerator"),
]


def blocks(text):
    """Yield (start_line, kind, body) for $$…$$ and $…$ spans."""
    out = []
    for m in re.finditer(r"\$\$([\s\S]+?)\$\$", text):
        out.append((text[: m.start()].count("\n") + 1, "display", m.group(1)))
    rest = re.sub(r"\$\$[\s\S]+?\$\$", lambda m: "\n" * m.group(0).count("\n"), text)
    for m in re.finditer(r"\$([^$\n]+?)\$", rest):
        out.append((rest[: m.start()].count("\n") + 1, "inline", m.group(1)))
    return out


def main(path):
    p = pathlib.Path(path)
    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    fail = []

    print(f"== {p}")

    # 1. unit tokens
    hits = [(i + 1, l) for i, l in enumerate(lines)
            if TOKEN.search(SCRIPT_V.sub(lambda m: "#" * len(m.group(0)),
                                         SCRIPT_J.sub(lambda m: "#" * len(m.group(0)), l)))]
    print(f"[1] unit tokens: {len(hits)}")
    for i, l in hits:
        print(f"    {i}: {l.strip()[:150]}")
    fail += [(i, "unit token") for i, _ in hits]

    # 2. bare unit after a number or after a display, outside math
    prose = re.sub(r"\$\$[\s\S]+?\$\$",
                   lambda m: "\n" * m.group(0).count("\n") + PLACEHOLDER, text)
    prose = re.sub(r"\$[^$\n]+?\$", PLACEHOLDER, prose)
    prose = SECTION.sub(" section ", prose)
    hits = []
    for i, l in enumerate(prose.splitlines()):
        if BARE.search(l) and not QUOTE.search(lines[i]):
            hits.append((i + 1, lines[i]))
    print(f"[2] bare unit after a number or display: {len(hits)}")
    for i, l in hits:
        print(f"    {i}: {l.strip()[:150]}")
    fail += [(i, "bare unit") for i, _ in hits]

    # 3. printed Planck scale in a display only
    hits = []
    for ln, kind, body in blocks(text):
        if kind != "display":
            continue
        for m in SCALE.finditer(body):
            hits.append((ln, body.strip()[:120]))
    print(f"[3] Planck scale inside a display: {len(hits)}")
    for i, b in hits:
        print(f"    {i}: {b}")
    fail += [(i, "printed scale") for i, _ in hits]

    # 4. a quotient over a Planck unit: the denominator the units already divided by
    hits = [(i + 1, l) for i, l in enumerate(lines) if QUOTIENT.search(l)]
    print(f"[4] quotient over a Planck unit: {len(hits)}")
    for i, l in hits:
        print(f"    {i}: {l.strip()[:150]}")
    fail += [(i, "printed denominator") for i, _ in hits]

    # 5. mixed display: a unit token and a mantissa in the same display
    hits = []
    for ln, kind, body in blocks(text):
        if kind != "display":
            continue
        if TOKEN.search(body) and MANTISSA.search(body):
            hits.append((ln, body.strip()[:120]))
    print(f"[5] display carrying both a unit and a number: {len(hits)}")
    for i, b in hits:
        print(f"    {i}: {b}")
    fail += [(i, "mixed display") for i, _ in hits]

    # 6. algebra suspects
    for rx, why in SUSPECT:
        hits = [(i + 1, l) for i, l in enumerate(lines)
                if rx.search(l) and not QUOTE.search(l)]
        if hits:
            print(f"[6] {why}: {len(hits)}")
            for i, l in hits:
                print(f"    {i}: {l.strip()[:150]}")
            fail += [(i, why) for i, _ in hits]

    # 7. relative links to .html must exist beside the .md
    bad = []
    for i, l in enumerate(lines):
        for m in re.finditer(r"\]\(([^)#:]+?\.html)", l):
            target = p.parent / m.group(1).replace("%20", " ")
            if not target.with_suffix(".md").exists():
                bad.append((i + 1, m.group(1)))
    print(f"[7] relative links with no .md beside them: {len(bad)}")
    for i, t in bad:
        print(f"    {i}: {t}")
    fail += [(i, "dead link") for i, _ in bad]

    # 8. the convention sentence: informational, never fatal.  Only the reading
    #    says whether the article should carry it.
    has = "Original Planck Units" in text
    print(f"[8] convention sentence: {'present' if has else 'absent'} (not a failure)")

    exempt = bool(EXEMPT.search(text))
    if exempt:
        print("\nEXEMPT (dimensional audit; the hits above are questions)")
    print(f"\nRESULT {'PASS' if not fail or exempt else 'FAIL'}  ({len(fail)} hard hits)")
    return 0 if (not fail or exempt) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
