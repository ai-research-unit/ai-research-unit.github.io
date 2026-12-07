# __The Electrodynamic Effective Theory: Euler–Heisenberg, the Derivative Cut, and the Media Background__

----> <a href="../articles_physics_simplified/the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** This is the effective-theory slot of *Biquaternion Universe Quantum Electrodynamics*, and its question is
what the category becomes below the electron mass. Above the cut the charged fermion is a degree of freedom; below it
the fermion is gone and its loop is a set of local coefficients multiplying powers of the field strength. The article
states what the category becomes below the electron mass: Maxwell plus four field-strength powers, with coefficients
the fermion determinant fixes.

**The claim.** Integrating out the charged fermion at the scale $m_e$ produces the Euler–Heisenberg density. Its two
structures are $F^{2}$ and $G^{2}$ squared, its coefficient is $\alpha^{2}/m^{4}$, and the ratio of the two
coefficients is $4:7$. The effective theory is the category's own low-energy limit, and its two predictions are
vacuum birefringence and the critical field.

**The answer.**

$$
\boxed{\;
\mathcal L_{\mathrm{EH}}=\frac{2\alpha^{2}}{45m^{4}}\Bigl(4F^{2}+7G^{2}\Bigr),
\qquad
F=\tfrac12\bigl(\vec B^{2}-\vec E^{2}\bigr),\quad G=\vec E\cdot\vec B,
\qquad
B_{\mathrm c}=\frac{m^{2}}{ϙ}=5.12\times10^{-44}
\;}
$$

with $m$ the electron's mass. The charged scalar gives a quarter of the fermion's coefficient and the same ratio.

**What it does not do.** It does not produce pairs, which needs the imaginary part above the threshold, and it does not
include the hadronic contributions, which are an input. The effective theory is the low-energy corner, not the whole.

**Standing.** The conventions are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*: the
metric carries four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the charge is $ϙ$ with $ϙ^{2}/(4\pi)=\alpha$, and
$h$ enters only through the angle $\theta=2\pi S$. The fields are the classical background fields, and the
effective action is the fermion determinant's logarithm.

## The Cut

The derivative cut is the statement that below a scale the heavy field is not a degree of freedom but a coefficient.
The expansion parameter is $p/\Lambda$ with $\Lambda=m_e$, and the cut keeps the terms of dimension four in the light
fields and every power of the heavy field's inverse mass that the matching produces.

**The expansion, stated as a counting.** A local operator of dimension $d$ carries a coefficient of dimension $4-d$,
and the coefficient is made of the heavy mass and the coupling. The light fields' momenta are bounded by $\Lambda$, so
an operator of dimension $d$ is suppressed by $(p/\Lambda)^{d-4}$ relative to the dimension-four terms. The
Euler–Heisenberg operators are dimension eight, so they are suppressed by $(p/m_e)^{4}$, and this is why they are the
first corrections rather than the leading terms.

**The tower.** Above the cut the tower is the fermion's excitations; below it the tower is the local operators
$F^{4}/m^{4}$, $F^{2}G^{2}/m^{4}$, and so on. The first two are dimension eight, and they are the leading terms
because $F^{2}$ alone is the Maxwell term the category already has. [The Derivative Cut](../articles_internal/archives/Approximations/the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html)
states the general rule; [Local and Low Energy](../articles_internal/archives/Approximations/local-and-low-energy-the-derivative-cut.html) states the effective
theory's logic.

| operator | dimension | coefficient | suppression |
|---|---|---|---|
| $F^{2}$ | $4$ | normalisation | none; the Maxwell term |
| $F^{4}$ | $8$ | $\alpha^{2}/m^{4}$ | $(p/m_e)^{4}$ |
| $F^{2}G^{2}$ | $8$ | $\alpha^{2}/m^{4}$ | $(p/m_e)^{4}$ |
| $F^{6}$ | $12$ | $\alpha^{3}/m^{8}$ | $(p/m_e)^{8}$ |

**Why the cut is at the electron's mass.** The lightest charged species sets it. Above the muon the muon's box
contributes too, and the coefficient becomes a sum over the species lighter than the scale, each weighted by
$Q_f^{4}/m_f^{4}$. The sum is dominated by the electron: the muon's weight is smaller by
$(m_e/m_\mu)^{4}=(1.670\times10^{-23}/3.453\times10^{-21})^{4}=5.5\times10^{-10}$, nine orders of magnitude, and the tau's is smaller again.

**The matching, in one sentence.** The cut is not a truncation of the full theory's answers; it is a rewriting of them
in which the heavy loop is solved once and stored in the coefficients, and the matching fixes the coefficients so that
the two descriptions agree below $\Lambda$.

## Euler–Heisenberg

The fermion determinant at one loop, expanded in powers of the field, gives

