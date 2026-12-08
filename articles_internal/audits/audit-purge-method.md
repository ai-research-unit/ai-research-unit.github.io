# __Audit: The Purge Method, Written Down So It Can Be Run Again__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Method record, and executed three times.** This is the procedure that removed the word *gauge* from `articles_physics`, `physics.md` and `articles_internal`: 1 146 tokens in 287 physics articles, 210 in the physics menu, 703 in the internal notes. It left 150 protected tokens in physics and 7 in the internal notes outside `audits/`. A third run then took the maths corpus from 1 364 tokens in 158 articles to 184 in 34, and it is recorded in §13 because it forced one change of vocabulary and one change of scope. Nothing here is proposed. Every number is measured.

*What the file is for.* It states the seven stages, the four ordered rule lists, the protection set, and the battery of checks, in the order they must run, so that the same invariants can be verified again and the next word can be moved with the same method.

*The reader's contract, in six lines.*

1. **A name is renameable; a claim is not.** The pass may rewrite how an object is called, never what is asserted of it.
2. **Protect first, substitute second.** A substitution never sees a span it may not touch, because that span is not in the string it is given.
3. **Longest phrase first.** A rule that fires on a bare word cannot be un-fired by a longer rule that runs after it.
4. **The last rule is grammar, not vocabulary.** The bare word survives only as a grammatical subject, and the fallback exists to place a noun there.
5. **Slugs are renamed last, then every inbound link.** A slug is a filename; it cannot be rewritten by a text rule, and it is the one part a reader sees in a url.
6. **The pass is measured, not trusted.** A fixed battery of counts decides whether it is finished, and the battery is independent of the rules.

## 1. The Decision

**What a purge is.** It is a renaming of one notion across a corpus, carried out by rule, with a proof that no sentence lost a claim. It is not a search and replace. Search and replace fails on this corpus three times over: three occurrences in four of the word are adjectives in front of a noun that already carries the meaning, one in four stands alone and needs a noun supplied, and the citations must survive verbatim.

**The single test.** After the pass, every changed line must satisfy two conditions. Its word count may change only where a rule adds a grammatical subject. Its rendered claim must be the one it carried before. The first condition is checked by machine. The second is checked by reading the changed tokens as a list of pairs, which is short enough to read in full.

**Why the method is written down.** A rule table that exists only in a temporary file cannot be audited, cannot be corrected after the fact, and cannot be reused. The two failures found in the first run — a plural noun treated as a verb, and a rule firing inside `supersymmetric` — were both invisible in the residual count and visible only in a re-read of the changed pairs. A recorded table is what makes that re-read possible.

## 2. The Shape of the Problem

**The word is mostly an adjective.** Of the 1 146 tokens in the physics articles, the profile of the two words that follow each token is the whole argument. Its 716 distinct shapes open with `gauge principle in` 46, `gauge connection in` 34, `gauge boson masses` 19, `gauge group and` 17, `gauge fields in` 17, `gauge and the` 15, `gauge in which` 11, `gauge theory and` 10, `gauge quantum numbers` 10, `gauge invariance and` 9. A noun already follows in almost every shape, and that noun decides what goes in the adjective's place. Deleting the adjective is enough in most sites.

**The word also stands alone.** "Fix the gauge", "the gauge is", "a choice of gauge". Here a noun must be supplied, and it must be one the corpus already uses: *representative* for the object, *redundancy* for the freedom, *connection* for the field, *local symmetry* for the invariance.

**Three surfaces, three mechanisms.** Prose is rewritten by rule. Titles are rewritten by rule and then by hand, because a title is also a menu entry and an `H1`. Slugs are filenames: they are renamed by `mv` and every inbound link is rewritten afterwards, across the whole repository, including `articles_external`.

**What must survive.** The bibliography. A cited title is not corpus prose, and editing it falsifies the reference. The residual count therefore cannot reach zero, and a pass that reports zero has either skipped the citations or corrupted them.

## 3. Stage 1 — The Snapshot

**Copy before touching.** The snapshot is the only evidence that a bad rule was bad. It is taken outside the repository, so it leaves no scratch file behind.

```
cp -a articles_physics /tmp/orig/articles_physics
cp    physics.md       /tmp/physics_orig.md
cp -a articles_internal /tmp/orig_internal
```

