# __The Sector Map and Its Exact Parts (simplified)__

----> <a href="../articles_physics/the-sector-map-and-its-exact-parts.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Multiplication by the scalar imaginary, $J(\tilde Q)=i\tilde Q$, carries the anti-Hermitian slice exactly onto the Hermitian slice and is exact on four counts and only four: it carries the congruence, negates the quaternionic norm, preserves the Hermitian form, and reverses the product up to a sign — so the two sectors are mirror images rather than copies, and the map is exact enough to compare invariants and too weak to identify theories.

## The Load-Bearing Ideas

### 1. The slices are the fixed spaces of the star

For any element, $P_\Psi(\tilde Q)=\frac12(\tilde Q+\tilde Q^{*})$ and $P_\Phi(\tilde Q)=\frac12(\tilde Q-\tilde Q^{*})$ are idempotent, orthogonal in the sense $P_\Psi P_\Phi=0$, and sum to the identity, so $\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi$ with $\dim_\mathbb{R}\mathbb{B}_\Psi=\dim_\mathbb{R}\mathbb{B}_\Phi=4$. Neither projection is an algebra homomorphism, and the defect is one commutator:

$$
P_\Psi(\tilde Q\tilde Q')-P_\Psi(\tilde Q)P_\Psi(\tilde Q')=\tfrac14\bigl(\tilde Q\tilde Q'-\tilde Q'\tilde Q\bigr)^{*}-\tfrac14\bigl(\tilde Q\tilde Q'-\tilde Q'\tilde Q\bigr),
$$

the anti-Hermitian part of the commutator: a product of two Hermitian elements is Hermitian exactly when they commute, which is the source of every non-additivity in the informational sector (the sum of two observables is an observable, the product only when they commute) and, on the material slice, of the fact that the sum of two four-vectors is a four-vector and the product is not. The decomposition needs no choice — the star is fixed by the algebra — whereas which slice is called material and which informational is a naming, not a structure.

### 2. The map: a real-linear bijection with $J^{2}=-e_t$

$J:\mathbb{B}_\Phi\to\mathbb{B}_\Psi$, $J(\tilde Q)=i\tilde Q$, is real-linear, injective and onto: a Hermitian $\tilde H$ has the anti-Hermitian preimage $-i\tilde H$, since $(-i\tilde H)^{*}=i\tilde H^{*}=i\tilde H=-(-i\tilde H)$. Applying $J$ twice gives $-e_t$, so $J$ is a complex structure on the pair, and the pair is one complex vector space of complex dimension four — the statement $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ read slice by slice.

### 3. Four exact statements, one of which costs

The action is carried. For $\tilde U$ of unit norm and $\tilde Q\in\mathbb{B}_\Phi$, $J(\tilde U\tilde Q\tilde U^{*})=i\tilde U\tilde Q\tilde U^{*}=\tilde U(i\tilde Q)\tilde U^{*}$, because $i$ is central and fixed by the star; a Lorentz transformation on one slice is the *same* element on the other, the orbits agreeing up to $J$, so every statement about the group — the six generators, the two Casimirs, the Cartan decomposition, the Wigner angle — is proved once for both slices.

The quaternionic norm changes sign. $\langle J\tilde Q\rangle_{\natural}=(i\tilde Q)(i\tilde Q)^{\natural}=i^{2}\tilde Q\tilde Q^{\natural}=-\langle\tilde Q\rangle_{\natural}$; the norm being a sum of four squares, the complexified interval is negated, and the flip from inertia $(3,1)$ to $(1,3)$ is this identity read on the coordinates. On the material slice the physical interval is the norm at a negative value, $\langle\tilde P_\Phi\rangle_{\natural}=-m^{2}$; on the informational slice the same polynomial at a positive value is an indefinite weight and never a state.

