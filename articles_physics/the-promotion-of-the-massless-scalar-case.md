# __The Promotion of the Massless-Scalar Case: Sixteen Massless Scalars, Sixteen Zero Modes and the Fock Space That Is Not Yet Physical__

----> <a href="../articles_physics_simplified/the-promotion-of-the-massless-scalar-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The promotion assigns a Hilbert space to the linearised theory. What is that space when all
sixteen scalars are massless, and in what sense is it the physical one?

**The answer.**

$$
\boxed{\;\omega_{\mathbf k}=\lvert\mathbf k\rvert\ \text{for all sixteen};\ \text{the constant mode is not an oscillator but a collective coordinate on } \mathbb R_{+}\times S^{15};\ \text{the free Fock space has no mass gap and is therefore not the physical one.}\;}
$$

**The three statements.** First, the promotion's map is the parent's and is unchanged in the gauge and fermion
sectors; what changes is that all sixteen scalar oscillators have frequency $\lvert\mathbf k\rvert$, so the
scalar sector has no gap at all. Second, the constant mode cannot be promoted as an oscillator: at
$\mathbf k=0$ its frequency is zero, its "ground state" is infinitely degenerate, and the correct treatment is as
a collective coordinate — an amplitude $\phi\ge0$ and a direction $\mathsf U_{\mathrm{dir}}\in S^{15}$, the moduli space being
$\mathbb R_{+}\times S^{15}$. Third, because there is no gap, the Fock space built over $\Xi=0$ is not the
physical Hilbert space: the physical one is built about the one-loop minimum, where the sixteen have masses
$h_{i}\phi_{*}^{2}$. The promotion at the symmetric point is *formal*, and the article says so in the box.

**What is sharper here than in the sibling case.** The massless-traceless case had one massive direction, so its
Fock space had a gap, however small, and its zero-mode discussion could lean on the trace's mass. This case has no
gap anywhere: the free Hamiltonian's spectrum is continuous down to zero in every scalar direction, and the
infrared problem is not a feature of one mode but of the whole sixteen-dimensional sector.

**The scope.** Above $M_{\mathrm{VR}}$, at $\mu_{\Xi}=\mu_{s}=0$, canonical quantisation of the free theory, with
the interacting statement only where it is needed to say what the free promotion is *not*.

**Position.** The promotion article of *Biquaternion Universe Primordial Model Massless-Scalar*, a connector. It
does not re-derive the Faddeev–Popov procedure or the canonical commutators; it states the oscillator inventory,
the collective coordinate, and the sense in which the result is formal.

## The Parent's Map, Unchanged

**The bracket to the commutator.** $\{f,g\}\to\frac{1}{i\frac{1}{2\pi}}[f,g]$, applied to the sixteen real components
$s_{a}$ and their conjugates $\pi_{a}$:

$$
[s_{a}(\mathbf x,t),\pi_{b}(\mathbf y,t)]=i\frac{1}{2\pi}\,\delta_{ab}\,\delta^{3}(\mathbf x-\mathbf y).
$$

**The field to the operator.** Every carrier becomes an operator-valued distribution: the sixteen scalars, the
fifteen connections, the eight Weyl fields. The gauge sector's promotion is the parent's, including the
Faddeev–Popov procedure, the fifteen ghosts and the BRST complex; $g_{4}\neq0$, so all of it is present.

**The ghosts.** Fifteen, the parent's, and untouched. A reader who expects the deletion of two scalar masses to
change the ghost count has confused a mass coefficient with a field content: the ghosts count connections, and the
connections are fifteen whether the scalars are massive or not.

**What the deletion does reach.** Only the free Hamiltonian's scalar part:
$H_{0}=\tfrac12\int\bigl(\pi_{a}^{2}+(\nabla s_{a})^{2}\bigr)$, with no $\mu_{\Xi}^{2}s_{a}^{2}$ and no $\mu_{s}^{2}(\sum s_{a})^{2}$ term. That is a
change of *frequencies*, not of fields or of commutators.

## The Sixteen-Fold Degeneracy

**The oscillators.** Sixteen scalars, each bosonic, each with $\omega_{\mathbf k}=\lvert\mathbf k\rvert$; fifteen
connections with two polarisations each, also $\lvert\mathbf k\rvert$; eight Weyl fields with two helicities each,
fermionic, $\lvert\mathbf k\rvert$.

| sector | oscillators | frequency | statistics |
| --- | --- | --- | --- |
| sixteen scalars | $16$ | $\lvert\mathbf k\rvert$ | Bose |
| fifteen connections | $15\times2$ | $\lvert\mathbf k\rvert$ | Bose |
| eight Weyl fields | $8\times2$ | $\lvert\mathbf k\rvert$ | Fermi |

**The count.** Bosonic helicities: $16+30=46$. Fermionic: $16$. The numbers are the parent's $46$ and $16$; the
deletion removes a mass and not a field, so no count moves. That is the promotion article's version of the origin
article's "a row is a term, not a field".

