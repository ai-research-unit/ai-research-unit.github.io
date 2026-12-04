# __The Promotion of the Degenerate-Scalar Case: Sixteen Massive Scalars and the Fock Space__

----> <a
href="../articles_physics_simplified/the-promotion-of-the-degenerate-scalar-case_simplified.html">Simplified
version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** What does canonical quantisation give when the scalar has sixteen equal masses and the gauge
sector is the parent's?

**The answer.** The parent's promotion, with one simplification and one absence. The promotion — bracket to
commutator, field to operator, gauge-fixed path integral, Fock space — is the parent's in the gauge sector,
because $g_{4}\neq0$ and no representation moved. The simplification is that the sixteen scalars are one
species for the purpose of the free Fock space: one state per momentum per component, one mass, one vacuum. The
absence is the absence of an infrared problem: every scalar is massive, so no zero mode has to be regularised
and no vacuum has to be chosen.

**Why the promotion is not a formality here.** In the two massless leaves the promotion carries a genuine
obstruction: a massless scalar has a zero mode, the free Gaussian is not defined without a regulator, and the
Fock space needs a choice of vacuum that the action does not supply. Here the obstruction is gone, and the
promotion is a construction rather than a choice. That difference is the reason the case's loop expansion starts
at a well-defined Gaussian, and it is what makes *The Chain* and *The Effective Theory* possible without an
infrared caveat.

**The scope and the position.** Above $M_{\mathrm{VR}}$. Eighth article of *Biquaternion Universe Primordial
Model Degenerate-Scalar*, and a connector: it cites the parent's promotion and the free-field quantisation
article, and it states what the equal-mass spectrum changes. The physical spectrum, including any one-loop
splitting, is *The Effective Theory*'s.

## The Promotion in the Gauge Sector

**The bracket to the commutator.** The Dirac bracket of the connection's canonical variables becomes the
commutator of the operators, with the ghosts' bracket becoming the anticommutator. The construction is the
parent's and does not read a scalar mass: it reads the gauge structure, which is untouched.

**The ghosts.** The Faddeev–Popov determinant of the $\mathrm{SU}(4)$ gauge fixing carries fifteen ghosts. The
number is the number of generators, and the case changes no generator. A reader who expects the ghost count to
fall with the row count should note that ghosts come from the gauge orbit, not from the potential.

**The measure.** The gauge-fixed measure is the parent's product of the connection, fermion, scalar, ghost and
auxiliary measures. The scalar measure is the flat measure on sixteen real components, and it is the measure
the accidental $\mathrm{O}(16)$ respects — which is a fact about the measure and not a symmetry of the
integrand.

**BRST.** The nilpotent charge, the quartet structure and the physical-state condition are the parent's. The
case adds no new field and removes none, so the cohomology is the parent's. The accidental $\mathrm{O}(16)$ has
no BRST partner, because it is not gauged and no ghost is associated with it.

## The Scalar's Fock Space

**One species, sixteen components.** The free Hamiltonian is

$$
H_{0}=\int\frac{d^{3}k}{(2\pi)^{3}}\,\omega_{k}\sum_{a=1}^{16}N_{a}(\mathbf k),
\qquad
\omega_{k}=\sqrt{\mathbf k^{2}+\mu_{\Xi}},
$$

so every component contributes the same energy per quantum. The sixteen components are distinguishable by their
index and indistinguishable by their mass.

**The states.** One particle state per momentum per component, so sixteen one-particle states at each momentum;
the multiparticle states are the symmetric Fock space of sixteen real species. No statistics choice is made
here: the scalar is a boson, and the sixteen are sixteen bosonic species with equal mass.

**The vacuum.** The vacuum is the state annihilated by all sixteen annihilation operators, and it is unique in
the free theory. There is no choice of vacuum because there is no zero mode: the field has a unique
configuration of minimum energy, $\Xi=0$, and the Fock vacuum is the perturbation about it.

**The propagator.** One scalar propagator,
$i/(k^{2}+\mu_{\Xi}+i\epsilon)$, repeated sixteen times. There is no trace propagator distinct from the fifteen,
and this is the promotion-level statement of the density article's equality.

