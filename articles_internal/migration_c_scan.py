#!/usr/bin/env python3
"""Census of the letter c inside math spans.

    python3 articles_internal/migration_c_scan.py FILE [FILE ...]
    python3 articles_internal/migration_c_scan.py --all [--json OUT] [--role R]
    python3 articles_internal/migration_c_scan.py --all --strict-medium

--strict-medium lists the pages whose role excuses the letter but which still
carry an unambiguous conversion shape (m c, c t', the divided speed): a medium
speed is a name, but m c on the same page is a factor to remove.  The role is a
page verdict, and this flag reads the sites under it.

Exit 0 always: this is a census, not a gate.  `migration_sweep.py` cannot see
this class at all, and the letter c is the one symbol the corpus spells five
different ways.  A hit here is a question about which letter is meant, and the
question is answered by the page's own conventions, not by a substitution.

Roles, decided from the page, not from the character:

  medium  the page declares a speed of its own: c = 1/sqrt(eps mu) with
          c_0 = 1, "the speed of light in the medium", a solid's c_t and c_l,
          a plasma's.  The letter is a ratio already: keep, the page is
          migrated.  A _simplified mirror inherits its twin's declaration.
  ghost   Faddeev-Popov: c is an anticommuting field.  Keep or rename; never
          delete.
  field   the "above m c" family: c is the amplitude of a potential, V(c).
  record  an audit: a dated record of what a page said.  Never edited.
  name    the page defines c as a cosine, c = cos(theta/2): every bare c is
          that name.  The cosines c_a, c_b, the coefficients c_F, c_d, c_s,
          the colour number N_c and the structure constant c_{{ij}} are
          counted as names inside any role, in the `named` column.
  stated  a notation table gives c a meaning ("| $c$ | the weighted mean of
          ln k |").  Half an answer: read the row against the shapes.  The
          prose form ("one factor c is the whole of the difference") is not a
          definition and is deliberately not matched.
  open    nothing on the page says what c is, so c is the speed of light and
          c = 1.  This is the queue, and a hit is still a question: 2 870 of
          the 4 595 letters in these pages turn out to be names.

A page can no longer be taken out of the queue by a comment.  The
`<!-- migration: name -->` route is retired: it was invisible to the reader,
invisible to the units gate, and it let a page keep the letter while claiming
a verdict.  A name that matters is now named where the letter is used.

Shapes inside the open role, which is the work:

  c2      c^2, with or without braces: a mass shell, an energy squared
  ct      c t', t' = c t: the time coordinate carrying the speed
  quo     /c and \frac{.}{c}: a momentum or an energy over the speed
  mc      m c and m c^2: the threshold energy written as mass times speed
  bare    c alone, in a product or in prose
  named   c as a name, by subscript; not work, and subtracted from `work`

The report prints `letter`, `named` and `work` per role: the corpus count of
"c sites" was never a count of the work, and the difference is the point.

What it cannot do.  A macro remnant can still print a bare c, so the census
prints a question, never a verdict.  And it cannot know that a page has
defined a speed without announcing it: role `open` is a page to read, not a
page to edit.
"""
import json
import pathlib
import re
import sys

from migration_sweep import scope, scope_digest

MATH = re.compile(r"\$\$(.+?)\$\$|\$([^$]+)\$", re.S)

# A declaration of the medium's speed, in the forms the corpus writes it.  The
# vacuum anchor is c_0 = 1 and c = c_0 in vacuum; a page that says so has its c
# as the ratio c/c_0 and needs no edit.
MEDIUM = re.compile(
    r"sound speed|speed of sound"
    r"|(?:\\frac\{\s*1\s*\}|1)\s*\{?\s*/?\s*\}?\s*\\sqrt\{\s*\\epsilon\s*\\mu\s*\}"
    r"|speed of light in the medium"
    r"|the (?:local )?speed of light is local|local speed of light"
    r"|in the medium"
    r"|c\s*=\s*c_0"
    # c^2 = T/rho: a page that defines a wave speed of its own by its ratio
    r"|c\s*\^\s*2\s*=\s*[A-Za-z\\][^,;$\n]{0,20}/\s*[A-Za-z\\]"
    # the page says in prose that its letter is not the vacuum constant
    r"|medium-?dependent\s+\$?c\b|variable-\$?c\b|\$c\$\s+(?:is|are)\s+(?:a\s+)?variable"
    r"|where\s+\$c\$\s+varies|\$c\$\s+varies|local\s+\$c\$"
)
# A notation table that gives c a meaning answers half the question, and only
# half: the row is read against the shapes. The prose form ("one factor c is the
# whole of the difference") is not a definition and is deliberately not matched.
DEF_ROW = re.compile(r"^\|\s*\$?c\$?\s*\|\s*([^|]{2,140})\|", re.M)
# A documented marker is the only form of exemption the corpus allows, and a
# marker that says "pending" is a promise, not an exemption: it stays in the queue.
TOLMAN = re.compile(r"T\s*\(\s*x\s*\)\s*\\?,?\s*c\s*\(\s*x\s*\)")
MARKER = re.compile(r"<!--\s*migration:[^>]*-->", re.S)


