# __Fock Spaces in the Biquaternion Universe: The One-Mode Core, the Imported Field Spaces, and Their Uses__

## Introduction

**The result, first.** The corpus contains one Fock space that is native to the algebra, and a family of Fock spaces built from its modules and carriers. The native one is the Fock space of a single fermionic mode: the two-dimensional fundamental module of $\mathbb{B}$, with the vacuum a minimal idempotent and the ladder an element of $\mathbb{B}$. Every field Fock space — scalar, Dirac, Maxwell, Proca, and the coupled Maxwell–Dirac system — is built as the symmetric or exterior algebra of a one-particle space, or as the tensor product of two such algebras for the coupled system. None of them is a subalgebra of $\mathbb{B}$.

**Why the distinction matters.** A reader who takes "the biquaternion Fock space" as one object will look for it in the wrong place. The algebra is four-dimensional over $\mathbb{C}$. The Fock space of a field is infinite-dimensional. The two cannot be the same object. The corpus states this in the article that carries the name: there is no Fock space inside $\mathbb{B}$; there is one mode of one, and everything beyond it is built the standard way on the outside.

**The three uses of the name.** "Fock space" names three different things in the corpus. The first is the one-mode Fock space, a two-dimensional module. The second is the field Fock space, the direct sum of $n$-particle spaces. The third is the Fock representation, the irreducible representation of the canonical algebra selected by the vacuum. A fourth use is downstream and is not a space at all: the Gibbs trace over a field Fock space. The article separates the three constructions before it compares them.

**The strongest objection, named at the start.** If the field Fock spaces are imported, the word "biquaternion" adds nothing. The objection is correct about the construction and wrong about the input. The one-particle spaces are built on $\mathbb{B}$-modules where the carrier is a spinor, and on polarisation spaces where it is a vector. The one-mode vacuum is a $\mathbb{B}$-idempotent. The one-mode parity is an element of $\mathbb{B}$. The one-mode Bogoliubov group is computed inside $\mathbb{B}$. The framework supplies the carrier and the one finite mode. It does not supply the infinite tensor algebra, the canonical brackets, or the quotient that removes the unphysical photon states. The corpus records both halves.

**How the space travels.** The promotion is imported by sixteen articles through the quantisation hub. The six canonical quantisations sit in the band of their carrier; the ladder, the vacuum and the Fock space sit together; and the objects built on them — the functional integral, the Wick theorem, the determinant, the S-matrix and LSZ — are distributed through the chain. The Fock space is not one article's object; it is the object on which the later articles are written.

**The order.** The standard construction is fixed first. The one-particle spaces of the carriers follow. The native core comes next, with its explicit operators, its capacity count and its GNS reading. The bosonic obstruction follows. Three gradings and the vacuum manifold come after. The uses — asymptotic space, thermal trace, classical collapse, Bogoliubov — close the survey. A ledger of established, imported and open statements ends the argument.

## The Standard Construction, Fixed Once

A one-particle space $\mathcal H_1$ is a complex vector space with a Hermitian form, positive definite in the standard case. For a field it is the space of positive-frequency solutions of the one-particle equation. The **Fock space** is the direct sum of the tensor powers of $\mathcal H_1$, projected onto the symmetry type selected by the statistics:

$$
\mathcal F=\bigoplus_{n\ge0}\bigl(\mathcal H_1^{\otimes n}\bigr)_{\pm},
$$

with the antisymmetric projection for fermions and the symmetric projection for bosons. The vacuum $|0\rangle$ spans the $n=0$ term, which is one-dimensional. The **creation and annihilation operators** raise and lower the degree, with the canonical brackets

$$
\{a_{\mathrm{fop},i},a_{\mathrm{fop},j}^{\dagger}\}=\delta_{ij},
\qquad
[a_{\mathrm{fop},i},a_{\mathrm{fop},j}^{\dagger}]=\delta_{ij},
$$

for fermions and bosons respectively, all other brackets vanishing. The **number operator** is

$$
N=\sum_i a_{\mathrm{fop},i}^{\dagger}a_{\mathrm{fop},i},
$$

and it satisfies $[N,a_{\mathrm{fop},i}^{\dagger}]=+a_{\mathrm{fop},i}^{\dagger}$ and $[N,a_{\mathrm{fop},i}]=-a_{\mathrm{fop},i}$ in both cases. The occupation basis $|n_1,n_2,\dots\rangle$ diagonalizes $N$. The fermionic occupations are restricted to $n_i\in\{0,1\}$ because $(a_{\mathrm{fop},i}^{\dagger})^2=0$, which is Pauli exclusion written as an algebraic identity.

**Two features govern the rest.** First, the statistics is carried by the bracket, not by the Fock space: the symmetric and antisymmetric projections are consequences of the commutator or the anticommutator. Second, the operator algebra is generated by the modes, and the Fock space is a module for that algebra. Both facts are standard. The second is what makes the biquaternion question sharp, because $\mathbb{B}$ is finite-dimensional and the algebra generated by the modes of a field is not.

