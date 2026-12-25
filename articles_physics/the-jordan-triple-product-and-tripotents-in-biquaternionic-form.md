# __The Jordan Triple Product and Tripotents in Biquaternionic Form__

## Introduction

The informational sector is the Hermitian slice $\mathbb B_\Psi = H_2(\mathbb C)$ with the Jordan product $x\circ y = \tfrac12(xy+yx)$. The same slice carries a second product, the **Jordan triple product**
$$
\{x,y,z\} = \tfrac12(xyz + zyx),
$$
which is cubic, symmetric in $x$ and $z$, and linear in each of its three arguments. This article writes the triple product in biquaternionic form, recovers the Jordan product from it, computes the **tripotents** — the elements $e$ with $\{e,e,e\} = e$ — and the **Peirce decomposition** at them, and reads the results as the observables that are roots of $+1$ and the two outlooks they define.

Three facts are the content. First, the triple product is the symmetrised operator cube and equals the combination of Jordan products $\{x,y,z\} = (x\circ y)\circ z + (y\circ z)\circ x - (x\circ z)\circ y$, so that the triple system and the algebra carry the same information. Second, the tripotents of $H_2(\mathbb C)$ are $0$, $\pm I$, the rank-one projections $\pm P$ and the signed differences $2P - I$: two spheres of projections and their negatives, and the sphere of the signed differences, in addition to the isolated elements $0$, $\pm I$. Third, the Peirce decomposition $x = x_1 + x_{1/2} + x_0$ at the tripotent $e$ by $\{e,e,x\} = k x$ splits the sector into three pieces whose dimensions are $4 = 1 + 2 + 1$ at a rank-one projection, while at the signed tripotent $2P - I$ the decomposition is trivial: the triple product does not distinguish $e$ from $-e$ in the Peirce splitting, and the signed tripotent is a root of $+1$ whose square is $I$.

The article assumes [The Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html) for the idempotents and the Jordan Peirce decomposition, [The Operators of the Algebra](the-operators-of-the-algebra.html) for the multiplication operators, [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html) for the sector and its matrices, [The Lie–Jordan Decomposition of a Bilinear Product and the Jordan Triple System](../articles_maths/the-lie-jordan-decomposition-of-a-bilinear-product-and-the-jordan-triple-system.html) for the abstract Jordan triple system and [Jordan Triples with an Involution](../articles_maths/jordan-triples-with-an-involution.html) for the involutive triple systems. Throughout $\mathbb B_\Psi$ is the informational sector, identified with $H_2(\mathbb C)$ and with $JSpin_3$; $I$ is the unit, $\sigma_x,\sigma_y,\sigma_z$ the Pauli matrices, $P = P^{2} = P^{*}$ a rank-one projection, $e$ a tripotent; and no dynamics is claimed.

## The Triple Product

**Definition.** For $x,y,z\in\mathbb B_\Psi$, the **Jordan triple product** is
$$
\{x,y,z\} = \tfrac12\bigl(x\,y\,z + z\,y\,x\bigr).
$$
It is trilinear over $\mathbb R$ (in fact over $\mathbb C$ in the ambient $M_2(\mathbb C)$, restricted to the slice), symmetric under $x\leftrightarrow z$, and complex-bilinear in the ambient envelope.

**Proposition (identities).** For all $x,y,z,w\in\mathbb B_\Psi$:

1. $\{x,y,z\} = (x\circ y)\circ z + (y\circ z)\circ x - (x\circ z)\circ y$;
2. (symmetry) $\{x,y,z\} = \{z,y,x\}$;
3. (full linearisation of the cube) $\operatorname{Sym}(x,y,z) := \tfrac16\bigl[(x+y+z)^3 - (x+y)^3 - (x+z)^3 - (y+z)^3 + x^3 + y^3 + z^3\bigr] = \tfrac16\sum_{\sigma}x_{\sigma(1)}x_{\sigma(2)}x_{\sigma(3)} = \tfrac13\bigl(\{x,y,z\} + \{x,z,y\} + \{y,x,z\}\bigr)$: the fully symmetric part, which is **not** the triple product, the two differing by the alternating part;
4. $\{x,y,x\} = 2\,x\circ(y\circ x) - x^2\circ y$;
5. (the triple product determines the product) $x\circ y = \{x, 1, y\}$ on the slice with unit $1 = I$.

