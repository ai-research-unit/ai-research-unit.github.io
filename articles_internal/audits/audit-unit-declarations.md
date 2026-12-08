# __Audit: Unit Declarations, and the Tool That Finds Them__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **A tool and its audit, frozen here as one document.** The listing of §11 is the whole program, verbatim, and the runnable copy sits at `_reserve/py/detect-unit-declarations.py` (the docstring's older path, `_reserve/detect-unit-declarations`, was never created). The self-test prints `21 / 21 cases`, and that is the check that accepts the copy.

*What the file is for.* It finds the chains of physical constants set to one — `$\hbar=1$`, `$c=\hbar=m=1$`, `$G=c=\hbar=k_B=1$` — reports each with its file and line, and offers a repair that cannot write the defect back.

*The reader's contract, in five lines.*

1. **A declaration is a chain, and it is found by splitting the span at `=`.** Detection is exact and cheap; nothing is inferred from a glyph.
2. **A declaration is not repaired by substitution.** It is repaired by arithmetic on the displays that follow, so `--apply` rewrites only a span whose whole content is the chain, and only into a unit statement.
3. **A chain inside a larger expression is refused, and the refusal is printed.** The tool does not guess the surrounding arithmetic.
4. **A quoted form is not a violation.** The conventions article is made of quotations of the prohibited form, and the window test of §8 keeps them out of the report.
5. **The exit code is the gate.** `1` when a site is found, `0` when there is none.

## 1. What a Unit Declaration Is

A *unit declaration* is a chain of physical constants set to one:

$$
\hbar=1 \qquad \hbar=k_B=1 \qquad \hbar=c=k_B=1
$$
$$
c=\hbar=m=1 \qquad m=\hbar=\omega=1 \qquad G=c=\hbar=k_B=1 \qquad \hbar=m=k_t'=1
$$

Each is the same statement as $h=2\pi$, and the corpus conventions forbid it. The declaration hides the conversion inside a chain of equality signs, so a blind glyph substitution turns `\hbar` into `\frac{h}{2\pi}=1`, which is the forbidden form written out. The tool exists to catch the shape before and after a migration.

## 2. Why a Substitution Cannot Repair It

The defect is not a spelling. `$\hbar=1$` is a physical statement — the action is measured in units of $\hbar$ — and the repair is a choice of scale written into every display that used it, in units the corpus allows: $mc$, $mc^2$, $1/k_m$, $\hbar\omega$, $k_BT$, $\hbar/(2m\omega)$. A machine that substituted would produce $\frac{h}{2\pi}=1$, which sets a constant to one under a longer name.

So `--apply` does one narrow thing: it rewrites a span whose whole content is the chain into the equivalent unit statement, `$\hbar$ taken as the unit`, which never sets a constant to one and never states a false equation. The arithmetic that used the declaration is then restored by hand, and the tool says so when it has patched.

## 3. The Nineteen Atoms, and the Four That Stand Alone

| # | atom | written in the patch | weight |
|---:|---|---|---|
| 1 | `hbar` | `\hbar` | hard |
| 2 | `h` | `h` | hard |
| 3 | `kB` | `k_B` | hard |
| 4 | `mu0` | `\mu_0` | hard |
| 5 | `G` | `G` | soft |
| 6 | `eps0` | `\epsilon_0` | soft |
| 7 | `c` | `c` | soft |
| 8 | `m` | `m` | soft |
| 9 | `omega` | `\omega` | soft |
| 10 | `T` | `T` | soft |
| 11 | `e` | `e` | soft |
| 12 | `q` | `q` | soft |
| 13 | `kappa` | `\kappa` | soft |
| 14 | `varkappa` | `\varkappa` | soft |
| 15 | `mu` | `\mu` | soft |
| 16 | `varepsilon` | `\varepsilon` | soft |
| 17 | `epsilon` | `\epsilon` | soft |
| 18 | `nu` | `\nu` | soft |
| 19 | `rho` | `\rho` | soft |

**The four hard atoms stand alone.** `hbar`, `h`, `kB` and `mu0` have no second reading in the corpus, so setting one of them to one is a declaration by itself.