**The corpus's one-particle space is a module where the carrier is a spinor.** The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ has, up to equivalence, one nontrivial irreducible module: the two-dimensional complex spinor module on which it acts by matrix multiplication. The isomorphism $\mathbb{B}\cong\mathrm{End}(\mathbb{C}^2)$ is exactly the statement that the algebra is the endomorphism algebra of that module. The one-particle spaces of the spinor and vector fields are built from this module and from the polarisation spaces.

## The One-Particle Spaces of the Carriers

**The Dirac field.** At each momentum the positive-frequency solutions span a two-dimensional complex space, the spinor module. The antiparticle branch is a second copy, and the full one-particle space is the completion of the solution space over all momenta. The many-particle space is its antisymmetric tensor algebra. The two spin states per species and the two branches give four real polarisations of the Dirac field, which the first-order equation halves from eight real components.

**The Maxwell field.** At each momentum the one-particle space is the four-dimensional polarisation space, carrying the indefinite form $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ inherited from the covariant treatment. The Fock space is its symmetric algebra. On all four polarisations the norm is indefinite. The physical subspace is selected by the Gupta–Bleuler condition, and on the quotient by its zero-norm states the inner product is positive definite and carries two transverse polarisations.

**The scalar field.** The real scalar has one mode at each momentum and a positive-definite Fock space, the symmetric algebra of its one-particle space. The complex scalar carries a particle and an antiparticle label; its two real components are the two charges. The Klein–Gordon equation is second order, so the solution space at fixed momentum has two frequency branches, and the promotion separates them by the vacuum.

**The Proca field.** The massive vector has three polarisations. The third, longitudinal one is physical because the mass removes the gauge redundancy. The count of two for the photon is therefore a consequence of the local symmetry, not of the number of components in the carrier.

**The coupled Maxwell–Dirac system.** The photon's and the fermion's modes act on one Fock space, the tensor product of the two factors. The interaction couples the factors without changing either. The vacuum is one state, annihilated by every annihilator, and the one-particle content is two photon helicities and four fermion states per species.

**The ghosts.** The Faddeev–Popov ghost of the abelian theory decouples: its equation is free, its correlators are trivial, and it never appears as an external state. In a non-abelian theory the ghosts are in the loops and not in the space. In the free primordial case the gauge sector factorises exactly from the matter sector, because no vertex contains both a connection and a matter field. Within the matter sector the quartic and Yukawa terms are interactions, so its Fock space is the free one only at zeroth order in those couplings.

**The mode count.** The free model of the promotion article has six on-shell modes: two photon polarisations, two fermion states and two scalar states. The fields carry ten real components between them. The count of modes is not the count of components; it is what survives the constraints and the free equations, and the arithmetic is $2+2+2$. The Dirac field's two modes carry four species because the negative-frequency branch becomes the antiparticle's creation operators. Modes and species are not the same count, and confusing them gives a Fock space twice the size it has.

**The table collects the carriers.** The one-particle space is the space the Fock algebra is built on; the statistic is the bracket's; the physical count is what survives the constraints.

| carrier | one-particle space | statistic | physical modes | Fock algebra |
|---|---|---|---|---|
| real scalar | one mode per momentum, positive norm | Bose | one | symmetric |
| complex scalar | two real components, particle and antiparticle | Bose | one mode, two species | symmetric |
| Dirac | two-dimensional spinor module, plus antiparticle copy | Fermi | two spin states, four species | exterior |
| Maxwell | four-dimensional polarisation space, indefinite | Bose | two transverse after the quotient | symmetric, then quotient |
| Proca | three-dimensional polarisation space | Bose | three | symmetric |
| Maxwell–Dirac | tensor product of the two spaces | both | two photon plus four fermion per species | tensor product |
| Faddeev–Popov ghost | free anticommuting scalar | Fermi | none as external states | measure record |

The table's last row is the one that is easiest to misread. A ghost is a state in the algebra of the measure, not a particle in the physical space. In the abelian theory it decouples; in the non-abelian theory it propagates only inside loops.

## The Native Core: One Fermionic Mode

**The question in its sharpest form.** Which creation and annihilation operators are elements of $\mathbb{B}$? A fermionic mode is a pair $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}$ satisfying

$$
\{a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\}=e_t,
\qquad
(a_{\mathrm{fop}})^2=0,
\qquad
(a_{\mathrm{fop}}^{\dagger})^2=0.
$$

The algebra these generate is the one-mode canonical anticommutation algebra, which is $M_2(\mathbb{C})$. Using the two nilpotency relations, the only monomials are $e_t$, $a_{\mathrm{fop}}$, $a_{\mathrm{fop}}^{\dagger}$ and $a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$. A nonzero realization of the pair generates this four-dimensional simple algebra faithfully. Its complex dimension is four, equal to $\dim_{\mathbb C}\mathbb{B}$, so the one-mode algebra is all of $\mathbb{B}$.

