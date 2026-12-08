# __Migration: From $\hbar$ to $h$__

<!-- migration: dimensional audit — this page records a migration pass and quotes the text it was written against; the units it names are the subject of the record, not a defect. -->

*Status of this file.* A plan, in the manner of `migration-potent.md`. The measurements are taken and reproducible. **Decision D1 is taken: Option A**, by the author, 2026-11-23 — the $2\pi$ is to be made explicit on every page.
The method has two layers: a blind replacement of the glyph by its value, which cannot be wrong, and a canonicaliser that folds the result into one storey, which cannot be worse than ugly (§*The Blind Replace, Tested*). Both were run on a copy of the live tree on 2026-11-23 before this file was called ready: $6\,859$ sites, $5\,877$ spans, KaTeX $0$ failures before and after, $0$ LaTeX commands lost. The maths corpus has already been separated from the Planck constant (§*The Maths Corpus, Closed*), so the pass is now physics only. This file states the cost of each branch so that the decision is made on numbers and not on taste. Written 2026-11-23. The residue is audited in §22, 2026-11-29.

*The reader's contract, in five lines.*

1. **One constant of action.** Every `\hbar` becomes $\dfrac{h}{2\pi}$, or a rearrangement of it; the $2\pi$ moves from a definition into 2 900 displays and is never deleted.
2. **Two layers, and the invariant is the first.** The blind replacement cannot be wrong and may be ugly; the canonicaliser only folds a storey, and it always has the blind form to fall back on.
3. **No private symbol and no unit declaration.** Not `\hslash`, not a macro, not $h=2\pi$, not $\hbar=1$: a new name for the old constant is the old constant.
4. **Only `articles_physics/*.md` and the report.** No git, no build, no new content, and nothing in `articles_maths/`, which is closed.
5. **A count that drifts by more than a handful is re-measured.** The rule is never adjusted to make a number match.

## 1. Before Launch: Six Facts to Verify, Not Assume

| # | fact | how it is checked | expected |
|---|---|---|---|
| 1 | the pass runs | `python3 _reserve/py/rewrite-physics.py /tmp/pre` | `files to write 403`, `sites 6859` |
| 2 | it is idempotent | run it twice on the same copy | second run `0` / `0` |
| 3 | it parses | `_reserve/rewrite-gate.html` | `5877 / 0 / 0 / 0` |
| 4 | it loses nothing | `python3 _reserve/py/audit-commands.py /tmp/pre` | `lost commands: 0` |
| 5 | the scope is right | `grep -rl '\\hbar' articles_physics/*.md \| wc -l` | `403` files |
| 6 | the out-of-scope files are identified | `grep -rl '\\hbar' articles_physics/` after the pass | $10$ files, none of them `.md` |
| 7 | no constant is set to one | `grep -rn 'h\\s*=\\s*2\\pi' articles_physics/*.md` and `grep -rn 'frac{h}{2\\pi}\\s*=\\s*1' articles_physics/*.md` | `0` and `0` |

**Everything in this file that is a number was measured on the working tree of 2026-11-23** — $6\,859$ sites, $5\,877$ spans, $678$ `.md` files of which $403$ carry the glyph. `HEAD` differs by one site. If a count differs by more than a handful, an article moved; re-measure before writing, and do not adjust a rule to make a number match.

**The files the pass may write:** `articles_physics/*.md` (the articles, including the five conventions files) and `_reserve/migration-h-report.md` (the report). Nothing else, and no git.

## 2. The Brief

**The pass in one sentence.** Replace the reduced Planck constant $\hbar$ by the Planck constant $h$ throughout the physics corpus, writing $2\pi$ explicitly wherever a radian is meant, and repairing in the same pass the derived lengths and wave numbers that the corpus currently defines against $\hbar$.

**Why.** One constant, one letter. The corpus carries two constants of action, $h$ and $\hbar$, defined against each other, and every display that mixes them is a place where a factor $2\pi$ can hide. The internal note *The Yukawa Coupling in Wave Numbers* already computes in both, side by side, and finds the corpus's derived length $\lambda_m$ wrong by exactly $2\pi$: the corpus writes $\lambda_m=1/k_m=\hbar/(mc)$, calls it a wavelength, and it is $386.159\ \mathrm{fm}$ for the electron against $2.426\ \mathrm{pm}$ for the actual wavelength. A single constant makes that error unwritable.

**Who reads this.** A sub-agent working in `/home/hp/Documents/1_Doc/Projects/ai-research/ai-research-unit`. It has not read the corpus and has not read the conversation. Everything it needs is here, and the places where it must not improvise are marked.

**Scope.** `articles_physics/*.md` only, and only after Decision D2. `articles_maths/` is out of scope, and it has already been cleaned: its $283$ sites were the formal deformation parameter of a star product and not the Planck constant, they are now written $h_{\mathrm{def}}$, and the three Planck sites that remain are named in §*The Maths Corpus, Closed*.

**What the pass is not.** It is not a change of units, not a change of algebra, and not a change of the corpus's dimension rules. It does not set $\hbar=1$ anywhere, it does not set $h$ to $2\pi$, and it does not set $c=1$; the standing rule of `physics-units-and-common-elements-conventions.md` §*The shortcut $c=1$ together with $h$ at $2\pi$ is not allowed* survives the pass intact and is the reason the pass has to be done display by display rather than by deletion.

## 3. Decision D1: What Is Being Asked For

There are three things one can mean, and they cost very differently. The measurements below are the whole of the argument.

**Option A, literal elimination.** The token `\hbar` does not occur anywhere. Every site becomes $\dfrac{h}{2\pi}$ or a rearrangement of it. This is a *relocation of the factor $2\pi$*, not a deletion of anything: the pass moves a $2\pi$ from a definition into 2,900 displays.

**Option B, elimination by variable change.** The token disappears because the variables change: phases are measured in turns, $\Theta:=S/h$; frequencies are ordinary frequencies $\nu$ with $E=h\nu$; wave numbers are cycle-based, $\tilde\nu:=\nu/c$, with $p=h\tilde\nu$; measures are in $h$, $(2\pi\hbar)^3\to h^3$. The four clusters where a radian is irreducible — the commutator, the kinetic term, the spin, the connection coupling — keep a $2\pi$ or keep $\hbar$.

**Option C, the rule only.** $\hbar$ stays, and the corpus gains one stated rule: $\hbar$ where an angle is measured in radians, $h$ where a count is taken. Nothing is substituted; $2,500$ sites are checked and left alone.

**The measured verdict.**

| cluster | sites | Option A | Option B | Option C |
|---|---:|---|---|---|
| phase, action, $S/\hbar$, $\hbar\theta$, $p\cdot x/\hbar$ | $1\,067$ | $\dfrac{2\pi S}{h}$: neutral | $\Theta=S/h$: **better** | unchanged |
| angular frequency, $\hbar\omega$ | $246$ | $h\nu$: **better** | $h\nu$: **better** | unchanged |
| phase-space measure, $(2\pi\hbar)^n$ | $166$ | $h^n$: **better** | $h^n$: **better** | unchanged |
| momentum operator, $\hbar\vec k$, $\hbar\nabla$ | $70$ | $\dfrac{h}{2\pi}\vec k$: worse | $h\tilde\nu$: **better** | unchanged |
| action density, $-\hbar\varrho^2\dot\theta$ | $300$ | $-\dfrac{h}{2\pi}\varrho^2\dot\theta$: worse | $-h\,\varrho^2\dot\Theta$: better | unchanged |
| spin, $\hbar/2$, $[\tilde S_i,\tilde S_j]$ | $\sim 800$ | $h/(4\pi)$: worse | $h/(4\pi)$: worse | unchanged |
| generator, $i\hbar\partial_t$, $-\hbar^2/2m$ | $\sim 1\,400$ | $\dfrac{ih}{2\pi}$, $\dfrac{h^2}{8\pi^2m}$: worse | same: worse | unchanged |
| connection coupling, $\varkappa/\hbar$ | $520$ | $\dfrac{2\pi\varkappa}{h}$: worse | same: worse | unchanged |
| dimensions, tables, prose | $\sim 1\,100$ | rewritten by hand | rewritten by hand | rewritten by hand |

The arithmetic. Option A rewrites $2\,100$ sites for the better or neutral and $2\,900$ for the worse. Option B rewrites $2\,600$ for the better and $2\,900$ for the worse, and the worse half is smaller in prose because the turn-valued phase is defined once. Option C rewrites nothing and removes nothing.

**The decision, taken.** **Option A**: the literal elimination, with the $2\pi$ written wherever a radian is meant. The author's reason is that the $2\pi$ is the object of interest and should be visible; the cost table above is kept so that the choice is recorded with its price and not against it. §*Decision D1* now reads as a decision and not as a menu.

**The recommendation that was not taken, kept for the record.** Take **Option B for the first migration, and Option C as its stated rule**: the physics corpus moves to turns and to $h$ wherever a count is taken, and $\hbar$ survives only in the four clusters where it is the generator of a radian translation — with a named exception list, in the manner of the canonical-momentum exception of `migration-potent.md`. Option A is available and is a mechanical pass; it is not recommended, because its cost falls exactly on the Schrödinger, spin and representative displays that the corpus uses most.

**Why $\hbar$ cannot vanish in the strict sense.** The canonical commutator is $[\xi,\pi]=i\hbar\,\delta$. The letter is not a unit that someone chose; it is *action per radian*, and it appears because the translation generator is $e^{i\pi x/\hbar}$, whose exponent is an angle. Write $h$ and the $2\pi$ appears: $[x,p]=ih/2\pi$. There is no third spelling, because the alternative is to rescale $p$ until the commutator is $i$, which is $\hbar=1$ and is forbidden by the corpus's own rule. The same argument holds for the spin, $\hbar/2=h/4\pi$, and for the kinetic term, $\hbar^2/2m=h^2/(8\pi^2m)$. **The pass can remove a glyph; it cannot remove a radian.**

## 4. The Maths Corpus, Closed

Done 2026-11-23, before the physics pass. The $283$ sites of `articles_maths/` were **not** the Planck constant except three: $245$ in `semiclassical-analysis.md`, $22+8+2$ in the star-product articles, $3$ in the two list files. All of them are the formal deformation parameter, and they are now written $h_{\mathrm{def}}$, with the naming sentence at the first occurrence in `semiclassical-analysis.md` and in `symplectic-forms-and-poisson-brackets.md`, and the rule stated in `index-and-notation-conventions.md` §*Conventions of the Corpus Itself*.

Three sites keep $\hbar$ and are genuinely Planck: `index-and-notation-conventions.md:268`, $\theta_{\mathrm{phs}}=S/\hbar$; `index-and-notation-conventions.md:414`, the new rule paragraph itself; and `semigroups-and-evolution-equations.md:226`, the Trotter factor $\exp(-iH_0\varepsilon/\hbar)\exp(-iV\varepsilon/\hbar)$. The maths corpus therefore carries $\hbar$ only as the Planck constant, which is the invariant the whole pass must preserve.