**Why a whole copy and not a git tag.** The corpus is versioned by its own commits, but a purge is run over a working tree and compared line by line against what it was; the comparison needs the pre-pass text as files, addressable by name, not as a revision that has to be re-read.

## 4. Stage 2 — The Census

**Two measurements, in this order.**

1. **Per file, sorted.** `grep -c` over the folder, sorted by count, descending. The distribution is skewed: a handful of articles carry a hundred tokens, most carry none, and the tail is what decides the batch order.
2. **Collocation profile.** For every token, the two words after it and the one before it, counted. This is what writes the rule table. A profile that says `group` 30, `field` 10, `theory` 8, `fixing` 6 has just told you the four rules that cover two thirds of the corpus.

**Measured baselines for this corpus.**

| area | tokens before | files | tokens after | files | where they remain |
|---|---|---|---|---|---|
| `articles_physics` | 1 146 | 287 | 150 | 90 | 144 bibliography, 4 quoted phrases, 2 in the conventions article |
| `physics.md` | 210 | 1 | 0 | 0 | — |
| `articles_internal` outside `audits/` | 576 | 75 | 7 | 6 | 4 bibliography, 2 quoted from maths, 1 link target |
| `audits/` | 127 | 1 | 216 | 2 | exempt: the records, `audit-gauge.md` and this file |
| `articles_maths` | 1 364 | 158 | 184 | 34 | standard terms in 25 kept files and 30 citations, see §13 |
| `articles_external` | 0 | — | 0 | — | nothing to remove |

## 5. Stage 3 — The Protected Spans

**The rule.** A line is cut into gaps and spans. Spans are copied through byte for byte. Substitutions run on the gaps only, so no rule can reach into a span, and no rule has to know that spans exist.

**The six spans.**

| span | pattern | why |
|---|---|---|
| inline math | `$…$` | the claim lives here; a rename inside it changes a formula |
| display math | `$$…$$` | same |
| link target | `](…)` | a target is a filename, not prose |
| anchor tag | `<a href="…">` | the menus are written as raw tags |
| double-quoted string | `"…"` | somebody else's words, including the words of a companion article |
| cited work | `*Gauge Fields…*` and its siblings | a bibliography title |

**A seventh, coarser guard.** A bibliography line is skipped whole before the line is even cut. The test is a bullet line that carries a year or `arXiv`. It catches the entry that has no protecting asterisks and no quotes.

**Consequence, and it is deliberate.** The 150 physics tokens that remain are almost all of one kind: a citation. They are the signature of a correct pass, not a residue of one.

**One hazard.** `grep` reports some articles as binary, because of a stray byte in the source, and then prints nothing for them: the residual count is then short by one, silently. The first physics pass reported 149 where the truth was 150. Every count in the battery is therefore taken with an explicit text read, not with a bare `grep -c` over a glob.

## 6. Stage 4 — The Ordered Rule Table

**Four lists, applied in this order to each gap.** The order is the method. A later list cannot repair what an earlier list has already destroyed.

1. **TITLES.** Whole article titles, before any word rule can mangle them. `Gauge Curvature and the Bianchi Identity` becomes `Connection Curvature and the Bianchi Identity`; `Gauge Fixing in the Electroweak Theory` becomes `Fixing the Representative in the Electroweak Theory`.
2. **NAMED.** Fixed technical phrases that have one canonical replacement, because the corpus already owns the replacement word.
3. **COMP.** Compound nouns, hyphenated or spaced, longest first, so `gauge-fixing condition` is consumed before `gauge-fixing` before `gauge-fix`.
4. **GEN.** The bare word, with its grammar. `choice of gauge` and `fix the gauge` first; then the determiner plus the word, which yields *representative*; then the bare word alone.

**The NAMED list, as decided.**

| phrase | replacement | why |
|---|---|---|
| Lorenz gauge, de Donder gauge, harmonic gauge | Lorenz / de Donder / harmonic condition | a condition selects a representative; it is not a family of them |
| Coulomb gauge, Landau gauge, axial gauge | … condition | same |
| Feynman–'t Hooft gauge | Feynman–'t Hooft condition | same |
| unitary gauge | unitary representative | here the object is the representative itself |
| $R_\xi$ gauge, $R_\zeta$ gauge | $R_\xi$ condition, $R_\zeta$ condition | the parameter names a condition |
| Weitzenböck gauge | Weitzenböck frame | the corpus's own term for the frame |
| static gauge, unit-boost gauge, rest-frame gauge | static frame, unit-boost frame, choice of rest frame | a frame, not a freedom |
| Hermitian, symmetric, horizontal, separable, single-valued gauge | … representative | each names one member of an orbit |

