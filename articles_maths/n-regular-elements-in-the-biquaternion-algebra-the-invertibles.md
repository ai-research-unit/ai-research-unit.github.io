# __N-Regular Elements in the Biquaternion Algebra: the Invertibles__

## Introduction

The scalar of the biquaternion algebra is

$$
N=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2,
\qquad B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

An element is **N-regular** when $N\neq0$. This article proves that the N-regular elements are exactly the invertible elements of the algebra, gives the inverse in closed form, describes the group of invertibles, and records the criterion on the vector subspace, on the Hermitian and anti-Hermitian subspaces, and in the matrix representations. The origin has $N(0)=0$ and is not invertible.

The scalar $N$, its identity $\tilde Q\tilde Q^{\natural}=Ne_t$ and the annihilators are *The Scalar $N$ and the Annihilators in the Biquaternion Algebra*. The complementary case $N=0$ and the non-invertibles, namely the zero divisors together with the origin, are *N-Degenerate Elements in the Biquaternion Algebra: the non-Invertibles (zero-divisors)*. The algebra and its coordinates are *The Four Conjugations*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ the unit, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The product is the plain product of the algebra, with unit $e_t$.

## Definition and the Invertibility Criterion

**Definition.** An element $\tilde Q\in\mathbb{B}$ is **N-regular** when $N(\tilde Q)\neq0$, equivalently when

$$
Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0 .
$$

It is **N-degenerate** when $N(\tilde Q)=0$.

**Definition.** An element $\tilde U\in\mathbb{B}$ is **invertible** when there is $\tilde V\in\mathbb{B}$ with

$$
\tilde U\tilde V=\tilde V\tilde U=e_t .
$$

**Theorem (the invertibility criterion).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

1. $N(\tilde Q)\neq0$;
2. $\tilde Q$ is invertible;
3. $\mathrm{Ann}_r(\tilde Q)=0$;
4. $\mathrm{Ann}_l(\tilde Q)=0$;
5. left multiplication $L_{\tilde Q}:\tilde X\mapsto\tilde Q\tilde X$ is bijective;
6. right multiplication $R_{\tilde Q}:\tilde X\mapsto\tilde X\tilde Q$ is bijective;
7. the matrix $\mathsf M_2(\tilde Q)$ is invertible.

*Proof.* $(1)\Rightarrow(2)$: by the conjugate identity $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N e_t$, the element

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N}
$$

satisfies $\tilde Q\tilde Q^{-1}=\tilde Q^{-1}\tilde Q=e_t$.

$(2)\Rightarrow(3)$: if $\tilde Q\tilde X=0$, multiplying on the left by $\tilde Q^{-1}$ gives $\tilde X=0$. The same argument on the right gives $(2)\Rightarrow(4)$.

$(3)\Rightarrow(5)$: left multiplication is injective because its kernel is $\mathrm{Ann}_r(\tilde Q)=0$; on the finite-dimensional complex space $\mathbb{B}$ an injective linear map is bijective. Similarly $(4)\Rightarrow(6)$.

$(5)\Rightarrow(1)$: if $N=0$ and $\tilde Q\neq0$, the explicit annihilator of *The Scalar $N$ and the Annihilators in the Biquaternion Algebra* is non-zero, so left multiplication is not injective. If $\tilde Q=0$, left multiplication is not bijective either. The same argument applies with right multiplication for $(6)\Rightarrow(1)$.

$(7)\Leftrightarrow(1)$: $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$, so the matrix is invertible exactly when $N\neq0$. ∎

**Theorem (uniqueness and polynomial form of the inverse).** An invertible element has exactly one inverse, and

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N}
=\frac{Q_te_t-\vec Q}{Q_t^2+B^2}
=\frac{2Q_te_t-\tilde Q}{N}.
$$

The inverse lies in the complex span of $e_t$ and $\tilde Q$, and $N(\tilde Q^{-1})=1/N$.

*Proof.* If $\tilde V$ and $\tilde W$ are inverses, then $\tilde V=\tilde V(\tilde Q\tilde W)=(\tilde V\tilde Q)\tilde W=\tilde W$. The displayed formulas follow from $\tilde Q^{\natural}=Q_te_t-\vec Q=2Q_te_t-\tilde Q$, and multiplicativity gives $N(\tilde Q)N(\tilde Q^{-1})=N(e_t)=1$. ∎

