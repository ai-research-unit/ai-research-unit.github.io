# __The Chain of Electrodynamics: The Propagators, the Generating Functional, and the Cross Section__

**Charge and coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the electron carries $q=-e$. The rationalized amplitude coupling is $\hat e=2\sqrt{2}\,\pi e$; displays of squared amplitudes written with $\hat e$ use that amplitude normalization.


----> <a href="../articles_physics_simplified/the-chain-of-electrodynamics-the-propagators-the-generating-functional-and-the-cross-section_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this article is.** The chain slot of *Biquaternion Universe Quantum Electrodynamics*. It is the ladder from the action
to the cross section, and it names the rung each later article occupies.

**The claim.** The chain has eight rungs, and each is a functional of the rung above it. The abelian sector's chain is
short because the sector has one vertex: the generating functional has two sources, Wick's theorem has two
propagators, and the diagram expansion has one interaction. Nothing in the chain adds a parameter.

**The answer.**

$$
\boxed{\;
S\;\longrightarrow\;G_n\;\longrightarrow\;Z[J,\bar\eta,\eta]\;\longrightarrow\;
W,\Gamma\;\longrightarrow\;D,S\;\longrightarrow\;S\text{-matrix}\;\longrightarrow\;
\mathcal M\;\longrightarrow\;\sigma
\;}
$$

| rung | the object | a functional of |
|---|---|---|
| 1 | the vacuum amplitude | the action |
| 2 | the correlator $G_n$ | the fields at $n$ points |
| 3 | the generating functional $Z[J,\bar\eta,\eta]$ | the two sources |
| 4 | the connected and 1PI functionals | the source and the Legendre transform |
| 5 | the two propagators | the inverse quadratic operators |
| 6 | the $S$-matrix | the asymptotic fields |
| 7 | the amplitude $\mathcal M$ | the amputated correlator |
| 8 | the cross section | the squared amplitude and the flux |

The order is the computation's, and each rung discards what the next does not need.

**What it does not do.** It does not evaluate a loop and it does not renormalise. The regulator slot does both. This
article builds the ladder the regulator stands on.

## The Rungs, One by One

**What each rung is a functional of.** The action is the input and is not a functional of anything above it. The
correlator is a functional of the action through the measure. The generating functional is a functional of the
correlators, because its Taylor coefficients are they. $W$ and $\Gamma$ are functionals of $Z$. The propagators are
the second derivative of $W$, so they are functionals of rung four as much as of the quadratic operator. The
$S$-matrix is the on-shell limit of the correlators, the amplitude is the amputated $S$-matrix element, and the cross
section is the squared amplitude integrated over phase space.

**What each rung discards.** The table of discards is the reason the ladder is a ladder and not a list:

| rung | what it keeps | what it throws away |
|---|---|---|
| 2 | the $n$ fields at $n$ points | the configuration the fields came from |
| 3 | the dependence on the source | the source's own dynamics |
| 4 | the one-particle-irreducible part | the pieces already in the propagators |
| 5 | the inverse quadratic operator | every interaction |
| 6 | the on-shell residue | the off-shell continuation |
| 7 | the invariant amplitude | the external wavefunctions |
| 8 | the spin-averaged square | the individual polarisations |

Each discard is a projection, and a projection loses information that the rung above never needs again.

## The Correlators

The $n$-point correlator is

$$
G_n(x_1,\dots,x_n)=\langle T\bigl(\xi(x_1)\cdots\xi(x_n)\bigr)\rangle_{\mathrm{vac}} ,
$$

with $T$ the time ordering and $\xi$ standing for any of the category's fields. At $n=2$ it is the propagator; at
$n=3$ it vanishes in the free theory and is the vertex in the interacting one; at $n=4$ it contains the first
scattering.

**The small orders, in the free theory.** $G_1=0$ by the symmetric vacuum; $G_2=D$, the propagator; $G_3=0$, because a
Gaussian's odd moments vanish; and $G_4$ is the sum of the three pairings of its four points,
$D_{12}D_{34}+D_{13}D_{24}+D_{14}D_{23}$, with no connected part. The pattern is the Gaussian's, and the interaction
is what breaks it at $n\geq3$.