The Hermitian form is preserved. $H(J\tilde Q)=\mathrm{Sc}\bigl((i\tilde Q)(i\tilde Q)^{*}\bigr)=\mathrm{Sc}\bigl(i\tilde Q\cdot(-i\tilde Q^{*})\bigr)=\mathrm{Sc}(\tilde Q\tilde Q^{*})=H(\tilde Q)$, the two factors of $i$ multiplying to one — the precise sense in which the amplitude of one sector and the weight of the other are one computation. The pair of statements is the corpus's asymmetry in one line: on the material side the physical scalar is the negated one, on the informational side the preserved one, so the interval is indefinite and the weight definite — two signs of one map, not a convention.

The product is reversed. $J(\tilde Q\tilde Q')=i\tilde Q\tilde Q'=-(i\tilde Q)(i\tilde Q')=-J(\tilde Q)J(\tilde Q')$, and no rescaling $J_{\imath}=\digamma_{\mathrm{cfm}}\,\mathrm{id}$ repairs it: multiplicativity would need $\digamma_{\mathrm{cfm}}=\digamma_{\mathrm{cfm}}^{2}$, that is $\digamma_{\mathrm{cfm}}\in\{0,1\}$, and the identity does not carry one slice to the other — the sign is the arithmetic of $i^{2}=-1$. Read as representations, $J$ is an isomorphism of $\mathbb{B}_\Phi$ with the opposite algebra $\mathbb{B}_{\mathrm{op},\Psi}$, which is why the sectors are mirror images.

The trace is not preserved either: $\mathrm{Sc}(i\tilde Q)=i\,\mathrm{Sc}(\tilde Q)$, so $2\,\mathrm{Sc}$ is multiplied by $i$ — the material scalar (an energy, an interval coefficient) and the informational scalar (a normalisation) are numbers of different dimensions and are not compared without that factor.

### 4. The coordinate dictionary is a Wick rotation of elements

Writing the material element as $\tilde R_\Phi=i\,r'_t e_t+\vec r$ and applying $J$ gives $-r'_t e_t+i(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)$, which is the informational element $t'e_t+i(x'\vec e_x+y'\vec e_y+z'\vec e_z)$ with

$$
t'=-r'_t,\qquad x'=r_x,\qquad y'=r_y,\qquad z'=r_z :
$$

the map moves the $i$ from the temporal coefficient to the spatial ones and flips the time, and that flip is the sign of the norm computed above, not a separate convention. The two readings of the interval are then $\langle\tilde R_\Phi\rangle_{\natural}=-t'^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ and $\langle J\tilde R_\Phi\rangle_{\natural}=t'^{2}-x'^{2}-y'^{2}-z'^{2}$, of inertia $(3,1)$ and $(1,3)$ — one metric, one tuple of signs, two inertias, the difference being the minus sign of the map.

| object | under $J$ |
|---|---|
| the congruence $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ | preserved |
| the quaternionic norm | negated |
| the Hermitian form | preserved |
| the trace $2\,\mathrm{Sc}$ | multiplied by $i$ |
| the product | reversed up to $-1$ |
| the inertia | $(3,1)\leftrightarrow(1,3)$ |
| the coordinate $i\,r'_t e_t+\vec r$ | $-r'_t e_t+i\vec r$ |
| a four-vector | an element, not a state |
| a composition of two maps | requires a sign |

### 5. What the map does not carry

A four-vector is not a state. A state is $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$, of trace one and radius below one; the image of a four-momentum is $J(\tilde P_\Phi)$, of Hermitian form $H(\tilde P_\Phi)$ and norm $+m^{2}$, and normalising it by its trace gives an element whose vector part is the spatial momentum scaled by the energy — a generator, not the state of the particle. The Born weight is not the interval: the weight of an observable is $2\,\mathrm{Sc}(\tilde{Ϛ}_\Psi\tilde A)$ in the trace-one normalisation, a probability only after state and observable are placed in the same slice, and $J$ carries the algebra of the pairing and not the interpretation. And composition is the casualty: because $J$ reverses the product, it cannot carry "the product of these two elements is the evolution", so a reader who composes across the map must insert a sign of $(-1)$ per factor — compare invariants across the map, never compose across it.

