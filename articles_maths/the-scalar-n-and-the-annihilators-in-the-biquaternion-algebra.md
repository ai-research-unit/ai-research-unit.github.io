# __The Scalar $N$ and the Annihilators in the Biquaternion Algebra__

## Introduction

Two objects control invertibility in the biquaternion algebra: the scalar $N$ and the annihilators of an element. The scalar is

$$
N=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2,
\qquad B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

It is the value of $\tilde Q\tilde Q^{\natural}$ and it is multiplicative. The annihilators are the elements killed by left or right multiplication by $\tilde Q$. This article defines both, proves the identity $\tilde Q\tilde Q^{\natural}=Ne_t$ and the product law for $N$, computes the two annihilators in every case, gives an explicit basis of each, and identifies the two-sided annihilator.

The uses of $N$ are separated into two companion articles: *N-Regular Elements in the Biquaternion Algebra* treats the case $N\neq0$ and the invertibles, and *N-Degenerate Elements in the Biquaternion Algebra* treats the cone $N=0$ and the zero divisors. The algebra and its coordinates are *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra*; the square is *The Square of an Element in the Biquaternion Algebra*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ the unit, $\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and its quaternion conjugate is $\tilde Q^{\natural}=Q_t-\vec Q$. The product is the plain product of the algebra, with unit $e_t$. The dot and cross products of vector coefficients are the usual complex bilinear ones.

## The Scalar $N$

**Definition.** The **scalar $N$** of $\tilde Q$ is

$$
N(\tilde Q)=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2
=\langle\tilde Q\rangle_{\natural},
$$

the last expression being the quaternionic norm of the corpus.

**Theorem (the conjugate identity).** For every $\tilde Q\in\mathbb{B}$,

$$
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N(\tilde Q)e_t .
$$

*Proof.* Since $\vec Q^2=-B^2e_t$ and the vector part is orthogonal to itself in the quaternion conjugation,

$$
\tilde Q\tilde Q^{\natural}=(Q_te_t+\vec Q)(Q_te_t-\vec Q)
=Q_t^2e_t-\vec Q^2=Q_t^2e_t+B^2e_t=N(\tilde Q)e_t .
$$

The product $\tilde Q^{\natural}\tilde Q$ gives the same scalar. ∎

**Theorem (multiplicativity).** For all $\tilde Q_1,\tilde Q_2\in\mathbb{B}$,

$$
N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2).
$$

*Proof.* The quaternion conjugation reverses products, so $(\tilde Q_1\tilde Q_2)^{\natural}=\tilde Q_2^{\natural}\tilde Q_1^{\natural}$. Using the conjugate identity twice,

$$
N(\tilde Q_1\tilde Q_2)e_t
=\tilde Q_1\tilde Q_2(\tilde Q_1\tilde Q_2)^{\natural}
=\tilde Q_1\tilde Q_2\tilde Q_2^{\natural}\tilde Q_1^{\natural}
=\tilde Q_1\,N(\tilde Q_2)e_t\,\tilde Q_1^{\natural}
=N(\tilde Q_1)N(\tilde Q_2)e_t .
$$

The scalar part of the last identity gives the law. ∎

**Corollary (stability of the two sets).** The sets $\{N\neq0\}$ and $\{N=0\}$ are stable under multiplication. Moreover $N(\tilde Q^{\natural})=N(\tilde Q)$ and $N(\lambda\tilde Q)=\lambda^2N(\tilde Q)$ for $\lambda\in\mathbb{C}$.

**The zero set.** The equation $N=0$ is

$$
Q_t^2+Q_x^2+Q_y^2+Q_z^2=0,
$$

a single homogeneous quadratic equation in the four complex coordinates. Its gradient $2(Q_t,Q_x,Q_y,Q_z)$ vanishes only at the origin, so the zero set is a complex cone of complex dimension $3$ and real dimension $6$, smooth away from the origin. It is denoted $\mathcal{N}$.