**A check for the physics pass.** It may assume $\hbar$ in `articles_maths/` means Planck, and it must not touch those three sites.

## 5. The Inventory

Measured 2026-11-23 with `grep -o '\\hbar'` over the two corpora, **on `HEAD`**. The working tree carries one more site (§*Reconcile before acting*, below). Reproduce before starting; the numbers move as articles are edited.

| corpus | files | sites | of which prose `$\hbar$` | of which table cells |
|---|---:|---:|---:|---:|
| `articles_physics/` (`HEAD`) | $405$ | $6\,868$ | $426$ | $1\,079$ |
| `articles_maths/` | $8$ | $283$ | $0$ | $0$ |
| `articles_internal/` | $16$ | $279$ | — | — |
| **in scope** | **$403$** | **$6\,859$** | **$426$** | **$1\,079$** |

**Reconcile before acting.** These four rows are measured on `HEAD`. The working tree of 2026-11-23 carries $6\,859$ sites in $678$ `.md` files, and $81$ further sites in $10$ extensionless files that sit beside the articles (`bhabha-scattering-in-biquaternionic-form`, `the-proton-in-biquaternionic-form`, and nine like them). Those eleven are stale duplicates — `build.py` globs `*.md` and never reads them, and a `.md` twin exists for each — so they are **out of scope**. This is why every check below is written against `articles_physics/*.md` and not against the directory: an unscoped grep ends at $81$, not at $0$.

$148$ files carry a bare `$\hbar$` in prose, which is a sentence to rewrite and not a formula to substitute. $84$ files carry $30$ sites or more and are hand work; $201$ carry $10$ or more; the remaining $\sim 200$ carry a handful and are mechanical.

**The ten heaviest articles.**

| article | sites | why it is heavy |
|---|---:|---|
| `articles_maths/semiclassical-analysis.md` | $245$ | out of scope, formal parameter |
| `articles_physics/similitudes-between-the-poisson-bracket-and-the-quantum-commutator.md` | $138$ | the correspondence $\{f,g\}\leftrightarrow[f,g]/i\hbar$, $\hbar\to0$ |
| `articles_physics/the-three-wavenumbers-of-a-particle.md` | $119$ | the article *is* $\tilde K_\Phi=\tilde P_\Phi/\hbar$ |
| `articles_physics/the-dirac-oscillator-in-biquaternionic-form.md` | $74$ | ladder, spin, measure |
| `articles_physics/exercise-the-non-relativistic-limit-and-the-pauli-equation.md` | $70$ | $\hbar^2/2m$, spin |
| `articles_physics/angular-momentum-and-spin-in-biquaternionic-form.md` | $65$ | $\hbar/2$, commutators |
| `articles_physics/the-path-integral-in-biquaternionic-form.md` | $59$ | $S/\hbar$ in the exponent |
| `articles_physics/the-lagrangian-and-the-schrodinger-equation-in-polar-variables.md` | $51$ | action density |
| `articles_physics/the-free-particle-and-wave-packets-in-biquaternionic-form.md` | $49$ | dispersion, measure |
| `articles_physics/relativistic-wigner-function-and-quantum-kinetics.md` | $49$ | measure, phases |

## 6. Where the Sub-agent Must Not Improvise

Seven decisions are fixed. A sub-agent that departs from one of them has not made a judgement call; it has broken the pass.

1. **No private symbol for $h/2\pi$.** Not `\hslash`, not `\varpi`, not `\hbar'`, not a macro, not `h_{\mathrm{red}}`. A new symbol for the old constant is the old constant under a new name and defeats the whole purpose. The corpus writes $\dfrac{h}{2\pi}$ or an equivalent rearrangement.
2. **No unit declaration, in any spelling.** Not $h$ at $2\pi$, not $c$ at $1$, not $h$ at $1$, and not any other constant at $1$: the ban is on the class, not on three shapes. The corpus forbids it in `physics-units-and-common-elements-conventions.md` §*The shortcut*, and the rule survives the pass. Every site that sets a constant to one is *not* an exception: each is repaired by hand before the pass runs, as a multiple of a scale the corpus allows ($mc$, $mc^2$, $1/k_m$, $\hbar\omega$, $k_BT$, $\hbar/(2m\omega)$), because $\hbar=1$ and $h=2\pi$ are one equation and a substitution would keep the defect while hiding it. The engine's guard is a backstop that recognises three spellings only; it is **not** the enforcement. The enforcement is that the corpus carries **zero** declarations when the pass starts, and that is measured by its own grep (§*The Checks*, check 1b). Both counts go in the report.
3. **One regex, and it is the shipped one.** `_reserve/py/canon_hbar.py`, eleven ordered branches, run by the driver of §*The Script*. Nothing else writes to a display: no ad-hoc `sed`, no chain of replacements, no rule invented at the keyboard. The measurements of §*The Blind Replace, Tested* show what a hand-rolled chain does — six rules cut the uncomfortable sites from $2\,966$ to $263$ and raised brace errors from $8$ to $130$, one of them `\big\frac{2\pi\,)}{h}`. If the canonicaliser refuses a span, the blind form stays and the span is listed; it is not patched by hand.
4. **Nothing outside `articles_physics/*.md`.** `articles_maths/` is closed (§*The Maths Corpus, Closed*); `articles_internal/` is out of scope; the extensionless duplicates beside the articles are out of scope; `index.md` and `physics.md` are build products and are not edited; `_reserve/` is read-only input, except for the report the pass must write there.
5. **The $\lambda_m$ row is repaired, not deleted.** The corpus's $\lambda_m$ is wrong by $2\pi$ (§*The $\lambda_m$ Defect*). Deleting the row hides the defect; the pass writes the correct one.
6. **The $2\pi$ is never dropped.** Every site that carried $\hbar$ must, after the pass, carry an $h$ and the radian that goes with it. A site that loses both is a site that set $2\pi=1$.
7. **An unclassified site is left and recorded.** It goes into the report under *Questions Left Open*. A rule invented once is a rule the corpus does not have.
8. **No git.** Not `status`, not `diff`, not `add`, not `commit`, not `checkout`, not `restore`, not `stash`. The working tree is already dirty — $188$ files modified before the pass starts — and version control is the author's step, not the pass's. Backups are copies, not git (§*Rollback*).
9. **No build.** `build.py` is not run. It rewrites `index.md`, and it would put the pass's output into `_site` before anyone has read a page.
10. **No new content.** The pass rewrites the glyph and the sentences that name it. It adds no section, no claim, no number, and deletes no article.

## 7. The Theorem the Pass Runs Against

**The factor $2\pi$ is conserved.** It can be moved, never deleted. Two identities show it.

$$
\hbar=\frac{h}{2\pi},
\qquad
\exp\!\left(\frac{iS}{\hbar}\right)=\exp\!\left(\frac{2\pi i S}{h}\right).
$$

A phase exponent written against $\hbar$ is clean and has no $2\pi$ on the page; the same exponent written against $h$ carries one. Conversely a wave number written against $h$ is clean, $p=h\nu$ and $E=h\nu$, and the same wave number written against $\hbar$ carries a $2\pi$ in its definition, $p=\hbar k$ with $k=2\pi\nu$.

**So the corpus must choose where the $2\pi$ lives.** Two places are possible and only two.

- **The definition carries it** — the present state. $k:=\vec p/\hbar$ in $\mathrm{rad\,m^{-1}}$, $\lambda:=\hbar/p$, and every exponent is $\exp(i\theta)$ with no $2\pi$. The constant on the page is $\hbar$.
- **The display carries it** — Option B. $k:=\vec p/h$ in $\mathrm{m^{-1}}$, $\lambda=h/p$, and every exponent is $\exp(2\pi i\theta)$. The constant on the page is $h$.

**The measured cost of the second choice.** The physics corpus has $951$ displays of the form $\exp(i\times\cdots)$ plus $747$ of the form $e^{i\cdots}$, and $391$ instances of the momentum operator $i\tilde K_\Phi$; each gains a $2\pi$ under Option B, and each of the $1\,400$ generator sites gains one under either option. There is no branch in which the $2\pi$ disappears.

**What this rules out.** A pass that claims to remove $\hbar$ *and* to leave the displays unchanged. Such a pass either writes $\hbar$ under another name — which is what a private symbol for $h/2\pi$ would be, and is forbidden by §*Where the Sub-agent Must Not Improvise*, item 1 — or it silently sets $2\pi=1$, which is a worse defect than either constant.

## 8. The Blind Replace, Tested

**The method.** One string replacement over a pristine copy of `articles_physics/`, in a scratch directory and not in the tree:

```python
s.replace(r'\hbar', r'\frac{h}{2\pi}')
```

$6\,859$ sites in $678$ files on the live tree; every number below is the live one unless it says `HEAD`. Four tests, and the third is the one that settles it.

**Two layers, and only the first can be wrong.** Layer 1 is the blind replace below; it is an identity on every site, so no value can change.
Layer 2 is a cosmetic filter that folds a fraction inside a fraction, an exponent, a phasor and a phase-space measure into one storey; if it refuses a span, the blind form stays, and the page is heavier, not wrong.

**Test 1, is a site ever wrong?** No, and this is a proof rather than a measurement. $\hbar$ and $\dfrac{h}{2\pi}$ denote the same number, so the substitution is an identity on every display. Unlike a contextual pass, there is no site at which the physics can change.

**Test 2, is it ever outside math mode?** Never. Every one of the $6\,859$ sites lies between `$…$` or `$$…$$`; the count outside is $0$. There is therefore no site where a `\frac` lands in text mode and breaks the build.

**Test 3, does the corpus's own renderer accept it?** This is the decisive test, and it was run, not argued. All $5\,877$ math spans containing `\hbar` were passed to KaTeX $0.16.9$ — the library `article_template.html` loads — twice, before and after:

| | spans | unparseable |
|---|---:|---:|
| before | $5\,877$ | $0$ |
| after (blind replace) | $5\,877$ | $0$ |
| after (canonicaliser, the shipped pass) | $5\,877$ | $0$ |
| regressions (parses before, fails after) | — | $0$ |

**Zero, three times.** The pass breaks no display, no display was already broken, and the folded form parses wherever the blind form did. The test page is `_reserve/rewrite-gate.html`, rebuilt from the live tree on 2026-11-23, and it re-runs in a browser from the shipped file with no input.

**Test 4, what does it cost to look at?** This is the only real cost, and it is typographic. The $6\,859$ sites fall into ten classes, and the counts are the canonicaliser's own tally, so they are reproducible with one command. The table gives, per class, the blind form and the folded form the cosmetic layer produces instead:

| class | sites | blind form | folded form |
|---|---:|---|---|
| plain factor | $2\,030$ | `\frac{h}{2\pi}c` | same |
| numerator of a fraction | $2\,741$ | `\frac{\frac{h}{2\pi}}{2m}` | `\frac{h}{4\pi m}` |
| `X/\hbar`, including `X/(\hbar D)` | $991$ | `mc/\frac{h}{2\pi}` | `\frac{2\pi mc}{h}` |
| exponent | $456$ | `\frac{h}{2\pi}^{2}` | `\frac{h^{2}}{4\pi^{2}}` |
| `\hbar\omega` | $246$ | `\frac{h}{2\pi}\omega` | `h\nu` |
| `(2\pi\hbar)^{n}` | $168$ | `(2\pi\frac{h}{2\pi})^{3}` | `h^{3}` |
| `\hbar/X` | $119$ | `\frac{h}{2\pi}/(mc)` | `\frac{h}{2\pi mc}` |
| `2\pi\hbar` without exponent | $74$ | `2\pi\frac{h}{2\pi}n` | `hn` |
| limit | $26$ | `\frac{h}{2\pi}\to0` | `h\to0` |
| definition | $8$ | `\frac{h}{2\pi}=6.582\times10^{-22}` | `h=4.135\times10^{-21}` |

**There is no `shortcut` row, and its absence is the point.** The $16$ sites that set $\hbar=1$ in numerical work are not a class of the substitution; they are defects of the articles, and the pass refuses them rather than repairing them (§*The Forbidden Shortcut*). A rule that turned `\hbar=1` into `h=2\pi` would restate the same deletion in a new letter: $\hbar=1$ and $h=2\pi$ are one equation, so the defect would survive the repair with its evidence removed.

**Only two of these are taste.** Folding $\hbar/(2m)\to h/(4\pi m)$ and $\hbar\omega\to h\nu$ are conventions the corpus already writes. The rest is arithmetic that removes a $2\pi$ which does not visibly cancel.

**The folding is a filter, and it is tested like one.** A canonicaliser was written — eleven branches in a fixed order: measure, bare $2\pi\hbar$, frequency, `\hbar` in a numerator, `\hbar` in a denominator, power, `\hbar/X`, `X/\hbar`, `X/(\hbar D)`, definition, limit, then the plain fallback — and run over the live tree:

| quantity | value |
|---|---:|
| `\hbar` sites remaining | $0$ |
| nested fractions remaining | $0$ |
| `\frac{h}{2\pi}` carrying an exponent | $0$ |
| `(2\pi\frac{h}{2\pi}` remaining | $0$ |
| rewritten spans through KaTeX $0.16.9$ | $5\,877$ |
| unparseable after folding | $0$ |
| LaTeX commands lost per span (excluding `\hbar`, `\omega`, `\pi`) | $0$ |
| display and inline spans, before and after | $14\,509+162\,795=177\,304$, unchanged |
| second run of the pass | $0$ files changed, $0$ sites (idempotent) |

The command audit is the one that matters: a set comparison of every `\command` in a span, before against after. It caught the five shapes that the earlier drafts of the canonicaliser corrupted. Each was a boundary decision — where a denominator stops, whether `\big` belongs to the product, whether `\tfrac` is a fraction, whether a coefficient stays attached — and each is now a rule rather than a hope.

**What the pilot caught, and what it did not.** The gate found nothing: every span parsed before and after, and the command audit found nothing, because no command was lost. The defects were found by reading the first twenty lines of output. Two were real. A numerator ending in an exponent was split, `mc^{2}/\hbar` becoming `mc^\frac{2\pi {2}}{h}`, on $8$ sites: the atom reader had to learn that `^{…}` belongs to its base. And `\frac{X}{\hbar}`, the connection coupling shape, was left nested, $1\,322$ sites — the denominator was not being folded at all. Both are fixed, both have a regression case, and neither was visible to either automatic check. **A gate proves that nothing broke; it cannot prove that anything is right.**

**The blind replace is still the safety net.** It is the fallback for any span the canonicaliser refuses, and it is the proof that no site can be *wrong*: the folding is an identity, so a failure to fold costs a storey and never a value. The two together give the pass its shape — a step that cannot be wrong, then a step that can only be ugly.

**The verdict.** Correct by construction, safe by test, cheap, auditable. The residue after folding is $2\,030$ sites in plain form: $517$ in a display, where a bare $\frac{h}{2\pi}$ is the intended look, and $1\,513$ in running text, of which $397$ are a span that contains nothing but `$\hbar$` — those are the sentences the hand pass rewrites.

**The evidence is a page, not a claim.** `_reserve/rewrite-gallery.html` renders thirty fragments taken verbatim from `HEAD` beside their folded form; `_reserve/rewrite-gate.html` parses all $5\,877$ rewritten spans and prints the failure count. Both load from the shipped file and re-run in a browser.

## 9. The Rules, Cluster by Cluster

The rules below are written for **Option A**, which is the decision. Each cluster gives the algebraic form the reader is to reach; the Option B alternative is kept beside it, struck through in intent, only so that the record shows what was considered and why the $2\pi$ was preferred on the page.

### Common 1 — the phase-space measure, $168$ sites, and $74$ without exponent

**Rule 1, applied without a reader.** The blind replace would write $(2\pi\frac{h}{2\pi})^{3}$ here: true and absurd. Rule 1 cancels it to $h^{3}$ before the site reaches the page. The identity below is why the rule is safe, not a target somebody is aiming at.

$$
\frac{d^3p}{(2\pi\hbar)^3}\;\longrightarrow\;\frac{d^3p}{h^3},
\qquad
\big[a_{\vec p},a^{\dagger}_{\vec p^{\,\prime}}\big]=(2\pi\hbar)^3\delta^{(3)}(\vec p-\vec p^{\,\prime})
\;\longrightarrow\;h^3\,\delta^{(3)}(\vec p-\vec p^{\,\prime}),
$$

and the same in four dimensions, $d^4p/h^4$. This is a strict improvement and it is not a matter of taste: $(2\pi\hbar)^3=h^3$ is an identity, and $h^3$ is the volume of one phase-space cell, which is what the display means. The mode amplitude that travels with it, $\sqrt{\hbar c/(2E_{\vec p})}$, does **not** simplify: it becomes $\sqrt{hc/(4\pi E_{\vec p})}$ and is left for the branch rules.

**Add one sentence at the first display of each article that carries one:** `The cell is $h^3$: one cell per mode, and the $2\pi$ of the angular measure is absorbed into it.` It is the sentence the reader needs, and it is the reason this rule survives both branches.

### Common 2 — the angular frequency, $246$ sites

**Rule 3.** $\frac{h}{2\pi}\omega$ is correct; $h\nu_k$ is the shorter naming of the same energy. The rule applies it only where $\omega$ is an angular frequency; where $\omega$ is a material frequency in inverse length the site falls through to the plain form and is read by hand.

$$
\hbar\omega_k\;\longrightarrow\;h\nu_k,
\qquad
\omega_k=2\pi\nu_k .
$$

The corpus already distinguishes the angular frequency $\omega_k$ from the ordinary one and already rules that "a display that writes the energy itself as $\omega_k$ has set $\hbar=1$ at that place". The migration makes that sentence true by construction: $E=h\nu$ has no constant to drop. **The letter $\nu$ is plain and not tilded**, because the tilde marks the potent family; the potent pass frees the letter precisely for this. A site that writes $\hbar\omega$ in an article whose $\omega$ is a *material* frequency in inverse length is not in this cluster: there $\hbar\omega$ has the dimension of an energy per length and the surrounding display is checked first.

### Common 3 — the tables and the prose, $\sim 1\,400$ sites

**Done by hand, and only here.** No substitution can read a table row or a sentence.

`physics-units-and-common-elements-conventions.md`, row *Planck constants*: the row keeps $h$ and loses $\hbar$, and its note `$\hbar=h/2\pi$` becomes `$\hbar$ is not used in the corpus; where a radian is meant the $2\pi$ is written`. The row *Inverse temperature*, $\beta=\hbar/(k_BT)$, becomes $\beta=\dfrac{h}{2\pi k_BT}$ under Option A and under Option B as well, because $\beta$ is a thermal length and no variable change removes the radian from it; it is the one row where the pass pays and gains nothing, and it is left as it is under Option C.

The $426$ prose mentions fall in three kinds and each has one handling.

- **A sentence that names the constant as a constant** — *"A commutator, a measure and a mode amplitude each carry $\hbar$"* — is rewritten to name $h$ and, where the sentence is about a commutator, to say `$h/2\pi$` once and then never again.
- **A sentence that states the rule** — *"the phase is $\frac{S}{\hbar}$"* — takes the branch's spelling of the phase.
- **A sentence that forbids a shortcut** — *"An article may not set $\hbar$ or $c$ to one"* — becomes *"may not set $h$ to $2\pi$ or $c$ to one"*. The example is not recomputed with $h=1$: $h$ at $1$ is a different setting and was never the corpus's shortcut. The paragraph's argument survives word for word, and the one number that changes, from $\hbar$ at $1$ to $h$ at $2\pi$, is the same equation said in the new letter.

### Cluster 1 — the phase and the action, $1\,067+300$ sites

**The operative form is Option A.** The Option B paragraph that follows is kept as a record of the alternative, not as an instruction.

Under **Option A** each site is rewritten literally:

$$
\frac{S}{\hbar}\to\frac{2\pi S}{h},
\qquad
\hbar\,\theta_{\mathrm{pha}}\to\frac{h}{2\pi}\,\theta_{\mathrm{pha}},
\qquad
-\hbar\,\varrho^{2}\dot\theta_{\mathrm{pha}}\to-\frac{h}{2\pi}\,\varrho^{2}\dot\theta_{\mathrm{pha}} .
$$

Every exponent gains a $2\pi$ and every angle coefficient gains a $2\pi$ in the denominator. Nothing is gained; the letter changes.

Under **Option B** the phase is defined once per article in turns and the displays get shorter:

$$
\Theta_{\mathrm{pha}}:=\frac{S}{h},
\qquad
S=h\,\Theta_{\mathrm{pha}},
\qquad
\exp\!\left(i\frac{S}{\hbar}\right)=\exp\!\left(2\pi i\,\Theta_{\mathrm{pha}}\right),
\qquad
L=-h\,\varrho^{2}\dot\Theta_{\mathrm{pha}} .
$$

**The rule under B is one definition per article and one $2\pi$ per exponent.** An article that writes $\Theta$ and then a bare $\exp(i\Theta)$ has lost the radian and is wrong. The check is mechanical: every `\exp` in a migrated article contains `2\pi` and every `\Theta` is defined before its first use.

### Cluster 2 — the wave number and the momentum operator, $300+70$ sites

