# The Approximations of the Primordial Massless-Traceless Case

Internal working note. No menu links it and no sitemap lists it. Fourth of the set: the parent's *The Approximations
of the Primordial Phase*, the force-free note, the traceless-Yukawa note, and this one.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The case is $\mu_{\Xi}=0$. Eleven rows to ten, seven types unchanged, ten constants to nine, four blocks unchanged,
the ledger $15=10+5$ to $14=9+5$. The spectrum is fifteen at $0$ and one at $4\mu_{s}$.

**This note replaces an earlier draft of itself**, which sorted the nine by whether each corner's parameter contains
$\mu_{\Xi}$ and then tabulated the answers. That sorting is correct and is kept in §2, but it produced the wrong
articles: it gave the *classical* corner one paragraph of bookkeeping. The classical corner is this category's most
interesting one, for a reason the occurrence test cannot see, and §3 is about that reason.

## 1. What the occurrence test can and cannot decide

**The test.** A deleted constant reaches a corner only if it occurs in the corner's parameter or in the object the
corner evaluates. Because a deletion multiplies a coefficient by zero, the test is decidable by reading, with no
expansion and no loop — unlike the force-free case, where $g_{4}=0$ changed remainders and the answer could only be
found by computing at the value.

**What the test decides.** Whether a corner's *formula* changes. It says nothing about whether the corner's
*subject* still exists. Those are different questions, and the classical corner separates them: its parameter
is $1/(2\pi)$, which contains no mass, so by the occurrence test it is untouched — and yet it is the corner in which the category
has nothing left to talk about.

**So this note uses two tests, and they answer different questions.** Occurrence says which corners move. It cannot
say which corners matter, and it is a mistake to think that a corner whose formula is untouched is therefore
uninteresting.

## 2. The nine, by occurrence

| # | corner | the small parameter | contains $\mu_{\Xi}$? | what the test says |
|---|---|---|---|---|
| 1 | classical, $\varepsilon_{\mathrm{cls}}\to0$ | $\varepsilon_{\mathrm{cls}}$ | no | formula untouched — **see §3** |
| 2 | short-wavelength, $\varepsilon_{\mathrm{ad}}\to0$ | $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\lambda$ | **yes**, in the mass | loses its length at $\Xi=0$, regains it off it |
| 3 | low-energy, $p/\Lambda\to0$ | $p/\Lambda$ | no | untouched |
| 4 | mean-field, $1/N\to0$ | $1/N$ | no | untouched |
| 5 | strong-coupling, $1/g_{4}\to0$ | $1/g_{4}$ | no | untouched |
| 6 | decoupling, $E/\mu_{\Xi}\to0$ | $E/\mu_{\Xi}$ | **yes**, wholly | one threshold, not two |
| 7 | trace-mode, $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})\to0$ | the mass ratio | **yes**, wholly | the parameter is its own endpoint |
| 8 | high-temperature, $\mu_{\Xi}/T\to0$ | $\mu_{\Xi}/T$ | **yes**, wholly | vacuous at every $T$ |
| 9 | homogeneous, $\partial^{2}/m^{2}\to0$ | $\partial^{2}/m^{2}$ | **yes**, in $m^{2}$ | undefined at $\Xi=0$, finite off it |

**Three immune by occurrence, five reached by a mass, one that the test cannot see.** The three that contain no mass
are $b_{0}$-like, $N$-like and $g_{4}$-like: a representation count, the group's dimension, a gauge coupling. No
scalar mass can reach them, so their numbers survive — the dimension count, $1/N=25\%$, and the instanton weight
$e^{-8\pi^{2}/g_{4}^{2}}=9.0\times10^{-48}$ at $M_{X}$. **Corner 5 is the only corner of the nine whose number the
deletion cannot touch**, because the number is built from $g_{4}$ alone.

## 3. The classical corner, which the test calls untouched and which is the whole category

**The category's central question is the orbit's selection, and its answer is a loop.** The menu states it: "with
the tree potential flat along the traceless directions, an entire orbit of directions costs the same, and the
catalogue's usual answer — read the Hessian and minimise — has nothing to read. The answer is two-fold: the orbit is
selected by the one-loop potential's competition between the quartic shape $f(\mathsf U_{\mathrm{dir}})$ and the coefficient
$A(\mathsf U_{\mathrm{dir}})$."

**At tree level the vacuum is $\Xi=0$ and there is no condensate.** The solutions article's box says it: fifteen
plane waves at $k^{2}=0$, one at $k^{2}+4\mu_{s}=0$, one classical vacuum $\Xi=0$, and flat manifolds only on the
edges of the bounded cone. The flat manifolds on the edges are a special-coupling phenomenon, not the generic case.

