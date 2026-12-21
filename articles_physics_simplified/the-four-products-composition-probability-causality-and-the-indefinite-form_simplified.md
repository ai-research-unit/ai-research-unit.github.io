# __The Four Products: Composition, Probability, Causality and the Indefinite Form (simplified)__

----> <a href="../articles_physics/the-four-products-composition-probability-causality-and-the-indefinite-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra carries exactly four general products, and they are the four settings of one rule — insert the quaternion conjugation ${}^{\natural}$ (the $\mathbb{C}$-linear anti-automorphism that fixes the central $i$ and negates the three vector units) in the first slot, the Hermitian conjugation ${}^{*}$ (coefficientwise conjugation composed with ${}^{\natural}$, conjugate-linear) in the second slot, both or neither — so the settings form the group $\mathbb{Z}_2\times\mathbb{Z}_2$, and the two dials decide the physics: the second dial decides whether the product can be iterated, the first whether its form measures or carries a cone.

The grid is closed. There is no third insertion: an anti-automorphism of $\mathbb{B}$ that fixes $e_t$ (the unit) and is $\mathbb{C}$-linear is the identity or the quaternion conjugation, and the two sesquilinear settings are its compositions with the star.

## The Load-Bearing Ideas

### 1. The four products, and what each is

| Product | Name | Scalar part | Vector part |
|---|---|---|---|
| $\tilde Q_1\tilde Q_2$ | plain bilinear | $Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)$ | $Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2$ |
| $\tilde Q_1^{\natural}\tilde Q_2$ | quaternionic bilinear | $Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2)$ | $Q_{1t}\vec Q_2-Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2$ |
| $\tilde Q_1\tilde Q_2^{*}$ | plain sesquilinear | $Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2})$ | $-Q_{1t}\overline{\vec Q_2}+\overline{Q_{2t}}\vec Q_1-\vec Q_1\times\overline{\vec Q_2}$ |
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | quaternionic sesquilinear | $Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2})$ | $-Q_{1t}\overline{\vec Q_2}-\overline{Q_{2t}}\vec Q_1+\vec Q_1\times\overline{\vec Q_2}$ |

Each is two mixed terms and a cross term: the mixed terms carry the scalar part of one factor against the vector part of the other, and the cross term is the bilinear cross product with a sign fixed by the first dial and a conjugation by the second. The four scalar parts are the four forms on the coordinates, $\sum\varepsilon_{\imath}Q_{1\imath}Q_{2\imath}$, $\sum Q_{1\imath}Q_{2\imath}$, $\sum Q_{1\imath}\overline{Q_{2\imath}}$, $\sum\varepsilon_{\imath}Q_{1\imath}\overline{Q_{2\imath}}$, with $\varepsilon=(1,-1,-1,-1)$.

Only the plain product is a multiplication in the strict sense: associative, two-sidedly unital, $\mathbb{C}$-bilinear. The quaternionic product keeps bilinearity and the left unit and loses associativity; the two sesquilinear products keep the right unit and lose bilinearity. The associativity row is the one the two dials decide jointly: it holds exactly when both slots are trivial, and each failure has the same cause — the plain product lets the parentheses be dropped, and the twisted operation then conjugates a factor and transposes two of them.

### 2. The two squares, and the separation they create

Exactly one setting makes the square of every element central:

$$
\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t,\qquad \langle\tilde Q\rangle_{\natural}=Q_t^2+Q_x^2+Q_y^2+Q_z^2 .
$$

The other three do not: at the plain setting $e_t+\vec e_x$ squares to $2\vec e_x$; at the plain sesquilinear setting $e_t+i\vec e_x$ squares to $2e_t+2i\vec e_x$; at the quaternionic sesquilinear setting $e_t+\vec e_x$ squares to $-2\vec e_x$ — in each case the square has a vector part and the scalar part is not the invariant.

The second square is Hermitian and positive semidefinite:

$$
\tilde Q\tilde Q^{*}=\Bigl(\sum_{\imath}\lvert Q_{\imath}\rvert^{2}\Bigr)e_t+\text{a Hermitian vector part},
$$

of trace $2\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ in the matrix model, of rank two off the zero-divisor cone and of rank at most one on it. The two squares are not two computations of one object: one is central and signed, with values in $\mathbb{C}$ and a null set that is a cone; the other is Hermitian and positive, with values in the centre of the Hermitian sector and a null set that is the origin alone. Everything that follows about causality and probability is a consequence of that difference.

