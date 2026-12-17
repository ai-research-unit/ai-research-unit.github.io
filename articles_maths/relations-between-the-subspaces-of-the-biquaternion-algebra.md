# __Relations Between the Subspaces of the Biquaternion Algebra__

## Introduction

The six remarkable subspaces of the biquaternion algebra are not independent objects: they are the fixed and anti-fixed spaces of the four conjugations, they decompose the algebra in three ways, and they intersect one another in the four real coordinate blocks. This article collects those relations in one place, after the three individual articles *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*. No product and no form are used.

The subspaces are the centre $\mathbb{B}_{C}$, the vector subspace $\mathbb{B}_{V}$, the quaternion subspace $\mathbb{B}_{H}$, the anti-quaternion subspace $\mathbb{B}_{iH}$, the Hermitian subspace $\mathbb{B}_{\Psi}$ and the anti-Hermitian subspace $\mathbb{B}_{\Phi}$. Throughout, $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_\mu=q_\mu+iq'_\mu\in\mathbb{C}$, and the four conjugations are ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and $\flat=-{}^{*}$ of *The Four Conjugations*.

## The Six Subspaces and the Three Decompositions

Each of the three commuting involutions ${}^{\natural}$, $\bar{\cdot}$ and ${}^{*}$ splits $\mathbb{B}$ into a fixed space and an anti-fixed space, and each split gives a direct-sum decomposition of the algebra:

| involution | fixed space | anti-fixed space | decomposition |
|---|---|---|---|
| ${}^{\natural}$ | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ | $\mathbb{B}=\mathbb{B}_{C}\oplus\mathbb{B}_{V}$ |
| $\bar{\cdot}$ | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ | $\mathbb{B}=\mathbb{B}_{H}\oplus\mathbb{B}_{iH}$ |
| ${}^{*}$ | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ | $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ |

The anti-Hermitian conjugation $\flat=-{}^{*}$ has the same two spaces as ${}^{*}$ with the signs exchanged: its fixed space is $\mathbb{B}_{\Phi}$ and its anti-fixed space is $\mathbb{B}_{\Psi}$, so it produces no subspace beyond those of the table. The three decompositions are the **scalar–vector**, the **quaternion** (real–imaginary) and the **Hermitian** decomposition of the algebra.

## The Four Coordinate Blocks

The eight real coordinates of $\mathbb{B}$ are $(q_t,q_x,q_y,q_z,q'_t,q'_x,q'_y,q'_z)$. They group into four real subspaces, the **coordinate blocks**:

$$
A_1=\mathbb{R}e_t,\qquad A_2=\mathbb{R}(ie_t),\qquad
B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\qquad
B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$

The scalar blocks have dimension $1$, the vector blocks dimension $3$, and each block is the intersection of the three subspaces that contain it:

| block | basis | $\dim_{\mathbb{R}}$ | it is the intersection |
|---|---|---|---|
| $A_1$ | $e_t$ | $1$ | $\mathbb{B}_{C}\cap\mathbb{B}_{H}\cap\mathbb{B}_{\Psi}$ |
| $A_2$ | $ie_t$ | $1$ | $\mathbb{B}_{C}\cap\mathbb{B}_{iH}\cap\mathbb{B}_{\Phi}$ |
| $B_1$ | $\vec e_x,\vec e_y,\vec e_z$ | $3$ | $\mathbb{B}_{V}\cap\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}$ |
| $B_2$ | $i\vec e_x,i\vec e_y,i\vec e_z$ | $3$ | $\mathbb{B}_{V}\cap\mathbb{B}_{iH}\cap\mathbb{B}_{\Psi}$ |

Every remarkable subspace is a sum of two blocks, one scalar and one vector:

| subspace | blocks | $\dim_{\mathbb{R}}$ |
|---|---|---|
| $\mathbb{B}_{C}$ | $A_1\oplus A_2$ | $2$ |
| $\mathbb{B}_{V}$ | $B_1\oplus B_2$ | $6$ |
| $\mathbb{B}_{H}$ | $A_1\oplus B_1$ | $4$ |
| $\mathbb{B}_{iH}$ | $A_2\oplus B_2$ | $4$ |
| $\mathbb{B}_{\Psi}$ | $A_1\oplus B_2$ | $4$ |
| $\mathbb{B}_{\Phi}$ | $A_2\oplus B_1$ | $4$ |

The six subspaces are the six pairwise sums $A_i\oplus B_j$ of one scalar and one vector block, and each block table entry is read off the coordinate conditions of the corresponding article. Under the identification $\mathbb{B}\cong\mathrm{Cl}_{3,0}(\mathbb{R})$ the four blocks are the four Clifford grades, $A_1$ grade $0$, $B_2$ grade $1$, $B_1$ grade $2$ and $A_2$ grade $3$, and the six subspaces are the six sums of one even grade and one odd grade.

## The Intersections

Two subspaces meet in the blocks they have in common. The intersections of the four-dimensional subspaces with the centre and the vector subspace are