**The fifteen soft atoms are also values, labels or indices somewhere.** `c` is a constant and also a coefficient; `m` is a mass and also a label; `\mu` is a constant, an index and a measure. Each is flagged only beside another constant, unless `--strict` finds it in a sentence about units.

## 4. The Aliases

Nineteen names, but more spellings, and every spelling has to canonicalise to one name:

- `\hbar`, `\hslash` and the bare glyph `ℏ` are all `hbar`.
- `k_B` and `K_B` are `kB`; `\epsilon_0` and `\varepsilon_0` are `eps0`; `\omega` and `\Omega` are `omega`.
- Face modifiers are stripped before the lookup: `\left`, `\right`, `\big`, `\Big`, `\bigg`, `\Bigg`, their `l` and `r` forms, and `\displaystyle`.
- Font commands are stripped too: `\mathrm`, `\text`, `\rm`, `\mathit`, `\mathsf`, `\mathcal`.
- Spacing is stripped: `\,`, `\;`, `\!`, `\:`, `\quad`, `\qquad` and `\ `.
- Braces, spaces and line breaks go, and a leading `_` or `^` goes with them.

## 5. Detection: Split at the Equals Sign

The span is cut at every `=` into pieces, and a *run* is the pieces just before a bare `1`. A run is kept when it has at least two members and at least one of them is a known atom.

`atomish` decides how far back the walk may go: a piece of thirty characters or fewer that canonicalises to an atom, or whose part after a `|` or `&` does, can be crossed. A piece containing a backslash other than an atom stops the walk (`\frac{h}{2\pi}` is not a chain member), and so does a piece containing an operator.

**A raw glyph outside math is always a finding.** The bare `ℏ` is scanned in the text as well as in the spans, because a copy that lost its delimiters is exactly the case a migration leaves behind.

## 6. The Policy: When a Run Is a Declaration

A run is a declaration when any of three conditions holds:

1. it contains a hard atom;
2. it contains two or more known atoms;
3. it contains one known atom and `--strict` is set and the surrounding sentence says *units*, *setting*, *set*, *conventions*, *adopt*, *choose*, *prints*, *printed* or *source*, within 120 characters before and 80 after.

Nothing else is reported. `$\kappa=1$`, `$m=1$`, `$\mu=1$`, `$c^2=1$`, `$P_{\mathrm{id}}=1$`, `$n=1$` and `$x=y=1$` stay silent, and the self-test holds each of them to that.

## 7. Patching: Whole-Span Only

`--apply` rewrites a site only when the span, stripped, is exactly the chain and every member is a known atom or a simple symbol — a piece with no backslash, no bar and no ampersand, such as `k_t'`, `E` or `r`.

The rewrite is a sentence, not a formula:

- one member: `$\hbar$ taken as the unit`;
- two members: `$\hbar$ and $k_B$ taken as the units`;
- more: `$\hbar$, $c$ and $k_B$ taken as the units`.

**A bar, a prefix or a fraction means refusal.** `\Big|_{\hbar=c=k_B=1}` is a site to look at, not a site to rewrite: the restriction carries meaning the tool cannot see. Refused sites are printed with file and line, and the count of them is printed beside the count of patches.

## 8. The Quotation Rule

An article that states the prohibition quotes the prohibited form, and the conventions article is made of such quotations. So a hit is dropped from the report when the text within 260 characters before and 140 after it carries one of: *not allowed*, *is a defect*, *defect in*, *forbidden*, *never*, *may not*, *prohibit…*, *violation*, *banned*, *the shortcut*, *must not*, *illegal*.

The window is deliberately wide: a table row that quotes the forbidden shape usually carries its verdict in the row above or in the sentence that introduces the table.

## 9. The Command Line, and the Exit Code as a Gate

```
python3 _reserve/py/detect-unit-declarations.py articles_physics
python3 _reserve/py/detect-unit-declarations.py articles_physics --strict
python3 _reserve/py/detect-unit-declarations.py articles_physics --apply
python3 _reserve/py/detect-unit-declarations.py --self-test
```

`--json` prints one object: `sites`, `patched`, `refused`, and the per-site `report`. The default run prints the sites as `file:line` and the chain as written.

**The exit status is `1` when a site is found and `0` when there is none**, so the default run is usable as a gate in a hook or a CI step. `--self-test` returns its own status: `0` when all cases pass.

