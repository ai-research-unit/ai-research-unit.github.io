# __The Centre Subspace and the Vector Subspace__

## Introduction

The quaternion conjugation ${}^{\natural}$ is the $\mathbb{C}$-linear involution of the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ that fixes the scalar line and negates the vector part. Its fixed and anti-fixed spaces are the two **scalar–vector subspaces** of this article:

$$
\mathbb{B}_{C}=\{\tilde Q\in\mathbb{B}:\tilde Q^{\natural}=\tilde Q\},\qquad
\mathbb{B}_{V}=\{\tilde Q\in\mathbb{B}:\tilde Q^{\natural}=-\tilde Q\}.
$$

They are complementary, of real dimensions $2$ and $6$, and their direct sum is the whole algebra,

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{C}\oplus\mathbb{B}_{V}\;},
$$

the **scalar–vector decomposition** of the algebra. The centre subspace is the centre $Z(\mathbb{B})$ viewed as a real vector space; the vector subspace is the kernel of the scalar-part map and the vector part of the algebra. This article defines the two spaces, their bases and roles, the scalar–vector complementary decomposition, the four coordinate blocks and the three decompositions into which they enter, the sign patterns of the involutions, and the particular forms of the matrices in each of the three matrix representations of $\mathbb{B}$.

The algebra and its conjugations are *The Plain Bilinear Product* and *The Four Conjugations*. The other two pairs are *The Hermitian Subspace and the Anti-Hermitian Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

## Definitions and Bases

### The Centre Subspace

**Definition.** The **centre subspace** is the fixed space of the quaternion conjugation:

$$
\mathbb{B}_{C}=\left\{\tilde Q\in\mathbb{B}:\tilde Q^{\natural}=\tilde Q\right\}.
$$

**Coordinate condition.** Writing $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, the condition $\tilde Q^{\natural}=\tilde Q$ forces $Q_x=Q_y=Q_z=0$, so

$$
\tilde Q=Q_te_t,\qquad Q_t\in\mathbb{C}.
$$

The subspace is therefore the complex scalar line $\mathbb{C}e_t$.

**Basis and dimension.** The real basis is

$$
e_t,\ ie_t ,
$$

and $\dim_{\mathbb{R}}\mathbb{B}_{C}=2$. Over $\mathbb{C}$ the line has complex dimension one.

**Role.** The subspace is the centre of the algebra, $Z(\mathbb{B})=\mathbb{B}_{C}$, and a commutative subalgebra isomorphic to the field $\mathbb{C}$. It is a two-sided ideal of $\mathbb{B}$. The algebra-theoretic centre is *Centre, Invertibles, Zero Divisors and Division Algebras*; its centrality is *The Ideals, the Centre and the Simplicity of $M_2(\mathbb{C})$*; here the same line is read as the two-dimensional real subspace fixed by ${}^{\natural}$. It is the only remarkable subspace of real dimension two.

### The Vector Subspace

**Definition.** The **vector subspace** is the anti-fixed space of the quaternion conjugation, equivalently the complement of the scalar line:

$$
\mathbb{B}_{V}=\left\{\tilde Q\in\mathbb{B}:\tilde Q^{\natural}=-\tilde Q\right\}
=\left\{\tilde Q\in\mathbb{B}:\operatorname{Sc}(\tilde Q)=0\right\}.
$$

**Coordinate condition.** The scalar coefficient vanishes:

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_k\in\mathbb{C}.
$$

**Basis and dimension.** The real basis is

$$
\vec e_x,\ \vec e_y,\ \vec e_z,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z ,
$$

and $\dim_{\mathbb{R}}\mathbb{B}_{V}=6$. Over $\mathbb{C}$ it has complex dimension three.

**Role.** The subspace is not a subalgebra under the plain product: the product of two pure vectors has a scalar part $-\langle\vec Q_1,\vec Q_2\rangle$ and a vector part $\vec Q_1\times\vec Q_2$. It is closed under the commutator,

$$
[\tilde Q_1,\tilde Q_2]=2\,\vec Q_1\times\vec Q_2 ,
$$

and is therefore a real Lie algebra of dimension six. It is the kernel of the scalar-part map $\tilde Q\mapsto\operatorname{Sc}(\tilde Q)$ and is invariant under multiplication by $i$. Its quotient by it recovers the scalar line, $\mathbb{B}/\mathbb{B}_{V}\cong\mathbb{C}$.

## The Four Coordinate Blocks

The algebra has four real coordinate blocks:

$$
A_1=\mathbb{R}e_t,\qquad A_2=\mathbb{R}(ie_t),\qquad
B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\qquad
B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$

The scalar blocks have dimension $1$, the vector blocks dimension $3$. The two subspaces of this article are

$$
\mathbb{B}_{C}=A_1\oplus A_2,\qquad
\mathbb{B}_{V}=B_1\oplus B_2.
$$

Thus the centre is the sum of the two scalar blocks and the vector subspace is the sum of the two vector blocks. Their intersection is $\{0\}$ and their sum is the algebra, as the block dimensions give $2+6=8$.

Under the identification $\mathbb{B}\cong\mathrm{Cl}_{3,0}(\mathbb{R})$ sending the Clifford generators to $i\vec e_k$, the four blocks are the four Clifford grades:

| block | $A_1$ | $B_2$ | $B_1$ | $A_2$ |
|---|---|---|---|---|
| grade | $0$ | $1$ | $2$ | $3$ |
| basis | $e_t$ | $i\vec e_x,i\vec e_y,i\vec e_z$ | $\vec e_x,\vec e_y,\vec e_z$ | $ie_t$ |

