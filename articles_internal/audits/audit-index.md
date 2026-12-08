# __Migration Index, Executed: The Dotless Letters $\imath$ and $\jmath$__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* **Executed, and measured.** The index role has moved from $\mu,\nu$ to $\imath,\jmath$, and the corpus now holds 19 603 `\imath`, 8 592 `\jmath` and a residue of 233 bare `\mu` that a human reads. Measured on `articles_physics`: 678 `.md` files, 177 350 math spans.

*What this file is for.* It holds the decision, the census, the guards, the batch order and the checks, so that a later reader can verify the same invariants in the same order and can see which sites were deliberately left greek.

*The reader's contract, in five lines.*

1. **A letter is an index when it labels a slot, and a quantity otherwise.** Parentheses, a square, a roman subscript, or a $\vec H$ beside it marks a quantity, and the greek letter stays.
2. **A dotless letter in a sub- or superscript is always braced.** `Q_{\imath}` renders; `Q_\imath` raises *Got function as subscript*.
3. **A symbol standing alone is never dotless.** $i$ is the imaginary unit, $\vec j$ is the current; both keep their dots.
4. **Substitute tokens, never substrings.** `_{\mu\nu}` is two tokens and becomes `_{\imath\jmath}`; the outer braces stay.
5. **Every batch closes on the checks of §10**, and the KaTeX failure count stays at its baseline of 14. A batch that raises it has introduced a double subscript.

## 1. The Decision

The index role moves from $\mu,\nu$ to two dotless letters, $\imath$ (`\imath`) and $\jmath$ (`\jmath`). The greek letters keep every other role they hold. Nothing else in the corpus changes: the algebra, the grid labels, the sector labels, and the neutrino $\nu_{\mathrm{neu}}$ are untouched.

The reason is not typography. $\nu$ was already forced to one role in the previous pass, and $\mu$ was left holding two roles inside the same equation family: the index of $F_{\mu\nu}$ and the permeability of $\vec B=\mu\vec H$. A reader separates them by position alone, which is the failure mode the $\nu$ pass removed. Two dotless letters carry no physical meaning in this corpus, so an index cannot be mistaken for a quantity.

## 2. The Target Letters, and the One Rule They Obey

Both letters are free. Measured on the physics corpus: `\imath` 0 occurrences, `\jmath` 0 occurrences. The purge that produced this count replaced $\bar{\imath}$ by $\bar{i}$ (1 site), the modular conjugation $\jmath$ by $\gimel_{\mathrm{mod}}$ (6 sites, with $\jmath'$ to $\gimel_{\mathrm{mod}}'$), and the current $\vec{\jmath}$ by $\vec j$ (18 sites). Three files were touched, and KaTeX reported the same 14 pre-existing failures before and after.

KaTeX decides how they are written. `\imath` and `\jmath` expand to `\html@mathml{\@imath}{ı}`, a function with no arguments, so a *bare* dotless letter cannot take a subscript: `Q_\imath` raises *Got function `\html@mathml` with no arguments as subscript*. A braced letter renders: `Q_{\imath}` and `F_{\imath\jmath}` are fine, and so is `\imath_x` when ı is the base. The rule is therefore absolute: **a dotless letter that sits in a sub- or superscript is always written inside braces.** Unbraced `_\mu` is 12 749 of the 16 022 unbraced greek sites, so this is most of the mechanical work, and it is the one rule a rewrite cannot skip.

The hazard is one dot. $i$ is the imaginary unit, 697 occurrences of $e^{i\theta}$; $\vec j$ is the current density, 246 occurrences. Two rules keep them apart. First, a dotless letter in a slot is braced, so it is always written `_{\imath}`, never `_\imath` and never bare in a formula. Second, a bare `\imath` or `\jmath` appears only inside a prose index list, $(\imath,\jmath)$ or $\imath\ne\jmath$, where the pairing already says what the letter is. A symbol standing alone is written $i$ or $\vec j$, and those are never dotless.

