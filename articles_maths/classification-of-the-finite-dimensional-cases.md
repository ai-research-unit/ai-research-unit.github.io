# __Classification of the Finite-Dimensional Cases__

## Introduction

This article is the general classification of the finite-dimensional algebraic structures that can carry the complex information theory of [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The answer in the complex case is short: every finite-dimensional complex $\mathrm{C}^{*}$-algebra carrying a nontrivial information structure is a direct sum of matrix algebras $M_n(\mathbb C)$ with $n\ge2$, and the complex dimension of the smallest such algebra is $4$, attained uniquely by $M_2(\mathbb C)$. The biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$ is exactly this minimal case. The real-type structures — $M_n(\mathbb R)$, $M_n(\mathbb C)$ viewed as a real algebra, and $M_n(\mathbb H)$ — have weaker Hermitian sectors, and they are compared rather than classified as complex information theories. The biquaternion instance is [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

## The Requirements in Brief

The ten requirements of the general article are:

| label | requirement |
| --- | --- |
| R1 | finite-dimensional unital complex $*$-algebra with positive involution |
| R2 | nontrivial Hermitian decomposition $A=A^{+}\oplus A^{-}$, both summands non-zero when the theory is non-scalar |
| R3 | positive cone, order unit and order on $A^{+}$ |
| R4 | Euclidean Jordan structure and real spectral resolution on $A^{+}$ |
| R5 | faithful positive trace and state space |
| R6 | nontrivial projections: a matrix block of size at least two |
| R7 | noncommutativity |
| R8 | complex scalars |
| R9 | matrix amplifications and complete positivity |
| R10 | tensor closure |

The requirements are not independent in finite dimension: R1 with R6 already forces a matrix block $M_n(\mathbb C)$ with $n\ge2$, and R3–R5 follow from the finite-dimensional $\mathrm{C}^{*}$-structure. R7 and R8 exclude the commutative scalar algebras, and R9–R10 record the operational closure needed for channels and tensor powers. The detailed statement is [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html).

## The Complex Classification

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra. By the finite-dimensional Wedderburn–Artin theorem,
$$
A\cong\bigoplus_{i=1}^{r}M_{n_i}(\mathbb C),
$$
and the involution is the conjugate transpose in each block. For each block:
$$
A_i^{+}=\mathrm{Herm}_{n_i}(\mathbb C),\qquad
A_i^{-}=\{X\in M_{n_i}(\mathbb C):X^{*}=-X\}\cong\mathfrak{u}(n_i),
$$
with real dimensions
$$
\dim_{\mathbb R}A_i^{+}=n_i^2,\qquad
\dim_{\mathbb R}A_i^{-}=n_i^2.
$$
The positive cone of $A_i^{+}$ is the cone of positive semidefinite Hermitian matrices, the order unit is the identity $I_{n_i}$, and the trace is the matrix trace. The Jordan product is $\tfrac12(XY+YX)$, and the spectral theorem diagonalises every Hermitian matrix by a unitary.

A block $M_{n_i}(\mathbb C)$ with $n_i\ge2$ contains a nontrivial projection and is noncommutative. A block with $n_i=1$ is the scalar field $\mathbb C$, whose Hermitian sector is $\mathbb R$; it carries no noncommutative information structure. A direct sum of scalar blocks, $A=\mathbb C^r$, is commutative and fails R6–R7. A direct sum containing at least one block $M_n(\mathbb C)$ with $n\ge2$ carries the complex information theory on that block; the other blocks can be present as decoupled summands and do not reduce the minimal dimension.

The dimension of the smallest noncommutative block is:
- $n=1$: $\dim_{\mathbb C}M_1(\mathbb C)=1$, but the algebra is commutative and has no nontrivial projection;
- $n=2$: $\dim_{\mathbb C}M_2(\mathbb C)=4$, the Hermitian sector $\mathrm{Herm}_2(\mathbb C)$ has real dimension $4$;
- $n\ge3$: $\dim_{\mathbb C}M_n(\mathbb C)=n^2\ge9$.

Therefore, among complex $\mathrm{C}^{*}$-algebras satisfying R1–R10 with a nontrivial information structure, the smallest complex dimension is $4$, and the unique minimiser is $M_2(\mathbb C)$, up to isomorphism. This is the content of the classification theorem:
$$
\boxed{\ \text{the minimal complex case is }M_2(\mathbb C)\cong\mathbb B\ }.
$$
The algebra $\mathbb C\oplus\mathbb C$ has complex dimension $2$, but it is commutative and its Hermitian sector is $\mathbb R\oplus\mathbb R$ with only trivial projections; it fails the noncommutative and nontrivial-projection requirements. The commutative comparison is therefore not a counterexample to the bound.

## The Hermitian Sector of the Minimal Case

For $A=M_2(\mathbb C)$,
$$
A^{+}=\mathrm{Herm}_2(\mathbb C)=\left\{\begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix}:t,x,y,z\in\mathbb R\right\}.
$$
As a real vector space it has dimension $4$, with coordinates $(t,x,y,z)$. The identity is $I_2$ and the trace is the matrix trace. The positive cone is the set of positive semidefinite matrices, described by $t\ge0$ and $t^2\ge x^2+y^2+z^2$; the state space is the Bloch ball
$$
\mathcal D=\{tI_2+x\sigma_x+y\sigma_y+z\sigma_z:\ t\ge0,\ t^2\ge x^2+y^2+z^2\}.
$$
The determinant is $t^2-x^2-y^2-z^2$, the Lorentz quadratic of the sector, and its zero set is the light cone of rank-one positive matrices, equivalently the pure states. The Pauli matrices $\sigma_x,\sigma_y,\sigma_z$ furnish the three imaginary quaternion units under the isomorphism $\mathbb B\cong M_2(\mathbb C)$; the scalar $t$ is the trace direction. Thus the minimal complex algebra has a Hermitian sector of real dimension $4$ and a state space of real dimension $3$ with boundary the Bloch sphere.

The isomorphisms
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)
$$
identify the quaternion units with the Pauli matrices up to a factor of $i$. The choice of identification is not unique, but the complex algebra $M_2(\mathbb C)$ is unique up to isomorphism; the classification of the minimal case is therefore independent of the chosen matrix representation.

