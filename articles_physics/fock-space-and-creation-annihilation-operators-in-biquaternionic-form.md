# __Fock Space and Creation/Annihilation Operators in Biquaternionic Form__

----> <a href="../articles_physics_simplified/fock-space-and-creation-annihilation-operators-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The two companion articles on canonical quantization each end by leaving the same object unspecified. *The Promotion of the Free Fields: Four Canonical Quantisations and Two Statistics* promotes the spinor-module representative of the biquaternion Dirac field to an operator-valued field, imposes the equal-time anticommutators, expands the field in the parent article's plane waves, builds the mode algebra, and obtains a Fock space — and then records that "the biquaternion Fock space" is not constructed. *Canonical Quantization of the Biquaternion Maxwell Field* does the same for the electromagnetic field by Gupta–Bleuler and records that whether there is a Fock space native to $\mathbb{B}$ is the subject of the planned companion article on the Fock space. This is that article.

Its question is exact: what does "Fock space and creation/annihilation operators in biquaternionic form" name? Three answers are available, they are not the same answer, and the article separates them at the outset.

1. **The transcription.** The mode operators supplied by the two quantizations generate a Fock space on a module over $\mathbb{B}$: the exterior algebra of the Dirac one-particle space, the symmetric algebra of the Maxwell polarization space. This part is standard, and the parents already carry it out. It is restated here only far enough to ask where its objects live.

2. **The finite-dimensional core.** The part of the construction that is genuinely an object of $\mathbb{B}$ itself. Here the article has a sharp result. The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ is, exactly, the operator algebra of **one fermionic mode**: it contains raising and lowering operators satisfying $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ and $\vec\Pi_{\mathrm{nil},+-}^2=\vec\Pi_{\mathrm{nil},-+}^2=0$, the number operator is an idempotent of the form $\tfrac12(e_t-i\vec u_{\mathrm r})$ with $\vec u_{\mathrm r}$ the state's own unit pure axis, and the fermion-parity grading is realized inside the algebra as conjugation by a Hermitian element. The identification is the oscillator article's two-level truncation, read for what it is rather than for what it fails to be.

3. **The gap.** There is **no Fock space in $\mathbb{B}$.** The Fock space of a single mode is the two-dimensional fundamental module of $\mathbb{B}$: a module over the algebra, not a subset of it, so it is not a subalgebra in the sense of a state space. Its **carrier** is another matter: the left ideal $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ that the module is read on is closed under the product and is a subalgebra, with a degenerate product and no unit ($e_t\notin S_+$). What fails for a Fock space is not closure but multiplicativity: the Fock degree is not the algebra's product, and the star takes $S_+$ out of itself. Beyond one mode the carrier fails as well — the Fock space of two modes already has dimension four while the operator algebra of two modes has dimension sixteen — and the Fock space of a field is infinite-dimensional. The phrase "biquaternion Fock space" therefore cannot mean a Fock space inside the algebra. It has to mean a Fock space built from a $\mathbb{B}$-module, and that is what the parents construct. The title of this article promises a Fock space in biquaternionic form; what the framework contains is one mode of one, inside $\mathbb{B}$, with everything beyond it built the standard way on the outside.

The remaining obstruction is the bosonic one, and it is parallel to the fermionic result. One bosonic mode requires $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$. No such pair exists in $\mathbb{B}$: the scalar part of a commutator vanishes while $2\,\mathrm{Sc}(e_t)=2$, so the only relation of the form $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=c\,e_t$ that can hold in $\mathbb{B}$ has $c=0$. The finite-dimensional algebra carries the fermionic canonical relation exactly and the bosonic canonical relation not at all. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), makes this the reason its superposition hypothesis is an import: what is quantum is the excitation content, and the finite core supplies one fermionic mode and no bosonic one. The Maxwell Fock space is consequently a standard construction on an imported module, and the framework adds nothing to it beyond the notation.

## Fock Space and Its Operator Algebra

The standard construction, fixed once so that the biquaternion question can be posed against it, is the following.

A one-particle space $\mathcal{H}_1$ is a complex vector space with a Hermitian form, positive definite in the standard case; for a field it is the space of positive-frequency solutions of the one-particle equation. The **Fock space** is the direct sum of the tensor powers of $\mathcal{H}_1$ projected onto the symmetry type selected by the statistics,

$$
\mathcal{F}=\bigoplus_{n\ge0}\Big(\mathcal{H}_1^{\otimes n}\Big)_{\pm},
$$

the antisymmetric projection for fermions and the symmetric projection for bosons. The vacuum module vector $e_0$ spans the $n=0$ term. **Creation and annihilation operators** $a_{\mathrm{fop},i}^{\dagger},a_{\mathrm{fop},i}$ raise and lower the degree, and their brackets are the canonical ones,

$$
\{a_{\mathrm{fop},i},a_{\mathrm{fop},j}^{\dagger}\}=\delta_{ij},\qquad
[a_{\mathrm{fop},i},a_{\mathrm{fop},j}^{\dagger}]=\delta_{ij},
$$

for fermions and bosons respectively, with all other brackets vanishing. The **number operator** is

$$
N=\sum_ia_{\mathrm{fop},i}^{\dagger}a_{\mathrm{fop},i},
$$

with $[N,a_{\mathrm{fop},i}^{\dagger}]=+a_{\mathrm{fop},i}^{\dagger}$ and $[N,a_{\mathrm{fop},i}]=-a_{\mathrm{fop},i}$ in both cases. The Fock space is graded by $N$, with the occupation basis $e_{n_1,n_2,\dots}$ diagonalizing it; the fermionic occupation numbers are restricted to $n_i\in\{0,1\}$ by the vanishing of $(a_{\mathrm{fop},i}^{\dagger})^2$, itself a consequence of the anticommutation relations, which is the algebraic form of Pauli exclusion.

Two features of this construction govern everything below. First, the **statistics is carried by the bracket**, not by the Fock space: the symmetric and antisymmetric projections are consequences of $[\;,\;]$ or $\{\;,\;\}$. Second, the **operator algebra is generated by the modes**, and the Fock space is a module for that algebra. Both facts are standard; the second is what makes the biquaternion question sharper than it first appears, because $\mathbb{B}$ is finite-dimensional and the algebra generated by the modes of a field is not.

## The One-Particle Space and the Field Expansions

