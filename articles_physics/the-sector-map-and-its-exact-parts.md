# __The Sector Map and Its Exact Parts__

----> <a href="../articles_physics_simplified/the-sector-map-and-its-exact-parts_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The algebra carries two four-dimensional real slices, and they are the two fixed spaces of one involution. This article writes the map between them, states exactly what it preserves and exactly what it does not, and refuses the inference that a map of the elements is a dictionary of the physics.

The map is multiplication by the scalar imaginary. For $\tilde Q \in \mathbb{B}_\Phi$ put $J(\tilde Q) = i\tilde Q$. Since $i$ is central and $\bar i = -i$, the element $i\tilde Q$ is Hermitian whenever $\tilde Q$ is anti-Hermitian, so $J$ carries one slice onto the other. It is a real-linear bijection, and $J^{2} = -e_t$ on both.

**Relation to Quantum Physics.** The state, observable, Born-weight and trace definitions used here are those fixed in [States, Observables and the Born Weight](states-observables-and-the-born-weight.html) and used unchanged in the operational core of *Biquaternion Universe Informational Quantum Physics* ([Quantum Physics in the Biquaternion Framework: The Operational Core and the Frontier](quantum-foundations-in-the-biquaternion-framework-the-operational-core-and-the-frontier.html)). This article compares the two slices of the algebra; it does not redefine the states or the weight that the comparison of interpretations refers to.

Three things are exact, and one is not.

1. The action is carried exactly. For every unit-norm biquaternion $\tilde U$, the congruence commutes with $J$, so a Lorentz transformation on one slice becomes the same Lorentz transformation on the other.
2. The quaternionic norm changes sign, $\langle J\tilde Q\rangle_\natural = -\langle\tilde Q\rangle_\natural$. That one sign is the interval's inertia, and the flip from $(3,1)$ to $(1,3)$ is this identity read on the coordinates.
3. The Hermitian form is preserved, $H(J\tilde Q) = H(\tilde Q)$.
4. The product is not preserved: $J(\tilde Q\tilde Q') = -J(\tilde Q)J(\tilde Q')$. The map is an anti-homomorphism up to a sign, and no rescaling of $J$ repairs it, because the sign is fixed by $i^{2}=-1$.

What follows from the fourth item is the whole reason the two sectors are not interchangeable. A map that carries the group action but reverses the product cannot carry a statement about composition; and composition is what a dynamics is. The sectors are two readings of one algebra, and the map between them is exact enough to compare invariants and too weak to identify theories.

The conventions are those of [The Element: the Six Subspaces and the Two Ledgers](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html) for the star and the natural conjugation, [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) for the four measures, and [The Unit Metric in the Biquaternion Universe](the-unit-metric-in-the-biquaternion-universe.html) for the metric that is read off the multiplication rather than postulated.

## The Two Projections

The involution is the star, and its two fixed spaces are the slices. For any element,

$$
P_\Psi(\tilde Q) = \tfrac12\left(\tilde Q+\tilde Q^{*}\right),
\qquad
P_\Phi(\tilde Q) = \tfrac12\left(\tilde Q-\tilde Q^{*}\right),
$$

and the two are idempotent, orthogonal in the sense $P_\Psi P_\Phi = 0$, and sum to the identity. So

$$
\mathbb{B} = \mathbb{B}_\Psi \oplus \mathbb{B}_\Phi,
\qquad
\dim_\mathbb{R}\mathbb{B}_\Psi = \dim_\mathbb{R}\mathbb{B}_\Phi = 4 .
$$

**Neither projection is an algebra homomorphism, and the defect is one commutator.** For two elements,

$$
P_\Psi(\tilde Q\tilde Q') - P_\Psi(\tilde Q)P_\Psi(\tilde Q') = \tfrac14\left(\tilde Q\tilde Q' - \tilde Q'\tilde Q\right)^{*} - \tfrac14\left(\tilde Q\tilde Q' - \tilde Q'\tilde Q\right),
$$

which is the anti-Hermitian part of the commutator. A product of two Hermitian elements is Hermitian exactly when they commute, and that single fact is the source of every non-additivity in the informational sector: the sum of two observables is an observable, the product is an observable only when the two commute. The same statement, read on the material slice, is that the sum of two four-vectors is a four-vector and the product is not.