**The explicit operators are already in the corpus.** The harmonic oscillator's two-level truncation gives

$$
\vec\Pi_{\mathrm{nil},x}=\tfrac12(i\vec e_x-\vec e_y),
\qquad
\vec\Pi_{\mathrm{nil},y}=\tfrac12(i\vec e_x+\vec e_y).
$$

Direct computation gives the fermionic canonical relations with no truncation error:

$$
\vec\Pi_{\mathrm{nil},x}^2=0,
\qquad
\vec\Pi_{\mathrm{nil},y}^2=0,
\qquad
\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t,
\qquad
[\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}]=i\vec e_z.
$$

The same pair was first read as an unfaithful truncation of a bosonic oscillator, because its commutator is not $e_t$. That reading is correct and is not contradicted here. Asked the fermionic question, the same operators answer exactly.

**The number operator and the parity.** The two orderings are the two rungs:

$$
\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},y}\vec\Pi_{\mathrm{nil},x}
=\tfrac12(e_t-i\vec e_z),
\qquad
\tilde\Pi_{\mathrm{id},+}=\vec\Pi_{\mathrm{nil},x}\vec\Pi_{\mathrm{nil},y}
=\tfrac12(e_t+i\vec e_z).
$$

The first is the number operator of the mode; it is an idempotent, $\tilde\Pi_{\mathrm{id},-}^2=\tilde\Pi_{\mathrm{id},-}$, with spectrum $\{0,1\}$. The second is the vacuum projector. The two are orthogonal and sum to $e_t$. Fermion parity is the Hermitian involution

$$
(-1)^F=e_t-2\tilde\Pi_{\mathrm{id},-}=i\vec e_z,
$$

which squares to $e_t$ and conjugates each ladder operator to its negative:

$$
(-1)^F\vec\Pi_{\mathrm{nil},x}(-1)^F=-\vec\Pi_{\mathrm{nil},x},
\qquad
(-1)^F\vec\Pi_{\mathrm{nil},y}(-1)^F=-\vec\Pi_{\mathrm{nil},y}.
$$

**The matrix images fix the roles.** Under the isomorphism $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ and $\mathsf M_2(i)=iI_2$, with $|0\rangle=(1,0)^{\mathsf T}$ and $|1\rangle=(0,1)^{\mathsf T}$,

$$
\mathsf M_2(\vec\Pi_{\mathrm{nil},x})=|0\rangle\langle1|,
\qquad
\mathsf M_2(\vec\Pi_{\mathrm{nil},y})=|1\rangle\langle0|,
\qquad
\mathsf M_2(\tilde\Pi_{\mathrm{id},-})=|1\rangle\langle1|.
$$

So $\vec\Pi_{\mathrm{nil},y}$ maps the vacuum rung to the occupied one and annihilates the occupied rung, while $\vec\Pi_{\mathrm{nil},x}$ does the reverse. The creator creates one occupation quantum, the change of ray from $|0\rangle$ to $|1\rangle$. It creates no particle with momentum, mass or charge; those labels belong to the field, not to the algebra.

**The Fock space is the module.** The single-mode Fock space is the two-dimensional fundamental module $\mathbb{C}^2$, on which $\mathbb{B}=\mathrm{End}(\mathbb{C}^2)$ acts irreducibly. The vacuum and the occupied state are its two rays, with idempotents $\tilde\Pi_{\mathrm{id},+}$ and $\tilde\Pi_{\mathrm{id},-}$. The operator algebra is $\mathbb{B}$; the state space is the module. The phrase "the Fock space is in $\mathbb{B}$" can only mean that the operators lie in the algebra and the state space is its fundamental module. That is what happens for one mode, and it fails for two.

**The capacity is one mode.** For $m$ independent fermionic modes the algebra is the Clifford algebra $\mathrm{Cl}(2m)\cong M_{2^m}(\mathbb{C})$, of complex dimension $4^m$. The count is

$$
m=1:\ \dim_{\mathbb C}M_2(\mathbb C)=4=\dim_{\mathbb C}\mathbb{B},
\qquad
m=2:\ \dim_{\mathbb C}M_4(\mathbb C)=16>4.
$$

One mode saturates the algebra, and no second mode can be added. The statement is a dimension count and is therefore exact. It is also the reason the one-mode identification is the only native Fock construction the corpus exhibits.

**The vacuum is a minimal idempotent.** The one-mode vacuum is the Hermitian idempotent

$$
\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec u),
\qquad
\vec u\in S^2,
\qquad
\tilde\Pi_{\mathrm{id},+}^2=\tilde\Pi_{\mathrm{id},+}.
$$