In the biquaternion framework the one-particle space is a module. The algebra $\mathbb{B}\cong M_2(\mathbb{C})$ has, up to equivalence, one nontrivial irreducible module, the two-dimensional complex **spinor module** on which it acts by matrix multiplication; the isomorphism $\mathbb{B}\cong\mathrm{End}(\mathbb{C}^2)$ of the algebraic-representations article is exactly this statement. The one-particle space of the Dirac field is a module of this type: at each momentum the positive-frequency solutions span a two-dimensional complex space, the antiparticle branch is a second copy, and the full one-particle space is the completion of the solution space over all momenta. The many-particle space is its **antisymmetric tensor algebra**, as the Dirac quantization article establishes.

The Maxwell case is the same in structure and different in statistics. The one-particle space at each momentum is the four-dimensional polarization space, carrying the indefinite form $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ inherited from the covariant treatment, and the Fock space is its **symmetric** algebra. The Fock space built on all four polarizations has indefinite norm; the physical subspace selected by the subsidiary condition $(a_{\mathrm{fop},0}-a_{\mathrm{fop},3})v_\Xi=0$ on the module vector $v_\Xi$ (for momentum along the parent's third coordinate vector $\vec e_z$ — a frame choice of that article, made once there and not a direction of the algebra) has positive-semidefinite norm, positive-definite on the quotient by its zero-norm states, and carries exactly the two transverse polarizations. The parent article gives the mode expansion, the commutators and the polarization sum; none of it is repeated here.

The structural point is the same for both:

> The one-particle space is a module over $\mathbb{B}$; the Fock space is an algebra built from that module. Neither is a subalgebra of $\mathbb{B}$.

This is the sense in which the parents already construct a biquaternionic Fock space, and it is also the sense in which they do not: the Fock space is not an object of the algebra, only a construction that starts from one of its modules.

## Creation and Annihilation Operators from the Two Quantizations

We collect the mode operators that the parents supply, because the rest of the article asks which of them can be elements of $\mathbb{B}$.

**Fermionic (Dirac).** The field expands as

$$
\tilde{Ξ}_{\mathrm{fop}}(x)=\int\!\frac{d^3p}{h^{3}}A_{\vec p}\sum_{r=1}^{2}
\Big[a_{\mathrm{fop},r}(\vec p)w^{(r)}(\vec p)\exp(-i\theta_{\mathrm{pwp}})
+b_{\mathrm{fop},r}^{\dagger}(\vec p)v^{(r)}(\vec p)\exp(+i\theta_{\mathrm{pwp}})\Big],
$$

where $A_{\vec p}^{2}=\frac{1}{4\pi E_{\vec p}}$, a length: the mode amplitude is named through its square, because a root of the mode energy is a half power of the base units.

Here $\theta_{\mathrm{pwp}}:=2\pi p\cdot x=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

with $a_{\mathrm{fop},r}$ annihilating particles and $b_{\mathrm{fop},r}$ annihilating antiparticles. The mode algebra is

$$
\{a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec p^{\,\prime})\}
=\{b_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},s}^{\dagger}(2\pi\vec\nu_\Phi)\}
=h^{3}\delta_{rs}\delta^{(3)}(\vec p-\vec p^{\,\prime}),
$$

with all other anticommutators vanishing. The particle number, the antiparticle number, the total number of quanta and the electric charge are

$$
N_a=\sum_r\int\!\frac{d^3p}{h^{3}}a_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r},\qquad
N_b=\sum_r\int\!\frac{d^3p}{h^{3}}b_{\mathrm{fop},r}^{\dagger}b_{\mathrm{fop},r},\qquad
F=N_a+N_b,\qquad
Ϙ_{\mathrm{fop}}=N_a-N_b,
$$

and Pauli exclusion is the algebraic identity $(a_{\mathrm{fop},r}^{\dagger}(\vec p))^2=0$. Here $Ϙ_{\mathrm{fop}}=N_a-N_b$ is the conserved fermion number (the corpus's $\mathrm{U}(1)$ charge), while $F=N_a+N_b$ is the **total number of quanta**, whose parity is the Dirac article's fermion parity $(-1)^F$; the two agree modulo 2, which is why the parity can be written with either. The notation $Ϙ_{\mathrm{fop}}$ is the Dirac quantization article's; $F$ is introduced here.

**Bosonic (Maxwell).** The potential expands in four polarizations with

$$
\big[a_{\mathrm{fop},r}(\vec\nu_\Phi),a_{\mathrm{fop},s}^{\dagger}(\vec\nu_2)\big]
=\sigma_{\mathrm{met},r}\,\delta_{rs}\,\delta^{(3)}(\vec\nu_\Phi-\vec\nu_2),
\qquad
(\sigma_{\mathrm{met},0},\sigma_{\mathrm{met},1},\sigma_{\mathrm{met},2},\sigma_{\mathrm{met},3})=(-1,+1,+1,+1),
$$

and all other commutators vanishing. The timelike mode has negative norm; the physical subspace is defined by the subsidiary condition and carries the two transverse polarizations with positive norm. The physical photon number is the transverse sum

$$
N_\gamma=\sum_{k=1}^{2}\int\!d^{3}\nu_{\Phi}a_{\mathrm{fop},k}^{\dagger} a_{\mathrm{fop},k},
$$

which is non-negative on the physical subspace. The negative-norm states that the timelike mode builds are removed by the subsidiary condition; on the physical subspace the number operator is the transverse sum above.

None of the operators in this section is new. They are displayed together for one reason: every one of them acts on a module or on a Fock space built from a module, and the question "in biquaternionic form" is the question of which of them, if any, is an element of $\mathbb{B}$.

## The Number Operator and the Born Rule

For a single mode the number operator meets the framework's Born rule, and this is the one place where the Fock construction and the informational sector touch directly. An element of $\mathbb{B}_{\Psi}$ is Hermitian; $N=a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$ is Hermitian; and for a positive state $\tilde{Ϛ}_{\Psi}\in\mathbb{B}_{\Psi}$ normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (trace one in the image), the normalised Hermitian form, read as the pairing formula, gives

$$
\langle N\rangle_{\tilde{Ϛ}_{\Psi}}=\frac{\langle\tilde{Ϛ}_{\Psi},N\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}=\frac{\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\,N^{*})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}=\frac{\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\,N)}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})},\qquad\text{with scalar-part reading } \frac{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\,N^{*})}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}=\frac{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\,N)}{2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi})},
$$

