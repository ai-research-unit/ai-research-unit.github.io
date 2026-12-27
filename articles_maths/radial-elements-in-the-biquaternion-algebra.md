# __Radial Elements in the Biquaternion Algebra__

## Introduction

An element of the biquaternion algebra is **Radial** when its discriminant does not vanish. The discriminant $B$ is the square root of

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

introduced in *The Discriminant $B$ of the Biquaternion Algebra*. The present article studies the Radial case $B\neq0$ using this quantity alone: the vector-part criterion, the complement of the discriminant cone, the parametrisation of the Radial set, the six remarkable subspaces, and the matrix readings.

The complementary case is *Non-Radial Elements in the Biquaternion Algebra*. The algebra and its conventions are *The Plain Bilinear Product*; the subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, unit $e_t$, $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The discriminant is $B^2=Q_x^2+Q_y^2+Q_z^2$, so that $\vec Q^2=-B^2e_t$. The letter $B$ denotes either of the two square roots of $B^2$, and all statements below use only $B\neq0$.

## Definition and Equivalent Conditions

**Definition.** An element $\tilde Q\in\mathbb{B}$ is **Radial** when $B(\tilde Q)\neq0$, equivalently when $B^2(\tilde Q)\neq0$, equivalently when

$$
Q_x^2+Q_y^2+Q_z^2\neq0 .
$$

The last form shows that the condition concerns the vector part only.

**Theorem (the Radial criterion).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

1. $\tilde Q$ is Radial;
2. $B\neq0$;
3. $B^2\neq0$;
4. $Q_x^2+Q_y^2+Q_z^2\neq0$;
5. $\vec Q^2\neq0$.

*Proof.* $(1)\iff(2)$: this is the definition of Radial.

$(2)\iff(3)$: the complex numbers $B$ and $B^2$ vanish together.

$(3)\iff(4)$: this is the definition $B^2=Q_x^2+Q_y^2+Q_z^2$.

$(4)\iff(5)$: the vector form is $\vec Q^2=-B^2e_t$, and $e_t\neq0$. ∎

**Corollary (the vector part).** An element with $B\neq0$ has $\vec Q\neq0$ and $\vec Q^2\neq0$. Conversely a nonzero vector part with $\vec Q^2\neq0$ gives $B\neq0$. Thus the Radial set is the complement in $\mathbb{B}$ of the discriminant cone $\mathcal{S}=\{B=0\}$:

$$
\mathbb{B}\setminus\mathcal{S}=\{\tilde Q\in\mathbb{B}:B\neq0\}.
$$

## Parametrisation of the Radial Set

**Theorem (scalar and direction).** Every Radial element admits a description

$$
\tilde Q=Q_te_t+B\vec\zeta,\qquad
Q_t\in\mathbb{C},\quad B\in\mathbb{C}^\times,\quad
\vec\zeta=\zeta_x\vec e_x+\zeta_y\vec e_y+\zeta_z\vec e_z,
$$

where the direction satisfies

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2=1 .
$$

Conversely every such expression is Radial.

*Proof.* Given $\tilde Q$ with $B\neq0$, define $\vec\zeta=\vec Q/B$. Then $\vec\zeta^2=-e_t$, which is the displayed coordinate equation in the form $\zeta_x^2+\zeta_y^2+\zeta_z^2=1$. Conversely if $\vec\zeta$ satisfies that equation and $B\neq0$, then $B^2(\tilde Q)=B^2(\zeta_x^2+\zeta_y^2+\zeta_z^2)=B^2\neq0$. Once the branch of $B$ is fixed, $Q_t$ and $\vec\zeta$ are unique; changing the branch replaces $\vec\zeta$ by $-\vec\zeta$. ∎

**Corollary (root form).** Equivalently, with $B\neq0$, there is a pure vector $Z$ with $Z^2=e_t$ and a scalar $B\neq0$ such that

$$
\tilde Q=Q_te_t-iBZ .
$$

The pair $(B,Z)$ is determined up to the simultaneous sign change $(B,Z)\mapsto(-B,-Z)$, and $Z=-i\vec Q/B$ is the root of $e_t$ attached to the direction of $\vec Q$.

