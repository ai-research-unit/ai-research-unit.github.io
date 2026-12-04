# __The Ladder and the Cancelling Log: The Eikonal as Exponentiated Exchange__

----> <a href="../articles_physics_simplified/the-ladder-and-the-cancelling-log-the-eikonal-as-exponentiated-exchange_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *Diagram and the Cross Section* slot of the short-wavelength corner, and its question
is what the eikonal is diagrammatically. The eikonal amplitude is the exponential of the one-exchange phase, and an
exponential is a sum of powers. The article asks which diagrams the powers are, and which logarithm cancels in the
sum.

**The claim.** The eikonal amplitude is the ladder: the sum of all $n$-photon exchange diagrams with the exchanges
ordered along the ray. The sum exponentiates because each $n$-rung ladder carries $n$ times the one-rung phase, and
the $1/n!$ of the exponential is the ordering's count. The cancelling logarithm is the infrared one, and it cancels
in two distinct senses that must not be confused: inside the amplitude it cancels out of the power series and into
the exponent, where it survives once as the phase's argument; in the inclusive cross section it cancels against the
real emission's log, which carries the opposite sign at every order. The first is a rearrangement, the second is a
cancellation.

**The answer.**

$$
\boxed{\;
\mathcal M_{\mathrm{eik}}=\sum_{n=0}^{\infty}\frac{(i\chi)^{n}}{n!}=e^{i\chi},
\qquad
\chi=2Z\alpha\ln\frac{b_0}{b},
\qquad
n\chi\ \text{from the }n\text{-rung ladder,}\ \frac{1}{n!}\ \text{from the ordering}
\;}
$$

**What this article is not.** It is not the Bloch–Nordsieck theorem, which cancels real emission against virtual
exchange in the cross section; it is not the Coulomb phase's evaluation, which is the previous article's; and it is
not a claim that the log vanishes. It is the exponentiation's diagrammatic content, and the precise sense of the
word "cancelling".

**The standing conventions.** The charge is $e$, the target's $Ze$, the phase $\chi$ as in the previous article, and
the infrared logarithm is $\ln(b_0/b)$ with $b_0$ the reference length. The ladder's rungs are the exchanges; the
ray's ordering is the eikonal's.

## The Diagram and the Cross Section

The ladder's diagrams are the exchanges, and their sum is the exponential.

**The one-rung diagram.** A single photon exchange gives the Born amplitude, whose phase is $\chi$. The amplitude is
$i\chi$ at leading order, and its infrared logarithm is the Coulomb logarithm.

**The two-rung diagram.** Two exchanges, ordered along the ray, give $(i\chi)^{2}/2$: the factor $1/2$ is the
ordering's, because the two orderings of the same pair of exchanges are the same diagram in the eikonal limit. The
diagram's own logarithm is $2\ln(b_0/b)$ — twice the one-rung's — and the $1/2$ is what makes the product
$(i\chi)^{2}/2$ rather than $2i\chi$.

**The $n$-rung diagram.** By induction, $n$ ordered exchanges give $(i\chi)^{n}/n!$: the $n$-fold logarithm and the
$1/n!$ of the orderings. The sum over $n$ is the exponential.

**Why the ordering matters.** In the eikonal limit the exchanges are soft and collinear with the ray, and their
ordering along the ray is the only distinction between diagrams that differ by the exchange of two rungs. The
$1/n!$ is therefore not a convention: it is the number of orderings of $n$ distinguishable rungs, and the
distinguishability is the ordering.

**The cross section.** The amplitude's modulus squared is $|e^{i\chi}|^{2}=1$ for a pure phase, so the ladder alone
gives no cross section; the cross section comes from the transverse dependence, the Fourier transform of the phase,
as the previous article's Rutherford calculation shows. The exponentiation is the amplitude's structure, and the
observable is its transform.

**Where the log goes.** The logarithm does not disappear from the amplitude: it is the phase's content. What
"cancels" inside the amplitude is the log's *growth with $n$*: a sum of ladders taken term by term would give
$\sum_n n\ln(b_0/b)$, which diverges; the exponentiation gives $\exp(i\chi)$, whose logarithm is $\chi$ once.
The compensation is the ordering's $1/n!$, and the article states it because "cancelling log" is easily misread as
"the log is zero".

**The real-virtual reading.** The same logarithm appears in the real emission with the opposite sign, so in the
inclusive cross section the two cancel at every order of $\alpha$; that is Bloch–Nordsieck's theorem and the next
article's subject. The cancellation is between the ladder and the emission and not inside the ladder, and the
exponentiation is what makes the two statements compatible: the emission's sum exponentiates the same phase with the
opposite sign, so a pure phase times its conjugate is one and the residue is the transverse transform. One log,
three statements — exponentiated in the amplitude, cancelled in the inclusive rate, and finite in both.

## The Regulator and the Subtraction

The ladder's logarithms are infrared, and the regulator is the same as the phase's.