**The COMP list, in the four families it fell into.**

| family | rule shape | example |
|---|---|---|
| the field | `gauge field`, `gauge boson`, `gauge potential`, `gauge current` | connection field, vector boson, connection potential, connection current |
| the group | `gauge group`, `gauge algebra`, `gauge generator`, `gauge charge`, `gauge representation`, `gauge singlet`, `gauge quantum numbers` | symmetry group, symmetry algebra, symmetry generator, symmetry charge, symmetry representation, symmetry singlet, symmetry quantum numbers |
| the symmetry | `gauge symmetry`, `gauge transformation`, `gauge invariance`, `gauge covariant`, `gauge orbit`, `gauge freedom`, `gauge choice` | local symmetry, local transformation, local invariance, locally covariant, orbit, representative freedom, choice of representative |
| the procedure | `gauge fixing`, `gauge-fix`, `gauge-fixed`, `gauge determinant`, `gauge volume`, `gauge slice` | fixing, fix the representative of, representative-fixed, Faddeev–Popov determinant, redundancy volume, representative slice |

**The GEN list, and the grammar it encodes.**

| pattern | replacement | reason |
|---|---|---|
| `choice of gauge` | choice of representative | the freedom, named |
| `fix the gauge`, and its forms `fixes`, `fixed`, `fixing` | fix … the representative | the object, named |
| determiner + `gauge` | determiner + representative | the object, named |
| bare `gauge` | representative | the fallback |
| `gauging` | making local | a verb, and the corpus's own phrase |
| `gauged` | made local | same |
| `ungauged` | not made local | same |
| `gaugeable` | able to be made local | same |
| `gauges` (plural noun) | representatives | see §8, hazard 1 |

**Measured effect of the table, as changed word pairs.** `gauge` → `connection` 111, → `representative` 108, → `symmetry` 92, → `local` 31, → `vector` 20, `Gauge` → `Connection` 18, `gauge` → `minimal-coupling` 12, `gauge-fixing` → `fixing` 10. The spread is the point: no single word replaces the word, because the word was never naming one thing.

## 7. Stage 5 — Case

**The rule.** A match's replacement is cased from the match, not from the rule, and the case is read from the whole phrase:

- every word in capitals → the replacement in capitals;
- every word capitalised → the replacement in title case, with `of`, `the`, `and`, `in`, `to`, `for`, `with`, `on`, `a`, `an`, `or`, `as` left in lower case after the first word;
- otherwise → sentence case, capital only if the match began with one.

**Why it is not cosmetic.** Without it, a heading reads `The Symmetry trace` and a table cell reads `Representative-Dressed Fields` beside a lower-case neighbour. The table of contents of the site is assembled from these headings, so the case of a rule output is the case of a navigable entry.

**Why it must be fixed early.** Case is applied by every rule, so a correction to the case function invalidates every line the earlier passes touched. It was fixed on the third run, and the third run was a re-run from the snapshot rather than a patch, precisely for this reason.

## 8. Stage 6 — Repair

**Three collisions, each invisible in the residual count and visible in the pair census.**

1. **A plural noun read as a verb.** The rule `gauges → makes local` was written for "the theory gauges the symmetry" and fired on "across five gauges", which is a noun. The repair is the rule: the plural is a noun and takes *representatives*; the verb form is rare enough to be handled by hand.
2. **A rule firing inside a longer word.** `symmetric gauge → symmetric representative` fired inside `supersymmetric gauge theory`, which produced `representative theory` — a sentence about $\mathcal N=4$ that no longer named a connection theory. The repair is a negative lookahead, and the general lesson is that a spaced pattern must be anchored on a word boundary on the left.
3. **A rule ordered after the rule that consumes it.** `gauge-fix` ran before `gauge-fixed`, so `gauge-fixed` came out as `fix the representative ofed`. The repair is the order, and the general lesson is that every derived form is listed before its base form, or excluded by lookahead.

**Four more, of the same family, each repaired in place.** `the two makes local` (from a plural), `free and made local` in a table cell, `A vector-like made local sector`, and `the covariant makes local as two readings`. All four came from the verb rules producing a participle where an adjective was wanted.

## 9. Stage 7 — Slugs and Links