**What the sixteen do not do.** They do not mix under the free Hamiltonian, and they do not form a single
irreducible multiplet of the local group: the local group acts as $\mathbf{15}\oplus\mathbf{1}$, and the free
Hamiltonian is blind to that split. The Fock space therefore has a $\mathrm{U}(4)$ grading that the free
spectrum does not see, which is the promotion-level statement of the split symmetry.

## The Absence of an Infrared Problem

**No zero mode.** A massless scalar's propagator is singular at $k^{2}=0$, and the free Gaussian integral over
the zero-momentum mode diverges. Here $\mu_{\Xi}>0$, so the propagator has no pole at zero momentum and the
Gaussian is a convergent product of massive determinants.

**No choice of vacuum.** A massless scalar with a flat direction has a family of vacua and the Fock space must
choose one. Here the vacuum is $\Xi=0$, selected by $\mu_{\Xi}>0$ and the cone, and the Fock construction is
unique.

**No infrared regulator in the functional.** The generating functional of *The Chain* is defined without an
infrared cutoff, and that is a direct consequence of this article's spectrum. In the massless leaves the same
functional needs a regulator and an explicit subtraction of the zero mode; the case does not.

**What remains.** Ultraviolet divergences remain, and they are the parent's: the fifteen connection and ghost
determinants and the scalar determinant. The promotion does not remove them; *The Regulator* handles them.

## The Sixteen-Fold Multiplet and the Fock Space

**The one-particle space.** The free theory's one-particle space is $\mathbb C^{16}\otimes L^{2}(\mathbb
R^{3})$,
with the mass $\mu_{\Xi}$ on every factor. The free Hamiltonian is $\mu_{\Xi}$ times the identity on the
internal
factor plus the kinetic term, so $\mathrm{O}(16)$ commutes with it and the multiplet is exact at the free level.

**The Fock space.** The bosonic Fock space is the symmetric algebra on that one-particle space, and the
partition function at one momentum is $(1-e^{-\omega/T})^{-16}$: the sixteenfold degeneracy enters as a power
and
not as a sum of sixteen distinct exponentials with sixteen energies. That is the promotion's version of the
degeneracy: one oscillator, sixteen labels.

**What the multiplet structure does to a state.** A state obtained by acting once on the vacuum with a creation
operator in an arbitrary internal direction is normalised and has the same energy as any other. So the
one-particle states form a sixteen-dimensional irreducible representation of the free $\mathrm{O}(16)$, and a
basis is a choice of the observer's until an interaction or a loop supplies one.

**What the multiplet structure does not do.** It does not extend to the interacting theory: the quartics and the
gauge couplings are $\mathrm{U}(4)$-invariant and not $\mathrm{O}(16)$-invariant, so the interacting vacuum
preserves $\mathrm{U}(4)$ only. The Fock space's free multiplet is a property of the quadratic part, exactly as
the density article says.

## No Zero Mode, and the Would-Be Collective Coordinate

**The free measure.** The Gaussian measure has covariance $(-\Box+\mu_{\Xi})^{-1}\delta_{ab}$ on the sixteen
components, so the determinant is $[\det(-\Box+\mu_{\Xi})]^{16}$ and its eighth power is the one-loop factor
$[\det(-\Box+\mu_{\Xi})]^{-8}$ of *The Chain*. The operator has no zero eigenvalue, so the measure is a genuine
Gaussian and not a Gaussian times an integral over a modulus.

**What a flat direction would have added.** In the massless leaves the constant mode is not integrable, and the
promotion has to introduce a collective coordinate for the would-be condensate and integrate over it. Here the
constant mode is a harmonic oscillator of frequency $\mu_{\Xi}$, so there is no collective coordinate, no
modulus, no superselection sector and no integration over an amplitude. The sixteen's ground state is unique.

**Why the absence is worth a section.** A reader coming from the massless leaves will look for the collective
coordinate and will not find it. The correct statement is not that the collective coordinate is "frozen" but
that it was never there: a Gaussian of positive curvature has a normalisable ground state, and the "amplitude"
is not a modulus of the theory.

**The one-loop caveat.** The loop gives the trace direction a different curvature, so the would-be collective
coordinate of the trace is an oscillator with a slightly different frequency. It is still not a modulus, and the
difference of frequencies is the split of *The Effective Theory*, not a new degree of freedom.