**The vacuum is the reference.** The correlator is a vacuum expectation, and the vacuum is the promoted one. The
division by $Z[0]$ in the next rung is what removes the diagrams with no external point, and the vacuum's normalisation
is what makes the division meaningful. [The Expectation Value and the Correlation Function](the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n.html)
states the object once for the corpus.

## The Generating Functional

$$
Z[J,\bar\eta,\eta]
=\int\mathcal D A\,\mathcal D\tilde{Ξ}\,\mathcal D\bar{\tilde{Ξ}}\;
\exp\Bigl(i\theta_{\mathrm{act}}+i\theta_{\mathrm{src}}\Bigr),
\qquad
\theta_{\mathrm{act}}=2\pi S,
\qquad
\theta_{\mathrm{src}}=2\pi\Bigl(\langle J,A\rangle+\langle\bar\eta,\tilde{Ξ}\rangle+\langle\bar{\tilde{Ξ}},\eta\rangle\Bigr).
$$

**The two sources.** $J$ couples to the photon and the Grassmann pair $\bar\eta,\eta$ to the fermion. The sources are
external probes and not fields: nothing is added to the measure, and a dynamical source would make the object a
two-field partition function.

**The two angles are dimensionless for one reason.** Each is an action divided by $1/(2\pi)$: $\theta_{\mathrm{act}}$ is
the field action's, and $\theta_{\mathrm{src}}$ is the source pairing's, which is a bilinear form with the dimensions
of an action. One constant makes both dimensionless, and that is why the chain prints no separate normalisation for
the source.

**The three operations.** $Z[0]$ is the vacuum amplitude. The division $Z/Z[0]$ removes the disconnected diagrams
with no external point. The logarithm $W=-i\ln(Z/Z[0])$ removes the disconnected diagrams with several components, and
the Legendre transform of $W$ is the effective action $\Gamma$. The chain is the three operations in that order.

**The expansion.** $Z$ is analytic in the sources about zero and its Taylor coefficients are the correlators. The
$n$-th derivative brings down $n$ fields and $n$ factors of $2\pi$, and the correlator is the derivative with the
factors divided out. [The Generating Functional of Electrodynamics](the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)
carries the derivation, and [The Generating Functional](the-generating-functional-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html)
states the general case.

## Wick's Theorem

The interaction is one vertex, and the expansion in its power contracts the fields pairwise. A contraction of two
fields is the propagator, and a contraction of two fermion fields brings the anticommutator's sign. The theorem is

$$
T\bigl(\xi(x_1)\cdots\xi(x_n)\bigr)
=\text{the sum over pairings of the products of propagators},
$$

with the fermionic signs. For the abelian sector the sum has two kinds of line and one vertex, so every diagram is
counted by the number of photon lines, the number of fermion lines and the number of vertices.

**The contraction.** The two-point contraction is the propagator,
$\langle T\,\xi(x)\xi(y)\rangle_{\mathrm{vac}}=D(x-y)$, and the theorem is the statement that every higher correlator is a sum
of products of that one object. The number of pairings of $2n$ fields is $(2n-1)!!$: one for two fields, three for
four, fifteen for six. The count is the free theory's, and the interacting theory corrects it by replacing bare
propagators with dressed ones and by adding the vertices.

**The sign.** A contraction of two fermion fields is antisymmetric, so a diagram's sign is $(-1)^{\sigma}$, with
$\sigma$ the number of crossings needed to draw it with no fermion line crossing another. The rule is one line — each
fermion loop and each exchange carries $-1$ — because the anticommutator is one relation, and the two readings of it
are the same sign.

**The symmetry factors.** They are properties of the diagram with its external points marked, and the $1/n!$ of the
expansion supplies them. Expanding $\exp(iS_{\mathrm{int}})$ gives a term $(i^{n}/n!)(S_{\mathrm{int}})^{n}$, and the
$n!$ orders of the $n$ identical vertices cancel against the $n!$ ways of assigning them, leaving the number of
distinct Wick pairings. [The Wick Theorem](the-wick-theorem-in-biquaternionic-form.html) proves the theorem;
[The Feynman Rules and the Diagram Expansion](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html)
turns it into the rules, and [The Exponential and Its Three Pairings](the-exponential-and-its-three-pairings.html)
counts the first case.

