# __Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors__

## Introduction

The scalar of the biquaternion algebra is

$$
N=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2,
\qquad B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

An element is **Non-Regular** when $N=0$. This article studies the zero cone, separates its punctured part into the pure family and the non-pure family, gives explicit parametrisations and annihilator bases, proves the closure properties under products and scalar multiples, and records the restrictions to the six remarkable subspaces and the matrix readings.

A non-zero Non-Regular element is exactly a **zero divisor** of the algebra. The origin is Non-Regular and non-invertible, but it is not a zero divisor under the definition below; the Non-Regular elements are exactly the non-invertible elements, by the regularity and invertibility theorem of *Regular Elements in the Biquaternion Algebra*. The scalar $N$, the identity $\tilde Q\tilde Q^{\natural}=Ne_t$ and the annihilators are *The Scalar $N$ and the Annihilators in the Biquaternion Algebra*. The complementary case $N\neq0$ and the invertibles are *Regular Elements in the Biquaternion Algebra*. The algebra and its coordinates are *The Four Conjugations*; the six remarkable subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ the unit, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The product is the plain product of the algebra, with unit $e_t$.

## Zero Divisors and the Non-Regular Criterion

**Definition.** An element $\tilde Q$ is a **zero divisor** when $\tilde Q\neq0$ and at least one of its annihilators is non-zero; equivalently, when there is $\tilde X\neq0$ with $\tilde Q\tilde X=0$ or $\tilde X\tilde Q=0$.

**Theorem (the Non-Regular criterion).** Let $\tilde Q\neq0$. The following are equivalent:

1. $\tilde Q$ is Non-Regular;
2. $N(\tilde Q)=0$;
3. $Q_t^2+B^2=0$;
4. $\tilde Q$ is a zero divisor;
5. $\mathrm{Ann}_r(\tilde Q)\neq0$;
6. $\mathrm{Ann}_l(\tilde Q)\neq0$;
7. $\tilde Q$ is not invertible;
8. $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=0$;
9. $\mathsf M_2(\tilde Q)$ is singular.

In this case both annihilators have complex dimension $2$, the two-sided annihilator has complex dimension $1$, and the two one-sided annihilators are distinct planes.

*Proof.* $(1)\iff(2)$: this is the definition of Non-Regular. $(2)\iff(3)$: $N=Q_t^2+B^2$. $(2)\iff(8)$: the conjugate identity gives $\tilde Q\tilde Q^{\natural}=Ne_t$, and $\tilde Q\neq0$ makes $\tilde Q^{\natural}\neq0$. $(2)\iff(5)\iff(6)$ and the dimension statement are the annihilator theorem of *The Scalar $N$ and the Annihilators in the Biquaternion Algebra*. Equivalence with $(4)$ is the definition read through the equality of the two annihilator dimensions. Equivalence with $(7)$ is the invertibility criterion of *Regular Elements in the Biquaternion Algebra*, and $(9)$ is $\det\mathsf M_2(\tilde Q)=N(\tilde Q)$. ∎

At the origin the equivalence with $(4)$ is the only one that fails; $N(0)=0$, $0$ is non-invertible, and its annihilators are the whole algebra, but $0$ is excluded from the definition of a zero divisor.

**The origin.** The origin has $N=0$ and is non-invertible: $0\tilde V=0\neq e_t$ for every $\tilde V$. It is not a zero divisor, since the definition of a zero divisor requires the element itself to be non-zero. The Non-Regular set is therefore the origin together with the zero divisors, and it is exactly the set of non-invertible elements:

$$
\mathcal N=\{N=0\}=\{0\}\uplus\mathcal Z,\qquad
\mathcal Z=\{\tilde Q\neq0:N(\tilde Q)=0\},\qquad
\mathbb{B}\setminus\mathbb{B}^{\times}=\mathcal N.
$$

## The Pure Family

**Definition.** The **pure family** is

$$
\mathcal Z_{\mathrm p}=\{\tilde Q\neq0:N(\tilde Q)=0,\ Q_t=0\}.
$$

**Theorem.** For $\tilde Q\in\mathcal Z_{\mathrm p}$ the vector part is non-zero and isotropic,