$$
\mathcal L_{\mathrm{EH}}=\frac{2\alpha^{2}}{45m^{4}}\Bigl(4F^{2}+7G^{2}\Bigr)
=\frac{2\alpha^{2}}{45m^{4}}\Bigl[(\vec E^{2}-\vec B^{2})^{2}+7(\vec E\cdot\vec B)^{2}\Bigr],
$$

with the second form showing the two invariants explicitly. The bracket's first term is the square of the Maxwell
invariant and the second is the square of the pseudoscalar; the coefficients $4$ and $7$ are the trace algebra's, and
the overall $\frac{2}{45}$ is the proper-time integral's.

**The proper-time route.** The determinant is the exponential of a trace logarithm, and the proper-time
representation writes that logarithm as an integral over a parameter $s$:

$$
\ln\det(i\gamma\cdot D-m)
=-\int_0^\infty\frac{\mathrm ds}{s}\,e^{-sm^{2}}\,
\operatorname{tr}e^{s\,\frac{i}{2}\sigma_{\mu\nu}F_{\mu\nu}},
$$

where the trace runs over spinor indices and the field strength is the background's. Expanding the exponential in
powers of $F$ gives a polynomial whose quadratic term is the Maxwell Lagrangian's counterterm and whose quartic term is
the Euler–Heisenberg density. The $s$-integral of $s^{2}e^{-sm^{2}}$ is $2/m^{6}$, and the trace of four
$\sigma$'s supplies the rational coefficient; together they produce $\frac{2\alpha^{2}}{45m^{4}}$.

**The coefficients.** The $4$ multiplies the square of the Maxwell invariant and the $7$ the square of the
pseudoscalar. The ratio is the trace algebra's: the Dirac trace of four $\gamma$'s gives the $4$, and the trace with
one $\gamma_5$ gives the $7$. The scalar loop has no $\gamma_5$ and gives a quarter of the fermion's, with the same
ratio. The quarter is exact, not approximate: the scalar's spin sum is one against the fermion's four, and no other
factor distinguishes the two loops at this order.

**The magnitude.** With $\alpha=1/137.036$ the prefactor is
$\frac{2\alpha^{2}}{45}=2.37\times10^{-6}$, so the density is $2.37\times10^{-6}$ times $F^{4}$ in units of $m_e^{4}$.
In Planck units, $m_e=1.670\times10^{-23}$ and $m_e^{4}=7.775\times10^{-92}$, so the coefficient is
$3.07\times10^{85}$. The smallness is the statement that the vacuum's nonlinearity is quartic in the fields:
two powers of $\alpha$ and four inverse powers of the electron mass.

**Why the result is exact at this order.** The expansion is in $F/F_{\mathrm c}$ with $F_{\mathrm c}=m^{2}/ϙ$ the
critical field, and the two structures are the only gauge-invariant, Lorentz-invariant, parity-even combinations of
four field strengths. The completeness is the fields slot's argument applied at dimension eight. There is no third
structure: $F^{3}$ vanishes in four dimensions because the totally antisymmetric product of three field strengths has
no invariant, and the parity-odd $F\tilde F$ is a total derivative.

**The derivation route.** The proper-time representation of the fermion determinant,
$\ln\det(i\gamma\cdot D-m)=-\int\mathrm ds/s\,e^{-sm^{2}}\,\mathrm{tr}\,e^{s\ldots}$, expands in the field strength
and produces the two structures. The calculation is the section above: the trace gives the $4$ and the $7$, and
the scalar's line is the exact quarter. The expansion's first term is the Maxwell action, the second is the quartic density, and the truncation
drops the sixth power, suppressed by $(p/m_e)^{4}$ again.

## The Dictionary

The matching is the statement that the effective density reproduces the full theory's Green's functions below the
cut. The dictionary has three entries.

**The light fields.** $A_\mu$ keeps its normalisation and its charge; the matching does not shift them, because the
heavy field's loops are already in the coefficients.

**The coefficients.** $\alpha^{2}/m^{4}$ times $4$ and $7$. The matching fixes both, and the ratio is a prediction.
The overall normalisation is fixed by the one-loop determinant; the ratio is fixed by the trace algebra, and the fact
that the same ratio appears for the scalar is the statement that the trace's structure is spin-independent up to the
factor four.

**The operators.** $F^{4}$ and $F^{2}G^{2}$ are the leading ones; the next are $F^{6}/m^{8}$, suppressed by two more
powers. [Integrating Out, Matching, and the Dictionary](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html)
states the general procedure.

**What the dictionary does not contain.** A shift of the charge. The heavy fermion's contribution to the charge is a
threshold effect, and it is in the running and not in the local coefficients. The two descriptions agree on the
physical amplitudes, and the agreement is the matching's content. The point is worth stating sharply: integrating out
a fermion changes the *running* of the charge below the cut, not the charge at the cut, and the local coefficients
carry the difference in the amplitudes rather than a difference in $\alpha$.

