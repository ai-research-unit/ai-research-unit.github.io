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

**Why the self-energy must be transverse.** The vacuum polarisation $\Pi_{\imath\jmath}(k)$ is contracted with a
conserved current, so $k_\imath\Pi_{\imath\jmath}=0$ and the tensor has the form
$\Pi_{\imath\jmath}=(k_\imath k_\jmath-k^2\delta_{\imath\jmath})\Pi(k^2)$. In the non-abelian theory the statement is
the Slavnov–Taylor identity rather than the Ward identity, and it holds for the same reason: the current that couples
to the gluon is conserved.

**What the projection removes.** The longitudinal part, which in a general gauge is nonzero diagram by diagram and
cancels in the sum. The $\zeta$-dependent pieces live there, which is why the physical coefficient is
gauge-independent and why a calculation that keeps only the transverse part never sees $\zeta$.

**The residue.** The divergent part of $\Pi$ is a constant times $1/\epsilon$ in dimensional regularisation; the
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

**The numbers.** $\alpha_s(M_Z)=0.1179$; $\Lambda_5=87\ \mathrm{MeV}$ in the five-flavour theory; the coupling falls
from about $0.3$ at $2\ \mathrm{GeV}$ to about $0.09$ at $1\ \mathrm{TeV}$. Each number is quoted in a stated scheme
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
in the trace anomaly $\langle\Theta^\imath_\imath\rangle=(\beta_{g_s}/2g_s)\langle\sum GG\rangle$. The third is the one
that makes the proton's mass a strong-interaction number rather than a sum of quark masses, and it is the reason the
same $b_0$ appears in
[Hadron Structure from QCD](hadron-structure-from-qcd-the-bound-state-problem.html).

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