## The Two Propagators

The photon propagator is the inverse of the quadratic Maxwell operator,

$$
D_{\imath\jmath}(k)=\frac{-i}{k^{2}+i\epsilon}\left(\delta_{\imath\jmath}-(1-\xi)\frac{k_{\imath} k_{\jmath}}{k^{2}}\right),
$$

with $\xi$ the gauge parameter and $\delta_{\imath\jmath}$ the unit metric. The fermion propagator is the inverse of the free
Dirac operator,

$$
S(p)=\frac{i}{i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m+i\epsilon}.
$$

**The two are the same statement.** Each is a solution of $K(k)D(k)=-i$, with $K$ the quadratic operator: for the
photon, the gauge-fixed $k^{2}\delta_{\imath\jmath}-(1-1/\xi)k_{\imath} k_{\jmath}$, and for the fermion, $i\sum_{\imath}p_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}-m$. The
poles are the masses, $k^{2}=0$ and $p^{2}=m^{2}$, and the residues are the fields' normalisations. A rung that only
states inverses is a rung with no dynamics in it.

**The gauge parameter.** $\xi$ is a choice of representative and not a parameter of the theory. Physical amplitudes
are independent of it when the external photons are transverse and the current is conserved, which is the Ward
identity read at the propagator. The dependence is confined to the term proportional to $k_{\imath} k_{\jmath}$, and a conserved
current annihilates it. [The Two Propagators](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html)
carries the two inverses and the scalar's.

**Why two and not more.** One vector and one Dirac field give one inverse each. The scalar, when kept, adds a third,
and the three are the only internal lines the category has.

## The Amplitude in a Constant Background

The propagator above is the free fermion's. In a constant background the coupled one is exact, and the exactness is one line, because a constant potential is a pure gradient.

**The kernel.** For a constant $\tilde A_\Phi$ the covariant derivative is removed by a phase, component by component and without an approximation, and the propagator is the free one times that phase:

$$
S_{A}(x_f,x_i)=\exp\Bigl(-2\pi i\,q\,\tilde A_\Phi\cdot(\tilde R_{\Phi,f}-\tilde R_{\Phi,i})\Bigr)\,S_{0}(x_f,x_i),
$$

with $q$ the field's charge and $q=-e$ for the electron.

**What that says, in three readings.** The modulus is unchanged, so a constant potential changes the weight of no history and leaves the probability of propagation at fixed endpoints alone. In momentum space the same statement is a translation, $S_A(p)=S_0(p-q\tilde A_\Phi)$, so the pole structure is **translated and not deformed**: the mass shell is the same hyperboloid at a new origin, the spacing of the poles is untouched, and no gap appears. And the spin transport is untouched, because the phase is central and commutes with everything the spin factor does — the worldline face of the bracket table of *The Dirac Equation in Biquaternionic Polar Variables*. The three consequences are one consequence, read on three objects.

**The one-form, and where the phase comes from.** The background enters the worldline action as one term, $-q\oint\tilde A_\Phi\cdot\mathrm{d}\tilde R_\Phi$, the integral of a one-form along the path, and its behaviour is decided by the cohomology of that one-form. If the potential is exact, $\tilde A_\Phi=-\tilde\nabla_\Phi\Gamma$, the integral is $-\Gamma(x_i)+\Gamma(x_f)$ on **every** path, so the phase factors out of the sum over histories exactly; a constant potential is the special case $\Gamma=-\tilde A_\Phi\cdot\tilde R_\Phi$. If the potential is closed but not exact, the integral is path-dependent only through the winding number, and on $\mathbb{R}^4$ no non-contractible loop exists, so this regime is empty in the corpus's setting. If the field strength is nonzero, two histories with the same endpoints differ by the flux through the loop they enclose,

$$
S_{\mathrm{gco}}[\gamma_1]-S_{\mathrm{gco}}[\gamma_2]=-q\oint_{\gamma_1-\gamma_2}\tilde A_\Phi\cdot\mathrm{d}\tilde R_\Phi=-q\int_{\Sigma}\tilde F ,
$$

so the one-form is invisible to a single history and visible only between two. **The flux is the only channel by which the potential reaches a relative weight**, and that is the sum-over-histories statement of the force of §*The Coupled Limit* of *The Dirac Equation in the Non-Quantum Limit*.

