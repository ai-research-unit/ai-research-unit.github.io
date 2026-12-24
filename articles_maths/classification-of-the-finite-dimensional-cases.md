# __Classification of the Finite-Dimensional Cases__

## Introduction

This article is the general classification of the finite-dimensional algebraic structures that can carry the complex information theory of [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The answer in the complex case is short: every finite-dimensional complex $\mathrm{C}^{*}$-algebra carrying a nontrivial information structure has at least one matrix block $M_n(\mathbb C)$ with $n\ge2$; the complex dimension of the smallest such algebra is $4$, attained uniquely by $M_2(\mathbb C)$. The biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$ is exactly this minimal case. The real-type structures — $M_n(\mathbb R)$, $M_n(\mathbb C)$ viewed as a real algebra, and $M_n(\mathbb H)$ — have weaker Hermitian sectors, and they are compared rather than classified as complex information theories. The biquaternion instance is [Classification of the Finite-Dimensional Cases: The Biquaternion Algebra](classification-of-the-finite-dimensional-cases-the-biquaternion-algebra.html).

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
The algebra $\mathbb C\oplus\mathbb C$ has complex dimension $2$, but it is commutative and its Hermitian sector is $\mathbb R\oplus\mathbb R$, whose projections are the four elements of $\{0,1\}\oplus\{0,1\}$, all commuting; it fails the noncommutative requirement. The commutative comparison is therefore not a counterexample to the bound.

*Proof of the classification step.* In a block $M_n(\mathbb C)$, the fixed space of the conjugate transpose is the real vector space $\mathrm{Herm}_n(\mathbb C)$. A Hermitian matrix has $n$ real diagonal entries and, above the diagonal, $n(n-1)/2$ arbitrary complex entries, hence real dimension $n+2\cdot n(n-1)/2=n^{2}$. The anti-fixed space consists of skew-Hermitian matrices; multiplying by $i$ identifies it with the Hermitian space, so it also has real dimension $n^{2}$ and is the real Lie algebra $\mathfrak{u}(n)$ under the commutator. The PSD cone, identity and matrix trace are exactly the blockwise ones described above. A block of size $n=1$ is commutative and has no nontrivial projection, so the smallest admissible block has $n\ge2$; its complex dimension is $n^2$, minimized at $n=2$ with value $4$, and $M_2(\mathbb C)$ is the unique such block up to isomorphism. $\square$

## The Hermitian Sector of the Minimal Case

For $A=M_2(\mathbb C)$,
$$
A^{+}=\mathrm{Herm}_2(\mathbb C)=\left\{\begin{pmatrix}t+z&x-iy\\x+iy&t-z\end{pmatrix}:t,x,y,z\in\mathbb R\right\}.
$$
As a real vector space it has dimension $4$, with coordinates $(t,x,y,z)$. The identity is $I_2$ and the trace is the matrix trace, $\operatorname{tr}(tI_2+x\sigma_x+y\sigma_y+z\sigma_z)=2t$. The positive cone is the set of positive semidefinite matrices, described by $t\ge0$ and $t^2\ge x^2+y^2+z^2$. The state space is its trace-one slice, the Bloch ball
$$
\mathcal D=\{tI_2+x\sigma_x+y\sigma_y+z\sigma_z:\ t=\tfrac12,\ x^2+y^2+z^2\le\tfrac14\}.
$$
The determinant is $t^2-x^2-y^2-z^2$, the Lorentz quadratic of the sector; its zero set is the light cone of rank-one Hermitian matrices (the two sheets of positive and negative semidefinite matrices), and the pure states are its positive trace-one slice $t=\tfrac12$, $x^2+y^2+z^2=\tfrac14$, the Bloch sphere. The Pauli matrices $\sigma_x,\sigma_y,\sigma_z$ furnish the three imaginary quaternion units under the isomorphism $\mathbb B\cong M_2(\mathbb C)$; the scalar $2t$ is the trace direction. Thus the minimal complex algebra has a Hermitian sector of real dimension $4$ and a state space of real dimension $3$ with boundary the Bloch sphere.

The isomorphisms
$$
\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)
$$
identify the quaternion units with the Pauli matrices up to a factor of $i$. The choice of identification is not unique, but the complex algebra $M_2(\mathbb C)$ is unique up to isomorphism; the classification of the minimal case is therefore independent of the chosen matrix representation.

