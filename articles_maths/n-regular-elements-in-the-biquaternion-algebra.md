# __N-Regular Elements in the Biquaternion Algebra__

## Introduction

The scalar of the biquaternion algebra is

$$
N=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2,
\qquad B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

An element is **N-Regular** when $N\neq0$. This article proves that the N-Regular elements are exactly the invertible elements of the algebra, gives the inverse in closed form, describes the group of invertibles, and records the criterion on the six remarkable subspaces and in the matrix representations. The origin has $N(0)=0$ and is not invertible.

The scalar $N$, its identity $\tilde Q\tilde Q^{\natural}=Ne_t$ and the annihilators are *The Scalar $N$ and the Annihilators in the Biquaternion Algebra*. The complementary case $N=0$ and the N-Null elements, namely the zero divisors together with the origin, are *N-Null Elements in the Biquaternion Algebra: the Zero Divisors*. The algebra and its coordinates are *The Four Conjugations*; the six remarkable subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ the unit, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The product is the plain product of the algebra, with unit $e_t$.

## Definition and the N-Regularity–Invertibility Theorem

**Definition.** An element $\tilde Q\in\mathbb{B}$ is **N-Regular** when $N(\tilde Q)\neq0$, equivalently when

$$
Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0 .
$$

It is **N-Null** when $N(\tilde Q)=0$.

**Definition.** An element $\tilde U\in\mathbb{B}$ is **invertible** when there is $\tilde V\in\mathbb{B}$ with

$$
\tilde U\tilde V=\tilde V\tilde U=e_t .
$$

**Theorem (the N-regularity and invertibility theorem).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

1. $\tilde Q$ is N-Regular;
2. $N(\tilde Q)\neq0$;
3. $\tilde Q$ is invertible;
4. $\mathrm{Ann}_r(\tilde Q)=0$;
5. $\mathrm{Ann}_l(\tilde Q)=0$;
6. left multiplication $L_{\tilde Q}:\tilde X\mapsto\tilde Q\tilde X$ is bijective;
7. right multiplication $R_{\tilde Q}:\tilde X\mapsto\tilde X\tilde Q$ is bijective;
8. the matrix $\mathsf M_2(\tilde Q)$ is invertible.

*Proof.* $(1)\iff(2)$: this is the definition of N-Regular.

$(2)\Rightarrow(3)$: by the conjugate identity $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N e_t$, the element

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N}
$$

satisfies $\tilde Q\tilde Q^{-1}=\tilde Q^{-1}\tilde Q=e_t$.

$(3)\Rightarrow(4)$: if $\tilde Q\tilde X=0$, multiplying on the left by $\tilde Q^{-1}$ gives $\tilde X=0$. The same argument on the right gives $(3)\Rightarrow(5)$.

$(4)\Rightarrow(6)$: left multiplication is injective because its kernel is $\mathrm{Ann}_r(\tilde Q)=0$; on the finite-dimensional complex space $\mathbb{B}$ an injective linear map is bijective. Similarly $(5)\Rightarrow(7)$.

$(6)\Rightarrow(2)$: if $N=0$ and $\tilde Q\neq0$, the explicit annihilator of *The Scalar $N$ and the Annihilators in the Biquaternion Algebra* is non-zero, so left multiplication is not injective. If $\tilde Q=0$, left multiplication is not bijective either. The same argument applies with right multiplication for $(7)\Rightarrow(2)$.

$(8)\Leftrightarrow(2)$: $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$, so the matrix is invertible exactly when $N\neq0$. ∎

**Theorem (uniqueness and polynomial form of the inverse).** An invertible element has exactly one inverse, and

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N}
=\frac{Q_te_t-\vec Q}{Q_t^2+B^2}
=\frac{2Q_te_t-\tilde Q}{N}.
$$

The inverse lies in the complex span of $e_t$ and $\tilde Q$, and $N(\tilde Q^{-1})=1/N$.

*Proof.* If $\tilde V$ and $\tilde W$ are inverses, then $\tilde V=\tilde V(\tilde Q\tilde W)=(\tilde V\tilde Q)\tilde W=\tilde W$. The displayed formulas follow from $\tilde Q^{\natural}=Q_te_t-\vec Q=2Q_te_t-\tilde Q$, and multiplicativity gives $N(\tilde Q)N(\tilde Q^{-1})=N(e_t)=1$. ∎