**Order.** The text is made right first. Then the file is renamed. Then every inbound link is rewritten. Renaming first would leave a corpus whose links point at files that no longer exist, and every later check would be noise.

**The two lists.** The physics pass renamed 22 slugs and then rewrote every file that pointed at one: 106 files on the first sweep, the rest on the wider one that included the two maths articles. The internal pass renamed 4 slugs — the tensor formalism of the connection sector, the locally covariant derivative, the non-hermitian adjoint outside the connection sector, the summary of the particle physics and connection fields — and relinked 2 files, one of them in `articles_external`.

**The two guards.** `missing` lists a link whose target does not exist. `unmapped` lists a file whose name still carries the word but which no rule renamed. Both must be empty, and both are printed rather than assumed.

**What a slug may not become.** It may not be invented. The renamed slug must be derived from the renamed title, because the menu, the `H1` and the url are three spellings of one entry, and the battery checks that the three agree.

## 10. The Battery

**Nine checks, run in this order, each with a number that can be compared to the snapshot.**

| # | check | expectation |
|---|---|---|
| 1 | residual outside protected spans, per area | 0 in physics prose, 0 in `physics.md`, 0 in internal prose |
| 2 | line count per file, against the snapshot | equal, every file |
| 3 | `$` count per line, against the snapshot | equal, every changed line |
| 4 | changed word pairs, counted | a short list, read in full, no pair that changes a claim |
| 5 | doubled words and spacing artefacts, new since the snapshot | 0 |
| 6 | menu link text against the article `H1` | equal, apart from the variants that predate the pass |
| 7 | broken links, repository wide | the same links that were broken before |
| 8 | dangling `#anchors` in the internal notes | 0 |
| 9 | residual in the built pages | the citations only, matching check 1 |

**Check 4 is the one that cannot be automated away.** The census of pairs — `gauge → connection` 111, `→ representative` 108, `→ symmetry` 92 — is short enough to read, and it is where the three collisions of §8 were found. Checks 1, 2, 3 and 5 are the guards that make the read possible.

**Checks 2 and 3 are the reason the pass may be trusted at all.** A line count that moved means a rule merged or split a line. A `$` count that moved means a rule reached into math. Neither can be argued with.

## 11. What the Method Cannot Do

**It cannot reach zero.** The citations remain, by design, and so do the two lines of `conceptual-conventions.md` whose subject is the word. A pass that reports 0 has damaged one of the two.

**It cannot judge a quote.** Four physics sentences quote a companion article: `"the framework cannot fix the gauge"` twice, `"physical amplitudes are gauge independent"`, `"the gauge representation is fixed by the spin"`. The protection set keeps them, and keeping them is correct while the companion still says that. Two of them no longer do: the companion now reads `the representative must be fixed from outside the algebra`. The quote is then stale, and staleness is a content question that no rule can see.

**It cannot choose a word.** *Frame* was rejected because the corpus already uses it for something else, and a replacement that collides is worse than the word it replaces. Each row of the NAMED and COMP tables is a decision of that kind, and the method records the decision without being able to derive it.

**It cannot detect semantic drift on its own.** `representative theory` for `gauge theory` reads as nonsense to a physicist and as a valid substitution to a regex. The pair census surfaced it only because a reader looked. Any future run needs that reader.

## 12. The Record of the First Run

**What was run.** Three passes over the same snapshot, each with the same table, the last with the corrected case function and the repaired rule order. The physics corpus and its menu were rebuilt from the snapshot on the third run rather than patched, and `articles_maths` was never written to: two of its files changed by one link target each, when a physics article they point at was renamed.

**What the site reported.** 3 360 urls in each of the three sitemaps, before and after, because a rename moves a url without adding one. Each renamed slug leaves one deleted page and one written page in the deploy tree: 22 and 22 for the physics pass, 4 and 4 for the internal one. No menu entry was added or dropped.

**What the counts say.**

| measure | value |
|---|---|
| physics tokens removed | 996, from 287 files |
| physics tokens remaining | 150, all protected |
| menu tokens removed | 210 |
| internal tokens removed | 569 |
| internal tokens remaining | 7 outside `audits/`, plus the record files in `audits/` |
| maths tokens touched | 0 of 1 364 |
| slugs renamed | 22 physics, 4 internal |
| files relinked | 106 physics, 2 maths (link target only), 2 cross-collection |
| menu links verified | 716, 3 title variants that predate the pass |
| broken links | 2, both predating the pass |
| line-count changes | 0 |
| `$`-count changes | 0 |
| new doubled words | 0 |