## The Six Remarkable Subspaces

The Radial condition $B\neq0$ is read on each of the six remarkable subspaces, in the order of the three complementary pairs: the Hermitian pair, the centre--vector pair and the quaternion pair. On the four real forms the condition reduces to non-scalarity; on the centre it is empty; on the vector subspace it is the complement of the N-null cone.

### The Hermitian Subspace

An element of $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'\in\mathbb{R}^3 .
$$

Its discriminant square is $B^2=-\lVert\vec q'\rVert^2$, which is real and non-positive. Hence it is Radial exactly when $\vec q'\neq0$, that is exactly when $\tilde Q$ is not a real scalar. For $\vec q'\neq0$ the discriminant is $B=\pm i\lVert\vec q'\rVert$, the two branches differing in sign. Thus the Radial Hermitian elements are the non-scalar Hermitian elements, and the Radial set meets $\mathbb{B}_{\Psi}$ in $\mathbb{B}_{\Psi}\setminus\mathbb{R}e_t$.

### The Anti-Hermitian Subspace

An element of $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=iq'_te_t+\vec q,\qquad q'_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3 .
$$

Its discriminant square is $B^2=\lVert\vec q\rVert^2$, a real non-negative number, so it is Radial exactly when $\vec q\neq0$, again exactly when $\tilde Q$ is not a scalar element of its real form. For $\vec q\neq0$ the discriminant is $B=\pm\lVert\vec q\rVert$. Thus the Radial anti-Hermitian elements are the non-scalar anti-Hermitian elements, and the Radial set meets $\mathbb{B}_{\Phi}$ in $\mathbb{B}_{\Phi}\setminus i\mathbb{R}e_t$.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes, so $B^2(\tilde Q)=0$ and $B(\tilde Q)=0$ for every $\tilde Q\in\mathbb{B}_C$. The centre contains no Radial element:

$$
\mathbb{B}_C\cap\{\tilde Q\in\mathbb{B}:B\neq0\}=\varnothing .
$$

Every scalar element has vanishing vector part; in the language of the discriminant cone, the whole centre is the scalar part of $\mathcal{S}$.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}_V,\qquad Q_k\in\mathbb{C}.
$$

On it $B^2=Q_x^2+Q_y^2+Q_z^2$ is the quadratic form associated with the standard bilinear form on $\mathbb{C}^{3}$ under the coordinate identification $\iota(\vec Q)=(Q_x,Q_y,Q_z)$. Hence $\tilde Q$ is Radial exactly when

$$
Q_x^2+Q_y^2+Q_z^2\neq0,
$$

that is, exactly when its image lies off the N-null cone $\mathcal{C}$ of $\mathbb{C}^{3}$:

$$
\{\tilde Q\in\mathbb{B}_V:B\neq0\}
=\mathbb{B}_V\setminus\iota^{-1}(\mathcal{C}).
$$

The origin lies on $\mathcal{C}$ and is Non-Radial. In the direction form, every Radial pure vector is uniquely $\vec Q=B\vec\zeta$ with $\zeta_x^2+\zeta_y^2+\zeta_z^2=1$; a Non-Radial nonzero pure vector has $\vec Q^2=0$, as in *Non-Radial Elements in the Biquaternion Algebra*.

### The Quaternion Subspace

An element of the quaternion subspace is an ordinary real quaternion

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\qquad q_t,q_x,q_y,q_z\in\mathbb{R}.
$$

Writing $\vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, its discriminant square is

$$
B^2=\lVert\vec q\rVert^2\ge0 ,
$$

the positive-definite Euclidean form on the real vector part. It is Radial exactly when $\vec q\neq0$, i.e. exactly when $\tilde Q$ is not a real scalar; for $\vec q\neq0$ the non-negative branch is $B=\lVert\vec q\rVert$. Thus the Radial set meets $\mathbb{B}_H$ in $\mathbb{B}_H\setminus\mathbb{R}e_t$.

### The Anti-Quaternion Subspace