It is an element of the informational sector $\mathbb{B}_{\Psi}$, it is minimal in the sense of the algebra, and its doubled scalar part is $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+})=1$. It is also a zero divisor: its matrix representative has vanishing determinant, which is the biquaternion norm, and it lies on the zero-divisor cone. That cone is the framework's light cone. This is not a defect of the state; it is the algebra's statement that a rank-one idempotent is not invertible, and it ties the choice of vacuum to the choice of a null direction.

**The vacuum manifold is a two-sphere.** Every unit pure quaternion $\vec u$ gives a legitimate one-mode vacuum. The family is parametrized by $S^2$, the Bloch sphere of the state space. The framework does not single one out. A global $\mathrm{SU}(2)$ rotation moves one into another, and the orbit is the vacuum manifold. The field vacuum is not an idempotent; it is a state in a module, and the algebra contains no bosonic ladder at all.

## The Bosonic Obstruction

**No pair in $\mathbb{B}$ satisfies the bosonic canonical relation.** A bosonic mode would need

$$
[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t.
$$

A canonical commutator would have to be a central scalar, $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=c\,e_t$. But the scalar part of every commutator vanishes, so

$$
0=2\,\mathrm{Sc}\bigl([a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]\bigr)
=c\,2\,\mathrm{Sc}(e_t)=2c,
$$

and hence $c=0$. The reduction $2\,\mathrm{Sc}(e_t)=2$ makes the right-hand side nonzero, and the centre of $\mathbb{B}=M_2(\mathbb{C})$ is exactly the complex span of $e_t$, so there is no other candidate for a canonical commutator. The obstruction does not depend on the details of $\mathbb{B}$; it rules out any finite-dimensional realization of the Heisenberg pair.

**The consequences are different in kind.** The Maxwell Fock space is the symmetric algebra of the polarisation space, and its creation and annihilation operators are elements of the Weyl algebra of that space, which is infinite-dimensional, or of a finite truncation of it. The framework contributes the polarisation space on which the construction is built and the notation in which the polarisation sum is written. It contributes no ladder algebra of its own, because it has none to contribute.

**The fermionic and bosonic cases side by side.** The table's last row is the summary of the survey.

| | fermionic | bosonic |
|---|---|---|
| canonical bracket | $\{a,a^{\dagger}\}=e_t$ | $[a,a^{\dagger}]=e_t$ |
| realizable in $\mathbb{B}$ | yes, exactly one mode | no, not one mode |
| mode operator algebra | $\mathrm{Cl}(2)\cong M_2(\mathbb{C})=\mathbb{B}$ | Weyl algebra, infinite-dimensional |
| single-mode Fock space | fundamental module $\mathbb{C}^2$ | $\ell^2(\mathbb{N})$ |
| field Fock space | antisymmetric algebra of the one-particle space | symmetric algebra of the one-particle space |
| number operator | idempotent for one mode, spectrum $\{0,1\}$ | unbounded spectrum, not in $\mathbb{B}$ |
| parity grading | nontrivial, an element of $\mathbb{B}$ for one mode | no fermionic parity; the modes commute |
| what $\mathbb{B}$ supplies | the whole one-mode algebra | the carrier, and nothing algebraic |

The asymmetry is not a preference of the framework for fermions. It is the finite dimension of $\mathbb{B}$ acting on a dimension count and a trace identity. It disappears as soon as the construction moves to the infinite-dimensional mode algebra, where both the exterior and the symmetric algebra are available on the same footing.

## Three Gradings and the Vacuum

**The word "grading" is used for three different structures.** They must not be conflated. The table names what each one grades and where it lives.

| grading | operator | what it grades | where it lives |
|---|---|---|---|
| number | $N$ | the non-negative particle number | the Fock space, never the algebra |
| parity | $(-1)^F$ | the operator algebra, into even and odd parts | the operator algebra |
| sector splitting | the conjugation ${}^{*}$ | $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ as a vector space | the algebra, and it grades only the symmetrized product |

**The number grading.** The Fock space is $\mathbb{N}$-graded by total particle number, with $N$ the degree operator. For fermions the degree is bounded per mode by Pauli exclusion; for bosons it is unbounded. This grading lives on the Fock space, never on $\mathbb{B}$.

**The parity grading.** Fermion parity $(-1)^F$ makes the operator algebra $\mathbb{Z}/2$-graded: it is $+1$ on states of even total fermion number and $-1$ on states of odd total fermion number. The operators split into an even part commuting with $(-1)^F$ and an odd part anticommuting with it. "Fermionic operators anticommute" is precisely the statement that the algebra is graded-commutative. For one mode the grading is an element of $\mathbb{B}$, namely $i\vec e_z$. For a field it is not, by the dimension count.

**The sector splitting.** The decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ is the $\pm1$ eigenspace splitting of the Hermitian conjugation. It is a splitting of $\mathbb{B}$ as a real vector space, and it is not an associative-algebra grading: the product of two Hermitian elements need not be Hermitian. The smallest counterexample is

$$
(i\vec e_x)(i\vec e_y)=i^2\vec e_x\vec e_y=-\vec e_z\in\mathbb{B}_{\Phi}.
$$

A grading would require $\mathbb{B}_{\Psi}\cdot\mathbb{B}_{\Psi}\subseteq\mathbb{B}_{\Psi}$. What the splitting does grade is the symmetrized product: for two Hermitian elements the anticommutator is Hermitian, for two anti-Hermitian elements it is Hermitian, and for one of each it is anti-Hermitian. So $\mathbb{B}$ is $\mathbb{Z}/2$-graded as a Jordan algebra by the splitting, and not as an associative one.

**The three senses of vacuum.** There are three objects the corpus calls the vacuum, and they are related by construction rather than identity. The algebraic vacuum is the minimal idempotent $\tilde\Pi_{\mathrm{id},+}$. The state is the same element read as a density matrix through the pairing $\omega(\tilde Q)=2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},+}\tilde Q)$. The vector is the cyclic vector of the GNS representation, the class of $e_t$ in $\mathbb{B}\tilde\Pi_{\mathrm{id},+}$. The field vacuum is none of these as an element of $\mathbb{B}$; it is a state on the infinite-dimensional mode algebra, and $\mathbb{B}$ enters only through the one-mode truncation.