**Corollary (the inverse of a product).** If $\tilde Q_1,\tilde Q_2$ are N-regular, then

$$
(\tilde Q_1\tilde Q_2)^{-1}=\tilde Q_2^{-1}\tilde Q_1^{-1}.
$$

## The Group of Invertibles

**Definition.** The **N-regular set** is

$$
\mathbb{B}^{\times}=\{\tilde Q\in\mathbb{B}:N(\tilde Q)\neq0\}.
$$

**Theorem.** $\mathbb{B}^{\times}$ is a group under the plain product.

*Proof.* Closure follows from $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$. Associativity is that of the algebra. The unit is $e_t$, with $N(e_t)=1$. The inverse of $\tilde Q$ is $\tilde Q^{\natural}/N(\tilde Q)$, which lies in $\mathbb{B}^{\times}$ because its scalar is $1/N(\tilde Q)\neq0$. ∎

**Theorem (the partition).** The algebra is the disjoint union

$$
\mathbb{B}=\{\tilde Q:N(\tilde Q)\neq0\}\uplus\{\tilde Q:N(\tilde Q)=0\}
=\mathbb{B}^{\times}\uplus\mathcal N,
\qquad \mathcal N=\{N=0\}.
$$

The first set is the group of invertibles. The second is the zero cone; it contains the origin, and its punctured part consists of the zero divisors.

*Proof.* The two sets are complementary by the law of excluded middle on the complex number $N(\tilde Q)$. The description of the punctured cone is the theorem of *N-Degenerate Elements in the Biquaternion Algebra: the non-Invertibles (zero-divisors)*. ∎

**Corollary (the zero cone).** The set $\mathbb{B}^{\times}$ is the complement of the cone $\mathcal N=\{Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}$. It is open and dense in $\mathbb{B}$, and $\partial\mathbb{B}^{\times}=\mathcal N$.

*Proof.* The set $\mathcal N$ is the zero set of a polynomial, hence closed, and it is a proper algebraic subset of $\mathbb{C}^4$, hence has empty interior. Its complement is therefore open and dense. The boundary of an open set is the intersection of its closure with the closure of its complement, which here is $\mathcal N$. ∎

**Remark ($N$ and $B^2$ decide different questions).** The N-regular condition is $Q_t^2+B^2\neq0$; the condition $B^2\neq0$ alone does not decide invertibility. The element

$$
\tilde Q=e_t+\vec e_x+i\vec e_y
$$

has $B^2=1+i^2=0$ and $N=1^2+0=1\neq0$, so it is invertible. Conversely $e_t+\vec e_x$ has $B^2=1\neq0$ and is also invertible, while $e_t+i\vec e_x$ has $B^2=-1\neq0$ and $N=1-1=0$, so it is not invertible. Both scalars are needed for separate questions; invertibility is decided by $N$.

## Products and Sums

**Theorem (products).** Let $\tilde Q_1,\tilde Q_2\in\mathbb{B}$. Then $\tilde Q_1\tilde Q_2$ is N-regular exactly when both factors are N-regular, and is N-degenerate exactly when at least one factor is N-degenerate.

*Proof.* $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ and a product of complex numbers is non-zero exactly when both factors are non-zero. ∎

**Remark (sums are not controlled).** A sum of two N-regular elements need not be N-regular. For example

$$
e_t+(-e_t+\vec e_x+i\vec e_y)=\vec e_x+i\vec e_y,
$$

where each summand has $N=1$ and the sum has $N=0$. Thus $\mathbb{B}^{\times}$ is not closed under addition.

## The Hermitian and Anti-Hermitian Subspaces

### The Hermitian Subspace

An element of $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec a,\qquad q_t\in\mathbb{R},\quad \vec a\in\mathbb{R}^3 .
$$

Its scalar is

$$
N(\tilde Q)=q_t^2-|\vec a|^2,
$$

because $B^2=-|\vec a|^2$. Hence $\tilde Q$ is N-regular exactly when

$$
q_t^2\neq|\vec a|^2 .
$$

The two signs give the two real regions $q_t^2>|\vec a|^2$ and $q_t^2<|\vec a|^2$. The inverse is