the star being inert on $\mathbb{B}_{\Psi}$ and the unstarred trace real and non-negative because $N\ge0$. For one fermionic mode, whose explicit realization is given in the next section, $N$ is an **idempotent** rather than a counting operator: its spectrum is $\{0,1\}$, and $N^2=N$ is the algebraic statement that a mode is either empty or occupied. The pairing formula then returns the occupation probability of the mode, which is the Born rule for the two-valued observable "is the mode occupied". For a field, $N$ acts on an infinite-dimensional Fock space and is not an element of $\mathbb{B}$; the pairing formula applies to its finite-dimensional truncations only. The distinction is the same one the whole article turns on, and it is visible here in the simplest possible object.

## Three Gradings

The word "grading" is used in this corpus for three different structures, and they must not be conflated. The exercise article on the non-relativistic limit already warns that the Foldy–Wouthuysen grading by $\beta$ is not the $\mathbb{B}_{\Psi}/\mathbb{B}_{\Phi}$ grading by ${}^{*}$; a third grading, the fermion parity, is a third thing again.

**1. The fixed-point splitting.** The decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ is the $\pm1$ eigenspace splitting of the Hermitian conjugation ${}^{*}$. It is a splitting of $\mathbb{B}$ as a real vector space, and it is **not an algebra grading**: the product of two Hermitian elements need not be Hermitian. The smallest counterexample is the one the informational-space article uses to show that $\mathbb{B}_{\Psi}$ is not a subalgebra,

$$
(i\vec e_x)(i\vec e_y)=i^2\vec e_x\vec e_y=-\vec e_z\in\mathbb{B}_{\Phi},
$$

whereas a grading would require $\mathbb{B}_{\Psi}\cdot\mathbb{B}_{\Psi}\subseteq\mathbb{B}_{\Psi}$. What the splitting *does* grade is the **symmetrized** product: for $\tilde Q_1,\tilde Q_2$ Hermitian the anticommutator $\{\tilde Q_1,\tilde Q_2\}$ is Hermitian, for $\tilde Q_1,\tilde Q_2$ anti-Hermitian it is Hermitian, and for one of each it is anti-Hermitian, so that $\mathbb{B}$ is $\mathbb{Z}/2$-graded as a Jordan algebra by the splitting and not as an associative one. This was checked on random elements of each subspace and is recorded because "the $\mathbb{B}_{\Psi}/\mathbb{B}_{\Phi}$ grading" is a phrase the corpus uses loosely.

**2. The number grading.** The Fock space is $\mathbb{N}$-graded by total particle number, with $N$ the degree operator. For fermions the degree is bounded per mode by Pauli exclusion; for bosons it is unbounded. This grading lives on the Fock space, never on $\mathbb{B}$.

**3. The parity grading.** The fermion parity $(-1)^F$ makes the **operator algebra** $\mathbb{Z}/2$-graded: it is $+1$ on states of even total fermion number and $-1$ on states of odd total fermion number, and

$$
(-1)^Fa_{\mathrm{fop}}\,(-1)^F=-a_{\mathrm{fop}},\qquad
(-1)^F\widetilde\Pi_{\mathrm{id},++}=\widetilde\Pi_{\mathrm{id},++} .
$$

The operators split into an even part commuting with $(-1)^F$ and an odd part anticommuting with it, and "fermionic operators anticommute" is precisely the statement that the algebra is graded-commutative. The Dirac quantization article supplies this grading on the mode algebra and records that embedding it in $\mathbb{B}$ is not done. The next section does the one case where it can be done.

The three structures are distinct in every case. The parity grading is an algebra grading; the sector splitting is not, though it grades the symmetrized product; the number grading is a grading of the state space by a non-negative integer. The grading of the ambient Clifford algebra that carries the parity, with the twist as the conjugation by the volume element and the composition of two odd steps, is *The Grading, Fermion Parity and the Two Sectors in Biquaternionic Form*; the graded bracket and the odd extension of the algebra are *The Superalgebra Reading and the Odd Extension in Biquaternionic Form*.

## Three Objects Called "an Excitation", and Their Three Homes

**"An excitation and its state" packs three different objects into one phrase, and every sector question becomes answerable only after they are separated.** The separation is a table, and the table is the point: the objects are not the same kind of thing, so they cannot share an algebraic home.

| object | definition | algebraic home |
|---|---|---|
| **mode function** | a definite solution $w^{(r)}(\vec p)\exp(-i\theta_{\mathrm{pwp}})$ | the spinor module $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ for the Dirac field; the vector space $\mathrm{Vect}(\mathbb{B}_{\Phi})$ for a Maxwell polarisation |
| **excitation operator** | $\vec\Pi_{\mathrm{nil},-+}$, equivalently $a_{\mathrm{fop},r}^{\dagger}(\vec p)$ | **neither** $\mathbb{B}_{\Psi}$ nor $\mathbb{B}_{\Phi}$, and **not Hermitian** |
| **occupation state** | the module vector $e_n$ and its state $\tilde\rho_n$, or the density matrix $\tilde\varpi_{\Psi}$ | the module for a module vector; $\mathbb{B}_{\Psi}$ for the density matrix of one fermionic mode |

**The middle row is the one that is usually misplaced.** The creation operator is not an element of the algebra, and its failure to be Hermitian is not a defect of the construction: it is a *raising* operator, and the algebra's Hermitian elements are observables. **A question of the form "which sector does the excitation live in" has no single answer, because the excitation is the one object of the three that is not in a sector at all** — it is a map between sectors, and maps are not points.

**And the third row is why the informational articles need the first.** A density matrix lives in the algebra, a module vector lives in the module, and a mode function lives in a *definite* solution's space; **the three are related by construction and not by identity**, so a computation that silently substitutes one for another is answering a different question. This is the same separation the informational sector's articles rely on when they ask what a state knows and what an operator does.

## What the Algebra Itself Hosts: One Fermionic Mode

We now ask the question the article is named for in its sharpest finite-dimensional form: which creation and annihilation operators are elements of $\mathbb{B}$?

### The Capacity of the Algebra

The algebra $\mathbb{B}$ has complex dimension four. A fermionic mode is a pair $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}$ satisfying the canonical anticommutation relations

$$
\{a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\}=e_t,\qquad (a_{\mathrm{fop}})^2=0,\qquad (a_{\mathrm{fop}}^{\dagger})^2=0 .
$$