*Proof.* Item 1 is a direct expansion: $(x\circ y)\circ z = \tfrac14(xyz + yxz + zxy + zyx)$, $(y\circ z)\circ x = \tfrac14(yzx + zyx + xyz + xzy)$, $(x\circ z)\circ y = \tfrac14(xzy + zxy + yxz + yzx)$; adding the first two and subtracting the third leaves $\tfrac14(2xyz + 2zyx)$. Item 2 is immediate from the definition. Item 3 is the inclusion-exclusion for the homogeneous cubic $x\mapsto x^3$: of the $27$ words of length three in $x,y,z$, the combination kills the $3$ cubes and the $18$ two-letter words and leaves the $6$ three-letter words, which are $xyz, zyx, xzy, yzx, yxz, zxy$; grouping them into three pairs $\{x,y,z\}$, $\{x,z,y\}$, $\{y,x,z\}$ gives the last equality. Item 4: $x\circ(y\circ x) = \tfrac12(x(y\circ x) + (y\circ x)x) = \tfrac14(x^2y + xyx + xyx + yx^2)$ and $x^2\circ y = \tfrac12(x^2y + yx^2)$, hence $2x\circ(y\circ x) - x^2\circ y = xyx = \tfrac12(xyx + xyx) = \{x,y,x\}$; verified numerically to machine precision. Item 5: $\{x,1,y\} = \tfrac12(xy + yx) = x\circ y$.

**Remark (the pair of products).** The identity (1) says the triple product is the **same data** as the Jordan product, and (5) says the Jordan product is the same data as the triple product. The two are two readings of one trilinear form; the physics corpus uses the triple reading when the two "outer" slots are the state slots and the middle is the operator slot, and the algebra reading when the slots are added up as one observable.

**The graded form.** In the ambient $M_2(\mathbb C)$ with its star, the triple product satisfies $\{x,y,z\} = \{z,y,x\}$ and $\{x,y,z\}^* = \{z^*, y^*, x^*\}$; for $x,z$ in the anti-Hermitian part the expression $\tfrac12(xyz + zyx)$ is anti-Hermitian and the product still makes sense. For the odd extension the graded triple product is the coefficient form of the ungraded triple product in the Grassmann envelope, $\{x,y,z\} = (x\cdot y)\cdot z + (-1)^{|x|(|y|+|z|)}(y\cdot z)\cdot x - (-1)^{|z|(|x|+|y|)}(z\cdot x)\cdot y$; it is developed, with the graded symmetry, the unit identity, the tripotents and the graded Jordan triple identity, in [Jordan Superalgebras](../articles_maths/jordan-superalgebras.html), §*The Super Jordan Triple Product and Tripotents*. The odd part of the graded Lie algebra of the ambient is treated in [Graded Lie Algebras and Lie Superalgebras](../articles_maths/graded-lie-algebras-and-lie-superalgebras.html) and in [The Superalgebra Reading and the Odd Extension in Biquaternionic Form](the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form.html).

## Tripotents

**Definition.** An element $e\in\mathbb B_\Psi$ is a **tripotent** if $\{e,e,e\} = e$. For a tripotent the **Peirce spaces** are $\mathbb B_k(e) = \{x : \{e,e,x\} = k\,x\}$ for $k\in\{1,\tfrac12,0\}$.

**Proposition (three forms of the criterion).** For $e\in\mathbb B_\Psi$ the following are equivalent:

1. $\{e,e,e\} = e$;
2. $e^3 = e$;
3. the spectrum of $e$ (the two real eigenvalues of the Hermitian matrix) lies in $\{-1,0,+1\}$;
4. $e = P - Q$ with $P$, $Q$ orthogonal projections ($PQ = 0$) and $P + Q\le I$, the spectral projections of the $+1$ and $-1$ eigenspaces.

*Proof.* $\{e,e,e\} = \tfrac12(e^3 + e^3) = e^3$, so (1) $\Leftrightarrow$ (2); a Hermitian matrix satisfies $e^3 = e$ iff it satisfies $e^3 - e = 0$, i.e. its eigenvalues are roots of $t^3 - t = t(t-1)(t+1)$, i.e. (3); the spectral theorem gives (4) with $P$, $Q$ the projections onto the two eigenspaces, and conversely a difference of orthogonal projections has $e^3 = e$.

**Theorem (the tripotent set of the informational sector).** The tripotents of $\mathbb B_\Psi = H_2(\mathbb C)$ are exactly
$$
\{0\}\ \cup\ \{\pm I\}\ \cup\ \bigl\{\pm P : P^2 = P = P^{*},\ \operatorname{rank}P = 1\bigr\}\ \cup\ \bigl\{2P - I : P^2 = P = P^{*},\ \operatorname{rank}P = 1\bigr\},
$$
where the last two families are spheres $S^2$ of rank-one projections $P = \tfrac12(I + \hat n\cdot\sigma)$ and $P$ runs over the Bloch sphere. The $+1$ and $-1$ eigenspaces are the two lines $P$ and $I - P$.

*Proof.* A tripotent is $P - Q$ with $PQ = 0$ and $P+Q \le I$, and in $2\times2$ Hermitian matrices the ranks of $P$, $Q$ satisfy $\operatorname{rank}P + \operatorname{rank}Q + \operatorname{rank}(I - P - Q) = 2$. The possibilities are: $\operatorname{rank}P = 2$ (then $Q = 0$, $e = I$); $\operatorname{rank}Q = 2$ ($e = -I$); both rank $0$ ($e = 0$); $\operatorname{rank}P = 1$, $Q = 0$, giving $P$; $\operatorname{rank}Q = 1$, $P = 0$, giving $-Q$; and $\operatorname{rank}P = \operatorname{rank}Q = 1$ with $P + Q = I$, giving $P - Q = P - (I-P) = 2P - I$. The rank-one projections in $H_2(\mathbb C)$ form the sphere $S^2$ under $P\mapsto P = \tfrac12(I + \hat n\cdot\sigma)$, $\hat n\in S^2\subset\mathbb R^3$.

**Theorem (the Peirce decomposition at a tripotent).** For $e$ a tripotent, let
$$
\mathbb B_k(e) = \bigl\{x : \{e,e,x\} = k\,x\bigr\},\qquad k\in\{1,\tfrac12,0\}.
$$
Then $\mathbb B_\Psi = \mathbb B_1(e)\oplus\mathbb B_{1/2}(e)\oplus\mathbb B_0(e)$ and:

| tripotent $e$ | $\dim\mathbb B_1$ | $\dim\mathbb B_{1/2}$ | $\dim\mathbb B_0$ | pieces |
|---|---|---|---|---|
| $P$ (rank one, positive) | $1$ | $2$ | $1$ | $\mathbb R P$, $i$ times the off-diagonal block, $\mathbb R(I-P)$ |
| $-P$ | $1$ | $2$ | $1$ | $\mathbb R P$, the off-diagonal block, $\mathbb R(I-P)$ |
| $2P - I$ | $4$ | $0$ | $0$ | the whole sector |
| $\pm I$ | $4$ | $0$ | $0$ | the whole sector |
| $0$ | $0$ | $0$ | $4$ | the whole sector |