Grade zero is the real scalar line, grade one the imaginary pure quaternions, grade two the real pure quaternions and grade three the imaginary scalar line. The real quaternion vector part is the grade-two part while the geometric vectors of the Clifford reading are the grade-one part; the two names do not agree, and the literature on the algebra records the trap. The six remarkable subspaces are therefore the sums of grades

$$
\boxed{\; \mathbb{B}_{C}=\text{grade }0\oplus\text{grade }3, \quad \mathbb{B}_{V}=\text{grade }1\oplus\text{grade }2, \quad \mathbb{B}_{H}=\text{grade }0\oplus\text{grade }2 \;},
$$
$$
\boxed{\; \mathbb{B}_{iH}=\text{grade }1\oplus\text{grade }3, \quad \mathbb{B}_{\Psi}=\text{grade }0\oplus\text{grade }1, \quad \mathbb{B}_{\Phi}=\text{grade }2\oplus\text{grade }3 \;}.
$$

The pairwise block table, the intersections, the sums and the full dimension tables of the six remarkable subspaces are in *Relations Between the Subspaces of the Biquaternion Algebra*. There the four blocks are the common intersections of the subspaces that contain them, each remarkable subspace is the sum of one scalar block and one vector block, and two subspaces meet in the blocks they share.

## The Complementary Decomposition

Every biquaternion is uniquely a scalar plus a pure vector:

$$
\tilde Q=\tilde Q_{C}+\tilde Q_{V},\qquad
\tilde Q_{C}\in\mathbb{B}_{C},\quad \tilde Q_{V}\in\mathbb{B}_{V},
$$

with the real-linear projections

$$
\tilde Q_{C}=\operatorname{Sc}(\tilde Q)=\frac12\left(\tilde Q+\tilde Q^{\natural}\right)=Q_te_t,\qquad
\tilde Q_{V}=\operatorname{Vec}(\tilde Q)=\frac12\left(\tilde Q-\tilde Q^{\natural}\right)=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z.
$$

Here ${}^{\natural}$ fixes $\tilde Q_C$ and negates $\tilde Q_V$. The intersection is $\{0\}$, because an element fixed and negated by the same map is zero, and the two real dimensions add to $2+6=8$, so the sum is all of $\mathbb{B}$. This is the **scalar–vector decomposition**

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{C}\oplus\mathbb{B}_{V}\;},
$$

a vector-space decomposition, not a decomposition into two subalgebras: the centre is a subalgebra, the vector subspace is only a Lie subalgebra under the commutator. It is the unique decomposition into the centre and its complement determined by the quaternion conjugation.

The complex structure $J(\tilde Q)=i\tilde Q$ preserves both summands, since multiplication by the central $i$ sends a scalar to a scalar and a vector to a vector:

$$
J(\mathbb{B}_{C})=\mathbb{B}_{C},\qquad J(\mathbb{B}_{V})=\mathbb{B}_{V}.
$$

Thus the centre and the vector subspace are the only two remarkable subspaces that are complex subspaces of $\mathbb{B}$; they have complex dimensions $1$ and $3$. The other four remarkable subspaces are real forms exchanged in pairs by $J$.

## The Three Decompositions and Their Pairings

The six remarkable subspaces form three complementary pairs, one for each non-identity involution of the Klein group:

| decomposition | pair | real dimensions | involution |
|---|---|---|---|
| scalar–vector | $\mathbb{B}_{C}\oplus\mathbb{B}_{V}$ | $2+6$ | ${}^{\natural}$ |
| real–imaginary (quaternion) | $\mathbb{B}_{H}\oplus\mathbb{B}_{iH}$ | $4+4$ | ${}^{\natural}{}^{*}=\bar{\cdot}$ |
| Hermitian–anti-Hermitian | $\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ | $4+4$ | ${}^{*}$ |

In terms of the four coordinate blocks the three decompositions are the three pairings of the four blocks:

$$
\begin{aligned}
\mathbb{B}_{C}\oplus\mathbb{B}_{V}&=(A_1\oplus A_2)\oplus(B_1\oplus B_2),\\
\mathbb{B}_{H}\oplus\mathbb{B}_{iH}&=(A_1\oplus B_1)\oplus(A_2\oplus B_2),\\
\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}&=(A_1\oplus B_2)\oplus(A_2\oplus B_1).
\end{aligned}
$$

**Why exactly three.** Each four-dimensional remarkable subspace is a sum of one scalar block and one vector block. The scalar blocks have dimension $1$, the vector blocks have dimension $3$, and the only way to obtain dimension $4$ from the blocks is $1+3$. There are two choices of scalar block and two choices of vector block, giving the four subspaces
$A_1\oplus B_1=\mathbb{B}_{H}$, $A_1\oplus B_2=\mathbb{B}_{\Psi}$, $A_2\oplus B_1=\mathbb{B}_{\Phi}$ and $A_2\oplus B_2=\mathbb{B}_{iH}$; these pair into the quaternion decomposition and the Hermitian decomposition. The remaining decomposition uses both scalar blocks against both vector blocks and is the centre–vector decomposition. A four-element set has exactly three partitions into two pairs, so there are exactly three decompositions. The reversal $\flat=-{}^{*}$ adds no fourth, since it has the same two Hermitian spaces with the signs exchanged.

## The Complex Structure and the Subspace Classes

