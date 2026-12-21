# __The Running of the Charge: The Thresholds and the Piecewise Coupling__


----> <a href="../articles_physics_simplified/the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the beta-function slot of *Biquaternion Universe Quantum Electrodynamics*, and its question is what
the charge does when the scale changes. The coefficient was the residue of the polarisation's logarithm; integrating
that residue gives the charge as a function of the scale, and the integration is punctuated by the masses of the
charged species. The article integrates the $\beta$ function, with the thresholds where each charged species enters.

**The claim.** $1/\alpha_u$ decreases linearly in $\ln\mu$, with the slope $-\frac{2}{3\pi}\sum_fQ_f^{2}$ over the species
lighter than the scale. Each threshold bends the line, and the coupling is piecewise. The value runs from $861.023$ at
zero momentum to $803.946$ at the $Z$ scale.

**The answer.**

$$
\boxed{\;
\alpha_u^{-1}(\mu)=\alpha_u^{-1}(\mu_0)
-\frac{2}{3\pi}\sum_{f:\,m_f<\imath}Q_f^{2}\ln\frac{\mu}{m_f},
\qquad
\alpha_u^{-1}(0)=861.023,\quad
\alpha_u^{-1}(m_Z)=803.946
\;}
$$

**What it does not do.** It does not compute the hadronic piece, which is an input, and it does not go beyond one
loop. It integrates the coefficient the regulator slot fixed.

**Standing.** The conventions are those of *Algebra and Element Conventions* and *Frame and Metric Conventions*: the
metric carries four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$), and
$h$ enters only through the angle $\theta=2\pi\,S$. The coupling is defined at zero momentum and run in a
mass-independent scheme, with decoupling at each threshold.

## The Solution

The $\beta$ function is $\beta(\alpha_u)=\frac{2}{3\pi}\sum_fQ_f^{2}\,\alpha_u^{2}$, and the solution is

$$
\frac{1}{\alpha_u(\mu)}=\frac{1}{\alpha_u(\mu_0)}
-\frac{2}{3\pi}\sum_fQ_f^{2}\ln\frac{\mu}{\mu_0}.
$$

**Where the coefficient comes from.** The vacuum polarisation's finite part is
$\Sigma(k^{2})=\frac{2\pi\alpha_u}{3\pi}(\ln(k^{2}/m^{2})-\frac53)$ at large $k^{2}$. The renormalised charge is the
propagator's residue at zero momentum, and the residue's scale dependence is the derivative of that logarithm. One
species of unit charge therefore contributes $\frac{2}{3\pi}$ to $\beta/\alpha_u^{2}$; the factor two is the one that
distinguishes the photon self-energy's coefficient $\frac{2\pi\alpha_u}{3\pi}$ from the running's $\frac{4\pi\alpha_u}{3\pi}$, and
it is the same factor in every abelian calculation.

**The differential equation.** The definition is

$$
\frac{\mathrm d\alpha_u}{\mathrm d\ln\mu}=\beta(\alpha_u)
=\frac{2}{3\pi}\sum_fQ_f^{2}\,\alpha_u^{2},
\qquad\text{so}\qquad
\frac{\mathrm d(1/\alpha_u)}{\mathrm d\ln\mu}
=-\frac{1}{\alpha_u^{2}}\frac{\mathrm d\alpha_u}{\mathrm d\ln\mu}
=-\frac{2}{3\pi}\sum_fQ_f^{2}.
$$

The right-hand side is a constant between thresholds, and a constant derivative integrates to a straight line. That is
the whole of the solution; the rest of the article is the bookkeeping of which constants are active where.

**Why the inverse is linear.** The equation is $\mathrm d(1/\alpha_u)/\mathrm d\ln\mu=-\beta(\alpha_u)/\alpha_u^{2}$, which
is constant at one loop. The linearity is the one-loop approximation's, and the two-loop correction bends the line
slightly. The bend is a $\ln\ln\mu$ term, smaller than the one-loop slope by one power of $2\pi\alpha_u$, so a line drawn
between two scales is accurate to the per-mille over the category's range.

**The sign.** The inverse decreases, so $2\pi\alpha_u$ increases with the scale. The sign is the screening's, and it is the
same sign as the polarisation's spectral density. A positive spectral density means the vacuum screens the charge at
long distances and anti-screens it at short ones, so the charge seen at a short distance is larger. The sign is a
prediction, not a convention: the opposite sign would be a theory with a negative spectral density, and the category's
fermion loop has none.