*Proof.* The operator $x\mapsto\{e,e,x\}$ is $\tfrac12(ee x + x ee) = e\circ(e\circ x)$ when $e$ is a tripotent ($e^2 = e$ for $e = P$; $e^2 = I$ for $e = 2P-I$ and $e = \pm I$). For $e = P = \operatorname{diag}(1,0)$ and $x = \begin{pmatrix}a&b\\ \bar b&c\end{pmatrix}$, $\{e,e,x\} = \begin{pmatrix}a & b/2\\ \bar b/2 & 0\end{pmatrix}$, so the eigenvalues of the operator on the four-dimensional slice are $1$ (on $\mathbb RP$), $1/2$ (on $\mathrm{span}\{\sigma_x,\sigma_y\}$), $0$ (on $\mathbb R(I-P)$): $1 + 2 + 1 = 4$. For $e = 2P - I = \sigma_z$, $e^2 = I$ and $\{e,e,x\} = \tfrac12(e^2x + xe^2) = x$: the operator is the identity and the decomposition is trivial. For $e = \pm I$ the same; for $e = 0$ the operator vanishes. The case $-P$ is the same as $P$ because $\{P,P,x\} = \{(-P),(-P),x\}$: the triple product is even in the first two slots. All the ranks were recomputed numerically from the matrices.

**Corollary.** The triple product does not separate $e$ from $-e$: the Peirce spaces at $e$ and $-e$ are equal, and $\{e,e,x\} = \{(-e),(-e),x\}$. The information in the **sign** of a tripotent is not a Peirce datum but a **spectral** datum (valuations $+1$ against $-1$); the Peirce splitting records only the **support** of the tripotent.

**Corollary (the triple Peirce and the Jordan Peirce).** At an idempotent $e = P$, the Peirce spaces of the triple system are the Peirce spaces of the Jordan algebra: $\mathbb B_1 = \mathbb R P = J_1(e)$, $\mathbb B_{1/2} = J_{1/2}(e)$ (the off-diagonal block, dimension $2$), $\mathbb B_0 = J_0(e) = \mathbb R(I-P)$. This is the identification that [The Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html) makes for the idempotent half; the triple statement extends it to the signed tripotents, whose Peirce decomposition is trivial.

**Proposition (product of Peirce spaces).** $\mathbb B_i(e)\circ\mathbb B_j(e)\subseteq\mathbb B_{i+j}(e)$ when $i+j\le 1$, and $\mathbb B_i(e)\circ\mathbb B_j(e) = 0$ when $i + j > 1$ (for $i,j\in\{0,\tfrac12,1\}$ as a triple-system product). In particular $\mathbb B_{1/2}\circ\mathbb B_{1/2}\subseteq\mathbb B_0$, $\mathbb B_1\circ\mathbb B_{1/2}\subseteq\mathbb B_{1/2}$, $\mathbb B_1\circ\mathbb B_0 = 0$.

*Proof.* The identities $[L_x, L_{e^2}]$ and $\{e,x,\{e,y,z\}\} + \ldots$ of the Jordan triple system, or directly the $2\times2$ block computation at $e = P$: the off-diagonal block times itself is diagonal (in $\mathbb B_0$ for the off-diagonal pair and in $\mathbb B_1\oplus\mathbb B_0$ for the diagonal parts), the diagonal projectors times the off-diagonal block stay off-diagonal.

## The Physics Reading

**The triple product as the two-slot composition.** $\{x,y,z\}$ is linear in the "state" slot $x$, in the "operator" slot $y$ and in the "outcome" slot $z$, and is symmetric in the two outer slots. It is the smallest expression that takes an observable $y$ and two state slots into an element of the sector; the algebra product is the case $z = 1$, the "trace out the third slot". In the biquaternion vocabulary, the triple product is the **Jordan triple product** of the informational sector, the product read with the two slots the same type of object and the middle slot the other.