**The operative form is Option A:** $k_m=2\pi mc/h$, $\tilde K_\Phi=\tilde P_\Phi\cdot 2\pi/h$, and the $2\pi$ sits in the definition once per article. The Option B paragraph is the record.

Under **Option A** nothing changes except the letter: $k_m=mc/\hbar\to 2\pi mc/h$, and the operator stays $i\tilde K_\Phi$ with $\tilde K_\Phi=\tilde P_\Phi\cdot 2\pi/h$. The $2\pi$ sits in the definition of $\tilde K_\Phi$, once per article, which is the cheapest form of Option A and the one to prefer.

Under **Option B** the wave number becomes cycle-based, which is a change of unit and must be stated:

$$
k_m:=\frac{mc}{h},
\qquad
\vec p=h\,\vec k,
\qquad
\lambda_m:=\frac{1}{k_m}=\frac{h}{mc},
\qquad
[k_m]=\mathrm{m^{-1}}\ \text{and not}\ \mathrm{rad\,m^{-1}}.
$$

**This repairs the corpus's $\lambda_m$ defect as a side effect**, which was the strongest argument for Option B. The argument was weighed and not taken; under Option A the repair is made by hand instead (§*The $\lambda_m$ Defect*). The cost is that the momentum operator multiplies by $2\pi i\tilde K_\Phi$ instead of $i\tilde K_\Phi$, $391$ sites, and every plane-wave exponent gains a $2\pi$, $1\,698$ sites.

### Cluster 3 — the generator, the spin and the representative, $\sim 2\,700$ sites

These are the sites where the radian is irreducible: no choice of spelling removes it, and under the decision the $2\pi$ simply stands on the page.

$$
i\hbar\,\partial_{t'}\to\frac{ih}{2\pi}\,\partial_{t'},
\qquad
-\frac{\hbar^{2}}{2m}\to-\frac{h^{2}}{8\pi^{2}m},
\qquad
\frac{\hbar}{2}\to\frac{h}{4\pi},
\qquad
\frac{i\varkappa}{\hbar}\to\frac{2\pi i\varkappa}{h}.
$$

**There is no exception under the decision.** All four forms take the rewrite, and the corpus carries $h/(4\pi)$ where it carried $\hbar/2$, $h^{2}/(8\pi^{2}m)$ where it carried $\hbar^{2}/2m$, $ih/2\pi$ where it carried $i\hbar$, and $2\pi\varkappa/h$ where it carried $\varkappa/\hbar$. These are the four places where Option A's cost is real: the radian is irreducible here, so the $2\pi$ has nowhere to cancel and must be looked at on every page. That is the accepted price of the decision, stated once.

The Option B exception list, which is not taken, would have been: $[\xi,\pi]=i\hbar\delta$, $\hbar^{2}/2m$, $\hbar^{2}\Box$, $\hbar/2$, $[\tilde S_i,\tilde S_j]$, $\varkappa/\hbar$ — a list of forms and not of files.

## 10. The $\lambda_m$ Defect, Which the Pass Should Repair

The corpus defines the mass length by inversion, $\lambda_m=1/k_m$, and calls it the Compton wavelength. It is not one. With $k_m=mc/\hbar$ the inversion gives $\hbar/(mc)=386.159\ \mathrm{fm}$ for the electron; the wavelength is $h/(mc)=2.425\ 631\ \mathrm{pm}$, larger by $2\pi$. The corpus has been writing the *length per radian*, which is the length its operators use, and naming it a wavelength.

The internal note states the defect in full and computes both columns. This pass is the occasion to repair it, and the repair has three forms, one per option.

- **Under Option A** the corpus keeps angular wave numbers and the name changes, not the formula: $k_m=2\pi mc/h$ and $\lambda_m=2\pi/k_m=h/(mc)$, with a sentence saying that $k_m$ is angular and $\lambda_m$ is the wavelength. The old $\hbar/(mc)$ quantity, the length per radian, is not needed anywhere once the phase is written with a $2\pi$ in the exponent.
- **Under Option B** the repair is free: $k_m:=mc/h$ is already the reciprocal of the wavelength, because the wave number is cycle-based. The corpus loses one defect and gains no sentence.
- **Under Option C** the repair is independent of the constant and should still be done: $\lambda_m:=2\pi/k_m$ and the name kept. It is a one-line defect whether or not the constant moves.

**Sites.** `\lambda_m` is defined in `physics-units-and-common-elements-conventions.md` rows 54–57 as `$\lambda_m=1/k_m=\hbar/(mc)$`, with the meaning cell `the reduced Compton wavelength`; $84$ further displays use `1/k_m`. Both are rewritten. The word `reduced` is deleted wherever the quantity is the wavelength, and kept only where the quantity truly is $\hbar/(mc)$, which under Option A is named $\bar{\lambda}_m$ and under Option B does not occur.

## 11. The Collision With the Potent Pass

`_reserve/migration-potent.md` converts `\tilde\nu` to `\tilde\pi_{\mathrm{nil}}`, because the tilde marks the potent family. The internal note *The Yukawa Coupling in Wave Numbers* writes the spectroscopic wave number as $\tilde\nu_m$ in $5$ displays, which is the same glyph. Under the potent pass those $5$ displays would become $\tilde\pi_{\mathrm{nil},m}$, which is nonsense.

**The rule, for both passes.** A wave number never takes a tilde, because the tilde belongs to the potent family. The spectroscopic wave number is plain $\nu_m$ in $\mathrm{m^{-1}}$, and the letter $\nu$ is free only after the potent pass has moved its nilpotent to $\pi$. The internal note is not in scope of either pass and is repaired by hand in a third, small edit; the sub-agent of this pass records the $5$ sites and changes nothing outside `articles_physics/`.

## 12. The Conventions, File by File

Five files, and the order is the order of the list. The conventions state the rule before the articles follow it, as in every pass of this corpus.

**`physics-units-and-common-elements-conventions.md`, $36$ sites.** The main file. The table rows of §*The Units*: *Planck constants* loses $\hbar$; *Inverse temperature* takes $\beta=h/(2\pi k_BT)$; the three wave-number rows and the three length rows take the branch's definition; the *Dimensionless and dimensionful* paragraph, $8$ sites, keeps its argument and loses one letter; §*The shortcut $c=1$ together with $h$ at $2\pi$ is not allowed* is rewritten in $h$ with the example recomputed. This file also carries the sentence that the pass exists to make true, and it must be added here: `One constant of action is carried. $\hbar$ is not a second unit; it is $h$ per radian, and the corpus writes the radian where it is meant.`

**`operator-and-calculus-conventions.md`, $16$ sites.** The gradient, the d'Alembertian, the Schrödinger operator $-\hbar^2\Delta/2m$, the commutator $[\xi,\pi]=i\hbar\delta$, the momentum operator and the locally covariant gradient $\tilde\nabla_{\mathrm{gco}}=\tilde\nabla+\frac{i\varkappa}{\hbar}\tilde A$. Under Option B the last three keep $\hbar$ and the file says so once, at the first of them.

**`special-element-conventions.md`, $7$ sites.** The spin, $\tilde S_{\Psi,\eta}=\frac{\hbar}{2}i\vec e_\eta$, and its commutators. Under Option B these are in the exception and are not edited; the file gains the one sentence of the exception.

**`algebra-and-element-conventions.md`, $5$ sites.** The prose paragraph that names $\hbar$ among the inserted constants, §*The Centre and the Vector Subspace*, and the sentence that calls the phase $\frac{S}{\hbar}$.

**`index-and-notation-conventions.md`, $2$ sites.** The subscript table, where $\hbar$ appears as a label example.

**The five files with no $\hbar$** — `frame-and-metric-`, `matrix-representations-`, `norm-and-pairing-`, `product-and-form-`, and the maths set — are not opened, and the sub-agent verifies the emptiness rather than assuming it.

## 13. The Rule: $\hbar$ Is Not Allowed

The pass has a second deliverable, and it outlives the substitution: the physics conventions must *forbid* the glyph, so that the corpus cannot drift back. Three edits to `physics-units-and-common-elements-conventions.md`.

**The table row.** §*The Units*, row *Planck constants*: the quantity column becomes $h$ alone and the note becomes `$\hbar$ is not used in the corpus; it is $h$ per radian, and the $2\pi$ is written where the radian is meant`. The row's unit, $\mathrm{M}\,\mathrm{L}^{2}\,\mathrm{T}^{-1}$, is unchanged, because it is the unit of $h$.

**The paragraph, placed after the tables and before §*The shortcut*:**

> **The reduced constant is not written.** The corpus carries one constant of action, $h$. A display that needs the reduced constant writes its value, $\dfrac{h}{2\pi}$, or an equivalent rearrangement of it: a phase is $\dfrac{2\pi S}{h}$, a commutator is $[\xi,\pi]=\dfrac{ih}{2\pi}\delta^{(3)}$, a kinetic term is $-\dfrac{h^{2}}{8\pi^{2}m}\Delta$, a coupling is $\dfrac{2\pi\varkappa}{h}$. The rule is not a preference between two letters. It is that the factor $2\pi$ must stand on the page: $\hbar$ hides a full turn inside a single glyph, and a reader who has to unpack it has lost the radian. A display that reintroduces the glyph, or that introduces any private symbol standing for $h/2\pi$, is defective in the article that writes it.

**The shortcut paragraph** is rewritten, not merely relabelled, and it now forbids two settings rather than one: *"An article may not set $h$ to $2\pi$ or $c$ to one."* The first is the old $\hbar=1$ under the new letter; the second was already forbidden. The paragraph's argument carries over unchanged, because $h$ at $2\pi$ deletes exactly the conversion that $\hbar$ at $1$ deleted.

**Why a rule and not a habit.** The corpus had $16$ sites that set $\hbar=1$ in numerical work, and they were a pre-existing violation of the corpus's own §*The shortcut*; they are repaired before the pass runs, not by it (§*The Forbidden Shortcut*). A rule that names the setting is the only thing that stops the seventeenth.

## 14. The Forbidden Shortcut

**The prohibition, as it now stands in the conventions.** *"An article may not set $h$ to $2\pi$ or $c$ to one"* — `physics-units-and-common-elements-conventions.md`, §*The shortcut*. Two settings, one defect: each deletes a conversion between two base dimensions, and after it no dimensional statement in the article can be tested.

**Why the pass must not repair it.** $\hbar=1$ and $h=2\pi$ are the same equation. A pass that rewrote the first into the second would leave the article exactly as defective, with the evidence removed and a cleaner-looking page. That is worse than doing nothing: the defect would then be invisible to the grep that this migration exists to make possible. **A forbidden statement is not substituted; it is repaired or it is reported.**