## The Fock Representation and the GNS Route

**A state on an algebra is a positive normalized linear functional.** The Gelfand–Naimark–Segal construction turns that functional back into a Hilbert space and a representation. For a state $\omega$ on a $C^*$-algebra $\mathcal A$ it builds a Hilbert space $\mathcal H_\omega$, a representation $\pi_\omega$ of $\mathcal A$ on it, and a cyclic vector $\Omega_\omega$ such that

$$
\omega(\tilde Q_3)=\bigl\langle\Omega_\omega\bigr|\pi_\omega(\tilde Q_3)\bigl|\Omega_\omega\bigr\rangle.
$$

The reconstruction is the precise sense in which a state and a representation are two views of one object.

**The construction is explicit for $\mathbb{B}$.** For a state given by a density matrix $\tilde\varrho_{\Psi}\in\mathbb{B}_{\Psi}$ with $2\,\mathrm{Sc}(\tilde\varrho_{\Psi})=1$, the Hermitian GNS Hilbert space is the quotient of $\mathbb{B}$ by the null space of the form, with the representation given by left multiplication and the cyclic vector the class of $e_t$:

$$
\mathcal H_{\tilde\varrho_{\Psi}}=\mathbb{B}\big/\mathcal N_{\tilde\varrho_{\Psi}},
\qquad
\langle\tilde Q_3,\tilde Q_1\rangle_{\tilde\varrho_{\Psi}}
=2\,\mathrm{Sc}\bigl(\tilde\varrho_{\Psi}\tilde Q_3^{*}\tilde Q_1\bigr).
$$

Its dimension is fixed by the rank of the state:

$$
\dim_{\mathbb C}\mathcal H_{\tilde\varrho_{\Psi}}=2\,\mathrm{rank}\,\tilde\varrho_{\Psi}.
$$

**The sign of the left action.** Because the representation multiplies on the left, it inherits the algebra's double cover: the rotor that returns a frame after a full turn is $-e_t$ on a state multiplied on the left, so the frame returns after $2\pi$ and the one-mode state after $4\pi$.

**The vacuum case and the trace case.** For the vacuum state $\tilde\varrho_{\Psi}=\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec u)$ the GNS space is the carrier $\mathbb{B}\tilde\Pi_{\mathrm{id},+}$, of complex dimension two, which is the one-particle spinor module. The representation is irreducible. For the trace state it is the whole four-complex-dimensional algebra, and the representation is reducible.

**The Fock representation is the free one.** The canonical algebra has many representations. The Fock representation is the irreducible one with a vacuum and positive energy. For the free field it is the one the promotion selects, and the vacuum is cyclic: every state is a polynomial in the creation operators applied to the vacuum. The choice is the free layer's, and it is the choice the GNS construction makes when the state is the vacuum.

**The field case is a module construction.** For a field, the state lives on the infinite-dimensional CAR or CCR algebra generated by the modes. The algebra $\mathbb{B}$ enters only through the one-mode truncation. The GNS space of the field vacuum is therefore a module built from $\mathbb{B}$, not the algebra itself. This is the same gap the Fock article records, stated in the language of states: the one-mode GNS space is two-dimensional and native; the field GNS space is infinite-dimensional and imported.

## Uses: Asymptotic Space, Thermal Trace, Collapse, Bogoliubov

### The Asymptotic Space

**The S-matrix and LSZ are written on the Fock space.** The external legs are one-particle states of the Fock space, labelled by on-shell momenta and by the internal spin label of the one-particle state. The field's S-matrix is an operator on the infinite-dimensional Fock space, and the LSZ reduction is a statement about that operator. Neither is an element of $\mathbb{B}$.