**The one number that is not zero and should not be.** `audit-gauge.md` keeps its 127 tokens, and this file adds 89 of its own, because a method record has to spell out the word it moved. Both subjects are the purge, both sets of counts are its evidence, and rewriting them would delete the record they exist to preserve.

## Summary

The method is seven stages: snapshot, census, protect, ordered rules, case, repair, slugs. Its test is a battery of nine counts, of which two — line counts and `$` counts — are the ones that cannot be argued with, and one — the census of changed word pairs — is the one that needs a reader. It leaves the citations standing, and leaves the record of itself in place. It does not leave a corpus untouched by default: the second corpus it is pointed at needs its own answer for what the word names, and §13 is that answer for mathematics.

The vocabulary it settled on is five words, and none of them is a synonym of the word it replaced: *connection* for the field, *representative* for the member of the orbit, *redundancy* for the freedom, *local symmetry* for the invariance, *condition* for what selects a representative. A purge that finds a single synonym has not understood the word it removed.

## Appendix: The Engine

**What this is.** The four functions the stages of §5 to §7 need, without the rule table, which is the two tables above. It runs on the `.venv` interpreter of the repository, reads a file, writes it back only if it changed, and prints the residual of the result so that check 1 of the battery is read at the same moment as the write.

```python
import re, pathlib

SPANS = [
    r'\$\$[^$]*\$\$',                       # display math
    r'\$[^$\n]*\$',                         # inline math
    r'\]\([^)\n]*\)',                       # link target
    r'<a href="[^"]*">',                    # raw anchor tag
    r'"[^"\n]*"',                           # quoted words
    r'\*(?:Gauge Fields|Quantization of Gauge|Gauge Theories)[^*]*\*',  # cited works
]

def spans(line):
    out = []
    for pat in SPANS:
        out += [m.span() for m in re.finditer(pat, line)]
    out.sort()
    held, end = [], -1
    for a, b in out:                        # drop overlaps, keep the first
        if a >= end:
            held.append((a, b)); end = b
    return held

SMALL = {'of', 'the', 'and', 'in', 'to', 'for', 'with', 'on', 'a', 'an', 'or', 'as'}

def cap(match, new):
    words = re.findall(r'[A-Za-z]+', match)
    if not words:
        return new
    if len(words) > 1 and all(w.isupper() for w in words):
        return new.upper()
    if len(words) > 1 and all(w[0].isupper() for w in words):
        parts = []
        for i, tok in enumerate(re.split(r'(\s+)', new)):
            if not tok.strip():
                parts.append(tok); continue
            w = '-'.join(p[:1].upper() + p[1:] for p in tok.split('-'))
            parts.append(w.lower() if i and w.lower() in SMALL else w)
        return ''.join(parts)
    return new[0].upper() + new[1:] if words[0][0].isupper() else new

def run(text, rules):
    out, last = [], 0
    for a, b in spans(text) + [(len(text), len(text))]:
        seg = text[last:a]                  # the gap: the only writable part
        for pat, rep in rules:
            seg = re.sub(pat, lambda m: cap(m.group(0), rep), seg, flags=re.I)
        out.append(seg)
        out.append(text[a:b])               # the span: copied through
        last = b
    return ''.join(out)

def purge(paths, rules, frozen=()):
    for p in paths:
        if p.name in frozen:
            continue
        text = p.read_text(errors='surrogateescape')
        new = '\n'.join(
            line if is_bibliography(line) else run(line, rules)
            for line in text.split('\n'))
        if new == text:
            continue
        p.write_text(new, errors='surrogateescape')
        left = [m.group(0) for m in re.finditer(r'(?i)\bgaug\w*', new)]
        print(f'{p.name}: {len(left)} left')
```

**The one function left out.** `is_bibliography` is the coarse guard of §5, and it stands outside the engine on purpose: it decides whether a line is a citation before the line is cut, because the entry that has no protecting asterisks has no span to protect it.

```python
def is_bibliography(line):
    s = line.lstrip()
    return (s.startswith(('- ', '* ', '- [', '| [')) or bool(re.match(r'^\d+\. ', s))) \
        and bool(re.search(r'\b(19|20)\d\d\b|arXiv', line))
```