LIGHT = re.compile(r"speed of light|light speed|velocity of light|limiting speed", re.I)


GHOST = re.compile(r"Faddeev|ghost|Grassmann|BRST|antighost")
# A page that defines c as the cosine of a half angle, c = cos(theta/2), spends
# every bare c as that name: the page reads as a rotation, not a speed.
# A page that gives the letter a number of its own, other than one, has defined
# a coefficient or a medium's ratio: c = 0.31 is a number the page needs, and the
# vacuum constant is the one value that is not a definition.
NUMERIC_NAME = re.compile(r"(?<![A-Za-z\\_/])c\s*=\s*(?!1(?![\d.]))[-+]?(?:\d+\.\d+|\.\d+|\d+)")

COSINE = re.compile(r"(?<![A-Za-z\\])c\s*=\s*\\cos")
# Pages where the letter c is another object entirely: the checked component of a
# biquaternion, the total Chern class of a manifold, the spin-c structure, the
# central charge of a conformal field theory, a c-number.  The page says so; the
# census must not queue it as the speed.
NAME_PAGE = re.compile(
    r"\\check\s*c"
    r"|\\operatorname\{rank\}\s*c\s*\("
    r"|(?<![A-Za-z\\])c\s*\(\s*M\s*\)"
    r"|\\det\s*c\s*[\^_(]"
    r"|\\mathrm\{Spin\}\^c"
    r"|central charge"
    r"|\$c\$[- ]numbers?"
)
# A page may define c as something that is neither a cosine nor the speed, and
# say so in one equation: c = u_b . u_r (a cosine without the word), c = 0.8+0.3i
# (a complex parameter of an exponential).  Both are names.  c = 1 and c = c_0
# are excluded because those are the statement that the speed *is* one.
DEF_NAME = re.compile(
    r"(?<![A-Za-z\\])c\s*=\s*(?:\\vec|\\[dt]?frac|[-+]?\d*\.?\d+\s*[-+]\s*\d*\.?\d*\s*i|[A-Z][A-Za-z]?)"
)
# c^{2}=c and c in {0,1}: the idempotent projector of the informational pages.
# The power shape reads it as a mass shell, and no other rule can tell.
PROJECTOR = re.compile(r"(?<![A-Za-z\\])c\s*\^\s*\{?\s*2\s*\}?\s*=\s*c(?![A-Za-z])"
                       r"|(?<![A-Za-z\\])c\s*\\in\s*\\\{\s*0\s*,\s*1\s*\\\}")
# A quaternion coefficient: a+bi+cj+dk names the third basis coefficient c.
QUAT = re.compile(r"(?<![A-Za-z\\])c\s*[jk](?![A-Za-z])")
# The "above m c" family spends c as a scalar amplitude of a potential, and the
# threshold itself as m c: both are one symbol doing two jobs in one family.
FIELD_FILE = re.compile(r"above-m-c|above-\$m-?c\$")