An element of the anti-quaternion subspace is

$$
\tilde Q=i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z),\qquad q_t',q_x',q_y',q_z'\in\mathbb{R}.
$$

Writing $\vec q'=q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z$, its discriminant square is

$$
B^2=-\lVert\vec q'\rVert^2\le0 ,
$$

the negative-definite form on the real vector part. It is Radial exactly when $\vec q'\neq0$, i.e. exactly when $\tilde Q$ is not an imaginary scalar; for $\vec q'\neq0$ the discriminant is $B=\pm i\lVert\vec q'\rVert$. Thus the Radial set meets $\mathbb{B}_{iH}$ in $\mathbb{B}_{iH}\setminus i\mathbb{R}e_t$.

Thus the four real forms meet the Radial set in their non-scalar parts, the centre meets it in nothing, and the vector subspace meets it in the complement of the N-null cone.

## Matrix Readings

Let $A=\mathsf M_2(\tilde Q)$ be the Pauli $2\times2$ image and put $M=A-\tfrac12(\operatorname{tr}A)\,\mathrm I_2$, the image of the vector part $\vec Q$. By the matrix identity of *The Discriminant $B$ of the Biquaternion Algebra*,

$$
M^2=-B^2\,\mathrm I_2 .
$$

Hence $B\neq0$ exactly when $M^2\neq0$, equivalently when $M$ is invertible. In the $4\times4$ Pauli representation the left matrix $L(\tilde Q)=\mathrm I_2\otimes A$ and the right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ have traceless parts equal to the images of $\vec Q$ and satisfy the same identity with $\mathrm I_4$; here too $B\neq0$ exactly when that traceless part has non-zero square. The condition is invariant under the choice of representation: the axis-free representation carries the same $B^2$.

## Radiality and Products

The condition $B\neq0$ is not preserved by multiplication in either direction.

- The two Radial factors $e_t+\vec e_x$ and $e_t-\vec e_x$ have $B^2=1$, while their product $2e_t$ has $B^2=0$.
- The two Non-Radial factors $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ have $B=0$, while their product is $-2e_t-2i\vec e_z$, with vector part $-2i\vec e_z$ and $B^2=-4\neq0$.

Thus the Radial set is not a multiplicative subset of $\mathbb{B}$; it is a condition on the vector part of each element separately.

## Summary

An element is Radial exactly when $B\neq0$, equivalently $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$, equivalently $\vec Q^2\neq0$. The Radial set is the complement of the discriminant cone $\mathcal{S}=\{B=0\}$. Every Radial element is uniquely

$$
\tilde Q=Q_te_t+B\vec\zeta,\qquad B\neq0,\qquad \zeta_x^2+\zeta_y^2+\zeta_z^2=1,
$$

equivalently $\tilde Q=Q_te_t-iBZ$ with $Z=-i\vec Q/B$ a pure vector satisfying $Z^2=e_t$. On $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ the Radial condition is non-scalarity; the centre contains no Radial element; on $\mathbb{B}_V$ the Radial set is the complement of the N-null cone; on $\mathbb{B}_H$ and $\mathbb{B}_{iH}$ the Radial condition is non-scalarity again. In the Pauli models the traceless part of the matrix has square $-B^2$ times the identity, which is non-zero exactly for Radial elements.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the discriminant square |
| $B\neq0$ | the Radial condition |
| $\vec Q^2=-B^2e_t$ | the vector form of the discriminant |
| $\mathcal{S}=\{B=0\}$ | the discriminant cone |
| $Z=-i\vec Q/B$ | the pure vector with $Z^2=e_t$ |
| $\vec\zeta=\vec Q/B$ | the direction, $\zeta_x^2+\zeta_y^2+\zeta_z^2=1$ |

## Further Reading

- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for the definition of $B$, its zero set and the matrix readings.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectrum and the characteristic quadratic, in the spectral category.
- [Non-Radial Elements in the Biquaternion Algebra](non-radial-elements-in-the-biquaternion-algebra.html), for the complementary case $B=0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the other pair of remarkable subspaces.
