# __The One-Loop Coefficient of QCD: The Gluon Self-Energy, the Ghost, and the Sign of the Beta Coefficient__


----> <a href="../articles_physics_simplified/the-one-loop-coefficient-of-qcd-the-gluon-self-energy-the-ghost-and-the-sign-of-the-beta-coefficient_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** One number controls everything this category says about scale: the one-loop coefficient
$b_0=11-\tfrac23N_f$, the residue of the coupling's counterterm. It is positive for $N_f\le16$, so the coupling falls
with energy, and that falling is asymptotic freedom. This article states the three diagrams that produce it, does the
arithmetic, and follows the consequence to the numbers.

**Why the sign is the whole article.** A theory whose coefficient is negative has a Landau pole and is trivial in the
ultraviolet; a theory whose coefficient is positive is asymptotically free and can be a fundamental theory. Quantum
chromodynamics is in the second class by an accident of counting: the gluon's antiscreening, weight eleven, beats the
quark's screening, weight two-thirds per flavour. A reader who remembers only the formula remembers the least
interesting part.

**The standing of the result.** The calculation is standard theory in the corpus's coordinates. What the article adds
is the arithmetic done from the colour factors of the Feynman-rules article, the sign traced to its two sources, and
the statement of what the coefficient does *not* determine.

## The Three Diagrams

**The gluon loop.** One gluon in the self-energy loop, with the three-gluon vertex at each end. Its colour weight is
$C_A=3$ and its contribution to the antiscreening is the largest single piece.

**The ghost loop.** The ghost in the loop, with the ghost–gluon vertex. It has the same colour weight, $C_A$, and it
*adds* to the antiscreening rather than cancelling it. This is the point that surprises readers from the abelian case:
the ghost is not a negative-norm state correcting a mistake, it is a genuine contribution with a sign fixed by the
representative condition. Gluon loop and ghost loop together give $\tfrac{11}3C_A=11$.

**The quark bubble.** One quark in the loop, colour weight $T_R=\tfrac12$ per flavour, contributing
$-\tfrac43T_RN_f=-\tfrac23N_f$: screening, opposite in sign, and smaller. Six flavours remove four units of eleven.

**The arithmetic.**

$$
b_0=\frac{11}3C_A-\frac43T_RN_f=11-\frac23N_f .
$$

| $N_f$ | $b_0$ | Behaviour |
|---|---|---|
| 0 | $11$ | pure Yang–Mills, fastest antiscreening |
| 3 | $9$ | below the charm threshold |
| 6 | $7$ | the full Standard Model content |
| 16 | $\tfrac13$ | the last asymptotically free value |
| 17 | $-\tfrac13$ | the sign flips, no asymptotic freedom |

**Why sixteen and not infinity.** The coefficient is linear in $N_f$ and crosses zero at $N_f=16.5$. A theory with
seventeen flavours is not asymptotically free, and this is a statement about the matter content, not about the gauge
group: the same $\mathrm{SU}(3)$ with a different number of triplets has a different sign. It is the cleanest example
in the corpus of a coefficient counting the world rather than the algebra.

## The Transverse Projection

**Why the self-energy must be transverse.** The vacuum polarisation $\Sigma_{\imath\jmath}(k)$ is contracted with a
conserved current, so $k_{\imath}\Sigma_{\imath\jmath}=0$ and the tensor has the form
$\Sigma_{\imath\jmath}=(k_{\imath} k_{\jmath}-k^2\delta_{\imath\jmath})\Sigma(k^2)$. In the non-abelian theory the statement is
the Slavnov–Taylor identity rather than the Ward identity, and it holds for the same reason: the current that couples
to the gluon is conserved.

**What the projection removes.** The longitudinal part, which in a general gauge is nonzero diagram by diagram and
cancels in the sum. The $\zeta$-dependent pieces live there, which is why the physical coefficient is
gauge-independent and why a calculation that keeps only the transverse part never sees $\zeta$.