### 3. Twelve operations: the parents and their two halves

Each product splits into a symmetric and an antisymmetric half, and in the sesquilinear case the exchange is the interchange *with the value conjugated* — the bare interchange alone returns a product of the other class, and conjugating the value repairs it. The four parents plus eight halves make twelve operations: the symmetric half keeps the scalar part (so the four parents and four symmetric parts share scalar parts), the antisymmetric half kills it, and the two central symmetrisations are scalar by construction:

$$
\tilde Q_1\bullet_{\natural}\tilde Q_2=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}e_t,\qquad
\tilde Q_1\bullet_{*}\tilde Q_2=\langle\tilde Q_1,\tilde Q_2\rangle_{*}e_t .
$$

Only two of the twelve satisfy a classical identity, and both come from the single associative parent: $\tilde Q_1\bullet\tilde Q_2$ is a Jordan product and $\tilde Q_1\wedge\tilde Q_2$ is a Lie bracket, because the symmetrisation of an associative product is a Jordan product and its antisymmetrisation a Lie bracket.

The twelve carry nine distinct vector parts: $V(\tilde Q_1^{\natural}\tilde Q_2)=V(\tilde Q_1\wedge_{\natural}\tilde Q_2)$, $V(\tilde Q_1\tilde Q_2^{*})=V(\tilde Q_1\wedge_{*}\tilde Q_2)$, and $V(\tilde Q_1\bullet_{\natural}\tilde Q_2)=V(\tilde Q_1\bullet_{*}\tilde Q_2)=0$ — these three coincidences are the only ones over $\mathbb{C}$, and the reason for the first two is the third, since the symmetric half of each quaternionic family is central.

The failures have shape and density. On the Jacobi side, $\tilde Q_1\wedge\tilde Q_2$ holds, while $\tilde Q_1\wedge_{*}\tilde Q_2$ fails on $252$ of the $512$ triples, $\tilde Q_1\wedge_{\natural}\tilde Q_2$ on $144$, $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ on $72$; the sparsest failure is the one needing a complex witness — $\tilde Q_1\wedge_{\natural*}\tilde Q_2$ on the triple $(\vec e_x,\vec e_x,i\vec e_y)$, whose cyclic sum is a nonzero multiple of $i\vec e_y$, while on real elements that bracket *is* the Lie bracket. On the Jordan side, $\tilde Q_1\bullet\tilde Q_2$ holds, while $\tilde Q_1\bullet_{*}\tilde Q_2$ fails at $7$ of the $8$ basis elements, $\tilde Q_1\bullet_{\natural}\tilde Q_2$ at $6$, $\tilde Q_1\bullet_{\natural*}\tilde Q_2$ at $4$; the witnesses are a central shift (sides differing by a multiple of $e_t$) or an outright vanishing (one side zero, the other not).

Over $\mathbb{R}$ the twelve are ten: for real elements $\tilde Q_1\wedge\tilde Q_2=\tilde Q_1\wedge_{\natural*}\tilde Q_2$ and $\tilde Q_1\bullet_{\natural}\tilde Q_2=\tilde Q_1\bullet_{*}\tilde Q_2$, because coefficientwise conjugation is the identity and the first dial changes nothing in the sesquilinear families. The collapse is a loss of information, not a simplification: a computation restricted to real elements cannot separate the members of either pair, so a property that holds for one and fails for the other is invisible there.

### 4. Four forms, four inertias — and the two squares do the two jobs

| Product | Form | Inertia on $\mathbb{B}_{\Phi}$ (material) | Inertia on $\mathbb{B}_{\Psi}$ (informational) |
|---|---|---|---|
| $\tilde Q_1\tilde Q_2$ | $\langle\cdot,\cdot\rangle$ | $(0,4)$ | $(4,0)$ |
| $\tilde Q_1^{\natural}\tilde Q_2$ | $\langle\cdot,\cdot\rangle_{\natural}$ | $(3,1)$ | $(1,3)$ |
| $\tilde Q_1\tilde Q_2^{*}$ | $\langle\cdot,\cdot\rangle_{*}$ | $(4,0)$ | $(4,0)$ |
| $\tilde Q_1^{\natural}\tilde Q_2^{*}$ | $\langle\cdot,\cdot\rangle_{\natural*}$ | $(1,3)$ | $(1,3)$ |