The algebra these generate is the one-mode canonical anticommutation (CAR) algebra, which is $M_2(\mathbb{C})$: using $(a_{\mathrm{fop}})^2=(a_{\mathrm{fop}}^{\dagger})^2=0$ the only monomials are $e_t,a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger},a_{\mathrm{fop}}^{\dagger}a_{\mathrm{fop}}$, and a nonzero mode generates this four-dimensional simple algebra faithfully. Its complex dimension is four, equal to $\dim_\mathbb{C}\mathbb{B}$, so the one-mode algebra is all of $\mathbb{B}$. Conversely, $m$ independent fermionic modes generate the algebra $\mathrm{Cl}(2m)\cong M_{2^m}(\mathbb{C})$ of complex dimension $4^m$, which for $m\ge2$ exceeds four. The conclusion is a dimension count and is therefore exact:

> Up to the automorphisms of the algebra, $\mathbb{B}$ carries exactly **one** fermionic mode, and it is the whole algebra.

For $m=1$, $\dim_\mathbb{C}M_2(\mathbb{C})=4=\dim_\mathbb{C}\mathbb{B}$; for $m=2$ the operator algebra is $M_4(\mathbb{C})$, dimension sixteen, and there is no room for it. No algebra of two fermionic modes is a subalgebra of $\mathbb{B}$. A Fock space is in any case a state space rather than an operator algebra, so the statement "the Fock space is in $\mathbb{B}$" can only mean that the state space is the fundamental module and the operators on it lie in the algebra — which is what happens for one mode and fails for two.

**The state space is a second count, and it fails for a different reason.** The count above is the operator algebra's: $4^{m}\le4$ forces $m\le1$. The state-space count is done separately, and it gives one more step before it fails. The one-mode state space is $S_+$, the carrier of the previous section, which fits; the **two**-mode Fock space $\Lambda^{\bullet}\mathbb{C}^{2}$ has complex dimension four, exactly $\dim_{\mathbb C}\mathbb{B}$, so dimension alone does not exclude it. What excludes it is structure: a four-dimensional subalgebra of $M_2(\mathbb{C})$ is $M_2(\mathbb{C})$, and the exterior algebra on two generators is not simple, so no algebra isomorphism can match them. The Fock space and $\mathbb{B}$ are isomorphic **as vector spaces** and not as algebras, and it is the symbol map that carries the vector-space isomorphism — linear, not multiplicative. **Two counts, two failures: the operator algebra's by dimension, the state space's by non-simplicity.**

### The Explicit Operators

**The axis, and why this one.** A ladder is written against a declared axis, and the axis is supplied by the situation and not by the algebra. For the one mode the selector is the mode's own spin axis: the vacuum rung is the state of definite spin along the axis on which the mode is prepared, and that axis is the quantisation axis of the apparatus that prepares or analyses it. It is written $\vec u_{\mathrm r}$, one declared real unit pure element, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$ with $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction, the ordered pair is the orientation bit. Nothing in the algebra selects $\vec u_{\mathrm r}$ — a rotation of it is an automorphism and carries every identity below with it — and that is why the axis is a datum of the physical situation and is declared once. The coordinate choice $\vec u_{\mathrm r}=\vec e_z$ is the worked example at the end of this section, and it is an example and not the law. The axis, its completion, the four Hermitian units they fix and the proof that every oriented orthonormal basis does the same work are stated for their own sake in [the chosen axis](../articles_maths/the-chosen-axis-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), and the passage from the one axis to the two bases is stated once in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction.html).

The single mode is already in the corpus. The harmonic oscillator article constructs the two-level truncation of a mode,

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2}),\qquad
\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tfrac12(e_t-i\vec u_{\mathrm r}),
$$

which is the axis labelling with its signs: $\vec\Pi_{\mathrm{nil},+-}$ is the annihilator, $\vec\Pi_{\mathrm{nil},-+}$ the creator, and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$. The pair is printed here in the representative of the conventions; [the chosen axis](../articles_maths/the-chosen-axis-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html) prints the same two corners as $\tfrac12(\pm\vec u_{\mathrm r1}+i\vec u_{\mathrm r2})$, there $\vec\Pi_{\mathrm{nil},+-}$ being $-i$ times the one here and $\vec\Pi_{\mathrm{nil},-+}$ being $+i$ times it, the two frame phases opposite; the products, the star exchange and the four identity displays below are the same in both, and no result depends on the phase.

and the oscillator article reads them as an unfaithful truncation of a **bosonic** oscillator: the commutator is $[\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}]=i\vec u_{\mathrm r}\ne e_t$, which is a failure of the bosonic canonical relation. That interpretation is correct, and nothing here contradicts it. Asked the fermionic question instead, the same operators answer exactly. Direct computation gives

$$
\boxed{\;\vec\Pi_{\mathrm{nil},+-}^2=0,\qquad (\vec\Pi_{\mathrm{nil},-+})^2=0,\qquad
\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t,\qquad
\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}\;}
$$

so the truncated ladder satisfies the **fermionic** canonical anticommutation relations with no truncation error at all. The operators are the angular-momentum article's spin ladder up to the factor $\frac{1}{2\pi}$, $\tilde S_{\Psi,+}=\frac{1}{2\pi}\vec\Pi_{\mathrm{nil},+-}$ at the axis — the frame print of the same element is $\frac{1}{4\pi}(i\vec e_x-\vec e_y)$ —; the annihilation and creation operators of the single mode are the spin-raising and spin-lowering operators of the informational sector. Under the isomorphism $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ they have the images

$$
\mathsf{M}_2(\vec\Pi_{\mathrm{nil},+-})=E_{01},\qquad
\mathsf{M}_2(\vec\Pi_{\mathrm{nil},-+})=E_{10},\qquad
\mathsf{M}_2(\tilde\Pi_{\mathrm{id},--})=E_{11},\qquad
\mathsf{M}_2(i\vec u_{\mathrm r})=\operatorname{diag}(1,-1),
$$

where $E_{ij}$ is the matrix unit with entry $1$ in row $i$ and column $j$, corresponding to the two rays $e_0,e_1$ of the module at the declared axis: the single-mode module is coordinatised by that axis, so the axis unit is diagonal in it by construction and the array is a display of the module and not a datum of the algebra.

**The worked example.** Take the axis $\vec u_{\mathrm r}=\vec e_z$, the third vector of the coordinate frame, with the completion $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$; nothing above depends on the choice, since a rotation of $\vec u_{\mathrm r}$ is an automorphism of the algebra and carries the four identities with it. In this frame the truncation reads