**The infrared cutoff.** Each rung's logarithm is cut at $b_0$, the reference length. The cutoff is the same for every
rung, because the exchanges are all soft and the eikonal's ray is fixed. The cutoff's independence of $n$ is what
makes the $n$-rung log exactly $n$ times the one-rung log.

**The ultraviolet.** The exchanges' ultraviolet region is cut by the eikonal's own approximation: the soft exchange
must have a wavelength longer than the ray's transverse resolution. The ultraviolet cutoff is the eikonal's, and it
is not the mass.

**The subtraction.** No counterterm is needed: the ladder's divergences are the phase's constant, which is
unobservable. The subtraction is the choice of $b_0$, as in the previous article.

**The check.** The exponentiated amplitude's expansion reproduces the Born series term by term, and the $n$-th term's
logarithm is $n\chi$ with the $1/n!$. That reproduction is the check that the ladder's counting is right, and it is
the only check the exponentiation needs.

## The Chain

The chain from the density to the cross section has four links, and the ladder is the third.

**The density.** Maxwell plus Dirac, with the soft exchanges as the field's quanta and the ray as the eikonal's
matter line.

**The one-exchange amplitude.** The Born amplitude's phase, with its infrared logarithm. The link is exact in the
charge and leading in the eikonal.

**The ladder.** The ordered exchanges, summed. The link is the exponentiation, and it is exact in the eikonal limit
because the ordering is the only distinction between the diagrams.

**The transform.** The Fourier transform of $e^{i\chi}$, which gives the cross section. The link is the observable,
and it is where the phase becomes a measurement.

**The chain's length.** The chain is short because the eikonal replaces the sum over diagrams by a phase. The
article states the chain because the exponentiation is often presented as an ansatz; here it is the fourth link of a
derivation.

## The Applications

The exponentiation is applied wherever a fast charge crosses a soft field.

**The multiple-scattering profile.** A fast particle crossing a foil exchanges many soft photons with the atoms, and
the ladder's exponential gives the angular distribution's shape: the sum of many small deflections is a Gaussian
whose width is the phase's variance. The application is the exponentiation's, and the eikonal is its derivation.

**The Coulomb phase's accumulation.** In a thick target the phase accumulates along the path, and the exponential's
argument is the integral of the single-scattering phase over the path. The application is the eikonal's composition
law: phases add, and the amplitude exponentiates.

**The interference's suppression.** Two paths with different accumulated phases interfere with the phase difference
in the exponent, and the interference's visibility is the exponential's modulus. The application is the ladder's,
and it is where the phase's reality matters.

**The failure at large angle.** At large angles the exchanges are no longer ordered along a single ray, the ladder
is not the whole sum, and the exponentiation fails. The application's limit is the eikonal's, and the article states
it because the ladder is exact only in the corner.

**The relation to the next article.** The ladder is the virtual part. The next article computes the one-loop
statement of the real-virtual cancellation and shows that the log which survives it is the *double* logarithm,
$\alpha\ln^{2}(E/\Delta E)$: the single log is cancelled at every order, and the squared one is cancelled only by
the resummation. The article keeps the three apart — reorganised here, cancelled there, resummed elsewhere.

## The One-Loop Coefficient

**The one-loop coefficient of the phase.** Expanding the exponential to second order gives the two-exchange term,
and its coefficient is fixed by the single exchange's phase: the exponential's series is the ladder's sum, so the
coefficient is the square of the first term divided by two.

**The log's origin.** The two-exchange term's integral over transverse momenta runs between the small momentum
transfer set by the screening or the impact parameter and the large one set by the wavelength. The ratio's logarithm
is the cancelling log, and its coefficient is fixed by the single exchange's $1/q^{2}$.

**The cancellation.** The virtual correction's log and the real emission's log have opposite signs and equal
coefficients, so their sum is finite and the remainder is the corner's double-log article's subject. The cancellation
is exact at leading logarithm and it is a consequence of the exponentiation.

**What the coefficient is not.** It is not the beta function's: the log here is a ratio of two momentum transfers in
a fixed Coulomb field, and the beta function's log is a ratio of two scales of the running coupling. The two share a
coefficient only when the coupling runs, which the corner's fixed charge does not do.

## Neighbouring Objects, Deformations and Branches Not Taken

**The deformation to the full exponentiation.** Yennie–Frautschi–Suura exponentiate the soft photons' emission to all
orders, and the exponentiation's exponent is the one-loop coefficient summed geometrically. The deformation is the
corner's result taken seriously at all orders, and it confirms that the ladder's sum is the exponential rather than a
truncated series.

**The deformation to a running coupling.** Allowing the charge to run replaces the fixed $\alpha$ inside the logarithm
by the coupling at the momentum transfer, and the log becomes the running's. The deformation's first effect is
$(Z\alpha)^{2}\alpha$ in the phase, and it is smaller than the corner's truncation by one power.

**The branch with two large logs.** When both the momentum transfer and the energy are large, two logarithms appear
and their coefficients are the cusp's. The branch is outside the corner's kinematics, which has one large ratio at a
time.