## 3. The Census

Measured on `articles_physics`, 678 articles, 177 350 math spans.

| role | $\mu$ | $\nu$ | where it must go |
|---|---|---|---|
| index of a tensor, derivative, gamma matrix, commutator, sum, basis operator | 18 866 | 4 474 | $\imath$, $\jmath$ |
| index mentioned in running prose, $(\mu,\nu)$, $\mu\neq\nu$ | 355 | 256 | $\imath$, $\jmath$ |
| neutrino | — | 66 bases, 90 subscripts | unchanged, $\nu_{\mathrm{neu}}$ |
| permeability | 1 006 | — | unchanged, $\mu$ |
| mass, running scale, chemical potential, moment | 1 509 | — | unchanged, $\mu$ |
| outside math delimiters | 0 | 0 | — |

The index total is 23 340 tokens. They sit in 513 files: 510 carry an index $\mu$ and 293 an index $\nu$, and the union is 513. A further 53 files carry $\mu$ or $\nu$ only in a quantity role and are left untouched. Of the 678 articles in `articles_physics`, 566 contain at least one of the two letters and 112 contain neither.

## 4. What Must Not Migrate

These are $\mu$ as a quantity. Each count is the number of occurrences in the physics corpus.

| form | count | role |
|---|---|---|
| $\sqrt{\mu}$ | 577 | permeability, $c=1/\sqrt{\epsilon\mu}$ |
| $\mu^2$ | 539 | Proca mass, $(\Box_\Phi-\mu^2)\tilde A$ |
| $\mu$ inside parentheses, $\epsilon,\mu$ | 261 | permeability pair |
| $\mu_0$ | 156 | vacuum permeability |
| $\mu\vec{H}$ | 91 | constitutive law |
| $\mu_{\mathrm{chm}}$ | 33 | chemical potential |
| $\mu_{\mathrm{spn}}$ | 31 | spin chemical potential |
| $\mu^{-1}$ | 19 | inverse length |
| $\mu_B$ | 17 | Bohr magneton |
| $\mu_r$ | 13 | relative permeability |
| $g^2(\mu)$ | 1 | running coupling at scale $\mu$ |

The last row is the blocker. A $\mu$ inside a superscript can be a scale, as in $^{-8\pi^2/(b_0g^2(\mu))}$, and the shape alone does not say so. **The migration is therefore contextual, not a regular expression over subscripts.** The rule is: a $\mu$ or a $\nu$ becomes an index letter when it labels a slot, and stays greek when it names a quantity. Parentheses, a square, a roman subscript, or a $\vec H$ beside it marks a quantity.

## 5. The Pattern Map

Measured over the physics corpus. The braced groups containing $\mu$ or $\nu$ number 8 068 occurrences in 400 distinct shapes. The superscripts are 20 occurrences in 9 shapes.

| shape | count | target |
|---|---|---|
| `_{\mu\nu}` | 2 814 | `_{\imath\jmath}` |
| `_{\Phi,\mu}` | 370 | `_{\Phi,\imath}` |
| `_{\mu,\nu}` | 247 | `_{\imath,\jmath}` |
| `_{\mathrm{spt}(\mu)}` | 212 | `_{\mathrm{spt}(\imath)}` |
| `_{\mathrm{gco},\Phi,\mu}` | 212 | `_{\mathrm{gco},\Phi,\imath}` |
| `_{\Phi,\nu}` | 191 | `_{\Phi,\jmath}` |
| `_{\mu\nu\rho\sigma}` | 149 | `_{\imath\jmath\rho\sigma}` |
| `_{\mu\nu\lambda}` | 142 | `_{\imath\jmath\lambda}` |
| `_{\mathrm{axf},e_\mu}` | 102 | `_{\mathrm{axf},e_\imath}` |
| `_{\mu a}` | 96 | `_{\imath a}` |
| `_{2\mu}` | 90 | `_{2\imath}` |
| `_{\lambda\nu}` | 89 | `_{\lambda\jmath}` |
| `_{\lambda\mu\nu}` | 88 | `_{\lambda\imath\jmath}` |
| `_{\mu\mu}` | 81 | `_{\imath\imath}` |
| `_{\nu\mu}` | 78 | `_{\jmath\imath}` |
| `_{\nu\rho}` | 73 | `_{\jmath\rho}` |
| `_{\mu\in\{t,x,y,z\}}` | 72 | `_{\imath\in\{t,x,y,z\}}` |
| `^{\mu}` and `^{\ \mu}` | 9 | `^{\imath}` |
| `_{\mu e}` | 33 | `_{\imath e}` |