SHAPES = (
    ("c2", re.compile(r"(?<![A-Za-z\\^])c\s*\^\s*\{?\s*[2-5]\s*\}?")),
    ("ct", re.compile(r"(?<![A-Za-z\\^])c\s*\\?,?\s*t'|t'\s*=\s*c(?![A-Za-z_])")),
    ("quo", re.compile(r"/\s*c(?![A-Za-z_])|\{\s*c\s*\}(?=\s*\})")),
    ("mc", re.compile(r"(?<![A-Za-z])m\s*c(?![A-Za-z_])")),
    ("bare", re.compile(r"(?<![A-Za-z\\^_])c(?![A-Za-z_0-9^])")),
)
# Macros whose c is not the letter, and the label slots that carry one: \psi^{c}
# is a charge conjugation, \psi_{\Phi} a sector subscript.  A superscript or
# subscript is stripped when it holds a letter; a purely numeric one is kept, so
# that c^{2} is still a square.
NOISE = re.compile(
    # \mathrm c is a named object (the critical field, the transpose), not the
    # letter: the unbraced form is written five thousand times in the corpus.
    r"\\mathrm\s*\{[^}]*\}|\\mathrm\s+[A-Za-z]|\\text\s*\{[^}]*\}|\\text\s+[A-Za-z]"
    r"|\\det\s*c(?![A-Za-z])|\\mathbf\s*c(?![A-Za-z])|c_\{\s*\d\d\s*\}"
    r"|\\\(\s*[a-z](?:\s*,\s*[a-z])+\s*\\\)"
    r"|\\operatorname\{[^}]*\}|\\[A-Za-z]+"
    r"|[\^_]\{(?![0-9]+\s*\})(?:[^{}]|\{[^{}]*\})*\}"
)
NUMBER = re.compile(r"\{(\d+)\}")
# A c that is a name, not a speed: a letter or brace-group subscript (c_b, c_F,
# c_{{\imath}{\jmath}}) or a letter carrying c as its subscript (N_c, \psi_c).
# c_0 is not a name: it is the vacuum anchor and reads 1.
NAME = re.compile(r"(?<![A-Za-z\\])c_\s*(?:\{(?:[^{}]|\{[^{}]*\})*\}|[A-Za-z](?![A-Za-z]))")
SUB_C = re.compile(r"[A-Za-z\\]_\s*\{?\s*c(?![A-Za-z])")
# b<c compares two indices and a<b<c is a chain of them; the letter is an index
# there.  A velocity on the left (v<c, r<c) is the speed and stays work.
INDEX_CMP = re.compile(r"(?<![A-Za-z\\])[a-hj-l]\s*(?:<|>|\\lt|\\gt|\\le|\\ge)\s*c(?![A-Za-z])")


def spans(text):
    for m in MATH.finditer(text):
        yield m.group(1) or m.group(2)


# A span that is a list of index letters -- (a,b,c), (b,c), u,d,c,s,t,b -- spends
# c as one index among several.  It is a name, and dropping the whole span keeps
# the count honest: the letter is not the speed in any reading of the page.
INDEX_LIST = re.compile(
    r'^\s*[\(\[]?\s*[a-z](?:\s*,\s*[a-z])+\s*[\)\]]?\s*$'
    # \{a,b,c\} and the equality of two such sets: the letter is one index of
    # a set, and the set is a name, not a formula.
    r'|^\s*\\\{[a-z](?:\s*,\s*[a-z])+\\\}(?:\s*=\s*\\\{[a-z](?:\s*,\s*[a-z])+\\\})?\s*$'
)


def body_of(text):
    # A marker records a verdict *about* the letter and names it in its own
    # sentence; counting the marker as a site made a documented page look worse
    # the more carefully it was documented.
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    # The spans are joined with "$" so that two neighbouring displays cannot
    # spell an expression that neither of them contains: "\nu_m=m" next to a
    # display starting "$c$" read as $\nu_m = m c$.
    raw = "$ ".join(s for s in spans(text) if not INDEX_LIST.match(s))
    return INDEX_CMP.sub(" ", NUMBER.sub(
        r"\1", NOISE.sub(" ", SUB_C.sub(" ", NAME.sub(" ", raw)))))


def named_of(text):
    raw = "$ ".join(spans(re.sub(r"```.*?```", " ", re.sub(r"<!--.*?-->", " ", text, flags=re.S))))
    return len(NAME.findall(raw)) + len(SUB_C.findall(raw))


def twin_text(path):
    """A simplified mirror inherits the declarations of the page it simplifies."""
    p = str(path)
    if not p.endswith("_simplified.md"):
        return ""
    twin = p.replace("articles_physics_simplified", "articles_physics").replace("_simplified.md", ".md")
    try:
        return open(twin, encoding="utf-8").read()
    except OSError:
        return ""


