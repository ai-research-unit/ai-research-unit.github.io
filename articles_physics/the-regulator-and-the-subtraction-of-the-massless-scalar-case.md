# __The Regulator and the Subtraction of the Massless-Scalar Case: No Mass Counterterm and the Infrared Regulator__

----> <a href="../articles_physics_simplified/the-regulator-and-the-subtraction-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A divergence has to be subtracted and a zero mode has to be regulated. Which divergences does
the case have, which counterterms does it need, and what plays the role of the mass that keeps the sums finite?

**The answer.**

$$
\boxed{\;\text{dimensional regularisation; no mass counterterm at all — }(\beta_{m}\propto m)\text{ and }m=0
\text{ is a fixed point; the sixteen zero modes are cut off by one common }\epsilon\text{ inside the sum.}\;}
$$

**The three statements.** The ultraviolet is the parent's: dimensional regularisation, the fifteen connection
and ghost determinants, the scalar determinant, and the quartic counterterms. The mass counterterm is *absent*,
not small: the mass beta functions are proportional to the masses, so at $\mu_{\Xi}=\mu_{s}=0$ the origin is a
fixed point of the mass running, and no counterterm can be proportional to a mass that is zero. The infrared is
the case's own problem, and its regulator is a common additive shift applied to the whole supertrace and never
to a single eigenvalue.

**Why the second point is the sharp one.** In a theory with a mass, a quadratic divergence is subtracted by a
mass counterterm, and that counterterm is what makes the renormalised mass a free parameter. Here there is no
mass to renormalise, so there is no counterterm to absorb the quadratic divergence, and the quadratic divergence
must be *absent* rather than subtracted. It is absent: the one-loop potential's quadratic divergence is
proportional to $\sum_{\imath}n_{i}m_{i}^{2}=\operatorname{STr}M^{2}$, and that supertrace vanishes in a
gauge-invariant regulator. The check is printed below.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, one loop, in minimal subtraction.

**Position.** The regulator article of *Biquaternion Universe Primordial Model Massless-Scalar*. It fixes what is
regulated, what is dropped, and why; it does not compute the potential, which the effective-theory article does.

## The Ultraviolet

**The scheme.** Dimensional regularisation in $d=4-2\varepsilon$, with the quartics, $g_{4}$ and the Yukawa
couplings dimensionless in four dimensions and the couplings' dimensions restored by $\mu^{\varepsilon}$. The
measure of every loop is $\mu^{2\varepsilon}\int d^{d}k/(2\pi)^{d}$.

**What is regulated.**

| determinant | fields | dropped | why |
| --- | --- | --- | --- |
| $\det(-D^{2}+H)^{-1/2}$ | $16$ real scalars | nothing | the case's own sector |
| $\det(\Delta_{1})^{-1/2}\det(\Delta_{\mathrm{gh}})$ | $15$ connections, ghosts | nothing | $g_{4}\neq0$, the parent's |
| $\det(\mathbf{D}+M)^{+1}$ | $8$ Weyl fields | nothing | both Yukawa rows present |

Nothing is dropped, and that is the case's statement: with $g_{4}\neq0$ and both Yukawa rows kept, all four
determinants are present. The one thing the case drops is a *term*, not a field: the two scalar masses, and with
them every diagram that needed a scalar mass insertion.

**The quadratic divergence.** For a constant background the one-loop potential's divergent part is

$$
V_{1}^{\mathrm{div}}=-\frac{\Gamma(1-d/2)}{(4\pi)^{d/2}}\operatorname{STr}M^{2}
=-\frac{1}{32\pi^{2}\varepsilon}\operatorname{STr}M^{2}+\text{finite},
$$

with
$\operatorname{STr}M^{2}=\sum_{\imath}n_{i}m_{i}^{2}=\operatorname{tr}H+3g_{4}^{2}\sum_{a}w_{a}-4\operatorname{tr}M_{F}^{2}$. In a gauge-invariant scheme this supertrace vanishes at a constant background —
the scalar trace against the gauge and fermion traces — so **no mass counterterm is generated**. In the case
there is nothing for one to renormalise in any event: $\mu_{\Xi}=\mu_{s}=0$ is exact, and the mass beta functions
$\beta_{\mu_{\Xi}}\propto\mu_{\Xi}$, $\beta_{\mu_{s}}\propto\mu_{s}$ vanish at the origin.

**The quartic counterterms.** They are the parent's, $\delta\lambda_{1},\dots,\delta\lambda_{4}$, and the case
does not change them: the quartic rows are the same monomials with the same contractions, so their
renormalisation is the parent's. What changes is that the quartic counterterms are the *only* counterterms the
scalar sector has.

**The vacuum energy.** The case's own: with $\operatorname{STr}M^{4}$ nonzero and direction-dependent, there is a
field-independent constant that must be subtracted, and its value is a scheme choice. The article states that
the subtraction is by minimal subtraction of the pole and that the finite constant is not fixed by the case.