## Real and Real-Type Cases

When the base field is $\mathbb R$, the finite-dimensional simple real $\mathrm{C}^{*}$-algebras are
$$
M_n(\mathbb R),\qquad M_n(\mathbb C)\ \text{(as a real algebra)},\qquad M_n(\mathbb H).
$$
For each, the fixed space of the natural involution has the following real dimension:

| algebra | involution | fixed space $A^{+}$ | $\dim_{\mathbb R}A^{+}$ | material sector $A^{-}$ |
| --- | --- | --- | ---: | --- |
| $M_n(\mathbb R)$ | transpose | symmetric matrices | $n(n+1)/2$ | skew-symmetric, $n(n-1)/2$ |
| $M_n(\mathbb C)$ | conjugate transpose | Hermitian matrices | $n^2$ | anti-Hermitian, $n^2$ |
| $M_n(\mathbb H)$ | quaternion conjugate transpose | quaternionic Hermitian matrices | $n(2n-1)$ | quaternionic anti-Hermitian, $n(2n-1)$ |

The smallest cases with a nontrivial Hermitian sector are $M_2(\mathbb R)$ with $\dim\mathrm{Sym}_2(\mathbb R)=3$ and $M_1(\mathbb H)=\mathbb H$ with $\dim A^{+}=1$. The algebra $M_2(\mathbb R)$ has a nontrivial material sector of dimension $1$ and is the smallest real matrix case in which both sectors are non-zero; $\mathbb H$ has $A^{+}=\mathbb R$ and is informational only at the scalar level. The complexification of each real-type algebra is a direct sum of complex matrix algebras; for example
$$
\mathbb C\otimes_{\mathbb R}M_n(\mathbb R)\cong M_n(\mathbb C),\qquad
\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C).
$$
The complexification of the quaternion algebra is the biquaternion algebra, and the complexification of $M_2(\mathbb R)$ is also $M_2(\mathbb C)$. The real-type cases therefore have Hermitian sectors of smaller real dimension than the complex minimal case, but none of them carries the full complex information theory with complex scalars; they are real-type comparisons, not additional complex minimisers.

## The Commutative Comparison

The algebra $\mathbb C\oplus\mathbb C$ is a finite-dimensional commutative $\mathrm{C}^{*}$-algebra. Its Hermitian sector is $\mathbb R\oplus\mathbb R$, its positive cone is the quadrant, its only projections are $0$ and $1$, and it has no noncommutative matrix block. It carries a classical two-point probability theory, not the complex matrix information theory of the requirements. The contrast with $M_2(\mathbb C)$ shows which requirement forces the dimension bound: noncommutativity and the existence of a nontrivial projection force a block $M_n(\mathbb C)$ with $n\ge2$, and the smallest such block is $M_2(\mathbb C)$ of complex dimension $4$.

## Why the Minimal Case Is Not a Scalar Field