The central imaginary gives the real-linear map $J:\tilde Q\mapsto i\tilde Q$ with $J^2=-\mathrm{id}$. It is not one of the four conjugations, and its action on the blocks is immediate: since $i(q+iq')=-q'+iq$ on the coefficients,

$$
J(A_1)=A_2,\qquad J(A_2)=A_1,\qquad J(B_1)=B_2,\qquad J(B_2)=B_1.
$$

A subspace made of a block together with its image is therefore stable, and a subspace made of the images of another is exchanged with it:

$$
J(\mathbb{B}_{C})=\mathbb{B}_{C},\qquad J(\mathbb{B}_{V})=\mathbb{B}_{V},\qquad J(\mathbb{B}_{H})=\mathbb{B}_{iH},\qquad J(\mathbb{B}_{iH})=\mathbb{B}_{H},
$$

$$
\boxed{\; J(\mathbb{B}_{\Psi})=\mathbb{B}_{\Phi},\qquad J(\mathbb{B}_{\Phi})=\mathbb{B}_{\Psi} \;}.
$$

Each of the four conjugations preserves every remarkable subspace, while $J$ preserves the centre and the vector subspace and exchanges the quaternion pair and the Hermitian pair. Under the group generated by the four conjugations together with $J$, the six subspaces therefore fall into four classes: the centre, the vector subspace, the quaternion pair and the Hermitian pair.

## The Lattice of the Fixed Spaces

The three decompositions come from the three involutions ${}^{\natural}$, $\bar{\cdot}$ and ${}^{*}$. Including the reversal $\flat=-{}^{*}$ gives four involutions and, for each, a fixed and an anti-fixed space; the reversal has the same two spaces as ${}^{*}$ with the signs exchanged, so eight labelled spaces reduce to the six remarkable subspaces.

| involution | fixed space | anti-fixed space | generated by |
|---|---|---|---|
| ${}^{\natural}$ | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ | the complex structure and the vector structure |
| $\bar{\cdot}$ | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ | the real structure |
| ${}^{*}$ | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ | the Hermitian structure |
| $\flat$ | $\mathbb{B}_{\Phi}$ | $\mathbb{B}_{\Psi}$ | the reversal |

Only the Hermitian pair is counted twice, since $\{\tilde Q:\tilde Q^{\flat}=\tilde Q\}=\mathbb{B}_{\Phi}$ and $\{\tilde Q:\tilde Q^{\flat}=-\tilde Q\}=\mathbb{B}_{\Psi}$ are the fixed and anti-fixed equations of ${}^{*}$ read with the opposite labels.

Over the coordinate blocks the subspaces sit at the following levels of dimension, ordered from the whole algebra down to the origin:

| level | subspaces |
|---|---|
| $\mathbb{B}$ | the whole algebra, dimension $8$ |
| the sums | $\mathbb{B}_{C}+\mathbb{B}_{V}$, $\mathbb{B}_{H}+\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}+\mathbb{B}_{\Phi}$ — all equal to $\mathbb{B}$ |
| the four-dimensional spaces | $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ |
| the three-dimensional triples | $\langle \vec e_x,\vec e_y,\vec e_z\rangle=\mathbb{B}_{V}\cap\mathbb{B}_{H}$, $\langle i\vec e_x,i\vec e_y,i\vec e_z\rangle=\mathbb{B}_{V}\cap\mathbb{B}_{\Psi}$ |
| the two-dimensional centre | $\mathbb{B}_{C}=\langle e_t\rangle\oplus\langle ie_t\rangle$ |
| the one-dimensional lines | $\langle e_t\rangle$, $\langle ie_t\rangle$ |
| the origin | $0$ |

The object is not a chain, and it is not closed under sum: it is the union of the three decompositions of $\mathbb{B}$ rather than a single distributive lattice. Its intersections are the meets, its sums are the joins wherever the sum does not reach the top, and its skeleton is the block table, namely the three decompositions of the four coordinate blocks.

## The Involutions as Sign Patterns

The four conjugations preserve both the centre and the vector subspace. The following table gives the multiplicity of $-1$ for each conjugation on each of the two spaces, as a fraction of the real dimension.

| conjugation | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ |
|---|---|---|
| ${}^{\natural}$ | $0$ of $2$ | $6$ of $6$ |
| $\bar{\cdot}$ | $1$ of $2$ | $3$ of $6$ |
| ${}^{*}$ | $1$ of $2$ | $3$ of $6$ |
| $\flat$ | $1$ of $2$ | $3$ of $6$ |

The natural conjugation fixes the centre and negates the whole vector subspace. The coefficient conjugation, the star and the reversal each negate one of the two real centre directions and three of the six real vector directions.

The full table over the six subspaces is obtained by reading the same multiplicities on the other two pairs in *The Hermitian Subspace and the Anti-Hermitian Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*. The coordinates negated by ${}^{*}$ are exactly those negated by one of $\bar{\cdot}$ and ${}^{\natural}$ but not by both, so the multiplicities compose by symmetric difference and the table exhibits ${}^{*}=\bar{\cdot}\circ{}^{\natural}$. On the quaternion subspace, for instance, $\bar{\cdot}$ negates none of the four coordinates and ${}^{\natural}$ negates the three vector ones, so ${}^{*}$ negates the same three and the multiplicity is $3$; on $\mathbb{B}_{\Psi}$, $\bar{\cdot}$ and ${}^{\natural}$ negate the same three coordinates, and those cancel, leaving multiplicity $0$. Two consequences follow: no subspace other than the centre is fixed pointwise by more than one of the four conjugations, and the remarkable subspaces are pairwise distinct as sets; and a subspace is fixed pointwise by exactly those conjugations whose multiplicity of $-1$ on it vanishes.

## Matrix Representations

The three representations are the axis-free $M_4(\mathbb{C})$ representation, the $M_2(\mathbb{C})$ Pauli representation and the $4\times4$ $M_4(\mathbb{C})$ Pauli representation. In each one the centre is the scalar subalgebra of matrices, and the vector subspace is the traceless part inside the matrix image. The trace, determinant, characteristic polynomial, eigenvalues and rank are recorded for both spaces in each representation.

### $M_4(\mathbb{C})$ Axis-Free Representation