## Why Zero Stays Zero

**The general argument.** The mass beta functions in dimensional regularisation are proportional to the masses
themselves — $\beta_{m^{2}}=\gamma_{m}m^{2}$ — because a massless theory has no scale to convert into a mass.
Hence $m^{2}=0$ is a fixed point of the renormalisation-group flow, not a tuned value, and it stays zero at every
scale as long as no background is turned on.

**The case's version.** Here "the masses" are $\mu_{\Xi}$ and $\mu_{s}$, and both are zero by the case's
definition. The statement is therefore exact rather than approximate: the symmetric phase is a fixed point of the
mass running, and the sixteen stay massless in the symmetric phase at every scale.

**What the loop does not do at $\Xi=0$.** It does not generate a mass. A mass term at the symmetric point
would be $\mu^{2}\operatorname{tr}\Xi^{2}$ with a dimension-two coefficient, and the loop has no dimensionful
quantity to build one from except the subtraction scale: the one-loop potential is
$\phi^{4}[f+A\ln(\phi^{2}/\mu^{2})+B]$, homogeneous of degree four up to the logarithm, with no $\phi^{2}$ term.
A $\mu^{2}\phi^{2}$ term is what minimal subtraction removes, and it is not a mass of the theory. The absence is
therefore structural, not a cancellation.

**What the loop does away from $\Xi=0$.** Once a background is present, the effective potential has curvature, and
that curvature is a mass. It is a mass of the *fluctuations about the background*, not a counterterm, and it is
$\phi$-dependent: $m_{i}^{2}=\phi^{2}h_{i}$. The distinction — a mass generated by the vacuum's position versus a
mass inserted in the action — is the whole content of the phrase "the condensate is the sole origin of the
scale".

## The Infrared

**The problem.** Sixteen massless scalars make every loop with a scalar leg divergent at $k\to0$. The free
propagator is $1/k^{2}$, the integrals are $\int d^{4}k/k^{2}$-like, and there is no mass to cut them off. This is
not the usual infrared problem of a theory with massless particles: there the external momenta provide the
cutoff, and here the external momenta are zero when the potential is evaluated at constant background.

**Why it is not fatal.** Because the potential is evaluated at a *constant* background, and a constant background
is exactly a mass: at $\Xi=\phi\mathsf U_{\mathrm{dir}}$ the fluctuations have $m_{i}^{2}=\phi^{2}h_{i}$, so as long as $\phi\neq0$
and $h_{i}\neq0$ the propagators are massive and the integrals converge. The infrared problem exists only at
$\phi=0$, i.e. exactly where the potential is being used to decide whether $\phi$ should be zero. The resolution
is that the one-loop potential is computed at $\phi\neq0$ and continued to $\phi\to0$, where it is finite because
the $\phi^{4}\ln\phi^{2}$ vanishes faster than it diverges.

**The regulator, specified.** Write the one-loop sum as

$$
\mathcal V_{1}(\epsilon)=\frac{1}{64\pi^{2}}\sum_{\imath}n_{i}\bigl(m_{i}^{2}+\epsilon\bigr)^{2}
\Bigl(\ln\frac{m_{i}^{2}+\epsilon}{\mu^{2}}-c_{i}\Bigr),
$$

with the sum over the sixteen scalars ($n=+1$, $c=\tfrac32$), the connections in three polarisations ($n=+3$,
$c=\tfrac56$) and the four Dirac eigenvalues ($n=-4$, $c=\tfrac32$), and with $\epsilon>0$ a common additive
shift.

**Why the shift is a regulator of the sum and not of the terms.** It is applied *inside* the total, to every
term with the same $\epsilon$ and the same $n_{i}$, never to a single eigenvalue. Then
$\partial\mathcal V_{1}/\partial\epsilon$ is a total derivative in $i$, the $\epsilon\to0$ limit of the sum
exists, and its $\epsilon^{0}$ part is unambiguous. Applied to one eigenvalue it would give a
$\epsilon^{2}\ln\epsilon$ that depends on which eigenvalue was chosen — a spurious, direction-dependent
divergence.

**Why the shift preserves gauge invariance.** Because it is applied to the whole gauge-invariant supertrace
$\operatorname{STr}$, with the Goldstone, ghost and longitudinal pieces entering through the same $\epsilon$. The
gauge-fixing parameter $\zeta$ is kept in the sum until the $\zeta$-dependent pieces cancel among the three
contributions, and the cancellation is exhibited rather than asserted: the $\zeta$ dependence of the connection
determinant is exactly cancelled by that of the ghost and longitudinal determinants, term by term in the
$\epsilon$-regulated sum, because the combination is the $\zeta$-independent physical spectrum. Where the sum
runs over modes of different $n_{i}$, the shift is a common additive constant on $m^{2}$: it changes no mass
difference and no physical threshold.