Why the decomposition is canonical and the choice of slice is not. The decomposition above needs no choice: the star is fixed by the algebra, so the two projections are fixed. What is a choice is which slice is called *material* and which *informational*, and that choice is a naming, not a structure. This article uses the corpus's naming and states every result in a form that does not depend on it.

## Multiplication by the Scalar Imaginary

The map and its square. Define

$$
J:\mathbb{B}_\Phi\longrightarrow\mathbb{B}_\Psi,\qquad J(\tilde Q)=i\tilde Q .
$$

It is real-linear, injective, and onto: a Hermitian element $\tilde Q_\Psi$ has the anti-Hermitian preimage $-i\tilde Q_\Psi$, and $-i\tilde Q_\Psi$ is anti-Hermitian because $(-i\tilde Q_\Psi)^{*}=i\tilde Q_\Psi^{*}=i\tilde Q_\Psi=-(-i\tilde Q_\Psi)$. Applying $J$ twice gives $-e_t$, so $J$ is a complex structure on the pair, and the pair is one complex vector space of complex dimension four — which is the statement $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ read slice by slice.

It commutes with the congruence, and this is the exact part. For $\tilde U$ of unit norm and $\tilde Q\in\mathbb{B}_\Phi$,

$$
J\left(\tilde U\tilde Q\tilde U^{*}\right)=i\,\tilde U\tilde Q\tilde U^{*}=\tilde U\left(i\tilde Q\right)\tilde U^{*},
$$

because $i$ is central and is fixed by the star. So a Lorentz transformation acting on one slice is the *same* element acting on the other, and the two actions have the same orbits up to $J$. Every statement about the group — the six generators, the two Casimirs, the Cartan decomposition, the Wigner angle — is therefore a statement about both slices at once, and is proved once.

**It reverses the product, and this is the exact part that costs.** For $\tilde Q,\tilde Q'\in\mathbb{B}_\Phi$,