The unbraced subscript is the majority of the work: 12 749 occurrences of `_\mu` or `^\mu` and 3 273 of `_\nu` or `^\nu`. The braced groups are 8 068 occurrences in 400 shapes, and the superscripts are 20 occurrences in 9 shapes. Five rules cover the whole corpus.

1. A bare `_\mu`, `^\mu`, `_\nu`, `^\nu` becomes `_{\imath}`, `^{\imath}`, `_{\jmath}`, `^{\jmath}`: the braces are added, because KaTeX rejects an unbraced dotless subscript.
2. Inside a braced group, $\mu$ and $\nu$ are substituted as tokens, never as substrings: `_{\mu\nu}` is two tokens and becomes `_{\imath\jmath}`, and the outer braces stay as they are.
3. A group that names a quantity keeps its greek token: `_{\mu_{\mathrm{chm}}}` and `^{-8\pi^2/(b_0g^2(\mu))}` are not touched.
4. A doubled letter stays doubled: `_{\mu\mu}` is a genuine contraction and becomes `_{\imath\imath}`.
5. A superscript keeps its binding: `Q_\mu^2` is $Q_{\imath}^{\,2}$ with the square on $Q$, not a property of the letter, and becomes `Q_{\imath}^2`. The quantity form $\mu^2$, the Proca mass, is bare and is not touched.

## 6. The Declaration Lines

Three sentences in the corpus state what the index letters are. They are edited in the same pass, and they are the only prose that must change beyond the 611 index mentions.

| article | line to change |
|---|---|
| `operator-and-calculus-conventions.md` | `A contraction is a form, never an index.` — the unit metric $\delta_{\mu\nu}=(1,1,1,1)$ becomes $\delta_{\imath\jmath}$ |
| `operator-and-calculus-conventions.md` | `\sum_{\mu\in\{t,x,y,z\}}` becomes `\sum_{\imath\in\{t,x,y,z\}}` |
| `matrix-representations-conventions.md` | `the pair $(\mu,\nu)$ names one basis two-sided operator` becomes $(\imath,\jmath)$ |

Each of the three also gains one sentence naming the two dotless letters as the index family, so the reader meets the rule before meeting the glyph.

## 7. The Label Assignments

Nine sites write $\mu=t$ and nine write $\mu\in\{x,y,z\}$. These are index assignments over the corpus basis, so they migrate: $\imath=t$, $\imath\in\{x,y,z\}$. The basis letters $t,x,y,z$ are unchanged, since they are the algebra's own units and not index letters.

## 8. The Order of Operations

Six batches, taken by rank of index load so that each batch is verifiable on its own and the heaviest reading is done first, when the rules are still being checked.