$$
\vec Q\neq0,\qquad B^2=Q_x^2+Q_y^2+Q_z^2=0,
$$

and $\tilde Q^2=0$. Conversely every non-zero vector with $B^2=0$ lies in $\mathcal Z_{\mathrm p}$.

*Proof.* On $Q_t=0$ the equation $N=0$ is $B^2=0$. Since $\tilde Q\neq0$, its vector part is non-zero. The square of a pure vector is $\vec Q^2=-B^2e_t$, so $\tilde Q^2=0$. The converse is immediate. ∎

**Annihilators on the pure family.** If $\vec Q=c(\vec e_x+i\vec e_y)$ with $c\neq0$, in the frame of the annihilator computation,

$$
\mathrm{Ann}_r(\tilde Q)=\mathbb{C}\tilde Q\oplus\mathbb{C}(e_t+i\vec e_z),\qquad
\mathrm{Ann}_l(\tilde Q)=\mathbb{C}\tilde Q\oplus\mathbb{C}(e_t-i\vec e_z),
$$

and $\mathrm{Ann}(\tilde Q)=\mathbb{C}\tilde Q$. The element lies in its own annihilator on both sides because $\tilde Q^2=0$.

**Real parametrisation.** Write $\vec Q=\vec\rho+i\vec\rho'$ with $\vec\rho,\vec\rho'\in\mathbb{R}^3$. The equation $B^2=0$ is

$$
|\vec\rho'|^2-|\vec\rho|^2=0,\qquad 2\vec\rho\cdot\vec\rho'=0 .
$$

Equivalently, every point of the pure family is

$$
\tilde Q=r(\vec u+i\vec u_\perp),
$$

with $r>0$, $\vec u$ a real unit vector and $\vec u_\perp$ a real unit vector perpendicular to $\vec u$. Thus the pure family has real dimension $4$ and complex dimension $2$.

**Complex parametrisation.** Every isotropic vector is obtained, up to a non-zero scalar, from $(s,t)\in\mathbb{C}^2$ by

$$
V_x=s^2-t^2,\qquad V_y=i(s^2+t^2),\qquad V_z=2st,
$$

because $(s^2-t^2)^2+i^2(s^2+t^2)^2+(2st)^2=0$. The projective zero set is the conic $V_x^2+V_y^2+V_z^2=0$.

## The Non-Pure Family

**Definition.** The **non-pure family** is

$$
\mathcal Z_{\mathrm{np}}=\{\tilde Q:N(\tilde Q)=0,\ Q_t\neq0\}.
$$

**Theorem.** For $\tilde Q\in\mathcal Z_{\mathrm{np}}$,

$$
B^2=-Q_t^2\neq0,\qquad
\tilde Q^2=2Q_t\tilde Q,\qquad
\tilde Q=Q_t(e_t+\vec w),
$$

where $\vec w=\vec Q/Q_t$ is a pure vector with $\vec w^2=e_t$. Conversely every element of the form $Q_t(e_t+\vec w)$ with $Q_t\neq0$ and $\vec w^2=e_t$ lies in $\mathcal Z_{\mathrm{np}}$.

*Proof.* On $N=0$ and $Q_t\neq0$, $B^2=-Q_t^2\neq0$. The square formula

$$
\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q
$$

becomes $\tilde Q^2=(Q_t^2+Q_t^2)e_t+2Q_t\vec Q=2Q_t(Q_te_t+\vec Q)=2Q_t\tilde Q$. For the normal form, set $\vec w=\vec Q/Q_t$; then

$$
\vec w^2=\frac{\vec Q^2}{Q_t^2}=\frac{-B^2}{Q_t^2}e_t=e_t .
$$

The converse follows by computing $B^2=-Q_t^2\vec w^2=-Q_t^2$. ∎

**Annihilators on the non-pure family.** In the frame with $\vec Q_1=B_1\vec e_x$ and a chosen sign of $B_1$,