**Composition, and why the coupling does not obstruct it.** A line integral over a concatenated path is the sum of its pieces, so the connection term splits at an intermediate point exactly as the free action does and the proper-time composition law survives unchanged. The sharp form: a coupling that is the integral of a one-form composes, and a coupling that depended on the path's curvature would not.

**The semiclassical form.** The stationary phase of the action plus the connection term is the Lorentz path. Differentiating the connection term contributes the field strength contracted with the velocity, so the stationarity condition is the Lorentz equation in the kinetic momentum, derived in *Relativistic Mechanics from the Dirac Wave*, §*The Connection, and the Lorentz Force*; the connection adds a boundary term to the action and a one-form to the momentum, changes the shape of the variational problem not at all, and changes the path only through the field strength. The phase is the classical action with the connection term evaluated on it. For an exact potential the connection contributes a boundary phase and nothing else; for a field strength it contributes the flux between the Lorentz path and the straight line. The Gaussian determinant about the stationary path has **no term linear in the field strength**, and the reason is one line: for constant $\tilde F$ the linear term in the fluctuation is $\tfrac12\varkappa\,h\cdot\tilde F\cdot\dot h$, which is $\tfrac14\varkappa\,\mathrm{d}(h\cdot\tilde F\cdot h)/\mathrm{d}t$ because the field strength is antisymmetric, so it is a boundary term and contributes nothing to the bulk determinant. The amplitude's first response to a weak field is quadratic, and the leading response is even in the field.

**The limit of the statement.** It is exact for a constant potential and for any exact potential, with $\Gamma$ in place of $\tilde A_\Phi\cdot\tilde R_\Phi$. For a potential with nonzero field strength no such factoring exists: the flux reaches the relative weights and the curvature reaches the spin factor, and the sum is a genuinely new object rather than the free one with a phase.

## The S-Matrix

The $S$-matrix is the amputated, on-shell limit of the correlator. The external legs are put on the mass shell by the
LSZ reduction, the propagators of the external lines are divided out, and what remains is the invariant amplitude
$\mathcal M$. The rule is

$$
\mathcal M=\text{the amputated correlator with every external leg on shell},
$$

and the amputation is what makes the amplitude independent of the field normalisation.

**The reduction in four steps.** Take $G_n$ in momentum space, multiply each external leg by the inverse propagator's
denominator $(p_i^{2}-m_i^{2})$, divide by the wavefunction normalisation $Z_i^{1/2}$, and take $p_i^{2}\to m_i^{2}$.
The four steps leave

$$
\mathcal M(p_1,\dots,p_n)=
\prod_{i=1}^{n}\frac{p_i^{2}-m_i^{2}}{Z_i^{1/2}}\;
G_n(p_1,\dots,p_n)\Bigr|_{\text{on shell}} .
$$

At tree order $Z_i=1$, so the amputation is just the division by the external propagators, and at one loop $Z_i$ is the
residue that the self-energy corrected. [The S-Matrix](the-s-matrix-in-biquaternionic-form.html)
and [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html) state the two halves.

**The abelian simplification.** With one vertex the number of diagrams at a given order is small, and the amplitude's
gauge invariance is the Ward identity acting on the external lines. In the non-abelian case the same statement needs
the ghost sector; here it needs nothing beyond the transversality of the external photons.

**The free rung is the identity.** Without a vertex, $S=1$: the amputated correlator's only on-shell value is the
free propagation, and the free $S$-matrix is the identity operator. [The Empty Diagram](the-empty-diagram-the-free-s-matrix-and-why-there-is-no-cross-section.html)
makes the point, and it is the reason the chain's rungs six to eight are empty until the vertex is added.

## The Cross Section

The cross section is

$$
\mathrm d\sigma=\frac{1}{4\sqrt{(p_1\cdot p_2)^{2}-m_1^{2}m_2^{2}}}\;
\overline{|\mathcal M|^{2}}\;\mathrm d\Phi_n ,
$$

with the flux factor, the spin-summed squared amplitude and the $n$-body phase space. The chain ends where the
detector begins: the cross section is the last object that is still a prediction of the theory, and the detector's
response is not.

