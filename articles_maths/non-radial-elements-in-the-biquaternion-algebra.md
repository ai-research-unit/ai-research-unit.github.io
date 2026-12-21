# __Non-Radial Elements in the Biquaternion Algebra__

## Introduction

An element of the biquaternion algebra is **Non-Radial** when its discriminant vanishes. The discriminant $B$ is the square root of

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

introduced in *The Discriminant $B$ of the Biquaternion Algebra*. The present article studies the Non-Radial case $B=0$ using this quantity alone: the vector-part criterion, the split of the discriminant cone into the scalar line and the non-scalar null cone, the six remarkable subspaces, and the matrix readings.

The complementary case is *Radial Elements in the Biquaternion Algebra*. The algebra and its conventions are *The Plain Bilinear Product*; the subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, unit $e_t$, $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The discriminant is $B^2=Q_x^2+Q_y^2+Q_z^2$, so that $\vec Q^2=-B^2e_t$; all statements below use only $B=0$.

## Definition and Equivalent Conditions

**Definition.** An element $\tilde Q\in\mathbb{B}$ is **Non-Radial** when $B(\tilde Q)=0$, equivalently when $B^2(\tilde Q)=0$, equivalently when

$$
Q_x^2+Q_y^2+Q_z^2=0 .
$$

The condition concerns the vector part only.

**Theorem (the Non-Radial criterion).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

1. $\tilde Q$ is Non-Radial;
2. $B=0$;
3. $B^2=0$;
4. $Q_x^2+Q_y^2+Q_z^2=0$;
5. $\vec Q^2=0$.

*Proof.* $(1)\iff(2)$: this is the definition of Non-Radial.

$(2)\iff(3)$: the complex numbers $B$ and $B^2$ vanish together.

$(3)\iff(4)$: this is the definition $B^2=Q_x^2+Q_y^2+Q_z^2$.

$(4)\iff(5)$: the vector form is $\vec Q^2=-B^2e_t$, and $e_t\neq0$. ∎

## The Discriminant Cone

**Definition.** The **discriminant cone** is

$$
\mathcal{S}=\{\tilde Q\in\mathbb{B}:B(\tilde Q)=0\}
=\{\tilde Q\in\mathbb{B}:Q_x^2+Q_y^2+Q_z^2=0\} .
$$

It is independent of the scalar part, so

$$
\mathcal{S}=\mathbb{C}e_t\oplus\{\vec Q\in\mathbb{B}_V:\vec Q^2=0\}.
$$

It is the union of the scalar line $\mathbb{C}e_t$ and the null cone in the vector subspace. The parametrisation of the null cone by two complex parameters, and its examples, are given in *The Discriminant $B$ of the Biquaternion Algebra*, §*The Zero Set and Its Parametrisation*.

## The Scalar Line and the Non-Scalar Cone

**The split.** The condition $B=0$ separates into two parts according to the vector part.

1. **The scalar line $\vec Q=0$.** Here $\tilde Q=Q_te_t$ is scalar. Its vector part vanishes, so it lies on the discriminant cone.
2. **The non-scalar cone $\vec Q\neq0$, $B=0$.** Write

$$
\tilde Q=Q_te_t+V,\qquad V=\vec Q\neq0,\qquad V^2=0 .
$$

Such an element is a scalar plus a non-zero square-zero vector. In the $M_2$ Pauli model $V$ is a nonzero square-zero $2\times2$ matrix, hence of rank one.

The two parts are disjoint and their union is $\mathcal{S}$.

## The Six Remarkable Subspaces

The Non-Radial condition $B=0$ is read on each of the six remarkable subspaces, in the order of the three complementary pairs: the Hermitian pair, the centre--vector pair and the quaternion pair. On each of the four real forms the zero set reduces to the scalar line; on the centre it is the whole space; on the vector subspace it is the null cone.

### The Hermitian Subspace

An element of $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'\in\mathbb{R}^3 .
$$

Its discriminant square is $B^2=-\lVert\vec q'\rVert^2$. Since the right side is minus a sum of squares of real numbers, $B=0$ if and only if $\vec q'=0$. Hence

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Psi})
\iff \tilde Q\in\mathbb{R}e_t .
$$

The Non-Radial elements of the Hermitian subspace are therefore the real scalars. The non-scalar cone meets $\mathbb{B}_{\Psi}$ in no point: every Non-Radial Hermitian element has vanishing vector part.

### The Anti-Hermitian Subspace

An element of $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=iq'_te_t+\vec q,\qquad q'_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3 .
$$

Its discriminant square is $B^2=\lVert\vec q\rVert^2$, a sum of squares of real numbers, so $B=0$ if and only if $\vec q=0$. Hence

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Phi})
\iff \tilde Q\in i\mathbb{R}e_t .
$$

The Non-Radial elements of the anti-Hermitian subspace are therefore the imaginary scalars. Again the non-scalar cone meets this subspace in no point: every Non-Radial anti-Hermitian element is scalar.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes identically, so $B^2=0$ and $B=0$ for every element of the centre. The whole centre is therefore Non-Radial; it is the union of all complex scalar lines. Since the vector part vanishes on the centre, the non-scalar cone does not meet it either. The real scalar line $\mathbb{R}e_t$ and the imaginary scalar line $i\mathbb{R}e_t$ are its intersections with the two real forms of Hermitian conjugation, and also with the quaternion and anti-quaternion subspaces respectively.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}_V,\qquad Q_k\in\mathbb{C}.
$$

On it

$$
B^2=Q_x^2+Q_y^2+Q_z^2=\mathcal{B}(\iota(\vec Q),\iota(\vec Q)),
$$

so $B=0$ exactly when $\iota(\vec Q)$ lies on the null cone $\mathcal{C}$ of the standard bilinear form on $\mathbb{C}^{3}$. The Non-Radial set is

