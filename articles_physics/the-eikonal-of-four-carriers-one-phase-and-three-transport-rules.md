# __The Eikonal of Four Carriers: One Phase and Three Transport Rules__

----> <a href="../articles_physics_simplified/the-eikonal-of-four-carriers-one-phase-and-three-transport-rules_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** This is the *The Solutions* sub-slot of the short-wavelength limit, corner 4. The eikonal ansatz
writes each field as an amplitude times a phase. Is the phase the same object for every carrier, and is the transport
the same?

**The claim.** The phase is one function and the transport is not: a massless vector keeps two polarisations, a
massive one keeps three and loses the longitudinal component at order $\varepsilon$, a Dirac field transports a spin
density and a scalar only a current. Four carriers, one eikonal equation, and the corner's exactness is a property of
the scalar and of nothing else.

**The answer.**

$$
\boxed{\;
\text{scalar}:1,
\qquad
\text{Dirac}:2,
\qquad
\text{massless vector}:2,
\qquad
\text{massive vector}:3
\;}
$$

**What this article is not.** It is not a derivation of the eikonal approximation, which the corpus gives in the
adiabatic-action article. It is not a claim that the four transports are unrelated; they share the same phase. It is
not a claim that the scalar is the only carrier with an eikonal; it is the only one whose eikonal closes exactly.

**Standing.** The density is $\mathcal L^{(4)}$: eight lines, forty-nine rows, nineteen parameters. The carriers are
the scalar (the Higgs), the Dirac field (the fermions), the massless vector (the photon and gluons) and the massive
vector ($W$ and $Z$). The parameter used is $\varepsilon=\lambda/(2\pi L)$, assumed small.

## One Phase

The eikonal ansatz is the same for all four carriers, and so is the equation the phase obeys.

**The ansatz.** Write each field as $\phi(x)=a(x)e^{iS(x)/\hbar}$, with $a$ slowly varying and $S$ rapidly varying.
The gradient of the phase is the momentum: $\partial_\mu S=p_\mu$.

**The phase equation.** To leading order in $\hbar$, every carrier's field equation reduces to the same
Hamilton–Jacobi equation,

$$
g^{\mu\nu}\partial_\mu S\,\partial_\nu S=m^{2}c^{2},
$$

with $m=0$ for the photon and the gluon. The phase does not know which carrier it belongs to.

**Why the phase is universal.** The leading term in the expansion comes from the highest derivative acting on the
exponential, and every field equation has the same highest-derivative structure: the metric times two derivatives. The
mass and the spin enter at the next order.

**The classical orbit.** The phase's characteristics are the classical trajectories. One eikonal equation gives one
family of rays, and the four carriers follow the same rays in the same background.

## Three Transports

The next order in the expansion is the transport equation, and it depends on the carrier.

**The scalar.** For a scalar the transport is

$$
\partial_\mu\left(a^{2}\,\partial^{\mu}S\right)=0,
$$

which is current conservation for the current $j^\mu=a^{2}\partial^{\mu}S$. One amplitude, one equation, and the
equation closes.

**The Dirac field.** For a spinor the amplitude is a spinor, and the transport is a matrix equation for the spin
density. The leading eikonal gives the classical spin precession along the ray, and the subleading terms couple the
spin to the field gradient.

**The massless vector.** The amplitude is a polarisation vector with two physical components. The transport parallel
transports the transverse polarisation along the ray; the two components do not mix at leading order.

**The massive vector.** The amplitude has three components, and the transport is a $3\times3$ system. The longitudinal
component's amplitude is suppressed by $m/E$ relative to the transverse ones, so it disappears at order
$\varepsilon$.

**The table.** The four transports side by side.

| carrier | on-shell components | transported quantity | transport closes? |
|---|---|---|---|
| scalar | $1$ | current $a^{2}\partial S$ | yes, one equation |
| Dirac | $2$ | spin density | no, matrix equation |
| massless vector | $2$ | transverse polarisation | yes, parallel transport |
| massive vector | $3$ | three polarisations | no, longitudinal suppressed |

## The Vector Loses the Longitudinal Mode

The massive vector's third polarisation is the article's sharpest example of a transport that is not universal.

**The polarisations.** A massive spin-one field has three polarisations: two transverse and one longitudinal. A
massless one has two. The difference is the longitudinal mode.

**The suppression.** The longitudinal polarisation vector is $\epsilon_L^\mu\sim k^\mu/m$ at high momentum, and the
amplitude for emitting it is suppressed by $m/E$ relative to the transverse amplitudes. That ratio is $\varepsilon$,
the eikonal parameter.