**The one-mode shadow is exact.** Conditional on the one-mode identification, the S-matrix of a single fermionic mode is a star-unitary element of $\mathbb{B}$: $\tilde{\mathcal S}_{\Psi}\tilde{\mathcal S}_{\Psi}^{*}=e_t$. The wave-function renormalization is $Z=1$ exactly, because the truncated space has no continuum to renormalize into. The algebra supplies the mass-shell symbol, the plane waves and the spin amplitudes of the external legs. It does not supply the reduction theorem, which is a statement about the asymptotics of an infinite-dimensional theory.

### The Thermal Trace

**The thermal state is the Gibbs trace over the promoted Fock space.** The partition function is

$$
Z=\mathrm{Tr}\,e^{-H/T},
$$

and every thermal expectation is $\mathrm{Tr}(\rho\,\mathcal O)$ over the same space. The two statistics enter through the trace's basis: the bosonic modes count with $+$ and the fermionic with $-$. The photon gas contributes two polarisations and the Stefan–Boltzmann density; the pair plasma contributes two fermion species with opposite chemical potentials and one neutrality condition. One temperature, two statistics, and one trace.

**The Fock space knows the spin, and the thermodynamics does not price it.** The spin label is in the mode set, and a polarised state is a distinct state of the same field with a different Fermi surface for each species. The closure nevertheless has no spin potential $\mu_{\mathrm{spn}}$ to price the polarisation, so the polarisation is a variable without a conjugate. The gap is not an artefact of the classical description; it survives the quantisation that supplies the label.

### The Classical Collapse

**The classical limit removes the commutator and with it the tower.** The mode amplitudes become $c$-numbers, the number operator's commutator vanishes, and the Fock space, which was a tower of $n$-particle subspaces, becomes a single representation in which every mode has a definite amplitude. That is one history in place of a superposition of occupation numbers.

**The two-point function splits, and only one half survives.** For any field,

$$
G_2=\tfrac12\langle\{\xi(x),\xi(y)\}\rangle
+\tfrac12\langle[\xi(x),\xi(y)]\rangle.
$$

The first term is the Hadamard function, symmetric under exchange. The second is the commutator function, antisymmetric and proportional to $\frac{1}{2\pi}$ in the free theory. The corner deletes the second. What survives is the symmetric part, whose source-response piece is the Green's function of the classical equation. That is why the propagator can be read on both sides of the corner and the cross section cannot: a propagator is an inverse, and an inverse does not need an amplitude; a cross section is a squared overlap, and the overlap has gone with the algebra.

**The collapse is not decoherence.** Decoherence selects one branch of a superposition and leaves the others as an environment. The corner removes the other branches altogether, because it removes the algebra that made them distinct. A superposition of one particle and two is not selected against; it ceases to be expressible.

### The One-Mode Bogoliubov Group

**Bogoliubov transformations are the canonical transformations that mix creation and annihilation operators and change the vacuum.** For $n$ modes the group is the orthogonal group $O(2n)$ of the Majorana operators, the Fock-structure-preserving subgroup is $\mathrm{U}(n)$, and the squeezing directions are the coset $O(2n)/\mathrm{U}(n)$, of dimension $n(n-1)$.

**Inside $\mathbb{B}$ the one-mode group is $O(2)$.** The one-mode Bogoliubov group of $\mathbb{B}$ is

$$
O(2)=\mathrm{U}(1)\rtimes\mathbb{Z}_2,
$$

with $\mathrm{U}(1)$ the phases and $\mathbb{Z}_2$ the particle–hole exchange. The Fock-structure-preserving subgroup is $\mathrm{U}(1)$ alone. The coset $O(2)/\mathrm{U}(1)$ is the two-point set $\{$identity, particle–hole$\}$, of dimension zero. There is therefore no continuous one-mode squeezing inside the algebra. A genuine fermionic squeezing with continuously variable $v\ne0$ needs at least two modes, and the algebra holds exactly one. The continuous transformations live in the module, not in the algebra.

**The bosonic case is transcribed.** For bosons the same structure holds with the symplectic group $Sp(2n,\mathbb{R})$ in place of $O(2n)$, and $Sp(2n,\mathbb{R})/\mathrm{U}(n)$ has dimension $n(n+1)$. The biquaternion algebra supplies no bosonic ladder, so the bosonic case is imported rather than realized. The thermal Bogoliubov transformation is where the Unruh and Hawking states enter, and the failure of unitary implementability in the field case is what gives those states their thermal character.

## What Is Established, What Is Imported, What Is Open

**Established, and recomputed for this note.**

