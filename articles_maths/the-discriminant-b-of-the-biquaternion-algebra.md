# __The Discriminant $B$ of the Biquaternion Algebra__

## Introduction

The biquaternion algebra carries a complex scalar attached to each element, the discriminant $B$. It is read from the vector part alone:

$$
B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

The scalar $B$ is a square root of this quantity; its sign is immaterial, and its vanishing is the invariant. The discriminant decides whether the two eigenvalues of the element can be separated: the characteristic polynomial is $X^2-2Q_tX+Q_t^2+B^2$, of discriminant $-4B^2$, and the eigenvalues are $Q_t\pm iB$. Thus $B=0$ is exactly the case of a repeated eigenvalue.

This article introduces $B$, its coordinate and vector forms, its zero set and a parametrisation of that set, its restriction to the remarkable subspaces, and its reading in the Pauli representations. The two spectral classes cut by $B$ are the subject of the companion articles *Spectrally Regular Elements in the Biquaternion Algebra* ($B\neq0$) and *Spectrally Degenerate Elements in the Biquaternion Algebra* ($B=0$). The algebra and its conventions are *Introduction to the Algebra of Biquaternions*; the subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ the unit, $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_t,Q_x,Q_y,Q_z\in\mathbb{C}.
$$

The quaternion conjugation is $\tilde Q^{\natural}=Q_t-\vec Q$. The scalar part is $Q_t$ and the vector part is $\vec Q$.

## Definition and Coordinates

**Definition.** Let $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}$. The **discriminant square** of $\tilde Q$ is

$$
B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2 .
$$

A **discriminant** of $\tilde Q$ is a complex number $B(\tilde Q)$ with $B(\tilde Q)^2=B^2(\tilde Q)$. When $B^2\neq0$ one of the two roots is fixed; the other is $-B$. When $B^2=0$ both roots are $0$.

The discriminant is a function of the vector part only. If $\vec Q=0$, then $B^2=0$ and $\tilde Q$ is scalar. If $\vec Q\neq0$, the pair $\pm B$ is a pair of opposite non-zero scalars or the pair $\{0,0\}$. Every statement below uses either $B^2$ or the vanishing of $B$, and is therefore independent of the choice of sign.

**Proposition (vector form).** For every $\tilde Q\in\mathbb{B}$,

$$
\vec Q^2=-B^2e_t .
$$

*Proof.* The square of a pure vector is

$$
\vec Q^2=Q_x^2\vec e_x^2+Q_y^2\vec e_y^2+Q_z^2\vec e_z^2
+Q_xQ_y(\vec e_x\vec e_y+\vec e_y\vec e_x)+\text{cyclic terms}.
$$

The anticommutators vanish and $\vec e_k^2=-e_t$, so $\vec Q^2=-(Q_x^2+Q_y^2+Q_z^2)e_t=-B^2e_t$. ∎

**Corollary (invariance and scaling).** The discriminant square does not depend on the scalar part:

$$
B^2(\tilde Q+be_t)=B^2(\tilde Q),\qquad b\in\mathbb{C}.
$$

It is homogeneous of degree two in the vector part:

$$
B^2(a\tilde Q+be_t)=a^2B^2(\tilde Q),\qquad a,b\in\mathbb{C}.
$$

For $a\neq0$ a branch can be chosen with $B(a\tilde Q+be_t)=aB(\tilde Q)$.

Thus $B$ is not a linear form: it is the square root of a quadratic form on the vector subspace.

**Coordinate change.** Put

$$
u=Q_x+iQ_y,\qquad v=Q_x-iQ_y .
$$

Then $uv=Q_x^2+Q_y^2$, and

$$
B^2=uv+Q_z^2 .
$$

This is the form of the discriminant square used in the parametrisation of its zero set.

## The Spectrum and the Discriminant

**Proposition (characteristic polynomial).** For every scalar $X$,