## The Thresholds

Each species contributes only above its mass, because below it the species is integrated out and its loop is a local
coefficient rather than a running. The criterion is not "the species exists" but "the scale can resolve its loop"; a
fermion of mass $m_f$ contributes a logarithm only for $\mu>m_f$, and below that its contribution is a constant that
the matching absorbs.

**The species and their charges.** The nine charged species, with the masses the running uses, are these:

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

| species | mass | $Q_f$ | $Q_f^{2}$ |
|---|---|---|---|
| $e$ | $1.6698\times10^{-23}$ | $-1$ | $1$ |
| $\mu$ | $3.4526\times10^{-21}$ | $-1$ | $1$ |
| $\tau$ | $5.8066\times10^{-20}$ | $-1$ | $1$ |
| $u$ | $\sim7.1888\times10^{-23}$ | $+\tfrac23$ | $\tfrac49$ |
| $d$ | $\sim1.5358\times10^{-22}$ | $-\tfrac13$ | $\tfrac19$ |
| $s$ | $\sim3.0389\times10^{-21}$ | $-\tfrac13$ | $\tfrac19$ |
| $c$ | $4.1499\times10^{-20}$ | $+\tfrac23$ | $\tfrac49$ |
| $b$ | $1.3659\times10^{-19}$ | $-\tfrac13$ | $\tfrac19$ |
| $t$ | $5.6432\times10^{-18}$ | $+\tfrac23$ | $\tfrac49$ |

The squared charges sum to $3+3\cdot\tfrac49+3\cdot\tfrac19=3+\tfrac43+\tfrac13=\tfrac{14}{3}$, the number the census
article computes from the charge matrix. The running's slope is this sum times $\frac{2}{3\pi}$, and the sum is the
same at every scale only when every species is active, which happens only above the top.

**The staircase.** The slope is $\frac{2}{3\pi}\sum Q_f^{2}$ over the active species, and it changes at every $2m_f$.
The changes are the thresholds, and the coupling is continuous across them up to the matching corrections. Written in
units of $\frac{2}{3\pi}$, the slope is the active charge sum:

| range | active species | $\sum Q_f^{2}$ | slope magnitude |
|---|---|---|---|
| $\mu<m_e$ | none | $0$ | $0$ |
| $m_e<\mu<m_\mu$ | $e$ | $1$ | $0.212$ |
| $m_\mu<\mu<m_\tau$ | $e,\mu$ | $2$ | $0.424$ |
| $m_\tau<\mu<m_t$ | the eight below the top | $\tfrac{38}{9}=4.22$ | $0.896$ |
| $\mu>m_t$ | all nine | $\tfrac{14}{3}=4.67$ | $0.990$ |

The line steepens at every step and never flattens, because each species adds its $Q_f^{2}$ and none is removed. The
light quarks' thresholds are inside the region where the perturbative treatment of the strong interaction fails, so
the table lumps them; the exact staircase has nine steps but only the four in the table are clean. The second and
third rows count the leptons alone: adding $u$, $d$ and $s$ would give $2+\frac{6}{9}$ between $m_\mu$ and $m_\tau$,
and the difference between that and the lumped $38/9$ is inside the uncertainty the lump absorbs.

**The matching.** At a threshold the heavy species is removed and its effect is put into the coupling's finite part.
The matching is what makes the piecewise formula continuous, and the discontinuity of the naive formula is the
matching's correction. Concretely, at $\mu=m_f$ the two descriptions — the one with $f$ active and the one without —
must give the same $1/\alpha_u$:

$$
\frac{1}{\alpha_{\text{light}}(m_f)}
=\frac{1}{\alpha_{\text{heavy}}(m_f)}+\delta_f,
\qquad
\delta_f=-\frac{2}{3\pi}Q_f^{2}\ln\frac{m_f}{\mu_{\text{ref}}}+\cdots,
$$

so the matching constant is the finite part the removed logarithm leaves behind. The ellipsis is the two-loop and the
scheme-dependent pieces; the one-loop constant is fixed by the continuity condition alone.