**Why the map is not a dynamics.** A map that reverses the product cannot carry a statement about composition, and composition is what a dynamics is. The absence is structural: the material sector is where the forces and the Lagrangian live, and the informational sector is where the states, observables and the Born weight live, not a second set of fields to couple to. A cross-sector dynamics would be a force between fields and states, and there is no such second thing to act on. What crosses the split is shared algebraic structure — the Lorentz group acting on both, the N-null cone read twice, the conjugations, the four conservation laws — not a force; none is a vertex and none has a coupling constant. An inserted coupling would carry an undetermined strength.

### 6. The mirror is not a counterweight to the vacuum energy

The ledger has one use that has been proposed and not tried: since the informational sector mirrors the material one, does it cancel or reinterpret the material vacuum energy? The answer is no, for three reasons that are three of the rows. The sign $J$ flips is the norm's and not the weight's, and the weight $H$ is what serves both sectors, so a configuration and its mirror carry the same zero-point sum with the same sign; the sign that would cancel a bosonic sum is the parity grading of $\mathrm{Cl}_{1,3}$, and every element of $\mathbb{B}$ is even, while the sector split is the spectrum of the star and not a grading; and the action integrates the four material coordinates only, so there is no second integral for a mirror to enter. Made exact, the mirror gives either a total that vanishes identically — a term minus itself, which is the trivial subtraction of the free vacuum — or an equal-mass partner with the interval negated, which is a Pauli–Villars ghost whose remainder is exactly zero; the useful heavy partner is the one whose mass splitting breaks the mirror. And a mirror that could adjust $\Lambda$ would need a sector-mixing vertex, which is a new force the dimensionless algebra cannot fix in strength.

## What the Article Does Not Claim

- It does not claim a dictionary of the physics. The map of elements is not a translation of states, observables or dynamics.
- It does not claim a four-vector is a state, nor that the normalised image of a four-momentum is the state of the particle.
- It does not claim a probability and an interval are one functional, only that one weight serves both sectors through $H$.
- It does not claim the naming of the slices is structural; the decomposition is canonical, the names are not.
- It does not repair the reversed product by any rescaling, and states that the sign cannot be normalised away.

## Five-Sentence Summary

1. The two slices are the fixed spaces of the star, four-dimensional each, and neither projection is a homomorphism — the defect being the anti-Hermitian part of the commutator, which vanishes only for commuting elements.
2. Multiplication by $i$ is a real-linear bijection of one slice onto the other with $J^{2}=-e_t$, so the pair is one complex space of complex dimension four.
3. $J$ carries the congruence exactly, so every statement about the Lorentz group holds on both slices at once, and it negates the quaternionic norm, which flips the inertia from $(3,1)$ to $(1,3)$.
4. $J$ preserves the Hermitian form but multiplies the trace by $i$ and reverses the product up to a sign that no rescaling repairs, so it identifies the sectors with an opposite algebra.
5. Consequently the map moves the $i$ and flips the time, gives the two signatures from one tuple of signs, and forbids identifying a four-vector with a state or composing across it.

## One-Sentence Version

Multiplication by $i$ is the exact map between the two slices — carrying the group action, negating the norm, preserving the Hermitian form and reversing the product — which makes the sectors mirror images that may be compared invariant by invariant but never composed across.

## What This Simplification Omits

- The list of three companion articles for the star, the four measures and the unit metric, the summary of notation, the summary paragraph, and the further reading.

Kept: both projections with idempotence, orthogonality and the commutator defect with its two readings, plus the naming caveat; the map's bijectivity with the preimage check and $J^{2}=-e_t$; all four exact statements with their full derivations, the no-rescaling argument with $\digamma_{\mathrm{cfm}}\in\{0,1\}$, the opposite-algebra reading and the trace's $i$ factor; the coordinate dictionary with the Wick reading and both inertias; the full nine-row table; the three things the map does not carry with the per-factor sign rule; and the vacuum-energy section with its three refutations, the two exact readings of the mirror and the coupling argument.
