# __The Fock Space of Electrodynamics: Two Statistics and Two Transverse Polarisations__

----> <a href="../articles_physics_simplified/the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The promotion replaces the field by an operator and the state space by a Fock space. What is that
space for electrodynamics, exactly — how many one-particle states does it contain, and how does an indefinite
covariant construction end up with a positive-definite physical subspace?

**The claim.** The photon's covariant space is indefinite, and the Gupta–Bleuler condition leaves a positive-definite
quotient with two transverse polarisations. The fermion's space is the antisymmetric wedge of its modes, with two spin
states per species and the antiparticle's modes in the same algebra. The category's space is the tensor product, and
it has one vacuum.

$$
\boxed{\;
\mathcal H_{\mathrm{phys}}=\frac{\ker\bigl(a_0(\vec k)-a_3(\vec k)\bigr)}{\text{the zero-norm states}},
\qquad
\dim\mathcal H^{(1)}_{\mathrm{photon}}=2,
\qquad
\dim\mathcal H^{(1)}_{\mathrm{fermion}}=2\times4=8\ \text{real}.
\;}
$$

**Why the photon needs a quotient and the fermion does not.** The photon's four modes come from a vector field whose
fourth component has the wrong-sign kinetic term: the covariant construction is indefinite by necessity, and the
physical space must be cut out of it. The fermion's modes come from a first-order equation whose anticommutator is
positive by construction, so no quotient is needed.

**What it does not do.** It does not construct the interacting space; for a theory with one vertex the space is the
same, and the interaction changes the Hamiltonian, not the arena. It does not discuss the Dirac sea beyond saying why
it is unnecessary, and it does not fix the normalisation of the states — that is the anticommutator's.

## The Photon's Space

**The modes.** The free field is expanded in plane waves with four polarisation vectors $\epsilon^{(\lambda)}_\mu$,
$\lambda=0,1,2,3$. The equal-time commutator $[A_\mu(\vec x),\Pi_\nu(\vec y)]=i\delta_{\mu\nu}\delta^{3}(\vec x-\vec y)$
gives