**The order of limits.** The infrared regulator $\epsilon$ is removed *after* the potential has been evaluated at
$\phi\neq0$ and *before* the $\phi\to0$ limit is taken. Reversing the two gives the divergent $\phi=0$ value,
which is the wrong object. The article states the order, and every display in the category respects it.

## The Divergences, Enumerated

| divergence | coefficient | counterterm | present in the case? |
| --- | --- | --- | --- |
| vacuum energy | $\operatorname{STr}M^{4}$ | constant | yes, subtracted |
| mass | $\operatorname{STr}M^{2}$ | $\delta\mu_{\Xi}$, $\delta\mu_{s}$ | **no**: the supertrace vanishes and the masses are zero |
| quartic | $\operatorname{STr}M^{0}$-weighted, the four quartics | $\delta\lambda_{1},\dots,\delta\lambda_{4}$ | yes, the parent's |
| wave function | $\operatorname{STr}$ of the derivative terms | $\delta Z_{\Xi}$ | the parent's |
| gauge | the parent's, $b_{0}=34/3$ | the parent's | yes, unchanged |

**The empty row is the article's point.** The mass row is empty, and it is empty for two independent reasons: the
supertrace vanishes at a constant background, so nothing generates a scalar mass, and the masses are zero, so
nothing could renormalise one. A reader looking for a $\delta\mu$ in this category will not find one, and should
not conclude that the article forgot it.

## What the Regulator Does Not Do

It does not add a counterterm the parent does not have. It does not regulate the infrared with a mass: the
$\epsilon$ of the sum is not a physical mass and does not appear in any final spectrum. It does not fix the finite
vacuum energy, which is a scheme choice. It does not choose the subtraction scale: $M_{\mathrm{VR}}$ is inherited
from the parent as the boundary of the phase, and the generated $v$ is the case's *output*, not a subtraction
point.

## Checks

1. Four determinants are regulated and none is dropped.
2. $\operatorname{STr}M^{2}=0$ at a constant background in a gauge-invariant scheme, so no mass counterterm is
   generated.
3. $\beta_{\mu_{\Xi}}\propto\mu_{\Xi}$ and $\beta_{\mu_{s}}\propto\mu_{s}$, so $\mu_{\Xi}=\mu_{s}=0$ is a fixed
   point.
4. The infrared shift is applied inside the sum with one $\epsilon$ and the same $n_{i}$ for every term.
5. The $\zeta$ dependence cancels among the connection, ghost and longitudinal pieces in the regulated sum.
6. The $\epsilon\to0$ limit is taken at $\phi\neq0$ and before $\phi\to0$.
7. The quartic counterterms are the parent's four, and there are no others in the scalar sector.
8. The subtraction scale is $M_{\mathrm{VR}}$; $v$ is not a subtraction point.

## Five-Sentence Summary

1. The ultraviolet is the parent's: dimensional regularisation, four determinants, the quartic counterterms and
   the parent's gauge coefficient.
2. There is no mass counterterm at all — the supertrace $\operatorname{STr}M^{2}$ vanishes and
   $\beta_{m}\propto m$ makes the origin a fixed point of the mass running.
3. The infrared problem is the sixteen zero modes, regulated by one common additive shift $\epsilon$ applied
   inside the supertrace and never to a single eigenvalue.
4. The shift preserves gauge invariance and the $\zeta$ dependence cancels among the connection, ghost and
   longitudinal pieces.
5. The generated $v$ is the case's output, not a subtraction point; the subtraction scale is
   $M_{\mathrm{VR}}$.

## One-Sentence Version

Dimensional regularisation with four determinants, no mass counterterm because there is no mass to renormalise,
and one common infrared shift inside the supertrace: that is the whole regulator.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\varepsilon$ | the dimensional-regularisation parameter, $d=4-2\varepsilon$ |
| $\epsilon$ | the infrared shift, a common additive constant on $m^{2}$ |
| $\operatorname{STr}$ | the supertrace, $\sum_{\imath}(-1)^{2s_{i}}n_{i}(\cdot)$ over all modes |
| $\zeta$ | the gauge-fixing parameter, kept until the cancellation is exhibited |
| $c_{i}$ | $\tfrac32$ for scalars and fermions, $\tfrac56$ for connections |

## Further Reading

- [The Chain of the Massless-Scalar Case](the-chain-of-the-massless-scalar-case.html). The divergences this article regulates.
- [The One-Loop Coefficient of the Massless-Scalar Case](the-one-loop-coefficient-of-the-massless-scalar-case.html). What survives the subtraction.
- [The Regulator and the Subtraction: What a Divergence Is and What Removing It Costs](the-regulator-and-the-subtraction-what-a-divergence-is-and-what-removing-it-costs.html). The parent's scheme.
- [The Effective Action of the Primordial Model](the-effective-action-of-the-primordial-model-1pi-the-one-loop-potential-and-the-derivative-expansion.html). The 1PI construction.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