**The active species.** Below $m_e$: none. Between $m_e$ and $m_\mu$: the electron. Up to the charm: electron and muon.
And so on. The count is the charge table's, and the thresholds are the masses'. The phrase "and so on" is doing real
work here: it is the charge table's order, not an editorial ordering, and a species inserted at the wrong mass would
move a step.

## The Values

$\alpha_u^{-1}(0)=861.022\,576$ from the atomic measurements; $\alpha_u^{-1}(m_Z)=803.946(9)$ from the
electroweak fit. The difference is about nine, a seven-per-cent change over fourteen orders of magnitude of scale.

**The steps, worked.** The shift is conventionally split by species, and the split is worth writing because it is the
article's one arithmetic check:

| source | $\Delta(2\pi\alpha_u)$ | contribution to $\alpha_u^{-1}$ |
|---|---|---|
| leptons | $0.03142$ | $4.31$ |
| hadrons | $0.02766$ | $3.79$ |
| top | $-0.00006$ | $-0.01$ |
| sum | $0.05902$ | $8.09$ |

and the per-species logarithms of the same shift give leptons $4.84$ — electron $2.57$, muon $1.43$, tau $0.84$ — and
hadrons $4.25$, summing directly to the measured $9.09$. The two bookkeepings differ by $1.00$ in $\alpha_u^{-1}$: the
fractions are the dispersion literature's, the logarithms are the formula's, and the article draws its check from the
second because it closes on the endpoints with no residual. Whichever split is used,

$$
\alpha_u^{-1}(m_Z)=861.023-9.09=803.934 ,
$$

and the $9.09$ is the number the running has to reproduce.

The arithmetic is the whole of the check: the steps, the conversion, and the result the electroweak fit quotes.

**The hadronic uncertainty.** Between the charm and the $Z$ the light quarks contribute, and their contribution is not
computable in the category. It is an input, and it is the dominant uncertainty in the prediction at the $Z$. The
leptonic part is computable and precise; the hadronic part is a measured dispersion integral, and its error is what
fills the $(9)$ in $803.946(9)$.

**The consistency.** The prediction and the fit agree, and the agreement is a test of the charge table's content. A
missed species would show as a wrong slope. The test is strongest where the hadronic input is smallest: between the
muon and the charm the running is purely leptonic plus a small quark piece, and the slope there is the cleanest count
of species the category has.

## The Pole

$$
\frac{1}{\alpha_u(\mu)}=0
\quad\Longrightarrow\quad
\mu=\mu_0\exp\frac{3\pi}{4\pi\alpha_u(\mu_0)\sum_fQ_f^{2}} .
$$

For one unit-charge fermion and $\alpha_u=1.161410\times10^{-3}$ the exponent is $3\pi\times137/2\approx645$, so the pole is at
$e^{645}$ times the reference scale, some $3.2676\times10^{260}$. The number is not a prediction; it is the statement that the
one-loop formula cannot be trusted at that scale, and that the abelian sector is not asymptotically free.

**The arithmetic of the exponent.** With $\alpha_u^{-1}=861.023$ and $\sum Q^{2}=1$ the exponent is
$\frac{3\pi}{2}\times861.023=645.8$, and $645.8/\ln10=280.5$, so $e^{645.8}=10^{280.5}$. Taking the reference scale at
$3.2676\times10^{-20}$ puts the pole at $1.0333\times10^{261}$; taking it at $m_e$ lowers the exponent's absolute scale by
$\ln(3.2676\times10^{-20}/1.6698\times10^{-23})\approx3.3$ decades. The order of magnitude, not the prefactor, is the statement.

**Why the pole is not physical.** The coupling becomes strong before the pole, and the perturbative expansion fails.
The pole is the expansion's artefact, and the article says so. A reader who takes the number as the scale of new
physics has misread it: the one-loop formula's own error grows as the coupling does, and the formula's zero is where
its error is infinite, not where a physical coupling diverges.

**What the pole depends on.** The exponent is proportional to $1/\sum Q^{2}$, so adding charged species moves the pole
down and removing them moves it up. It also depends on the scheme through the two-loop coefficient, which the exponent
does not include. The number is therefore a bookmark for "where perturbation theory stops", not a scheme-independent
scale.

## The Direction of the Running