$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y),\qquad
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z),\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z),\qquad
\mathsf{M}_2(i\vec e_z)=\sigma_3,
$$

which is the form the text above used before the axis was declared, and which is now one labelled point of the two-sphere of choices.

Three consequences follow at once, all of them recomputed above.

- **The Fock space is the fundamental module, and its carrier is a subalgebra.** The single-mode Fock space is the two-dimensional spinor module $\mathbb{C}^2$, on which $\mathbb{B}=\mathrm{End}(\mathbb{C}^2)$ acts irreducibly. The vacuum and the occupied state are its two rays; their idempotents are $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec u_{\mathrm r})$ and $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$, the two associated with the root of $+1$ $i\vec u_{\mathrm r}$ since $(i\vec u_{\mathrm r})^2=e_t$. The number operator of a single fermionic mode is a pure-state idempotent of the informational sector, and the state's own spin axis is the axis of that idempotent: the vacuum is spin up along $\vec u_{\mathrm r}$ and the occupied rung spin down. The left ideal $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, on which the module is read, is closed under the product and is a subalgebra — but $e_t\notin S_+$, and the star sends $\vec\Pi_{\mathrm{nil},-+}$ out of $S_+$ — so the truncation is a subalgebra and not a star-subalgebra, which is what caps the ladder at one rung.
- **The grading is an element of the algebra.** Fermion parity for one mode is

$$
\boxed{\;(-1)^F=e_t-2\tilde\Pi_{\mathrm{id},--}=i\vec u_{\mathrm r}\;}
$$

which is Hermitian, squares to $e_t$, and satisfies $(-1)^F\vec\Pi_{\mathrm{nil},+-}(-1)^F=-\vec\Pi_{\mathrm{nil},+-}$ and $(-1)^F\tilde\Pi_{\mathrm{id},--}(-1)^F=\tilde\Pi_{\mathrm{id},--}$. The parity is the axis, and it is the axis because the two rungs are its two eigenvalues: a parity is a $\mathbb{Z}/2$ of the state space, and the state space is coordinatised by the axis the rungs were prepared on. The $\mathbb{Z}/2$ grading the Dirac quantization article had to impose on the mode algebra is, for one mode, realized **inside** $\mathbb{B}$: it is the inner automorphism by the Hermitian involution $(-1)^F\in\mathbb{B}_{\Psi}$, and its odd subspace is the two-complex-dimensional span of the ladder and its adjoint.
- **The axis is not unique, and the grading is not either.** For any unit pure quaternion $\vec u_{\mathrm r}$ the element $i\vec u_{\mathrm r}$ is Hermitian, squares to $e_t$, and defines a grading whose odd part consists of the ladder operators in the corresponding plane, with $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$. The family is parametrised by the unit pure quaternions, that is, by a two-sphere, with $\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$ giving the same grading. **The two-sphere is the Bloch sphere of the one-mode state space**, so the axis of the idempotent is not an external convention laid on the algebra: it is the state's own Bloch vector, carried by the state. What the algebra does not do is single out one point of that sphere; what the physics does is prepare one. This was checked on $\vec u_{\mathrm r}=(\vec e_x+\vec e_y+\vec e_z)/\sqrt3$ and at $\vec u_{\mathrm r}=\vec e_z$, and the two are the same construction at two points.

### What the Creation Operator Creates

**The pair is a creator and an annihilator of one occupation quantum. The creator moves the vacuum rung to the occupied rung; it creates neither a particle with quantum numbers nor a second nilpotent.**

The matrix images fix which is which, because the module fixes them:

| operator | matrix image | action | role |
|---|---|---|---|
| $\vec\Pi_{\mathrm{nil},-+}$ | $E_{10}$ | $\vec\Pi_{\mathrm{nil},-+}\widetilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},-+}\widetilde\Pi_{\mathrm{id},--}=0$ | creator |
| $\vec\Pi_{\mathrm{nil},+-}$ | $E_{01}$ | $\vec\Pi_{\mathrm{nil},+-}\widetilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},+-}\widetilde\Pi_{\mathrm{id},++}=0$ | annihilator |

The order of the product names the rung:

$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},
\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}.
$$

Read from the right, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$ annihilates and then creates, and it is the number operator $\tilde\Pi_{\mathrm{id},--}$; the reverse creates and then annihilates, and it is the vacuum projector $\tilde\Pi_{\mathrm{id},++}$. The two rungs are the two orderings, and the anticommutator is their sum.

**What is created.** One occupation quantum of the mode: the ray changes from $\widetilde\Pi_{\mathrm{id},++}$ to $\widetilde\Pi_{\mathrm{id},--}$. The created object is a state in the fundamental module $S=\mathbb{C}^2$, not an element of $\mathbb{B}$. The nilpotent is the operator; the state is what it acts on. In particular the creator does not create a new nilpotent, and it does not create a second mode — the dimension count of §*The Capacity of the Algebra* forbids that.

Nor does it create a particle with momentum, mass or charge. Momentum and spin are labels of the mode once the mode is embedded in a field: $a_{\mathrm{fop},r}^{\dagger}(\vec p)$ creates a fermion of momentum $\vec p$ and spin $r$, and $b_{\mathrm{fop},r}^{\dagger}(\vec p)$ the antifermion, as in §*The One-Particle Space and the Field Expansions*. Mass is a parameter of the field, and charge is the fermion number $N_a-N_b$. The algebra supplies the occupation slot; the field supplies the rest. The one label the algebra itself carries is the two-valued rung.

**The star and the name.** The word "creator" is fixed by the choice of vacuum rung, not by the star. At the declared axis $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}^{*}$, the vacuum is $\tilde\Pi_{\mathrm{id},++}$, and the creator is the adjoint of the annihilator. Under the reciprocal rescaling of §*The Decomposition Into Corners*, $\vec\Pi_{\mathrm{nil},+-}\mapsto\mu\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\mapsto\mu^{-1}\vec\Pi_{\mathrm{nil},-+}$, the two rungs and the number operator are unchanged, and the creator still maps the vacuum ray to the occupied ray, now with the scalar: $\vec\Pi_{\mathrm{nil},-+}\widetilde\Pi_{\mathrm{id},++}=\mu^{-1}\vec\Pi_{\mathrm{nil},-+}$. But $\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},+-}^{*}$ survives only for $|\mu|=1$. For other $\mu$ the two elements still span the two mixed corners and still multiply to the two rungs, but $\vec\Pi_{\mathrm{nil},-+}$ is not the adjoint of $\vec\Pi_{\mathrm{nil},+-}$: the adjoint is $|\mu|^2\vec\Pi_{\mathrm{nil},-+}$, the same corner with a different normalisation. The pair is conjugate up to the positive scale $|\mu|^2$, which equals one exactly for $|\mu|=1$. The rungs remain Hermitian throughout this rescaling; it is the ladder that loses its conjugation.