Two are definite on each sector and two indefinite on each — the first dial read at the level of inertias. One is definite on every subspace and of inertia $(8,0)$ on the whole space: the plain sesquilinear form, whose square root is the topological norm.

Composition. The plain product makes $\mathbb{B}$ an associative algebra over $\mathbb{C}$ with $e_t$ a two-sided unit; an element is an operation, a product is a composition, associativity says a chain of three needs no brackets, non-commutativity is the order of the operations, and the invertible elements are the reversible operations with the zero-divisor cone as the wall, $\mathbb{B}=\mathbb{B}^{\times}\sqcup\mathcal{N}$, $\tilde Q\in\mathbb{B}^{\times}\iff\langle\tilde Q\rangle_{\natural}\neq0$. The wall is not thin: $e_t+i\vec e_x$ is a zero divisor of norm zero and the plane wave of a null field sits on that cone, while $e_t+\vec e_x$ is invertible with plain form zero — so the criterion is the norm of the causal product, not the form of this one. And the plain form is a sector sign, not a metric: negative definite on the material sector, positive definite on the informational one, so it says which half an element belongs to and measures neither; the metric of the material sector is the quaternionic form, of inertia $(3,1)$, which is its negative on the same sector. A reader who takes the form of the product as the metric of spacetime gets a Euclidean four-space with no cone and must import the cone from elsewhere; the step between the two is the first dial, a reflection negating the three vector coordinates and fixing the scalar direction.

Probability. The plain sesquilinear product has the Hermitian form as scalar part, positive definite of inertia $(8,0)$ on the real algebra and definite on every subspace; its square $\tilde Q\tilde Q^{*}$ is the rank-bearing Hermitian element, rank two off the cone and at most one on it. A positive element of rank one is a pure state up to scale, of rank two mixed — the rank is the algebraic image of the distinction, which is why the cone bounds the probability reading as well as the causal one. The form is blind to the sector: on the material sector $\langle\cdot,\cdot\rangle_{*}=-\langle\cdot,\cdot\rangle$, on the informational one the two coincide, so it measures a material and an informational element on one scale. The Born rule is not derived here: that the positive definite form of the sesqualgebra is probability is the hypothesis of the informational sector; the product supplies the pairing, the norm and the $*$-unitary group, not the state space or the measurement postulate. And the probability product has no clock: the central element squares to $+e_t$, there is no nilpotent of index two, and the cone appears only at the third power.

Causality. The quaternionic bilinear product is the only one whose square is central for every element, and its value is the interval: $\langle\tilde R_\Phi\rangle_{\natural}=-r_t^{\prime\,2}+x^{2}+y^{2}+z^{2}$ on the material sector, of inertia $(3,1)$ and zero set the light cone, with $\{\langle\tilde Q\rangle_{\natural}=-m^{2}\}$ the mass shell. The value is multiplicative, $\langle\tilde Q_1^{\natural}\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\langle\tilde Q_2\rangle_{\natural}$, so the causal type of a composite is the product of the causal types, and the invertibles, zero divisors and null set are each closed under multiplication. The product is not associative and the norm does not notice: the composite of three causal operations depends on the bracket while its interval is the product of the three intervals whatever the bracket — the causal type composes even though the causal operation does not associate, which is why the interval can be invariant in a theory whose operations do not compose. One sector qualification: the product of two material elements is material exactly when they anticommute, $\tilde Q_1\tilde Q_2=-\tilde Q_2\tilde Q_1$, so the light cone is not closed under composition inside the sector — the two null directions $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ sum to a spacelike element, and the product of two null fields need not be null. What is closed is the causal *value*, not the causal element.

The indefinite form. The quaternionic sesquilinear product has the Krein form as scalar part, Hermitian and indefinite, of inertia $(2,6)$ on the real algebra and $(1,3)$ on each four-dimensional real-type subspace:

$$
\langle\tilde Q\rangle_{\natural*}=\lvert Q_t\rvert^{2}-\lvert\vec Q\rvert^{2}.
$$