**Tripotents as two-outcome observables with a sign.** A tripotent is a "$\pm1, 0$" element: the spectral theorem says it is a difference of two orthogonal projections. The rank-one tripotent $P$ is the sharp question "is the state in the ray $P$?", and $2P - I$ is the same question with the **sign** convention that the answer is $+1$ on the ray and $-1$ on its complement: the "root of $+1$" of [The Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html) in the sector's own terms. The tripotent set is two spheres (the rank-one projections and their negatives) and the sphere of signed differences $2P - I$, plus the four isolated elements $0$, $\pm I$: the sphere of signed tripotents is the Bloch sphere again. This is the sphere's third appearance — as state space (the Bloch ball boundary), as rank-one projection and as signed tripotent — and it is the same sphere in the three cases.

**The Peirce spaces at a tripotent as the block structure.** At the rank-one tripotent the slice splits into the line of the projection ($1$), the off-diagonal block ($2$), and the complementary line ($1$); this is the $1\oplus2\oplus1$ of the Peirce decomposition and it is the same splitting as at the idempotent, by the corollary. At the signed tripotent the decomposition is trivial, so the Peirce data are carried by the support and not by the sign.

**Where the graded part lives.** The odd extension is the graded triple system in which the slots can be odd; its product is the envelope product of [Jordan Superalgebras](../articles_maths/jordan-superalgebras.html), §*The Super Jordan Triple Product and Tripotents*, with the graded symmetry, the unit identity, the tripotents and the graded Jordan triple identity verified on the models. The odd part of the graded Lie algebra of the ambient $M_2(\mathbb C)$ is treated in [The Superalgebra Reading and the Odd Extension in Biquaternionic Form](the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form.html).

## Summary of the Article

The Jordan triple product of the informational sector is $\{x,y,z\} = \tfrac12(xyz + zyx)$, symmetric in $x$ and $z$ and equal to $(x\circ y)\circ z + (y\circ z)\circ x - (x\circ z)\circ y$; it is the same data as the Jordan product, by $\{x,1,y\} = x\circ y$. The tripotents satisfy $\{e,e,e\} = e^3 = e$ and are $0$, $\pm I$, $\pm P$ and $2P - I$ with $P$ a rank-one projection: the Bloch sphere in its three appearances (state, projection, signed tripotent). The Peirce decomposition $\{e,e,x\} = k x$ at a rank-one tripotent is $1\oplus2\oplus1$ and is the Jordan Peirce decomposition; at a signed tripotent it is trivial, because the triple product is even in the first two slots and does not see the sign. The graded odd extension is developed in *Jordan Superalgebras*: the envelope triple product, the graded symmetry, the unit identity, the tripotents and the graded Jordan triple identity.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb B_\Psi = H_2(\mathbb C)$ | The informational sector |
| $\{x,y,z\} = \tfrac12(xyz + zyx)$ | The Jordan triple product |
| $P$, $P = P^2 = P^*$, $\operatorname{rank}P = 1$ | A rank-one projection on the Bloch sphere |
| $e$, $\{e,e,e\} = e$ | A tripotent |
| $\mathbb B_k(e) = \{x : \{e,e,x\} = k x\}$ | The Peirce spaces, $k\in\{1,\tfrac12,0\}$ |
| $2P - I = P - (I - P)$ | The signed tripotent |
| $x\circ y = \{x,1,y\}$ | The Jordan product recovered from the triple product |

## Further Reading

- N. Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society Colloquium Publications 39, Providence, 1968), for the Jordan triple product, tripotents and Peirce spaces.
- O. Loos, *Jordan Pairs*, Lecture Notes in Mathematics 460, Springer, Berlin, 1975, and *Lectures on Jordan Triples*, Queen's University, Kingston, 1971, for the Jordan triple systems and their tripotents.
- E. Neher, *Jordan Triple Systems by the Grid Approach*, Lecture Notes in Mathematics 1280, Springer, Berlin, 1987, for the Peirce decompositions of Jordan triples.
- K. McCrimmon, *A Taste of Jordan Algebras* (Universitext, Springer, New York, 2004), for the identities of the triple product.
