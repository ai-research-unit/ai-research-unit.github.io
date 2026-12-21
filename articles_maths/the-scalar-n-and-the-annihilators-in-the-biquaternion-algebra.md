# __The Scalar $N$ and the Annihilators in the Biquaternion Algebra__

## Introduction

Two objects control invertibility in the biquaternion algebra: the scalar $N$ and the annihilators of an element. The scalar is

$$
N=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2,
\qquad B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

It is the value of $\tilde Q\tilde Q^{\natural}$ and it is multiplicative. The annihilators are the elements killed by left or right multiplication by $\tilde Q$. This article defines both, proves the identity $\tilde Q\tilde Q^{\natural}=Ne_t$ and the product law for $N$, computes the two annihilators in every case, gives an explicit basis of each, identifies the two-sided annihilator, and reads $N$ and the annihilators on the six remarkable subspaces.

The uses of $N$ are separated into two companion articles: *Regular Elements in the Biquaternion Algebra* treats the case $N\neq0$ and the invertibles, and *Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors* treats the cone $N=0$ and the zero divisors. The algebra and its coordinates are *The Four Conjugations*; the square is *The Squaring Map of the Biquaternion Algebra*; the six remarkable subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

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

**Coordinate and vector forms in the exceptional cases.** In the vector subspace $Q_t=0$, the scalar is $N=B^2$, and $N=0$ is the isotropic cone $Q_x^2+Q_y^2+Q_z^2=0$. In the centre subspace $\vec Q=0$, the scalar is $N=Q_t^2$, which vanishes only at the origin. On the Hermitian and anti-Hermitian subspaces the sign of $B^2$ reverses; the formulas are collected in *$N$ and the Annihilators on the Six Remarkable Subspaces* below.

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

## $N$ and the Annihilators on the Six Remarkable Subspaces

The scalar $N$ and the annihilators are read in the order of the three complementary pairs: the Hermitian pair, the centre--vector pair and the quaternion pair. On the Hermitian and anti-Hermitian subspaces $N$ is an indefinite real quadratic form with a nontrivial null cone. On the centre it is the square of the scalar coordinate; on the quaternion and anti-quaternion subspaces it is definite, positive and negative respectively; on the vector subspace it is the isotropic quadratic form of $\mathbb{C}^{3}$. In every subspace the origin has $\mathrm{Ann}_r(0)=\mathrm{Ann}_l(0)=\mathrm{Ann}(0)=\mathbb{B}$. For a nonzero element the annihilators vanish when $N\neq0$; when $N=0$ they are the two distinct planes of *The Right Annihilator* and *The Left Annihilator*, with two-sided intersection the line $\mathbb{C}\tilde Q^{\natural}$.

### The Hermitian Subspace

An element of the Hermitian subspace $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'=(q_x',q_y',q_z')\in\mathbb{R}^3 .
$$

Its scalar is

$$
N(\tilde Q)=q_t^2-\lVert\vec q'\rVert^2,
$$

the indefinite quadratic form of signature $(1,3)$ on $\mathbb{R}^4$. The zero set in $\mathbb{B}_{\Psi}$ is the real null cone

$$
N(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Psi})
\iff q_t^2=\lVert\vec q'\rVert^2 .
$$

It has real dimension three and is smooth away from the origin. Every nonzero point of the null cone has $q_t\neq0$, since $q_t=0$ forces $\vec q'=0$. Hence no nonzero point of the null cone has $Q_t=0$. The annihilators vanish for every nonzero element with $N\neq0$. A nonzero null Hermitian element is Non-Regular ($N=0$) and Radial ($B^2<0$); a nonzero real scalar is Regular and Non-Radial; the origin is both Non-Regular and Non-Radial; every remaining Hermitian element is Regular and Radial.

For a nonzero null Hermitian element, put $\vec u=\vec q'/q_t$, a real unit vector. Then

$$
\tilde Q=q_t(e_t+i\vec u),\qquad
\tilde Q^{\natural}=q_t(e_t-i\vec u),\qquad
N(\tilde Q)=0 .
$$

Choose a right-handed real orthonormal frame $(\vec u,\vec v,\vec w)$ with $\vec u\times\vec v=\vec w$. With the branch $B_1=iq_t$, so that $\vec Q_1=B_1\vec u$, the annihilators are

$$
\mathrm{Ann}_r(\tilde Q)=\mathbb{C}(e_t-i\vec u)\oplus\mathbb{C}(\vec v-i\vec w),
\qquad
\mathrm{Ann}_l(\tilde Q)=\mathbb{C}(e_t-i\vec u)\oplus\mathbb{C}(\vec v+i\vec w),
$$

and

$$
\mathrm{Ann}(\tilde Q)=\mathbb{C}(e_t-i\vec u)=\mathbb{C}\tilde Q^{\natural}.
$$

