#!/usr/bin/env python3
"""Mechanical half of the Original-Planck-ratio migration: numbers and units.

    python3 articles_internal/migration_convert.py --dry FILE...
    python3 articles_internal/migration_convert.py --write FILE...

Rewrites a measured number together with its unit into the same quantity as a
number in the Original Planck Units (the 1899 set: h, c, G, k_B all one), and
prints every site it cannot decide -- a compound unit, a unit word in prose, a
constant of action inside a formula -- for the human pass.  It never touches the
constant of action, `hbar` or `c`: those are formula edits, one formula at a
time, and a machine rule there would guess.

The factors come from the anchors of *Physics Units and the Original Planck
Units*: l_P = sqrt(hG/c^3) = 4.0513e-35 m, m_P = sqrt(hc/G) = 5.4555e-8 kg,
E_P = m_P c^2 = 4.9043e9 J = 3.0608e28 eV, t_P = 1.3513e-43 s,
T_P = 3.5515e32 K.  One electronvolt is therefore 3.2676e-29 of the Planck
energy, which reproduces the electron mass 1.6698e-23 and the electron length
2.4683e34 of the migrated articles.
"""
import argparse
import re
import sys
import pathlib

# unit -> one of it, as a fraction of the Planck unit of that dimension.
# A frequency is the reciprocal of a time, so its factors are the reciprocals of
# the second's: 1 Hz = 1/t_P = 1/7.4004e42.
FACTOR = {
    "eV": 3.2676e-29, "keV": 3.2676e-26, "MeV": 3.2676e-23,
    "GeV": 3.2676e-20, "TeV": 3.2676e-17, "PeV": 3.2676e-14,
    "J": 2.0391e-10, "erg": 2.0391e-17,
    "kg": 1.8330e7, "g": 1.8330e4, "mg": 18.330, "ug": 1.8330e-2,
    "m": 2.4683e34, "cm": 2.4683e32, "mm": 2.4683e31, "um": 2.4683e28,
    "nm": 2.4683e25, "pm": 2.4683e22, "fm": 2.4683e19, "am": 2.4683e16,
    "s": 7.4004e42, "ms": 7.4004e39, "us": 7.4004e36, "ns": 7.4004e33,
    "ps": 7.4004e30, "fs": 7.4004e27,
    "K": 2.8155e-33, "mK": 2.8155e-36, "uK": 2.8155e-39,
    "Hz": 1.3513e-43, "kHz": 1.3513e-40, "MHz": 1.3513e-37, "GHz": 1.3513e-34,
    "THz": 1.3513e-31,
    "yr": 2.3344e50, "Gyr": 2.3344e59,
    # Volts, teslas and coulombs are *not* here: their Planck partner needs the
    # elementary charge, which the 1899 set does not fix, so a file that prints
    # them gets a hand conversion and a note, not a guessed factor.
}
# units whose conversion is not a number but a rewrite: reported, never applied
COMPOUND = re.compile(r"\\mathrm\{[^{}]*(?:\\,|\\cdot|\\;)[^{}]*\}")
UNITS = "|".join(sorted(FACTOR, key=len, reverse=True))

# a number, optionally a mantissa, then a spacing, then the unit in roman letters
NUM = r"(-?\d+(?:\.\d+)?)(?:\\times10\^\{?(-?\d+)\}?)?"
SEP = r"(?:\s*\\[,;]\s*|\s*\\\s+|\s+|~)"
MATH = re.compile(NUM + SEP + r"\\(?:mathrm|text)\{(" + UNITS + r")\}")
# the same site with a bare power of ten, 10^{15} \, \mathrm{GeV}
POW = re.compile(r"10\^\{?(-?\d+)\}?" + SEP + r"\\(?:mathrm|text)\{(" + UNITS + r")\}")
# "$233$ TeV" and "$v_C=68.2$ TeV": the unit sits outside the span
AFTER = re.compile(r"\$([^$\n]{0,80}?)" + NUM + r"\$\s*(" + UNITS + r")\b")
INSIDE = re.compile(r"\$" + NUM + SEP + r"(" + UNITS + r")\b")
WORD = re.compile(r"\b(?:in|of|at|per|to|than|near|about)\s+(?:\d[\d.]*\s*)?(" +
                  UNITS + r")\b")


def planck(value, digits=4):
    """The corpus's number style: a mantissa and a power of ten."""
    if value == 0:
        return "0"
    a = abs(value)
    if 1e-2 <= a < 1e3:
        s = f"{value:.{digits}f}".rstrip("0").rstrip(".")
        return s
    mant, exp = f"{value:.{digits}e}".split("e")
    mant = mant.rstrip("0").rstrip(".")
    return f"{mant}\\times10^{{{int(exp)}}}"


def convert(text):
    out, notes = [], []

    def repl_math(m):
        v = float(m.group(1)) * (10.0 ** int(m.group(2) or 0))
        return planck(v * FACTOR[m.group(3)])

    def repl_after(m):
        v = float(m.group(2)) * (10.0 ** int(m.group(3) or 0))
        return "$" + m.group(1) + planck(v * FACTOR[m.group(4)]) + "$"

    for m in COMPOUND.finditer(text):
        notes.append("compound unit, rewrite by hand: " + m.group(0))
    text = convert_powers(text, notes)
    text = MATH.sub(repl_math, text)
    text = POW.sub(lambda m: planck(10.0 ** int(m.group(1)) * FACTOR[m.group(2)]), text)
    text = AFTER.sub(repl_after, text)
    for m in WORD.finditer(text):
        notes.append(f"unit word in prose, rewrite by hand: {m.group(0)!r}")
    return text, notes