An indefinite form normalises nothing — no positive unit sphere, hyperboloids instead of spheres — and its bridge to the definite form is one involution, $\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\langle\tilde Q_1^{\natural},\tilde Q_2\rangle_{*}$ with $\langle\tilde Q^{\natural},\tilde Q\rangle_{\natural*}=\lVert\tilde Q\rVert^{2}>0$, so the quaternion conjugation is the fundamental symmetry, its eigenspaces the centre and the vector subspace (complex dimensions one and three, opposite signs, mutually orthogonal). A definite form counts states; an indefinite form fixes a redundancy. On the material sector the Krein form is minus the interval, so the connection form and the causal form are one form read with a sign; on the informational sector they coincide.

## What the Article Does Not Claim

- The naming is a reading and not a theorem: the algebra proves the four settings, the property table, the two squares and the twelve operations, not that a theory needs exactly four products or that the four jobs are these four.
- The four jobs are form-level statements; for a general element the four forms are four different complex numbers and do not agree, and an identity on a real-type subspace does not make two products equal there.
- The sector dictionary is a convention: that $\mathbb{B}_{\Phi}$ is spacetime and $\mathbb{B}_{\Psi}$ the state side is the corpus's hypothesis, stated elsewhere.
- The counts are basis-dependent: $252$, $144$, $72$ and $7$, $6$, $4$ are counts on the eight-element basis, the shape of each failure, not invariants of the bracket.
- No product is derived from its job, and no job from its product; the entry derives no dynamics, no state space, no mass spectrum, no symmetry group and no measurement postulate.
- Entanglement is not a fifth row: each of the twelve is a map $\mathbb{B}\times\mathbb{B}\to\mathbb{B}$, while a correlation is a property of one element of the tensor square $\mathbb{B}\otimes\mathbb{B}$ and the partial trace is a map on that square — a fifth row would need a fifth setting of the two dials, and there is none.

## Five-Sentence Summary

1. The four products are the four settings of one rule, the insertions of ${}^{\natural}$ in the first slot and ${}^{*}$ in the second, forming $\mathbb{Z}_2\times\mathbb{Z}_2$ with no fifth setting because an anti-automorphism fixing the unit is the identity or the quaternion conjugation.
2. The second dial decides iterability — a bilinear product has a left unit and a monoid of left multiplications — and the first decides definiteness, the plain first slot giving forms definite on each sector and the quaternionic one an indefinite form whose null set is the zero-divisor cone.
3. Only the plain product is associative and two-sidedly unital, only the quaternionic bilinear square is central and equals the interval, and only the plain sesquilinear square is Hermitian, positive and rank-bearing.
4. The twelve operations are the four parents with their symmetric and antisymmetric halves, of which only the plain product's two halves satisfy a classical identity, the Jordan product and the Lie bracket, and the Jacobi failures count $252$, $144$, $72$ triples while the Jordan failures count $7$, $6$, $4$ elements.
5. Probability is the only definite form and has no clock, causality is the only multiplicative norm so the causal type composes although the operation does not associate, and the indefinite Krein form of inertia $(2,6)$ has the quaternion conjugation as its fundamental symmetry.

## One-Sentence Version

Two independent dials generate exactly four products — composition, probability, causality and constraint — and the algebra's own theorems then fix which one is associative, which square is central, which square is positive, and which form carries a cone.

## What This Simplification Omits

- The readings I.6.a to I.6.m as separate sections (the two dials, composability, the sector sign, the rank-bearing square, the absence of a clock, the phase loop, causality, constraint, the complex witness, the plain column, the two halves, the ten of $\mathbb{R}$, the indefinite-band idempotents), the Summary of Notation and the Further Reading.

Kept: the two-dial rule with the closure argument; the four-product table with scalar and vector parts; the property statements (associativity, units, bilinearity, iterability); the two squares with all three counterexamples, the trace and the rank behaviour; the twelve operations with the conjugated exchange, the two central symmetrisations and the two classical identities; the nine vector-part classes; the failure counts with the complex witness; the twelve-to-ten collapse; the inertia table; the composition reading with both cone examples and the sector-sign warning; the probability reading with the rank criterion, the $(8,0)$ inertia, the sector blindness and the Born-rule caveat; the causality reading with multiplicativity, non-associativity, the anticommutation qualification and the null-direction counterexample; the Krein form with $(2,6)$, $(1,3)$ and the fundamental symmetry; and the entanglement exclusion.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the product's own split, and the projection read is the composition weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
