# __The Operators of the Algebra (simplified)__

----> <a href="../articles_physics/the-operators-of-the-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra acting on itself has three shapes of action and no fourth — multiply on the left, on the right, or on both sides,

**The potency names.** The operators are classified by the four classes, which are the four sectors: **apotent**, **scaled idempotent**, **scaled unipotent**, **nilpotent**.

$$
L_{\tilde Q}(\tilde X)=\tilde Q\tilde X,\qquad R_{\tilde Q}(\tilde X)=\tilde X\tilde Q,\qquad T_{\tilde Q,\tilde P}(\tilde X)=\tilde Q\tilde X\tilde P,
$$

— the three shapes fill the operator space in a ladder of dimensions, the two-sided set is a cone and not a subspace whose distance from the whole space is measured by one number (the length), and the side of an operator is a coordinate of the operator and not a grading of it.

**The display is cited, not built.** The one display here that names the idempotents and the nilpotents is read through the passage stated once in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html).

## The Load-Bearing Ideas

### 1. The three shapes, their laws and their ranks

$$
L_{\tilde Q}L_{\tilde P}=L_{\tilde Q\tilde P},\qquad R_{\tilde Q}R_{\tilde P}=R_{\tilde P\tilde Q},\qquad L_{\tilde Q}R_{\tilde P}=R_{\tilde P}L_{\tilde Q},\qquad T_{\tilde Q,\tilde P}T_{\tilde R,\tilde S}=T_{\tilde Q\tilde R,\tilde S\tilde P}.
$$

Each family returns its parameter at the unit — $L_{\tilde Q}(e_t)=R_{\tilde Q}(e_t)=\tilde Q$ — so each is injective and the operator is zero exactly when the element is. The one-sided operator has rank $4$, $2$ or $0$: four on the units, two on the zero divisors, zero at zero. The two-sided operator has rank $0$, $1$, $2$ or $4$, never $3$, because in the two-dimensional model $\operatorname{rank}T_{\tilde Q,\tilde P}=\operatorname{rank}(A)\operatorname{rank}(B)$ with each factor in $\{0,1,2\}$, and three is not a product of two numbers from $\{0,1,2\}$ — the reason is arithmetic, not geometric.

The two-sided set is closed under composition and under no other operation: the composition law reads the first parameter as a representation and the second as an anti-representation; a generic sum of two two-sided operators has coefficient rank two, so the set is not a subspace, yet the sixteen products $T_{e_{\imath},e_{\jmath}}$ are a basis of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ (the generation theorem) — *the cone is not a subspace and it spans the space.* The two parameters are defined up to $(\digamma_{\mathrm{scl}}\tilde Q,\digamma_{\mathrm{scl}}^{-1}\tilde P)$, so the cone is seven complex dimensional and carries no absolute phase. On central elements the two-sided operator squares the data: $r\mapsto r^{2}$, $2a\mapsto4a^{2}$, $e^{i\theta}\mapsto1$ — the element's word has a spinor half-angle, the operator's word the full angle.

### 2. The ladder, and the length

| level | object | complex dimension |
|---|---|---|
| scalars | $\mathbb{C}e_t$ acting | $1$ |
| each one-sided family | $\operatorname{End}_L$, $\operatorname{End}_R$ | $4$ |
| their sum | $\operatorname{End}_L+\operatorname{End}_R$ | $7$ (intersection the line of the identity) |
| the two-sided set | a cone | $7$, not a subspace |
| the operator space | $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$ | $16$ (real $32$) |

The rank of an operator measures the size of its image; it does not measure how many products are needed — two operators of the same rank can need one term and four. So the length is defined by the coefficient matrix $c(F)$ in the basis $T_{e_{\imath},e_{\jmath}}$:

$$
F=\sum_{\imath,\jmath}c(F)_{\imath\jmath}\,T_{e_{\imath},e_{\jmath}},\qquad \ell(F)=\operatorname{rank}c(F)\in\{0,1,2,3,4\},
$$

the least number of two-sided operators whose sum is $F$. A single product has one nonzero entry, hence rank one; a sum of $k$ products has rank at most $k$; and a rank-$k$ matrix is a sum of $k$ rank-one matrices, each a single product. The identity has ordinary rank four and length one, and a worked example of the source has ordinary rank four and length two, so the ordinary rank does not determine the length: the rank counts the image, the length counts the factors. Membership in the cone is a determinantal condition — all sixteen $2\times2$ minors of $c(F)$ vanish — and a change of element basis conjugates $c$ by a congruence preserving its rank, so the length is a property of the operator and not of the coordinates.