- The single fermionic mode is realized in $\mathbb{B}$ by the nilpotent pair $\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}$, with $\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t$ and both squares zero.
- The number operator $\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec e_z)$ is an idempotent with spectrum $\{0,1\}$, and the vacuum projector is its complement $\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z)$.
- Fermion parity for one mode is the Hermitian involution $(-1)^F=i\vec e_z$, and conjugation by it is the $\mathbb{Z}/2$ grading.
- The capacity of $\mathbb{B}$ is one fermionic mode: $m$ modes generate $M_{2^m}(\mathbb{C})$, of dimension $4^m$, which exceeds four for $m\ge2$.
- No bosonic mode exists in $\mathbb{B}$, by the vanishing scalar part of a commutator.
- The one-mode vacuum is a minimal idempotent and a zero divisor; the vacuum manifold is $S^2$.
- The GNS space of the vacuum state is two-dimensional; the GNS space of the trace state is four-dimensional.
- The field Fock spaces are symmetric or exterior algebras of one-particle spaces built from $\mathbb{B}$-modules and the vector carriers, not subalgebras of $\mathbb{B}$.
- The gauge sector factorises exactly from the matter sector, because no vertex contains both a connection and a matter field; the matter sector factorises only at zeroth order in its quartic and Yukawa couplings.
- The one-mode Bogoliubov group is $O(2)$, with no continuous squeezing.

**Standard, and inherited from the parents.** The Fock-space construction, the exterior and symmetric algebras, the Dirac and Maxwell mode algebras, Pauli exclusion as $(a_{\mathrm{fop}}^{\dagger})^2=0$, the charge $N_a-N_b$, the Gupta–Bleuler subsidiary condition and the two transverse polarisations, the no-ghost theorem, normal ordering, the LSZ reduction, the S-matrix, the thermal trace and the many-mode Bogoliubov theory. None of this is rederived here, and none of it depends on the biquaternion structure beyond the kinematic conventions.

**Open.**

- **Whether the one-mode identification is a coincidence.** The equality $\dim_{\mathbb C}M_2(\mathbb{C})=\dim_{\mathbb C}\mathbb{B}=4$ is exact, but a dimension coincidence is not a derivation. Whether the framework singles out the fermionic canonical structure, or merely has room for one instance of it, is not decided.
- **The biquaternion Fock space as such.** There is no Fock space inside $\mathbb{B}$, and for more than one mode there is not even the operator algebra. A native field-level construction, as opposed to the one-mode truncation, is not exhibited.
- **Embedding the field grading in $\mathbb{B}$.** The single-mode parity is an element of the algebra; the field parity is not, and no element of the four-dimensional algebra can represent it.
- **The spin–statistics theorem.** Whether the construction derives spin–statistics or only transcribes it is the subject of the dedicated article. The one-mode realization is not a derivation.
- **The vacuum energy and the empirical question.** Whether the algebra selects a regularization of the normal-ordering constant, and whether any of this yields a prediction distinguishing the framework from standard quantum field theory, remain open.
- **The interacting Fock space.** The corpus constructs the free representation; the interacting algebra, the Haag–Ruelle scattering and the interacting vacuum are named as outside the free construction, not built.
- **The choice of vacuum direction.** The vacuum manifold is $S^2$, and the framework does not single out a point. Whether a dynamical principle selects one is not stated.

## Summary

The corpus contains one Fock space native to the biquaternion algebra and a family of field Fock spaces built from its modules and carriers. The native one is the single fermionic mode: $\mathbb{B}\cong M_2(\mathbb{C})$ is the whole one-mode operator algebra, the Fock space is the fundamental module $\mathbb{C}^2$, the number operator is the idempotent $\tfrac12(e_t-i\vec e_z)$, and fermion parity is the Hermitian element $i\vec e_z$. The capacity is one mode and no more, because $m$ modes generate $M_{2^m}(\mathbb{C})$ of dimension $4^m$, which leaves no room in a four-dimensional algebra as soon as $m\ge2$.

The field Fock spaces are built as the symmetric or exterior algebras of one-particle spaces. The scalar's is positive definite; the Dirac field's is the exterior algebra of the spinor module, with no sea; the Maxwell field's is indefinite and becomes positive definite on the Gupta–Bleuler quotient with two transverse polarisations; the Proca field's has three polarisations; the coupled Maxwell–Dirac space is the tensor product of the two. None of these spaces is a subalgebra of $\mathbb{B}$, and no field ladder is an element of $\mathbb{B}$; only the one-mode truncation has its ladder in the algebra.

The bosonic case is worse rather than analogous. No pair in $\mathbb{B}$ satisfies $[a,a^{\dagger}]=e_t$, because the scalar part of a commutator vanishes. The Maxwell ladder is not in the algebra at all; the framework contributes the polarisation space and the notation, not the ladder. The finiteness that hosts one fermionic mode is also the finiteness that excludes every bosonic mode.