$$
(Xe_t-\tilde Q)(Xe_t-\tilde Q^{\natural})=\bigl((X-Q_t)^2+B^2\bigr)e_t .
$$

Hence the characteristic polynomial of $\tilde Q$ is

$$
p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2,
$$

with discriminant

$$
\operatorname{disc}p_{\tilde Q}=4Q_t^2-4(Q_t^2+B^2)=-4B^2 .
$$

Its roots are

$$
\lambda_\pm=Q_t\pm iB .
$$

*Proof.* Since $Xe_t$ is central,

$$
(Xe_t-\tilde Q)(Xe_t-\tilde Q^{\natural})
=X^2e_t-X(\tilde Q+\tilde Q^{\natural})+\tilde Q\tilde Q^{\natural}
=X^2e_t-2XQ_te_t+(Q_t^2-\vec Q^2)
$$

and $\tilde Q\tilde Q^{\natural}=Q_t^2+B^2$ by the vector form. Completing the square gives the displayed polynomial, and the quadratic formula gives the roots. ∎

**Corollary (the meaning of $B$).** For every $\tilde Q\in\mathbb{B}$ the following are equivalent:

1. $B=0$;
2. $B^2=0$;
3. $\vec Q^2=0$;
4. the characteristic polynomial has one root, $Q_t$, of multiplicity two;
5. the two eigenvalues $Q_t\pm iB$ coincide.

The difference of the two eigenvalues is $2iB$, so $B$ measures the half-separation of the spectrum. In particular $B\neq0$ is exactly the case of two distinct eigenvalues.

## The Zero Set and Its Parametrisation

**Definition.** The **discriminant cone** is

$$
\mathcal{S}=\{\tilde Q\in\mathbb{B}:B(\tilde Q)=0\}
=\{\tilde Q\in\mathbb{B}:Q_x^2+Q_y^2+Q_z^2=0\} .
$$

It is independent of the scalar part, so

$$
\mathcal{S}=\mathbb{C}e_t\oplus\{\vec Q\in\mathbb{B}_V:\vec Q^2=0\}.
$$

**Parametrisation.** Every vector $\vec V=V_x\vec e_x+V_y\vec e_y+V_z\vec e_z$ with $V_x^2+V_y^2+V_z^2=0$ is obtained, up to a non-zero scalar, from $(s,t)\in\mathbb{C}^2$ by

$$
V_x=s^2-t^2,\qquad V_y=i(s^2+t^2),\qquad V_z=2st .
$$

Indeed,

$$
(s^2-t^2)^2+i^2(s^2+t^2)^2+(2st)^2
=(s^2-t^2)^2-(s^2+t^2)^2+4s^2t^2=0 .
$$

Conversely, in the chart $s=1$ one has

$$
(V_x,V_y,V_z)=(1-\tau^2,\ i(1+\tau^2),\ 2\tau),\qquad \tau\in\mathbb{C},
$$

up to scalar, and the remaining projective point is attained at $t\neq0$, $s=0$. Thus the projective zero set is the conic $V_x^2+V_y^2+V_z^2=0$, and the affine cone is its union with the origin. Every element of $\mathcal{S}$ is therefore

$$
\tilde Q=Q_te_t+a\bigl((s^2-t^2)\vec e_x+i(s^2+t^2)\vec e_y+2st\,\vec e_z\bigr),
\qquad Q_t,a,s,t\in\mathbb{C},
$$

where the vector part vanishes exactly when $a=0$ or $s=t=0$.

**Examples.** The vector $\vec e_x+i\vec e_y$ has $B^2=1+i^2=0$ and lies on the cone. The vector $\vec e_x+\vec e_y$ has $B^2=2$ and lies off it. Every scalar $Q_te_t$ lies on the cone, and the origin is its vertex.

## $B$ on the Remarkable Subspaces

### The Centre and the Vector Subspace

On the centre $\mathbb{B}_C=\mathbb{C}e_t$ the vector part vanishes, so $B=0$ identically. On the vector subspace $\mathbb{B}_V$, $B$ is the square root of the quadratic form $Q_x^2+Q_y^2+Q_z^2$; its zero set is the isotropic cone of that form, with vertex at the origin.