**Why the ratio is the test.** A calculation that produced the overall coefficient but the wrong ratio would still
reproduce the trace anomaly's magnitude; only the ratio distinguishes the parity-even from the parity-odd structure.
The $4:7$ is therefore the part of the matching that a scalar-only or a fermion-only content could not fake.

## The Media Background

The Euler–Heisenberg density is the vacuum's response to a background field, and its form is the constitutive
relations of a medium.

**The polarisation and the magnetisation.** Varying the density with respect to $\vec E$ and $\vec B$ gives
$\vec D$ and $\vec H$ as nonlinear functions of the fields. The vacuum becomes a medium with a field-dependent
susceptibility, and the susceptibility is the coefficient $\alpha^{2}/m^{4}$ times the field squared. The constitutive
relations are the derivatives

$$
D_i=\frac{\partial\mathcal L}{\partial E_i},
\qquad
H_i=-\frac{\partial\mathcal L}{\partial B_i},
$$

and their field dependence is what makes the vacuum birefringent and the Coulomb field nonlinear.

**Vacuum birefringence.** The $7$ in front of $G^{2}$ makes the two polarisations propagate with different indices,
because the $G^{2}$ term couples to the parity-odd combination. The difference is of order $(B/B_{\mathrm c})^{2}$, and
it is the effect the magnetar observations and the PVLAS-type experiments look for. For a field along $\vec B$ the
two indices differ by

$$
\Delta n\simeq\frac{\alpha}{15\pi}\Bigl(\frac{B}{B_{\mathrm c}}\Bigr)^{2}
=1.55\times10^{-4}\Bigl(\frac{B}{B_{\mathrm c}}\Bigr)^{2},
$$

so at the critical field the difference is $1.5\times10^{-4}$, and at a laboratory field $B=1.16\times10^{-53}$ it is
$1.55\times10^{-4}(B/B_{\mathrm c})^{2}=8\times10^{-24}$, which is why the effect has not been seen in the
laboratory.

**The critical field.** $B_{\mathrm c}=m^{2}/ϙ=5.12\times10^{-44}$ is where the expansion parameter is one and the
effective theory stops being an expansion. Above it the pair production's imaginary part dominates, and the effective
theory's real part is no longer the whole story. The number follows from the electron's mass and charge:
$B_{\mathrm c}=m_e^{2}c^{2}/(e/(2\pi))=5.12\times10^{-44}$.
It is the field at which the cyclotron energy equals the rest energy, and it is the natural unit of the expansion.

**A material medium.** A dielectric background can be written as a modification of the constitutive relations, and the
same effective density with the background's $\epsilon$ and $\mu$ in place of the vacuum's. The category's effective
theory is the vacuum case; the medium case is the same algebra with the background's parameters, and it is the
classical optics the corpus treats elsewhere. [Waves in a Medium](exercise-plane-wave-propagation-in-a-medium.html)
carries the classical side.

## The Vacuum's Decay Rate, and Why Statistics Is a Sign

**The claim.** The imaginary part of the Euler–Heisenberg Lagrangian is a decay rate, and the rate's *series alternates for a fermion and does not for a scalar*. The alternation is the one place in electrodynamics where the two matter carriers' statistics changes an observable's structure rather than a coefficient.

**The two rates.** With $E$ the field and $m$ the carrier's mass,
$$
\Gamma_{\text{scalar}}=\frac{(qE)^{2}}{8\pi^{3}}\sum_{n=1}^{\infty}\frac{1}{n^{2}}\exp\Bigl(-\frac{n\pi m^{2}}{qE}\Bigr),
\qquad
\Gamma_{\text{fermion}}=\frac{(qE)^{2}}{8\pi^{3}}\sum_{n=1}^{\infty}\frac{(-1)^{n+1}}{n^{2}}\exp\Bigl(-\frac{n\pi m^{2}}{qE}\Bigr)\times 2 .
$$
The $n$-th term is the $n$-pair amplitude: the proper-time integral is periodic and its windings are the pairs, $1/n^{2}$ is the winding's measure, and the exponential is the $n$-pair action.

**Why the sign differs.** Bosons add coherently, so the $n$-pair amplitude is the $n$-th power of the one-pair amplitude and is positive. Fermions are Pauli-blocked: arranging $n$ pairs costs the anticommutator's sign $(-1)^{n+1}$. The sign that the Dirac bracket supplies at the operator level reappears here as a *rate's* sign.

**Why the sign is measurable in principle.** The sums differ. In the small-field limit the scalar's series is $\pi^{2}/6=1.644934$ times the prefactor and the fermion's is $\pi^{2}/12=0.822467$; the ratio is two, which is exactly the spin degeneracy, so the *alternation* carries no net suppression at leading order — it changes the series' structure and its next terms, not the leading coefficient.

