# __What the Biquaternion Algebra Cannot Do: A Catalogue of Algebraic Obstructions (simplified)__

----> <a href="../articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Twenty-three statements of the form "there is no element, subalgebra or operation of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ (the biquaternion algebra, complex numbers tensored with the quaternions) with such-and-such a property" can each be proved from the algebra's defining relations, and together they mark the boundary at which the algebra's own resources end and something else — an extended space of functions, an imported statistical metric, an explicitly chosen direction, or a physical posit — must take over.

The catalogue is not a list of defects. It is the ledger of what the algebra supplies exactly (the state space, the two forms, the unitarity group, the centre) and what it does not, with each entry carrying its consequence and its minimal remedy.

## How an Obstruction Is Certified

An item qualifies only if three conditions hold. The statement is purely algebraic: it says no element, subspace or operation of $\mathbb{B}$ has a stated property, not that a particular writing fails to exhibit one. The proof is from the defining relations: $\vec e_{\imath}^{2}=-e_t$ for $\imath=x,y,z$, $\vec e_x\vec e_y=\vec e_z$ with cyclic companions, and the centrality of the scalar imaginary $i$, together with standard facts about finite-dimensional simple algebras (transitivity of the $*$-unitary group on directions, tensor-dimension counts, innerness of derivations, cyclicity of the trace, the Bures/Fisher metric). The consequence and the remedy are both stated: what must be adjoined, chosen or imported for the framework to proceed.

## The Load-Bearing Ideas

### 1. Obstructions of commutativity and the centre (O1–O4)

The algebra is not commutative, and its centre is the two-real-dimensional $\mathbb{C}e_t$ (the scalar multiples of the identity). The only central elements equal to their own square are $0$ and $e_t$, since $\tilde Q_3=ce_t$ with $c^{2}=c$ gives $c\in\{0,1\}$, so there is no non-trivial central split and no intrinsic superselection structure; the two-sided span of any non-zero element is the whole algebra, $\mathbb{B}\tilde Q\mathbb{B}=\mathbb{B}$ for $\tilde Q\neq0$, which is the algebra's simplicity.

There is no maximal commutative subalgebra invariant under the full symmetry group. The maximal commutative subalgebras are two-complex-dimensional centralisers, of two types: the semisimple ones $\mathbb{C}[\tilde Q]\cong\mathbb{C}\times\mathbb{C}$ for a radial $\tilde Q$ (a family of complex dimension two, a proper subfamily of which is $\mathbb{A}_{\vec u}=\mathbb{C}e_t\oplus\mathbb{C}(i\vec u)$ over the real projective plane of directions) and the nilpotent ones, the centralisers of a non-zero element of vanishing square, isomorphic to the dual numbers. A subalgebra invariant under the $*$-unitary group would contain, with each non-central element, all its conjugates; the conjugates of the traceless part span the three traceless complex dimensions and with $e_t$ give all four, which does not fit in two. The only invariant commutative subalgebra is the centre, which is not maximal.

Consequences: no canonical classical bit, no preferred pointer basis, no observable global phase (the centre acts trivially on the states), and no internal determination of the algebra's own parameters. Remedies: choose a context (a Hermitian observable) and work in its centralizer; adjoin a label algebra; import the parameters. The chosen context is exact: for a non-scalar Hermitian $\tilde H=h_te_t+i\vec h_\Psi$, $C(\tilde H)=\mathbb{C}[\tilde H]=\mathbb{A}_{\vec u}\cong\mathbb{C}\oplus\mathbb{C}$ with $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$ — an embedding, never a quotient; canonical inside the reduced biquaternion layer, chosen in $\mathbb{B}$ (axes $\mathbb{RP}^2$, one $*$-unitary conjugacy class); the two idempotents are non-central. The trichotomy: every non-scalar Hermitian element is radial and gives $\mathbb{C}\times\mathbb{C}$ (two atoms, the bit); the non-radial non-central centraliser is the dual numbers $\mathbb{C}[\varepsilon]/(\varepsilon^2)$, with only the idempotents $0$ and $e_t$ and no bit; the scalar centraliser is $\mathbb{B}$ and declares no axis. The bit is therefore Hermitian-locked, and no non-Hermitian declaration can supply one ([The Dual-Number Context](../articles_physics/the-dual-number-context-a-declaration-that-carries-no-bit.html)). The context is preserved exactly by its normaliser $N(\mathbb{A}_{\vec u})=\mathbb{T}^2\rtimes\mathbb{Z}_2$ (diagonal phases and the exchange; for $n$ qubits $\mathbb{T}^{2^n}\rtimes S_{2^n}$) and by a Hamiltonian iff $[H,i\vec u]=0$: stability is commutation, and a generic evolution rotates the axis ([The Normaliser of a Declared Context](../articles_physics/the-normaliser-of-a-declared-context-which-evolutions-keep-the-axis.html)). The $n$-axis record is the finite Boolean algebra $\mathbb{C}^{2^n}$ ($2^n$ atoms, simplex state space, $(\mathbb{RP}^2)^n$ copies), not $C(X)$ ([The Boolean Algebra of n Declared Axes](../articles_physics/the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits.html)).