$$
\mathbb{B}_{C}\cap\mathbb{B}_{H}=A_1,\quad
\mathbb{B}_{C}\cap\mathbb{B}_{iH}=A_2,\quad
\mathbb{B}_{C}\cap\mathbb{B}_{\Psi}=A_1,\quad
\mathbb{B}_{C}\cap\mathbb{B}_{\Phi}=A_2,
$$

$$
\mathbb{B}_{V}\cap\mathbb{B}_{H}=B_1,\quad
\mathbb{B}_{V}\cap\mathbb{B}_{iH}=B_2,\quad
\mathbb{B}_{V}\cap\mathbb{B}_{\Psi}=B_2,\quad
\mathbb{B}_{V}\cap\mathbb{B}_{\Phi}=B_1,
$$

and among the four-dimensional subspaces

$$
\mathbb{B}_{H}\cap\mathbb{B}_{iH}=\{0\},\quad
\mathbb{B}_{H}\cap\mathbb{B}_{\Psi}=A_1,\quad
\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}=B_1,\quad
\mathbb{B}_{iH}\cap\mathbb{B}_{\Psi}=B_2,\quad
\mathbb{B}_{iH}\cap\mathbb{B}_{\Phi}=A_2,\quad
\mathbb{B}_{\Psi}\cap\mathbb{B}_{\Phi}=\{0\}.
$$

The full table of intersection dimensions is symmetric; the diagonal carries the dimensions of the subspaces themselves:

| $\cap$ | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ |
|---|---|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $2$ | $0$ | $1$ | $1$ | $1$ | $1$ |
| $\mathbb{B}_{V}$ | $0$ | $6$ | $3$ | $3$ | $3$ | $3$ |
| $\mathbb{B}_{H}$ | $1$ | $3$ | $4$ | $0$ | $1$ | $3$ |
| $\mathbb{B}_{iH}$ | $1$ | $3$ | $0$ | $4$ | $3$ | $1$ |
| $\mathbb{B}_{\Psi}$ | $1$ | $3$ | $1$ | $3$ | $4$ | $0$ |
| $\mathbb{B}_{\Phi}$ | $1$ | $3$ | $3$ | $1$ | $0$ | $4$ |

**Theorem (intersections).** Two distinct remarkable subspaces meet in the blocks they have in common. Consequently the dimension of their intersection is $0$, $1$ or $3$, and never $2$, $4$, $5$ or $6$.

*Proof.* Each subspace is a sum of two blocks, and two of them share either no block, one scalar block, or one vector block. Sharing no block gives intersection $\{0\}$ and dimension $0$; sharing one scalar block gives dimension $1$; sharing one vector block gives dimension $3$. Two distinct subspaces cannot share two blocks, since two blocks determine a subspace of the list. ∎

## The Sums

The dimension of a sum is the sum of the dimensions minus the dimension of the intersection, $\dim(S_1+S_2)=\dim S_1+\dim S_2-\dim(S_1\cap S_2)$, and the full table of sum dimensions is symmetric as well:

| $+$ | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ |
|---|---|---|---|---|---|---|
| $\mathbb{B}_{C}$ | $2$ | $8$ | $5$ | $5$ | $5$ | $5$ |
| $\mathbb{B}_{V}$ | $8$ | $6$ | $7$ | $7$ | $7$ | $7$ |
| $\mathbb{B}_{H}$ | $5$ | $7$ | $4$ | $8$ | $7$ | $5$ |
| $\mathbb{B}_{iH}$ | $5$ | $7$ | $8$ | $4$ | $5$ | $7$ |
| $\mathbb{B}_{\Psi}$ | $5$ | $7$ | $7$ | $5$ | $4$ | $8$ |
| $\mathbb{B}_{\Phi}$ | $5$ | $7$ | $5$ | $7$ | $8$ | $4$ |

Exactly three pairs have sum $8$, that is, span the whole algebra, and they are the three complementary pairs of the three decompositions, $(\mathbb{B}_{C},\mathbb{B}_{V})$, $(\mathbb{B}_{H},\mathbb{B}_{iH})$ and $(\mathbb{B}_{\Psi},\mathbb{B}_{\Phi})$. Every other pair spans a proper subspace: a pair involving the centre has intersection a scalar line and sum $5$, a pair involving the vector subspace has intersection a vector triple and sum $7$, and among the four-dimensional subspaces two that share a vector block have sum $5$ and two that share a scalar block have sum $7$.

A reader who wants to write an element of $\mathbb{B}$ as the sum of one element of each of two prescribed subspaces therefore has exactly three pairs to choose from, and cannot do it with any other pair.

## Features of the Tables