## What the Article Does Not Do

It does not construct the interacting Hilbert space, which needs the Haag–Kastler or the Wightman machinery and
is the parent's. It does not discuss the renormalisation of the composite operators that create the multiplet,
beyond citing the regulator article. It does not claim that the sixteenfold degeneracy survives the
interactions — it does not, and the article says where it stops. It does not treat the finite-temperature Fock
space, which is the thermodynamics article's.

## The Free Hamiltonian and the Sixteen Labels

**The operator.** The free Hamiltonian is

$$
H_{0}=\sum_{a=1}^{16}\int\frac{\mathrm d^{3}k}{(2\pi)^{3}}\,\omega_{k}\,
\Bigl(a^{\dagger}_{a}(k)a_{a}(k)+\frac12\Bigr),
\qquad
\omega_{k}=\sqrt{\mathbf k^{2}+\mu_{\Xi}^{2}},
$$

with one creation operator per momentum per component. The sixteen sums have the same $\omega_{k}$, so the
Hamiltonian is $\mathbb 1_{16}$ in the internal space times a single oscillator's Hamiltonian.

**The symmetry of the spectrum.** The one-particle states at fixed momentum form a sixteen-dimensional space on
which $\mathrm{O}(16)$ acts, and the Hamiltonian commutes with it because it is proportional to the identity
there. That is the Fock-space version of the tree-level degeneracy, and it is exact for the free theory.

**What the labels are.** The labels are the components of $\Xi$; the trace direction is one of them, and it is
distinguished by the quartics and not by $H_{0}$. So a Fock-space state can be labelled by "the trace mode" or
by "a traceless mode", and the free Hamiltonian cannot tell which label is which — the same statement as the
field equation's, read in the operator language.

**Where the labels acquire meaning.** At one loop the mass matrix's eigenvalues split and $H_{0}$'s successor
has two frequencies; the labels then matter for the spectrum. The promotion itself does not supply the split,
and the article says so rather than letting the reader infer it from the notation.

## Checks

1. The gauge-sector promotion, the ghosts and the BRST charge are the parent's.
2. The free Hamiltonian is $\omega_{k}=\sqrt{\mathbf k^{2}+\mu_{\Xi}}$ on each of sixteen components.
3. One propagator, sixteen times; no distinct trace propagator.
4. The vacuum is unique and is the perturbation about $\Xi=0$.
5. No zero mode, no infrared regulator, no choice of vacuum.
6. The local group acts as $\mathbf{15}\oplus\mathbf{1}$ on the sixteen, and the free Hamiltonian does not see
   the split.

## Summary

The promotion is the parent's in the gauge sector and simpler in the scalar sector. The bracket-to-commutator
step, the fifteen ghosts, the BRST charge and the measure are unchanged, because no gauge structure moved. The
scalar's Fock space is sixteen bosonic species with one mass $\mu_{\Xi}$ and one propagator, and the vacuum is
unique. The two obstructions that the massless leaves carry — the zero mode and the choice of vacuum — are
absent, so the free Gaussian exists without an infrared regulator. The local group's
$\mathbf{15}\oplus\mathbf{1}$
grading is present in the state labels and invisible to the free spectrum, and the one-loop question is whether
the interactions restore it as a mass difference.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\omega_{k}$ | $\sqrt{\mathbf k^{2}+\mu_{\Xi}}$, the common dispersion |
| $N_{a}(\mathbf k)$ | the occupation number of component $a$ |
| $\mathbf{15}\oplus\mathbf{1}$ | the local group's action on the sixteen, invisible to $H_{0}$ |
| Faddeev–Popov determinant | the determinant of the gauge fixing, fifteen ghosts |

## Further Reading

- [The Feynman Rules of the Primordial Model](the-feynman-rules-of-the-primordial-model-the-vertices-of-the-fifteen-and-the-sixteen.html). The vertices the promotion produces.
- [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html). The nilpotent charge.
- [The Promotion of the Free Fields](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html). The parent's four quantisations.
- [The Chain of the Degenerate-Scalar Case](the-chain-of-the-degenerate-scalar-case.html). The Gaussian this promotion makes possible.