### 2. Obstructions of the two quadratic forms (O5–O10)

The framework needs two forms and neither alone will do. The Hermitian form is positive definite but fixed only up to its scale; the biquaternion norm is canonical but indefinite, of inertia $(1,3)$ on the informational sector $\mathbb{B}_{\Psi}$ (one positive direction, three negative) and $(3,1)$ on the material sector $\mathbb{B}_{\Phi}$, and it vanishes on non-zero elements — the N-null cone. So no single form is both canonical and positive: the form the algebra fixes canonically is indefinite, and the positive form is fixed only up to a normalisation that must be stated.

Three further limits follow. The norm's flat quadratic form gives a flat interior, not the Bures metric of mixed states, so the statistically distinguished metric must be imported (the Fisher metric). There is no intrinsic norm without a representation: the norm is defined on a chosen representation, which must be fixed once. And the invariance group of the biquaternion norm, $G_N=\mathrm{U}(1)\cdot SL(2,\mathbb{C})$, is strictly larger than $\mathrm{U}(2)$, because the condition $|\langle\tilde U\rangle_{\natural}|=1$ it imposes is weaker than $\tilde U^{*}\tilde U=e_t$, so the two preservation problems — preserving the norm and preserving the state space — must be kept separate. Physically, the canonical form of a relativistic element is the interval, indefinite, which is the algebraic shape of why a relativistic one-particle description needs an added positive structure rather than an available one.

### 3. Obstructions of finite dimension and zero divisors (O11–O14)

The algebra is four-complex-dimensional, hence not a division algebra: it has zero divisors, which are not a defect but the light cone. There are no canonical commutation relations inside it — no commutator can take a central value, by cyclicity of the trace — so a field algebra requires passing to function spaces. There is no internal tensor factorisation, by a dimension count: the two-mode arena is $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ and must be built, so the algebra is intrinsically a one-mode (one-qubit) theory, the single-mode truncation being exact and the many-mode theory the tensor tower over it. And an invertible element that preserves the norm for every Hermitian generator is forced into the centre: there is no genuinely biquaternionic norm-preserving quantum physics, only a complex scalar field with a two-level carrier.

### 4. Obstructions of the sector structure (O15–O17)

The split $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ is a grading of the Lie algebra but not of the associative algebra, since $\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\not\subseteq\mathbb{B}_{\Psi}$: the product of two Hermitian elements need not be Hermitian. The Hermitian sector is not a subalgebra and carries no intrinsic complex structure, because $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ — multiplication by $i$ leaves the sector. And the two parts of an element (the minimal left ideals $\mathbb{B}\tilde e_\pm$ at the declared direction, $\tilde e_\pm=\tfrac12(e_t\pm i\vec u)$, eigenspaces of $\tilde Q\mapsto-i\tilde Q\vec u$) are not canonical: the decomposition depends on a chosen direction, since the group acts transitively on the directions. Consequences: the material and informational sectors cannot be treated as independent algebras; the complex structure must be put on the elements rather than on the sector; and a declared direction must be checked for invariance. The remedy for the grading failure is to use commutators or the trace instead of products.

### 5. Obstructions of dynamics, multiplication and brackets (O18–O23)

The algebra selects no time and no Hamiltonian: its derivations are inner, so $[H,\cdot]$ with $H$ in the algebra generates no translation group, and the dynamics must be imported (a channel semigroup for thermodynamics). This is an absence of selection, not of carriage: a Hamiltonian is a Hermitian element $\tilde H_{\Psi,\mathrm{ham}}\in\mathbb{B}_{\Psi}$ once one is declared, and the corpus develops it on five carriers. It contains no value for its own central parameters and no algebraic scale. It contains no stable classical sector under a generic dynamics, since generic rotations move axes, so classicality needs decoherence or coarse-graining. The measurement problem is untouched: O1, O2 and O18 together leave the choice of context, the absence of superselection structure and the absence of dynamics, and an interpretive structure must be added.