- The two members of a decomposition meet in the origin. The entries $0$ are exactly the three pairs $(\mathbb{B}_{C},\mathbb{B}_{V})$, $(\mathbb{B}_{H},\mathbb{B}_{iH})$ and $(\mathbb{B}_{\Psi},\mathbb{B}_{\Phi})$, and no other pair meets in the origin.
- The centre meets each of the other four subspaces in a scalar line: $A_1=\mathbb{R}e_t$ with the quaternion and Hermitian subspaces, and $A_2=\mathbb{R}(ie_t)$ with the anti-quaternion and anti-Hermitian subspaces.
- The vector subspace meets each of the other four in a vector triple: $B_1$ with the quaternion and anti-Hermitian subspaces, and $B_2$ with the anti-quaternion and Hermitian subspaces.
- No two remarkable subspaces are equal, since equal subspaces would meet in their common dimension, and no off-diagonal entry of the intersection table is $2$, $4$ or $6$.
- The object is not a chain, and it is not closed under sum: it is the union of the three decompositions of $\mathbb{B}$ rather than a single distributive lattice. Its intersections are the meets, its sums are the joins wherever the sum does not reach the top, and its skeleton is the block table.

## The Involutions on the Subspaces

Each conjugation either preserves a subspace or carries it to another of the six; the table of sign patterns is in the individual articles. The four conjugations preserve the centre and the vector subspace, since ${}^{\natural}$ fixes $\mathbb{B}_{C}$ and negates $\mathbb{B}_{V}$, while $\bar{\cdot}$, ${}^{*}$ and $\flat$ negate one of the two real centre directions and three of the six real vector directions. The coordinates negated by ${}^{*}$ are exactly those negated by one of $\bar{\cdot}$ and ${}^{\natural}$ but not by both, so the multiplicities compose by symmetric difference and the table exhibits ${}^{*}=\bar{\cdot}\circ{}^{\natural}$.

Two consequences follow: no subspace other than the centre is fixed pointwise by more than one of the four conjugations, and the remarkable subspaces are pairwise distinct as sets; and a subspace is fixed pointwise by exactly those conjugations whose multiplicity of $-1$ on it vanishes.

## Worked Verifications

**An intersection of dimension three.** The quaternion subspace meets the anti-Hermitian subspace in the real pure quaternions, $\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}=B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$. In the opposite direction the anti-quaternion subspace meets the Hermitian subspace in the imaginary pure quaternions, $\mathbb{B}_{iH}\cap\mathbb{B}_{\Psi}=B_2$. The two intersections are the two vector blocks, and the sums have dimension $4+4-3=5$.

**The three decompositions.** $\mathbb{B}_{C}+\mathbb{B}_{V}=\mathbb{B}$ with $\mathbb{B}_{C}\cap\mathbb{B}_{V}=\{0\}$, since the first sum is $A_1\oplus A_2$ and the second is $B_1\oplus B_2$; the same computation gives $\mathbb{B}_{H}\oplus\mathbb{B}_{iH}$ and $\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$, of dimensions $4+4=8$.

**A mixed element and its blocks.** For $\tilde Q=3\vec e_x+i\vec e_y$, the real part $3\vec e_x$ lies in the real vector block $B_1$ and the imaginary part $i\vec e_y$ in the imaginary vector block $B_2$, while both scalar coordinates vanish. The element therefore lies in $\mathbb{B}_{V}=B_1\oplus B_2$ and in none of the other five subspaces, each of which is a sum of a scalar block and a single vector block.

## Summary

- The six remarkable subspaces are the centre $\mathbb{B}_{C}$, the vector subspace $\mathbb{B}_{V}$, the quaternion and anti-quaternion subspaces $\mathbb{B}_{H},\mathbb{B}_{iH}$, and the Hermitian and anti-Hermitian subspaces $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$.
- They form three decompositions of the algebra, each the eigenspace pair of one of ${}^{\natural}$, $\bar{\cdot}$ and ${}^{*}$; the anti-Hermitian conjugation $\flat$ repeats the Hermitian pair with the signs exchanged.
- The four real coordinate blocks $A_1,A_2,B_1,B_2$ of dimensions $1,1,3,3$ are the common intersections of the subspaces that contain them, and each subspace is the sum of one scalar block and one vector block.
- Two subspaces meet in the blocks they share, so the intersection dimension is $0$, $1$ or $3$; the only pairs with zero intersection are the three decomposition pairs, and those are the only pairs whose sum is the whole algebra.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}_{C}$, $\mathbb{B}_{V}$ | the centre and the vector subspace |
| $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$ | the quaternion and anti-quaternion subspaces |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and anti-Hermitian subspaces |
| $A_1=\mathbb{R}e_t$, $A_2=\mathbb{R}(ie_t)$ | the two scalar blocks |
| $B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$, $B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ | the two vector blocks |

## Further Reading

- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the pair $\mathbb{B}_{C},\mathbb{B}_{V}$.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the pair $\mathbb{B}_{H},\mathbb{B}_{iH}$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the pair $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$.
- [The Four Conjugations](the-four-conjugations.html), for the involutions whose fixed and anti-fixed spaces these are.
- [Comparison of Subspaces and Involutions](comparison-of-subspaces-and-involutions.html), for the same relations read across the algebras.