**Coordinate and vector forms in the exceptional cases.** In the vector subspace $Q_t=0$, the scalar is $N=B^2$, and $N=0$ is the isotropic cone $Q_x^2+Q_y^2+Q_z^2=0$. In the centre subspace $\vec Q=0$, the scalar is $N=Q_t^2$, which vanishes only at the origin. On the Hermitian and anti-Hermitian subspaces the sign of $B^2$ reverses; the formulas are collected in the companion articles.

## The Two Annihilators

**Definition.** The **right annihilator** and the **left annihilator** of $\tilde Q_1$ are

$$
\mathrm{Ann}_r(\tilde Q_1)=\{\tilde Q_2\in\mathbb{B}:\tilde Q_1\tilde Q_2=0\},\qquad
\mathrm{Ann}_l(\tilde Q_1)=\{\tilde Q_2\in\mathbb{B}:\tilde Q_2\tilde Q_1=0\}.
$$

The right annihilator is the kernel of left multiplication by $\tilde Q_1$; the left annihilator is the kernel of right multiplication. Both are complex subspaces of $\mathbb{B}$.

Write $\tilde Q_1=Q_{1t}e_t+\vec Q_1$ and $\tilde Q_2=Q_{2t}e_t+\vec Q_2$, and set

$$
(\vec Q_1,\vec Q_2)=Q_{1x}Q_{2x}+Q_{1y}Q_{2y}+Q_{1z}Q_{2z},\qquad
B_1^2=(\vec Q_1,\vec Q_1),\qquad
N_1=Q_{1t}^2+B_1^2 .
$$

The scalar--vector form of the product gives

$$
\tilde Q_1\tilde Q_2
=\bigl(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)\bigr)e_t
+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2,
$$

$$
\tilde Q_2\tilde Q_1
=\bigl(Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2)\bigr)e_t
+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1-\vec Q_1\times\vec Q_2 .
$$

The two products have the same scalar part and differ only in the sign of the cross term.

## The Right Annihilator

The equation $\tilde Q_1\tilde Q_2=0$ is the pair

$$
Q_{1t}Q_{2t}=(\vec Q_1,\vec Q_2),\qquad
Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2=0 .
$$

**The case $N_1\neq0$.** Suppose first that $Q_{1t}\neq0$. Then $Q_{2t}=(\vec Q_1,\vec Q_2)/Q_{1t}$, and the vector equation becomes

$$
Q_{1t}^2\vec Q_2+(\vec Q_1,\vec Q_2)\vec Q_1+Q_{1t}\,\vec Q_1\times\vec Q_2=0 .
$$

Taking the dot product with $\vec Q_1$ kills the cross term and gives

$$
N_1(\vec Q_1,\vec Q_2)=0 .
$$

If $N_1\neq0$, then $(\vec Q_1,\vec Q_2)=0$, hence $Q_{2t}=0$, and the reduced equation is $Q_{1t}\vec Q_2+\vec Q_1\times\vec Q_2=0$. Crossing with $\vec Q_1$ and using

$$
\vec Q_1\times(\vec Q_1\times\vec Q_2)
=\vec Q_1(\vec Q_1,\vec Q_2)-B_1^2\vec Q_2=-B_1^2\vec Q_2
$$

gives $-N_1\vec Q_2=0$, hence $\vec Q_2=0$. Thus $\mathrm{Ann}_r(\tilde Q_1)=0$.

**The case $N_1=0$, $Q_{1t}\neq0$.** Then $B_1^2=-Q_{1t}^2\neq0$. Fix a sign of the square root $B_1$ of $B_1^2$ and a complex change of the basis $\vec e_x,\vec e_y,\vec e_z$ preserving the dot and cross products and carrying $\vec Q_1$ to $B_1\vec e_x$. Such a change preserves the product. Write $\vec Q_2=x\vec e_x+y\vec e_y+z\vec e_z$. The system becomes

$$
Q_{1t}Q_{2t}=B_1x,\qquad Q_{1t}x+B_1Q_{2t}=0,\qquad
Q_{1t}y-B_1z=0,\qquad Q_{1t}z+B_1y=0 .
$$