$$
\mathbb{B}_V\cap\mathcal{S}=\iota^{-1}(\mathcal{C})
=\{\vec Q\in\mathbb{B}_V:\vec Q^2=0\},
$$

the null cone with vertex at the origin. Its parametrisation is given in *The Discriminant $B$ of the Biquaternion Algebra*, §*The Zero Set and Its Parametrisation*. The scalar part of every vector subspace element is zero, so there are two kinds of Non-Radial elements:

- the origin $\vec Q=0$, which is scalar and lies on the scalar line;
- every nonzero vector $\vec Q$ with $\vec Q^2=0$, for which $B=0$ and $Q_t=0$.

Thus $\mathbb{B}_V\cap\mathcal{S}$ is the union of the vertex and the non-zero part of the null cone, and the nonzero vectors of $\mathbb{C}^{3}$ with $\vec Q^2=0$ projectivise to the smooth conic $\mathbb{CP}^{1}$ in $\mathbb{CP}^{2}$.

### The Quaternion Subspace

An element of the quaternion subspace is an ordinary real quaternion

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\qquad q_t,q_x,q_y,q_z\in\mathbb{R}.
$$

Writing $\vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, its discriminant square is

$$
B^2=\lVert\vec q\rVert^2=
q_x^2+q_y^2+q_z^2 ,
$$

a sum of squares of real numbers. Hence $B=0$ if and only if $\vec q=0$, that is

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_H)
\iff \tilde Q\in\mathbb{R}e_t .
$$

The Non-Radial elements of the quaternion subspace are therefore the real scalars. The null cone has no nonzero point in the real three-plane, so the non-scalar cone lies entirely outside $\mathbb{B}_H$.

### The Anti-Quaternion Subspace

An element of the anti-quaternion subspace is

$$
\tilde Q=i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z),\qquad q_t',q_x',q_y',q_z'\in\mathbb{R}.
$$

Writing $\vec q'=q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z$, its discriminant square is

$$
B^2=Q_x^2+Q_y^2+Q_z^2
=-\lVert\vec q'\rVert^2
=-(q_x'^2+q_y'^2+q_z'^2),
$$

minus a sum of squares of real numbers. Hence $B=0$ if and only if $\vec q'=0$, that is

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{iH})
\iff \tilde Q\in i\mathbb{R}e_t .
$$

The Non-Radial elements of the anti-quaternion subspace are therefore the imaginary scalars. The non-scalar cone lies entirely outside $\mathbb{B}_{iH}$ as well.

Thus the non-scalar cone meets none of the four real forms or the centre: every Non-Radial element of a real form or of the centre is scalar, and the non-scalar part of the discriminant cone lies over the nonzero vectors of the vector subspace with $\vec Q^2=0$.

## Matrix Readings

Let $A=\mathsf M_2(\tilde Q)$ be the Pauli $2\times2$ image and put $M=A-\tfrac12(\operatorname{tr}A)\,\mathrm I_2$, the image of the vector part $\vec Q$. The identity $\vec Q^2=-B^2e_t$ reads

$$
M^2=-B^2\,\mathrm I_2 .
$$

Hence $B=0$ exactly when $M^2=0$. If $\vec Q=0$, then $M=0$ and $A=Q_t\mathrm I_2$ is scalar. If $\vec Q\neq0$, then $M$ is a nonzero square-zero $2\times2$ matrix, hence of rank one. In the $4\times4$ Pauli representation the left matrix $L(\tilde Q)=\mathrm I_2\otimes A$ and the right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ have traceless parts equal to the images of $\vec Q$ and satisfy the same identity with $\mathrm I_4$; here too $B=0$ exactly when that traceless part has square zero. It is zero on the scalar line and has rank two off it. The condition is the same in the axis-free representation.

## Summary

An element is Non-Radial exactly when $B=0$, equivalently $B^2=Q_x^2+Q_y^2+Q_z^2=0$, equivalently $\vec Q^2=0$. The discriminant cone is the scalar line together with the null cone of the vector part:

$$
\mathcal{S}=\mathbb{C}e_t\oplus\{V\in\mathbb{B}_V:V^2=0\}.
$$

On the scalar line $\vec Q=0$, the element $Q_te_t$ is scalar. On the non-scalar cone $\vec Q\neq0$, the element is $Q_t e_t+V$ with $V\neq0$ and $V^2=0$. The Non-Radial elements of the Hermitian and quaternion subspaces are the real scalars; those of the anti-Hermitian and anti-quaternion subspaces are the imaginary scalars; the whole centre is Non-Radial. The non-scalar cone lies over the nonzero vectors of the vector subspace with $\vec Q^2=0$ and meets none of the four real forms or the centre. In the Pauli models the traceless part of the matrix has square zero; it is zero on the scalar line, rank one in the $M_2$ representation off it, and rank two in the $4\times4$ representations.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the discriminant square |
| $B=0$ | the Non-Radial condition |
| $\mathcal{S}=\{B=0\}$ | the discriminant cone |
| $V=\vec Q$, $V^2=0$ | the square-zero vector part on the cone |
| $\vec Q=0$ | the scalar line inside $\mathcal{S}$ |
| $\vec Q\neq0$, $\vec Q^2=0$ | the non-scalar cone inside $\mathcal{S}$ |

## Further Reading

- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for the definition of $B$, its zero set, its parametrisation and the matrix readings.
- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the spectrum and the characteristic quadratic, in the spectral category.
- [Radial Elements in the Biquaternion Algebra](radial-elements-in-the-biquaternion-algebra.html), for the complementary case $B\neq0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms on which $B=0$ is only the scalar line.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the other pair of remarkable subspaces.