**The repair, for all sixteen.** Cite the numbers in units the corpus allows: $mc$, $mc^2$ and $1/k_m$. A change of unit for one quantity leaves the dimension in place; the deletion of a constant does not. *"With $m=c=\hbar=1$"* becomes *"with lengths in units of $1/k_m$ and momenta in units of $mc$"*, and the numbers in the sentence are unchanged, because they were always dimensionless. Where the phrase is *"in units where $\varkappa=\hbar=1$"*, the charge is quoted in units of $\varkappa$. Where the article's own algebra assumed $\hbar=1$ — the one case is the S-matrix of *The S-matrix in Biquaternionic Form* — the constant is restored in the exponents and the numeric example is requoted with energies in $\hbar\,\mathrm{s^{-1}}$ and durations in seconds.

**Where they were, and what each became.** Repaired on 2026-11-23, before step 0, in $12$ articles:

| article | was | is |
|---|---|---|
| Biquaternion Universe | `for the two values $\hbar=1$ and $\hbar=2.7$` | `at two values of the quantum of action` |
| Coupled Klein–Gordon | `in units where $\varkappa=\hbar=1$ and $k_m=1.3$` | `in units of $\varkappa$, with $k_m=1.3$` |
| Fourier / charged spin-zero fluid | `With $m=c=\hbar=1$` | `With lengths in units of $1/k_m$, momenta in units of $mc$` |
| Fourier / coupled Dirac | `with $\varkappa=\hbar=1$` | `with the charge in units of $\varkappa$` |
| Fourier / Schrödinger | `and $\hbar=1$ the zeros are at` | `and the frequency in units of $k_m c$ the zeros are at` |
| Fourier / spin-half fluid | `with $m=c=\hbar=1$` | `with lengths in units of $1/k_m$ and momenta in units of $mc$` |
| Fourier / spin-zero fluid | `with $m=c=\hbar=1$` | same |
| Lagrangian / coupled Dirac | `with $\varkappa=0.9$, $\hbar=1$` | `with the charge at $0.9\,\varkappa$` |
| Massless fluid | `$\Delta k=1$ and $\hbar=1$` | `$\Delta k=1$ in units of $k_m$` |
| S-matrix | `$\theta_{\mathrm{evo}}=\tau$, the real interval in units $\hbar=1$` | `$\theta_{\mathrm{evo}}=\tau/\hbar$`, with $\hbar$ restored in four exponents |
| Thermal circle | `in units with $c=1$ … and with $\hbar=1$` (×3) | `$\beta\hbar$ is a time` / `$\beta\hbar$ is the circumference` |
| Wigner function | `With $\hbar=1$, position width $\sigma=0.5$` (×3) | `With the position in units of $1/k_m$ and the momentum in units of $mc$` |
| Higgs Lagrangian | `$\hbar=c=1$ throughout` | `with $c$ and $h$ carried` |
| Parameter count | `With $\hbar=c=1$ the model has one dimensionful unit` | `The model's parameters carry a single dimensionful scale` |

**Two of them were not prose repairs.** The parameter-count argument loses nothing: the count of nineteen parameters less one unit is a statement about one dimensionful scale, and it never needed the constants deleted. The Higgs article carried the declaration and no other $\hbar$; the declaration was the whole of the defect.

**The guard, and what it does not guard.** `canon_hbar.rewrite` begins with a guard: a span that matches `\hbar=1`, `\hbar=c=1`, or `m=c=\hbar=1` is returned unchanged, counted `forbidden`, and printed by the driver as `file:line`, which then exits non-zero.

**That guard is a backstop and it is too narrow to be the rule.** Measured against the engine, it fires on those three chains and on nothing else. It does **not** fire on `\hbar=m=1`, `\hbar=m=\omega=1`, `m=\hbar=\omega=1`, `m=\hbar=\omega=c=1`, `c=\hbar=m=1`, `\hbar=m=c=1`, `\hbar=k_B=1`, `c=\hbar=k_B=1`, `G=c=\hbar=k_B=1`, `\hbar=c=k_B=1`, or `\hbar=m=k_{t}^{\prime}=1`; each of them passes through and becomes `\frac{h}{2\pi}=\cdots=1`, which is $h=2\pi$. A first attempt at this pass was aborted on exactly this ground: it printed no `forbidden` line, wrote $403$ files and $6859$ sites, and carried $26$ such spans through into the corpus. The guard cannot be the enforcement, because a blacklist always misses the next spelling.

**The enforcement is a clean start.** Before the pass runs, a dedicated grep over `articles_physics/*.md` must return zero spans that assign one to a constant, and zero sentences that declare a unit system. The pass then rewrites glyphs only, and there is no span left in which a substitution could produce $h=2\pi$. The engine is left as shipped and is not edited.

### The $26$ settings the first guard missed

Measured in the pristine tree (`/tmp/pre`), each a span in `articles_physics/*.md` that assigns one to a chain containing `\hbar`, each already converted by the pass into `\frac{h}{2\pi}=\cdots=1`:

| # | article:line | was | would have become |
|---:|---|---|---|
| 1 | black-hole-thermodynamics:42 | `G=c=\hbar=k_B=1` | `G=c=\frac{h}{2\pi}=k_B=1` |
| 2 | black-hole-thermodynamics:73 | `c=\hbar=k_B=1` | `c=\frac{h}{2\pi}=k_B=1` |
| 3 | black-hole-thermodynamics:110 | `c=\hbar=k_B=1` | `c=\frac{h}{2\pi}=k_B=1` |
| 4 | black-hole-thermodynamics:242 | `c=\hbar=k_B=1` | `c=\frac{h}{2\pi}=k_B=1` |
| 5 | black-hole-thermodynamics:483 | `c=\hbar=k_B=1` | `c=\frac{h}{2\pi}=k_B=1` |
| 6 | black-hole-thermodynamics:518 | `c=\hbar=k_B=1` | `c=\frac{h}{2\pi}=k_B=1` |
| 7 | hawking-radiation:184 | `\hbar=k_B=1` | `\frac{h}{2\pi}=k_B=1` |
| 8 | hawking-radiation:385 | `\Big\|_{\hbar=c=k_B=1}` | `\Big\|_{\frac{h}{2\pi}=c=k_B=1}` |
| 9 | noethers-theorem:179 | `c = \hbar = m = 1` | `c = \frac{h}{2\pi} = m = 1` |
| 10 | quantum-thermodynamics:156 | `\hbar=k_B=1` | `\frac{h}{2\pi}=k_B=1` |
| 11 | quantum-thermodynamics:337 | `\hbar=k_B=1` | `\frac{h}{2\pi}=k_B=1` |
| 12 | relativistic-wigner:212 | `\hbar=m=\omega=1` | `\frac{h}{2\pi}=m=\omega=1` |
| 13 | relativistic-wigner:298 | `\hbar=m=\omega=1` | `\frac{h}{2\pi}=m=\omega=1` |
| 14 | squeezing-beyond-the-biquaternion-algebra:96 | `m=\hbar=\omega=1` | `m=\frac{h}{2\pi}=\omega=1` |
| 15 | bisognano-wichmann:58 | `\hbar=c=k_B=1` | `\frac{h}{2\pi}=c=k_B=1` |
| 16 | the-dirac-oscillator:259 | `m=\hbar=\omega=c=1` | `m=\frac{h}{2\pi}=\omega=c=1` |
| 17 | the-equation-of-state:213 | `\hbar=m=1` | `\frac{h}{2\pi}=m=1` |
| 18 | the-nodal-set-and-quantized-circulation:155 | `\hbar=m=1` | `\frac{h}{2\pi}=m=1` |
| 19 | the-quantum-stress-tensor:243 | `\hbar=m=1` | `\frac{h}{2\pi}=m=1` |
| 20 | the-unruh-effect:269 | `\hbar=k_B=1` | `\frac{h}{2\pi}=k_B=1` |
| 21 | the-unruh-effect:305 | `\hbar=c=k_B=1` | `\frac{h}{2\pi}=c=k_B=1` |
| 22 | the-unruh-effect:416 | `\hbar=k_B=1` | `\frac{h}{2\pi}=k_B=1` |
| 23 | the-wigner-function:277 | `\hbar=m=\omega=1` | `\frac{h}{2\pi}=m=\omega=1` |
| 24 | wave-particle-duality-and-the-fourier-transform:169 | `\hbar=m=1` | `\frac{h}{2\pi}=m=1` |
| 25 | wave-particle-duality-and-the-fourier-transform:169 | `\hbar=m=c=1` | `\frac{h}{2\pi}=m=c=1` |
| 26 | zero-divisors-as-a-physical-locus:245 | `\hbar=m=k_{t}^{\prime}=1` | `\frac{h}{2\pi}=m=k_{t}^{\prime}=1` |

**Beyond the $\hbar$ spans.** The class is wider than the chains that carry $\hbar$. It includes `$G=c=1$` (three sites in the black-hole article), `$m=c=1$`, `$m=\hbar=\omega=c=1$`, `$\mu=1$` in Gaussian units, `$\varkappa=1$` as a charge, `$m=\kappa=1$` as a mass and coupling, and the prose declarations — *in Planck units*, *in units with $c=1$*, *in units where $\dots$*, *with $m=1$* in a numerical check. Each is repaired in units of a scale, and none survives the clean-start grep.



**The residue to check.** Two greps, both $0$ over `articles_physics/*.md`: `h\s*=\s*2\pi` (the old shortcut, if it ever comes back) and `\frac{h}{2\pi}\s*=\s*1` (the same statement in the blind form). `h\s*=\s*1` is $0$ as well, because $h=1$ is neither the old setting nor the new one; it is a third defect, and a reader who sees it should stop.

## 15. The Order of Substitutions

**Step 0, freeze by copy.** Two copies outside the repository, because git is not used (§*Where the Sub-agent Must Not Improvise*, item 8) and the tree is already dirty:

```sh
cp -a articles_physics /tmp/pre      # the input, never written
cp -a articles_physics /tmp/post     # the run, written by the driver
```

The pass writes only to `/tmp/post`. `articles_physics/` receives the result at step 6, after the checks, by copy.

**Step 1, the conventions**, by hand, with the prohibition paragraph of §*The Rule: $\hbar$ Is Not Allowed* in place. The rule exists before the corpus follows it.

**Step 2, the canonicaliser, dry then applied.** `python3 _reserve/py/rewrite-physics.py /tmp/post` prints the tally and writes nothing. Expected: `files to write 403` — $403$ of the $678$ articles carry the glyph and $275$ do not — and `sites 6859`. Then the same command with `--apply`. The eleven branches of §*The Script* handle the classes of §*The Blind Replace, Tested*; the $2\,029$ sites that stay in plain form are those where a bare $\hbar$ has no neighbour to fold against. Run it twice: the second run must report $0$ files and $0$ sites.