**Why the loop is written this way.** `run` is handed a gap, never a line. That is the whole of stage 3: a rule cannot damage a span because a rule never receives one. A version that protects by re-inserting placeholders has the same effect and one more failure mode, because a placeholder can collide with corpus text.

**Two properties of the engine to know before writing a rule.**

1. **A replacement is literal.** The case function rebuilds the text from the match and the replacement, so a group reference such as `\1` is printed as the two characters, not expanded. Write one rule per form instead of one rule with a group, which is why the table of §6 lists `gauge-fixed` before `gauge-fix` rather than folding them into one pattern.
2. **The case function reads the match, not the rule.** A rule may therefore be written in lower case and still fire correctly on a capitalised heading, and a rule written in title case will be de-capitalised on a lower-case site. The rule table carries no capital letters for that reason, except where the corpus's own title is capitalised phrase by phrase.

## 13. The Second Run: Mathematics

**Why a second run is not a repetition.** In physics the word was an adjective in front of a noun. In mathematics it is a defined object: *the gauge* is the group of rescalings of a normalised frame, of dimension $n-1$, and nine articles carried it in their titles. The method is the same seven stages; what changed is the name chosen and the line drawn around the standard uses.

**The name.** *Frame group*, with *frame torus*, *frame parameters*, *frame matrix*, *frame direction*, *frame point*, *frame fibre*, *frame freedom*, *frame orbit*, *frame invariance*, *frame transformation*, *action of the frame group*, *frame-fixed*, *fixing the frame*. It collides with nothing: *frame* is already the corpus's word for the object the group acts on, so the group is renamed by its own action rather than by an import from physics.

**What the counts say.**

| measure | value |
|---|---|
| maths tokens before | 1 364 in 158 articles |
| maths tokens after | 184 in 34 |
| prose lines rewritten | 828 |
| menu lines rewritten, `maths.md` | 59 |
| slugs renamed | 9 |
| files relinked | 46 maths, 1 internal |
| free prose remaining | 152 tokens in 25 files, all standard terms |
| citations remaining | 30 lines |
| line-count changes, 2 639 files | 0 |
| `$`-count changes, every line | 0 |
| new doubled words | 0 |
| urls, before and after | 3 360 and 3 361, the one page being a physics article added the same day |

**The five senses that stay, and why each one stays.**

| sense | where | why it cannot move |
|---|---|---|
| the gauge group of a principal bundle | *The Involution on the Space of Connections*, *Fibre Bundles*, the bundle list | the article defines the standard object and cites Atiyah and Kobayashi–Nomizu for it |
| the gauge action and the gauge-invariant ideals of a graph $C^*$-algebra | *Graph $C^*$-Algebras* | the Gauge-Invariant Uniqueness Theorem is a named result |
| gauge equivalence and the gauge action on a Maurer–Cartan set | *$A_\infty$*, *Deformation Theory*, *Deformation Quantization* | the notation $\operatorname{MC}/\text{gauge}$ is standard in deformation theory |
| the gauge of a convex set, the Minkowski functional | *Locally Convex Spaces*, *Norms and Seminorms*, *Bounded Operators*, *Support Function* | it is a different object that shares the word |
| the conformal gauge, the gauge of a Fourier transform, gauge theory as a field name | *Dimension of the Boundary*, the operator-valued Fourier article, the topology lists | standard in their own fields; renaming would misname a theorem or a subject |

**One article needed its own answer.** *The Eigenbasis of a Spectrally Regular Biquaternion* uses the word for a rule that selects a representative, set against a second rule it calls the chart. There the name is *frame choice*, not *frame group*, and the rule table was replaced by twenty explicit substitutions, because a group does not select a representative and the blanket rule would have said that it does.

**Two repairs the blanket rule forced.** *The gauge is not a symmetry of the array of numbers* became *the choice of frame is not a symmetry of the array of numbers*, because a group is a symmetry and only a choice is not. *The gauge is one complex parameter* became *has one complex parameter*, because a group has parameters and is not one. Both are the same defect as §8: a noun was supplied where the grammar wanted a different noun.

**What the second run proves about the method.** The battery did not change; the protection set grew by five standard senses and shrank nowhere; and the two invariants that cannot be argued with, line counts and `$` counts, held over all 2 639 files. The parts that had to be decided by hand were the two above: the name, and the boundary of the standard uses. No rule could have decided either.