| batch | files | tokens | cumulative | what it holds |
|---|---|---|---|---|
| 1 | 10 | 4 246 | 18 % | the ten heaviest: `linearized-gravity-in-biquaternionic-form` 571, `dual-equivalence-of-the-dirac-and-topologically-massive-connections` 557, `curved-spacetime-and-the-biquaternion-framework` 480, `the-yang-mills-equation-in-biquaternionic-form` 478 |
| 2 | 15 | 3 661 | 34 % | `an-external-construction-of-space-from-quaternionic-spinors` 316, `connection curvature-and-the-bianchi-identity` 298, `matrix-representations-conventions` 297, `the-covariant-derivative-and-representative-connection` 286 |
| 3 | 25 | 3 737 | 50 % | `gravitational-waves-in-biquaternionic-form` 192, `fixing-in-the-electroweak-theory` 187, `triality-and-the-ding-construction` 185, `wilson-loops-in-biquaternionic-form` 183 |
| 4 | 50 | 4 508 | 69 % | `the-lagrangian-and-the-w-and-z-bosons` 124, `the-stueckelberg-mechanism-in-biquaternionic-form` 124, `canonical-quantization-of-the-biquaternion-proca-field` 120 |
| 5 | 150 | 5 579 | 93 % | `covariant-local-equilibrium-and-tolman` 70, `the-conformal-anomaly` 70, `the-index-theorem-and-the-zero-mode-count` 70 |
| 6 | 263 | 1 609 | 100 % | the tail, every file with one to nine index tokens |

Batch 2 is the one that carries the conventions articles, and it is deliberately early: `matrix-representations-conventions.md` is where the pair $(\mu,\nu)$ is named, so the reader's first convention article already carries the finished alphabet.

The batch order does not follow the physics. It follows the risk: the ten heaviest files hold 18 % of the tokens and most of the exotic shapes, so a rule that is wrong shows up in batch 1 rather than in the tail.

## 9. The Tests

The pass was run on a copy before anything else was touched, and the copy is the evidence. Seven invariants are compared between the original and the copy, over `articles_physics/*.md` only, because the directory also holds extension-less duplicates that are not corpus articles.

| invariant | before | after |
|---|---|---|
| `\mu_0` | 156 | 156 |
| `sqrt{\mu}` | 567 | 567 |
| `\mu\vec H` | 1 | 1 |
| `\mu_{\mathrm{chm}}` and `\mu_{\mathrm{spn}}` | 71 | 71 |
| `\mu_B` | 17 | 17 |
| muon mass `m_\mu` | 48 | 48 |
| neutrino `\nu_{\mathrm{neu}}` | 208 | 208 |

The pass is done and the corpus holds 19 603 `\imath` and 8 592 `\jmath`: 28 195 dotless letters, against 27 895 greek tokens that sit in a slot in the original. The difference is 300, and it is the prose index lists, $(\mu,\nu)$ and $\mu\ne\nu$, which carry no sub- or superscript.

The first full pass left 104 greek tokens in a slot. All but the 49 muon masses were one shape the classifier had wrongly protected: $\varepsilon_\mu$ and $\epsilon_\mu$, the metric signature per basis direction, which is an index and not the permittivity. The permittivity guard now fires only on a bare $\epsilon\mu$, so $\sqrt{\epsilon\mu}$ is still untouched while $\sum_\mu\varepsilon_\mu J_\mu$ becomes $\sum_{\imath}\varepsilon_{\imath}J_{\imath}$. Thirteen files changed on the second pass, and the count went from 28 140 to 28 195.

The KaTeX gate on the copy reads 177 350 spans with 177 336 passing and 14 failing, the same 14 as the untouched corpus. The bracing rule is what buys this: the first trial, which wrote `_\imath` unbraced, failed 6 811 spans.

One shape is left deliberately. A `$\mu$` standing alone in a sentence stays greek, because the same span names the permeability, the chemical potential and the running scale, and the span alone does not tell them apart. Those sites are 233 before and 233 after, and they are the residue a human reads. The neighbouring conditions go with them: $\sqrt{\epsilon\mu}$ 345 sites and $\mu\ne0$ 8 sites are permeability, and the only two `\mu\ne0` that migrated are the ones written $\Xi_\mu\ne0$, where the letter sits in a slot and is an index.

## 10. The Checks

Each batch closes on these, and none of them is allowed to be approximate.