Let $M=L_{\mathrm{axf}}(\tilde Q)$ and let $B^2=Q_x^2+Q_y^2+Q_z^2$.

**The centre.** For $\tilde Q=Q_te_t$,

$$
M=Q_t\mathrm I_4 ,
$$

so the centre is the set of scalar matrices. Its invariants are

$$
\operatorname{Tr}M=4Q_t,\qquad
\det M=Q_t^4,\qquad
\chi_M(X)=(X-Q_t)^4 ,
$$

with eigenvalue $Q_t$ of multiplicity four. The rank is $4$ for $Q_t\neq0$ and $0$ at the origin. The right matrix is $R_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4$ as well.

**The vector subspace.** For $\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$,

$$
M=
\begin{pmatrix}
0&-Q_x&-Q_y&-Q_z\\
Q_x&0&-Q_z&Q_y\\
Q_y&Q_z&0&-Q_x\\
Q_z&-Q_y&Q_x&0
\end{pmatrix},
$$

which is traceless and complex antisymmetric. Its invariants are

$$
\operatorname{Tr}M=0,\qquad
\det\mathsf M_2(\tilde Q)=B^2,\qquad
\det M=(B^2)^2,\qquad
\chi_M(X)=(X^2+B^2)^2,
$$

with eigenvalues $iB$ and $-iB$, each of multiplicity two, where $B$ is either square root of $B^2$. The rank is $4$ when $B^2\neq0$, is $2$ on the isotropic cone $B^2=0$ away from the origin, and is $0$ at the origin.

The right matrix $R_{\mathrm{axf}}(\tilde Q)$ is traceless and complex antisymmetric on a pure vector and is $Q_t\mathrm I_4$ on the centre; it has the same trace, determinant, characteristic polynomial, eigenvalues and rank. The scalar condition defines the centre exactly inside either image; the traceless condition defines the vector subspace only inside the images $\mathbb{B}_L$ and $\mathbb{B}_R$, since the ambient $M_4(\mathbb{C})$ has a much larger traceless subspace.

### $M_2(\mathbb{C})$ Pauli Representation

In the compressed model the matrix is $A=\mathsf M_2(\tilde Q)$ itself.

**The centre.** The centre consists of the scalar matrices

$$
A=Q_t\mathrm I_2,\qquad Q_t\in\mathbb{C},
$$

with trace $2Q_t$, determinant $Q_t^2$, characteristic polynomial $(X-Q_t)^2$, eigenvalue $Q_t$ twice, and rank $2$ for $Q_t\neq0$. The real basis is $\mathrm I_2$ and $i\mathrm I_2$. The condition that $A$ is a scalar matrix is exact on all of $M_2(\mathbb{C})$.

**The vector subspace.** The vector part consists of the traceless matrices

$$
A=
\begin{pmatrix}
-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&iQ_z
\end{pmatrix},
$$

with trace $0$, determinant $B^2$, characteristic polynomial $X^2+B^2$ and eigenvalues $iB,-iB$. The rank is $2$ when $B^2\neq0$, $1$ on the isotropic cone $B^2=0$ away from the origin, and $0$ at the origin. The condition $\operatorname{Tr}A=0$ is exact on all of $M_2(\mathbb{C})$, since the traceless $2\times2$ matrices have complex dimension three, hence real dimension six. The real basis is

$$
\vec e_x\mapsto-i\sigma_1,\quad
\vec e_y\mapsto-i\sigma_2,\quad
\vec e_z\mapsto-i\sigma_3,
\qquad
i\vec e_k\mapsto\sigma_k\quad(k=x,y,z),
$$

where $\sigma_1,\sigma_2,\sigma_3$ are the Pauli matrices. The right matrix is $A^{\mathsf T}$; it is traceless whenever $A$ is, and the scalar matrix is its own transpose.

### $M_4(\mathbb{C})$ Pauli Representation

Let $M=L_{\mathrm{pau}}(\tilde Q)=\mathrm I_2\otimes A$ with $A=\mathsf M_2(\tilde Q)$.

**The centre.** For $\tilde Q=Q_te_t$,

$$
A=Q_t\mathrm I_2,\qquad M=Q_t\mathrm I_4 ,
$$

the same scalar matrices as in the axis-free frame. The block has trace $2Q_t$, determinant $Q_t^2$, characteristic polynomial $(X-Q_t)^2$ and eigenvalue $Q_t$ twice; the full matrix has trace $4Q_t$, determinant $Q_t^4$, characteristic polynomial $(X-Q_t)^4$ and eigenvalue $Q_t$ of multiplicity four.

**The vector subspace.** For $\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$,

$$
A=
\begin{pmatrix}
-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&iQ_z
\end{pmatrix},
$$

which is traceless, and

$$
M=\mathrm I_2\otimes A=
\begin{pmatrix}
A&0\\0&A
\end{pmatrix}.
$$

The block has trace $0$, determinant $B^2$, characteristic polynomial $X^2+B^2$ and eigenvalues $iB,-iB$; the full matrix has trace $0$, determinant $(B^2)^2$, characteristic polynomial $(X^2+B^2)^2$ and eigenvalues $iB,-iB$ each twice. The rank is $4$ when $B^2\neq0$, $2$ on the isotropic cone away from the origin, and $0$ at the origin.

The right matrix is $A^{\mathsf T}\otimes\mathrm I_2$. The transpose of a traceless matrix is traceless, and the scalar matrix is unchanged, so the right matrix satisfies the same conditions and has the same invariants. As in the axis-free frame, the traceless condition is exact only inside the matrix image $\mathbb{B}_R$.