**The flux.** The denominator is $4F$ with $F=\sqrt{(p_1\cdot p_2)^{2}-m_1^{2}m_2^{2}}$ the invariant flux. For two
massless particles $p_1\cdot p_2=s/2$, so $F=s/2$ and the prefactor is $1/(2s)$: the flux grows with the energy,
which is why a fixed amplitude gives a falling cross section.

**The two-body phase space.** In the centre-of-mass frame the two-body measure is
$\mathrm d\Phi_2=\mathrm d\Omega\,|\mathbf p|/(16\pi^{2}\sqrt{s})$, and for massless particles $|\mathbf p|=\sqrt{s}/2$,
so $\mathrm d\Phi_2=\mathrm d\Omega/(32\pi^{2})$. Multiplying by the flux,
$\mathrm d\sigma/\mathrm d\Omega=\overline{|\mathcal M|^{2}}/(64\pi^{2}s)$: the whole kinematic dependence of a
massless $2\to2$ cross section is in the amplitude and in $1/s$.

**The numbers.** For $e_{+}e_{-}\to\mu_{+}\mu_{-}$ the amplitude of [The QED Feynman Rules](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html)
gives $\overline{|\mathcal M|^{2}}=\hat e^{4}(1+\cos^{2}\theta)$, so

$$
\frac{\mathrm d\sigma}{\mathrm d\Omega}=\frac{(2\pi\alpha_u)^{2}}{4s}\bigl(1+\cos^{2}\theta\bigr),
\qquad
\sigma=\frac{16\pi^3\alpha_u^{2}}{3s}=\frac{2.23\times10^{-4}}{s} .
$$

The integral is elementary: $\int\mathrm d\Omega\,(1+\cos^{2}\theta)=16\pi/3$. At $\sqrt s=3.27\times10^{-19}$ the number is $2.09\times10^{33}$.

**The dimensions.** In the unit-action convention $\mathcal M$ is dimensionless, $s$ has mass dimension two, and the
cross section has dimension minus two — an area. The phase space supplies the remaining factors, and the
bookkeeping is why the flux and the measure are written together rather than separately.

**The spin sums.** The sum over the external polarisations and spins is a trace over the Dirac indices and a sum over
the two photon polarisations. The traces are the reason the fermion loop is a trace, and the reason the tree
amplitudes close in terms of the Mandelstam variables. Each initial-state spin is averaged, so the amplitude is
divided by $2$ per fermion and by $2$ per photon before it is squared. [The Tree Amplitudes of QED](the-tree-amplitudes-of-qed-compton-bhabha-moller-and-pair-annihilation.html)
performs the sums.

## What the Ladder Implies

**Unitarity is the last rung's consistency condition.** The $S$-matrix is unitary, $S^{\dagger}S=1$, and with
$S=1+iT$ the relation is $2\,\mathrm{Im}\,T=T^{\dagger}T$. Its diagonal element is the optical theorem: the total
cross section is the imaginary part of the forward amplitude, with the same flux factor $1/(2s)$ the differential
cross section carries. At tree order both sides vanish — the propagators are real away from their poles — so the
theorem is the first statement in the chain that needs the loop, and it is where rung eight meets the regulator slot.

**The ladder is a bookkeeping of dimensions and of normalisations.** Each rung changes one of the two: the
correlator carries the fields' dimensions, the amputation removes them, the spin average divides by the initial
states, and the phase space restores an area. A chain that skipped a rung would misplace one of the two, which is why
the eight are stated rather than assumed.

## What the Chain Does Not Do

It does not evaluate a loop: every rung above is tree, and the loop is the regulator slot's. It does not renormalise:
the propagators and the vertex are bare, and the counterterms are the regulator's. It does not describe a bound
state: the chain is the scattering chain, and a bound state needs the resummation the category does not perform.

**The loops enter at rung five.** A loop is a correction to a propagator or a vertex, so it is a correction to the
objects the chain has already named. The chain's ordering is what makes the regulator's job statable: renormalise the
objects, not the ladder.

## Checks