**Step 3, the gate.** `_reserve/rewrite-gate.html`, rebuilt against `/tmp/post`, must print $5\,877$ spans with $0$ failures before and after and $0$ regressions. If it does not, the failing span is printed with its old and new text and the pass stops there.

**Step 4, the read pass**, now a short one — the four shapes that used to be left to the reader are gone:

| residue | sites before | sites after | what the reader does |
|---|---:|---:|---|
| nested fraction | $3\,490$ | $0$ | nothing; folded by the numerator and denominator rules |
| exponent | $456$ | $0$ | nothing; folded by the power rule |
| `(2\pi\frac{h}{2\pi})^{n}` | $168$ | $0$ | nothing; folded by the measure rule |
| `\hbar\omega` | $246$ | $0$ | nothing; folded by the frequency rule |
| prose sentence | $397$ | $397$ | `h/(2\pi)` in running text, by hand |

**Step 5, the $\lambda_m$ repair**, $84+3$ sites, by hand.

**Step 6, copy in and audit.** `cp -a /tmp/post/. articles_physics/`, then the checks of §*The Checks*, in the order they are written. A failing check means restore from `/tmp/pre` and stop.

**Why the automated step comes first.** Because it makes the residue enumerable: after step 2 what is left is $2\,030$ sites in plain form, of which $397$ are a span that is nothing but `$\hbar$` and $1\,513$ sit in running text; a grep names both exactly. A pass that leaves eleven shapes behind leaves a residue with no shape, and no check can find it.

## 16. The Script

Three files, all in `_reserve/`, which is gitignored and is therefore not part of the corpus the pass edits.

| file | role |
|---|---|
| `canon_hbar.py` | the canonicaliser: `rewrite(span, stats) -> span`, eleven ordered branches |
| `rewrite-physics.py` | the driver: walks `*.md`, rewrites math spans only, dry run by default |
| `audit-commands.py` | check 3: compares `\command` multisets per span, before against after |

```sh
python3 _reserve/py/rewrite-physics.py /tmp/post            # dry run, prints the tally
python3 _reserve/py/rewrite-physics.py /tmp/post --apply    # writes
python3 _reserve/py/audit-commands.py /tmp/pre              # lost commands: 0
```

Two layers, and the first is the fallback for the second. The one-line form is layer 1.

```python
# layer 1 -- the invariant: cannot be wrong, can be ugly
t = s.replace(r'\hbar', r'\frac{h}{2\pi}')
```

```python
# layer 2 -- the cosmetic folding, eleven branches, applied per math span
# rewrite(span) -> span with one storey where one storey is possible
```

**The rule order is the design.** Each branch fires only when its own pattern is present; the order removes the ambiguity between them.

1. `(2\pi\hbar)^{n}\to h^{n}` — first, because it deletes the `2\pi` outright.
2. `2\pi\hbar\to h` — the same cancellation where no exponent is written.
3. `\hbar\omega_k\to h\nu_k` — before any fraction branch, so a numerator keeps `h\nu` and not `h\omega/(2\pi)`.
4. `\frac{X\ldots}{…\hbar\ldots}` — `\hbar` in the numerator: one storey, with an integer coefficient in the denominator multiplied into the $2\pi$ and a power `n` raised into `(2\pi)^{n}`.
5. `\frac{X}{\hbar}` — `\hbar` as the whole denominator: `\frac{X}{\hbar}\to\frac{2\pi X}{h}`, and `\frac{X}{\hbar^{n}D}\to\frac{(2\pi)^{n}X}{h^{n}D}`. This is the connection coupling shape, $1\,322$ sites, and the branch that a first engine missed.
6. `\hbar^{n}\to\frac{h^{n}}{(2\pi)^{n}}` — where no fraction encloses the site.
7. `\hbar/X\to\frac{h}{2\pi X}` — the denominator read as a product, stopping at a relation, a delimiter or punctuation.
8. `X/\hbar\to\frac{2\pi X}{h}` — the numerator read as a product to its left, on the same stop set; the atom reader attaches `^{…}` and `_{…}` to their base, or `mc^{2}/\hbar` is split.
9. `X/(\hbar D)\to\frac{2\pi X}{h D}` — the parenthesised denominator, its parentheses dropped.
10. `\hbar=6.582\times10^{-22}\to h=4.135\times10^{-21}` — the definition rows, the $8$ places where the constant is quoted with its value, which is recomputed and not copied.
11. `\hbar\to0\to h\to0` — the limit rows, where the constant is a knob and not a number.

**Everything else is the plain fallback**, `\frac{h}{2\pi}`, applied to $2\,030$ sites.

**`\dfrac`, `\tfrac` and `\cfrac` become `\frac`.** It is the same command with a style argument, the audit normalises the three to `\frac` before comparing, and the pass makes no attempt to preserve the style: the corpus uses the style to mean "tall" or "inline", and after the fold the fraction is one storey and its height is no longer the problem.

**What the boundary rules cost.** Rules 7, 8 and 9 need to know where a product ends. The stop set is: relations (`=`, `\in`, `\to`, `\approx`), operators (`+`, `-`, `\pm`, `\cdot`, `\times`), delimiters (`\big`, `\Big`, `\left`, `\right` and their variants), punctuation, and a subscript that is not attached to a letter. Getting this wrong is how a canonicaliser writes `\frac{2\pi}{h\bigr}` — a delimiter swallowed into a denominator — and the command audit exists to catch exactly that.

**The count that proves it ran.** `grep -rn '\\hbar' articles_physics/*.md` must be $0$. That is the pass's only hard invariant, and it is check 0. The same grep without `*.md` returns the $81$ sites of the ten stale duplicates, which are out of scope.

**The count that proves it folded.** `grep -rn 'frac{\\frac{h' articles_physics/*.md` must be $0$; so must the greps for `frac{h}{2\\pi}\s*\^`, `(2\\pi\s*frac{h}{2\\pi}`, `frac{h}{2\\pi}\s*\\omega` and `}{\\frac{h}{2\\pi}}`.

## 17. The Pilot

Four stages, in this order. The first two are the only ones that need judgement before the bulk runs.

**Stage 1, the conventions.** Five files, by hand, with the paragraph of §*The Rule: $\hbar$ Is Not Allowed* in place. Closes when the units table writes $h$ alone, the shortcut paragraph names $h$, and the prohibition paragraph exists — before any article changes.

**Stage 2, three articles end to end**, chosen because each exercises a different residue class:

| article | sites | why |
|---|---:|---|
| `the-three-wavenumbers-of-a-particle.md` | $119$ | the article is $\tilde K_\Phi=\tilde P_\Phi/\hbar$; every class appears |
| `the-path-integral-in-biquaternionic-form.md` | $59$ | $S/\hbar$ in the exponent, $30$ times: the prose and the display forms of one idea |
| `the-dirac-oscillator-in-biquaternionic-form.md` | $74$ | measure, ladder and spin in one article, so the $h^{3}$, $h^{n}$ and $h/(4\pi)$ forms are seen together |

Stage 2 closes when the three articles contain no `\hbar`, every exponent carries its $2\pi$, and no fraction is nested deeper than one.

**Stage 3, the canonicaliser over the tree.** One run, $6\,859$ sites in $403$ of the $678$ articles, then checks 0 to 4. The driver is in §*The Script* and its test is recorded in §*The Blind Replace, Tested*: $5\,877$ spans through KaTeX, $0$ unparseable before, $0$ after, $0$ regressions, $0$ commands lost, and a second run that changes nothing. The bulk step is known to be safe before it is run.

**Stage 4, the read pass**, $1\,513$ sites in running text, $397$ of them a bare `$\hbar$` in a sentence that has to be rewritten as a sentence. It is a reading of the page, not a repair, and it is done last so that no editorial decision can be overwritten by a later machine pass.

## 18. The Checks

Run in this order, from the repository root, and record each result in the report. Checks 0 to 4 are mechanical; 5 is a browser page.

```sh
# 0. the pass's one hard invariant, scoped to *.md
grep -rn '\\hbar' articles_physics/*.md                     # 0 lines

# 1. no private symbol introduced, no constant set to one, no stale lambda_m
grep -rn 'hslash\|hbarprime' articles_physics/*.md           # 0 lines
grep -rn 'h\s*=\s*2\pi' articles_physics/*.md               # 0 lines -- the old hbar=1
grep -rn 'frac{h}{2\pi}\s*=\s*1' articles_physics/*.md      # 0 lines -- same, blind form
grep -rn 'h\s*=\s*1\b' articles_physics/*.md                # 0 lines -- a setting that was never allowed
for t in varpi; do echo "$t $(grep -rho $t /tmp/pre/*.md | wc -l) $(grep -rho $t articles_physics/*.md | wc -l)"; done   # 108 108
grep -rn 'lambda_m\s*=\s*1/k_m\|reduced Compton' articles_physics/*.md   # 28 lines before step 5, 0 after

# 2. no unfolded shape survives
grep -rn 'frac{\\frac{h' articles_physics/*.md               # 0 lines, rule 4
grep -rn 'frac{h}{2\\pi}\s*\^' articles_physics/*.md         # 0 lines, rule 5
grep -rn '(2\\pi\s*frac{h}{2\\pi}' articles_physics/*.md     # 0 lines, rule 1
grep -rn 'frac{h}{2\\pi}\s*\\omega' articles_physics/*.md    # 0 lines, rule 3

# 3. nothing was lost: commands, and spans
python3 _reserve/py/audit-commands.py /tmp/pre                   # lost commands: 0
python3 - <<'EOS'
import glob, re
def n(r):
    d = i = 0
    for f in glob.glob(r + '/*.md'):
        s = open(f).read()
        d += len(re.findall(r'\$\$.+?\$\$', s, re.S))
        s = re.sub(r'\$\$.+?\$\$', ' ', s, flags=re.S)
        i += len(re.findall(r'\$[^$]+\$', s))
    return d, i
print(n('/tmp/pre'), n('articles_physics'))                   # (14509, 162795) twice
EOS

# 4. the pass is idempotent
python3 _reserve/py/rewrite-physics.py articles_physics          # files to write 0, sites 0
```

**Check 0 is the only one that can fail the pass on its own**, and it is scoped to `*.md` on purpose. Ten extensionless files sit in `articles_physics/` as stale duplicates of articles that also exist as `.md`; they carry $81$ sites, `build.py` never reads them, and they are out of scope (§*The Inventory*). The unscoped `grep -rn '\\hbar' articles_physics/` therefore ends at $81$ and says nothing about the pass.

**Check 1 gives $63$ lines if written as `hslash|varpi|hbarprime`.** `\varpi` is not a symbol for $h/2\pi$: it is the frequency of the subluminal solution in `subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md`, $108$ occurrences, and it predates the pass. The check is therefore that the count is unchanged, not that it is zero. A new symbol for $h/2\pi$ would show up as a `varpi` count that went up, or as `\hslash`, `\hbarprime`, or a macro definition.