*Proof.* A Hermitian matrix in the displayed coordinates has eigenvalues $t\pm\sqrt{x^2+y^2+z^2}$, because its traceless part has characteristic polynomial $\lambda^2-(x^2+y^2+z^2)$. It is positive semidefinite exactly when both eigenvalues are non-negative, that is $t\ge\sqrt{x^2+y^2+z^2}$. Its trace is $2t$, so the trace-one states have $t=\tfrac12$ and $x^2+y^2+z^2\le\tfrac14$, the Bloch ball. Its determinant is $t^2-x^2-y^2-z^2$, which vanishes exactly when one eigenvalue is zero; together with $t=\tfrac12$ this gives $x^2+y^2+z^2=\tfrac14$, the Bloch sphere of pure states. $\square$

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
| $M_n(\mathbb H)$ | quaternion conjugate transpose | quaternionic Hermitian matrices | $n(2n-1)$ | quaternionic anti-Hermitian, $n(2n+1)$ |

The smallest real-type algebra with a Hermitian sector of dimension greater than one is $M_2(\mathbb R)$, with $\dim\mathrm{Sym}_2(\mathbb R)=3$; the quaternion algebra $M_1(\mathbb H)=\mathbb H$ has the one-dimensional sector $A^{+}=\mathbb R$ and is informational only at the scalar level.

*Proof of the table.* For $M_n(\mathbb R)$ with transpose, symmetry fixes the $n$ diagonal entries and the $n(n-1)/2$ upper entries, giving $n(n+1)/2$; skew-symmetry fixes the diagonal to zero and determines the lower entries from the upper, giving $n(n-1)/2$. For $M_n(\mathbb C)$ viewed as a real algebra with conjugate transpose, the Hermitian and skew-Hermitian spaces each have real dimension $n^2$, as in the complex block computation. For $M_n(\mathbb H)$ with quaternionic conjugate transpose, a Hermitian matrix has $n$ real diagonal entries and, for each of the $n(n-1)/2$ pairs above the diagonal, an arbitrary quaternion (four real parameters); hence $\dim_{\mathbb R}A^{+}=n+4\cdot n(n-1)/2=n(2n-1)$. An anti-Hermitian matrix has $n$ pure imaginary diagonal entries (three parameters each) and arbitrary quaternions above the diagonal, so $\dim_{\mathbb R}A^{-}=3n+4\cdot n(n-1)/2=n(2n+1)$. $\square$

The algebra $M_2(\mathbb R)$ has a nontrivial material sector of dimension $1$ and is the smallest real matrix case in which both sectors are non-zero. The complexification of each real-type algebra is a direct sum of complex matrix algebras; for example
$$
\mathbb C\otimes_{\mathbb R}M_n(\mathbb R)\cong M_n(\mathbb C),\qquad
\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C).
$$
The complexification of the quaternion algebra is the biquaternion algebra, and the complexification of $M_2(\mathbb R)$ is also $M_2(\mathbb C)$. The smallest real-type cases therefore have Hermitian sectors of real dimension $3$ or $1$, below the complex minimal case, though in general the real-type dimensions can exceed it; none of them carries the full complex information theory with complex scalars, and they are real-type comparisons, not additional complex minimisers.

*Proof of the complexification formulas.* For $M_n(\mathbb R)$, complexifying matrix entries gives $M_n(\mathbb C)$, with the conjugate-transpose involution restricting to the transpose on real matrices. For $\mathbb H$, the complexification is the central simple complex algebra generated by $\mathbb H$ and the complex unit; since $\mathbb H$ is a four-dimensional central simple real algebra and every finite-dimensional central simple complex algebra is a matrix algebra, its complexification is a matrix block. The complex quaternion algebra contains a pair of orthogonal idempotents, for example $e=\tfrac12(1+i_{\mathbb C}i)$ and $1-e$, and is isomorphic to $M_2(\mathbb C)$; hence $\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$. $\square$

## The Commutative Comparison

The algebra $\mathbb C\oplus\mathbb C$ is a finite-dimensional commutative $\mathrm{C}^{*}$-algebra. Its Hermitian sector is $\mathbb R\oplus\mathbb R$, its positive cone is the quadrant, its projections are the four elements of $\{0,1\}\oplus\{0,1\}$, all commuting, and it has no noncommutative matrix block. It carries a classical two-point probability theory, not the complex matrix information theory of the requirements. The contrast with $M_2(\mathbb C)$ shows which requirement forces the dimension bound: noncommutativity, which in a finite-dimensional $\mathrm{C}^{*}$-algebra is equivalent to the presence of a block $M_n(\mathbb C)$ with $n\ge2$, forces the bound, and the smallest such block is $M_2(\mathbb C)$ of complex dimension $4$.