**Corollary (the inverse of a product).** If $\tilde Q_1,\tilde Q_2$ are N-Regular, then

$$
(\tilde Q_1\tilde Q_2)^{-1}=\tilde Q_2^{-1}\tilde Q_1^{-1}.
$$

## The Group of Invertibles

**Definition.** The **N-Regular set** is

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

*Proof.* The two sets are complementary by the law of excluded middle on the complex number $N(\tilde Q)$. The description of the punctured cone is the theorem of *N-Null Elements in the Biquaternion Algebra: the Zero Divisors*. ∎

**Corollary (the zero cone).** The set $\mathbb{B}^{\times}$ is the complement of the cone $\mathcal N=\{Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}$. It is open and dense in $\mathbb{B}$, and $\partial\mathbb{B}^{\times}=\mathcal N$.

*Proof.* The set $\mathcal N$ is the zero set of a polynomial, hence closed, and it is a proper algebraic subset of $\mathbb{C}^4$, hence has empty interior. Its complement is therefore open and dense. The boundary of an open set is the intersection of its closure with the closure of its complement, which here is $\mathcal N$. ∎

**Remark ($N$ and $B^2$ decide different questions).** The N-Regular condition is $Q_t^2+B^2\neq0$; the condition $B^2\neq0$ alone does not decide invertibility. The element

$$
\tilde Q=e_t+\vec e_x+i\vec e_y
$$

has $B^2=1+i^2=0$ and $N=1^2+0=1\neq0$, so it is invertible. Conversely $e_t+\vec e_x$ has $B^2=1\neq0$ and is also invertible, while $e_t+i\vec e_x$ has $B^2=-1\neq0$ and $N=1-1=0$, so it is not invertible. Both scalars are needed for separate questions; invertibility is decided by $N$.

## Products and Sums

**Theorem (products).** Let $\tilde Q_1,\tilde Q_2\in\mathbb{B}$. Then $\tilde Q_1\tilde Q_2$ is N-Regular exactly when both factors are N-Regular, and is N-Null exactly when at least one factor is N-Null.

*Proof.* $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$ and a product of complex numbers is non-zero exactly when both factors are non-zero. ∎

**Remark (sums are not controlled).** A sum of two N-Regular elements need not be N-Regular. For example

$$
e_t+(-e_t+\vec e_x+i\vec e_y)=\vec e_x+i\vec e_y,
$$

where each summand has $N=1$ and the sum has $N=0$. Thus $\mathbb{B}^{\times}$ is not closed under addition.

## The Six Remarkable Subspaces

The N-Regular condition $N\neq0$ is read on each of the six remarkable subspaces, in the order of the three complementary pairs: the Hermitian pair $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$, the centre--vector pair $\mathbb{B}_{C},\mathbb{B}_{V}$ and the quaternion pair $\mathbb{B}_{H},\mathbb{B}_{iH}$. On the Hermitian and anti-Hermitian subspaces $N$ is an indefinite real quadratic form and the N-Regular set is the complement of a real null cone; on the centre it is the punctured complex scalar line; on the vector subspace it is the complement of the null cone; on the quaternion and anti-quaternion subspaces it is everything except the origin.

### The Hermitian Subspace

An element of $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'\in\mathbb{R}^3 .
$$

Its scalar is

$$
N(\tilde Q)=q_t^2-|\vec q'|^2,
$$

because $B^2=-|\vec q'|^2$. Hence $\tilde Q$ is N-Regular exactly when

$$
q_t^2\neq|\vec q'|^2 .
$$

The two inequalities give the two real regions $q_t^2>|\vec q'|^2$ and $q_t^2<|\vec q'|^2$. The inverse is

$$
\tilde Q^{-1}=\frac{q_te_t-i\vec q'}{q_t^2-|\vec q'|^2},
$$