## 10. The Self-Test: Twenty-One Cases

| group | cases | expected |
|---|---:|---|
| chains that flag and patch | 11 | `flag=True patch=True` |
| the barred chain `\Big\|_{\hbar=c=k_B=1}` | 1 | `flag=True patch=False` |
| look-alikes that must stay silent | 9 | `flag=False patch=False` |

The eleven that patch are `\hbar=1`, `\hbar=m=1`, `\hbar=k_B=1`, `\hbar=c=k_B=1`, `c=\hbar=m=1`, `m=\hbar=\omega=1`, `G=c=\hbar=k_B=1`, `\hbar=m=k_t'=1`, `m=c=1`, `k_B=1` and `\hbar=m=c=1`. The nine silent ones are `\kappa=1`, `m=1`, `\mu=1`, `c^2=1`, `\sigma^2=\hbar/(2m\omega)`, `\frac{h}{2\pi}=m`, `P_{\mathrm{id}}=1`, `n=1` and `x=y=1`.

The last two rows are the ones that matter: `\sigma^2=\hbar/(2m\omega)` and `\frac{h}{2\pi}=m` are constants in a formula, and a detector keyed on the glyph rather than on the chain would flag both.

## 11. The Listing

```python
#!/usr/bin/env python3
"""Detect and patch unit declarations in a corpus of Markdown articles.

A *unit declaration* is a chain of physical constants set to one:

    $\\hbar=1$          $\\hbar=k_B=1$        $\\hbar=c=k_B=1$
    $c=\\hbar=m=1$      $m=\\hbar=\\omega=1$   $G=c=\\hbar=k_B=1$
    $\\hbar=m=k_t'=1$

Each of these is the same statement as $h=2\\pi$, and the corpus conventions
forbid it.  The declaration hides the conversion inside a chain of equality
signs, so a blind glyph substitution turns it into `\\frac{h}{2\\pi}=1`, which
is the forbidden form written out.  This tool exists to catch the shape before
and after a migration.

    python3 _reserve/detect-unit-declarations articles_physics
    python3 _reserve/detect-unit-declarations articles_physics --strict
    python3 _reserve/detect-unit-declarations articles_physics --apply
    python3 _reserve/detect-unit-declarations --self-test

Detection is exact and cheap: every math span is split at `=`, and a run of
constant atoms that ends in a bare `1` is reported with its file, line and the
chain as written.

Patching is deliberately narrow, and this is the point of the tool.  A
declaration cannot be repaired by substitution: the repair is arithmetic on
the displays that follow, and a machine that substituted would write the
defect back in the form the migration exists to remove.  So `--apply` rewrites
only a span whose whole content is the chain, and rewrites it into the
equivalent unit statement -- `$\\hbar$ taken as the unit` -- which never sets a
constant to one and never states a false equation.  A chain embedded in a
larger expression is reported as *refused*: it needs the surrounding
arithmetic restored by hand, and the tool says so rather than guessing.

Exit status is 1 when a site is found and 0 when there is none, so the default
run is usable as a gate in a hook or a CI step.
"""
import argparse
import glob
import json
import pathlib
import re
import sys

# ---------------------------------------------------------------- the atoms

ONE = '1'

# name -> (latex written in the patch, weight)
# weight 'hard': setting it to one is a declaration on its own.
# weight 'soft': the symbol is also a value, a label or an index somewhere in
#                the corpus, so it is flagged only beside another constant.
CONST = {
    'hbar': (r'\hbar', 'hard'),
    'h': ('h', 'hard'),
    'kB': (r'k_B', 'hard'),
    'G': ('G', 'soft'),
    'eps0': (r'\epsilon_0', 'soft'),
    'mu0': (r'\mu_0', 'hard'),
    'c': ('c', 'soft'),
    'm': ('m', 'soft'),
    'omega': (r'\omega', 'soft'),
    'T': ('T', 'soft'),
    'e': ('e', 'soft'),
    'q': ('q', 'soft'),
    'kappa': (r'\kappa', 'soft'),
    'varkappa': (r'\varkappa', 'soft'),
    'mu': (r'\mu', 'soft'),
    'varepsilon': (r'\varepsilon', 'soft'),
    'epsilon': (r'\epsilon', 'soft'),
    'nu': (r'\nu', 'soft'),
    'rho': (r'\rho', 'soft'),
}

NORMAL = {
    '\\hbar': 'hbar', '\\hslash': 'hbar', '\u210f': 'hbar', 'h': 'h',
    'k_B': 'kB', 'K_B': 'kB',
    'G': 'G',
    '\\epsilon_0': 'eps0', '\\varepsilon_0': 'eps0',
    '\\mu_0': 'mu0',
    'c': 'c', 'm': 'm',
    '\\omega': 'omega', '\\Omega': 'omega',
    'T': 'T', 'e': 'e', 'q': 'q',
    '\\kappa': 'kappa', '\\varkappa': 'varkappa',
    '\\mu': 'mu', '\\varepsilon': 'varepsilon', '\\epsilon': 'epsilon',
    '\\nu': 'nu', '\\rho': 'rho',
}

STRIP = re.compile(r'\\(?:left|right|bigl|bigr|Bigl|Bigr|big|Big|bigg|Bigg'
                   r'|displaystyle)(?![A-Za-z])')
FONT = re.compile(r'\\(?:mathrm|text|rm|mathit|mathsf|mathcal)(?![A-Za-z])')
SPACE = re.compile(r'\\[,;!:]|\\q?quad|\\ ')


def canon(atom):
    """Canonical constant name for one side of an `=`, or None."""
    s = atom.replace('\u210f', '\\hbar')
    s = STRIP.sub('', s)
    s = FONT.sub('', s)
    s = SPACE.sub('', s)
    s = s.replace('{', '').replace('}', '').replace(' ', '').replace('\n', '')
    s = s.lstrip('_^')
    if s in ('1', '+1'):
        return ONE
    return NORMAL.get(s)


def atomish(atom):
    """True when the piece could be one member of a chain (so a walk may cross it)."""
    t = atom.strip()
    if not t or len(t) > 30:
        return False
    if canon(t) is not None:
        return True
    # a piece like \Big|_{\hbar}: the chain starts after the bar
    if canon(re.split(r'[|&]', t)[-1]) is not None:
        return True
    if '\\' in t:                        # \frac{h}{2\pi} and the like
        return False
    if re.search(r'[+\-*/<>]', t.replace('^', '')):
        return False
    return bool(re.fullmatch(r"[A-Za-z0-9\\{}_,'^.|\\ ]+", t))


# ------------------------------------------------------------ the math spans

def spans(s):
    out = [(m.start(1), m.end(1)) for m in re.finditer(r'\$\$(.+?)\$\$', s, re.S)]
    masked = re.sub(r'\$\$(.+?)\$\$', lambda m: ' ' * len(m.group(0)), s, flags=re.S)
    out += [(m.start() + 1, m.end() - 1)
            for m in re.finditer(r'(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)', masked, re.S)]
    return sorted(out)


def wide(text, a, b):
    """The span with its delimiters, so a replacement can drop them."""
    if text[a - 2:a] == '$$' and text[b:b + 2] == '$$':
        return a - 2, b + 2
    return a - 1, b + 1


def pieces(body):
    out, prev = [], 0
    for m in re.finditer('=', body):
        out.append((body[prev:m.start()], prev, m.start()))
        prev = m.end()
    out.append((body[prev:], prev, len(body)))
    return out


def chains(body):
    """Yield (start, end, names, run) for every run of constants ending in 1."""
    pcs = pieces(body)
    seen = set()
    for j, (txt, _, _) in enumerate(pcs):
        if canon(txt) != ONE:
            continue
        i = j - 1
        while i >= 0 and atomish(pcs[i][0]):
            i -= 1
        i += 1
        run = pcs[i:j + 1]
        if len(run) < 2:
            continue
        names = [canon(t) for t, _, _ in run[:-1]]
        if not any(n in CONST for n in names):
            continue
        start, stop = run[0][1], run[-1][2]
        if (start, stop) in seen:
            continue
        seen.add((start, stop))
        yield start, stop, names, run


def declaration(names, strict_ok=False):
    """The policy: a hard constant alone, or any two constants, or a lone
    constant when the sentence itself is about units."""
    hard = any(CONST.get(n, ('', ''))[1] == 'hard' for n in names)
    known = [n for n in names if n in CONST]
    return hard or len(known) >= 2 or (strict_ok and bool(known))


def simple(atom):
    """An unknown atom a unit statement can still name: k_t', E, r, ..."""
    t = atom.strip()
    return bool(t) and '\\' not in t and '|' not in t and '&' not in t \
        and bool(re.fullmatch(r"[A-Za-z0-9_,'^ ]+", t))


def patchable(names, run, body, chain):
    """Only a span that is the plain chain may be rewritten, and only when every
    atom is a known constant or a simple symbol.  A bar, a prefix or a fraction
    means the surrounding arithmetic carries meaning the tool cannot see."""
    if body.strip() != chain:
        return False
    return all(n in CONST or simple(txt) for n, (txt, _, _) in zip(names, run[:-1]))


def render(names, run):
    """The unit statement that replaces a chain, as Markdown text."""
    parts = []
    for name, (txt, _, _) in zip(names, run[:-1]):
        parts.append('$%s$' % (CONST[name][0] if name in CONST else txt.strip()))
    if len(parts) == 1:
        return '%s taken as the unit' % parts[0]
    if len(parts) == 2:
        return '%s and %s taken as the units' % tuple(parts)
    return '%s and %s taken as the units' % (', '.join(parts[:-1]), parts[-1])


# ------------------------------------------------------------------ context

CONTEXT = re.compile(r'\b(?:units?|setting|set|conventions?|adopt|choose|'
                     r'prints?|printed|source)\b', re.I)

# An article that states the prohibition quotes the prohibited form.  A quoted
# form is documentation, not a violation, and the conventions article is made
# of such quotations.
BAN = re.compile(r'(?i)\b(?:not allowed|is a defect|defect in|forbidden|never|'
                 r'may not|prohibit\w*|violation|banned|the shortcut|'
                 r'must not|illegal)\b')


def quoted(text, a, b):
    lo, hi = max(0, a - 260), min(len(text), b + 140)
    return bool(BAN.search(text[lo:hi]))


def context_flags(text, a, b):
    """--strict: a lone soft constant counts when the sentence says 'units'."""
    lo = max(0, a - 120)
    hi = min(len(text), b + 80)
    return bool(CONTEXT.search(text[lo:hi]))


# -------------------------------------------------------------------- main

def scan(path, strict=False):
    text = path.read_text()
    hits = []
    for a, b in spans(text):
        body = text[a:b]
        for start, stop, names, run in chains(body):
            if not declaration(names, strict and context_flags(text, a, b)):
                continue
            hits.append({
                'file': path.name,
                'line': text[:a].count('\n') + 1,
                'span': wide(text, a, b),
                'chain': body[start:stop].strip(),
                'body': body,
                'names': names,
                'run': run,
                'offset': (a + start, a + stop),
                'raw': False,
                'quoted': quoted(text, a, b),
            })
    # a raw glyph outside math is always a finding
    for m in re.finditer('\u210f', text):
        if not any(a <= m.start() < b for a, b in spans(text)):
            hits.append({
                'file': path.name,
                'line': text[:m.start()].count('\n') + 1,
                'span': None, 'chain': '\u210f', 'body': '',
                'names': ['hbar'], 'run': [], 'offset': (m.start(), m.start() + 1),
                'raw': True,
                'quoted': False,
            })
    return text, hits


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('root', nargs='?', default='articles_physics')
    ap.add_argument('--apply', action='store_true',
                    help='rewrite whole-span chains into unit statements')
    ap.add_argument('--strict', action='store_true',
                    help='also flag a lone soft constant in a sentence about units')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args(argv)

    if args.self_test:
        return self_test()

    paths = [pathlib.Path(p) for p in sorted(glob.glob(args.root + '/*.md'))]
    if not paths:
        print('no .md files under', args.root)
        return 0

    total = patched = 0
    refused = []
    report = []
    for path in paths:
        text, hits = scan(path, args.strict)
        if not hits:
            continue
        hits = [h for h in hits if not h['quoted']]
        total += len(hits)
        report.extend({'file': h['file'], 'line': h['line'],
                       'chain': h['chain'], 'raw': h['raw']}
                      for h in hits)
        if not args.apply:
            continue
        edits = []
        for h in hits:
            body = h['body']
            if h['span'] is None or not patchable(h['names'], h['run'], body, h['chain']):
                refused.append('%s:%d  %s' % (h['file'], h['line'], h['chain']))
                continue
            edits.append((h['span'][0], h['span'][1],
                          render(h['names'], h['run'])))
        if edits:
            for a, b, new in sorted(edits, reverse=True):
                text = text[:a] + new + text[b:]
            path.write_text(text)
            patched += len(edits)

    if args.json:
        print(json.dumps({'sites': total, 'patched': patched,
                          'refused': refused, 'report': report}, indent=2))
    else:
        print('sites found:', total)
        for r in report:
            print('  %s:%d  %s' % (r['file'], r['line'],
                                   r['chain'] if r['raw'] else '$%s$' % r['chain']))
        if args.apply:
            print('patched     :', patched)
            print('refused     :', len(refused))
            for x in refused:
                print('  ', x)
            if patched:
                print('\nthe arithmetic that used the declaration is still to be '
                      'restored by hand in the patched files')
    return 1 if total else 0


# --------------------------------------------------------------- self-test

CASES = [
    # (span, shold_flag, shold_patch)
    (r'\hbar=1', True, True),
    (r'\hbar=m=1', True, True),
    (r'\hbar=k_B=1', True, True),
    (r'\hbar=c=k_B=1', True, True),
    (r'c=\hbar=m=1', True, True),
    (r'm=\hbar=\omega=1', True, True),
    (r'G=c=\hbar=k_B=1', True, True),
    (r"\hbar=m=k_t'=1", True, True),
    (r'm=c=1', True, True),
    (r'k_B=1', True, True),
    (r'\hbar=m=c=1', True, True),
    # look-alikes that must stay silent
    (r'\kappa=1', False, False),
    (r'm=1', False, False),
    (r'\mu=1', False, False),
    (r'c^2=1', False, False),
    (r'\sigma^2=\hbar/(2m\omega)', False, False),
    (r'\frac{h}{2\pi}=m', False, False),
    (r'P_{\mathrm{id}}=1', False, False),
    (r'n=1', False, False),
    (r'x=y=1', False, False),
    (r'\Big|_{\hbar=c=k_B=1}', True, False),
]


def self_test():
    bad = 0
    for span, flag, patch in CASES:
        hits = [h for h in chains(span) if declaration(h[2])]
        got_flag = bool(hits)
        got_patch = got_flag and patchable(hits[0][2], hits[0][3], span,
                                          span[hits[0][0]:hits[0][1]].strip())
        ok = got_flag == flag and got_patch == patch
        if not ok:
            bad += 1
        print('%s  %-34s flag=%-5s patch=%-5s%s'
              % ('ok  ' if ok else 'FAIL', span, got_flag, got_patch,
                 '' if ok else '   expected flag=%s patch=%s' % (flag, patch)))
    print('\n%d / %d cases' % (len(CASES) - bad, len(CASES)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
```

## Summary

**One chain, one split at the equals sign, one exit code.** A unit declaration is a chain of physical constants set to one; the tool finds every chain, names its file and line, and refuses the repairs it cannot justify.

- Detection splits the math span at `=` and reads the atoms: nineteen of them, four hard and the rest soft, with the aliases of §4 folded in.
- The repair is arithmetic on the displays that follow, never a substitution. `--apply` rewrites a span only when the whole span is the chain, and only into a unit statement; a chain inside a larger expression is refused and the refusal is printed.
- Quotation is not violation: a hit is dropped when the surrounding 260 characters before and 140 after carry one of the verdict words, which is what keeps the conventions article out of its own report.
- The exit code is the gate: `1` when a site is found, `0` when there is none, so the default run drops into a hook or a CI step unchanged.
- The self-test is twenty-one cases: eleven that flag and patch, one barred chain that flags and is refused, and nine look-alikes that must stay silent, among them $\sigma^2=\hbar/(2m\omega)$ and $\frac{h}{2\pi}=m$.
- §11 prints the program verbatim; the runnable copy is `_reserve/py/detect-unit-declarations.py`.