**What does move is the degeneracy.** In the parent the scalar block was fifteen degenerate plus one at
$\sqrt{\mathbf k^{2}+4\mu_{s}}$; here all sixteen are degenerate. The partition function is

$$
\ln Z_{\text{free}}^{\text{scalar}}=16\sum_{\mathbf k}\ln\bigl(1-e^{-\beta\lvert\mathbf k\rvert}\bigr)^{-1},
$$

against the parent's $15\sum_{\mathbf k}\ln(1-e^{-\beta\lvert\mathbf k\rvert})^{-1}+\sum_{\mathbf k}\ln(1-e^{-\beta\sqrt{\mathbf k^{2}+4\mu_{s}}})^{-1}$. The sixteen scalars enter with the
same Bose factor as the transverse connections, and there is no Boltzmann-suppressed trace term. The parent's
low-temperature free energy is dominated by the massless $15+30$; this case's by the massless $16+30$. **The difference is one species at low temperature and much more at
high temperature**, and it is the whole content of "the trace is not a spectator".

**The anomaly balance.** The count $46$ against $16$ is the parent's and is unchanged, so the case inherits the
parent's cancellation of the gauge anomaly. A reader checking the promotion's consistency should verify exactly
this: no field was removed, so no anomaly coefficient moved.

## The Zero Mode and the Collective Coordinate

**Why the constant mode is not an oscillator.** At $\mathbf k=0$ the frequency is exactly zero, so the oscillator
is a free particle, not a harmonic one: its "ground state" is a plane wave of infinite norm, and its energy is
zero for every amplitude. The promotion must therefore separate it.

**The collective coordinate.** Write $\Xi=\phi\mathsf U_{\mathrm{dir}}$ with $\phi=\sqrt{\operatorname{tr}\Xi^{2}}\ge0$ and
$\mathsf U_{\mathrm{dir}}\in S^{15}$. Then the constant mode is a point of

$$
\mathcal M=\mathbb R_{+}\times S^{15},
$$

with $\phi$ the amplitude and $\mathsf U_{\mathrm{dir}}$ the direction. The measure on $\mathcal M$ is $\phi^{15}d\phi\,d\Omega_{15}$
— the flat measure on $\mathbb R^{16}$ written in polar coordinates — and the $\phi^{15}$ is not optional: it is
what makes the constant-mode integral the sixteen-dimensional one.

**The sixteen zero modes are the tangent space of $\mathcal M$.** A constant shift of the sixteen components moves
the point on $\mathcal M$; the sixteen zero modes of the quadratic operator are exactly those sixteen motions. So
"sixteen zero modes" and "the constant mode is a collective coordinate" are one statement, and $\mathcal M$ is its
geometric form.

**Why this is the whole vacuum problem.** With the constant mode separated, the vacuum is a point of $\mathcal M$
times the Fock vacuum of the fluctuations. The Fock vacuum is unique once the point is fixed. So the case's entire
vacuum problem is the choice of a point on $\mathcal M$ — the flat-manifold problem of the solutions article,
stated in the promotion's language. The parent did not have this division so cleanly, because its classical
potential already selected an amplitude.

**The tree-level moduli space.** At tree level the potential vanishes on all of $\mathcal M$ (up to the bounded
cone), so the classical vacuum manifold is all of $\mathcal M$, which retracts onto $S^{15}$. That is the sharpest
statement the promotion can make about the symmetric phase: the classical vacuum is a fifteen-sphere of
directions times an arbitrary amplitude, not a single point.

## The Ultraviolet and the Infrared

**The ultraviolet.** The sixteen scalars have the parent's propagator $i/k^{2}$ and the parent's measure; the
divergences are the parent's, and the only difference is the absence of the mass counterterm (the regulator
article's subject). The promotion does not see the ultraviolet's scheme.

**The infrared, stated as a property of the Fock space.** With no gap, the free two-point function is
$\langle s_{a}(x)s_{b}(0)\rangle=\delta_{ab}/(4\pi^{2}x^{2})$ and does not fall off exponentially. The
consequences for the promotion are three, and they are not technicalities:

- **The free vacuum is not normalisable in infinite volume.** The constant mode's wave function spreads over all of
  $\mathcal M$, and the $\phi^{15}$ measure diverges at large $\phi$. Any state that is sharp in $\phi$ costs
  infinite energy relative to the free vacuum.
- **The interacting vacuum is not in the free Fock space.** A massless scalar's infrared fluctuations destroy the
  overlap between the free and interacting vacua, so the free Fock space built at $\Xi=0$ is not the representation
  space of the interacting algebra. This is the precise sense in which the promotion is *formal*.