**The branch not taken.** One could compute the ladder by solving a differential equation in impact parameter rather
than by summing diagrams. The branch gives the same exponential and makes the cancellation transparent, and it is the
form the corpus uses when the phase is needed beyond leading order.

**The ladder's terms.** The $n$-th ladder diagram contributes $(i\chi)^{n}/n!$ after the sum, which is the
exponential's term. The series' convergence is the phase's smallness in the coupling, and the exponentiation is the
statement that the ladder's sum is the exponential rather than its truncation.

**The cancellation's locus.** The real emission's log comes from the phase space of an emitted photon, the virtual
correction's from a loop's momentum, and their coefficients are equal and opposite because both are the same soft
integral with a sign. The cancellation is a Ward identity's consequence, and it is exact at leading logarithm.

**The log's argument.** The logarithm's argument is the ratio of the large momentum transfer, of order the inverse
wavelength, to the small one, of order the inverse impact parameter or the screening length. The ratio is large in
the corner's regime, and its logarithm is the article's cancelling log.

**The two logarithms' signs.** The virtual correction's logarithm is negative for the elastic amplitude, because the
loop removes probability from the elastic channel; the real emission's is positive in the inclusive sum, because the
emission adds states. Their sum is the finite remainder, and the remainder is what the double-log article computes.

**The sum's convergence.** The ladder's series converges when $Z\alpha\ln\ll1$, and its logarithm is large only in
the corner's regime where the impact parameter spans many decades. The convergence and the size of the log are the
same condition, and the exponentiation is what makes the series summable when it is.
## Checks

1. The amplitude. $\mathcal M_{\mathrm{eik}}=e^{i\chi}$.
2. The expansion. $\sum_n(i\chi)^{n}/n!$.
3. The one-rung. $i\chi$.
4. The two-rung. $(i\chi)^{2}/2$; log $2\ln(b_0/b)$.
5. The $n$-rung. $(i\chi)^{n}/n!$; log $n\ln(b_0/b)$.
6. The ordering. $1/n!$ counts the rungs' order along the ray.
7. The modulus. $|e^{i\chi}|^{2}=1$; the cross section is the transform.
8. The two cancellations. Of the log's growth with $n$ in the amplitude; of the log itself against the real
emission in the inclusive rate.
9. The regulator. $b_0$, the same for every rung.
10. The ultraviolet. The eikonal's resolution, not the mass.
11. The subtraction. The choice of $b_0$; no counterterm.
12. The check. The Born series' reproduction term by term.
13. The multiple scattering. A Gaussian profile from the exponentiated phase.
14. The composition. Phases add over the path.
15. The limit. Large angles, where the ray's ordering fails.

## Summary

The eikonal amplitude is the ladder sum: $n$ ordered exchanges give $(i\chi)^{n}/n!$, and the sum is the
exponential. Each rung carries the same infrared logarithm, so the $n$-rung log is $n$ times the one-rung's; the
exponentiation converts that growth into the phase and the $1/n!$ is the ordering's count. In the inclusive rate the
same log cancels against the real emission's, with the opposite sign.

| quantity | expression |
|---|---|
| amplitude | $e^{i\chi}$ |
| $n$-rung | $(i\chi)^{n}/n!$ |
| $n$-rung log | $n\ln(b_0/b)$ |
| cancellation, in the amplitude | of the log's growth with $n$ |
| cancellation, in the rate | of the log against the real emission |
| regulator | $b_0$ |
| observable | the transform of $e^{i\chi}$ |

The article's point is that "cancelling log" means the log is reorganised, not removed: the ladder's factorial
growth is compensated by the ordering's $1/n!$, and the result is a phase whose logarithm is the one-rung's.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal M_{\mathrm{eik}}$ | the eikonal amplitude |
| $\chi$ | the one-exchange phase |
| $n$ | the ladder's rung count |
| $1/n!$ | the orderings' count |
| $b_0$ | the infrared reference length |

## Further Reading

- [The Coulomb Phase](the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford.html). The phase the ladder exponentiates.
- [Bloch–Nordsieck at One Loop](bloch-nordsieck-at-one-loop-the-double-log-the-corner-produces.html). The real-emission cancellation, a different log.
- [The Leading-Order Tree Diagrams as the Stationary Phase](the-leading-order-tree-diagrams-as-the-stationary-phase-and-the-ladder-to-the-observables.html). The ladder in the corpus's tree-level language.
- [Two Ratios That Are Not One](two-ratios-that-are-not-one-the-wavelength-ratio-of-the-photon-and-the-compton-wavelength-of-the-electron.html). The eikonal parameter the ordering needs.
- [The Spin Along the Ray](the-spin-along-the-ray-bmt-and-the-coincidence-of-the-two-ratios-on-a-massive-carrier.html). The spin's transport along the same ray.
- [The Classical Limit of the Coulomb Scattering](../articles_internal/archives/Standard Model Approximations/coulomb-scattering-and-rutherfords-formula-in-biquaternionic-form.html). The orbit the phase reconstructs.