**The spin and the name.** The same two matrix units are the spin ladder, read the other way. The corpus writes $\tilde S_{\Psi,+}=\frac{1}{2\pi}\,\vec\Pi_{\mathrm{nil},+-}$ and $\tilde S_{\Psi,-}=\frac{1}{2\pi}\,\vec\Pi_{\mathrm{nil},-+}$ for the ladder at the declared axis, so $\vec\Pi_{\mathrm{nil},+-}$ raises the spin and $\vec\Pi_{\mathrm{nil},-+}$ lowers it. Since the vacuum idempotent $\widetilde\Pi_{\mathrm{id},++}$ is the $+1$ eigenstate of $\mathsf{M}_2(i\vec u_{\mathrm r})=\operatorname{diag}(1,-1)$, the Fock vacuum is the top spin rung, and the spin-raising operator is the fermion annihilation operator. Neither name is more physical than the other: they are the same ladder read from opposite ends.

**One square-zero that is not a mode.** The BRST charge also squares to zero, but it is a differential: it shifts ghost number, creates no particle, has no vacuum idempotent, and pairs with no identity. Its content is the cohomology $\ker Q/\mathrm{im}\,Q$. The construction and that contrast are *BRST Symmetry in Biquaternionic Form*, §*Ghost Number, the BRST Charge, and Cohomology*. The equation $X^2=0$ alone does not make $X$ a creator. What makes it one is the pair, the two rungs and the module.

### What the Capacity Statement Does and Does Not Say

It does say that the fermionic canonical anticommutation relations, the one-mode number operator, the vacuum idempotent, and the fermion-parity grading all exist as elements of $\mathbb{B}$, and that this is forced by the dimension count rather than chosen: one mode saturates the algebra, so every other choice of a single mode is equivalent, and no second mode can be added.

It does not say that the framework **derives** fermionic statistics, or statistics at all. The anticommutation relations are imposed on $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$; the identification exhibits a realization, not a derivation. Whether the framework selects the fermionic structure, or merely happens to have the dimension that hosts one fermionic mode, is the open question of the article and is recorded as such in the closing section. The dimension coincidence $4=4$ is exact but it is a coincidence of dimensions until something more is said.

## The Bosonic Case

A bosonic mode is a pair satisfying $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$. In a finite-dimensional algebra this is impossible for a reason that does not depend on $\mathbb{B}$. A canonical commutator would have to be a central scalar, $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=c\,e_t$; but the scalar part of a commutator vanishes, so

$$
\boxed{\;0=2\,\mathrm{Sc}\big([a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]\big)=c\,2\,\mathrm{Sc}(e_t)=2c\;}
$$

and hence $c=0$. The reduction $2\,\mathrm{Sc}(e_t)=2$ is what makes the right-hand side nonzero, and it is the only central scalar available: the centre of $\mathbb{B}=M_2(\mathbb{C})$ is exactly the complex span of $e_t$, so there is no other candidate for a canonical commutator. The oscillator article reaches the same conclusion through the scalar part of the bracket of two Hermitian elements; the trace argument is the stronger statement, because it rules out any finite-dimensional realization of the Heisenberg pair at all.

The consequence for the framework is worth stating plainly. The Maxwell quantization's Fock space is the symmetric algebra of a module, and its creation and annihilation operators are **not** elements of $\mathbb{B}$: they are elements of the Weyl algebra of the polarization space, which is infinite-dimensional, or of a specific finite truncation of it. The framework contributes to that construction the module on which it is built and the notation in which the polarization sum is written; it contributes no ladder algebra of its own, because it has none to contribute. The indefinite metric, the subsidiary condition and the physical-subspace quotient are imported, exactly as the Maxwell article records. The bosonic case is therefore not the fermionic case with a sign changed; it is a case in which the finite-dimensional algebra has no native structure at all.

## Fermionic Versus Bosonic in the Framework

| | Fermionic | Bosonic |
|---|---|---|
| Canonical bracket | $\{a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}\}=e_t$ | $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$ |
| Realizable in $\mathbb{B}$? | Yes, exactly one mode | No, not one mode |
| Mode operator algebra | $\mathrm{Cl}(2)\cong M_2(\mathbb{C})=\mathbb{B}$ | Weyl algebra, infinite-dimensional |
| Single-mode Fock space | fundamental module $\mathbb{C}^2$ | $\ell^2(\mathbb{N})$ |
| Field Fock space | antisymmetric algebra of the module | symmetric algebra of the module |
| Number operator | idempotent for one mode; spectrum $\{0,1\}$ | unbounded spectrum; not in $\mathbb{B}$ |
| $\mathbb{Z}/2$ parity grading | nontrivial; an element of $\mathbb{B}$ for one mode | exists on the Fock space, but the modes commute and no anticommutation is imposed |
| What $\mathbb{B}$ supplies | the whole one-mode algebra | the module, and nothing algebraic |

The table's last row is the article's finding in one line. The statistics is carried by the (anti)commutation rule — the Dirac article states this for the mode algebra — and the KMS article reaches the same point from the thermal side, where the statistics enters through the time-ordered correlation functions and the $\mathbb{Z}/2$ grading of the operator algebra rather than through the bracket of the mode operators itself. The finite-dimensional algebra can carry the fermionic bracket for a single mode and cannot carry the bosonic bracket for any mode. The asymmetry is not a preference of the framework for fermions. It is the finite dimension of $\mathbb{B}$ acting on a dimension count and a trace identity, and it disappears as soon as the construction moves to the infinite-dimensional module where the fields actually live, where both the exterior and the symmetric algebra are available on the same footing.

## Why There Is No Sea: the Anticommutator, the Constant, and the Relabelling

**The hole is a picture of an operation, and the operation can be stated without the picture.** The one-particle algebra of this article has no room for an infinite occupied set: its Fock space is built from the algebra's own finite-dimensional core, and a "filled sea" is an occupation of every negative-branch mode. **The corpus can therefore say exactly what the sea is — a normal-ordering constant together with a relabelling — and can say, with equal exactness, that it never needs to fill anything.**

