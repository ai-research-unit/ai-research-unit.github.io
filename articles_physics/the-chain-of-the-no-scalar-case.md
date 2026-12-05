# __The Chain of the No-Scalar Case: The Generating Functional, the Fermion Determinant and the Cross Section__

----> <a
href="../articles_physics_simplified/the-chain-of-the-no-scalar-case_simplified.html">Simplified version of
this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** How do the case's correlators collect into functionals, and what does the chain look like when
there is no scalar?

**The answer.**

$$
\boxed{\;Z[J,\eta,\bar\eta]=\int\mathcal D A\,\mathcal D\xi\,\mathcal D\bar\xi\;
e^{-S+\sum J A+\sum(\bar\eta\xi+\bar\xi\eta)},\qquad
W=\ln Z,\qquad
\Gamma=\text{the Legendre transform of }W.\;}
$$

Three functionals and a determinant. The sources are the connection's $J_{a,\imath}$ and the fermion's
$\eta_{f},\bar\eta_{f}$; there is no scalar source, because there is no scalar. The Gaussian is the gauge-fixed
quadratic form times the fermion determinant; the ghost determinant cancels the unphysical polarisations.

**Why it is a chain.** Each arrow is a construction and not a computation: the integral produces $Z$; the
logarithm produces $W$, whose derivatives are the connected correlators; the Legendre transform produces
$\Gamma$, whose one-particle-irreducible vertices are the Feynman rules' inputs; and the LSZ reduction produces
the cross section from $\Gamma$'s poles. The case does not skip a link and does not add one.

**Position.** Ninth article of *Biquaternion Universe Primordial Model No-Scalar*. It states the chain and defers
the Gaussian computation to *The Machinery*, the rules to *The Diagram and the Cross Section*, the running to
*What the Coefficient Is For* and the loops to *The One-Loop Coefficient*.

## The Generating Functional

**The sources.** $J_{a,\imath}$ for the fifteen connections, $\eta_{f}$ and $\bar\eta_{f}$ for the eight Weyl
fields. The source term is

$$
\sum_{a,\imath}J_{a,\imath}A_{a,\imath}+\sum_{f}\bigl(\bar\eta_{f}\xi_{f}+\bar\xi_{f}\eta_{f}\bigr),
$$

and its derivatives at $J=\eta=0$ produce the correlators. The scalar source is absent: the parent has a
$\mathcal J$ for $\Xi$ and the case has none, so the case's functional has two source blocks and not three.

**The integral.**

$$
Z[J,\eta,\bar\eta]=\int\mathcal D A\,\mathcal D\xi\,\mathcal D\bar\xi\;
\exp\Bigl(-S[A,\xi,\bar\xi]+\text{sources}\Bigr),
$$

with the measure of *The Promotion*: the orbit divided out, the fixing and the ghosts inserted. The integration is
formal; what the article states is its structure and the fact that the fermions enter as a determinant.

**What the functional is not.** It is not the partition function of a thermal ensemble: the temperature is a
boundary condition and belongs to *The Thermodynamics*. It is not the S-matrix: the S-matrix is the LSZ
reduction of its connected part. And it is not the effective action: it is the object the effective action is
the logarithm of.

## The Gaussian and the Determinants

**The quadratic part.** Expanding the action to second order, the gauge part is $\tfrac12\sum A K_{A}A$ with
$K_{A}$ the gauge-fixed kernel, the ghost part is $\sum\bar cK_{c}c$, and the fermion part is
$\sum\bar\xi\,\mathcal K_{f}\xi$ with $\mathcal K_{f}=iD$.

**The integral of the Gaussian.**

$$
Z_{0}=\bigl(\det K_{A}\bigr)^{-1/2}\det K_{c}\;\det(iD),
$$

with the signs the anticommuting measure gives: the bosonic Gaussian produces an inverse square root, the ghost
produces a determinant, and the fermion produces a determinant in the numerator. The three factors are the whole
of the one-loop content in the free limit.

**The exponents.** The one-loop effective action is

$$
\Gamma_{1}=\tfrac12\operatorname{Tr}\ln K_{A}-\operatorname{Tr}\ln K_{c}
-\operatorname{Tr}\ln(iD),
$$

and the three terms' coefficients sum to $b_{0}=12$. The gauge and ghost terms give the $+44/3$; the fermion
term gives the $-8/3$. No fourth term exists, because there is no scalar determinant to contribute the $-2/3$.

**Why the fermion term is the whole of the matter.** In the parent the exponent also has $-\operatorname{Tr}\ln
K_{\Xi}$, the scalar's determinant, and a mixed term from the Yukawa coupling's expansion. Both are absent. The
case's matter content in the exponent is a single trace-log, and that is the chain's structural simplification.

## The Connected Functional

**The definition.**

$$
W[J,\eta,\bar\eta]=-\ln Z[J,\eta,\bar\eta],
$$