### The Hermitian and Anti-Hermitian Subspaces

On the Hermitian subspace $\mathbb{B}_{\Psi}$ an element has the form

$$
\tilde Q=Q_te_t+i\vec a,\qquad Q_t\in\mathbb{R},\quad \vec a=(a_x,a_y,a_z)\in\mathbb{R}^3 .
$$

Then

$$
B^2=-(a_x^2+a_y^2+a_z^2)=-\lVert\vec a\rVert^2 .
$$

The right side is a sum of squares of real numbers with a minus sign; it vanishes if and only if $\vec a=0$. Hence

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Psi})
\iff \tilde Q\in\mathbb{R}e_t .
$$

On the Hermitian subspace the discriminant is $B=\pm i\lVert\vec a\rVert$, purely imaginary, and $B=0$ cuts out the real scalar line.

On the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ an element has the form

$$
\tilde Q=ire_t+\vec b,\qquad r\in\mathbb{R},\quad \vec b=(b_x,b_y,b_z)\in\mathbb{R}^3 .
$$

Then

$$
B^2=b_x^2+b_y^2+b_z^2=\lVert\vec b\rVert^2 ,
$$

so $B=0$ if and only if $\vec b=0$. Hence

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Phi})
\iff \tilde Q\in i\mathbb{R}e_t .
$$

On the anti-Hermitian subspace the discriminant is $B=\pm\lVert\vec b\rVert$, real, and $B=0$ cuts out the imaginary scalar line. In particular, both real forms meet the discriminant cone only in their scalar line.

## Matrix Readings

Let $\mathsf M_2(\tilde Q)$ be the Pauli $2\times2$ image of the algebra. The two eigenvalues of the matrix are the roots of the characteristic polynomial, hence $Q_t\pm iB$. In the $4\times4$ Pauli representation the left and right matrices are $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and $R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$; each of the two eigenvalues $Q_t\pm iB$ occurs with multiplicity two. The vanishing of $B$ is therefore read in every faithful matrix representation as the coincidence of the two eigenvalues, and its non-vanishing as their separation. The discriminant is a coordinate invariant: it is the same in the axis-free, the compressed Pauli $2\times2$ and the Pauli $4\times4$ representations.

## Summary

The discriminant of $\tilde Q=Q_te_t+\vec Q$ is a complex square root of

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

equivalently $\vec Q^2=-B^2e_t$. It depends only on the vector part, is homogeneous of degree two, and vanishes exactly when the vector part is isotropic. The characteristic polynomial is $X^2-2Q_tX+Q_t^2+B^2$, with discriminant $-4B^2$ and eigenvalues $Q_t\pm iB$; thus $B$ is the half-separation of the spectrum and $B=0$ is the repeated-eigenvalue case. On the Hermitian subspace $B=0$ is the real scalar line; on the anti-Hermitian subspace it is the imaginary scalar line.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element, scalar part $Q_t$, vector part $\vec Q$ |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the discriminant square |
| $B$ | a complex square root of $B^2$ |
| $\vec Q^2=-B^2e_t$ | the vector form of the discriminant |
| $\mathcal{S}=\{B=0\}$ | the discriminant cone |
| $Q_t\pm iB$ | the two eigenvalues |
| $p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2$ | the characteristic polynomial |
| $\operatorname{disc}p_{\tilde Q}=-4B^2$ | the spectral discriminant |

## Further Reading

- [Spectrally Regular Elements in the Biquaternion Algebra](spectrally-regular-elements-in-the-biquaternion-algebra.html), for the case $B\neq0$.
- [Spectrally Degenerate Elements in the Biquaternion Algebra](spectrally-degenerate-elements-in-the-biquaternion-algebra.html), for the case $B=0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms on which $B$ is purely imaginary and real.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the other pair of remarkable subspaces.