The Fock space is used far beyond its construction. The S-matrix and LSZ place asymptotic one-particle states on it; the thermal state is the Gibbs trace over it; the classical limit collapses its tower to one history and splits the two-point function into a surviving Green's function and a vanished amplitude; the one-mode Bogoliubov group is $O(2)$, with no continuous squeezing. The same space thus carries the corpus's scattering, thermodynamics, classical limit and vacuum structure, while remaining a module built from the algebra rather than an object inside it.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | central scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | informational (Hermitian) and material (anti-Hermitian) subspaces |
| $\mathcal H_1$ | one-particle space |
| $\mathcal F$ | Fock space |
| $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}$ | annihilation and creation operators |
| $N=\sum_i a_{\mathrm{fop},i}^{\dagger}a_{\mathrm{fop},i}$ | number operator |
| $\vec\Pi_{\mathrm{nil},x}=\tfrac12(i\vec e_x-\vec e_y)$ | one-mode annihilation operator |
| $\vec\Pi_{\mathrm{nil},y}=\tfrac12(i\vec e_x+\vec e_y)$ | one-mode creation operator |
| $\tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec e_z)$ | one-mode number operator, an idempotent |
| $\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z)$ | one-mode vacuum projector |
| $(-1)^F=i\vec e_z$ | fermion parity for the $\vec e_z$ mode |
| $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ | isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$ |
| $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ | Maxwell polarisation metric |
| $\mathcal H_{\mathrm{phys}}$ | Gupta–Bleuler quotient, the physical photon space |
| $\omega(\tilde Q)=2\,\mathrm{Sc}(\tilde\varrho\tilde Q)$ | Hermitian state functional |
| $\mathcal H_{\tilde\varrho}$ | GNS Hilbert space of the state $\tilde\varrho$ |
| $Z=\mathrm{Tr}\,e^{-H/T}$ | Gibbs partition function over the Fock space |

## Further Reading

- V. A. Fock, "Konfigurationsraum und zweite Quantelung," *Zeitschrift für Physik* **75** (1932) 622–647, for the original occupation-number formulation of the many-particle space.
- P. Jordan and E. Wigner, "Über das Paulische Äquivalenzverbot," *Zeitschrift für Physik* **47** (1928) 631–651, for anticommuting creation and annihilation operators and the exclusion rule as an algebraic identity.
- F. A. Berezin, *The Method of Second Quantization* (Academic Press, 1966), for the exterior and symmetric algebras as the fermionic and bosonic Fock spaces.
- O. Bratteli and D. W. Robinson, *Operator Algebras and Quantum Statistical Mechanics* 2 (Springer, 1997), for the CAR and CCR algebras, the Fock representations and the GNS construction.
- R. Haag, *Local Quantum Physics* (Springer, 2nd ed. 1996), for the field as an operator-valued distribution and the inequivalence of representations in the infinite-volume limit.
- M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the mode expansions, the canonical brackets and the number operators.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the Clifford algebras $\mathrm{Cl}(2m)$ and the isomorphism $\mathrm{Cl}(2)\cong M_2(\mathbb{C})$.
- Companion articles: [Fock Space and Creation/Annihilation Operators in Biquaternionic Form](../articles_physics/fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html); [The Free Field's Second Quantisation](../articles_physics/the-free-fields-second-quantisation-the-field-operator-and-the-fock-space.html); [The Fock Space of Electrodynamics](../articles_physics/the-fock-space-of-electrodynamics-two-statistics-and-two-transverse-polarisations.html); [The Promotion of the Coupled Maxwell–Dirac System](../articles_physics/the-promotion-of-the-coupled-maxwell-dirac-system-one-substitution-two-statistics-and-the-fock-space.html); [The Biquaternion Vacuum as a Minimal Idempotent](../articles_physics/the-biquaternion-vacuum-as-a-minimal-idempotent.html); [The Hermitian GNS Construction](../articles_physics/the-hermitian-gns-construction-in-the-biquaternion-framework.html); [The Grading, Fermion Parity and the Two Sectors](../articles_physics/the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html); [The Spin–Statistics Theorem](../articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.html); [Bogoliubov Transformations](../articles_physics/bogoliubov-transformations-in-biquaternionic-form.html); [The KMS Condition](../articles_physics/the-kms-condition-and-the-biquaternion-framework.html); [The Collapse of the Fock Space](../articles_physics/the-collapse-of-the-fock-space-one-history-in-place-of-a-superposition.html); [The Electrodynamic Thermodynamics](../articles_physics/the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html); [The Promotion of the Free Fields](../articles_physics/the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html); [The Quantisation Hub](../articles_physics/the-quantisation-hub-the-sixteen-articles-that-import-the-promotion.html); [The Lagrangian and the Second Quantisation](../articles_physics/the-lagrangian-and-the-second-quantisation.html); [The LSZ Reduction Formula](../articles_physics/the-lsz-reduction-formula-in-biquaternionic-form.html); [The S-Matrix in Biquaternionic Form](../articles_physics/the-s-matrix-in-biquaternionic-form.html). Internal: `articles_internal/internal-note-on-quantum-field-theory-in-the-corpus.md`; `articles_internal/Internal-summaries-physics/internal-summary-physics-of-the-biquaternion-universe-quantum-fields.md`.