**The loop produces the condensate.** $\partial_{\phi}V_{\text{eff}}=0$ gives

$$
\phi_{*}^{4}=\mu^{4}\exp\!\Bigl(-\frac{2(f+B)}{A}-1\Bigr),
$$

an exponential of a ratio of couplings, with $A$ the one-loop coefficient. There is no such equation at tree level:
the tree potential is homogeneous, so $\partial_{\phi}V_{\text{tree}}=0$ holds identically on the zero set and the
amplitude is undetermined.

**So the classical limit keeps the spectrum and loses the condensate.** Set $\varepsilon_{\mathrm{cls}}\to0$ and what remains is fifteen
massless scalars, one at $4\mu_{s}$, and the symmetric vacuum $\Xi=0$. Nothing is wrong with that — it is a
consistent model — but it is not the model this category is about. The orbit, the direction, $\phi_{*}$, the
selection, the comparison of $\mathsf U_{\mathrm{dir}}$'s and $E$'s, the whole of the effective theory: none of it survives.

**That inverts the corner's role, and the inversion is the article.** In every other category of the corpus the
classical corner is the cheap baseline and its error is one power of $\alpha_{4}$ — the parent note says so, and
calls $\alpha_{4}/\pi=1.85\%$ at $M_{X}$ "the phase's only genuine error bar". Here the same number is not an error
bar on the case's answer. It is the **magnitude of the effect that produces the answer**. A reader who takes
$1.85\%$ as "the correction to the classical result" has the relation backwards: the classical result contains no
condensate at all, and a $1.85\%$-sized term is the parent of everything the category discusses.

**The case therefore owes an error bar — for its condensate, not for its deletion.** The category's rule is that a
point and not a limit owes no error bar, and the rule is right: the deletion is exact, $\mu_{\Xi}=0$ is a fixed line
of the flow, and no measurement is held fixed. But the condensate is a one-loop object, so the case's *central
answer* carries the loop's own error — the two-loop term, which the effective-theory article's validity section puts
at "a few per cent of the one-loop term" at the corpus's values. Three statements, all true and about different
things:

| the case's error bars | what it is about | its size |
|---|---|---|
| the deletion | nothing — $\mu_{\Xi}=0$ is exact and a fixed line | none owed |
| the condensate | the loop that creates it | a few per cent of the one-loop term |
| the orbit | two-loop and derivative terms, not computed | not stated, and the corpus says so |

**Why this is the article and the occurrence table is not.** The table says which formulas move. §3 says that the
category's entire subject matter is a loop effect, so the corner that removes the loop removes the subject — and
that this makes the classical corner simultaneously the *emptiest* corner (its own content is nothing) and the
*most informative* one (its emptiness is what tells you the case is loop-generated). One sentence of bookkeeping
cannot carry that, and the earlier draft's attempt to make it do so is why this note was rewritten.

## 4. The other five that carry a mass, and how each fails

**Corner 6, decoupling.** The parent's statement is exact: decoupling happens "in two steps: below
$\mu_{\Xi}+4\mu_{s}$ the trace direction freezes and fifteen scalars remain, below $\mu_{\Xi}$ all sixteen go". At
$\mu_{\Xi}=0$ the thresholds are $4\mu_{s}$ and $0$. The second step is at zero energy and never happens, so
**"there are two thresholds" becomes false** and the survivor is one threshold at $4\mu_{s}$. The parameter
$E/\mu_{\Xi}$ is not small at any energy; it is undefined.

**Corner 7, trace-mode.** Its parameter $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})$ is zero identically, so the case **is** the
corner's endpoint. The corner's content was a Born–Oppenheimer split — freeze one direction, let fifteen fluctuate.
Here the frozen direction has mass $4\mu_{s}$ and the fifteen have none, so the split is total and exact. **The
corner stops being an approximation and becomes an identity**, and no article of this category should cite it.

**Corner 8, high-temperature.** $\mu_{\Xi}/T=0$ for every $T>0$, so $T\gg\mu_{\Xi}$ is satisfied at any temperature
and the Debye length $\lambda_{D}\sim1/(g_{4}T)$ is present at all of them. The corner produces its screening length
and no longer selects a regime in which to produce it. **Its content is a function of $T$ with the regime label
removed.**

**Corners 2 and 9, the two that are restored off the symmetric point.** Both parameters go through a mass that
vanishes at $\Xi=0$:

- Corner 2's $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\lambda$ needs a Compton wavelength, and $\bar\lambda_{C}=1/m$
  diverges for the fifteen at $\Xi=0$. The parent grounds the corner on the sixteen scalars having "an intrinsic
  length: their Compton wavelength, $1.23\times10^{14}$ at $M_{\mathrm{VR}}$" — a number that exists because the
  parent's scalars have mass $\mu_{\Xi}$.
- Corner 9's $\partial^{2}/m^{2}$ is undefined where $m=0$.

**What saves both, and the sentence is the corpus's own.** The origin article: "At a displaced background the
fifteen's masses are $h_{i}\phi^{2}$, which vanish only at $\phi=0$. So the masslessness is a property of the
symmetric point." So both corners are **undefined at the case's vacuum and finite at every displaced background** —
including the identity background, where the coefficient $0.0570\lambda_{1}^{2}=9\lambda_{1}^{2}/16\pi^{2}$ is
computed, and including $\phi_{*}$, where the effective theory works.

**Stated exactly, because the tempting version is wrong.** It is tempting to write "corner 9 is undefined precisely
where the case is defined". It is not: the case is defined above $M_{\mathrm{VR}}$ with vacuum $\Xi=0$, but its
numbers are computed at $\rho\neq0$. The correct statement is that the corner is **inapplicable at the vacuum and
applicable everywhere the case computes**, which is a harmless inversion and not a crisis. The earlier draft
overstated it, and the overstatement is withdrawn here.

## 5. The count, taken per approximation

**There is no target number of articles.** The parent's own budget — five categories of five, four of nothing, ten
titles — is a fact about *the phase*, where every corner had to be either written somewhere or refused. It is not a
rule for a case. A case inherits nine corners and the number of articles is whatever the corners turn out to contain:
three claims in one corner is three, nothing in another is nothing. What follows is that count, corner by corner,
with the claim named so it can be checked against the corpus rather than taken on trust.

| # | approximation | claims worth an article | # |
|---|---|---|---|
| 1 | classical, $\varepsilon_{\mathrm{cls}}\to0$ | (a) the spectrum survives and the condensate does not — the loop *creates* the category's subject, so the corner empties the case while leaving its formulas intact; (b) $\alpha_{4}/\pi$ changes role: elsewhere the remainder on a classical result, here the magnitude of the effect that produces it; (c) a separate claim about budgets, that the case owes an error bar for its condensate while the point-not-limit rule excuses only the deletion | **3** |
| 2 | short-wavelength, $\varepsilon_{\mathrm{ad}}\to0$ | $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\lambda$ has no numerator for fifteen of sixteen at $\Xi=0$, and because a massless mode has no rest frame the identity $\varepsilon_{\mathrm{ad}}=1/(\gamma\beta)$ — the number the parent prizes this corner for — is undefined there too; the corner that printed another corner's number prints none for fifteen components | **1** |
| 3 | low-energy, $p/\Lambda\to0$ | the phase's relevant-parameter count halves: rows 4 and 5 are "the only ones of operator dimension two", so "nine marginal and two relevant" becomes nine marginal and **one** relevant, and the cut's second reading — no coefficient of negative mass dimension — is what makes the count exact rather than incidental | **1** |
| 4 | mean-field, $1/N\to0$ | **nothing.** The massless bath, the radiation-like equation of state, $g_{*}=60$ and the trace's Boltzmann suppression are the thermodynamics article's, and the $25\%$ warning is untouched by a scalar mass | **0** |
| 5 | strong-coupling, $1/g_{4}\to0$ | the only corner of the nine whose number the deletion cannot reach, because $e^{-8\pi^{2}/g_{4}^{2}}$ is a function of $g_{4}$ alone — a statement about where a number comes from, not about this case | **1** |
| 6 | decoupling, $E/\mu_{\Xi}\to0$ | the parent's exact sentence "decoupling happens in two steps" becomes false; the surviving statement is one threshold at $4\mu_{s}$, and the second step is at zero energy | **1** |
| 7 | trace-mode, $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})\to0$ | the parameter is identically its endpoint, so the corner stops being an approximation: the Born–Oppenheimer split it names is total, and the case *is* the corner | **1** |
| 8 | high-temperature, $\mu_{\Xi}/T\to0$ | vacuous at every $T>0$: the Debye length $\lambda_{D}\sim1/(g_{4}T)$ exists at all temperatures, so the corner has its screening length and has lost the regime that selected it | **1** |
| 9 | homogeneous, $\partial^{2}/m^{2}\to0$ | undefined at $\Xi=0$ and finite at every $\rho\neq0$, so the corner that licenses $0.0570\lambda_{1}^{2}$ has no small parameter at the vacuum — harmless, because the number is a statement about $\rho\neq0$, and worth stating because it inverts the corner's address | **1** |
| — | the count the phase supplies | the parent's *Forty-Six of Sixty-Two* becomes **sixty-one of sixty-two**: at $\Xi=0$ every component but the trace is massless, so the non-relativistic corner has nothing at all to apply to | **1** |
| — | the refusals | the thirteen refusals are the phase's; a deletion can retire one of them or none, and which is a separate audit | **0–1** |