$$
J(\tilde Q\tilde Q')=i\tilde Q\tilde Q'=-\left(i\tilde Q\right)\left(i\tilde Q'\right)=-J(\tilde Q)J(\tilde Q').
$$

There is no linear rescaling $J_{\imath}=\digamma_{\mathrm{cfm}}\,\mathrm{id}$ that repairs the sign: multiplicativity would require $\digamma_{\mathrm{cfm}}=\digamma_{\mathrm{cfm}}^{2}$, that is $\digamma_{\mathrm{cfm}}\in\{0,1\}$, and the identity map does not carry one slice to the other. The sign is the arithmetic of $i^{2}=-1$ and it cannot be normalised away. Read as a statement about representations, $J$ is an isomorphism of $\mathbb{B}_\Phi$ with the opposite algebra $\mathbb{B}_{\mathrm{op},\Psi}$, which is why the two sectors are mirror images rather than copies.

## The Two Forms Under the Map

**The quaternionic norm changes sign.** For $\tilde Q\in\mathbb{B}_\Phi$,

$$
\langle J\tilde Q\rangle_\natural=\left(i\tilde Q\right)\left(i\tilde Q\right)^{\natural}=i^{2}\,\tilde Q\tilde Q^{\natural}=-\langle\tilde Q\rangle_\natural .
$$

Since the norm is a sum of four squares of the coefficients, the identity says that the complexified interval is negated. On the material slice the physical interval is this norm at a negative real value, $\langle\tilde P_\Phi\rangle_\natural=-m^{2}$; on the informational slice the same polynomial at a positive value is what the corpus calls an indefinite weight and never a state.

The Hermitian form is preserved. For the same element,

$$
H(J\tilde Q)=\mathrm{Sc}\left((i\tilde Q)(i\tilde Q)^{*}\right)=\mathrm{Sc}\left(i\tilde Q\cdot(-i\tilde Q^{*})\right)=\mathrm{Sc}\left(\tilde Q\tilde Q^{*}\right)=H(\tilde Q),
$$

because $(i\tilde Q)^{*}=-i\tilde Q^{*}$ and the two factors of $i$ multiply to one. So the positive-definite form is the same number on the two sides of the map, and this is the precise sense in which the amplitude of the informational sector and the weight of the material sector are one computation.

The pair of statements is the asymmetry of the corpus in one line. $J$ preserves $H$ and negates $\langle\cdot\rangle_\natural$. On the material side the physical scalar is the negated one; on the informational side the physical scalar is the preserved one. That is why the interval is indefinite and the weight is definite, and it is not a convention: it is the two signs of the same map.

The trace. The trace of the $2\times2$ image is $2\,\mathrm{Sc}$, and $J$ changes the scalar part by $i$: $\mathrm{Sc}(i\tilde Q)=i\,\mathrm{Sc}(\tilde Q)$. So the trace is *not* preserved; it is multiplied by $i$, which is the statement that the material scalar (an energy, an interval coefficient) and the informational scalar (a normalisation, a weight) are different numbers of different dimensions and are not to be compared without the factor.

## The Coordinate Dictionary

What the map does to the corpus coordinates. Write the material element in the corpus's letters, $\tilde R_\Phi=i\,r'_t\,e_t+\vec r$, and apply $J$:

$$
J\left(i\,r'_t\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\right)=-r'_t\,e_t+i\left(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\right).
$$

This is the informational element $t'\,e_t+i\left(x'\vec e_x+y'\vec e_y+z'\vec e_z\right)$ with

$$
t'=-r'_t,\qquad x'=r_x,\qquad y'=r_y,\qquad z'=r_z .
$$

**So the map moves the $i$ and flips the time.** The material coordinate carries the imaginary unit on the temporal coefficient; the image carries it on the three spatial coefficients and carries the temporal coefficient real. This is the corpus's Wick rotation stated as a map of elements rather than as a substitution, and the sign on $t'$ is the sign of the norm flip computed above, not a separate convention.

The inertias are the two signatures. With $\delta_{\imath\jmath}=(1,1,1,1)$ the interval is a contraction with the unit metric on each side, and the two readings are

$$
\langle\tilde R_\Phi\rangle_\natural=-{t'}^{2}+r_x^{2}+r_y^{2}+r_z^{2},
\qquad
\langle J\tilde R_\Phi\rangle_\natural={t'}^{2}-{x'}^{2}-{y'}^{2}-{z'}^{2},
$$

of inertia $(3,1)$ and $(1,3)$. One metric, one tuple of signs, two inertias, and the difference is the minus sign of the map. A reader who wants the two signatures from two matrices has to choose two; a reader who takes them from one map chooses once.

## What the Map Does Not Carry

A four-vector is not a state, and the map does not pretend otherwise. A state is $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$, of trace one and radius below one. The image of a four-momentum is $J(\tilde P_\Phi)$, of Hermitian form $H(\tilde P_\Phi)$ and of norm $+m^{2}$; normalising it by its trace gives an element of the informational slice, and that element is not the state of the particle. It is the element whose vector part is the spatial momentum scaled by the energy, and the corpus's conventions call it a generator, not a state.

The Born weight is not the interval. The weight of an observable $\tilde A$ in a state is $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde A)$ in the trace-one normalisation fixed by the operational core of *Biquaternion Universe Informational Quantum Physics* ([Quantum Physics in the Biquaternion Framework: The Operational Core and the Frontier](quantum-foundations-in-the-biquaternion-framework-the-operational-core-and-the-frontier.html)) and [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), and it is a probability only after the state and the observable are placed in the same slice. $J$ carries one slice to the other, so it carries the *algebra* of the pairing, and it does not carry the interpretation: a probability and an interval are different functionals of the same elements.

**Composition is the casualty.** Because $J$ reverses the product, it cannot carry a statement of the form "the product of these two elements is the evolution". A reader who composes two maps, one on each side, must insert a sign, and the sign is $(-1)$ per factor. The corpus's rule is therefore: compare invariants across the map, never compose across it.

| object | under $J$ |
| --- | --- |
| the congruence $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ | preserved |
| the quaternionic norm | negated |
| the Hermitian form | preserved |
| the trace $2\,\mathrm{Sc}$ | multiplied by $i$ |
| the product | reversed up to $-1$ |
| the inertia | $(3,1)\leftrightarrow(1,3)$ |
| the coordinate $i\,r'_t e_t+\vec r$ | $-r'_t e_t+i\vec r$ |
| a four-vector | an element, not a state |
| a composition of two maps | requires a sign |

### Why the Map Is Not a Dynamics

A map that reverses the product cannot carry a statement about composition, and composition is what a dynamics is. The absence is structural and not a missing construction: the two sectors are different kinds of object, not two substances. The material sector is where the forces and the Lagrangian live — the connections live in the anti-Hermitian subspace, the fields are read at the material point, and the action integrates the four material coordinates; the informational sector is not a second set of fields to couple to but the sector of states, observables and the Born weight, and the second sector is not a second particle. A cross-sector dynamics would be a force between the sector of fields and the sector of states, and there is no such second thing to act on: there is one dynamics, in the material sector, and the informational sector enters it as the Hilbert-space structure of the states.

What crosses the split is shared algebraic structure — identities of the one algebra, not couplings between two. The Lorentz group acts on both sectors; the N-null cone is one locus read twice, the light cone and the pure-state locus of the zero-divisor cone; the conjugations preserve both; and the doubled scalar part and the norm give four conservation laws, two per sector: energy and mass on the material side, normalisation and information on the informational one. None is a vertex and none has a coupling constant. An inserted sector-mixing coupling would be a new force with an undetermined strength, a dimensionless algebra fixing no scale, and so would test the insertion rather than the algebra.

## The Mirror and the Vacuum Energy

**The question this ledger answers.** The three exact statements and the one that is not are a list of what $J$ preserves and what it costs, and one use of that list has been proposed and not tried: since the informational sector is the mirror image of the material one, does it act as a counterweight, and cancel or reinterpret the material sector's vacuum energy? The ledger answers it, and the answer is no. The reasons are the article's own rows.

**The sign the map flips is not the sign a measure reads.** $J$ negates the quaternionic norm and preserves the Hermitian form, and the preserved one is the weight that serves both sectors. So a configuration and its mirror carry the same weight, and a zero-point sum normalised by that weight is mirror-even: the mirror contributes the same energy with the same sign. What $J$ reverses is the interval's inertia, $(3,1)\to(1,3)$ — a statement about which branch of $N$ a slice sees, and the same polynomial at the other sign is the indefinite weight the corpus never calls a state ([The four strata on the Two Indefinite Slices](introduction-to-the-four-strata-of-n-regularity-and-radiality.html)). The flip is real, and it is a property of the norm, not a second energy.

**The sign that cancels bosons is not in this splitting.** A zero-point sum cancels only against a sum with the opposite statistics, and the opposite statistics is the parity grading of $\mathrm{Cl}_{1,3}$. Every element of the algebra is even, the algebra is the even slot, and the sector split is the spectrum of the star and not a grading — the product of two Hermitian elements need not be Hermitian, which is the article's commutator display. So no element of the algebra carries the minus sign a cancellation needs, and the two sectors cannot supply it by being two: Algebra's [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html) states the same point for the sector split, and Material Physics's [The Grading, Fermion Parity and the Two Sectors](the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form.html) places the parity grading in the ambient Clifford algebra.

**There is no second integral.** The action integrates the four material coordinates and not the four informational ones ([The Complete Action of the Primordial Model](the-complete-action-of-the-primordial-model-the-integral-of-the-density.html)). A cancellation is two contributions to one integral; here there is one integral, so the mirror can enter only as a second sector with its own normalisation, which is the case below.

**The two ways to make it exact, and what each gives.** Read the same action through $J$, and every term the interval normalises changes sign while every term the Hermitian form normalises does not; the exactly mirror-symmetric total is therefore a term minus itself and vanishes identically. A total that vanishes identically is not a cancellation but the absence of a theory, and this is the trivial subtraction of [The Free Regulator](the-free-regulator-the-vacuum-energy-and-the-casimir-difference.html), not a mechanism. Give the copy an independent normalisation instead, and the mirror of a material mode of mass $m$ is an informational mode of the same $m^{2}$ with the interval negated — a ghost at equal mass. A Pauli–Villars partner at equal mass leaves an identically zero remainder, which that article records as the exactness of the subtraction in the free theory; a partner that leaves a finite and useful remainder is the heavy one, and a mass splitting between the sectors is precisely the mirror being broken. The mirror is exact or it is not a mirror.

**The coupling it would need is the coupling the article rules out.** For the informational sector to adjust a material vacuum energy the two must exchange energy, and the exchange must be a bridge that carries a source. The four bridges are the norm square, multiplication by $i$, the rotor action and the off-sector scalar; the third is a frame change, the second a bijection, the first a map to the scalar line, the fourth a pairing that returns a phase and composes with nothing. None of the four is a vertex, and a dimension-four vertex mixing the sectors is a new coupling. The empirical-equivalence ledger closes it: a dimensionless algebra importing all its constants fixes no scale, so a sector-mixing coupling is a new force with an undetermined strength ([What Would Count as a Test](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html)).

**The boundary.** The mirror is exact on invariants and reverses the product, and a cancellation is a statement about products: it is the sign of a term of one action. The fourth exact statement is therefore the reason this question cannot be answered affirmatively, and the two-sector symmetry is not a resource for the vacuum energy. The statement is narrow: it says the mirror is not a counterweight inside the action. It does not say the informational sector is irrelevant to $\Lambda$ — the horizon reading is a different object with a different question, and [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) carries it.

## Summary

The two slices are the fixed spaces of the star, and multiplication by $i$ is the exact map between them. It commutes with the congruence, so every statement about the Lorentz group holds on both slices at once; it negates the quaternionic norm, which is the flip of the inertia from $(3,1)$ to $(1,3)$; it preserves the Hermitian form, which is why one weight serves both sectors; and it reverses the product up to a sign, which is why the two sectors are mirror images and not copies. The map is exact where exactness is useful and broken where it matters. Because the one thing it reverses is the product, it is not a counterweight to the vacuum energy: the sign it flips is the interval's and not the weight's, and the statistics that would cancel a zero-point sum is the parity grading the splitting does not have.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $P_\Psi$, $P_\Phi$ | the projections onto the Hermitian and anti-Hermitian slices, $\tfrac12(\tilde Q\pm\tilde Q^{*})$ |
| $J(\tilde Q)=i\tilde Q$ | the map from the material to the informational slice |
| $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$ | the quaternionic norm, the interval on the material slice |
| $H(\tilde Q)=\mathrm{Sc}(\tilde Q\tilde Q^{*})$ | the Hermitian form, the weight |
| $2\,\mathrm{Sc}$ | the trace of the $2\times2$ image |
| $\tilde R_\Phi=i\,r'_t e_t+\vec r$ | the material coordinate |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | the unit metric, read off the multiplication |

## Further Reading

In the upstream categories. [The Element: the Six Subspaces and the Two Ledgers](the-complex-four-dimensional-space-results-used-in-the-biquaternion-algebra.html) fixes the star and the natural conjugation. [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html) proves which form is multiplicative and which is definite. [The Two Sectors: the Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html) states the four constructions that carry one slice to the other. [The Unit Metric in the Biquaternion Universe](the-unit-metric-in-the-biquaternion-universe.html) reads the metric off the multiplication. [The Temporal Dimension: Why the Temporal Unit Is the Identity](the-temporal-dimension-why-the-temporal-unit-is-the-identity.html) reads the two temporal coefficients that this article's dictionary relates. [Two Readings of One Transformation: A Comparison](two-readings-of-one-transformation-a-comparison.html) takes the map as the instrument of the comparison.

In the mathematics corpus. [The Plain Bilinear Product](../articles_maths/the-plain-bilinear-product.html) supplies the product laws that the sign reversal violates, and the opposite-algebra statement is there.

*The synthesis series.* [The Two Sectors and Informational-Material Relations on Biquaternions](../articles_maths/the-two-sectors-and-informational-material-relations-on-biquaternions.html) is the lead of the comparison series of the two sectors.