$$
\mathrm{Ann}_r(\tilde Q_1)=\mathbb{C}\tilde Q_1^{\natural}\oplus
\mathbb{C}\Bigl(\vec e_y-\frac{B_1}{Q_{1t}}\vec e_z\Bigr),\qquad
\mathrm{Ann}_l(\tilde Q_1)=\mathbb{C}\tilde Q_1^{\natural}\oplus
\mathbb{C}\Bigl(\vec e_y+\frac{B_1}{Q_{1t}}\vec e_z\Bigr),
$$

and $\mathrm{Ann}(\tilde Q_1)=\mathbb{C}\tilde Q_1^{\natural}$. The element does not annihilate itself: $\tilde Q_1^2=2Q_{1t}\tilde Q_1\neq0$, because $Q_{1t}\neq0$. Its two annihilators are distinct planes meeting in the line of the conjugate.

## The Cone

**Theorem (dimension and smoothness).** The Non-Regular set $\mathcal N$ is the complex cone

$$
\mathcal N=\{\tilde Q\in\mathbb{B}:Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}
$$

of complex dimension $3$ and real dimension $6$, smooth away from the origin. The pure family is its closed subcone $\{Q_t=0\}$ of complex dimension $2$ and real dimension $4$; the non-pure family is its complement in $\mathcal N$, open in $\mathcal N$ and of real dimension $6$.

*Proof.* The equation is one homogeneous quadratic equation in four complex coordinates, with gradient $2(Q_t,Q_x,Q_y,Q_z)$ vanishing only at the origin. The complex dimension is $4-1=3$ and the real dimension is $2\cdot4-2=6$. Setting $Q_t=0$ leaves the same equation in three vector coordinates, giving dimensions $2$ and $4$. Removing the closed subset $Q_t=0$ leaves an open subset of the cone of full dimension. ∎

**Stability.** For every $\lambda\in\mathbb{C}$,

$$
N(\lambda\tilde Q)=\lambda^2N(\tilde Q),
$$

so $\mathcal N$ is stable under multiplication by complex scalars. It is also stable under products: if $N(\tilde Q_1)=0$ or $N(\tilde Q_2)=0$, then $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)=0$.

**Theorem (products with a zero divisor).** Let $\tilde Q_1$ be a zero divisor. For every $\tilde Q_2\in\mathbb{B}$, each of the products $\tilde Q_1\tilde Q_2$ and $\tilde Q_2\tilde Q_1$ is either zero or a zero divisor. In particular no product with a zero divisor is invertible.

*Proof.* Choose $\tilde Q_3\neq0$ with $\tilde Q_3\tilde Q_1=0$. Then

$$
\tilde Q_3(\tilde Q_1\tilde Q_2)=(\tilde Q_3\tilde Q_1)\tilde Q_2=0,
$$

so $\tilde Q_1\tilde Q_2$ is annihilated on the left by the non-zero $\tilde Q_3$; if it is non-zero it is a zero divisor, and otherwise it is zero. The same argument on the other side, with a non-zero element in the right annihilator, treats $\tilde Q_2\tilde Q_1$. ∎

## The Six Remarkable Subspaces

The Non-Regular condition $N=0$ is read on each of the six remarkable subspaces, in the order of the three complementary pairs: the Hermitian pair $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$, the centre--vector pair $\mathbb{B}_{C},\mathbb{B}_{V}$ and the quaternion pair $\mathbb{B}_{H},\mathbb{B}_{iH}$. On the Hermitian and anti-Hermitian subspaces the zero set is a real null cone; on the centre it is the origin; on the vector subspace it is the isotropic cone; on the quaternion and anti-quaternion subspaces it is the origin alone.

### The Hermitian Subspace

An element of $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'\in\mathbb{R}^3 .
$$

Since $B^2=-|\vec q'|^2$, its scalar is

$$
N(\tilde Q)=q_t^2-|\vec q'|^2 .
$$

A non-zero Hermitian element is Non-Regular exactly when

$$
q_t^2=|\vec q'|^2,\qquad(q_t,\vec q')\neq(0,0).
$$

This is the real null cone of the Hermitian subspace; it has real dimension three and is smooth away from the origin. If $q_t=0$ the equation forces $\vec q'=0$, so the pure family meets the Hermitian subspace only at the origin; every non-zero Non-Regular Hermitian element is non-pure. On this cone the two annihilators are the distinct planes of the non-pure family, and the two-sided annihilator is the line $\mathbb{C}\tilde Q^{\natural}$. The origin is Non-Regular and is not a zero divisor.