### 3. The side is a coordinate, not a grading

The swap $\sigma$ that exchanges the two slots is linear, involutive, antimultiplicative, preserves rank and length, is not inner, and is the adjoint of the plain bilinear form $\mathrm{Sc}(\tilde X\tilde Y)$; its fixed space has dimension $10$ and its negated space dimension $6$. There is no multiplicative function on the operator space that is $+1$ on the left family and $-1$ on the right family, because at the unit the two families coincide and the unit of a multiplicative function is one. So the word chirality names the side, and the side is a coordinate of the operator and not a grading of it — the difference between a chirality physics can use and one it has to postulate.

### 4. Four adjoints, five families, and exactly one that keeps the sectors

Each of the algebra's four forms carries its own adjoint, and the four give five different matrices on one operator and no two agree:

$$
(L_{\tilde Q})^{\approx}=R_{\tilde Q},\qquad (L_{\tilde Q})^{*}=L_{\tilde Q^{*}},\qquad (T_{\tilde Q,\tilde P})^{\approx}=T_{\tilde P,\tilde Q},\qquad (T_{\tilde Q,\tilde P})^{*}=T_{\tilde Q^{*},\tilde P^{*}},
$$

the plain adjoint reversing the order and swapping the parameters, the Hermitian adjoint keeping the order and starring the parameters — the two ways an operator can be reflected, differing in whether the reflection touches the slots or the elements. Self-adjointness separates the parameters: the two bilinear adjoints answer to the parallel conditions $\tilde Q^{\natural}\parallel\tilde Q$, the two sesquilinear ones to a single scalar $\digamma_{\mathrm{scl}}$ with $\tilde Q^{*}=\digamma_{\mathrm{scl}}\tilde Q$; a real mixed parameter such as $e_t+2\vec e_x$ is self-adjoint for none of the four, which is the generic case.

The sector criterion: with $\mathbb{B}_\Psi=\mathrm{span}_{\mathbb{R}}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ and $\mathbb{B}_\Phi=\mathrm{span}_{\mathbb{R}}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ the fixed and negated spaces of the Hermitian conjugation, among the five families only the Hermitian pair keeps both sectors in place for every parameter:

$$
\mathrm{Sd}_{\tilde Q}=T_{\tilde Q,\tilde Q^{*}},\qquad \tilde X\longmapsto\tilde Q\tilde X\tilde Q^{*}.
$$

A one-sided family keeps a sector only for a real scalar ($L_{r e_t}$ keeps both, while $L_{\tilde Q}$ for a non-scalar unit moves a Hermitian element out of the Hermitian sector); the two-sided family keeps both exactly for the pairs $T_{\tilde Q,k\tilde Q^{*}}$ with real $\digamma_{\mathrm{scl}}$, a non-real one rotating one sector into the other. Sector stability is what makes an operator readable as a physical operation on a state space: an operator that moves a Hermitian element into the anti-Hermitian sector maps a state to a four-vector, and no renaming makes that a transformation of states.