**Ten articles.** The distribution is the point: three on the classical corner and none on the mean-field corner,
because the classical corner is where the case differs from its parent in kind and the mean-field corner is where it
does not differ at all. A plan giving every corner one article would report a symmetry the material does not have.
The refusals are not counted: the thirteen are the phase's, and a deletion's effect on them is a separate audit that
this note does not perform.

**The correction this section records.** Earlier drafts of this note wrote two articles that each summarised a
basket of corners — one for the corners holding no mass, one for the corners holding one — and a third that carried
the classical corner. All three are the wrong shape: they cap the output at a number fixed before the audit, and
they bundle claims a reader would want to check one at a time. Claims (a), (b) and (c) of corner 1 are three
sentences about three different objects; the only reason to put them in one file is that they share a corner.

## 5a. The articles

Ten, in the order the count produces them.

| # | slot | title | slug | the claim |
|---|---|---|---|---|
| 1 | The Effective Theory | *The Classical Limit Keeps the Spectrum and Loses the Condensate* | `the-classical-limit-keeps-the-spectrum-and-loses-the-condensate` | at $\varepsilon_{\mathrm{cls}}\to0$ the vacuum is $\Xi=0$, the spectrum is fifteen massless and one at $4\mu_{s}$, and there is no orbit to select: $\phi_{*}$ exists only through the one-loop coefficient $A$, so the corner empties the category's whole subject while leaving its formulas untouched |
| 2 | What the Coefficient Is For | *The Error Bar Is the Loop's, Not the Deletion's* | `the-error-bar-is-the-loops-not-the-deletions` | the case owes no error bar for $\mu_{\Xi}=0$, which is exact and a fixed line, but it owes one for the condensate, which is a one-loop object carrying the two-loop remainder of a few per cent; the point-not-limit rule excuses the deletion and says nothing about the condensate |
| 3 | The One-Loop Coefficient | *A Remainder Becomes a Cause: $\alpha_{4}/\pi$ at $\varepsilon_{\mathrm{cls}}\to0$* | `a-remainder-becomes-a-cause` | in four categories $\alpha_{4}/\pi=1.85\%$ is the remainder on a classical result; here the classical result contains no condensate at all, so the same number is the magnitude of the effect that produces the category's central answer, and it must not be read as a correction |
| 4 | The Solutions | *The Corner That Lost Its Length* | `the-corner-that-lost-its-length` | $\varepsilon_{\mathrm{ad}}=\bar\lambda_{C}/\lambda$ needs a Compton wavelength, and fifteen of sixteen scalars have none at $\Xi=0$; because a massless mode has no rest frame the identity $\varepsilon_{\mathrm{ad}}=1/(\gamma\beta)$ that the parent prizes this corner for is undefined on the same fifteen, so the corner survives on one component and states nothing on the rest |
| 5 | The Applications | *Nine Marginal and One Relevant* | `nine-marginal-and-one-relevant` | rows 4 and 5 are the only rows of operator dimension two, so deleting row 4 turns the phase's "nine marginal and two relevant" into nine marginal and one, and it is the cut's second reading — no coefficient of negative mass dimension — that makes the count exact rather than a coincidence |
| 6 | The Applications | *Two Thresholds Become One* | `two-thresholds-become-one` | the parent states as exact that decoupling happens in two steps, at $\mu_{\Xi}+4\mu_{s}$ and at $\mu_{\Xi}$; with $\mu_{\Xi}=0$ the second step is at zero energy and never happens, and the surviving statement is a single threshold at $4\mu_{s}$ |
| 7 | The Applications | *The Corner the Case Already Is* | `the-corner-the-case-already-is` | $\mu_{\Xi}/(\mu_{\Xi}+4\mu_{s})$ is identically zero, so the trace-mode corner's endpoint and the case coincide; the Born–Oppenheimer split it names is total at $\mu_{\Xi}=0$, which makes the corner an identity rather than an approximation and gives this category no reason ever to cite it |
| 8 | The Applications | *The Screening Length Without the Regime* | `the-screening-length-without-the-regime` | $\mu_{\Xi}/T=0$ at every $T>0$, so the high-temperature corner selects nothing; the Debye length $\lambda_{D}\sim1/(g_{4}T)$ exists at all temperatures, and the corner's content survives as a function of $T$ with its regime label removed |
| 9 | The Effective Theory | *The Limit With No Small Parameter at the Vacuum* | `the-limit-with-no-small-parameter-at-the-vacuum` | $\partial^{2}/m^{2}$ is undefined at $\Xi=0$ because the Hessian's fifteen traceless eigenvalues vanish there, and finite at every $\rho\neq0$; the corner that licenses $0.0570\lambda_{1}^{2}$ is therefore inapplicable at the vacuum and applicable everywhere the case computes |
| 10 | Neighbouring Objects | *Sixty-One of Sixty-Two* | `sixty-one-of-sixty-two` | the phase's count is forty-six of sixty-two massless; at $\mu_{\Xi}=0$ only the trace at $4\mu_{s}$ is massive, so sixty-one of sixty-two are massless and the non-relativistic corner loses its last subject along with the fifteen |

