# __The Schwinger Effect: Vacuum Persistence in a Constant Field__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="the-schwinger-effect-vacuum-persistence-in-a-constant-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** In a constant electric field the vacuum decays, and the fermion's rate differs from the scalar's by an **alternating sign** — the exclusion principle at the level of the vacuum. The decay is the model's most dramatic prediction, and it is the one place where the difference between the two matter carriers is not a coefficient but a *structure*.

**Why the effect needs an operator field.** Because the rate is a vacuum expectation, not a one-particle process. The corpus's older pair-creation articles scatter one wavefunction off a step and read off a transmission coefficient; that calculation cannot produce a rate, because a rate requires a vacuum that can decay. The Schwinger effect is the statement that the vacuum is unstable, and only the quantised theory has a vacuum.

**Why the two carriers differ.** Because the $n$-pair amplitude is symmetric for bosons and antisymmetric for fermions. The scalar's series is $\sum n^{-2}e^{-n\pi m_0^{2}/qE}$ with all terms positive; the fermion's is the same with $(-1)^{n+1}$, so its terms alternate. The alternation is the Pauli principle's signature, and it is the article's centre.

**What the article does not do.** It does not derive the rate from the proper-time integral in full — the derivation is sketched and cited — and it does not discuss the backreaction or the plasma's subsequent evolution. It states the two rates, the alternation, and the critical field.

**Standing.** The quantised fields of §3, the effective action of 6.3 (the rate is its imaginary part), and a constant field $\vec E$.

## The Setup

**The field.** A constant electric field $\vec E$ in the $z$-direction, with the potential $\tilde A_0=-Ez$ in the $z$-direction's gauge.

**The vacuum.** The state annihilated by all $a$ and $b$. In the presence of the field the notion of "particle" is time-dependent, and the vacuum at early times is not the vacuum at late times. The overlap between the two is the persistence probability.

**The rate.** $\Gamma=-\ln|\langle0_{\text{out}}|0_{\text{in}}\rangle|^{2}/(VT)$, the decay rate per unit volume and time.

**Why the definition needs both vacua.** Because a constant field has no ground state with a conserved particle number: the field does work on any charge, and the work goes into pairs. The two vacua are the two asymptotically free regions, and their overlap's modulus is the persistence.

## The Rate

**The scalar's.**

$$
\Gamma_{\text{scalar}}=\frac{(qE)^{2}}{8\pi^{3}}\sum_{n=1}^{\infty}\frac{1}{n^{2}}\exp\Bigl(-\frac{n\pi m_0^{2}}{qE}\Bigr).
$$

**The fermion's.**

$$
\Gamma_{\text{fermion}}=\frac{(qE)^{2}}{8\pi^{3}}\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n^{2}}\exp\Bigl(-\frac{n\pi m_{1/2}^{2}}{qE}\Bigr)\times 2 .
$$

**Why the $n$-th term is the $n$-pair amplitude.** Because the proper-time integral's periodic structure gives a sum over windings, and the $n$-th winding is the amplitude for $n$ pairs. The $1/n^{2}$ is the winding's measure, and the exponential is the action of the $n$-pair configuration.

**Why the exponential is $e^{-n\pi m^{2}/qE}$.** Because the pair's action is the area swept in the $t$–$z$ plane, and the area's minimum is $\pi m^{2}/(qE)$. The exponential's smallness is the statement that pair creation is non-perturbative: it is $e^{-1/q}$, which no power series in $q$ can produce.

**Why the fermion has a factor two.** Because the fermion has two spin states and the scalar has one complex component's two real ones; the spin sum gives the two. The factor is the spin degeneracy and not a statistics sign.

## The Alternation

**The observation.** The scalar's series has all terms positive; the fermion's alternates.

**Why the scalar's is positive.** Because bosons add coherently: the $n$-pair amplitude is the $n$-th power of the one-pair amplitude, and the power is positive.

**Why the fermion's alternates.** Because fermions are Pauli-blocked: the $n$-pair intermediate state has a sign $(-1)^{n+1}$ from the anticommutation needed to arrange the pairs. The sign is the same sign that 2.2's Dirac bracket produces, appearing here as a *rate*'s structure.

**Why the alternation is physical.** Because the two series have different sums. The scalar's sum is $\pi^{2}/6$ times the prefactor in the small-field limit; the fermion's is $\pi^{2}/12$. The ratio is two, and the difference is the exclusion principle's contribution to the vacuum's instability.

