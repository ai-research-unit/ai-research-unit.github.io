# __The Fock Space of Electrodynamics: Two Statistics and Two Transverse Polarisations (simplified)__

----> <a href="../articles_physics/the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The photon's covariant space is indefinite, and the Gupta–Bleuler condition leaves a positive-definite quotient with two transverse polarisations; the fermion's space is the antisymmetric wedge of its modes, with two spins per species and the antiparticle in the same algebra; the category's space is their tensor product with one vacuum.

## The Load-Bearing Ideas

### 1. The photon's indefinite space

The free field expands in plane waves with four polarisation vectors, and the equal-time commutator gives
$$
[a_\lambda(\vec k),a^{\dagger}_{\lambda'}(\vec k')]=\varepsilon_{\lambda}\delta_{\lambda\lambda'}(2\pi)^{3}2\omega_k\delta^{3}(\vec k-\vec k'),\qquad\varepsilon=(+1,-1,-1,-1).
$$
The one-particle states have norms $\varepsilon_\lambda$: the two transverse and the longitudinal are positive, the timelike negative. The inner product is indefinite: a Krein space, not a Hilbert space — the price of manifest covariance, and not an error of the construction. That is why the photon needs a quotient and the fermion does not: the photon's four modes come from a vector field whose fourth component carries the wrong-sign kinetic term, while the fermion's modes come from a first-order equation whose anticommutator is positive by construction.

### 2. The Gupta–Bleuler condition and the quotient

Physical states are annihilated by
$$
\bigl(a_0(\vec k)-a_3(\vec k)\bigr)\lvert\Psi\rangle=0\quad\text{for every }\vec k,
$$
together with its conjugate. It is an operator equation, not an expectation value — a condition on the space, which is what makes it a condition on the arena rather than on a single state. The condition acts mode by mode, so a state with one transverse and one timelike photon is removed as surely as a state with two timelike ones. It pairs the timelike and longitudinal modes so their contributions cancel: the norm of $\lvert\chi\rangle=a^{\dagger}_0+a^{\dagger}_3$ is $(-1)+(+1)=0$, zero not negative. The zero-norm states are quotiented out; on the quotient the inner product is transverse and positive definite,  Four modes minus one condition and its conjugate leave two — the Hamiltonian slot's count by another route, and the agreement is not a coincidence but the promotion's consistency with the constraint analysis. The two removed directions are the ones along $k_{\imath}$, the temporal and longitudinal modes, because the gauge transformation shifts $A_{\imath}$ by $\partial_{\imath}\Lambda$; the transverse modes are orthogonal to $k_{\imath}$ and untouched, so the pairing is forced by the gauge symmetry's direction rather than chosen for convenience. The survivors are the helicities $\pm1$; the helicity-zero state is removed with the timelike one, while a massive vector keeps three, and the difference is the mass's. The no-ghost theorem is the pairing argument read over the whole quotient: every state outside the transverse subspace is either removed by the condition or has zero norm, so no negative-norm state survives. The quotient's positivity is therefore a property of the physical subspace and not of the covariant space that contains it.

### 3. The fermion's wedge

The Dirac field expands in $u$ and $v$ spinors with
$$
\{b_s(\vec k),b^{\dagger}_{s'}(\vec k')\}=\{d_s(\vec k),d^{\dagger}_{s'}(\vec k')\}=(2\pi)^{3}2\omega_k\delta_{ss'}\delta^{3}(\vec k-\vec k'),
$$
all other anticommutators zero. The space is the antisymmetric wedge, so two particles cannot share a mode; the wedge represents the anticommutator and makes the energy bounded below, the two statements being one, since Fermi–Dirac statistics is the wedge. Each species has two particle and two antiparticle spins — four real polarisations, the Dirac field's eight real components halved by its first-order equation — so nine species give $9\times4=36$ complex states per sector. The vacuum is annihilated by every $b$ and $d$: the positron is a $d^{\dagger}$ excitation, not a hole in an infinite sea. The hole construction and the anticommutator agree on every observable, and the anticommutator is used because it needs no infinite background charge. A closed fermion loop carries $-1$, the wedge's sign; the vacuum-polarisation product $(-1)(-4)=+4$ begins here.