1. The rungs. Eight, each a functional of the one above.
2. The sources. Two: $J$ for the photon and $\bar\eta,\eta$ for the fermion.
3. The angle. $\theta=2\pi S$; the source pairing carries the same $2\pi$.
4. The operations. Division removes the vacuum diagrams; the logarithm removes the disconnected ones.
5. The propagators. Two; a third if the scalar is kept.
6. The gauge parameter. $\xi$ cancels from physical amplitudes.
7. The amputation. The external legs on shell; the amplitude normalisation-free.
8. The cross section. Flux times squared amplitude times phase space.
9. The loops. Present only as corrections to the named objects.
10. The parameters. None added by the chain.
11. The free orders. $G_1=0$, $G_2=D$, $G_3=0$, $G_4$ the three pairings.
12. The massless $2\to2$. Flux $1/(2s)$, $\mathrm d\Phi_2=\mathrm d\Omega/(32\pi^{2})$, so $\mathrm d\sigma/\mathrm d\Omega=|\mathcal M|^{2}/(64\pi^{2}s)$.
13. The annihilation rate. $\overline{|\mathcal M|^{2}}=\hat e^{4}(1+\cos^{2}\theta)$ gives $\sigma=16\pi^3\alpha_u^{2}/(3s)=2.23\times10^{-4}/s$.
14. The optical theorem. $2\,\mathrm{Im}\,T=T^{\dagger}T$; empty at tree, filled by the $s$-channel cut at one loop.

## Summary

The chain is vacuum, correlators, generating functional, Wick, propagators, $S$-matrix, amplitude, cross section.
Each rung is a functional of the one above, and each discards what the next does not need.

The abelian sector's chain has two sources, two propagators and one vertex, and its gauge parameter cancels from every
physical amplitude. The $S$-matrix is the on-shell amputated correlator and the cross section is its square times the
flux. The three numerical rungs are one formula: $\mathrm d\sigma/\mathrm d\Omega=|\mathcal M|^{2}/(64\pi^{2}s)$ for a
massless $2\to2$ process, $16\pi^3\alpha_u^{2}/(3s)$ for annihilation.

The loops are corrections to the objects the chain names, and the regulator slot renormalises the objects and not the
ladder. Nothing in the chain adds a parameter, and the only place the chain meets the quantum is the optical
theorem's imaginary part.

## Summary of Notation

| symbol | meaning |
|---|---|
| $G_n$ | the $n$-point correlator |
| $Z[J,\bar\eta,\eta]$ | the generating functional with two sources |
| $W$ | the connected functional, $-i\ln(Z/Z[0])$ |
| $\Gamma$ | the effective action, the Legendre transform of $W$ |
| $D_{\imath\jmath}(k)$ | the photon propagator, gauge parameter $\xi$ |
| $S(p)$ | the Dirac propagator |
| $\mathcal M$ | the invariant amplitude |
| $Z_i$ | the external leg's wavefunction normalisation |
| $F$ | the invariant flux, $\sqrt{(p_1\cdot p_2)^{2}-m_1^{2}m_2^{2}}$ |
| $\mathrm d\Phi_n$ | the $n$-body phase space |

## Further Reading

- [The Chain After the Action](the-chain-after-the-action-from-the-integral-to-the-cross-section.html). The general chain this article instantiates.
- [The Generating Functional of Electrodynamics](the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html). The abelian generating functional, expanded.
- [The Two Propagators](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html). The two inverses in full.
- [The Expectation Value and the Correlation Function](the-expectation-value-and-the-correlation-function-from-the-vacuum-expectation-to-g-n.html). The correlator as a vacuum expectation.
- [The Wick Theorem](the-wick-theorem-in-biquaternionic-form.html). The pairing theorem.
- [The Feynman Rules and the Diagram Expansion](the-feynman-rules-and-the-diagram-expansion-from-the-gaussian-to-the-amputated-amplitude.html). The rules the chain produces.
- [The S-Matrix](the-s-matrix-in-biquaternionic-form.html). The on-shell limit.
- [The LSZ Reduction Formula](the-lsz-reduction-formula-in-biquaternionic-form.html). The amputation.
- [The QED Feynman Rules](the-qed-feynman-rules-two-propagators-the-vertex-and-the-tree-amplitudes.html). The rules in the abelian case.
- [The Regulator and the Subtraction](the-regulator-and-the-subtraction-of-electrodynamics-z-three-the-ward-identity-and-the-beta-function.html). Where the loops enter.