| representation | centre condition | vector condition | trace | determinant | eigenvalues |
|---|---|---|---|---|---|
| $M_4(\mathbb{C})$ axis-free, $M$ | $M=Q_t\mathrm I_4$ | $M$ traceless, antisymmetric in image | $4Q_t$ / $0$ | $Q_t^4$ / $(B^2)^2$ | $Q_t$ ($\times4$) / $\pm iB$ (each $\times2$) |
| $M_2(\mathbb{C})$ Pauli, $A$ | $A=Q_t\mathrm I_2$ | $A$ traceless | $2Q_t$ / $0$ | $Q_t^2$ / $B^2$ | $Q_t$ ($\times2$) / $\pm iB$ |
| $M_4(\mathbb{C})$ Pauli, $M=\mathrm I_2\otimes A$ | $A=Q_t\mathrm I_2$ | $A$ traceless | $4Q_t$ / $0$ | $Q_t^4$ / $(B^2)^2$ | $Q_t$ ($\times4$) / $\pm iB$ (each $\times2$) |
| $M_4(\mathbb{C})$ Pauli, block $A$ | $A=Q_t\mathrm I_2$ | $A$ traceless | $2Q_t$ / $0$ | $Q_t^2$ / $B^2$ | $Q_t$ ($\times2$) / $\pm iB$ |

## Closure and Worked Examples

**Closure.** The centre is a commutative subalgebra and a two-sided ideal; it is closed under the plain product. The vector subspace is not a subalgebra: the product of two pure vectors is $-\langle\vec Q_1,\vec Q_2\rangle e_t+\vec Q_1\times\vec Q_2$, with a nonzero scalar part in general. It is closed under the commutator, $[\tilde Q_1,\tilde Q_2]=2\vec Q_1\times\vec Q_2$, and under multiplication by $i$. The centre and the vector subspace are each preserved by the four conjugations and by $J$.

**Worked example.** For $\tilde Q=(2+i)e_t+3\vec e_x+i\vec e_y-4\vec e_z$ the scalar–vector decomposition is

$$
\tilde Q_{C}=(2+i)e_t,\qquad
\tilde Q_{V}=3\vec e_x+i\vec e_y-4\vec e_z .
$$

For the element $\tilde Q=3\vec e_x+i\vec e_y$, its real part $3\vec e_x$ lies in the real vector block $B_1$ and its imaginary part $i\vec e_y$ in the imaginary vector block $B_2$, while both scalar blocks carry nothing. Every subspace containing it must contain both $B_1$ and $B_2$, and the only sum of two blocks that does so is $\mathbb{B}_{V}=B_1\oplus B_2$: the element lies in the vector subspace and in none of the other five. The two parts lie in the three-dimensional intersections $B_1=\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}$ and $B_2=\mathbb{B}_{iH}\cap\mathbb{B}_{\Psi}$. In the $M_2(\mathbb{C})$ model this vector element has block

$$
A= 
\begin{pmatrix}
0&-4i\\
-2i&0
\end{pmatrix},
$$

which is traceless and has determinant $8$, agreeing with $B^2=3^2+i^2=8$. The centre element $(2+i)e_t$ has block $(2+i)\mathrm I_2$.

## The Four General Products, the Four Forms and the Four Algebraic Norms

### The Centre Subspace

**The centre is both a Jordan algebra and a Lie algebra, and it is the only subspace that is a Lie algebra for all four products.** A central element is $Ae_t$ with $A\in\mathbb{C}$. The subspace is the fixed set of the quaternion conjugation ${}^{\natural}$, of real dimension two and complex dimension one, and it is the centre of the algebra. In the blocks of *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace* it is $A_1\oplus A_2$.

#### The Four General Products

Because $Ae_t$ commutes with every element, the two products built on ${}^{\natural}$ are the plain product of the scalars, and the two built on ${}^{*}$ conjugate the second scalar:

$$
(Ae_t)(Ce_t)=(Ae_t)^{\natural}(Ce_t)=ACe_t,\qquad
(Ae_t)(Ce_t)^{*}=(Ae_t)^{\natural}(Ce_t)^{*}=A\overline{C}e_t.
$$

The two bilinear products therefore coincide on the centre, as do the two sesquilinear ones, and **all four keep the centre inside itself**; the first pair is the multiplication of $\mathbb{C}$ read inside the algebra. The centre is, with the quaternion subspace, one of the two subspaces closed under the product, and it is the only one of the six that is commutative for the two bilinear products, where it is the field $\mathbb{C}$ and is associative; the two sesquilinear products are neither commutative nor associative.

**The symmetrisation.** The symmetrised general plain bilinear product is again the multiplication of $\mathbb{C}$, and the symmetrised general quaternionic bilinear product is the same function:

$$
(Ae_t)\bullet_{\mathrm{pl}}(Be_t)=(Ae_t)\bullet(Be_t)=ABe_t.
$$

The centre is therefore a **Jordan algebra** for those two products, namely the field $\mathbb{C}$ itself. The two sesquilinear symmetrisations stay in the centre as well, but give **no Jordan algebra**: their common value,

$$
(Ae_t)\bullet_{*}(Be_t)=(Ae_t)\bullet_{\natural*}(Be_t)=\operatorname{Re}(A\overline{B})\,e_t,
$$

is commutative but only real-bilinear, and the Jordan identity fails. The failure is at $x=ie_t$, where $x\bullet_{*}x=e_t$, so that the two sides of $(x\bullet_{*}x)\bullet_{*}(x\bullet_{*}x)=x\bullet_{*}\bigl(x\bullet_{*}(x\bullet_{*}x)\bigr)$ are $e_t$ and $0$.

**The bracket.** The two bilinear brackets vanish on the centre, which is therefore an **abelian Lie algebra** for both. The two sesquilinear brackets do not vanish, and they agree:

$$
[Ae_t,Be_t]_{*}=[Ae_t,Be_t]_{\natural*}=2i\,\operatorname{Im}(A\overline{B})\,e_t.
$$

The bracket of two central elements is a real multiple of $ie_t$, so the derived subalgebra is the line $\mathbb{R}(ie_t)$, of dimension one and solvable. The algebra is not abelian, since $[e_t,ie_t]_{*}=[e_t,ie_t]_{\natural*}=-2ie_t$, and Jacobi holds. The real span of $e_t$ and $ie_t$ under that bracket is the **two-dimensional non-abelian Lie algebra**, the only one of dimension two up to isomorphism. The centre is thus a **Lie algebra for all four general products**: the one-dimensional abelian algebra for the two bilinear ones and the two-dimensional non-abelian algebra for the two sesquilinear ones.

#### The Four Forms

On the centre the four forms collapse to two, the plain with the quaternionic and the Hermitian with the Krein:

$$
\langle\tilde Q_1,\tilde Q_2\rangle=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=AC,\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=A\overline{C}.
$$

The first is the complex quadratic form $AC$ of the pair, the second the Hermitian form $A\overline{C}$. The collapse has one reason: the quaternion conjugation fixes the centre, so the first slot of the product is idle there and the difference between the plain and the quaternionic families disappears.

Writing $A=a+ib$ and $C=c+id$ with real coordinates,

$$
AC=(ac-bd)+i(ad+bc),\qquad
A\overline{C}=(ac+bd)+i(bc-ad).
$$

The first has a real part of inertia $(1,1)$ and an imaginary part $\sigma_{\mathrm{pl}}=\sigma_{\natural}=ad+bc$, symmetric and of rank $2$; the second has a positive definite real part of inertia $(2,0)$ and an imaginary part $\omega_{*}=\omega_{\natural*}=bc-ad$, alternating, of rank $2$. In the complex basis $(e_t)$ the Gram matrix of each of the four is the single entry

$$
\langle\cdot,\cdot\rangle=\langle\cdot,\cdot\rangle_{\natural}=\langle\cdot,\cdot\rangle_{*}=\langle\cdot,\cdot\rangle_{\natural*}=(1),
$$

non-singular, so all four restrictions are non-degenerate. In the real basis $(e_t,ie_t)$ the two parts are

$$
g_{\mathrm{pl}}=g_{\natural}=\begin{pmatrix}1&0\\ 0&-1\end{pmatrix},\qquad
\sigma_{\mathrm{pl}}=\sigma_{\natural}=\begin{pmatrix}0&1\\ 1&0\end{pmatrix},\qquad
g_{*}=g_{\natural*}=\mathrm I_2,\qquad
\omega_{*}=\omega_{\natural*}=\begin{pmatrix}0&-1\\ 1&0\end{pmatrix}.
$$

The single entry $(1)$ and the pair $(g,\sigma)$ carry the same information, the second being the first with its real and imaginary parts separated; the two real parts have inertias $(1,1)$ and $(2,0)$, which the complex matrix cannot show. The alternating form $\omega$ is non-degenerate, of rank $2$, and on the pair of real basis vectors it takes the value $\omega(e_t,ie_t)=-1$.

**The null set of each of the four on the centre is the origin alone.** The two bilinear forms vanish when $A^{2}=0$, and the centre has no zero divisors, so $A=0$; the two sesquilinear forms vanish when $\lvert A\rvert^{2}=0$, which is again $A=0$. The ambient null sets, the complex cone of the plain form and the zero-divisor cone of the quaternionic form, meet the centre in the origin alone.

#### The Four Algebraic Norms

The four norms are the four forms at two equal arguments:

$$
\langle\tilde Q\rangle=\langle\tilde Q\rangle_{\natural}=A^{2},\qquad
\langle\tilde Q\rangle_{*}=\langle\tilde Q\rangle_{\natural*}=\lvert A\rvert^{2}.
$$

The two bilinear norms coincide and are the complex square; the two sesquilinear norms coincide and are the modulus square. Their inertias over $\mathbb{R}$ are $(1,1)$ and $(2,0)$ respectively, the same as the real parts of the forms. The norm $\langle\cdot\rangle_{*}$ is definite and $\langle\cdot\rangle$ is indefinite; the null set of the first is the origin, and the real null cone of the second is the pair of lines $\mathbb{R}(e_t\pm ie_t)$, which is not the complex null set, the origin.

### The Vector Subspace

**The vector subspace is a Lie algebra but not a Jordan algebra.** Under the two bilinear brackets it is $(\mathbb{B}_{V},[\cdot,\cdot])\cong\mathfrak{sl}(2,\mathbb{C})$, the general quaternionic bilinear bracket being the negative of the commutator, and it is **no Jordan algebra** for any of the four symmetrisations.

A pure vector is $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_k\in\mathbb{C}$. Its scalar part vanishes and the quaternion conjugation reverses its sign, so the subspace, of real dimension six and complex dimension three, is the largest of the remarkable subspaces and the complex analogue of the imaginary quaternions. In the blocks it is $B_1\oplus B_2$. The three operations behave here as differently as anywhere: the product leaves the subspace at once, the symmetrisation collapses to the centre or to the Hermitian subspace, and only the bracket stays.

#### The Four General Products

The square of a single basis vector already leaves the subspace, and is a nonzero central scalar for each of the four products:

$$
\vec e_x\vec e_x=-e_t,\qquad \vec e_x^{\natural}\vec e_x=e_t,\qquad \vec e_x\vec e_x^{*}=e_t,\qquad \vec e_x^{\natural}\vec e_x^{*}=-e_t.
$$

In general the product of two pure vectors is the sum of a scalar and a vector:

$$
\vec P\vec Q=-(\vec P,\vec Q)e_t+\vec P\times\vec Q,\qquad
\vec P^{\natural}\vec Q=(\vec P,\vec Q)e_t-\vec P\times\vec Q,
$$
$$
\vec P\vec Q^{*}=(\vec P,\overline{\vec Q})e_t-\vec P\times\overline{\vec Q},\qquad
\vec P^{\natural}\vec Q^{*}=-(\vec P,\overline{\vec Q})e_t+\vec P\times\overline{\vec Q}.
$$

The four products therefore have the same scalar–vector shape on the vector subspace, with the second factor conjugated where the star is present: $f_{\mathrm{pl}}$ and $f_{\natural*}$ with the sign of the plain product, and $f_{\natural}$ and $f_{\mathrm{pl}*}$ with the opposite signs. Since the scalar part is a general complex number and the vector part a general vector, each of the four products of a suitable pair **spans the whole algebra**, of real dimension eight. The vector subspace is therefore closed under **none of the four general products**.

**The symmetrisation.** No symmetrisation keeps the vector subspace inside itself either, and the bilinear and the sesquilinear products part company. The two bilinear symmetrisations collapse to the centre, the cross-product terms cancelling:

$$
\vec P\bullet_{\mathrm{pl}}\vec Q=-(\vec P,\vec Q)e_t,\qquad
\vec P\bullet\vec Q=(\vec P,\vec Q)e_t,
$$

so the pair $\vec P=\vec Q=\vec e_x$ has plain symmetrisation $-e_t$ and quaternionic symmetrisation $e_t$, a central element outside the subspace in either case. The contrast is sharp: the same two pure vectors whose plain product spans the whole algebra have their symmetrised product confined to the two-dimensional centre. The two sesquilinear symmetrisations land in the Hermitian subspace as well, and in fact in its central line,

$$
\vec P\bullet_{*}\vec Q=\tfrac12\bigl(\vec P\vec Q^{*}+\vec Q\vec P^{*}\bigr)=\operatorname{Re}(\vec P,\overline{\vec Q})\,e_t,\qquad
\vec P\bullet_{\natural*}\vec Q=-\operatorname{Re}(\vec P,\overline{\vec Q})\,e_t,
$$

again outside the vector subspace. The vector subspace is therefore a **Jordan algebra for none** of the four products. The collapse $\vec P\bullet_{\mathrm{pl}}\vec P=-(\vec P,\vec P)e_t$ explains the square-zero elements of the vector subspace, which are its zero divisors (*The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*).

**The bracket.** The commutator keeps the vector subspace inside itself, because the scalar part is symmetric and cancels:

$$
[\vec P,\vec Q]=2\,\vec P\times\vec Q\in\mathbb{B}_{V},\qquad
[\mathbb{B}_{V},\mathbb{B}_{V}]=\mathbb{B}_{V}.
$$

The bracket of two pure vectors is twice their complex cross product, and the cross products fill the whole subspace, so the algebra is perfect. It is the complex **Lie algebra $\mathfrak{sl}(2,\mathbb{C})$**, of complex dimension three, read in the coordinates $\vec e_x,\vec e_y,\vec e_z$ against the Pauli matrices. The general quaternionic bilinear bracket is the negative of the commutator,

$$
[\vec P,\vec Q]_{\natural}=(-\vec P)\vec Q-(-\vec Q)\vec P=-[\vec P,\vec Q],
$$

so it is a **Lie algebra** too, the same one with the opposite sign. The two sesquilinear brackets leave the subspace: their values are anti-Hermitian and fill $\mathbb{B}_{\Phi}$,

$$
[\mathbb{B}_{V},\mathbb{B}_{V}]_{*}=[\mathbb{B}_{V},\mathbb{B}_{V}]_{\natural*}=\mathbb{B}_{\Phi},
$$

with the witness $[\vec e_x,i\vec e_x]_{*}=-2ie_t\notin\mathbb{B}_{V}$. The vector subspace is therefore a **Lie algebra for exactly the two bilinear products** and a **Jordan algebra for none**; of the three operations only the antisymmetric half is carried by the subspace, and there it reproduces the classical Lie algebra of the whole algebra.

#### The Four Forms

On the vector subspace the four forms are

$$
\langle\tilde Q_1,\tilde Q_2\rangle=-\sum_kP_{1,k}P_{2,k},\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\sum_kP_{1,k}\overline{P_{2,k}},
$$
$$
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\sum_kP_{1,k}P_{2,k},\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=-\sum_kP_{1,k}\overline{P_{2,k}},
$$

so that $\langle\cdot,\cdot\rangle=-\langle\cdot,\cdot\rangle_{\natural}$ and $\langle\cdot,\cdot\rangle_{\natural*}=-\langle\cdot,\cdot\rangle_{*}$: the pair of bilinear forms is one complex symmetric form and its negative, and the pair of sesquilinear forms one Hermitian form and its negative.

Writing $P_{1,k}=p_k+iq_k$ and $P_{2,k}=r_k+is_k$ with real coordinates, the real part of the Hermitian form is the positive definite sum $g_{*}=\sum_k(p_kr_k+q_ks_k)$, of inertia $(6,0)$, and its imaginary part is $\omega_{*}=\sum_k(q_kr_k-p_ks_k)$, alternating and of rank $6$. In the complex basis $(\vec e_x,\vec e_y,\vec e_z)$ the Gram matrices are

$$
\langle\cdot,\cdot\rangle=\langle\cdot,\cdot\rangle_{\natural*}=-\mathrm I_3,\qquad \langle\cdot,\cdot\rangle_{\natural}=\langle\cdot,\cdot\rangle_{*}=\mathrm I_3,
$$