### 4. The tensor product and the count in three places

The space is $\mathcal H_{\mathrm{photon}}\otimes\mathcal H_{\mathrm{fermion}}$, and the interaction couples the factors without changing either. There is one vacuum, annihilated by all annihilators, its energy the sum of the vacua — zero after normal ordering. The one-particle content is two photon helicities and $4N_f$ fermion states; bosons commute, fermions anticommute, so a photon line crosses a fermion line without a sign, while two fermion lines cannot cross without one. That content is the statement of what the theory can produce asymptotically, and it is the input to the LSZ reduction. The number two is reached three ways:

| route | count | answer |
|---|---|---|
| canonical | $4-2$ | two modes |
| covariant | $4-2$ | two transverse states |
| mode expansion | two helicities | two states |

The first two subtract the same pair, temporal and longitudinal; the third is the answer, not the computation. The pair is forced by the gauge direction along $k_{\imath}$; the transverse modes are orthogonal and untouched.

### 5. The vacuum's energy and the Casimir effect

The zero-point sum is the one place where the indefinite metric enters an energy rather than a norm, and that is why it is worth reading rather than discarding. The free Hamiltonian is
$$
H=\sum_{\lambda}\int\frac{\mathrm d^{3}k}{(2\pi)^{3}2\omega_k}\,\varepsilon_\lambda\,\omega_k\,a^{\dagger}_\lambda a_\lambda+\sum_\lambda\int\frac{\mathrm d^{3}k}{(2\pi)^{3}}\,\tfrac12\varepsilon_\lambda\omega_k,
$$
the second formally $\sum\tfrac12h\nu$ per mode, the timelike mode negative. Normal ordering removes it — a choice of the energy's zero, not a physical cancellation. The removal is the subtraction of the infinite-volume value, and what a boundary does is change the spectrum, so the finite part of the difference is physical. When the mode spectrum depends on a boundary — two plates, a cavity — the zero-point sum's finite part depends on the boundary's position, and that is the Casimir energy. The timelike term is negative while the Casimir energy is positive between conducting plates: the boundary affects the transverse modes, and the temporal and longitudinal contributions cancel in the difference — the quotient's cancellation inside an energy. The Casimir energy is therefore not a property of the vacuum in infinite space but of the difference between two spectra, which is why it is finite.

## What the Article Does Not Claim

- It does not construct the interacting space; one vertex leaves the arena unchanged.
- It does not need a Dirac sea: the anticommutator needs no infinite background charge.
- It does not keep longitudinal photons: the quotient removes them, and keeping them violates unitarity.
- It does not put ghosts in the space: the abelian ghost is free and decouples.

## Five-Sentence Summary

1. The photon's four modes have norms $(+1,+1,+1,-1)$, so the covariant space is indefinite.
2. Gupta–Bleuler, $(a_0-a_3)\lvert\Psi\rangle=0$ and its conjugate, quotients the zero-norm timelike-longitudinal pair and leaves two positive-definite transverse states.
3. The fermion's space is the antisymmetric wedge, with two spins per species and the antiparticle in the same algebra, and no sea.
4. The category's space is the tensor product, with one vacuum and one-particle content of two photon helicities plus $4N_f$ fermion states.
5. The number two is reached canonically, covariantly and by mode expansion, and the zero-point sum gives the Casimir energy at a boundary.

## One-Sentence Version

The photon's indefinite covariant space is cut by Gupta–Bleuler to two positive-definite transverse states, the fermion's space is the antisymmetric wedge of its modes with no Dirac sea, and the category's Fock space is their tensor product with one vacuum.

## What This Simplification Omits

- The fuller conventions, the (anti)commutator derivations, the worked two-photon state, the helicity and no-ghost arguments, the twelve checks, the notation summary, the summary, and the further reading.

Kept: the indefinite metric with $\varepsilon=(+1,-1,-1,-1)$; the Gupta–Bleuler condition, the zero-norm pairing and the quotient; the fermion's wedge, its count and the absence of a sea; the tensor product and the three-route table; and the zero-point sum with the Casimir reading.