with the sign convention that makes the connected two-point function the inverse of the quadratic kernel.
Derivatives of $W$ at zero sources are the connected correlators: one derivative gives the expectation, two give
the connected propagator, and so on.

**What it contains.** The tree-level part is the classical action evaluated at the solution; the one-loop part is
the trace-log above; the higher parts are the loops the coupling multiplies. The case's $W$ has no scalar
expectation to carry: $\langle\Xi\rangle$ does not exist, and the parent's condensate line is replaced by
$\langle\bar\xi\xi\rangle$, which is zero in the phase and nonzero only below it.

**The Legendre transform.** $\Gamma[\bar A,\bar\xi,\bar{\bar\xi}]=W-\text{(sources)}\cdot\text{(fields)}$,
whose derivatives are the one-particle-irreducible vertices. The case's $\Gamma$ has the three vertex types of
*The Fields and Admissible Terms* and no fourth; the scalar's vertices are absent with the scalar.

## What the Logarithm Buys

**The expansion.** $Z$'s power series in the sources contains every diagram, connected and disconnected. The
logarithm $W=\ln Z$ contains the connected ones only, because $\ln(1+x)$ cancels the products: the vacuum
bubbles exponentiate and divide out, and the linked-cluster theorem is the statement that they do.

**The vacuum's normalisation.** $Z[0]$ is the sum of closed diagrams; dividing by it is the normalisation
$\langle0|0\rangle=1$. The case's $Z[0]$ has the ghost's and the gauge's and the fermion's determinants in it and
no scalar determinant, so the vacuum energy's content is the three and not the four.

**Why this matters for the amplitudes.** A cross section is a ratio of correlators, and the ratio is what makes
the vacuum bubbles cancel. The case's ratio is the parent's with the scalar's diagrams removed from numerator and
denominator alike, which is why the amplitudes of *The Diagram and the Cross Section* are the parent's with the
scalar's rules deleted and no further adjustment.

**The Legendre transform.** $\Gamma[\bar A,\bar\xi,\bar{\bar\xi}]=W-J\cdot\bar A-\ldots$ is the one-particle-
irreducible functional: its tree diagrams are the amplitudes, its second derivatives the inverse propagators, its
third the proper vertices. The case's $\Gamma$ has the same three types of leg as its density and no scalar leg.

**The order's bookkeeping.** A loop in $\Gamma$ costs $\frac{h}{2\pi}$; the correspondence between the loop count and the
power of $\frac{h}{2\pi}$ is what lets the article speak of *the one-loop coefficient* as a single number. The case's
first loop is the gauge, ghost and fermion determinants' logarithms' quadratic parts, and their sum is
$11/3\cdot4-4/3\cdot\tfrac12\cdot4=12$.

## LSZ, in the Case's Variables

**The reduction.** An $n$-point Green's function becomes a scattering amplitude when each external leg is
amputated and put on shell: the propagator's pole is cancelled by the inverse propagator and the residue is the
wave-function renormalisation's square root. The case's external legs are gauge and fermion ones.

**The gauge leg's residue.** Two transverse polarisations, and the residue is the same for both because the
propagator is transverse. The renormalisation constant $Z_{3}$ is one number per generator, and the fifteen are
equal by the group's symmetry.

**The fermion leg's residue.** One helicity per Weyl field, and the residue is $Z_{2}$'s. The Ward identity's
$Z_{1}=Z_{2}$ is what makes the vertex's renormalisation cancel against the two legs' and leaves $g_{4}$ as the
only running coupling.

**What LSZ does not do.** It does not make a confined state: the reduction assumes asymptotic states that are the
fields' own, and the case's phase has them. Below $M_{\mathrm{VR}}$ the asymptotic states are the Goldstones and
the hadrons, and the reduction is the chiral theory's and the lattice's.

**The crossing.** The same $\Gamma$ gives the crossed amplitudes, so the case's four elastic processes of *The
Applications* are one functional's four readings. The article does not repeat the amplitudes and states the
identity.

## The Chain's Three Numbers

**Fifteen.** The number of connections, hence of gauge legs' colours, hence of the adjoint's dimension. It
appears in the gauge determinant's trace, in the ghost's, and in every colour sum.

**Eight.** The number of Weyl fields, hence of fermion legs' flavours. It appears in the fermion determinant's
trace and in the axial anomaly's coefficient.

**Twelve.** The coefficient the first two produce when the determinants' logarithms are expanded: $44/3-8/3$.
The three numbers are the chain's whole arithmetic, and the articles that follow read one of them each.

## The Cross Section

**The reduction.** LSZ amputates the external propagators and puts the external states on shell at
$k^{2}=0$. Since every state in the case is massless, the on-shell condition is the light cone and the
amplitudes are the massless ones: no mass insertion, no scalar channel, no longitudinal gauge state.