The Hermitian pair $\mathrm{Hp}_{\tilde Q}=T_{\tilde Q,\tilde Q^{*}}$ is multiplicative, has spectrum $\{\eta_i\bar\eta_j\}$ (the pairwise products of the element's eigenvalues), trace $4\lvert Q_t\rvert^{2}$ and determinant $\lvert N\rvert^{4}$, takes the value $H(\tilde Q)$ at the identity, is singular exactly on the cone, and covers the group $CO^{+}(1,3)$ on the invertibles.

### 5. The four regimes

The two invariants $N=Q_t^{2}+B^{2}$ and $B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$ are independent, so the algebra splits into $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$, and the operators run through four regimes:

- one-sided: rank $4$ with a doubled spectrum on $\Sigma_{11}$; rank $4$ with a Jordan block ($J_2\oplus J_2$ on the Jordan line) on $\Sigma_{10}$; rank $2$ with spectrum $\{c,0\}$ on $\Sigma_{01}$; rank $2$ with a square-zero image on $\Sigma_{00}$;
- two-sided: rank $4$ with the quartet $\eta_i\bar\eta_j$ on $\Sigma_{11}$; rank $4$ with $J_3\oplus J_1$ on $\Sigma_{10}$; rank $1$, the null line, on $\Sigma_{01}$; rank $1$ with $J_2(0)\oplus0\oplus0$ on $\Sigma_{00}$.

Along a row the rank drops when the norm vanishes; along a column the eigenvalues become the four products $\eta_i\bar\eta_j$ — the scale survives as its square, the phase cancels. The polar word carries through, $L_{\tilde Q}=L_{\tilde Q_H}L_{\tilde Q_0}$ and $\mathrm{Sd}_{\tilde Q}=\mathrm{Sd}_{\tilde Q_H}\mathrm{Sd}_{\tilde Q_0}$, so the operator inherits the word of the element, and on the cone the whole operator collapses to a scalar times a partial isometry.

### 6. The reading: one operator, three tasks

A two-sided operator with the inverse element in the second slot is a change of frame; a two-sided operator with an idempotent in both slots is a measurement, and its rank is one; a one-sided operator of an exponential is a flow on the algebra, and a conjugation by the exponential a flow on the sectors. The three are not three constructions but three choices of the pair, and the element's sector decides which regime of the flow is in force. What the algebra adds to the standard readings is the identity of the actor: the same element supplies the frame, the measurement and the flow, and its sector, its norm and its spectrum travel with it — a frame change by a null element is not a frame change at all but a rank-one map, and the rank tells the reader that the transformation is not reversible.

## What the Article Does Not Claim

- No dynamics: the flows are one-parameter groups of automorphisms generated by a given element; no element is selected, no equation of motion imposed, no Hamiltonian derived, and the physical identification of the generator is an input.
- One algebra: every dimension quoted is that of the four-dimensional algebra; a composite system needs the tensor square, whose operator space and length theory differ.
- The sector reading is a reading: the four regimes are named after physical situations, but an element of a sector is a spectral type and not a causal class — the sign of the norm is a second reading, and a spectrally regular element can be spacelike.
- The four adjoints are this algebra's four forms; the count four is a property of the biquaternion algebra and its two involutions.
- The length theorem is linear algebra: it counts terms in a sum and does not claim a given physical process is realised by that sum; the Kraus reading identifies the terms with Kraus operators and is standard, but the open-system formalism is not derived here.
- The frame reading does not define a frame: whether a physical frame is a tetrad, a representative or a Hilbert basis is not decided.
- No claim about measurement: when a measurement occurs, whether collapse is physical and what selects the outcome are outside.
- The translation to $M_4(\mathbb{C})$ loses the parametrisation, the two forms and two sectors, and the question which element acts in which regime.

## Five-Sentence Summary

1. There are three shapes of action — left, right and two-sided — each injective by the unit probe, with one-sided rank $4$, $2$ or $0$ and two-sided rank never three.
2. They form a ladder: one complex dimension of scalars, four per one-sided family, seven for their sum, sixteen for the operator space, with the two-sided set a cone of dimension seven that generates the space without being a subspace.
3. The length is the rank of the coefficient matrix, the least number of two-sided terms in a sum, at most four, and it is not the ordinary rank — the identity has rank four and length one.
4. The swap of sides is antimultiplicative and not inner, so the side is a coordinate and not a grading; four adjoints give five inequivalent conditions, and only the Hermitian pair $T_{\tilde Q,\tilde Q^{*}}$ keeps both sectors for every parameter.
5. One operator serves as a frame change, a measurement and a flow according to the pair chosen, and the element's sector decides which regime is in force.

## One-Sentence Version

The algebra acting on itself has exactly three shapes laddered from dimension one to sixteen, a length that counts factors rather than image size, a side that is a coordinate rather than a grading, and a single Hermitian pair that keeps both sectors while serving as frame, measurement and flow.

## What This Simplification Omits

- The ambient-space section, the matrix-image section, the slot-swap section, the associator and Jordan-derivation section, the Hermitian-pair proofs, the twelve interpretation notes in full, the Summary of Notation and Further Reading.

Kept: the three shapes and all four laws; the unit probe; the rank trichotomy with the arithmetic reason for no rank three; the cone's two closures and its openness under addition; the generation theorem and the scaling redundancy; the central doubling; the ladder table with all dimensions; the length theorem with both directions of proof, the identity example, the sixteen minors and the congruence invariance; the swap's five properties with dimensions $10$ and $6$ and the no-multiplicative-sign argument; the four adjoints with the two product formulas, the parallel and scalar conditions and the $e_t+2\vec e_x$ generic case; the sector criterion with both sector spans, the real-scalar and real-$\digamma_{\mathrm{scl}}$ conditions and the state-space reading; the Hermitian pair's spectrum, trace, determinant, singularity and $CO^{+}(1,3)$ cover; the four regimes of both tables; the polar-word inheritance and the cone collapse; the three readings with the identity-of-the-actor point and the null frame change; all listed limits.