**Two that were written and are retired.** `three-corners-never-mention-a-mass` and
`six-corners-carry-a-mass-and-no-two-die-alike` gathered eight corners into two files. Their claims are absorbed:
corner 1's numbers into #5 and #3, corners 2, 6, 7, 8, 9 into #4, #6, #7, #8, #9. The occurrence rule they were built
on is a true statement and it stays in §2 of this note as the audit instrument; it is not a subject for an article,
because it is a rule about how to read and not a claim about the model.

## 6. What this note does not claim

It does not claim the classical limit is inconsistent. It is a fine model: $\Xi=0$, fifteen massless, one heavy. It
is simply not the model the category studies.

It does not claim the tree theory has no vacuum. It has one, $\Xi=0$; what it does not have is a condensate.

It does not claim the flat manifolds on the cone's edges are one-loop objects. They are tree-level, and they are why
the solutions article spends its length on the edges. They are a special-coupling phenomenon; the generic case has
$\Xi=0$ and no condensate.

It does not claim the six computation bars of the archived note are superseded. They are the computation's bars —
one loop, leading log, small quartics, near-boundary, large amplitude, trace integrated out — and that note says
"none of these bars is the deletion's". Different ledger.

It does not claim corner 9 is a crisis; §4 withdraws the earlier draft's overstatement in as many words.

It does not claim $\mu_{s}$ has a sign, or $\lambda_{1}$ a value.

## Notation

A **case** assigns a value to a coefficient; here the value deletes a row. A **corner** is a limit in a ratio with
the density held. $\Xi=t\mathbb 1+\Xi_{0}$; $\mu_{\Xi}$ is the deleted scalar mass and $\mu_{s}$ the trace mass, so
the spectrum is fifteen at $\mu_{\Xi}=0$ and one at $4\mu_{s}$. $\mathsf U_{\mathrm{dir}}$ is a direction, $\phi$ the amplitude and
$\phi_{*}$ the loop-selected amplitude. $A$ and $B$ are the one-loop potential's coefficient and finite part, and
$f(\mathsf U_{\mathrm{dir}})$ the quartic shape. $\mathrm{SU}(4)$, $N=4$, $\alpha_{4}=g_{4}^{2}/4\pi=0.0581$ at $M_{X}$,
$b_{0}=34/3$. The case is defined **above $M_{\mathrm{VR}}$**, where $\Xi=0$ and no gauge direction carries a mass.

## Further reading

[The Approximations of the Primordial Phase](approximations-of-the-primordial-phase.html). The nine, and the
classical corner's role as the phase's only error bar — the role this note shows inverting.

[The Approximations of the Primordial Force-Free Case](approximations-of-the-primordial-force-free-case.html). The
same nine for a value change, where the audit needed arithmetic.

[The Approximations of the Primordial Traceless-Yukawa Case](approximations-of-the-primordial-traceless-yukawa-case.html).
The same nine for a row whose coefficient multiplies the trace.

[The Effective Theory of the Massless-Traceless Case](../articles_physics/the-effective-theory-of-the-massless-traceless-case.html).
$\phi_{*}^{4}=\mu^{4}\exp(-2(f+B)/A-1)$, the orbit selected by $Ae^{-2(f+B)/A}$, and the validity section.

[The Solutions of the Massless-Traceless Case](../articles_physics/the-solutions-of-the-massless-traceless-case.html).
The box with one classical vacuum $\Xi=0$ and the flat manifolds on the cone's edges.

[Origin of the Model: The Massless-Traceless Value](../articles_physics/origin-of-the-model-the-massless-traceless-value.html).
The fixed line, the deletion, and the sentence that the masslessness is a property of the symmetric point.