### The Anti-Hermitian Subspace

An element of $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=iq'_te_t+\vec q,\qquad q'_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3 .
$$

Since $B^2=|\vec q|^2$, its scalar is

$$
N(\tilde Q)=|\vec q|^2-q'_t{}^2 .
$$

A non-zero anti-Hermitian element is Non-Regular exactly when

$$
|\vec q|^2=q'_t{}^2,\qquad(q'_t,\vec q)\neq(0,0).
$$

This is the real null cone of the anti-Hermitian subspace; it again has real dimension three and is smooth away from the origin. If $q'_t=0$ the equation forces $\vec q=0$, so again the pure family meets the anti-Hermitian subspace only at the origin. Every non-zero Non-Regular anti-Hermitian element is non-pure, and its common annihilator line is $\mathbb{C}\tilde Q^{\natural}$. The origin is Non-Regular and is not a zero divisor.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes, so

$$
N(\tilde Q)=Q_t^2 .
$$

Hence $N(\tilde Q)=0$ if and only if $Q_t=0$, that is, if and only if $\tilde Q=0$. The origin is the only Non-Regular element of the centre. It is non-invertible, its annihilators are all of $\mathbb{B}$, and it is not a zero divisor; every nonzero scalar is Regular and invertible, with inverse $Q_t^{-1}e_t$. Thus the centre contains no nonzero zero divisor.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_k\in\mathbb{C},
$$

with $Q_t=0$. On it

$$
N(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=B^2(\tilde Q).
$$

Hence $N=0$ exactly when $Q_x^2+Q_y^2+Q_z^2=0$, that is, exactly when $\vec Q$ lies on the isotropic cone of the standard bilinear form on $\mathbb{C}^{3}$:

$$
\mathbb{B}_V\cap\mathcal N
=\{\tilde Q\in\mathbb{B}_V:Q_x^2+Q_y^2+Q_z^2=0\}
=\{\tilde Q\in\mathbb{B}_V:\tilde Q^2=0\}.
$$

It consists of the origin and the nonzero isotropic vectors. The cone has complex dimension two and real dimension four, and is smooth away from the origin. Every nonzero point has $Q_t=0$ and $N=0$, so it lies in the pure family, with $\tilde Q^2=0$ and $\tilde Q^{\natural}=-\tilde Q$; its annihilators are the two distinct planes of *The Pure Family*, and its two-sided annihilator is the line $\mathbb{C}\tilde Q$. The origin is Non-Regular and is not a zero divisor.

### The Quaternion Subspace

An element of the quaternion subspace is an ordinary real quaternion

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\qquad q_t,q_x,q_y,q_z\in\mathbb{R}.
$$

Its scalar is

$$
N(\tilde Q)=q_t^2+q_x^2+q_y^2+q_z^2,
$$

a sum of squares of real numbers. Hence $N(\tilde Q)=0$ if and only if $\tilde Q=0$. The origin is the only Non-Regular element of $\mathbb{B}_H$; it is non-invertible, its annihilators are all of $\mathbb{B}$, and it is not a zero divisor. Every nonzero quaternion is Regular and invertible, so the quaternion subspace is a division algebra and contains no nonzero zero divisor.

### The Anti-Quaternion Subspace

An element of the anti-quaternion subspace is

$$
\tilde Q=i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z),\qquad q_t',q_x',q_y',q_z'\in\mathbb{R}.
$$

All four coordinates are purely imaginary, so

$$
N(\tilde Q)=-\bigl(q_t'^2+q_x'^2+q_y'^2+q_z'^2\bigr),
$$

minus a sum of squares of real numbers. Hence $N(\tilde Q)=0$ if and only if $\tilde Q=0$. Again the origin is the only Non-Regular element; it is non-invertible, its annihilators are all of $\mathbb{B}$, and it is not a zero divisor. Every nonzero anti-quaternion is Regular and invertible, so the anti-quaternion subspace contains no nonzero zero divisor.