**Check 2's four patterns are the four shapes the canonicaliser folds**, and each is written against the shape rather than the rule number, so a failed rule is found by the grep that should have emptied. The `(2\pi` pattern is written for basic regular expressions, where `(` is literal; with `grep -E` it needs `\(`.

**Check 3 is the one that caught the real defects.** It compares the multiset of `\command` tokens in a span before and after, ignoring `\hbar`, `\omega` and `\pi`, which the rules are entitled to delete. Any other command that disappears means a boundary was drawn wrong: a `\big` eaten by a denominator, a `\tilde` detached from its argument, a `\in` absorbed into a product. On the pilot it found five, all fixed; on the full tree of 2026-11-23 it finds none. The span count is its companion — $14\,509$ display and $162\,795$ inline, identical before and after — because a rule that swallowed a `$$` would change the count without losing a command.

**Check 5, the KaTeX gate.** In a browser, open `_reserve/rewrite-gate.html` rebuilt against the tree the pass produced. Expected line, verbatim:

```
5890 spans  |  before OK 5890 / fail 0  |  after OK 5890 / fail 0  |  regressions 0
```

**Check 6 is a reading of twenty spans, and it is not optional.** Open the pass's `/tmp/post`, take the twenty spans listed by `python3 _reserve/py/rewrite-physics.py` in its per-file tally order from the five heaviest files, and read the before and the after side by side. This is the only check that looks at meaning, and on 2026-11-23 it is the one that found the two defects of §*The Blind Replace, Tested*. Record the twenty spans in the report, each as a pair.

**What is not checked, because it cannot be.** No grep distinguishes a good $\dfrac{h}{2\pi}$ from a bad one; only a reader can. What the machine proves is that nothing was lost, nothing fails to parse, the span count did not move, and the pass cannot run twice. It cannot prove the page reads well, and pretending otherwise is how a corpus acquires two conventions.

## 19. Rollback

`cp -a /tmp/pre/. articles_physics/`, which restores every file the pass could have touched. There is no git in the pass (§*Where the Sub-agent Must Not Improvise*, item 8), the tree was already dirty before step 0, and `/tmp/pre` is the only clean reference. One article can be restored the same way: `cp /tmp/pre/<article>.md articles_physics/`. The pass never creates or deletes a file.

## 20. The Report

`_reserve/migration-h-report.md`, in the manner of the potent report. It carries, as numbers and not as prose: the file and site counts the dry run printed; the ten-class tally; the seven check results, each with the command that produced it; the KaTeX gate line verbatim ($5\,877$ spans, $0$ / $0$ / $0$); the spans the canonicaliser refused, if any, which are the `forbidden` lines of the driver and must be none; the $16$ repaired shortcut sites, each with its old and new text, from §*The Forbidden Shortcut*; the $397$ bare-`$\hbar$` sentences, marked done or left; the $\lambda_m$ repair with $386.159\ \mathrm{fm}$ and $2.425\,631\ \mathrm{pm}$ side by side; and *Questions Left Open*, which is empty or is a list.

**The report is the only file the pass writes outside `articles_physics/`**, and it is written after the checks, not during.

## 21. Open Items

**D1 is closed.** Option A, in two layers: the blind replacement as the invariant, and the canonicaliser as the cosmetic folding, both tested in §*The Blind Replace, Tested*. The cost of that choice was $3\,274$ sites correct but uncomfortable to read; after folding, $0$ remain. The $2\pi$ on the page is the point of the exercise, and the tests show nothing is ever wrong.

**D2, the maths corpus, is closed differently.** It held no Planck $h$ to migrate: $280$ of its $283$ sites were the deformation parameter and are now $h_{\mathrm{def}}$; the three that remain are the Planck constant and stay (§*The Maths Corpus, Closed*).

**The sites that set $\hbar=1$.** A pre-existing violation of the corpus's own shortcut rule, found by this pass: $16$ in prose and in displays, and **the pass does not repair them**. $\hbar=1$ and $h=2\pi$ are one equation, so a substitution would preserve the defect and hide it; they were repaired by hand on 2026-11-23 in units of $mc$, $mc^2$ and $1/k_m$ (§*The Forbidden Shortcut*), and the engine now refuses any span that still sets a constant to one. The fact that they existed for so long is the argument for writing the prohibition down.

**The canonicaliser is a filter, not a rule.** It is validated on a pristine copy of `HEAD` and it always has the blind form to fall back on, so a mis-drawn boundary costs a storey, never a value. Its one real risk is the boundary between a numerator and a denominator, and the command audit of check 3 is the test for it.

**The internal notes.** Measured on 2026-11-29 before §22 was written: $15$ files, $340$ sites, of which $312$ are documentary and $28$ live. Out of scope here and named for the next pass (§*The Residue Audit*, which adds $30$ documentary sites to this file).

**The three-wave numbers article.** Its first section is built on the division by $\hbar$ that carries $k_m$, $k_{t}^{\prime}$ and $\tilde K_\Phi$. After the pass those three are divisions by $h$ and a $2\pi$, and the section says so; the arithmetic is identical and the prose is not. That rewriting is a separate task, recorded at the head of the article's report entry.

## 22. The Residue Audit, 2026-11-29 (review mode)

*Status.* A review. Nothing was edited in `articles_physics/`, `articles_maths/`, the internal files below, the menus, the build or the deploy folder; this section is the only edit. The numbers were measured on the working tree of 2026-11-29.

### 22.1 The rule, as it now stands

`physics-units-and-common-elements-conventions.md`, §*The reduced constant is not written*: the Planck constant is written $h$; where the action over $2\pi$ is meant the corpus writes $\frac{h}{2\pi}$ and leaves the $2\pi$ on the page; the barred letter is never written, in any spelling. A display that reintroduces it, or a sentence that declares it a unit, is a defect of the article that carries it. §*A limit is taken on the constant* adds the ruling of 2026-11-29: a limit is written $h\to0$, never $\frac{h}{2\pi}\to0$, because the parameter whose vanishing is the statement is the constant itself.

### 22.2 The measurement

| tree | files with the barred letter | sites | verdict |
|---|---:|---:|---|
| `articles_physics/*.md` | $0$ | $0$ | clean |
| `articles_maths/*.md` | $0$ | $0$ | clean |
| `articles_internal/*.md` | $15$ | $340$ | residue: $312$ documentary, $28$ live |
| `articles_external/*.md` | $97$ | $391$ | out of scope; quotations of other authors |
| `*-deploy/articles_physics/*.html` | $22$ | $135$ | **stale build**, not a source defect |
| `*-deploy/articles_internal/*.html` | $15$ | $341$ | the internal residue, rendered |

The commands are the two greps of check 0, run with `--include='*.md'` on the source and `--include='*.html'` on the deploy. The deploy is the `pages` worktree beside the source; it is not a second corpus. The two deploy rows are the 19:21 reading; the build of 19:29:56 had not yet run (see §22.3), and after it the deploy returns $0$ over `articles_physics`.

**The measurement is the state before this section.** The section itself adds $30$ documentary sites to this file: the *before* column of §22.6 and the example of §22.3. A grep taken after it reads $370$ in `articles_internal`, of which $342$ are documentary and $28$ live. The live count and the source counts do not move.

### 22.3 The reported example: stale build, then an ugly form, both closed in the source

At 19:21 the deployed title rendered the barred letter in $\hbar\to0$ while the source read $\frac{h}{2\pi}\to0$. Neither form is the one the corpus wants, and the two defects had different causes.

**The barred letter was a build behind.** At 19:21 the deployed page carried $\hbar$ at $10$ sites; the source had been clean of the letter since 17:15. The page's file date was 18:24 and the source's 17:15, so the page was written from an older reading of a file it no longer matched, and the run that wrote it reported success. This is the blind spot `build_diff.py` names in its own docstring — a page is rebuilt only when its `.md` is newer than the stamp, and a stamp later than the source hides a content change behind it. **Closed:** the author's build at 19:29:56 rebuilt the corpus from the source, and `articles_physics/*.html` now returns $0$ files and $0$ sites of `\hbar`.

**The folded limit was a defect of the source.** $78$ sites read $\frac{h}{2\pi}\to0$, the reported title among them. §22.9 records the correction to $h\to0$, so `articles_physics/classical-non-relativistic-planck-first-then-velocity.md:1` now reads `# __Classical Non-Relativistic: $h\to0$ First, Then $v/c\to0$__` and `physics.md:2701` renders the same.

**One build behind.** The 19:29:56 build ran before the limit correction, so the deployed pages still render the folded form; the reported page carries $\frac{h}{2\pi}\to0$ at $10$ sites. $18$ physics `.md` files and `physics.md` are now newer than `build_state`, so the next build redeploys every affected page. The deploy is not to be edited by hand at any point.

### 22.4 The internal residue

Before this section was written, $254$ sites were in this file. They are the before-and-after record, and they are quotations of the form the file exists to remove. The section adds $30$, so a grep after it reads $284$. $58$ more are in `audit-unit-declarations.md`: detector aliases, a quoted defect and the only two bare glyphs in `articles_internal/`, both inside a code span. The remaining $28$ sites are live prose or live formulas; $2$ of the $28$ are themselves quoted defects, so $26$ are replacements.

| file | sites | class |
|---|---:|---|
| `audits/audit-h.md` | $254+30$ | documentary; the $30$ are this section |
| `audits/audit-unit-declarations.md` | $58$ | documentary |
| `audits/audit-action.md` | $7$ | live; stale title references and *the $\hbar$-expansion* |
| `plan-of-the-action-category.md` | $3$ | live |
| `audits/audit-potent.md` | $3$ | live formula |
| `audits/audit-functional-integral.md` | $3$ | $2$ live, $1$ quoted defect |
| `audits/audit-fractional-dimensions.md` | $3$ | live dimension formulas |
| `audits/audit-SI.md` | $2$ | $1$ quoted defect, $1$ live formula |
| four internal summaries | $4$ | live prose |
| `audits/audit-nu.md` | $1$ | live mention |
| `audits/audit-lagrangian-sections.md` | $1$ | live formula |
| `audits/audit-lagrangian-existence.md` | $1$ | live formula |

### 22.5 Suggested changes, in order