**The instability, and what removes it.** Write the second-quantised energy with commuting modes and it is

$$
H=\sum_{\vec p}E_{\vec p}\bigl(a^{\dagger}_{\vec p}a_{\vec p}-b^{\dagger}_{\vec p}b_{\vec p}\bigr),
$$

**unbounded below, with no stable vacuum.** Anticommuting them fixes the sign of the second term, and the same display then reads as an energy in which the $b$-modes carry positive energy — which is the hole's relabelling performed by the algebra rather than by a postulate about an unobservable filling. **So the content of hole theory is the anticommutator, and the "sea" is what the anticommutator's effect looks like when it is drawn.**

**The infinity is a constant, and the corpus can name it.** It does not sit in the one-particle structure at all; it appears only when the field is quantised:

$$
E_0=-2V\!\int\!\frac{d^{3}p}{h^{3}}E_{\vec p},
$$

removed by the standard prescription and correctly described as **an ultraviolet feature of the free field**. **That is the whole of the "infinite charge of the sea": a zero-point sum, not a reservoir.** The corpus's added question — whether the biquaternion structure singles out a distinguished regularisation, or gives $E_0$ a geometric meaning — is answered in the negative: the algebra supplies the grading and the sign, and supplies nothing that fixes a cutoff.

**The relabelling has a field-level form, and it is the conjugation already in the corpus.** The map that turns a negative-energy electron into a positive-energy positron is charge conjugation, and on the biquaternion field it is the anti-linear involution

$$
F_{\mathrm{pos}}=\overline{F_{\mathrm{el}}},
$$

with the bar the coefficient conjugation — the same object the antilinear-structure article keeps apart from the algebra's real structure $\flat$, acting here on the field rather than on the module.

**The framework-consistent reading, in one sentence each.** The two mass-shell branches are the two frequency solutions; charge conjugation is the real structure on the doubled module; the creation operators on the negative branch are the operator form of the sea; **the filled sea itself has no place in the one-particle algebra and there is no framework-natural reason to prefer it to the reinterpretation**; and the infinite vacuum charge is the normal-ordering constant, which the framework does not explain.

## What This Article Establishes and What It Does Not

**Established, and recomputed here.**

- The single fermionic mode is realized in $\mathbb{B}$ at a declared axis $\vec u_{\mathrm r}$: $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$ and $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ and are nilpotent, with $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ idempotent. The frame $\vec u_{\mathrm r}=\vec e_z$, $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$ is the worked example.
- The matrix model fixes the roles: $\mathsf{M}_2(\vec\Pi_{\mathrm{nil},+-})=E_{01}$ and $\mathsf{M}_2(\vec\Pi_{\mathrm{nil},-+})=E_{10}$, so $\vec\Pi_{\mathrm{nil},-+}$ creates the occupation rung and $\vec\Pi_{\mathrm{nil},+-}$ annihilates it, and the created object is a state in the module rather than an algebra element. The reciprocal rescaling preserves the rungs and the roles; it preserves adjointness only for $|\mu|=1$.
- The one-mode Fock space is the fundamental module of $\mathbb{B}$, and $\mathbb{B}$ is its endomorphism algebra; the carrier $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ is a subalgebra with a degenerate product and no unit, and it is not closed under the star.
- Fermion parity for one mode is the element $(-1)^F=i\vec u_{\mathrm r}\in\mathbb{B}_{\Psi}$, and conjugation by it is the $\mathbb{Z}/2$ grading; the grading is defined by the choice of a unit pure quaternion, a two-sphere of choices, and the chosen point is the state's own Bloch vector.
- The capacity of $\mathbb{B}$ is one fermionic mode: $m$ modes generate $M_{2^m}(\mathbb{C})$, of dimension $4^m$, which exceeds four for $m\ge2$.
- No bosonic mode exists in $\mathbb{B}$, by the vanishing scalar part of a commutator; the obstruction is the finite dimension, not the sector structure.
- The fixed-point splitting $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ is not an associative-algebra grading, though it grades the symmetrized product.

**Standard, and inherited from the parents.** The Fock-space construction, the exterior and symmetric algebras, the Dirac and Maxwell mode algebras, Pauli exclusion as $(a_{\mathrm{fop}}^{\dagger})^2=0$, the charge $Ϙ_{\mathrm{fop}}=N_a-N_b$, the Gupta–Bleuler subsidiary condition and the two transverse polarizations. None of this is rederived here and none of it depends on the biquaternion structure beyond the kinematical conventions.

**Open.**

- **Whether the one-mode identification is a coincidence, and of what.** Two questions, not one. *Is $\mathbb{B}$ the one-mode operator algebra?* Yes, exactly: $\mathbb{B}\cong M_2(\mathbb{C})$ by an isomorphism of algebras, and that is not a coincidence of dimensions. *Does the framework derive the fermionic statistics?* No: the anticommutator is imposed and checked, so the statistics is transcribed and not derived. The dimension coincidence that is exact and idle is the **two**-mode one, $\dim_{\mathbb C}\Lambda^{\bullet}\mathbb{C}^{2}=4=\dim_{\mathbb C}\mathbb{B}$; the two are isomorphic as vector spaces and not as algebras. Whether the framework singles out the fermionic canonical structure, or merely has room for one instance of it, is not decided here.
- **The biquaternion Fock space as such.** The article's answer is negative for the algebra: there is no Fock space inside $\mathbb{B}$, and for more than one mode there is not even the operator algebra. A construction native to $\mathbb{B}$ that is not the exterior or symmetric algebra of a module is not exhibited, and the parents' phrase "the biquaternion Fock space" remains uninstantiated beyond the one-mode case.
- **Embedding the field grading in $\mathbb{B}$.** The single-mode grading is an element of the algebra, $(-1)^F=i\vec u_{\mathrm r}$ at the declared axis; the field grading is a product over modes with their own axes, $\prod_{\mathrm{modes}}i\vec u_{\mathrm r,mode}$, and no element of the four-dimensional algebra represents it. For two modes the product is an element of $\mathbb{B}$ and still not the parity: $(i\vec u_1)(i\vec u_2)=-\vec u_1\vec u_2$ is a unit pure element, while the parity on the two-mode space is $\operatorname{diag}(1,-1,-1,1)$. Whether some other algebraic structure attached to $\mathbb{B}$ can, is open.
- **The spin–statistics theorem.** Whether this construction derives spin–statistics or only transcribes it is the subject of the dedicated companion article; nothing here decides it.
- **The vacuum energy and the empirical question.** Whether the algebra selects a regularization of the normal-ordering constant, and whether any of this yields a prediction distinguishing the framework from standard quantum field theory, remain open as in the parents.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the one the mode's ladder is written against, and the projection read is the occupation number.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The creation and annihilation operators of the biquaternion Dirac and Maxwell fields are the mode operators constructed in the two canonical-quantization articles; their Fock spaces are the exterior and symmetric algebras of the modules on which those operators act. Neither Fock space is an object of the algebra $\mathbb{B}$. The finite-dimensional part of the construction is exactly one fermionic mode: $\mathbb{B}\cong M_2(\mathbb{C})$ is the whole one-mode operator algebra, its Fock space is the fundamental module, its number operator $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ is an idempotent at the mode's declared spin axis, and its fermion parity $(-1)^F=i\vec u_{\mathrm r}$ is a Hermitian element whose conjugation is the $\mathbb{Z}/2$ grading. These are the oscillator article's truncated ladder operators; they satisfy the fermionic, not the bosonic, canonical relation.