$$
[a_\lambda(\vec k),a^{\dagger}_{\lambda'}(\vec k')]=\varepsilon_{\lambda}\delta_{\lambda\lambda'}\,
(2\pi)^{3}2\omega_k\,\delta^{3}(\vec k-\vec k'),
\qquad
\varepsilon_{\mathrm{sgn}}=(+1,-1,-1,-1),
$$

or, in the corpus's weight notation, the spatial modes are positive and the timelike mode is negative.

**The indefinite metric.** The one-particle states $\lvert\vec k,\lambda\rangle=a^{\dagger}_\lambda\lvert0\rangle$ have
norms $\varepsilon_\lambda$: the two transverse and the longitudinal are positive, the timelike is negative. The
inner product is therefore indefinite, and the space is a Krein space and not a Hilbert space. That is not an error of
the construction; it is the price of manifest covariance, and the quotient is what restores positivity.

**The Gupta–Bleuler condition.** The physical states are those annihilated by the combination

$$
\bigl(a_0(\vec k)-a_3(\vec k)\bigr)\lvert\Psi\rangle=0
\quad\text{for every }\vec k,
$$

together with its conjugate. The condition is not $\langle\Psi|\ldots|\Psi\rangle=0$; it is an operator equation, which
is what makes it a condition on the space rather than on a state.

**What the condition does.** It pairs the timelike and longitudinal modes so that their contributions to every matrix
element cancel. The pair's norm is zero, not negative: for the combination
$\lvert\chi\rangle=a^{\dagger}_0+a^{\dagger}_3$ the norm is $(-1)+(+1)=0$. The zero-norm states are quotiented out, and
on the quotient the inner product is the transverse one and is positive definite.

**Why two.** Four modes, one condition and its conjugate — two conditions — remove the timelike and longitudinal pair,
leaving two. The count is the constraint count of the Hamiltonian slot, reached by a different route: there, two
first-class constraints; here, one condition on the space. The agreement is not a coincidence, and it is the reason
the promotion is consistent with the constraint analysis.

**The no-ghost theorem.** The quotient has no negative-norm state, and the argument is the pairing: every state
outside the transverse subspace is either removed by the condition or has zero norm. The theorem is the abelian case's,
and it is what makes the covariant quantisation of the photon consistent rather than merely convenient.

**The helicity count.** The two survivors are the two circular polarisations, $\lambda=\pm1$. The helicity-zero state
is not a physical state of the massless photon: it is the longitudinal mode, and it is removed with the timelike one.
A massive vector would keep three, and the difference is the mass's.

## The Fermion's Space

**The modes.** The Dirac field is expanded in $u$ and $v$ spinors with the anticommutators

$$
\{b_s(\vec k),b^{\dagger}_{s'}(\vec k')\}=\{d_s(\vec k),d^{\dagger}_{s'}(\vec k')\}
=(2\pi)^{3}2\omega_k\,\delta_{ss'}\delta^{3}(\vec k-\vec k'),
$$

and every other anticommutator zero. The space is the antisymmetric wedge of the one-particle spaces: two particles
cannot occupy the same mode.

**Why the wedge.** The anticommutator is the quantisation of the classical Grassmann field, and the wedge is the
representation of the anticommutator on a positive-definite space. The two statements are one: the Fermi–Dirac
statistics is the wedge, and the wedge is what makes the energy bounded below.

**The count.** Each species has two spin states for the particle and two for the antiparticle, so four real
polarisations — eight real components of the Dirac field, halved by the first-order equation. For nine species the
one-particle space is $9\times4=36$ complex states in the particle sector and the same in the antiparticle sector.

**Why no Dirac sea.** The vacuum is annihilated by every $b$ and every $d$. The positron is a $d^{\dagger}$
excitation, not a hole in an infinite negative-energy sea. The hole construction and the anticommutator agree on every
observable, and the anticommutator is the one the corpus uses because it needs no infinite background charge.

**The fermion's sign.** A closed fermion loop carries $-1$, and the sign is the wedge's: exchanging two identical
fermions' lines in a diagram is one transposition, and a transposition multiplies the amplitude by $-1$. The
vacuum-polarisation article's sign product, $(-1)(-4)=+4$, begins here.

## The Tensor Product

**The space.** $\mathcal H=\mathcal H_{\mathrm{photon}}\otimes\mathcal H_{\mathrm{fermion}}$, and the interaction
couples the two factors without changing either.

**The vacuum.** One state, annihilated by all annihilators, normalised to one. The product's vacuum is the product of
the factors' vacua, and the vacuum energy is the sum of the two — zero after normal ordering.

**The one-particle states.** Two photon helicities and $4N_f$ fermion states. The category's one-particle content is
the statement of what the theory can produce asymptotically, and it is the input to the LSZ reduction.

**The statistics.** Bosons commute across the tensor product, fermions anticommute. The rule is the wedge's, applied
per factor, and it is why a photon line can cross a fermion line without a sign and two fermion lines cannot.

## What the Space Does Not Contain

**No ghosts as states.** The Faddeev–Popov ghost of the abelian theory decouples: its equation is free, its
correlators are trivial, and it never appears as an external state. A non-abelian theory would have ghosts in the
loops and not in the space.

**No longitudinal photons.** Removed by the quotient. A reader who keeps them finds unitarity violations in every
process with an external photon.

**No negative-norm fermions.** The wedge is positive definite. The indefinite metric is the vector's alone.

**No bound states.** The space is asymptotic; a bound state is a pole in a correlator, not a state in the free
construction. The category's bound states, if any, are the effective theory's.

## The Count in Three Places

The number two is reached three ways in the corpus, and the three are worth setting side by side because they are
often confused.

| route | what is counted | the subtraction | the answer |
|---|---|---|---|
| canonical | four components of $A_{\imath}$, two first-class constraints | $4-2$ | two modes |
| covariant space | four modes, one condition and its conjugate | $4-2$ | two transverse states |
| mode expansion | two helicities of a massless vector | none | two states |

The canonical and the space routes subtract the same pair — the temporal and longitudinal directions — and the third
is the answer rather than the computation. What the table establishes is that the promotion's space is not a
different theory from the constraint analysis's: the same two directions are removed, once as gauge directions and
once as zero-norm combinations.

**Why the temporal and longitudinal pair, and not another pair.** Because the gauge transformation shifts $A_{\imath}$
by $\partial_{\imath}\Lambda$, and the two modes it can remove are the ones along $k_{\imath}$: the longitudinal one and
the temporal one. The transverse modes are orthogonal to $k_{\imath}$ and are untouched. The pairing is therefore forced
by the gauge symmetry's direction and not chosen for convenience.

## A Worked State

Take two photons with momenta $\vec k$ and $\vec k'$ and polarisations $\lambda,\lambda'$, and form the
normalised state

$$
\lvert\vec k\lambda;\vec k'\lambda'\rangle
=a^{\dagger}_\lambda(\vec k)a^{\dagger}_{\lambda'}(\vec k')\lvert0\rangle .
$$

Its norm follows from the commutator and the vacuum's normalisation:

$$
\langle\vec k\lambda;\vec k'\lambda'\lvert\vec k\lambda;\vec k'\lambda'\rangle
=\varepsilon_\lambda\varepsilon_{\lambda'}\,
\bigl[(2\pi)^{3}2\omega_k\delta^{3}(0)\bigr]^{2}
\bigl(1+\delta_{\lambda\lambda'}\delta^{3}(\vec k-\vec k')\bigr),
$$

where the second term is the exchange of two identical bosons and the first is the disconnected product. The
$\delta^{3}(0)$ is the infinite volume, and it is divided out in every cross section; what remains is the statement
that the norm's sign is $\varepsilon_\lambda\varepsilon_{\lambda'}$.

**The transverse state.** For $\lambda,\lambda'=\pm1$ the sign is positive, and the state is physical. This is the
state whose norm the cross section's flux factor uses.

**The pair with a timelike photon.** If one of the two is $\lambda=0$, the norm is negative. The state is not
physical, and the Gupta–Bleuler condition removes it: neither factor's timelike part survives the condition when the
other is transverse, because the condition acts mode by mode.

**The longitudinal-plus-timelike combination.** Two such states can have positive, negative or zero norm depending on
the combination, and the quotient's statement is that only the zero-norm combinations survive the condition. A reader
who wants to see the cancellation explicitly can take $\lvert\chi\rangle=(a^{\dagger}_0+a^{\dagger}_3)\lvert0\rangle$
and compute $\langle\chi\vert\chi\rangle=(-1)+(+1)=0$; the positivity of the quotient is the statement that no
negative-norm combination survives the same computation.

## The Vacuum's Energy

The free Hamiltonian is

$$
H=\sum_{\lambda}\int\frac{\mathrm d^{3}k}{(2\pi)^{3}2\omega_k}\,
\varepsilon_\lambda\,\omega_k\,a^{\dagger}_\lambda a_\lambda
+\underbrace{\sum_\lambda\int\frac{\mathrm d^{3}k}{(2\pi)^{3}}\,\tfrac12\varepsilon_\lambda\omega_k}_{\text{the zero-point sum}},
$$

and the second term is formally $\sum\tfrac12h\nu$ per mode, with the timelike mode's sign negative. The corpus's
normal ordering removes it, and the removal is a choice of the energy's zero and not a cancellation of a physical
effect.

**Where the finite part shows up.** When the spectrum of modes depends on a boundary — two plates, a cavity — the
zero-point sum's finite part depends on the boundary's position, and the dependence is the Casimir energy. The effect
is the vacuum's, and it is computed from the same sum that normal ordering discards in infinite space: the discard is
the subtraction of the infinite-volume value, and the difference is physical.

**Why the indefinite sign does not spoil it.** The zero-point sum's timelike term is negative, and the physical
Casimir energy is positive for the electromagnetic field between conducting plates. The two statements are consistent
because the boundary's effect is on the transverse modes, and the temporal and longitudinal contributions cancel in
the difference — the same cancellation the quotient performs, now inside an energy.

## Checks

1. The photon's modes. Four, with norms $(+1,+1,+1,-1)$.
2. The condition. $(a_0-a_3)\lvert\Psi\rangle=0$ and its conjugate.
3. The pairing. $\lvert a^{\dagger}_0+a^{\dagger}_3\rvert^{2}=0$; zero norm, not negative.
4. The quotient. Positive definite; two transverse states.
5. The count. $4-2=2$; the constraint count's answer.
6. The helicities. $\pm1$; zero removed.
7. The fermion's algebra. $\{b,b^{\dagger}\}=\{d,d^{\dagger}\}=(2\pi)^{3}2\omega\delta^{3}$.
8. The wedge. Antisymmetric; Pauli's principle.
9. The fermion's count. Two spins, particle and antiparticle, per species.
10. The vacuum. Annihilated by all annihilators; no sea.
11. The loop sign. $-1$ per closed fermion loop.
12. The ghost. Free; decouples in the abelian theory.

## Summary

The photon's covariant Fock space is indefinite, and the Gupta–Bleuler condition leaves a positive-definite quotient
with two transverse polarisations. The fermion's space is the antisymmetric wedge of its modes, with two spins per
species and the antiparticle in the same algebra. The category's space is the tensor product, with one vacuum and no
Dirac sea.

The count of two photon states is the constraint count read in the space: two first-class constraints there, one
condition and its conjugate here. The agreement is the promotion's consistency with the canonical analysis, and it is
checked twice because the two constructions are independent.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathcal H_{\mathrm{phys}}$ | the physical subspace, the quotient |
| $a_\lambda$, $a^{\dagger}_\lambda$ | the photon's annihilators and creators |
| $b_s$, $d_s$ | the fermion's particle and antiparticle annihilators |
| $\varepsilon_\lambda$ | the mode's metric sign |

## Further Reading

- [Fock Space and Creation–Annihilation Operators](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html). The general construction.
- [The Promotion of the Coupled Maxwell–Dirac System](the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space.html). The promotion this space is the output of.
- [The Hamiltonian and the Constraints](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html). The constraint count.
- [The Two Propagators](the-two-propagators-of-electrodynamics-the-photon-gauge-parameter-and-the-dirac-inverse.html). The free inverses.
- [The Generating Functional](the-generating-functional-of-electrodynamics-the-source-the-vacuum-subtraction-and-the-taylor-expansion.html). The integral over the space.
- [The Photon Gas and the Pair Plasma](the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.html). The same space at finite temperature.
- [The Spin–Statistics Theorem](the-spin-statistics-theorem-in-biquaternionic-form.html). Why the wedge and not the symmetric product.
- [The Gauge Identity, the Anomaly and the Axioms](the-gauge-identity-the-anomaly-and-the-axioms-of-electrodynamics.html). The space's axioms.