def scan(path):
    text = open(path, encoding="utf-8").read()
    body = body_of(text)
    counts = {k: len(p.findall(body)) for k, p in SHAPES}
    counts["named"] = named_of(text)
    total = sum(counts.values())
    if not total:
        return None
    ev_def = ""
    if "audits" in pathlib.PurePath(str(path)).parts:
        # An audit is a record of what a page said on a date.  Its letter is
        # evidence, not a claim: migrate the article, never the audit.
        role = "record"
        ev_def = "audit record"
    elif FIELD_FILE.search(str(path)):
        role = "field"
    elif GHOST.search(text) and re.search(r"\\bar\s*\{?\s*c", text):
        role = "ghost"
    elif (mk := MARKER.search(text)) and "pending" not in mk.group(0) \
            and "migration: name" not in mk.group(0):
        # The `migration: name` route is retired: a letter whose role only a
        # hidden comment knows is a question the page has to answer in its own
        # text.  The page now reads as `open`, and the naming, if it is real,
        # is visible where the letter is used.
        role = "exempt"
        ev_def = re.sub(r"^<!--\s*migration:\s*", "", mk.group(0)).strip()[:48]
    elif TOLMAN.search(text) or MEDIUM.search(text) or MEDIUM.search(twin_text(path)):
        role = "medium"
    elif (COSINE.search(text) or DEF_NAME.search(text) or QUAT.search(text)
          or NAME_PAGE.search(text) or NUMERIC_NAME.search(text) or PROJECTOR.search(text)):
        role = "name"
    else:
        role = "open"
    # A page the shapes see and the names account for every time is not a page
    # to read: the letter is an index on it (c_{ab}, c_{\imath\jmath}), and the
    # queue is only the residue after the names are subtracted.
    if role == "open" and total == counts["named"]:
        role = "name"
        ev_def = "every letter is a name"
    if role == "open":
        m = DEF_ROW.search(text)
        if m and not LIGHT.search(m.group(1)) and len(re.findall(r"[A-Za-z]{3,}", m.group(1))) >= 2:
            role = "stated"
            ev_def = m.group(1).strip()
    ev = ""
    if role == "medium":
        hit = TOLMAN.search(text) or MEDIUM.search(text) or MEDIUM.search(twin_text(path))
        ev = hit.group(0)[:48]
    elif role == "ghost":
        ev = GHOST.search(text).group(0)
    elif role == "name":
        hit = (COSINE.search(text) or DEF_NAME.search(text) or QUAT.search(text)
               or NAME_PAGE.search(text))
        ev = hit.group(0)[:48] if hit else ev_def
    elif role in ("stated", "exempt"):
        ev = ev_def[:48]
    return {"path": str(path), "role": role, "counts": counts, "total": total, "evidence": ev}


def main(argv):
    as_json = None
    role = None
    argv = list(argv)
    for flag in ("--json", "--role"):
        if flag in argv:
            i = argv.index(flag)
            val = argv[i + 1] if i + 1 < len(argv) else None
            if flag == "--json":
                as_json = val
            else:
                role = val
            del argv[i:i + 2]
    files = [a for a in argv if not a.startswith("--")]
    strict_medium = "--strict-medium" in argv
    argv = [a for a in argv if a != "--strict-medium"]
    if "--all" in argv:
        files = [str(p) for p in scope()]
    if not files:
        print(__doc__)
        return 2
    rows = [r for r in (scan(f) for f in files) if r]
    n_tree, digest = scope_digest() if "--all" in argv else (len(rows), "subset")
    print(f"# tree {n_tree} pages sha256={digest}  (a count is only comparable to one with the same digest)")
    rows.sort(key=lambda r: -r["total"])
    if strict_medium:
        # The hard shapes are conversions by construction: a mass times the
        # speed, a coordinate scaled by it, a speed divided out.  A page whose
        # role excuses its bare letters can still carry these, and the queue
        # must see them or the page leaves the queue half-migrated.
        rows = [r for r in rows if r["role"] != "record"
                and r["counts"]["mc"] + r["counts"]["ct"]]
        rows.sort(key=lambda r: -(r["counts"]["mc"] + r["counts"]["ct"]))
    if role:
        rows = [r for r in rows if r["role"] == role]
    for r in rows:
        c = r["counts"]
        print(f"{r['total']:5d}  {r['role']:6s}  c2={c['c2']:4d} ct={c['ct']:3d} "
              f"quo={c['quo']:4d} mc={c['mc']:3d} named={c['named']:3d} "
              f"bare={c['bare']:4d}  {r['path']}"
              + (f"  hard={c['mc'] + c['ct']}" if strict_medium else "")
              + (f"   [{r['evidence']}]" if r["evidence"] else ""))
    print()
    for want in ("open", "stated", "exempt", "medium", "ghost", "field", "name", "record"):
        sel = [r for r in rows if r["role"] == want]
        if not sel:
            continue
        named = sum(r["counts"]["named"] for r in sel)
        tot = sum(r["total"] for r in sel)
        print(f"{want:6s} files {len(sel):4d}  letter {tot:5d}  named {named:4d}  "
              f"work {tot - named:5d}  c2 {sum(r['counts']['c2'] for r in sel):4d}  "
              f"quo {sum(r['counts']['quo'] for r in sel):4d}")
    if as_json:
        json.dump(rows, open(as_json, "w"), indent=1)
        print(f"written {as_json}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