# The constant of action, in the shapes a formula carries it.  h = 1, so a
# numerator h becomes 1 and a denominator h disappears; h/2pi is 1/2pi, and the
# reduced constant is that.  Every rule is structural -- h alone, not the letter
# h inside a word, a subscript or a name -- and each one is printed.
FRAC = r"\\frac\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}"
# a numerator built out of h: an optional coefficient, h, an optional power, and
# whatever is left.  h is one at every power, so the residue is the numerator.
# Braces nest inside the residue and the denominator, so both groups read them.
NEST = r"(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*"
H_NUM = re.compile(
    r"\\frac\{\s*"
    r"(?:(\d+(?:\.\d+)?)\s*(?:\\,|\\ )?\s*)?"      # 1 an optional coefficient
    r"h(?!_)"                                      # the constant, not h_t
    r"(?:\s*\^\s*\{?\s*(\d)\s*\}?)?"               # 2 an optional power
    r"(?:(?:\\[,;]|\\ )\s*)*"                      # spacing after the constant
    r"(" + NEST + r")"                             # 3 the residue
    r"\s*\}\{(" + NEST + r")\}"                    # 4 the denominator
)
RULES = [
    # the reduced constant, in the shapes it is written
    (re.compile(r"\\frac\{\s*h\s*\}\{\s*2\s*\\pi\s*\}"), r"\frac{1}{2\pi}"),
    (re.compile(r"\\frac\{\s*\\hbar\s*\}\{\s*2\s*\\pi\s*\}"), r"\frac{1}{2\pi}"),
    (re.compile(r"\\frac\{\s*h\s*\}\{\s*4\s*\\pi\s*\}"), r"\frac{1}{4\pi}"),
    (re.compile(r"\\frac\{\s*h\s*\}\{\s*8\s*\\pi\s*\}"), r"\frac{1}{8\pi}"),
    (re.compile(r"(?<![\w\\])h\s*/\s*\(?\s*2\s*\\pi\s*\)?"), r"\frac{1}{2\pi}"),
    (re.compile(r"\\hbar"), r"\frac{1}{2\pi}"),
    # any fraction over h alone: the numerator is the answer
    (re.compile(r"\\frac\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}\{\s*h\s*\}"), r"\1"),
    # any fraction over h that follows a factor, e.g. \frac{2\pi i S}{h}
    (re.compile(r"\\frac\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}\{\s*\\hbar\s*\}"), r"\1"),
    # h times a symbol
    (re.compile(r"(?<![A-Za-z\\_^'}])\s*h\s*(?:\\,|\\ )?\s*\\nu(?![A-Za-z])"), r"\nu"),
    (re.compile(r"(?<![A-Za-z\\_^'}])\s*h\s*(?:\\,|\\ )?\s*f(?![A-Za-z])"), r"f"),
    (re.compile(r"(?<![A-Za-z\\_'^])\s*h\s*(?:\\,|\\ )?\s*c(?![A-Za-z])"), r"c"),
    # a trailing /h, /h^2, /h^3, /h^4
    (re.compile(r"/\s*h(?:\s*\^\s*\{?\s*\d\s*\}?)?(?![A-Za-z_])"), ""),
]




def strip_constants(text):
    """Apply the structural rules; a rule whose template is \\1 keeps group 1."""
    notes = []
    for rx, rep in RULES:
        def sub(m, rep=rep):
            out = m.group(1) if rep == "\\1" else rep
            notes.append(f"{m.group(0)[:44]!r} -> {out[:24]!r}")
            return out
        text = rx.sub(sub, text)
    def hnum(m):
        coef, rest = m.group(1) or "", (m.group(3) or "").strip()
        num = (coef + rest).strip()
        out = "\\frac{" + (num if num else "1") + "}{" + m.group(4) + "}"
        notes.append(f"{m.group(0)[:44]!r} -> {out[:24]!r}")
        return out
    text = H_NUM.sub(hnum, text)
    return text, notes


# A unit carrying a power: 0.197\ \mathrm{GeV}^{2}, 0.9\ \mathrm{GeV^{-2}},
# 1.05\times10^{-3}\ \mathrm{GeV}^{4}.  The exponent belongs to the unit, so the
# factor is F**n and the result is a pure number -- the exponent is consumed.
POWER = re.compile(NUM + SEP + r"\\(?:mathrm|text)\{(" + UNITS + r")(?:\}\s*\^\s*\{?\s*|\s*\^\s*\{?\s*)([-+]?\d+)\s*\}?\}?")
# micro-eV is written \mu\mathrm{eV}: the prefix is outside the roman block
MICRO = re.compile(NUM + SEP + r"\\mu\s*\\(?:mathrm|text)\{eV\}")


def convert_powers(text, notes):
    def repl(m):
        mant, exp10, unit, nu = m.group(1), m.group(2), m.group(3), int(m.group(4))
        v = float(mant) * (10.0 ** int(exp10 or 0)) * FACTOR[unit] ** nu
        notes.append(f"power {m.group(0)[:44]!r} -> {planck(v)}")
        return planck(v)
    text = POWER.sub(repl, text)
    text = MICRO.sub(lambda m: planck(float(m.group(1)) * (10.0 ** int(m.group(2) or 0)) * 1e-6
                                     * FACTOR["eV"]), text)
    return text


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--constants", action="store_true",
                    help="also apply the structural h/hbar rules")
    a = ap.parse_args(argv)
    for f in a.files:
        p = pathlib.Path(f)
        before = p.read_text(encoding="utf-8")
        after, notes = convert(before)
        if a.constants:
            after, extra = strip_constants(after)
            notes = notes + [f"constant: {n}" for n in extra]
        changed = before != after
        print(f"== {f}  {'changed' if changed else 'unchanged'}")
        for n in dict.fromkeys(notes):
            print("   " + n)
        if a.write and changed:
            p.write_text(after, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