Every operation the algebra supplies is a product $\tilde Q\mapsto a\tilde Q b$, and a left multiplication acts by the same element on the two parts $\tilde Q_L$ and $\tilde Q_R$, so it is blind to the value: the framework's apparatus is vector-like by construction, and the chiral structure, the discrete operations and the energy-sign split have no left-multiplicative representative. A mass term is therefore not a left multiplication but a breaking, realised by the right multiplication by $\tfrac12(i\vec e_x-\vec e_y)$.

Of the four antisymmetric parts of the products, only the plain one closes as a Lie bracket; the three that carry a conjugation fail the Jacobi identity. The bracket that interference and the quantum pairings need is thus not a Lie algebra, and the failures are read as the first operations of a higher structure.

### 6. Why there are exactly three charge classes

**Frobenius closes the list**: $\mathbb R$, $\mathbb C$, $\mathbb H$ and nothing else, so a division-ring charge has **three classes and no fourth**. "Truly neutral" is not a fourth — it is the real one. This is the catalogue's one **classification** rather than impossibility: the search is not hard, it is impossible.

## The Catalogue in One Table

| Obstruction | Algebraic locus | Remedy |
|---|---|---|
| O1 no canonical maximal commutative subalgebra | transitive action on the directions | choose a context: $C(\tilde H)\cong\mathbb{C}\oplus\mathbb{C}$, axes $\mathbb{RP}^2$ |
| O2 no central split | the only central idempotents are $0$ and $e_t$ | adjoin a label algebra |
| O3 centre acts trivially on states | $Z(\mathbb{B})\cong\mathbb{C}$ | none needed |
| O4 parameters not determined | centrality of the parameters | import the data |
| O5 biquaternion norm indefinite | inertia $(1,3)$ on $\mathbb{B}_{\Psi}$ | use the Hermitian form for positivity |
| O6 norm vanishes on states | N-null cone | read the metric from the second variation |
| O7 no form both canonical and positive | scale-free relations | state the normalisation |
| O8 no Bures metric | flat quadratic form | import the Fisher metric |
| O9 no intrinsic norm | representation required | fix the representation once |
| O10 $G_N\neq\mathrm{U}(2)$ | multiplicativity of the norm | separate the two preservation problems |
| O11 zero divisors | four complex dimensions | none needed |
| O12 no commutator with a central value | cyclicity of the trace | pass to function spaces |
| O13 no internal tensor factorisation | dimension count | use $\mathbb{B}^{\otimes n}$ |
| O14 unit forced central | norm preservation for all $\tilde H_{\Psi}$ | accept the complex scalar field |
| O15 sectors not an algebra grading | $\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\not\subseteq\mathbb{B}_{\Psi}$ | use commutators or the trace |
| O16 no complex structure on $\mathbb{B}_{\Psi}$ | $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$ | put it on the elements |
| O17 the two parts are not canonical | transitive action on the directions | declare the direction and check invariance |
| O18 no time and no selected Hamiltonian | inner derivations only; any Hermitian element is a Hamiltonian once declared | import the dynamics, and a channel semigroup for thermodynamics |
| O19 measurement problem untouched | O1, O2, O18 together | add interpretive structure |
| O20 no algebraic scale | scale-free relations | import the scales |
| O21 no stable classical sector | generic rotations move axes | decoherence, coarse-graining, or a declared context kept by its normaliser $\mathbb{T}^2\rtimes\mathbb{Z}_2$ |
| O22 multiplication blind to the value | a left multiplication acts by the same element on both parts | carry the exchange by a right multiplication and a direction |
| O23 no conjugation-carrying bracket closes | the associator defect of each conjugated product | read the defect as the first operation of a higher structure |

## What the Catalogue Does Not Say

It does not withdraw the algebra's positive results: the state space as the unit-weight slice of the future cone, the transition probability as the normalised Hermitian form read through the trace, the Fubini–Study metric as the second variation of the biquaternion norm, the Kähler structure, the unitarity theorem and the centre as the classical sector all stand. The obstructions concern what those structures cannot additionally be asked to do. Nor does it deny a state module or the higher groups: the module is canonical (one simple module $S\cong\mathbb{C}^2$; only its *split* is non-canonical), and $\mathrm{SU}(3)\subset\mathrm{SU}(4)\subset\mathrm{U}(4)$ act on the enlarged carrier $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$, not on $\mathbb{B}$ alone.