**Why the alternation is the article's sharpest statement.** Because it is the one place where the two carriers' *statistics* — not their spin degeneracy, not their trace — changes an observable qualitatively. The vacuum persistence is a rate, and the rate's series' sign is statistics.

## The Critical Field

**The definition.** $E_c=m^{2}c^{3}/(q\frac{1}{2\pi})$, and for the electron $E_c\approx5.12\times10^{-44}$.

**Why $E_c$ is the scale.** Because the exponential's argument is $\pi m^{2}/(qE)=\pi E_c/E$. At $E=E_c$ the one-pair term is $e^{-\pi}\approx0.043$, and the series converges slowly; below it, the exponential suppresses everything.

**Why the field is not reachable in the laboratory.** Because $E_c$ is four orders of magnitude above the strongest static fields. The effect is observed only in analogues — graphene, strong lasers' foci — and the article's numbers are the model's, not the laboratory's.

**Why the effect is nevertheless a prediction.** Because the rate's *form* is fixed by the model's structure: the exponential's argument, the prefactor's $q^{2}$, and the series' alternation are all consequences. A theory that did not have a quantised charged field could not produce the form, and the form's confirmation in analogues is a confirmation of the structure.

## The Two Series in the Small-Field Limit

**The scalar's sum.** $\sum n^{-2}=\pi^{2}/6$, so $\Gamma_{\text{scalar}}\to\frac{\pi^{2}}{6}\frac{(qE)^{2}}{8\pi^{3}}e^{-\pi E_c/E}$.

**The fermion's sum.** $\sum(-1)^{n+1}n^{-2}=\pi^{2}/12$, so $\Gamma_{\text{fermion}}\to\frac{\pi^{2}}{12}\frac{(qE)^{2}}{8\pi^{3}}e^{-\pi E_c/E}\times2$.

**Why the fermion's sum is half the scalar's.** Because the alternating series' sum is half the positive one's. The identity is a standard one, and its physical content is the exclusion principle's suppression.

**Why the factor of two restores parity.** The fermion's spin degeneracy doubles its rate, and the alternation halves it, so the two effects cancel in the leading term. The cancellation is a coincidence of the two factors, and the article notes it rather than relying on it.

**What happens at higher orders.** The alternation's effect grows with $n$'s relative weight, so the fermion's rate's *corrections* differ from the scalar's even though the leading terms are equal. The article's statement is about the full series and not only the leading term.

## What the Rate Confirms

**The vacuum's instability.** The rate is nonzero for any $E>0$, and it is the statement that the vacuum is not the ground state in a constant field. The instability is the model's most direct consequence of the quantised charged field.

**The pair creation's non-perturbative nature.** The rate is $e^{-1/q}$, which is invisible to every order of perturbation theory. The model's perturbative expansion (§5) cannot see it, and the Schwinger effect is the statement that the theory has non-perturbative physics.

**The statistics' observability.** The alternation is a statistics effect in a rate. The article's claim is that statistics is not only a bookkeeping device for identical particles; it is a structure that changes a vacuum's decay.

**What the rate does not confirm.** It does not confirm the model's specific carrier content, because any charged scalar and any charged fermion would produce the same forms. The rate's *existence* is general; its *coefficients* are the model's.

## The Proper-Time Derivation, Sketched

**The starting point.** The one-loop effective action in a constant field is the logarithm of the fermion determinant, $\Gamma=-i\ln\det(i\slashed D-m)$. The determinant's proper-time representation turns it into an integral over a Schwinger parameter $s$, and the field's presence makes the integral's trace a heat kernel on the field's spectrum.

**The heat kernel's structure.** In a constant field the kernel's trace is known exactly: the field's spectrum is a set of Landau levels, and the trace's sum is a theta function. The theta function's periodic structure is what produces the sum over windings, and the winding sum is the sum over $n$ in the rate.

**The imaginary part.** The proper-time integral's contour, rotated to the imaginary axis, passes a pole when the field exceeds the critical value; the pole's residue is the imaginary part, and the imaginary part is the rate. The rate's exponential is the residue's, and the exponential's argument is the minimum action.

**The winding interpretation.** The $n$-th winding is a classical configuration in which the pair's worldline wraps the Euclidean time circle $n$ times. The configuration's action is $n$ times the one-pair action, and the sum over windings is the sum over configurations. The interpretation is the reason the rate is a sum and not a single exponential.