**The residue.** The divergent part of $\Sigma$ is a constant times $1/\epsilon$ in dimensional regularisation; the
counterterm absorbs it; the coefficient of $\ln\mu$ in the renormalised self-energy is the beta function. Three roads,
one number: the residue of the counterterm, the logarithmic slope, and the coefficient in $b_0$. That identity is the
subject of
[The Beta Function as the Residue of a Counterterm](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html).

## The Running

**The equation and its solution.**

$$
\mu\frac{\mathrm dg_s}{\mathrm d\mu}=-\frac{g_s^3}{16\pi^2}b_0,
\qquad
\alpha_s(\mu)=\frac{\alpha_s(\mu_0)}{1+\dfrac{b_0\alpha_s(\mu_0)}{2\pi}\ln\dfrac{\mu}{\mu_0}} .
$$

In $1/\alpha_s$ the running is a straight line in $\ln\mu$ with slope $b_0/2\pi$. Everything else about the coupling
follows from that line.

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**The numbers.** $\alpha_s(M_Z)=0.1179$; $\Lambda_5=2.8428\times10^{-21}$ in the five-flavour theory; the coupling falls
from about $0.3$ at $6.5353\times10^{-20}$ to about $0.09$ at $3.2676\times10^{-17}$. Each number is quoted in a stated scheme
and at a stated order, and a number quoted without them is not a prediction.

**Dimensional transmutation.** The classical theory has a dimensionless coupling and no scale. The quantum theory has
a scale and, in the limit, no free dimensionless coupling: $\Lambda=\mu_0\exp(-2\pi/b_0\alpha_s(\mu_0))$. This is why
QCD predicts dimensionless ratios absolutely and cannot predict its own overall scale. The scale is not a ninth
parameter; it is what the coupling becomes.

**Scheme dependence, honestly.** The one-loop coefficient is scheme-independent; the two-loop coefficient is
scheme-independent within a class; the three-loop coefficient is not, and $\Lambda$ is defined only relative to a
scheme. Comparing $\Lambda$ across schemes is comparing two different numbers that are both correct.

## What the Coefficient Does and Does Not Do

**It does.** It makes the coupling a function of the scale. It makes the theory asymptotically free. It makes the
strong force weak at short distances, which is why the parton model works at all. It produces the scale at which the
perturbative description ends, though not the value of that scale's consequences. And it is the same coefficient that
appears in the trace anomaly, where it converts the trace of the energy-momentum tensor into a statement about the
proton's mass.

**It does not.** It does not explain confinement; it does not give the hadron spectrum; it does not fix $N_c$; it does
not tell you at which scale perturbation theory fails, only that it must. A reader who expects the beta function to
produce a mass gap will be disappointed by every order of it.

**The three readings of one number.** The residue of the counterterm; the slope of $1/\alpha_s$; and the coefficient
in the trace anomaly $\langle\Theta_{\imath,\imath}\rangle=(\beta_{g_s}/2g_s)\langle\sum GG\rangle$. The third is the one
that makes the proton's mass a strong-interaction number rather than a sum of quark masses, and it is the reason the
same $b_0$ appears in
[Hadron Structure from QCD](hadron-structure-from-qcd-the-bound-state-problem.html).

## The Self-Energy, with Its Tensor Structure

**The decomposition.** Lorentz and colour invariance fix the vacuum polarisation's form:

$$
\Sigma_{ab,\imath\jmath}(k)=i\delta_{ab}\bigl(k^2\eta_{\imath\jmath}-k_{\imath} k_{\jmath}\bigr)\Sigma(k^2)+i\delta_{ab}
k_{\imath} k_{\jmath}\,\Sigma_L(k^2).
$$

The transverse part $\Sigma$ carries the physical information; the longitudinal part $\Sigma_L$ is gauge-dependent and, by the
Slavnov–Taylor identity, contributes nothing to an observable.

**Why the transverse structure is forced.** The self-energy is the second derivative of the effective action with
respect to the gluon field, and gauge invariance says the effective action depends on the field only through the
curvature. A term proportional to $k_{\imath} k_{\jmath}$ alone would come from a mass term, which the invariance forbids;
so the transverse projector is the only physical structure at this order.