The scalar field $\mathbb C$ has complex dimension $1$, but its Hermitian sector is $\mathbb R$, which is one-dimensional and totally ordered. There are no nontrivial projections, no noncommutative products, no Bloch direction and no matrix amplification. It cannot carry a channel theory with complete positivity or a tensor-closed state theory of the required kind. The quaternion algebra $\mathbb H$ is noncommutative, but with quaternion conjugation its fixed space is only the scalar real line; it has no non-trivial Hermitian sector, so it cannot carry the complex states. The biquaternion algebra $\mathbb B$ combines the two: it is a complex algebra, it is noncommutative, and its Hermitian sector is the four-dimensional $\mathrm{Herm}_2(\mathbb C)$ that contains the Bloch ball. This is why the minimal complex case is $M_2(\mathbb C)$ and not $\mathbb C$ or $\mathbb H$.

## The Biquaternion Instance

The biquaternion algebra is
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C),
$$
with Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and informational sector
$$
\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)=\{q_t e_t+i\vec q'\}.
$$
The ten requirements hold at $\mathbb B$: it is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra; the Hermitian sector has real dimension $4$; the positive cone is the positive semidefinite cone; the trace is $2\,\mathrm{Sc}$; the spectral theorem is the $2\times2$ Hermitian spectral theorem; the nontrivial projections are the rank-one projectors $\tilde\Pi_{\mathrm{id},\pm\pm}(\vec n)$; the algebra is noncommutative; the scalars are $\mathbb C$; matrix amplifications are $\mathbb B\otimes M_k(\mathbb C)\cong M_{2k}(\mathbb C)$; and tensor powers are $\mathbb B^{\otimes n}\cong M_{2^n}(\mathbb C)$. The verification and the minimality proof at $\mathbb B$ are [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

The material sector $\mathbb B_\Phi=\{iq'_t e_t+\vec q\}$ has real dimension $4$ and is $\mathfrak{u}(2)$ under the commutator. It carries no positive cone and no non-zero idempotent; its non-zero lightlike elements are the scaled idempotents $2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$. The asymmetry between the two sectors is the concrete form of the general statement that the informational theory is rich and the material theory is small.

## Limits

The classification is finite-dimensional and algebraic. It classifies complex $\mathrm{C}^{*}$-algebras satisfying the ten requirements; it does not classify arbitrary associative algebras, nonassociative algebras, infinite-dimensional algebras or operator algebras with topology. The real-type comparison records dimensions and sectors but does not claim that the real-type cases carry the complex information theory; the complex scalar requirement of R8 is essential to the minimal case. The word "minimal" refers to the complex dimension among complex $\mathrm{C}^{*}$-algebras satisfying the requirements, not to a claim about a physical system or about nature. The identification $\mathbb B\cong M_2(\mathbb C)$ is an isomorphism of complex algebras; different choices of matrix units or Pauli identifications give the same isomorphism class.

## Summary

The finite-dimensional complex $\mathrm{C}^{*}$-algebras are direct sums of matrix algebras $M_n(\mathbb C)$. A nontrivial complex information structure requires a block with $n\ge2$; the smallest such block is $M_2(\mathbb C)$ of complex dimension $4$, with Hermitian sector $\mathrm{Herm}_2(\mathbb C)$ of real dimension $4$ and state space the Bloch ball. The commutative algebra $\mathbb C\oplus\mathbb C$ has dimension $2$ but no nontrivial projections or noncommutativity; $\mathbb C$ and $\mathbb H$ have too small a Hermitian sector to carry complex states. The real-type algebras $M_n(\mathbb R)$, $M_n(\mathbb C)$ and $M_n(\mathbb H)$ have Hermitian sectors of real dimensions $n(n+1)/2$, $n^2$ and $n(2n-1)$ respectively; they complexify to complex matrix algebras, and none is a new complex minimiser. The biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$ is the minimal complex case.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $M_n(\mathbb C)$ | complex matrix algebra, complex dimension $n^2$ |
| $M_n(\mathbb R)$ | real matrix algebra |
| $M_n(\mathbb H)$ | quaternionic matrix algebra |
| $\mathrm{Herm}_n(\mathbb C)$ | Hermitian matrices, real dimension $n^2$ |
| $\mathrm{Sym}_n(\mathbb R)$ | real symmetric matrices, real dimension $n(n+1)/2$ |
| $A^{+},A^{-}$ | informational and material sectors |
| $\mathbb B$ | biquaternion algebra $\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$ |

## Further Reading

- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The ten requirements and their discussion.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The matrix cases in detail.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The sector $A^{+}$ and the positive cone.
- [The Common Object of the Informational and Material Theories](the-common-object-of-the-informational-and-material-theories.html). The common algebraic datum.
- [The Two Sectors of a General Algebra and the Exchange](the-two-sectors-of-a-general-algebra-and-the-exchange.html). The sector exchange.
- [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html). The biquaternion verification and minimality proof.
- [The Matrix Algebras: Material Sector](the-matrix-algebras-material-sector.html). The material sectors of the matrix cases.