each a multiple of the identity, hence non-singular of rank $3$: all four restrictions are non-degenerate, and the two families differ by one overall sign alone. In the real basis $(\vec e_x,i\vec e_x,\vec e_y,i\vec e_y,\vec e_z,i\vec e_z)$ the two parts are block sums of three copies of the elementary symplectic matrix, one in each coordinate plane $(\vec e_k,i\vec e_k)$:

$$
g_{*}=\mathrm I_6,\qquad
\omega_{*}=\begin{pmatrix}0&-1&0&0&0&0\\ 1&0&0&0&0&0\\ 0&0&0&-1&0&0\\ 0&0&1&0&0&0\\ 0&0&0&0&0&-1\\ 0&0&0&0&1&0\end{pmatrix},
$$

of ranks $6$ and $6$. The inertias of the real parts are $(3,3)$ for the two bilinear forms, $(6,0)$ for the Hermitian form and $(0,6)$ for the Krein form.

**The null sets on the vector subspace are two cones and two origins.** The two bilinear forms vanish on the complex cone $\sum_kP_k^{2}=0$, of real dimension four, the zero divisors of the vector subspace; the two sesquilinear forms vanish when $\sum_k\lvert P_k\rvert^{2}=0$, which is $P=0$. So the two bilinear forms have a genuine cone on the vector subspace while the two sesquilinear forms have none, exactly in reverse of the centre.

#### The Four Algebraic Norms

The four norms are

$$
\langle\tilde Q\rangle=-\sum_kP_k^{2},\qquad
\langle\tilde Q\rangle_{*}=\sum_k\lvert P_k\rvert^{2},\qquad
\langle\tilde Q\rangle_{\natural}=\sum_kP_k^{2},\qquad
\langle\tilde Q\rangle_{\natural*}=-\sum_k\lvert P_k\rvert^{2},
$$

so that $\langle\cdot\rangle=-\langle\cdot\rangle_{\natural}$ and $\langle\cdot\rangle_{*}=-\langle\cdot\rangle_{\natural*}$. The inertias are $(3,3)$, $(6,0)$, $(3,3)$ and $(0,6)$ for $\langle\cdot\rangle$, $\langle\cdot\rangle_{*}$, $\langle\cdot\rangle_{\natural}$ and $\langle\cdot\rangle_{\natural*}$ in that order. The two bilinear norms are complex-valued and indefinite; the Hermitian norm is positive definite and the Krein norm negative definite. The vector subspace is thus the subspace on which the two sesquilinear norms are definite and the two bilinear ones are not, the exact reverse of the centre.

## Summary

The centre subspace $\mathbb{B}_{C}$ is the fixed space of the quaternion conjugation: it is $\mathbb{C}e_t$, with real basis $e_t,ie_t$, real dimension $2$, and it is the centre of the algebra and a subalgebra. The vector subspace $\mathbb{B}_{V}$ is its anti-fixed space: it is the set of pure vectors $Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, with real basis $\vec e_x,\vec e_y,\vec e_z,i\vec e_x,i\vec e_y,i\vec e_z$, real dimension $6$, not a subalgebra but a Lie algebra under the commutator. Together they give the complementary scalar–vector decomposition $\mathbb{B}=\mathbb{B}_{C}\oplus\mathbb{B}_{V}$ of real dimensions $2+6$, with projections $\tilde Q_C=\tfrac12(\tilde Q+\tilde Q^{\natural})$ and $\tilde Q_V=\tfrac12(\tilde Q-\tilde Q^{\natural})$. The complex structure $J$ preserves both summands; they are the only complex remarkable subspaces. In the three matrix representations the centre is the scalar matrix subalgebra and the vector subspace is the traceless part of the matrix image, with the axis-free traceless matrices also complex antisymmetric.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis, with $e_t$ the unit and $\vec e_k^2=-e_t$ |
| $i$ | the central imaginary unit |
| $\tilde Q=Q_te_t+\vec Q$ | a general biquaternion, $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ |
| $Q_\mu=q_\mu+iq'_\mu$ | the complex coordinates |
| ${}^{\natural},\bar{\cdot},{}^{*},\flat$ | quaternion, coefficient, Hermitian conjugations and reversal |
| $\mathbb{B}_{C}=\mathbb{C}e_t$ | the centre subspace, fixed space of ${}^{\natural}$; basis $e_t,ie_t$ |
| $\mathbb{B}_{V}=\{\operatorname{Sc}=0\}$ | the vector subspace, anti-fixed space of ${}^{\natural}$; basis $\vec e_x,\vec e_y,\vec e_z,i\vec e_x,i\vec e_y,i\vec e_z$ |
| $\tilde Q_C=\operatorname{Sc}(\tilde Q)$, $\tilde Q_V=\operatorname{Vec}(\tilde Q)$ | the scalar and vector projections |
| $A_1,A_2,B_1,B_2$ | the scalar blocks $\mathbb{R}e_t,\mathbb{R}(ie_t)$ and the vector blocks $\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\},\mathbb{R}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the complex quadratic value of the vector part |
| $J(\tilde Q)=i\tilde Q$ | the complex structure preserving both $\mathbb{B}_{C}$ and $\mathbb{B}_{V}$ |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the Hermitian pair and its decomposition
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the quaternion pair and its decomposition
- [The Four Conjugations](the-four-conjugations.html), for the definitions of the conjugations, the group they generate and the three splittings.
- [Relations Between the Subspaces of the Biquaternion Algebra](relations-between-the-subspaces-of-the-biquaternion-algebra.html), for the intersection and sum tables.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the algebra, its centre and its basis
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), for the general comparison of the four products, forms and norms
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the axis-free matrices
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the compressed matrices
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the $4\times4$ Pauli matrices