Thus the Non-Regular set meets the Hermitian and anti-Hermitian subspaces in their real null cones, the vector subspace in its isotropic cone, and the centre, quaternion subspace and anti-quaternion subspace only at the origin. Every nonzero Non-Regular element is a zero divisor: the pure family is contained in the vector subspace, and the non-pure family lies in its complement.

## Matrix Readings

In the Pauli $2\times2$ representation the determinant is

$$
\det\mathsf M_2(\tilde Q)=N(\tilde Q).
$$

Hence $N=0$ is the singular locus. At a non-zero Non-Regular element the matrix is non-zero and has rank one:

- on the pure family, $\mathsf M_2(\tilde Q)^2=0$ and the matrix has rank one;
- on the non-pure family, $\mathsf M_2(\tilde Q)^2=2Q_t\mathsf M_2(\tilde Q)$ and the matrix has rank one.

In the $4\times4$ left and right regular representations,

$$
L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q),\qquad
R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2,
$$

the determinants are $N(\tilde Q)^2$, so both are singular exactly when $N=0$. Off the origin each has rank two and kernel of complex dimension two, in agreement with the dimensions of the annihilators. In the axis-free $4\times4$ representation the matrix is singular exactly when $N=0$, by faithfulness of the representation and the determinant identity.

## Summary

An element is Non-Regular exactly when

$$
N(\tilde Q)=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2=0 .
$$

The origin is Non-Regular and non-invertible, and is not a zero divisor. Every non-zero Non-Regular element is a zero divisor, has annihilators of complex dimension $2$, has two-sided annihilator of complex dimension $1$, and is non-invertible. Hence the Non-Regular elements are exactly the non-invertible elements: the origin together with the zero divisors. The zero-divisor set splits into two families:

- the **pure family** $Q_t=0$, $B^2=0$, $\vec Q\neq0$, with $\tilde Q^2=0$, annihilator intersection $\mathbb{C}\tilde Q$, complex dimension $2$;
- the **non-pure family** $Q_t\neq0$, $B^2=-Q_t^2$, with $\tilde Q^2=2Q_t\tilde Q$, normal form $Q_t(e_t+\vec w)$ with $\vec w^2=e_t$, annihilator intersection $\mathbb{C}\tilde Q^{\natural}$, complex dimension $3$ in the cone and open there.

The full zero cone has complex dimension $3$ and real dimension $6$, is smooth away from the origin, and is stable under products and non-zero scalar multiples. On the six remarkable subspaces the Non-Regular condition is $q_t^2=|\vec q'|^2$ on $\mathbb{B}_{\Psi}$, $|\vec q|^2=q'_t{}^2$ on $\mathbb{B}_{\Phi}$, $Q_t=0$ on $\mathbb{B}_C$, $Q_x^2+Q_y^2+Q_z^2=0$ on $\mathbb{B}_V$, and the origin alone on $\mathbb{B}_H$ and $\mathbb{B}_{iH}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | the quaternion conjugate |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=Q_t^2+B^2$ | the scalar, the quaternionic norm |
| $N=0$ | the Non-Regular condition |
| $\mathcal N=\{N=0\}$ | the zero cone |
| $\mathcal Z=\mathcal N\setminus\{0\}$ | the zero-divisor set |
| $\mathbb{B}\setminus\mathbb{B}^{\times}=\mathcal N=\{0\}\uplus\mathcal Z$ | the non-invertible elements |
| $\mathcal Z_{\mathrm p}$, $\mathcal Z_{\mathrm{np}}$ | the pure and non-pure families |
| $\tilde Q=Q_t(e_t+\vec w)$, $\vec w^2=e_t$ | the normal form on the non-pure family |

## Further Reading

- [The Scalar $N$ and the Annihilators in the Biquaternion Algebra](the-scalar-n-and-the-annihilators-in-the-biquaternion-algebra.html), for $N$, its identity and the annihilator bases.
- [Regular Elements in the Biquaternion Algebra](regular-elements-in-the-biquaternion-algebra.html), for the complementary case $N\neq0$ and the invertibles.
- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for $B$ and $B^2$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms on which the zero cone becomes two real null cones.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the real and imaginary quaternion subspaces.