## Why the Minimal Case Is Not a Scalar Field

The scalar field $\mathbb C$ has complex dimension $1$, but its Hermitian sector is $\mathbb R$, which is one-dimensional and totally ordered. There are no nontrivial projections, no noncommutative products, no Bloch direction and no matrix amplification. It cannot carry a channel theory with complete positivity or a tensor-closed state theory of the required kind. The quaternion algebra $\mathbb H$ is noncommutative, but with quaternion conjugation its fixed space is only the scalar real line; it has no non-trivial Hermitian sector, so it cannot carry the complex states. The biquaternion algebra $\mathbb B$ combines the two: it is a complex algebra, it is noncommutative, and its Hermitian sector is the four-dimensional $\mathrm{Herm}_2(\mathbb C)$ that contains the Bloch ball. This is why the minimal complex case is $M_2(\mathbb C)$ and not $\mathbb C$ or $\mathbb H$.

*Proof.* For $\mathbb C$ with complex conjugation, $A^{+}=\mathbb R$ is one-dimensional, so every projection is $0$ or $1$ and every Hermitian element is real; R6 fails. For $\mathbb H$ with quaternion conjugation, writing $q=a+\vec v$ gives $A^{+}=\mathbb R$ again, so the Hermitian sector is only one-dimensional and no two-level state space exists. For $\mathbb B\cong M_2(\mathbb C)$, the fixed space is $\mathrm{Herm}_2(\mathbb C)$, of real dimension $4$, with nontrivial projections and noncommuting elements. Thus among these three algebras only $M_2(\mathbb C)$ meets the requirements. $\square$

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

*Proof.* The identification $\mathbb B\cong M_2(\mathbb C)$ carries ${}^{*}$ to the conjugate transpose, so $\mathbb B_\Psi$ is $\mathrm{Herm}_2(\mathbb C)$, a real four-dimensional space. The positive cone is the PSD cone, the trace is $2\,\mathrm{Sc}$ (twice the scalar part, equal to the matrix trace), and the spectral theorem is the $2\times2$ Hermitian diagonalisation. Rank-one projections are nontrivial, and the algebra is noncommutative. Matrix amplifications satisfy $\mathbb B\otimes M_k(\mathbb C)\cong M_2(\mathbb C)\otimes M_k(\mathbb C)\cong M_{2k}(\mathbb C)$ by the Kronecker product, and tensor powers satisfy $\mathbb B^{\otimes n}\cong M_2(\mathbb C)^{\otimes n}\cong M_{2^n}(\mathbb C)$. The scalar multiplication by $i$ is the complex structure of $\mathbb B$; hence all ten requirements hold. $\square$

The material sector $\mathbb B_\Phi=\{iq'_t e_t+\vec q\}$ has real dimension $4$ and is $\mathfrak{u}(2)$ under the commutator. It carries no positive cone and no non-zero idempotent; its non-zero lightlike elements are the scaled idempotents $2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$. The asymmetry between the two sectors is the concrete form of the general statement that the informational theory is rich and the material theory is small.

*Proof.* Under $\mathbb B\cong M_2(\mathbb C)$ the material sector is the anti-Hermitian space, real dimension $4$, which is $\mathfrak{u}(2)$ under the commutator. Since $A^{-}\cap A^{+}=\{0\}$ and $C_+\subseteq A^{+}$, it carries no positive cone, and an idempotent in it would satisfy $e=e^{2}\in A^{+}\cap A^{-}=\{0\}$. For the null elements, write $\tilde Q=it e_t+\vec q\in\mathbb B_\Phi$; its norm is $N(\tilde Q)=-t^{2}+|\vec q|^{2}$, so $\tilde Q$ is null exactly when $|\vec q|=|t|$. If $t\neq0$, put $\vec n=\vec q/t$, a unit vector, and $\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n)$; then
$$
2it\,\tilde\Pi_{\mathrm{id},--}(\vec n)=it(e_t-i\vec n)=ite_t+t\vec n=ite_t+\vec q=\tilde Q.
$$
If $t=0$, the null condition gives $\vec q=0$ and $\tilde Q=0$. $\square$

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