- **The physical Fock space is built about the minimum.** Once the one-loop potential gives the sixteen masses
  $h_{i}\phi_{*}^{2}$ and the vacuum sits at $\phi_{*}\mathsf U_{\mathrm{dir},*}$, the fluctuations have a gap, the vacuum is
  normalisable, and the Fock space is the ordinary massive one. The promotion at $\Xi=0$ is the formal step that
  the physical spectrum replaces.

**What the deletion does to the infrared.** It makes it worse, and uniformly so. In the sibling the trace's
$4\mu_{s}$ cut off the constant mode's divergence in one direction; here all sixteen are flat and the divergence
is sixteen-fold.

## The Oscillator Count and What It Does Not Say

**The count is a check on the field content, not on the physics.** $46$ bosonic and $16$ fermionic helicities are
the parent's, and they would be the same if the scalars were massive. So the count cannot distinguish this case
from its parent; only the frequencies can.

**What distinguishes them, in one line.** The parent's scalar partition function is
$\prod_{\mathbf k}(1-e^{-\beta\lvert\mathbf k\rvert})^{-15}(1-e^{-\beta\sqrt{\mathbf k^{2}+4\mu_{s}}})^{-1}$;
this case's is $\prod_{\mathbf k}(1-e^{-\beta\lvert\mathbf k\rvert})^{-16}$. One substitution, and a completely
different low-temperature behaviour — which is the thermodynamics article's subject.

**The zero mode's contribution, counted correctly.** A naive oscillator count would give the constant mode a
factor $(1-e^{0})^{-1}=\infty$; the collective-coordinate treatment replaces it with the finite-volume integral
$\int_{\mathcal M}\phi^{15}d\phi\,d\Omega_{15}$, which is still divergent at large $\phi$ at tree level and is
cut by the quartic. The article states both and says which is the correct one.

## What the Article Does Not Do

It does not re-derive the Faddeev–Popov procedure, the canonical commutators or the BRST complex, which are the
parent's. It does not construct the interacting Hilbert space; it states that the free one is not it and names the
reason. It does not compute the effective potential or the spectrum, which are the effective-theory article's. It
does not resolve the collective-coordinate measure's normalisation beyond the flat measure, and it does not claim
that the tree-level moduli space survives the loop.

## Checks

1. Sixteen scalars at $\omega_{\mathbf k}=\lvert\mathbf k\rvert$; no sector has a gap.
2. Bosonic $16+30=46$, fermionic $16$, both the parent's; no count moves.
3. The constant mode is a collective coordinate on $\mathbb R_{+}\times S^{15}$ with measure
   $\phi^{15}d\phi\,d\Omega_{15}$.
4. The sixteen zero modes are the tangent space of $\mathcal M$.
5. The tree-level vacuum manifold is all of $\mathcal M$, retracting onto $S^{15}$.
6. The free two-point function is $1/(4\pi^{2}x^{2})$, with no exponential falloff.
7. The free Fock space is not the physical one; the physical one is built about $\phi_{*}$ with masses
   $h_{i}\phi_{*}^{2}$.
8. The gauge anomaly balance is the parent's, because no field was removed.

## Five-Sentence Summary

1. The promotion's map, the ghosts and the commutators are the parent's, and only the scalar frequencies change.
2. All sixteen scalars have $\omega_{\mathbf k}=\lvert\mathbf k\rvert$, so there is no gap in any scalar direction
   and the trace is not a massive spectator.
3. The constant mode is a collective coordinate on $\mathbb R_{+}\times S^{15}$ with measure
   $\phi^{15}d\phi\,d\Omega_{15}$, and its sixteen motions are exactly the sixteen zero modes.
4. Bosonic $46$ and fermionic $16$ are unchanged, so the anomaly balance and the field content are the parent's.
5. With no gap the free Fock space at $\Xi=0$ is not the physical one; the physical space is built about the
   one-loop minimum.

## One-Sentence Version

Sixteen massless scalars, a constant mode that is a collective coordinate on $\mathbb R_{+}\times S^{15}$ rather
than an oscillator, and a free Fock space with no gap — formal, and replaced by the massive one at the minimum.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $s_{a}$ | the sixteen real components, $\operatorname{tr}\Xi^{2}=\sum s_{a}^{2}$ |
| $\phi$, $\mathsf U_{\mathrm{dir}}$ | amplitude $\sqrt{\operatorname{tr}\Xi^{2}}$ and direction on $S^{15}$ |
| $\mathcal M$ | the moduli space of the constant mode, $\mathbb R_{+}\times S^{15}$ |
| $h_{i}$ | Hessian eigenvalues at $\phi=1$ |

## Further Reading

- [The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The parent's map.
- [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html). The ghost complex, inherited.
- [The Solutions of the Massless-Scalar Case](the-solutions-of-the-massless-scalar-case.html). The flat manifold in the classical language.
- [The Effective Theory of the Massless-Scalar Case](the-effective-theory-of-the-massless-scalar-case.html). The masses that make the Fock space physical.
- [Biquaternion Universe Primordial Model Massless-Scalar](../physics.html). The category.