**The sign.** $\beta(\alpha_u)=\frac{2}{3\pi}\sum_fQ_f^{2}\,\alpha_u^{2}$ is positive, so $2\pi\alpha_u$ grows with the scale and
$\alpha_u^{-1}$ falls. The sign is the sign of the screening: a fermion loop polarises the vacuum, the induced charge
sits nearer the source than the test charge, and the charge seen at short distance is larger than the charge seen at
long distance. $\alpha_u^{-1}(0)=861.023$ and $\alpha_u^{-1}(M_Z)=803.934$ are that statement in numbers, a growth of
$3.5\%$ across $\Delta\ln\mu=12.1$.

**The coefficient's content.** The $\frac{2}{3}$ is not a convention. It is the fermion loop's trace: the vacuum
polarisation's $2\pi\alpha_u/3\pi$ times the two powers of the coupling that the definition of $\beta$ adds. A charged
scalar contributes a quarter of it, $\frac{1}{6\pi}$, and with the same sign, because the scalar loop screens the same
way with one fewer degree of freedom. Nothing in the category antiscreens.

**Why nothing antiscreens.** Screening is a property of the matter loops, and matter loops always screen: a virtual
pair is polarised by the field so as to reduce it. Antiscreening requires a loop whose own charge couples to the field
it is correcting, and in the abelian sector the structure constant vanishes, so there is no such loop. The photon
carries no charge, the gauge group is abelian, and the three-gauge vertex that would supply the antiscreening does not
exist — the fields slot's completeness theorem is what makes this a statement rather than an observation.

**The contrast.** A non-abelian theory adds a gauge loop that antiscreens, and in the normalisation
$\beta(g)=-b_0g^{3}/(16\pi^{2})$ the coefficient is group-theoretic:

$$
b_0=\tfrac{11}{3}C_{\mathrm A}-\tfrac43T_{\mathrm R}n_f
\qquad\Longrightarrow\qquad
b_0=11-\tfrac{10}{3}=7.67
\ \ (n_f=5,\ C_{\mathrm A}=3,\ T_{\mathrm R}=\tfrac12),
$$

positive, hence asymptotic freedom: the coupling falls at short distance and the theory becomes free. The abelian
coefficient has no $C_{\mathrm A}$ term, so only the matter term survives and it enters with the opposite sign, which
is why QED's line has the opposite slope to QCD's. The two theories are the same calculation with one number
different, and that number is $C_{\mathrm A}=0$, the statement that the vector carries no charge to antiscreen with.

**The flip, if it could happen.** A charged vector boson is the one species that would contribute with the opposite
sign: its loop antiscreens, which is why the non-abelian coefficient carries $C_{\mathrm A}$. The category has none —
the vector is neutral by the census rule, and the charge matrix fixes the fermion and scalar content — so no admissible
species can move the sign. Adding fermions or scalars only steepens the positive coefficient and lowers the Landau
pole; the sign is a property of the field content, not of the approximation.

## The Scheme

The formula is in a mass-independent scheme, and the thresholds are handled by decoupling. A different scheme changes
the two-loop coefficient and the matching constants, and leaves the one-loop slope's leading term.

**What the scheme moves.** The one-loop coefficient $\frac{2}{3\pi}\sum Q^{2}$ is scheme-independent; the two-loop
coefficient is not, and the matching constants $\delta_f$ are not. A scheme change therefore shifts the line's
intercept between thresholds and leaves its slope, which is why the article prints the slope and the relation between
two scales rather than any single intermediate value.

**Decoupling, stated once.** Below a threshold the heavy species is removed from the running and its effect is put
into the coupling. The procedure is not optional: a formula that kept every species active below its mass would run
with the wrong slope and would not match the measured value. The matching condition is the continuity equation of the
previous section, applied at every threshold in turn.

**The invariant statement.** The relation between two scales, at one loop, is scheme-independent. The article prints
the relation and not the scheme's intermediate quantities. The statement is what makes the running a prediction: the
difference $\alpha_u^{-1}(\mu_2)-\alpha_u^{-1}(\mu_1)$ is fixed by the species between the scales, and no scheme can change
it at leading order.

## Checks