**The prefactor.** The $(qE)^{2}/8\pi^{3}$ is the two-loop-order measure of the field's classical configuration, and its $q^{2}$ is the pair's coupling. The prefactor is the same for both carriers up to the spin degeneracy, and its mass-independence is the statement that the prefactor is kinematic.

**The check against 6.3.** The effective action's imaginary part must equal the rate, and the check is that the Euler–Heisenberg series' imaginary part reproduces the sum. The two calculations are the same determinant from two sides, and the check is the article's consistency condition.

## The Reader's Objections

**"Why is the effect non-perturbative?"** Because the rate is $e^{-\pi m^{2}/qE}$, and the exponential's expansion in $q$ is identically zero. A perturbative expansion in $q$ has no term of any order that reproduces the exponential, and the effect is invisible to every order of §5's series.

**"Why does the fermion's series alternate?"** Because each additional pair's intermediate state carries a sign $(-1)^{n+1}$ from the anticommutation needed to arrange the pairs. The sign is the exclusion principle's, and it is the same sign that 2.2's bracket produces.

**"Is the scalar's rate really larger?"** Its series' sum is larger by a factor of two in the small-field limit, before the spin degeneracy. With the degeneracy the leading terms agree, and the article's statement is about the series' structure and not only its first term.

**"Why is the critical field so large?"** Because it is built from the mass squared and the charge, and the electron's mass is small in energy units. The largeness is the electron's, and a heavier carrier would have a larger critical field.

**"What happens to the created pairs?"** They accelerate in the field, separate, and form a current that screens it. The backreaction is the plasma's evolution, and the article does not compute it. The rate is the production's leading term, and the screening is the next problem.

## The Energy Budget

**The field's energy density.** $\tfrac12E^{2}$ before pair creation. After a pair is created the field has done work $qE\cdot d$ over the separation $d$, and the pair's energy is $2m$ plus the field's work.

**The tunnelling length.** A pair must separate by $d=2m/(qE)$ before it is on shell. That distance is the barrier's width, and it is the length the virtual pair must stretch.

**The barrier's height.** The energy deficit at separation $d$ is $2m-qEd$, which vanishes at the tunnelling length. The Euclidean action is the integral of the deficit over the separation, and it evaluates to $\pi m^{2}/(qE)$.

**The exponent's meaning.** The action is the area under the deficit curve, and the area is $\pi m^{2}/(qE)$. The exponential's smallness is that area's largeness, which is the statement that the barrier is wide.

**The pressure's anisotropy.** The field's stress tensor is $\mathrm{diag}(\tfrac12E^{2},-\tfrac12E^{2},-\tfrac12E^{2},\tfrac12E^{2})$ in the field's frame. The pair creation reduces the longitudinal pressure, and the reduction is the field's energy going into pairs.

**The backreaction's sign.** The created pairs form a current opposing the field, so the field is screened. The screening is the Maxwell equation's source, and the article's rate is the source's leading term.

**Why the budget matters.** It shows that the effect is not a mathematical artefact: energy is conserved, the field pays for the pairs, and the tunnelling length is where the payment balances.

## Summary

A constant electric field makes the vacuum decay, with rate $\propto(qE)^{2}e^{-\pi m^{2}/qE}$. The scalar's series is positive and the fermion's alternates, the alternation is the Pauli principle's signature, and the critical field is the scale at which the exponential stops suppressing. The effect is non-perturbative, unreachable in static laboratory fields, and confirmed in analogues.

## Summary of Notation

| symbol | meaning |
|---|---|
| $E$ | the constant electric field |
| $E_c=m^{2}c^{3}/(q\frac{1}{2\pi})$ | the critical field |
| $\Gamma$ | the decay rate per unit volume and time |
| $n$ | the winding number, the number of pairs |
| $(-1)^{n+1}$ | the fermionic alternation |

## Further Reading

- *The Euler–Heisenberg Action*, whose imaginary part is this rate.
- *The Dirac Sea, Hole Theory and Antimatter in Biquaternionic Form*, the one-particle picture this article supersedes.
- *Pair Creation in a Bounded Region in Biquaternionic Form*, the corpus's older, one-particle calculation.
- *The Axial Anomaly with One Species*, the other place statistics changes a rate's structure.