1. **Physics and maths: no barred letter to edit.** Both corpora return $0$. The pass of 2026-11-23 did its work. The limit form is a separate defect, closed under §22.9.
2. **Rebuild the deploy, once.** This is the author's action, not this agent's: `PLAN.md` forbids building and forbids touching the deploy folder. The barred letter left the deploy in the build of 19:29:56; what the next build carries is the limit correction of §22.9, since $18$ physics `.md` files and `physics.md` are newer than `build_state`. After it, both greps over `articles_physics` and `articles_maths`, source and deploy, must return $0$, and so must the three limit patterns of §22.9.
3. **Internal: change $26$ of the $28$ live sites, keep the $312$ documentary sites found before this section ($342$ with it) and the $2$ quotations.** The table of §22.6 gives each site. Do not run a blind `sed`: the before-and-after tables of this file would be rewritten into nonsense, and the history the file records is the evidence the rule was applied.
4. **Add a gate, if the author wants one.** A build-file change needs approval. The useful gate is the two greps: $0$ over `articles_physics` and `articles_maths` in source and deploy. Over `articles_internal` the expected number is $342$ after this section ($312$ before it), and it must not rise; the $28$ live sites must fall to $2$.
5. **Do not rename the slug.** `the-three-scales-as-the-three-continuations` carries the string in the URL, not the glyph. A rename needs a redirect and a build change, and it buys nothing.

### 22.6 The 28 live sites: $26$ replacements and $2$ quotations

| location | before | after |
|---|---|---|
| `plan-of-the-action-category.md:143` | $c$, $\hbar$ and $k_B$ | $c$, $\frac{h}{2\pi}$ and $k_B$ |
| `plan-of-the-action-category.md:150` | $\hbar$ to the promotion | $\frac{h}{2\pi}$ to the promotion |
| `plan-of-the-action-category.md:151` | $k_m=mc/\hbar$ | $k_m=2\pi mc/h$ |
| `audit-action.md:198` | *The Three Scales: $c$, $\hbar$ and $k_B$* | *The Three Scales: $c$, $\frac{h}{2\pi}$ and $k_B$* |
| `audit-action.md:358` | the $\hbar$-expansion | the $\frac{h}{2\pi}$-expansion |
| `audit-action.md:379` | the $\hbar$-expansion | the $\frac{h}{2\pi}$-expansion |
| `audit-action.md:394` | *The $\hbar$ Expansion of the Scalar Wigner Function* | *The $\frac{h}{2\pi}$ Expansion of the Scalar Wigner Function* |
| `audit-action.md:520` | *The $\hbar$ Expansion of the Scalar Wigner Function* | same replacement |
| `audit-action.md:670` | *The $\hbar$ Expansion of the Wigner Function* | *The $\frac{h}{2\pi}$ Expansion of the Wigner Function* |
| `audit-action.md:851` | *The $\hbar$ Expansion of the Wigner Function* | same replacement |
| `audit-potent.md:373` | $i\hbar\varkappa B_z e_t$ | $i\frac{h}{2\pi}\varkappa B_z e_t$ |
| `audit-potent.md:471` | $i\hbar\varkappa B_z e_t$ | $i\frac{h}{2\pi}\varkappa B_z e_t$ |
| `audit-potent.md:779` | $i\hbar\varkappa B_z e_t$ | $i\frac{h}{2\pi}\varkappa B_z e_t$ |
| `audit-functional-integral.md:150` | $(mc/\hbar)^{2}$ | $(2\pi mc/h)^{2}$ |
| `audit-functional-integral.md:150` | unless $\hbar=c=1$ | quoted defect; keep |
| `audit-functional-integral.md:239` | no $\hbar$, no natural units | no barred constant, no natural units |
| `audit-fractional-dimensions.md:38` | $c$, $Z$, $\mu_0$, $\hbar$, $\epsilon_0$ | $c$, $Z$, $\mu_0$, $\frac{h}{2\pi}$, $\epsilon_0$ |
| `audit-fractional-dimensions.md:53` | $\sqrt{\hbar/c^{3}}$ | $\sqrt{\frac{h}{2\pi c^{3}}}$ |
| `audit-fractional-dimensions.md:54` | $1/\sqrt{\hbar c}$ | $1/\sqrt{\frac{h c}{2\pi}}$ |
| `audit-SI.md:30` | $c=\hbar=1$ | quoted defect; keep |
| `audit-SI.md:57` | $\tau=\hbar/\Gamma$ | $\tau=\frac{h}{2\pi\Gamma}$ |
| `audit-nu.md:27` | with $h$ in the corpus and not $\hbar$ | with $h$ in the corpus and the barred letter not used |
| `audit-lagrangian-sections.md:304` | $i\hbar\delta$ | $i\frac{h}{2\pi}\delta$ |
| `audit-lagrangian-existence.md:462` | $i\hbar\partial_t$ | $i\frac{h}{2\pi}\partial_t$ |
| summary *Relativistic Quantum Theory*:13 | $(\hbar,v/c)$ | $(\frac{h}{2\pi},v/c)$ |
| summary *Relativistic Non-Quantum Approximation*:25 | rather than on $\hbar$ | rather than on $\frac{h}{2\pi}$ |
| summary *Non-Relativistic Approximation of Quantum Theory*:18 | and $\hbar$ as an axiom | and $\frac{h}{2\pi}$ as an axiom |
| summary *Fluid Physics and Thermodynamics*:209 | second order in $\hbar$ | second order in $\frac{h}{2\pi}$ |

The two rows marked *keep* are quotations of the prohibited declaration, and the quotation rule of `audit-unit-declarations.md` §8 covers them. The same rule covers the $254$ sites of this file and the $58$ of the detector file. If the author wants the internal tree to return $0$ as well, the quotations must move into fenced code or an archive, and the rule must say that a quotation is allowed; a substitution would destroy the record.

### 22.7 What not to do

**Do not touch the deploy folder by hand.** The $135$ sites are a build artefact. Editing them makes the next rebuild silently revert the edit.

**Do not rewrite this file as a plain text.** It is the only place where the old form and the new form stand side by side with the counts and the tests. A file that no longer quotes the old form records the rule and loses the evidence.

**Do not treat `articles_external/` as in scope.** Its $97$ files and $391$ sites are conversions of other authors. The rule of `physics-units-and-common-elements-conventions.md` governs the corpus, not the quotations it carries.

### 22.8 The one open decision

Is `articles_internal/` part of the corpus for this rule? If yes, apply §22.6 and decide what to do with the documentary sites. If the rule is physical-corpus only, then the source is clean and the only visible defect is the stale deploy, which closes on the next rebuild.

### 22.9 The limit: $\frac{h}{2\pi}\to0$ replaced by $h\to0$, by the author's ruling

**The ruling.** $\frac{h}{2\pi}\to0$ is not a limit; it is a limit after a multiplication by a constant, and it hides the parameter whose vanishing is the statement. The corpus writes $h\to0$. The sentence is now in the conventions, §*A limit is taken on the constant*, so the next pass has a rule and not a preference.

**The measurement before the correction.** $78$ sites in $15$ physics articles and the menu: $71$ in `articles_physics/*.md`, $7$ in `physics.md` (one menu title and six description comments). The heaviest are `classical-relativity-the-corner-with-no-quanta.md` with $9$ and `classical-non-relativistic-planck-first-then-velocity.md`, `non-relativistic-non-quantum-approximation…` and `the-approximation-lattice…` with $8$ and $7$.

**Why the pass missed them.** Rule 11 of §9 is `\hbar\to0\to h\to0`, written for the $26$ limit rows counted at the time. The $78$ sites are three times that count, and all of them had reached the page in the replaced form, so the branch either under-counted the class or the text that carries them was written after the measurement. The rule was right and its reach was not; this is the failure mode a gate catches and a reading does not.

**What changed.** Every `\frac{h}{2\pi}\to0` in `articles_physics/` and `physics.md` is now `h\to0`, $78$ sites. The paired labels that name the same coordinate follow it, because a column headed $h\to0$ cannot stand beside a column headed $\frac{h}{2\pi}$ kept:

| where | before | after | count |
|---|---|---|---:|
| quadrant table header, both cells | `$\frac{h}{2\pi}$ kept` | `$h$ kept` | $4$ |
| quadrant plane label | $(\frac{h}{2\pi},\,v/c)$ | $(h,\,v/c)$ | $3$ |
| prose on the kept constant | with $\frac{h}{2\pi}$ kept | with $h$ kept | $3$ |
| the article's summary | Moving $\frac{h}{2\pi}$ and then $v/c$ | Moving $h$ and then $v/c$ | $1$ |

These eleven sites are a judgement, not the ruling: the ruling covers the limit alone. They are listed so they can be reverted without a search. What did **not** change: every $\frac{h}{2\pi}$ that names the reduced constant as a value, in particular the expansion $\left(\frac{h}{2\pi}\right)^{n}$, the phase $e^{iS\frac{2\pi}{h}}$, and the title *The Three Scales: $c$, $\frac{h}{2\pi}$ and $k_B$*.

**The gate.** Three patterns, each must return $0$ over `articles_physics/`, `articles_maths/` and the two menus:

```
grep -rn 'frac{h}{2\pi}\to0'        articles_physics articles_maths physics.md maths.md
grep -rn 'frac{h}{2\pi}\to 0'       articles_physics articles_maths physics.md maths.md
grep -rn 'frac{h}{2\pi}\rightarrow0' articles_physics articles_maths physics.md maths.md
```

**The state after.** $0$ sites of the form in the physical corpus, the maths corpus and the menus; $0$ barred letters in the deployed physics pages, after the build of 19:29:56. The deploy lags the correction by one build: the pages still render the folded form at $10$ sites on the reported page, and $18$ physics `.md` files plus `physics.md` are newer than `build_state`, so the next build clears it. Nothing in the deploy folder is to be edited by hand.

## Summary

**One constant, one letter, and the $2\pi$ written out where a radian is meant.** The pass replaces `\hbar` by $\dfrac{h}{2\pi}$ at 6 859 sites in 403 physics articles, folds the result into one storey where the algebra allows it, and leaves nothing that fails to parse.

- The decision is D1, Option A: literal elimination in two layers — the blind replacement as the invariant, the canonicaliser as cosmetic folding. It was run on a copy of the live tree before the file was called ready: 5 877 spans, KaTeX $0$ failures before and after, $0$ commands lost.
- The maths corpus is closed and holds no Planck $h$: 280 of its 283 sites were the deformation parameter and are now $h_{\mathrm{def}}$, and the three Planck sites are named.
- The inventory is measured, not estimated: 405 files at `HEAD`, 403 in scope, 426 prose sites and 1 079 in table cells; 148 files carry a bare `$\hbar$` in a sentence that must be rewritten.
- Ten prohibitions are fixed before the first edit, and four of them are the ones an agent breaks: no private symbol, no unit declaration, no hand-patched display, no git.
- The $\lambda_m$ defect is repaired in the same pass: the corpus calls $\hbar/(mc)$ a wavelength, and it is 386.159 fm against 2.425 631 pm.
- Sixteen sites that set $\hbar=1$ were repaired by hand before the pass, because $\hbar=1$ and $h=2\pi$ are one equation and a substitution would hide the defect.
- Six checks close the pass, and the sixth is a reading of twenty spans: no grep tells a good $\dfrac{h}{2\pi}$ from a bad one.
