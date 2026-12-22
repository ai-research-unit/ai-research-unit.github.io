# __The Informational Sector of an Algebra with Involution__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra and let $a\mapsto a^{*}$ be its involution. The **informational sector** of $A$ is the fixed space
$$
A^{+}=\{a\in A:a^{*}=a\}.
$$
This article defines $A^{+}$, the Hermitian decomposition, the positive cone and the order unit, and records the spectral resolution. It is the general finite-dimensional statement; the algebraic positivity results are in [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html), [Hermitian Elements and the Order Unit](hermitian-elements-and-the-order-unit.html) and [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html), and the general pair of sectors is in [Informational-Material Synthesis: The Two Sectors and Their Comparison](informational-material-synthesis-the-two-sectors-and-their-comparison.html).

## Standing Setting

$A$ is a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra, equivalently a finite-dimensional semisimple complex $*$-algebra with a positive involution. By the finite-dimensional Wedderburn–Artin theorem
$$
A\cong\bigoplus_i M_{n_i}(\mathbb C),
$$
and in each block the involution is the conjugate transpose. The canonical positive trace of the wing is $\tau:A\to\mathbb C$ with $\tau(ab)=\tau(ba)$ and $\tau(a^{*}a)>0$ for $a\ne0$; it is the matrix trace in the block instances. The **anti-fixed** sector is
$$
A^{-}=\{a\in A:a^{*}=-a\}.
$$

**Proposition (the Hermitian decomposition).** Every $a\in A$ splits uniquely as
$$
a=a^{+}+a^{-},\qquad a^{+}=\tfrac12(a+a^{*})\in A^{+},\quad a^{-}=\tfrac12(a-a^{*})\in A^{-}.
$$
Hence $A=A^{+}\oplus A^{-}$ as real vector spaces, and the complex dimension of $A$ is $\dim_{\mathbb R}A^{+}$. The sum is direct because $2$ is invertible.

*Proof.* The two projections are linear, their sum is the identity, and $A^{+}\cap A^{-}=\{0\}$ since $x=-x$ forces $x=0$. $\square$

## The Positive Cone and the Order Unit

**Definition.** The **positive cone** of $A^{+}$ is
$$
C_+=\Bigl\{\sum_j a_j^{*}a_j:a_j\in A\Bigr\}.
$$
It is a convex cone in $A^{+}$, closed, and pointed: $C_+\cap(-C_+)=\{0\}$. Write $a\ge0$ for $a\in C_+$ and $a\le b$ for $b-a\in C_+$.

**Proposition (order unit).** $1=1^{*}1\in C_+$, and for every $h\in A^{+}$ there is $\lambda>0$ with $-\lambda1\le h\le\lambda1$. Thus $1$ is an order unit and $A^{+}$ is an ordered real vector space.

*Proof.* The spectral resolution below gives $\lVert h\rVert_{\mathrm{sp}}=\inf\{\lambda:h\le\lambda1\}$ and proves the assertion. $\square$

**Proposition (cone-of-squares).** In a finite-dimensional $\mathrm{C}^{*}$-algebra $C_+=\{a^{2}:a\in A^{+}\}$; in each matrix block this is the positive semidefinite cone.

*Proof.* Every positive matrix has a positive square root; the block statement gives the claim. $\square$

**Example.** For $A=M_n(\mathbb C)$ with the conjugate transpose, $A^{+}=\mathrm{Herm}_n(\mathbb C)$ and $C_+$ is the cone of positive semidefinite Hermitian matrices. For the biquaternion algebra $A=\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong M_2(\mathbb C)$, $A^{+}=\mathbb B_\Psi=\mathrm{Herm}_2(\mathbb C)$.

## The Jordan Structure and the Spectral Resolution

The associative product does not preserve $A^{+}$, but the symmetrised product
$$
x\bullet y=\tfrac12(xy+yx)
$$
does. With this product $A^{+}$ is a finite-dimensional Euclidean Jordan algebra; the cone $C_+$ is its positive cone and the order unit is its identity. It is a JB-algebra, and the finite-dimensional Jordan spectral theorem applies.

**Theorem (spectral resolution).** For every $x\in A^{+}$ there are pairwise orthogonal projections $e_1,\dots,e_m\in A^{+}$ with $\sum_k e_k=1$ and real numbers $\lambda_1,\dots,\lambda_m$ such that
$$
x=\sum_k\lambda_k e_k.
$$
The projections commute with one another and with $x$, and $\lambda_k$ are the eigenvalues of $x$.

*Proof.* In each matrix block $x$ is Hermitian and is diagonalised by a unitary; the spectral projections of the blocks are the $e_k$. $\square$

**Corollary (functional calculus).** For every continuous $f:\mathbb R\to\mathbb R$, $f(x)=\sum_k f(\lambda_k)e_k$ lies in $A^{+}$; the map $f\mapsto f(x)$ is a unital algebra homomorphism from the algebra of functions on the spectrum. In particular $x\ge0$ iff all $\lambda_k\ge0$.

## Real-Type Variants

In the real-type case $A$ is a finite-dimensional unital real $\mathrm{C}^{*}$-algebra; its simple blocks are $M_n(\mathbb R)$, $M_n(\mathbb C)$ viewed as a real algebra, or $M_n(\mathbb H)$, and the involution is a positive real-linear anti-automorphism. The same decomposition $A=A^{+}\oplus A^{-}$ holds and $A^{+}$ is again an ordered real vector space with order unit $1$; the spectral theorem becomes the spectral theorem for real symmetric, complex Hermitian or quaternionic Hermitian matrices according to the block.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $A$ | finite-dimensional unital complex $\mathrm{C}^{*}$-algebra |
| $A^{+}$ | informational sector, the Hermitian elements |
| $A^{-}$ | anti-fixed (material) sector |
| $C_+$ | positive cone of $A^{+}$ |
| $x\bullet y$ | symmetrised product $\tfrac12(xy+yx)$ |
| $e_k$ | spectral projections |

## Further Reading

- [The Positive Cone of an Involutive Algebra](the-positive-cone-of-an-involutive-algebra.html). The general positivity.
- [Hermitian Elements and the Order Unit](hermitian-elements-and-the-order-unit.html). The order and the unit.
- [JB\*-Algebras and the Gelfand–Naimark Theorem](jb-star-algebras-and-the-gelfand-naimark-theorem.html). The Jordan structure.
- [The Material Sector of an Algebra with Involution](the-material-sector-of-an-algebra-with-involution.html). The complementary sector.