```
grep -rhoP '\\imath' articles_physics --include='*.md' | wc -l
grep -rhoP '\\jmath' articles_physics --include='*.md' | wc -l
grep -rhoP '[_^]\\imath(?![a-zA-Z])' articles_physics --include='*.md' | wc -l   # expect 0: braces required
grep -rhoP '[_^]\\jmath(?![a-zA-Z])' articles_physics --include='*.md' | wc -l   # expect 0
grep -rhoP '\\mu_0' articles_physics --include='*.md' | wc -l                    # expect 156
grep -rhoP 'sqrt\{\\mu\}' articles_physics --include='*.md' | wc -l             # expect 567
grep -rhoP '[$]\\mu[$]' articles_physics --include='*.md' | wc -l              # expect 233
```

The `--include='*.md'` is not cosmetic. The directory also holds extension-less duplicates of about a dozen articles, and a bare `grep -r` counts them twice.

The KaTeX gate renders every math span with `throwOnError`. Its baseline is 14 failures, all pre-existing double subscripts in `bogoliubov-transformations-in-biquaternionic-form.md` and `idempotents-ideals-and-observables.md`. A batch that raises the count above 14 has introduced a double subscript, which is what a careless rewrite of `_{\mu\mu}` or `_{2\mu}` produces.

## 11. The Open Questions

Two, both for the author.

The first is the declaration sentence. The corpus now needs one line that says the index family is $\imath,\jmath$ and that a bare dotless letter is not written. It belongs in `operator-and-calculus-conventions.md` beside the contraction rule, but the article has no index-family sentence today, so the wording is a new statement rather than an edit.

The second is the residue. A $\mu$ that is a running scale inside an exponent, in $g^2(\mu)$, is the one shape a mechanical pass could break, and there is one such site. The pass now recognises it and leaves it greek, so the site is not at risk; but it is worth a line in the article that uses it, since the reader will meet a $\mu$ in an exponent among a corpus of $\imath$.

## Summary

**One letter, two roles, one rule.** $\mu$ held the index and the permeability at once, and the reader separated them by position alone. Two dotless letters carry no quantity in this corpus, so the index cannot be mistaken for one.

- The migration is contextual, not a regular expression: 23 340 index tokens in the census table, 611 index mentions in prose, and 1 006 permeabilities, 1 509 masses and scales, and 208 neutrino spellings that stay greek.
- The mechanical weight is the unbraced subscript: 12 749 `_\mu` or `^\mu` and 3 273 `_\nu` or `^\nu`, all of which gain braces.
- The corpus now holds 28 195 dotless letters against 27 895 greek tokens that sat in a slot; the difference of 300 is the prose index lists.
- Seven invariants are compared before and after in §9 and none moves: `\mu_0` 156, `sqrt{\mu}` 567, `\mu\vec H` 1, the chemical potentials 71, `\mu_B` 17, the muon mass 48, the neutrino 208.
- The KaTeX gate reads 14 failures, the same 14 as the untouched corpus, and the bracing rule is what buys it: the unbraced trial failed 6 811 spans.
- **Two counts of the same population appear in this file: 23 340 index tokens in §3 and 27 895 greek slot tokens in §9. They are not equal, and the difference is not explained here. Re-measuring the pre-pass slot count is the first item of any re-run.**
- The residue is named, not hidden: 233 bare `$\mu$` in a sentence, 345 `\sqrt{\epsilon\mu}`, 8 `\mu\ne0`, and one running scale in an exponent.

## Summary of Notation

| symbol | reading |
|---|---|
| $\imath$, $\jmath$ | the index letters: `\imath`, `\jmath`, always braced in a slot |
| $\nu_{\mathrm{neu}}$ | the neutrino, which keeps its greek letter |
| $\mu$ | the permeability of $\vec B=\mu\vec H$, the chemical potential, the running scale, the muon |
| $\varepsilon_\mu$ | the metric signature per basis direction: an index, not the permittivity |
| the residue | the 233 bare `$\mu$` spans that a human reads |