which is Hermitian because the denominator is real and the vector coefficient is purely imaginary. The N-Null Hermitian elements satisfy $q_t=\pm|\vec q'|$, the two real null cones. The N-Regular set meets $\mathbb{B}_{\Psi}$ in the complement of this N-null cone: it contains the real scalar line except the origin, and it contains every Hermitian element off the cone. N-Regularity on $\mathbb{B}_{\Psi}$ is therefore not non-scalarity: a real scalar $q_te_t$ with $q_t\neq0$ is N-Regular, while a non-scalar element on the N-null cone is not.

### The Anti-Hermitian Subspace

An element of $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=iq'_te_t+\vec q,\qquad q'_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3 .
$$

Its scalar is

$$
N(\tilde Q)=|\vec q|^2-q'_t{}^2,
$$

because $B^2=|\vec q|^2$. Hence $\tilde Q$ is N-Regular exactly when

$$
|\vec q|^2\neq q'_t{}^2 .
$$

The inverse is

$$
\tilde Q^{-1}=\frac{iq'_te_t-\vec q}{|\vec q|^2-q'_t{}^2},
$$

which is anti-Hermitian because the denominator is real and the scalar coefficient is purely imaginary. The N-Null anti-Hermitian elements satisfy $|\vec q|=\pm q'_t$, the same two real null cones read in the anti-Hermitian subspace. The N-Regular set meets $\mathbb{B}_{\Phi}$ in the complement of this N-null cone: it contains the imaginary scalar line except the origin, and it contains every anti-Hermitian element off the cone. N-Regularity on $\mathbb{B}_{\Phi}$ is again not non-scalarity: an imaginary scalar $iq'_te_t$ with $q'_t\neq0$ is N-Regular, while a non-scalar element on the N-null cone is not.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes, so

$$
N(\tilde Q)=Q_t^2 .
$$

Hence $\tilde Q$ is N-Regular exactly when $Q_t\neq0$. The N-Regular set meets $\mathbb{B}_C$ in the punctured complex scalar line $\mathbb{B}_C\setminus\{0\}$. Every nonzero scalar is invertible, with inverse $Q_t^{-1}e_t$; the origin is the only Non-Regular point of the centre.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_k\in\mathbb{C},
$$

with $Q_t=0$. On it

$$
N(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=B^2(\tilde Q),
$$

the null quadratic form of the standard bilinear form on $\mathbb{C}^{3}$. Hence $\tilde Q$ is N-Regular exactly when

$$
Q_x^2+Q_y^2+Q_z^2\neq0,
$$

that is, exactly when $\vec Q$ lies off the N-null cone $\{Q_x^2+Q_y^2+Q_z^2=0\}$ in $\mathbb{C}^{3}$:

$$
\{\tilde Q\in\mathbb{B}_V:N(\tilde Q)\neq0\}
=\{\tilde Q\in\mathbb{B}_V:Q_x^2+Q_y^2+Q_z^2\neq0\}.
$$

On $\mathbb{B}_V$ the scalars $N$ and $B^2$ coincide, so N-regularity and radiality coincide there. The inverse of an N-Regular pure vector is

$$
\tilde Q^{-1}=\frac{-\vec Q}{Q_x^2+Q_y^2+Q_z^2},
$$

which is a pure vector. The origin lies on the cone and is N-Null; every nonzero point of the cone is N-Null as well.

### The Quaternion Subspace

An element of the quaternion subspace is an ordinary real quaternion

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\qquad q_t,q_x,q_y,q_z\in\mathbb{R}.
$$

Its scalar is

$$
N(\tilde Q)=q_t^2+q_x^2+q_y^2+q_z^2 .
$$

This is a sum of squares of real numbers, so $N(\tilde Q)=0$ if and only if $\tilde Q=0$. Hence $\tilde Q$ is N-Regular exactly when $\tilde Q\neq0$, and the N-Regular set meets $\mathbb{B}_H$ in $\mathbb{B}_H\setminus\{0\}$. Every nonzero quaternion is invertible, with inverse $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$; $\mathbb{B}_H$ is a division algebra. The origin is the only Non-Regular point of the quaternion subspace.

### The Anti-Quaternion Subspace

An element of the anti-quaternion subspace is

$$
\tilde Q=i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z),\qquad q_t',q_x',q_y',q_z'\in\mathbb{R}.
$$

All four coordinates are purely imaginary, so