The capacity is one mode and no more: $m$ fermionic modes generate $M_{2^m}(\mathbb{C})$ of dimension $4^m$, which leaves no room in a four-dimensional algebra as soon as $m\ge2$. The bosonic case is worse rather than analogous: no pair in $\mathbb{B}$ satisfies $[a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}]=e_t$, because the scalar part of a commutator vanishes, so the Maxwell ladder is not in the algebra at all. The statistics is carried by the bracket, and the framework's own algebra carries the fermionic bracket once. The creator is $\vec\Pi_{\mathrm{nil},-+}$: it creates one occupation quantum, the change of rung from $\widetilde\Pi_{\mathrm{id},++}$ to $\widetilde\Pi_{\mathrm{id},--}$, and it creates no particle with quantum numbers. Which element is called the creator is fixed by the vacuum rung, not by the star, and the same matrix units read as the spin ladder run the other way.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}$ | Material (anti-Hermitian) and informational (Hermitian) subspaces |
| $\mathbb{B}_{H}$ | Real-quaternion subspace |
| $2\,\mathrm{Sc}(\tilde{H}_{\Psi,1}\tilde{H}_{\Psi,2}^{*})$ | Scalar-part reading of the plain form; $2\,\mathrm{Sc}(e_t)=2$ |
| $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$, $\mathsf{M}_2(i)=iI_2$ | Isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$ |
| $\mathcal{H}_1$, $\mathcal{F}$ | One-particle space; Fock space |
| $a_{\mathrm{fop}},a_{\mathrm{fop}}^{\dagger}$ | Annihilation and creation operators (general) |
| $N=\sum_ia_{\mathrm{fop},i}^{\dagger}a_{\mathrm{fop},i}$ | Number operator |
| $a_{\mathrm{fop},r}(\vec p),b_{\mathrm{fop},r}(\vec p)$ | Dirac particle and antiparticle mode operators (parent's notation) |
| $F=N_a+N_b$, $Ϙ_{\mathrm{fop}}=N_a-N_b$ | Total number of quanta (parity $(-1)^F$), and fermion number (= electric charge) |
| $a_{\mathrm{fop},r}(\vec\nu_\Phi)$, $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$ | Maxwell mode operators and indefinite metric |
| $N_\gamma$ | Photon number (transverse sum) |
| $\vec u_{\mathrm r}$, $\vec u_{\mathrm r1}$, $\vec u_{\mathrm r2}$ | Declared spin axis and its ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$ |
| $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2})$ | Single-mode annihilation operator in $\mathbb{B}$ |
| $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ | Single-mode creation operator in $\mathbb{B}$ |
| $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec u_{\mathrm r})$ | Single-mode number operator (idempotent) |
| $(-1)^F=i\vec u_{\mathrm r}$ | Fermion parity (single mode); conjugation is the $\mathbb{Z}/2$ grading |
| $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ | Canonical anticommutator, realized in $\mathbb{B}$ |
| $\mathrm{Cl}(2m)\cong M_{2^m}(\mathbb{C})$ | Mode algebra of $m$ fermionic modes |

## Further Reading

- V. A. Fock, "Konfigurationsraum und zweite Quantelung," *Zeitschrift für Physik* **75** (1932) 622–647, for the original occupation-number formulation of the many-particle space.
- P. Jordan and E. Wigner, "Über das Paulische Äquivalenzverbot," *Zeitschrift für Physik* **47** (1928) 631–651, for the anticommuting creation and annihilation operators and the exclusion rule as an algebraic identity.
- F. A. Berezin, *The Method of Second Quantization* (Academic Press, 1966), for the exterior and symmetric algebras as the fermionic and bosonic Fock spaces.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Fields* (McGraw-Hill, 1965), and M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the mode expansions, the canonical brackets, and the number operators used here.
- O. Bratteli and D. W. Robinson, *Operator Algebras and Quantum Statistical Mechanics* 2 (Springer, 1997), for the CAR and CCR algebras and the Fock representations generated by finitely and infinitely many modes.
- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the occupation-number treatment of the oscillator and its two-level truncation.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), and H. Blaine Lawson and Marie-Louise Michelsohn, *Spin Geometry* (Princeton, 1989), for the Clifford algebras $\mathrm{Cl}(2N)$ and the isomorphism $\mathrm{Cl}(2)\cong M_2(\mathbb{C})$ used in the capacity count.
- Companion articles: [Canonical Quantization of the Biquaternion Dirac Field](the-spin-statistics-theorem-in-biquaternionic-form.html); [Canonical Quantization of the Biquaternion Maxwell Field](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html); [The Harmonic Oscillator in Biquaternionic Form](the-harmonic-oscillator-in-biquaternionic-form.html); [Angular Momentum and Spin in Biquaternionic Form](addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form.html); [States, Observables and the Born Weight](states-observables-and-the-born-weight.html); [The N-Null Non-Radial Stratum: Nilpotent Elements](the-n-null-non-radial-stratum-nilpotent-elements.html); [BRST Symmetry in Biquaternionic Form](brst-symmetry-in-biquaternionic-form.html); [Excitation, Mode Function, and the Informational Sector](fock-space-and-creation-annihilation-operators-in-biquaternionic-form.html).
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the additional theory whose superposition hypothesis is imported because of this article's one fermionic mode.