The two planes are distinct. Each meets $\mathbb{B}_{\Psi}$ in the real line $\mathbb{R}(e_t-i\vec u)$ and $\mathbb{B}_{\Phi}$ in the imaginary line $i\mathbb{R}(e_t-i\vec u)$.

### The Anti-Hermitian Subspace

An element of the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=iq_t'e_t+\vec q,\qquad q_t'\in\mathbb{R},\quad \vec q=(q_x,q_y,q_z)\in\mathbb{R}^3 .
$$

Its scalar is

$$
N(\tilde Q)=\lVert\vec q\rVert^2-q_t'^2,
$$

the indefinite quadratic form of signature $(3,1)$ on $\mathbb{R}^4$. The zero set in $\mathbb{B}_{\Phi}$ is the real null cone

$$
N(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Phi})
\iff \lVert\vec q\rVert^2=q_t'^2 .
$$

It has real dimension three and is smooth away from the origin. Every nonzero point of the null cone has $q_t'\neq0$, since $q_t'=0$ forces $\vec q=0$. Hence no nonzero point of the null cone has $Q_t=0$. The annihilators vanish for every nonzero element with $N\neq0$. A nonzero null anti-Hermitian element is Non-Regular ($N=0$) and Radial ($B^2>0$); a nonzero imaginary scalar is Regular and Non-Radial; the origin is both Non-Regular and Non-Radial; every remaining anti-Hermitian element is Regular and Radial.

For a nonzero null anti-Hermitian element, put $\vec u=\vec q/q_t'$, a real unit vector. Then

$$
\tilde Q=q_t'(ie_t+\vec u),\qquad
\tilde Q^{\natural}=q_t'(ie_t-\vec u),\qquad
N(\tilde Q)=0 .
$$

Choose a right-handed real orthonormal frame $(\vec u,\vec v,\vec w)$ with $\vec u\times\vec v=\vec w$. With the branch $B_1=q_t'$, so that $\vec Q_1=B_1\vec u$ and $B_1/Q_{1t}=-i$, the annihilators are

$$
\mathrm{Ann}_r(\tilde Q)=\mathbb{C}(ie_t-\vec u)\oplus\mathbb{C}(\vec v+i\vec w),
\qquad
\mathrm{Ann}_l(\tilde Q)=\mathbb{C}(ie_t-\vec u)\oplus\mathbb{C}(\vec v-i\vec w),
$$

and

$$
\mathrm{Ann}(\tilde Q)=\mathbb{C}(ie_t-\vec u)=\mathbb{C}\tilde Q^{\natural}.
$$

The two planes are distinct. Each meets $\mathbb{B}_{\Phi}$ in the real line $\mathbb{R}(ie_t-\vec u)$ and $\mathbb{B}_{\Psi}$ in the imaginary line $i\mathbb{R}(ie_t-\vec u)$.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes, so

$$
N(\tilde Q)=Q_t^2 .
$$

Hence $N=0$ on $\mathbb{B}_C$ exactly at the origin. Every nonzero scalar is invertible, with inverse $Q_t^{-1}e_t$, and

$$
\mathrm{Ann}_r(\tilde Q)=\mathrm{Ann}_l(\tilde Q)=\mathrm{Ann}(\tilde Q)=0
\qquad(\tilde Q\in\mathbb{B}_C,\ \tilde Q\neq0).
$$

At the origin the annihilators are all of $\mathbb{B}$. Every nonzero scalar is Regular and Non-Radial ($B^2=0$), and the origin is both Non-Regular and Non-Radial.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_k\in\mathbb{C},
$$

with $Q_t=0$. Its scalar is