**The scale.** $E_c=m^{2}c^{3}/(q/(2\pi))=5.12\times10^{-44}$ for the electron, and the exponential's argument is $\pi E_c/E$. At $E=E_c$ the one-pair term is $e^{-\pi}\approx0.043$ and the series converges slowly; below it the exponential suppresses every term. The rate is non-perturbative — $e^{-1/q}$, which no power series in $q$ can produce — and the *form*, not the number, is what the quantised field predicts.

**What this adds to the effective theory.** The derivative cut of this article truncates the effective action at a fixed order in derivatives. The imaginary part is not a derivative term at all: it is the statement that the truncated effective theory has a *decay channel*, and the channel's statistics dependence is fixed before any cut is chosen.

## What It Does Not Do

It does not produce pairs. Pair production is the imaginary part of the fermion determinant above $2m$, and it is a
threshold effect the local expansion cannot see.

It does not include the hadronic contribution. The light-quark loops are not in the category's content, and their
effect is an input.

It does not include the gravitational couplings. The corpus's gravity articles add them, and they are not part of this
slot.

**The boundary, stated.** The effective theory is the category below the electron mass, exact in the ratio
$p/m_e$ and in the ratio $F/F_{\mathrm c}$. Outside either ratio it is a truncation, and the article says so where the
truncation would be used.

## Checks

1. The cut. $\Lambda=m_e$, the lightest charged species.
2. The structures. $F^{2}$ and $G^{2}$ squared; no others at dimension eight.
3. The coefficient. $2\alpha^{2}/(45m^{4})$.
4. The ratio. $4:7$.
5. The scalar. A quarter of the fermion's.
6. The prefactor. $2\alpha^{2}/45=2.37\times10^{-6}$.
7. The critical field. $m^{2}/ϙ=5.12\times10^{-44}$.
8. The birefringence. $\Delta n\simeq1.55\times10^{-4}(B/B_{\mathrm c})^{2}$.
9. The matching. Three entries; no charge shift.
10. The operators. $F^{4}$ and $F^{2}G^{2}$ at dimension eight; $F^{6}$ at twelve.
11. The mass weighting. $Q_f^{4}/m_f^{4}$; the muon is $5.5\times10^{-10}$ of the electron.
12. The pairs. Imaginary part above $2m$; outside the local expansion.
13. The hadronic. An input, not a calculation.
14. The boundary. Exact in $p/m_e$ and $F/F_{\mathrm c}$; a truncation outside.

## Summary

Below the electron mass the category is Maxwell plus Euler–Heisenberg: $F^{2}$ and $G^{2}$ squared, with coefficient
$\alpha^{2}/m^{4}$ and ratio $4:7$. The ratio is the trace algebra's, and the scalar gives a quarter.

The effective theory's predictions are vacuum birefringence and the critical field $5.12\times10^{-44}$. Its matching
shifts no charge, and its failures are pair production above the threshold and the hadronic input. The coefficient
$2\alpha^{2}/45m^{4}$ is small because it carries two powers of $\alpha$ and four inverse powers of the electron mass,
and the ratio $4:7$ is the part of the answer that the trace computes.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal L_{\mathrm{EH}}$ | the Euler–Heisenberg density |
| $F$ | $\tfrac12(\vec B^{2}-\vec E^{2})$, the Maxwell invariant |
| $G$ | $\vec E\cdot\vec B$, the pseudoscalar invariant |
| $m$ | the loop fermion's mass, the electron's |
| $B_{\mathrm c}$ | $m^{2}/ϙ$, the critical field |
| $\Lambda$ | the cut, $m_e$ |
| $\Delta n$ | the birefringence, the index difference |
| $Q_f^{4}/m_f^{4}$ | the species weight in the coefficient |

## Further Reading

- [The Derivative Cut](../articles_internal/archives/Approximations/the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html). The general cut.
- [Local and Low Energy](../articles_internal/archives/Approximations/local-and-low-energy-the-derivative-cut.html). The effective theory's logic.
- [Integrating Out, Matching, and the Dictionary](integrating-out-matching-and-the-dictionary-from-one-member-of-the-family-to-another.html). The matching procedure.
- [The Background-Field Method](the-background-field-method-the-split-the-background-covariant-derivative-and-the-gauge-invariant-effective-action.html). The gauge-invariant effective action.
- [The Scalar Loop and Its Seagull](the-scalar-loop-and-its-seagull-one-sixth-and-the-factor-of-four.html). The scalar's quarter.
- [Waves in a Medium](exercise-plane-wave-propagation-in-a-medium.html). The classical constitutive relations.
- [The Fields and Admissible Terms of Electrodynamics](the-fields-and-admissible-terms-of-electrodynamics.html). The dimension-four list this theory extends.
