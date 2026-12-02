# __The Pair-Free Truncation and Its Error__

----> <a href="../articles_physics_simplified/the-pair-free-truncation-and-its-error_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The corpus's older pair-creation articles truncate the state space to **one particle**, and the truncation's error is **first order in the pair amplitude** — which is to say, of order $e^{-\pi m^{2}/(2qE)}$, not of order $q$. The truncation is therefore excellent in weak fields and *catastrophic* near $E_c$, and the article quantifies both.

**Why the truncation needs an article.** Because the corpus contains it, uses it, and in places presents its results as if they were exact. They are not. The one-particle truncation is a *leading-order* approximation in a non-perturbative expansion, and a reader who does not know its error will over-read the old articles' numbers.

**Why the error is not perturbative.** Because the pair amplitude is exponentially small, and no power series in $q$ reproduces it. So the truncation is not "first order in perturbation theory"; it is "first order in the exponential", and the two orders are different. The distinction is the article's first lesson.

**What the article does not do.** It does not re-derive the corpus's old calculations, and it does not compute the second-order correction. It states the truncation, computes its error's order, and gives the regime where it is safe.

**Standing.** The Schwinger effect of 7.4, the quantised fields of §3, and the corpus's pair-creation articles.

## The Truncation

**The statement.** The state space is restricted to the one-particle sector: $|\psi\rangle=a^{\dagger}|0\rangle$ plus the vacuum, and no multi-particle states.

**What the truncation keeps.** The one-particle amplitude's time evolution, the transmission and reflection coefficients, and the leading pair-creation amplitude.

**What it drops.** The two-particle and higher states, and with them the feedback of the created pairs on the one-particle amplitude.

**Why the truncation is natural.** Because the corpus's old articles work in a first-quantised framework, where the state is a wavefunction and there is no space for a second particle. The truncation is the first-quantised framework's content, and the article's job is to say what it costs.

## The Error's Order

**The amplitude's structure.** The exact one-particle-to-vacuum amplitude is

$$
\mathcal{A}_{1\to0}=A_1+A_3+A_5+\cdots,
$$

with $A_{2k+1}$ the amplitude with $k$ pairs created in addition to the original particle. The truncation keeps $A_1$ and drops the rest.

**The dropped terms' size.** $A_3\sim A_1\times e^{-\pi m^{2}/(2qE)}$, because each additional pair costs one exponential's half. So the truncation's error is of order $e^{-\pi m^{2}/(2qE)}=e^{-\pi E_c/(2E)}$.

**Why the half-exponential.** Because the one-particle amplitude's pairs are created in *addition* to the original particle, and the pair's action is half the vacuum's. The factor $\tfrac12$ in the exponent is the article's key number, and it is why the truncation's error is *larger* than the vacuum's rate.

**Why the error is not of order $q$.** Because the exponential has no power-series expansion in $q$. A perturbative error estimate would say "the correction is $\mathcal{O}(q^{2})$" and be wrong by an exponential. The article's first lesson is that the error's order is the exponential's and not the coupling's.

## Where the Truncation Is Safe

**The condition.** $e^{-\pi E_c/(2E)}\ll1$, i.e. $E\ll E_c/10$ roughly.

**Why the condition is the field's.** Because the error is a function of $E/E_c$ alone. In weak fields the error is astronomically small; the truncation is exact for practical purposes.

**What the corpus's old articles' fields are.** They are weak by the condition's standard — the fields in the old pair-creation articles are model fields, and the articles' results are leading-order. The truncation is safe there, and the articles' numbers are correct to the exponential's accuracy.

**Why the condition fails near $E_c$.** Because the exponential becomes order one, the dropped terms are as large as the kept one, and the truncation's "result" is not an approximation to anything. The article's warning is for the strong-field regime.

## What the Truncation Gets Right

**The transmission coefficient.** The one-particle transmission coefficient is exact in the truncation's order, and the corpus's old results are correct to that order.

**The leading pair amplitude.** The one-pair creation amplitude is the truncation's $A_3$, and it is correct at leading exponential order.

**The Klein paradox's resolution.** The old articles' resolution of the Klein paradox — that the "paradoxical" transmission is pair creation — is qualitatively correct, and quantitatively correct at leading order. The truncation's error does not affect the qualitative resolution.