$$
N(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=B^2(\tilde Q),
$$

the isotropic quadratic form of the standard bilinear form on $\mathbb{C}^{3}$. Hence $N=0$ exactly on the isotropic cone

$$
\mathbb{B}_V\cap\mathcal{N}
=\{\vec Q\in\mathbb{B}_V:Q_x^2+Q_y^2+Q_z^2=0\},
$$

the union of the origin and the nonzero isotropic vectors. The cone has complex dimension two and real dimension four, and is smooth away from the origin. The annihilators vanish for every nonzero element off the cone. Since $N=B^2$ on $\mathbb{B}_V$, a nonzero element off the cone is Regular and Radial, while a nonzero element on the cone is Non-Regular and Non-Radial; the origin is both Non-Regular and Non-Radial.

Let $\tilde Q\neq0$ lie on the cone. Then $Q_t=0$, $\tilde Q^2=-B^2e_t=0$ and $\tilde Q^{\natural}=-\tilde Q$. In a complex frame with $\vec Q=c(\vec e_x+i\vec e_y)$ and $c\neq0$,

$$
\mathrm{Ann}_r(\tilde Q)=\mathbb{C}\tilde Q\oplus\mathbb{C}(e_t+i\vec e_z),
\qquad
\mathrm{Ann}_l(\tilde Q)=\mathbb{C}\tilde Q\oplus\mathbb{C}(e_t-i\vec e_z),
$$

and

$$
\mathrm{Ann}(\tilde Q)=\mathbb{C}\tilde Q .
$$

Each of the two planes meets $\mathbb{B}_V$ in the complex line $\mathbb{C}\tilde Q$.

### The Quaternion Subspace

An element of the quaternion subspace is an ordinary real quaternion

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,
\qquad q_t,q_x,q_y,q_z\in\mathbb{R}.
$$

Its scalar is

$$
N(\tilde Q)=q_t^2+q_x^2+q_y^2+q_z^2,
$$

the positive-definite quadratic form on $\mathbb{R}^4$. Hence $N=0$ exactly at the origin. Every nonzero quaternion is invertible, with inverse $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$, and

$$
\mathrm{Ann}_r(\tilde Q)=\mathrm{Ann}_l(\tilde Q)=\mathrm{Ann}(\tilde Q)=0
\qquad(\tilde Q\in\mathbb{B}_H,\ \tilde Q\neq0).
$$

The quaternion subspace has no nonzero zero divisor. Every nonzero quaternion is Regular; it is Radial off the real scalar line ($B^2>0$) and Non-Radial on it, while the origin is Non-Regular and Non-Radial.

### The Anti-Quaternion Subspace

An element of the anti-quaternion subspace is

$$
\tilde Q=i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z),
\qquad q_t',q_x',q_y',q_z'\in\mathbb{R}.
$$

All four coordinates are purely imaginary, so

$$
N(\tilde Q)=-\bigl(q_t'^2+q_x'^2+q_y'^2+q_z'^2\bigr),
$$

the negative-definite quadratic form on $\mathbb{R}^4$. Hence $N=0$ exactly at the origin. Every nonzero anti-quaternion is invertible and has zero annihilators:

$$
\mathrm{Ann}_r(\tilde Q)=\mathrm{Ann}_l(\tilde Q)=\mathrm{Ann}(\tilde Q)=0
\qquad(\tilde Q\in\mathbb{B}_{iH},\ \tilde Q\neq0).
$$

The anti-quaternion subspace has no nonzero zero divisor. Every nonzero anti-quaternion is Regular; it is Radial off the imaginary scalar line ($B^2<0$) and Non-Radial on it, while the origin is Non-Regular and Non-Radial.

## Summary

- $N(\tilde Q)=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2$, with $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=N e_t$ and $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$.
- $\mathrm{Ann}_r(\tilde Q_1)=\{\tilde Q_2:\tilde Q_1\tilde Q_2=0\}$ and $\mathrm{Ann}_l(\tilde Q_1)=\{\tilde Q_2:\tilde Q_2\tilde Q_1=0\}$ are complex subspaces of equal dimension, related by $\mathrm{Ann}_l(\tilde Q_1)=\natural(\mathrm{Ann}_r(\tilde Q_1^{\natural}))$.
- For $\tilde Q_1\neq0$ the common dimension is $0$ when $N_1\neq0$ and $2$ when $N_1=0$; it is never $1$ or $3$.
- When $N_1=0$ the two annihilators are distinct planes and their intersection is the line $\mathbb{C}\tilde Q_1^{\natural}$; the explicit bases are those displayed above.
- The set $\{N=0\}$ is a complex cone of complex dimension $3$, smooth away from the origin.
- On the six remarkable subspaces, $N$ is positive definite on $\mathbb{B}_H$, negative definite on $\mathbb{B}_{iH}$, $Q_t^2$ on $\mathbb{B}_C$, indefinite of signatures $(1,3)$ and $(3,1)$ on $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, and isotropic on $\mathbb{B}_V$; the annihilators vanish on the Regular set ($N\neq0$), are the two planes of the displayed bases on the nonzero Non-Regular elements ($N=0$), and are all of $\mathbb{B}$ at the origin.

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
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi},\mathbb{B}_C,\mathbb{B}_V,\mathbb{B}_H,\mathbb{B}_{iH}$ | the six remarkable subspaces |

## Further Reading

- [Regular Elements in the Biquaternion Algebra](regular-elements-in-the-biquaternion-algebra.html), for the case $N\neq0$ and the invertibles.
- [Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html), for the cone $N=0$ and the zero divisors.
- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for $B$ and $B^2$.
- [The Four Conjugations](the-four-conjugations.html), for the notation and the conjugations.
- [The Squaring Map and Its Fibres in the Biquaternion Algebra](the-squaring-map-and-its-fibres-in-the-biquaternion-algebra.html), for the square and the special square equations.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms on which $N$ has signatures $(1,3)$ and $(3,1)$.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar line and the vector subspace.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the definite forms on the real and imaginary quaternion subspaces.