Most of them are shared with ordinary complex quantum physics: no canonical maximal commutative subalgebra, no preferred basis, the measurement problem, the external status of the Hamiltonian and of the arrow of time, the absence of a derivation of dimensionful parameters, the need for a representation to define a norm, and the impossibility of canonical commutation relations in a finite-dimensional algebra are generic, and complex quantum physics meets all of them with an external Hilbert space, an external Hamiltonian and an interpretation. What is specific to this framework is the coexistence of two quadratic forms with different invariance groups (O5–O10), the Hermitian sector being no subalgebra and carrying no complex structure (O15–O16), the unit forced into the centre so that no genuinely biquaternionic norm-preserving quantum physics exists (O14), the non-canonicity of the split (O17), the two-real-dimensional centre used as the whole classical sector with the resulting absence of superselection structure (O2), and the blindness to the value of every operation (O22). Among the consequences is a localisation ceiling: the algebra reaches $SU(2)$ but not $SU(3)$, so a Standard-Model-like internal group cannot be generated from the algebra alone and must be carried by an enlarged algebra.

An algebra that could be asked to do everything would determine its own parameters, select its own bases, fix its own scales and contain its own time; no algebra does, and demanding it is not a standard of adequacy in physics. What a structural framework owes its reader is an exact account of the division of labour, and the list is that account for $\mathbb{B}$.

## Physical Readings

Each obstruction has a positive interpretation, and the catalogue is best read as their index: the zero divisors are the light cone, the absence of a central split is the absence of intrinsic superselection structure, the failure of commutativity is the orientation of the material composition, and the failure of the sesquilinear brackets to close is the absence of a Lie algebra for interference. Read as a whole it is the framework's ledger of forbidden structures — not conservation laws, since a forbidden structure is not a conserved quantity — and it is what a proposed addition must be checked against. The longest worked case is [The Spectral-Triple Obstruction: Why the Natural Candidate Fails](the-spectral-triple-obstruction-why-the-natural-candidate-fails_simplified.html), which assembles the framework's own algebra, Hilbert space and Dirac operator into the natural spectral-triple candidate and records the four axioms it fails.

## Five-Sentence Summary

1. Twenty-three no-go statements about $\mathbb{B}$ are certified by being purely algebraic, proved from the defining relations, and stated with both their consequence and their remedy.
2. The obstructions of the centre and the forms say that no classical bit, no superselection structure and no single canonical positive form exist, the biquaternion norm being indefinite with inertia $(1,3)$ on the informational sector.
3. The obstructions of dimension and sectors say that the algebra is a one-mode theory with zero divisors and no internal tensor factorisation, that its sectors form no algebra grading, and that a norm-preserving unit is forced into the centre.
4. The obstructions of dynamics, multiplication and brackets say that time, the Hamiltonian, the scales and the classical sector are all imported, that every left multiplication is blind to the value, and that only the plain antisymmetric part closes as a Lie bracket.
5. Most of these are shared with ordinary complex quantum physics; what is specific — two forms with different groups, a non-subalgebra Hermitian sector, a central unit, a non-canonical split, a two-real-dimensional classical sector and a multiplication blind to the value — is the set a reader must weigh.

## One-Sentence Version

The biquaternion algebra exactly supplies a state space, two quadratic forms, a unitarity group and a two-real-dimensional centre, and provably supplies nothing else — no canonical basis, no superselection structure, no internal time or scale, no multiplication carrying the value and no closing conjugation-carrying bracket — so the catalogue's twenty-three entries, each with a remedy, are the framework's map of where imported structure must begin.

## What This Simplification Omits

- The individual proofs of O1–O23, each given in the original in the form statement–proof–consequence–remedy.
- The physical readings in full (the no-go set for internal symmetry, the canonical-versus-positive trade-off, the one-mode reading, basis-freedom, and mass as a breaking rather than a product).
- The certification section's discussion of which standard theorems are invoked where, the gamma arrays, the Summary of Notation and the Further Reading.

Retained: all twenty-three statements and remedies, the count and grouping, the inertia patterns $(1,3)$ and $(3,1)$, the four complex dimensions, $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, the two central idempotents $\{0,e_t\}$, $G_N\neq\mathrm{U}(2)$, the intrinsic ceiling at $\mathrm{SU}(2)$ — with $\mathrm{SU}(3)\subset\mathrm{SU}(4)\subset\mathrm{U}(4)$ on $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ — and the mass breaking $\tfrac12(i\vec e_x-\vec e_y)$.