**What it gets wrong.** The feedback, the multi-pair correlations, and the exact rate. The first two are dropped, and the third is the Schwinger series (7.4), which the truncation cannot produce.

## Why the Old Articles' Framing Is Still Useful

**The physical picture.** The first-quantised picture — a wavefunction scattering off a step, with the "negative-energy" component interpreted as pair creation — is the clearest *explanation* of the Klein paradox. The second-quantised picture is the correct *calculation*, and the first-quantised one is the correct *story*.

**Why the story is not the calculation.** Because the story has no rate, no vacuum, and no statistics. The story can say "pairs are created"; only the calculation can say how many, and with what sign for fermions versus bosons.

**What the corpus should do with the old articles.** Keep them for the picture and cite them as leading-order. The article's recommendation is the citation practice, and it is the reason the article exists.

**What the corpus should not do.** Present the old results as exact. The truncation's error is exponential, and the presentation as exact would be a claim the truncation cannot support.

## The Systematic Expansion

**The structure.** The exact amplitude is a series in $e^{-\pi E_c/(2E)}$, and the truncation keeps the first term. The systematic expansion keeps more, and its terms are the multi-pair amplitudes.

**Why the expansion is not the loop expansion.** Because its parameter is the exponential and not $q$. The two expansions are different, and a calculation can be exact in one and leading in the other. The Schwinger rate is exact in $q$ (it is a one-loop result) and exact in the exponential (it is the full sum over $n$); the truncation is exact in $q$ and leading in the exponential.

**What the systematic expansion would give.** The multi-pair correlations, the backreaction, and the approach to the plasma's equilibrium. None is computed in this category, and the article names them as the truncation's beyond.

**Why the naming is the article's service.** Because it tells a reader what the corpus does *not* contain. A category's honesty is its statement of its omissions, and this article is one of them.

## The Derivation, Step by Step

**Step one: write the exact amplitude.** The one-particle-to-vacuum amplitude is the sum over all numbers of pairs, $\mathcal{A}=\sum_k A_{2k+1}$. Each term is a Feynman diagram with $2k+1$ external legs in the field and no external pairs.

**Step two: factor the exponential.** Each additional pair contributes a factor $e^{-\pi m^{2}/(2qE)}$, because the pair's action is half the vacuum's. The amplitude is therefore $A_1$ times a series in that factor, and the series' ratio is the factor itself.

**Step three: identify the truncation.** Keeping $A_1$ alone is the pair-free truncation. Its error is the ratio times $A_1$, which is the factor times the kept term.

**Step four: compare with the vacuum's rate.** The vacuum's rate's series has ratio $e^{-\pi m^{2}/(qE)}$, twice the amplitude's exponent. So the amplitude's error is the *square root* of the rate's suppressed factor, which is why the truncation's error is larger than the rate's smallness suggests.

**Step five: locate the breakdown.** The truncation fails when the ratio is order one, which is $E\sim E_c/2\pi$. The article's regime statement is that threshold.

**Why the derivation is short.** Because the structure is a geometric series and the physics is the exponent's half. The derivation's brevity is not a defect; it is the statement that the truncation's error is a single number, and the number is the exponent.

## Objections

**"Is the truncation ever exactly right?"** Only in the formal limit $E\to0$, where the factor vanishes. For any finite field the truncation is an approximation, and the article's claim is the approximation's order.

**"Does the truncation's error affect the Klein paradox's resolution?"** No. The paradox's resolution is qualitative — the "transmission" is pair creation — and the qualitative claim survives any error smaller than the effect itself. The truncation's error is a correction to the rate, not a correction to the mechanism.

**"Why not simply use the exact rate (7.4) everywhere?"** Because the old articles' questions are one-particle questions — what is the transmission coefficient — and the exact rate does not answer them. The truncation answers the one-particle question at leading order, and the exact theory answers the vacuum question exactly. The two are different questions.

**"Is the error really exponential and not a power?"** Yes. The ratio is $e^{-\pi m^{2}/(2qE)}$, and its expansion in $q$ is identically zero at every order. No power-series estimate can bound it, which is why a perturbative error analysis would be wrong.