$$
\tilde Q^{-1}=\frac{q_te_t-i\vec a}{q_t^2-|\vec a|^2},
$$

which is Hermitian because the denominator is real and the vector coefficient is purely imaginary. The N-degenerate Hermitian elements satisfy $q_t=\pm|\vec a|$, the two real null cones.

### The Anti-Hermitian Subspace

An element of $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=ir_te_t+\vec b,\qquad r_t\in\mathbb{R},\quad \vec b\in\mathbb{R}^3 .
$$

Its scalar is

$$
N(\tilde Q)=|\vec b|^2-r_t^2,
$$

because $B^2=|\vec b|^2$. Hence $\tilde Q$ is N-regular exactly when

$$
|\vec b|^2\neq r_t^2 .
$$

The inverse is

$$
\tilde Q^{-1}=\frac{ir_te_t-\vec b}{|\vec b|^2-r_t^2},
$$

which is anti-Hermitian because the denominator is real and the scalar coefficient is purely imaginary. The N-degenerate anti-Hermitian elements satisfy $|\vec b|=\pm r_t$, the same two real null cones read in the anti-Hermitian subspace.

In both real forms the N-regular set is the complement of the null cone; it is not all non-scalar elements.

## Matrix Readings

In the Pauli $2\times2$ representation,

$$
\det\mathsf M_2(\tilde Q)=N(\tilde Q)=Q_t^2+B^2 .
$$

Thus $\tilde Q$ is N-regular exactly when $\mathsf M_2(\tilde Q)$ is invertible, and its matrix inverse is the image of $\tilde Q^{\natural}/N$.

In the $4\times4$ left and right regular representations,

$$
L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q),
\qquad
R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2,
$$

the determinants are $N(\tilde Q)^2$, and the matrices are invertible exactly when $N(\tilde Q)\neq0$. They are the matrices of left and right multiplication, so this agrees with the annihilator criterion.

In the axis-free $4\times4$ representation the matrix of $\tilde Q$ is invertible exactly when $N(\tilde Q)\neq0$, because it is a faithful representation of the algebra and a faithful representation sends an invertible element to an invertible matrix and a non-invertible element to a non-invertible matrix. The criterion is therefore the same in the three representations.

## Summary

An element $\tilde Q$ is N-regular exactly when

$$
N(\tilde Q)=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0 .
$$

For $\tilde Q\neq0$ this is equivalent to invertibility, to the vanishing of both annihilators, to the injectivity of either one-sided multiplication, and to the invertibility of $\mathsf M_2(\tilde Q)$. The inverse is

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}
=\frac{Q_te_t-\vec Q}{Q_t^2+B^2}=\frac{2Q_te_t-\tilde Q}{N(\tilde Q)} .
$$

The N-regular set $\mathbb{B}^{\times}=\{N\neq0\}$ is the group of invertible elements; the origin $N(0)=0$ is not in it and is not invertible. It is open and dense, with boundary the zero cone $\mathcal N=\{N=0\}$, which is the set of non-invertible elements. Products of N-regular elements are N-regular, but sums need not be. On the Hermitian subspace the condition is $q_t^2\neq|\vec a|^2$; on the anti-Hermitian subspace it is $|\vec b|^2\neq r_t^2$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | the quaternion conjugate |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=Q_t^2+B^2$ | the scalar, the quaternionic norm |
| $N\neq0$ | the N-regular condition |
| $\mathbb{B}^{\times}$ | the group of invertibles |
| $\mathcal N=\{N=0\}$ | the zero cone |
| $\tilde Q^{-1}=\tilde Q^{\natural}/N$ | the inverse of an N-regular element |

## Further Reading

- [The Scalar $N$ and the Annihilators in the Biquaternion Algebra](the-scalar-n-and-the-annihilators-in-the-biquaternion-algebra.html), for $N$, its identity and the annihilators.
- [N-Degenerate Elements in the Biquaternion Algebra: the non-Invertibles (zero-divisors)](n-degenerate-elements-in-the-biquaternion-algebra-the-non-invertibles-zero-divisors.html), for the complementary case $N=0$ and the non-invertibles, the zero divisors together with the origin.
- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for $B$ and $B^2$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms.
- [M$_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the $2\times2$ matrix model and its determinant.