**The consequence.** At leading eikonal order the massive vector transports like a massless one: two transverse
components. The third component appears at order $\varepsilon$, and it is the one that carries the Goldstone
degree of freedom.

**Why that matters for the phase.** The phase is unchanged. The longitudinal mode's suppression is a statement about
the amplitude, not about the phase, which is why one phase can serve a two-component and a three-component transport.

**The massless case.** For the photon and the gluon there is no third component at any order, and the transport is
two-dimensional exactly. The gluon's colour index is an extra label but not an extra polarisation.

## The Dirac Field Transports Spin

The spinor's transport is the one that carries the most structure, and it is where the eikonal's approximation is
visible.

**The spin density.** The Dirac amplitude is a spinor $u(p)$, and the transport equation propagates the spin density
$u\bar u$ along the ray. The leading term is the classical spin precession in the background field.

**The subleading coupling.** The field gradient couples to the spin through the same commutator that produced the
spin–orbit half. The eikonal's leading order drops that coupling, and the dropped term is the spin–orbit piece.

**The consequence for the corner.** The Dirac eikonal is exact only to leading order in $\varepsilon$; the spin
transport is an approximation. The scalar's transport, by contrast, has no spin to couple and closes at leading order.

**The comparison.** The scalar's one equation is exact for the eikonal ansatz; the Dirac's matrix equation is exact
only in the leading eikonal limit. That is the precise sense in which the corner's exactness belongs to the scalar.

## Why the Scalar Is Exact

The scalar's transport is a conservation law, and a conservation law does not need a spin structure.

**The closure.** The scalar's amplitude is one complex number. The transport equation is one real equation for its
modulus. There is no leftover component and no matrix structure, so the equation closes on the ansatz.

**The contrast.** The Dirac amplitude has four complex components; the vector has four. Their transports are matrix
equations, and the leading eikonal truncates them. The truncation is an approximation, controlled by $\varepsilon$.

**The exactness claim.** The corner is exact where the transport closes, and it closes only for the scalar. For the
other three carriers the eikonal is an approximation whose error is the next order in $\varepsilon$.

**The honest scope.** "Exact" here means exact for the eikonal ansatz at leading order in $\hbar$, not exact for the
full quantum theory. The scalar's leading eikonal has no truncation of its own transport; the others do.

## The Refusal

The corner refuses two universalities.

**It refuses a universal transport.** The phase is one function; the transport is four. A calculation that uses the
scalar's transport for a vector or a spinor is wrong at order $\varepsilon$.

**It refuses a universal polarisation count.** The counts $1,2,2,3$ are the carriers' on-shell degrees of freedom, and
they are not the same. The eikonal does not make them the same; it only makes the phase the same.

**What remains.** One phase, four transports, and an exactness that belongs to the scalar. That is the article's
content, and it is a statement about the solutions and not about the density.

## What This Article Adds

The corpus states the eikonal phase equation in the adiabatic-action article and the polarisation counts in the
vector articles. What is not already there is the table of four transports and the statement that the eikonal's
exactness is a property of the scalar alone: the scalar's transport closes, and the other three are approximations
controlled by $\varepsilon$. The one thing this article adds is that table and that attribution.

## Notation

| symbol | meaning |
|---|---|
| $S$ | the eikonal phase |
| $a$ | the eikonal amplitude |
| $\varepsilon$ | the short-wavelength parameter |
| $\epsilon_L^\mu$ | the longitudinal polarisation of a massive vector |

## Further Reading

- [The Eikonal Phase of a Free Propagator: A Line and Not a Path-Ordered Matrix](../articles_physics/the-eikonal-phase-of-a-free-propagator-a-line-and-not-a-path-ordered-matrix.html). The phase the four carriers share.
- [The Adiabatic Action Above $m_e c$: The Eikonal Functional, the Amplitude Transport and the Potential That Enters the Phase](../articles_physics/the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html). The transport equation in its original setting.
- [The Wilson Line as the Eikonal: A Phase That Is an Element of $SU(3)$](../articles_physics/the-wilson-line-as-the-eikonal-a-phase-that-is-an-element-of-su-three.html). The gluon's phase and its colour label.
- [The Coulomb Phase, Exact in $Z\alpha$: The Eikonal That Reproduces Rutherford](../articles_physics/the-coulomb-phase-exact-in-z-alpha-the-eikonal-that-reproduces-rutherford.html). The scalar-like case that is exact.