**"Could the truncation be systematically improved by keeping $A_3$?"** Yes, and the improvement is the systematic expansion's first correction. The article does not compute it, and it names it as the truncation's beyond.

## Against the Standard Model

**The analogue.** The Standard Model's treatment of the Schwinger effect uses the same exact rate, and its strong-field regime is the same non-perturbative problem. The truncation is a feature of the *first-quantised* literature and not of the display, and the article's comparison is between two calculational frameworks rather than two theories.

**What the display does differently.** It computes the rate from the effective action's imaginary part, exactly as 6.3 does, and it never truncates. The model's advantage is that its effective action is one loop and exact in the field, and its disadvantage is that the same limitation in scope applies.

**What the truncation teaches about the corpus.** That a corpus can contain both a correct calculation and a correct *picture* of the same effect, and that the two should be cited differently. The article's recommendation is the citation practice, and the practice is the corpus's own hygiene.

## The Truncation's Formal Statement

**The projection.** Let $P_1$ be the projector onto the one-particle sector. The truncated evolution is $P_1UP_1$, and the exact evolution is $U$. The difference is $P_1U(1-P_1)U P_1$, which is the amplitude for leaving and returning to the one-particle sector.

**The error's order.** The leaving amplitude is $e^{-\pi m^{2}/(2qE)}$ per pair, so the difference is of that order. The formal statement agrees with the article's physical estimate, and the agreement is the derivation's check.

**The unitarity's failure.** The truncated evolution is not unitary, because probability leaks into the dropped sectors. The leakage is the truncation's signature, and it is the reason the truncation cannot be used for a rate.

**The rate's absence.** A rate requires a sum over final states, and the truncation has one final state. So the truncation has no rate, and the Schwinger effect's rate is outside its reach.

**The regime's boundary.** The truncation is accurate when the leakage is small, and the boundary is $E\ll E_c$. The boundary is the article's condition, and its derivation is the leakage's estimate.

**The repair.** Keeping $P_1+P_2$ reduces the error to the next exponential's order, and the systematic expansion is the sequence of projectors. The article names the repair and does not compute it.

## Where the Truncation Appears in the Corpus

**The pair-creation articles.** They compute the transmitted wave's amplitude, which is $P_1UP_1$'s matrix element. The computation is the truncation's, and the articles' numbers are the truncated ones.

**The Klein-paradox articles.** They interpret the "transmission" as pair creation, which is correct, and they compute it in the truncated framework. The interpretation is the picture's, and the number is the truncation's.

**The Dirac-sea articles.** They present the sea as a filled set of states and the pair creation as a hole's escape. The picture is the first-quantised one, and the article's ledger is the statement of what the picture omits.

**The consistent use.** Cite the old articles for the picture and for the leading-order number, and cite 7.4 for the rate. The citation practice is the article's recommendation, and it is the corpus's hygiene.

**The inconsistency to avoid.** Presenting the truncated number as exact. The number is leading-order in the exponential, and the presentation as exact overstates it.

**The lesson.** A corpus can contain a truncation and an exact calculation of the same effect, and the two are not in conflict if the truncation's order is stated. The article's service is the statement.

## Summary

The pair-free truncation keeps the one-particle sector and drops the multi-pair amplitudes. Its error is of order $e^{-\pi E_c/(2E)}$, which is exponential and not perturbative. The truncation is safe for $E\ll E_c$, exact in the coupling at its order, and catastrophic near $E_c$. The old articles' picture is right and their numbers are leading-order, and the article's recommendation is to cite them that way.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_{2k+1}$ | the amplitude with $k$ extra pairs |
| $e^{-\pi E_c/(2E)}$ | the truncation's error |
| $E_c$ | the critical field |
| one-particle sector | the truncated state space |

## Further Reading

- *The Schwinger Effect: Vacuum Persistence in a Constant Field*, the exact rate the truncation cannot produce.
- *Pair Creation in a Bounded Region in Biquaternionic Form*, the corpus's truncated calculation.
- *The Dirac Sea, Hole Theory and Antimatter in Biquaternionic Form*, the first-quantised picture.
- *The Euler–Heisenberg Action*, the effective action whose imaginary part is the rate.