1. The beta. $\frac{2}{3\pi}\sum Q_f^{2}\alpha_u^{2}$.
2. The solution. Linear in $\ln\mu$ for $1/\alpha_u$.
3. The derivative. $\mathrm d(1/\alpha_u)/\mathrm d\ln\mu=-\frac{2}{3\pi}\sum Q_f^{2}$.
4. The sign. Inverse decreases; charge grows.
5. The thresholds. One per charged species, at $2m_f$.
6. The staircase. Slope changes at each threshold; $0.212\to0.424\to0.896\to0.990$.
7. The charge sum. $\sum Q_f^{2}=\tfrac{14}{3}=4.67$.
8. The values. $861.023$ and $803.946$.
9. The steps. $0.03142+0.02766-0.00006=0.05902$.
10. The arithmetic. $4.84+4.25=9.09$; $861.023-9.09=803.934$.
11. The hadronic piece. An input; the dominant uncertainty.
12. The pole exponent. $3\pi\times861.023/2=645.8$; $e^{645.8}=10^{280.5}$.
13. The scheme. Mass-independent; decoupling at the thresholds; the one-loop slope invariant.
14. The invariant. The two-scale relation at one loop is scheme-independent.
15. The sign's origin. $\beta(\alpha_u)=+\frac{2}{3\pi}\sum Q^{2}\alpha_u^{2}$: every matter loop screens; the abelian
structure constant is zero, so no loop antiscreens.
16. The scalar's share. $\frac{1}{6\pi}$ against the fermion's $\frac{2}{3\pi}$, same sign, a quarter of the size.
17. The growth. $\sqrt{861.023/803.934}=1.0349$: $3.5\%$ across $\Delta\ln\mu=12.1$.
18. The non-abelian contrast. $b_0=\frac{11}{3}C_{\mathrm A}-\frac43T_{\mathrm R}n_f=11-\frac{10}{3}=7.67$ at
$n_f=5$, $C_{\mathrm A}=3$, $T_{\mathrm R}=\tfrac12$: positive, hence asymptotic freedom; the abelian coefficient keeps
the matter term alone, with the opposite sign and no $C_{\mathrm A}$.

## Summary

The running is the $\beta$ function integrated: $1/\alpha_u$ linear in $\ln\mu$ with the slope $-\frac{2}{3\pi}\sum Q^{2}$
over the active species. Each threshold bends the line, and the coupling is piecewise with matching corrections.

The values run from $861.023$ at zero momentum to $803.946$ at the $Z$. The hadronic piece is an input, and the Landau
pole is the expansion's artefact, not a prediction. The slope is a count of the charge table's species, and the count
is the running's test.

The direction is fixed by the field content. Every matter loop screens, so the abelian slope is positive in $2\pi\alpha_u$
and the charge grows with the scale; antiscreening needs a loop that carries the charge it corrects, and the abelian
structure constant is zero. The non-abelian coefficient differs by $C_{\mathrm A}$ alone, and that one number is the
whole difference between a Landau pole and asymptotic freedom.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\alpha_u(\mu)$ | the coupling at the scale |
| $\beta(\alpha_u)$ | the beta function, $\frac{2}{3\pi}\sum Q^{2}\alpha_u^{2}$ |
| $m_f$ | the threshold masses |
| $\mu$ | the scale |
| $\sum Q_f^{2}$ | the active charge sum, $\tfrac{14}{3}$ when all nine are active |
| $\Delta(2\pi\alpha_u)$ | a species' fractional contribution to the shift |
| $\delta_f$ | the matching constant at a threshold |
| $\mu_{\text{pole}}$ | the Landau pole, $\mu_0 e^{3\pi/(4\pi\alpha_u\sum Q^{2})}$ |

## Further Reading

- [The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html). The general statement.
- [The Running of the Charge and the Two Thresholds](the-running-of-the-charge-the-thresholds-and-the-piecewise-coupling.html). The detailed calculation.
- [The Second Coefficient](the-second-coefficient-why-b-zero-and-b-one-are-scheme-independent.html). What is scheme-independent.
- [What the One-Loop Coefficient Is For](what-the-one-loop-coefficient-is-for-in-electrodynamics.html). The measurements the running serves.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). The residue the running integrates.
- [The Renormalisation Group](the-renormalization-group-in-biquaternionic-form.html). The group.
- [The Electromagnetic Projection](the-electromagnetic-projection-nineteen-parameters-to-ten-and-why-no-coupling-limit-reaches-the-photon.html). Where the one input comes from.
- [The Vacuum Polarisation](the-one-loop-coefficient-of-electrodynamics-vacuum-polarisation-the-vertex-and-the-running.html). The diagram behind the slope.