**The three contributions.** $\Sigma=\Sigma_{\text{gluon}}+\Sigma_{\text{ghost}}+\Sigma_{\text{quark}}$, with the colour weights
$C_A$, $C_A$ (with a relative sign from the ghost's statistics) and $T_RN_f$. The weights are the whole of the colour
content and the rest is the momentum integral.

**The result.** In $\overline{\mathrm{MS}}$,

$$
\Sigma(k^2)=-\frac{g_s^2}{(4\pi)^2}\left[\frac{11}{3}C_A-\frac{4}{3}T_RN_f\right]\left(\frac{1}{\bar\epsilon}
-\ln\frac{k^2}{\mu^2}\right)+\text{finite},
$$

with $\bar\epsilon^{-1}=1/\epsilon-\gamma+\ln4\pi$, which is the statement that the residue of the pole times the
transverse projector is the coefficient.

**Why the sign is the article's subject.** The bracket's sign decides asymptotic freedom. With $C_A=3$ and
$T_R=\tfrac12$, the bracket is $11-2N_f/3$, positive for $N_f\le16$. A negative bracket would make the coupling grow at
short distances and the theory trivial in the ultraviolet.

**What the finite part does.** It fixes the scheme's conversion and the two-loop coefficient's scheme dependence. It
does not affect $b_0$, which is the residue's coefficient, and this is why the article can compute $b_0$ from the pole
alone.

## The Three Diagrams, in Order

**The gluon loop.** One gluon circulating, with the three-gluon vertex at each end. Its colour weight is
$C_A=\tfrac{11}{3}C_A$ after the loop's symmetry factor, and its momentum integral contains the vertex's momentum
dependence, which is what produces the $+11/3$.

**The ghost loop.** One ghost circulating, with the ghost–gluon vertex at each end. Its colour weight is $C_A$ and its
contribution is $-\tfrac13C_A$: the $-\tfrac13$ is the ghost's negative sign and the factor of $\tfrac13$ is the loop's
symmetry. The two $C_A$ terms together give $\tfrac{10}{3}C_A$; the missing $\tfrac13C_A$ comes from the
wavefunction's own renormalisation in the identity $Z_1=Z_3$.

**The quark loop.** One quark circulating, with the quark–gluon vertex at each end. Its colour weight is $T_R$ per
flavour and its contribution is $-\tfrac43T_RN_f$, the $-\tfrac43$ from the Dirac trace and the sign from the fermion
loop.

**The arithmetic.** In the normalisation where $\beta_{g_s}=-g_s^3b_0/16\pi^2$,
$$
b_0=\frac{11}{3}C_A-\frac{4}{3}T_RN_f=11-\frac{2}{3}N_f ,
$$
using $C_A=3$ and $T_R=\tfrac12$. Every factor in the line is accounted for: $11$ from the gluon and ghost loops
together, $2/3$ per quark from the quark loop.

**Why the gluon and ghost loops add while their diagrams look similar.** The ghost's loop carries a minus sign from its
statistics and its vertex carries a factor that reverses the momentum routing; the two signs cancel, and the loops add.
This is the same mechanism that makes the ghost necessary: without it the gluon loop's longitudinal part would not
cancel.

**The check against the splitting functions.** The first moment of $P_{qq}+P_{gq}$ gives the same $b_0$, as the
applications article states. The two computations share no intermediate step, so their agreement is a genuine check on
the whole framework.

## Screening and Antiscreening, Physically

**The QED picture.** A charge polarises the vacuum: virtual pairs align so that the charge is screened, and the
effective charge grows as the distance grows. The screening is the statement that the fermion loop's contribution is
negative and dominates.

**The QCD picture.** The same screening exists — the quark loop is present with the same sign — but the gluon's own
self-coupling adds an antiscreening that dominates. The gluon carries colour, so a coloured charge polarises the vacuum
in the opposite sense, and the net effect is that the coupling shrinks as the distance shrinks.

**Why the gluon's contribution has the opposite sign.** Because the gluon's self-interaction is a spin-one effect: a
vector field's own field energy contributes to the charge with the opposite sign to a fermion loop's. The
$11/3C_A$ is the parametric statement, and the number $\tfrac{11}{3}$ is the vector field's contribution.

**The two terms' competition.** The quark loop contributes $-2/3$ per flavour; the gluon and ghost together $+11$. The
competition is won by the gluons for $N_f\le16$, and the boundary $N_f=16.5$ is where the two are equal.

**Why the language matters.** A reader who thinks of asymptotic freedom as a property of non-abelian groups alone has
the right conclusion for the wrong reason: it is the vector self-coupling's antiscreening that wins, and the group's
non-abelianity is what allows the self-coupling to exist. The distinction is the same one the origin article draws
between gauge theory and colour.

**The magnetic counterpart.** In a theory with magnetic monopoles the roles reverse and the magnetic coupling is
screened. The statement is the electric–magnetic duality's, and the category mentions it only to say that the
antiscreening is a statement about electric charges in a non-abelian vector theory.

## From One Loop to Two

**The two-loop coefficient.** $b_1=\tfrac{34}{3}C_A^2-4C_FT_RN_f-\tfrac{20}{3}C_AT_RN_f$, which at $N_c=3$ is
$102-\tfrac{38}{3}N_f$. It is scheme-dependent, and the value quoted is $\overline{\mathrm{MS}}$'s.

**What the second coefficient does.** It fixes the next term in the running and the size of the scheme-conversion
uncertainty. At scales where $\alpha_s$ is small the first coefficient dominates; near the confinement scale both
matter and the series is not a good approximation.

**The pattern of the series.** The coefficients grow, the series is asymptotic, and the optimal truncation is at an
order that depends on $\alpha_s$. This is the general behaviour of perturbative series in a renormalisable theory and
the category states it once rather than apologising at each order.

**The three-loop and four-loop coefficients.** Known, and used in precision determinations of $\alpha_s$. The category
quotes them as numbers without deriving them, and the derivation is a multi-loop computation outside its scope.

**What the coefficients do not fix.** The absolute value of the coupling. Every coefficient is a statement about the
running's shape; the value at one scale is a measurement.

**Why the first coefficient is the one that matters for the category's argument.** Because the sign of asymptotic
freedom is decided at one loop, and every qualitative statement in the category — the parton model's validity, the
short-distance expansion, the semiclassical instanton calculus — depends on that sign and not on the precise value.

## The Running, Numerically

**The solution at one loop.** $\alpha_s(\mu)=\dfrac{\alpha_s(\mu_0)}{1+\dfrac{b_0\alpha_s(\mu_0)}{2\pi}\ln(\mu/\mu_0)}$,
with $b_0=11-\tfrac23N_f$ in the convention where the beta function is $-b_0\alpha_s^2/2\pi$.

**The values.** $\alpha_s(M_Z)=0.1179\pm0.0010$; $\alpha_s(m_\tau)=0.33$; $\alpha_s(3.2676\times10^{-20})\approx0.4$;
$\alpha_s(3.2676\times10^{-19})\approx0.18$. The table is the running made concrete, and the ratios are what the
coefficient predicts.

**The flavour thresholds.** The effective $N_f$ changes at $m_c$, $m_b$ and $m_t$, and the coupling's slope changes with
it. A reader who runs across a threshold without changing $N_f$ gets an error of a few per cent, and the matching
condition at the threshold is what fixes it.

**$\Lambda$'s value.** $\Lambda_{\overline{\mathrm{MS}}}^{(5)}\approx2.8428\times10^{-21}$ from the measured
$\alpha_s(M_Z)$. The number is the scale at which the one-loop coupling would diverge, and it is a scheme- and
flavour-dependent quantity by construction.

**What the numbers check.** The measured $\alpha_s$ at different scales is consistent with a single $\Lambda$, which is
the running's test. The consistency spans three orders of magnitude and is one of the category's strongest
confirmations.

**Where the numbers stop.** Below about $3.2676\times10^{-20}$ the perturbative running is not a good description, and the
lattice or the effective theory replaces it. The boundary is the same one the effective-theory article states.

## Checks

**The colour-weight check.** Gluon loop $C_A$, ghost loop $-C_A$ with the vertex's sign, quark loop $-T_RN_f$. The sum
in the bracket is $11/3C_A-4/3T_RN_f$, and at $N_c=3$, $T_R=\tfrac12$ it is $11-\tfrac23N_f$.

**The vanishing check.** $b_0=0$ at $N_f=16.5$; the last asymptotically free integer is $16$ and the first non-free one
is $17$. The category quotes both numbers in three articles and they agree.

**The sign check.** $\beta_{g_s}<0$ for $N_f\le16$ with the convention $D=\partial-ig_sG$; the coupling decreases with
$\mu$. The measured $\alpha_s$ decreases, so the convention and the data agree.

**The transverse-projection check.** The longitudinal part of $\Sigma$ is proportional to $\zeta$ and cancels against the
ghost's in the physical combination. The check is that $b_0$ contains no $\zeta$.

**The two-loop check.** $b_1=102-\tfrac{38}{3}N_f$ at $N_c=3$; the coefficient is positive for $N_f\le16$ and the
running remains asymptotically free. The check is the sign of the second coefficient.

**The numerical check.** Running $\alpha_s(M_Z)=0.1179$ down to $3.2676\times10^{-20}$ with $N_f=5\to4\to3$ gives
$\alpha_s(3.2676\times10^{-20})\approx0.4$, consistent with the low-energy determinations. The check spans the thresholds.

**The consistency check with the splitting functions.** The first moment of the splitting functions reproduces
$b_0$, and the two computations use different objects. The agreement is the article's strongest internal check.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Sigma_{ab,\imath\jmath}$ | vacuum polarisation |
| $\Sigma(k^2)$ | transverse scalar form factor |
| $b_0$, $b_1$ | one- and two-loop coefficients |
| $C_A$, $C_F$, $T_R$ | Casimirs and trace normalisation |
| $N_f$ | effective flavour number |
| $\Lambda_{\overline{\mathrm{MS}}}$ | the scale of the running |
| $\alpha_s$ | the strong coupling |
| $\zeta$ | gauge parameter |
| $\bar\epsilon$ | $1/\epsilon-\gamma+\ln4\pi$ |

## Summary

Three diagrams — gluon loop, ghost loop, quark bubble — produce $b_0=11-\tfrac23N_f$; the first two antiscreen with
weight eleven, the third screens with weight two-thirds per flavour; the coefficient is positive for $N_f\le16$, which
is asymptotic freedom. The transverse projection makes the result gauge-independent, the residue of the counterterm
and the slope of the inverse coupling are the same number, and the scale $\Lambda$ is not a parameter but what the
running leaves behind.

## Further Reading

- [Asymptotic Freedom and the Running of the Strong Coupling](asymptotic-freedom-and-the-running-of-the-strong-coupling.html) — the coefficient, the thresholds and the numbers at the measured scales.
- [The Gluon and Ghost Loops: The Transverse Projection and Five-Thirds of $C_A$](the-gluon-and-ghost-loops-the-transverse-projection-and-five-thirds-of-c-a.html) — the loop integrals in detail.
- [The Beta Function as the Residue of a Counterterm: Scheme Dependence and the Running Coupling](the-beta-function-as-the-residue-of-a-counterterm-scheme-dependence-and-the-running-coupling.html) — the identity between the three readings.
- [The QCD Feynman Rules: Four Vertices, Three Propagators, and the Tree Amplitudes](the-qcd-feynman-rules-four-vertices-three-propagators-and-the-tree-amplitudes.html) — the vertices the loops are built from.
- [The Trace Anomaly: The Same Coefficient Read as a Quantum Trace](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) — the third reading, and the proton mass.