Under $Q_{1t}^2+B_1^2=0$ each second equation is a consequence of the first. Hence

$$
Q_{2t}=\frac{B_1}{Q_{1t}}x,\qquad y=\frac{B_1}{Q_{1t}}z,
$$

with $x$ and $z$ free, and in this frame

$$
\mathrm{Ann}_r(\tilde Q_1)
=\mathbb{C}\,\tilde Q_1^{\natural}\oplus
\mathbb{C}\Bigl(\vec e_y-\frac{B_1}{Q_{1t}}\vec e_z\Bigr).
$$

**The case $N_1=0$, $Q_{1t}=0$.** Then $\tilde Q_1\neq0$ forces $\vec Q_1\neq0$. The system is

$$
(\vec Q_1,\vec Q_2)=0,\qquad Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2=0 .
$$

Crossing the second equation with $\vec Q_1$ gives $-B_1^2\vec Q_2=0$. Since $N_1=B_1^2=0$, the vector part is isotropic. Choose a frame with $\vec Q_1=c(\vec e_x+i\vec e_y)$, $c\neq0$. Writing $\vec Q_2=x\vec e_x+y\vec e_y+z\vec e_z$, the system reduces to

$$
x=-iy,\qquad z=iQ_{2t},
$$

so $Q_{2t}$ and $y$ are free and

$$
\mathrm{Ann}_r(\tilde Q_1)
=\mathbb{C}\,\tilde Q_1\oplus\mathbb{C}(e_t+i\vec e_z).
$$

The element itself belongs to its right annihilator because $\tilde Q_1^2=-B_1^2e_t=0$.

**The zero element.** $\mathrm{Ann}_r(0)=\mathbb{B}$.

**Theorem (the right-annihilator dimensions).** For $\tilde Q_1\neq0$,

$$
\dim_{\mathbb{C}}\mathrm{Ann}_r(\tilde Q_1)=
\begin{cases}
0, & N_1\neq0,\\
2, & N_1=0.
\end{cases}
$$

*Proof.* The case $N_1\neq0$ is the computation above. For $Q_{1t}\neq0$ and $N_1=0$ the explicit basis has two independent generators: $\tilde Q_1^{\natural}$ has scalar part $Q_{1t}\neq0$ while the second generator has zero scalar part. For $Q_{1t}=0$ the two generators $\tilde Q_1$ and $e_t+i\vec e_z$ are independent because $\tilde Q_1$ has zero scalar part and $e_t+i\vec e_z$ has scalar part $1$. ∎

## The Left Annihilator

The quaternion conjugation relates the two annihilators. For every $\tilde Q_2$,

$$
\tilde Q_2\tilde Q_1=0
\iff(\tilde Q_2\tilde Q_1)^{\natural}=0
\iff\tilde Q_1^{\natural}\tilde Q_2^{\natural}=0,
$$

because ${}^{\natural}$ reverses the product and is an involution. Hence

$$
\mathrm{Ann}_l(\tilde Q_1)
=\natural\bigl(\mathrm{Ann}_r(\tilde Q_1^{\natural})\bigr),
$$

and the two annihilators always have the same dimension. In the frames of the preceding section the same computation with the sign of the cross term reversed gives

$$
\mathrm{Ann}_l(\tilde Q_1)
=\mathbb{C}\,\tilde Q_1^{\natural}\oplus
\mathbb{C}\Bigl(\vec e_y+\frac{B_1}{Q_{1t}}\vec e_z\Bigr)
\quad(Q_{1t}\neq0,\ N_1=0),
$$

$$
\mathrm{Ann}_l(\tilde Q_1)
=\mathbb{C}\,\tilde Q_1\oplus\mathbb{C}(e_t-i\vec e_z)
\quad(Q_{1t}=0,\ B_1^2=0),
$$

while $\mathrm{Ann}_l(\tilde Q_1)=0$ when $N_1\neq0$, and $\mathrm{Ann}_l(0)=\mathbb{B}$.