$$
N(\tilde Q)=-\bigl(q_t'^2+q_x'^2+q_y'^2+q_z'^2\bigr).
$$

This is minus a sum of squares of real numbers, so $N(\tilde Q)=0$ if and only if $\tilde Q=0$. Hence $\tilde Q$ is N-Regular exactly when $\tilde Q\neq0$, and the N-Regular set meets $\mathbb{B}_{iH}$ in $\mathbb{B}_{iH}\setminus\{0\}$. Every nonzero anti-quaternion is invertible, with inverse $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$; the origin is the only Non-Regular point of the anti-quaternion subspace.

Thus the N-Regular set meets the Hermitian and anti-Hermitian subspaces in the complements of their real null cones, the centre in the punctured complex scalar line, the vector subspace in the complement of the null cone, and the quaternion and anti-quaternion subspaces in their punctured spaces.

## Matrix Readings

In the Pauli $2\times2$ representation,

$$
\det\mathsf M_2(\tilde Q)=N(\tilde Q)=Q_t^2+B^2 .
$$

Thus $\tilde Q$ is N-Regular exactly when $\mathsf M_2(\tilde Q)$ is invertible, and its matrix inverse is the image of $\tilde Q^{\natural}/N$.

In the $4\times4$ left and right regular representations,

$$
L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q),
\qquad
R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2,
$$

the determinants are $N(\tilde Q)^2$, and the matrices are invertible exactly when $N(\tilde Q)\neq0$. They are the matrices of left and right multiplication, so this agrees with the annihilator criterion.

In the axis-free $4\times4$ representation the matrix of $\tilde Q$ is invertible exactly when $N(\tilde Q)\neq0$, because it is a faithful representation of the algebra and a faithful representation sends an invertible element to an invertible matrix and a non-invertible element to a non-invertible matrix. The criterion is therefore the same in the three representations.

## Summary

An element $\tilde Q$ is N-Regular exactly when

$$
N(\tilde Q)=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0 .
$$

For $\tilde Q\neq0$ this is equivalent to invertibility, to the vanishing of both annihilators, to the injectivity of either one-sided multiplication, and to the invertibility of $\mathsf M_2(\tilde Q)$. The inverse is

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}
=\frac{Q_te_t-\vec Q}{Q_t^2+B^2}=\frac{2Q_te_t-\tilde Q}{N(\tilde Q)} .
$$

The N-Regular set $\mathbb{B}^{\times}=\{N\neq0\}$ is the group of invertible elements; the origin $N(0)=0$ is not in it and is not invertible. It is open and dense, with boundary the zero cone $\mathcal N=\{N=0\}$, which is the set of non-invertible elements. Products of N-Regular elements are N-Regular, but sums need not be. On the six remarkable subspaces the condition is $q_t^2\neq|\vec q'|^2$ on $\mathbb{B}_{\Psi}$, $|\vec q|^2\neq q'_t{}^2$ on $\mathbb{B}_{\Phi}$, $Q_t\neq0$ on $\mathbb{B}_C$, $Q_x^2+Q_y^2+Q_z^2\neq0$ on $\mathbb{B}_V$, and non-vanishing on $\mathbb{B}_H$ and on $\mathbb{B}_{iH}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | the quaternion conjugate |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=Q_t^2+B^2$ | the scalar, the quaternionic norm |
| $N\neq0$ | the N-Regular condition |
| $\mathbb{B}^{\times}$ | the group of invertibles |
| $\mathcal N=\{N=0\}$ | the zero cone |
| $\tilde Q^{-1}=\tilde Q^{\natural}/N$ | the inverse of an N-Regular element |

## Further Reading

- [The Scalar $N$ and the Annihilators in the Biquaternion Algebra](the-scalar-n-and-the-annihilators-in-the-biquaternion-algebra.html), for $N$, its identity and the annihilators.
- [N-Null Elements in the Biquaternion Algebra: the Zero Divisors](n-null-elements-in-the-biquaternion-algebra-zero-divisors.html), for the complementary case $N=0$ and the non-invertibles, the zero divisors together with the origin.
- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for $B$ and $B^2$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar line and the vector subspace.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the real and imaginary quaternion subspaces.
- [M$_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the $2\times2$ matrix model and its determinant.