**What the amplitudes are.** The tree amplitudes of a gauge theory with fermions in the fundamental: $gg\to gg$
from $AAA$ and $AAAA$, $q\bar q\to gg$ from two $\bar\xi A\xi$ vertices, $qg\to qg$ from one of each, and
$q\bar q\to q\bar q$. The article states the list and does not recompute a vertex; the vertices are *The Diagram
and the Cross Section*'s.

**What the cross section is not.** It is not a hadronic cross section: there is no confinement in the phase, so
the external states are the fundamental fields and not bound states. It is not a scalar-production cross
section: no scalar exists to be produced. And it is not a thermal rate: that is *The Thermodynamics*'s.

**The unitarity check.** The optical theorem holds with the forty-six states: the imaginary part of a forward
amplitude is the sum over the states the case has. There is no scalar channel to add and none to check.

## What Is Simpler Than the Parent

**One determinant.** The parent's Gaussian carries a Dirac determinant and a scalar determinant; the case carries
the Dirac determinant alone. That is one fewer functional determinant in every correlator.

**No scalar zero-mode problem.** The scalar determinant can vanish on configurations where $\Xi$ has a zero
mode, and the parent's chain has to handle that. The case's determinant vanishes only where the Dirac operator
has a zero mode, and that is the instanton's eight modes and nothing else.

**No mixed Yukawa expansion.** The parent's one-loop exponent has terms from expanding $\bar\xi\Xi\xi$ around a
background; the case has no such term. The case's one-loop content is three traces and not five.

**What is not simpler.** The gauge and ghost sectors are the parent's, with the parent's $\zeta$ dependence and
the parent's Ward identity. The case's simplification is entirely on the matter side, and the article says so
rather than claiming a simpler gauge theory.

## What the Article Does Not Do

It does not compute the Gaussian, which is [the machinery
article](../articles_physics/the-machinery-under-the-primordial-action-trace-curvature-ghosts-and-one-loop.html)'s.
It does not state the Feynman rules, which is *The Diagram and the Cross Section*'s. It does not evaluate the
trace-logs, which is *The One-Loop Coefficient*'s. And it does not discuss the effective action's potential,
which does not exist here: *The Effective Theory* states why.

## Checks

1. Two source blocks: $J_{a,\imath}$ and $\eta_{f},\bar\eta_{f}$; no scalar source.
2. $Z_{0}=(\det K_{A})^{-1/2}\det K_{c}\det(iD)$: three factors, the signs the measure gives.
3. $\Gamma_{1}=\tfrac12\operatorname{Tr}\ln K_{A}-\operatorname{Tr}\ln K_{c}-\operatorname{Tr}\ln(iD)$.
4. The three terms sum to $b_{0}=44/3-8/3=12$; no scalar term.
5. $W=-\ln Z$; two derivatives give the connected propagator.
6. $\Gamma$ has three vertex types; no scalar vertex.
7. LSZ at $k^{2}=0$: every external state is massless.
8. The optical theorem sums over forty-six states.
9. The case's simplification is on the matter side: one determinant, no scalar zero mode, no Yukawa expansion.

## Summary

The chain of the case is three functionals and a determinant: the generating functional with sources for the
fifteen connections and the eight Weyl fields and no scalar source, the connected functional as its logarithm,
and the effective action as the Legendre transform, whose poles LSZ reduces to cross sections. The Gaussian is
$(\det K_{A})^{-1/2}\det K_{c}\det(iD)$, the three trace-logs sum to $b_{0}=12$, and the fermion determinant is
the whole of the matter content. The chain is simpler than the parent's in exactly one place — a single Dirac
determinant, no scalar zero-mode problem and no mixed Yukawa expansion — and identical everywhere else.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $J_{a,\imath}$ | the connection's source |
| $\eta_{f},\bar\eta_{f}$ | the fermion's sources |
| $Z_{0}$ | $(\det K_{A})^{-1/2}\det K_{c}\det(iD)$ |
| $W=-\ln Z$ | the connected functional |
| $\Gamma$ | the Legendre transform, the 1PI functional |

## Further Reading

- [The Generating Functional of the Primordial Model: Sources for the Quartet, the Eight and the Fifteen](the-generating-functional-of-the-primordial-model-sources-for-the-quartet-the-eight-and-the-fifteen.html). The parent's sources.
- [The Connected Functional of the Primordial Model: The Free Gaussian and the Classical Limit](the-connected-functional-of-the-primordial-model-the-free-gaussian-and-the-classical-limit.html). $W$ and its limit.
- [The Chain After the Action: From the Integral to the Cross Section](the-chain-after-the-action-from-the-integral-to-the-cross-section.html). The chain's own article.
- [The Chain of QCD: The Generating Functional, the Colour Trace, and the Cross Section](the-chain-of-qcd-the-generating-functional-the-colour-trace-and-the-cross-section.html). The same chain in QCD.
- [The Chain of the Traceless-Yukawa Case](the-chain-of-the-traceless-yukawa-case.html). The same chain with a scalar.