In the case $Q_{1t}\neq0$, $N_1=0$ the two annihilators are the planes spanned by the common vector $\tilde Q_1^{\natural}$ and by $\vec e_y\mp(B_1/Q_{1t})\vec e_z$. The two second generators differ in the sign of the coefficient of $\vec e_z$ and are not proportional, since $B_1\neq0$, so the planes are distinct. In the case $Q_{1t}=0$, $B_1^2=0$ the two planes are spanned by $\tilde Q_1$ and by $e_t\pm i\vec e_z$, again distinct.

## The Two-Sided Annihilator

**Definition.** The **two-sided annihilator** is

$$
\mathrm{Ann}(\tilde Q_1)
=\mathrm{Ann}_l(\tilde Q_1)\cap\mathrm{Ann}_r(\tilde Q_1)
=\{\tilde Q_2:\tilde Q_1\tilde Q_2=\tilde Q_2\tilde Q_1=0\}.
$$

**Theorem.** For $\tilde Q_1\neq0$,

$$
\dim\mathrm{Ann}(\tilde Q_1)=
\begin{cases}
0, & N_1\neq0,\\
1, & N_1=0,
\end{cases}
$$

and in the second case $\mathrm{Ann}(\tilde Q_1)=\mathbb{C}\,\tilde Q_1^{\natural}$.

*Proof.* If $N_1\neq0$ both annihilators vanish. If $N_1=0$ and $Q_{1t}\neq0$, the two distinct planes have the common line $\mathbb{C}\tilde Q_1^{\natural}$. If $Q_{1t}=0$ and $B_1^2=0$, the two distinct planes have the common line $\mathbb{C}\tilde Q_1$, and $\tilde Q_1^{\natural}=-\tilde Q_1$. ∎

Thus there are only two possible sizes for the pair of annihilators: both vanish, or both are planes meeting in the line $\mathbb{C}\tilde Q_1^{\natural}$.

## Summary

- $N(\tilde Q)=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2$, with $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N e_t$ and $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$.
- $\mathrm{Ann}_r(\tilde Q_1)=\{\tilde Q_2:\tilde Q_1\tilde Q_2=0\}$ and $\mathrm{Ann}_l(\tilde Q_1)=\{\tilde Q_2:\tilde Q_2\tilde Q_1=0\}$ are complex subspaces of equal dimension, related by $\mathrm{Ann}_l(\tilde Q_1)=\natural(\mathrm{Ann}_r(\tilde Q_1^{\natural}))$.
- For $\tilde Q_1\neq0$ the common dimension is $0$ when $N_1\neq0$ and $2$ when $N_1=0$; it is never $1$ or $3$.
- When $N_1=0$ the two annihilators are distinct planes and their intersection is the line $\mathbb{C}\tilde Q_1^{\natural}$; the explicit bases are those displayed above.
- The set $\{N=0\}$ is a complex cone of complex dimension $3$, smooth away from the origin.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | the quaternion conjugate |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=Q_t^2+B^2$ | the scalar, the quaternionic norm |
| $\mathcal N=\{N=0\}$ | the zero cone |
| $\mathrm{Ann}_r(\tilde Q_1)$ | the set of $\tilde Q_2$ with $\tilde Q_1\tilde Q_2=0$ |
| $\mathrm{Ann}_l(\tilde Q_1)$ | the set of $\tilde Q_2$ with $\tilde Q_2\tilde Q_1=0$ |
| $\mathrm{Ann}(\tilde Q_1)$ | the intersection of the two |

## Further Reading

- [N-Regular Elements in the Biquaternion Algebra](n-regular-elements-in-the-biquaternion-algebra.html), for the case $N\neq0$ and the invertibles.
- [N-Degenerate Elements in the Biquaternion Algebra](n-degenerate-elements-in-the-biquaternion-algebra.html), for the cone $N=0$ and the zero divisors.
- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for $B$ and $B^2$.
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the notation and the conjugations.
- [The Square of an Element in the Biquaternion Algebra](the-square-of-an-element-in-the-biquaternion-algebra.html), for the square and the special square equations.
