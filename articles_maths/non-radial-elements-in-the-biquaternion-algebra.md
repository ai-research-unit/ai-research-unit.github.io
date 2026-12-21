# __Non-Radial Elements in the Biquaternion Algebra__

## Introduction

An element of the biquaternion algebra is **Non-Radial** when its discriminant vanishes. The discriminant $B$ is the square root of

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

introduced in *The Discriminant $B$ of the Biquaternion Algebra*. The present article studies the Non-Radial case $B=0$ using this quantity alone: the criterion in terms of the characteristic polynomial and the minimal polynomial, the parametrisation of the discriminant cone, the split into the scalar line and the defective cone, the six remarkable subspaces, and the matrix readings.

The complementary case is *Radial Elements in the Biquaternion Algebra*. The algebra and its conventions are *The Plain Bilinear Product*; the subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, unit $e_t$, $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The discriminant is $B^2=Q_x^2+Q_y^2+Q_z^2$, so that $\vec Q^2=-B^2e_t$. The characteristic polynomial is $p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2$, with discriminant $-4B^2$ and roots $Q_t\pm iB$; all statements below use only $B=0$.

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
4. $\vec Q^2=0$;
5. the characteristic polynomial is $p_{\tilde Q}(X)=(X-Q_t)^2$;
6. the characteristic polynomial has discriminant zero;
7. $Q_t$ is the only eigenvalue of $\tilde Q$ and it has multiplicity two;
8. the minimal polynomial is $X-Q_t$ when $\vec Q=0$, and $(X-Q_t)^2$ when $\vec Q\neq0$.

*Proof.* $(1)\iff(2)$: this is the definition of Non-Radial.

$(2)\iff(3)\iff(4)$: $B^2=0$ is $Q_x^2+Q_y^2+Q_z^2=0$, which is $\vec Q^2=0$ by the vector form $\vec Q^2=-B^2e_t$.

$(3)\iff(5)\iff(6)$: substituting $B=0$ in $p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2$ gives $(X-Q_t)^2$; its discriminant is $-4B^2=0$. A quadratic over $\mathbb{C}$ has a double root exactly when its discriminant vanishes.

$(5)\iff(7)$: the roots of $(X-Q_t)^2$ are $Q_t$, counted twice.

$(5)\iff(8)$: if $\vec Q=0$, then $\tilde Q=Q_te_t$, whose minimal polynomial is $X-Q_t$. If $\vec Q\neq0$, then $\tilde Q-Q_te_t=\vec Q\neq0$ has square $\vec Q^2=-B^2e_t=0$, so $(\tilde Q-Q_te_t)^2=0$ while $\tilde Q-Q_te_t\neq0$; the minimal polynomial is therefore $(X-Q_t)^2$. ∎

**Corollary (non-diagonalisability).** Let $B=0$. The left multiplication $L_{\tilde Q}$ is diagonalisable exactly when $\vec Q=0$. When $\vec Q\neq0$, its minimal polynomial is $(X-Q_t)^2$, so $L_{\tilde Q}$ is defective.

*Proof.* If $\vec Q=0$, then $L_{\tilde Q}=Q_t\,\mathrm{id}$ is scalar and diagonalisable. If $\vec Q\neq0$, the minimal polynomial of $L_{\tilde Q}$ is the minimal polynomial of $\tilde Q$, namely $(X-Q_t)^2$, which has a repeated root; a complex operator is diagonalisable exactly when its minimal polynomial is squarefree. ∎

## The Discriminant Cone and Its Parametrisation

**Definition.** The **discriminant cone** is

$$
\mathcal{S}=\{\tilde Q\in\mathbb{B}:B(\tilde Q)=0\}
=\{\tilde Q\in\mathbb{B}:Q_x^2+Q_y^2+Q_z^2=0\} .
$$

It is the union of the scalar line $\mathbb{C}e_t$ and the isotropic cone in the vector subspace:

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

Conversely, in the chart $s=1$,

$$
(V_x,V_y,V_z)=(1-\tau^2,\ i(1+\tau^2),\ 2\tau),\qquad \tau\in\mathbb{C},
$$

up to scalar, and the remaining projective point is attained at $s=0$, $t\neq0$. Thus the projective zero set is the conic $V_x^2+V_y^2+V_z^2=0$, and the affine cone is its union with the origin. Every element of $\mathcal{S}$ is therefore

$$
\tilde Q=Q_te_t+a\bigl((s^2-t^2)\vec e_x+i(s^2+t^2)\vec e_y+2st\,\vec e_z\bigr),
\qquad Q_t,a,s,t\in\mathbb{C},
$$

with the vector part equal to zero when $a=0$ or $s=t=0$.

**Examples.** The vector $\vec e_x+i\vec e_y$ lies on the cone because $1+i^2=0$. The vector $\vec e_x+\vec e_y$ does not because $1+1=2$. Every scalar $Q_te_t$ lies on the cone, and the origin is its vertex.

## The Scalar Line and the Defective Cone

**The split.** The condition $B=0$ separates into two parts according to the vector part.

1. **The scalar line $\vec Q=0$.** Here $\tilde Q=Q_te_t$ is scalar. Its minimal polynomial is $X-Q_t$, its spectrum is the single eigenvalue $Q_t$, and $L_{\tilde Q}=Q_t\,\mathrm{id}$ is diagonalisable. Every basis of $\mathbb{B}$ is an eigenbasis.
2. **The defective cone $\vec Q\neq0$, $B=0$.** Write

$$
\tilde Q=Q_te_t+V,\qquad V=\vec Q\neq0,\qquad V^2=0 .
$$

Then $(\tilde Q-Q_te_t)^2=V^2=0$ while $\tilde Q-Q_te_t\neq0$, so the minimal polynomial is $(X-Q_t)^2$ and the characteristic polynomial is $(X-Q_t)^2$. The left multiplication is

$$
L_{\tilde Q}=Q_t\,\mathrm{id}+L_V,\qquad L_V^2=0,\qquad L_V\neq0,
$$

so it has a single eigenvalue $Q_t$ with multiplicity four and is not diagonalisable. In the $M_2$ Pauli model $V$ is a nonzero square-zero $2\times2$ matrix, hence of rank one; consequently $L_V$ has rank two and Jordan type $(2,2)$.

**Proposition (no two-term spectral decomposition).** An element of the defective cone has no decomposition

$$
\tilde Q=\lambda_+E_++\lambda_-E_-,
\qquad \lambda_+\neq\lambda_-,
$$

with non-zero orthogonal projectors $E_+,E_-$ summing to $e_t$.

*Proof.* Such a decomposition makes $\lambda_+$ and $\lambda_-$ two distinct eigenvalues, hence makes the characteristic polynomial have two distinct roots and its discriminant non-zero, which is $B\neq0$. This contradicts $B=0$. ∎

**Remark.** On the defective cone the obstruction to a spectral decomposition is not the absence of eigenvalues but their coalescence: the two roots of the characteristic polynomial meet at $Q_t$. The scalar line is the semisimple vertex of the cone; the defective cone is the rest of it.

## The Six Remarkable Subspaces

The Non-Radial condition $B=0$ is read on each of the six remarkable subspaces, in the order of the three complementary pairs: the Hermitian pair, the centre--vector pair and the quaternion pair. On each of the four real forms the zero set reduces to the scalar line; on the centre it is the whole space; on the vector subspace it is the isotropic cone.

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

The Non-Radial elements of the Hermitian subspace are therefore the real scalars. They are semisimple and have the single real eigenvalue $q_t$. The defective cone meets $\mathbb{B}_{\Psi}$ in no point: every Non-Radial Hermitian element has vanishing vector part.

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

The Non-Radial elements of the anti-Hermitian subspace are therefore the imaginary scalars. They are semisimple and have the single purely imaginary eigenvalue $iq'_t$. Again the defective cone meets this subspace in no point: every Non-Radial anti-Hermitian element is scalar.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes identically, so $B^2=0$ and $B=0$ for every element of the centre. The whole centre is therefore Non-Radial; it is the union of all complex scalar lines, and its Non-Radial elements are semisimple with characteristic and minimal polynomial $X-Q_t$ and single eigenvalue $Q_t$. On the centre the left multiplication is $L_{\tilde Q}=Q_t\,\mathrm{id}$, so the defective cone does not meet it either: every element is diagonalisable. The real scalar line $\mathbb{R}e_t$ and the imaginary scalar line $i\mathbb{R}e_t$ are its intersections with the two real forms of Hermitian conjugation, and also with the quaternion and anti-quaternion subspaces respectively.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}_V,\qquad Q_k\in\mathbb{C}.
$$

On it

$$
B^2=Q_x^2+Q_y^2+Q_z^2=\mathcal{B}(\iota(\vec Q),\iota(\vec Q)),
$$

so $B=0$ exactly when $\iota(\vec Q)$ lies on the isotropic cone $\mathcal{C}$ of the standard bilinear form on $\mathbb{C}^{3}$. The Non-Radial set is

$$
\mathbb{B}_V\cap\mathcal{S}=\iota^{-1}(\mathcal{C})
=\{\vec Q\in\mathbb{B}_V:\vec Q^2=0\},
$$

the isotropic cone with vertex at the origin. In coordinates it is parametrised by

$$
\vec Q=a\bigl((s^2-t^2)\vec e_x+i(s^2+t^2)\vec e_y+2st\,\vec e_z\bigr),
\qquad a,s,t\in\mathbb{C},
$$

with the origin at $a=0$ or $s=t=0$. The scalar part of every vector subspace element is zero, so there are two kinds of Non-Radial elements:

- the origin $\vec Q=0$, which is scalar and semisimple with minimal polynomial $X$;
- every nonzero isotropic vector $\vec Q$, for which $B=0$, $Q_t=0$ and $\vec Q^2=0$ with $\vec Q\neq0$. Its characteristic polynomial is $X^2$, its minimal polynomial is $X^2$, its only eigenvalue is $0$, and left multiplication is defective (not diagonalisable).

Thus $\mathbb{B}_V\cap\mathcal{S}$ is the union of the vertex and the defective part of the cone, and the nonzero isotropic vectors of $\mathbb{C}^{3}$ projectivise to the smooth conic $\mathbb{CP}^{1}$ in $\mathbb{CP}^{2}$.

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

The Non-Radial elements of the quaternion subspace are therefore the real scalars. They are semisimple and have the single real eigenvalue $q_t$. The isotropic cone has no nonzero point in the real three-plane, so the defective cone lies entirely outside $\mathbb{B}_H$.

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

The Non-Radial elements of the anti-quaternion subspace are therefore the imaginary scalars. They are semisimple and have the single purely imaginary eigenvalue $iq_t'$. The defective cone lies entirely outside $\mathbb{B}_{iH}$ as well.

Thus the defective cone meets none of the four real forms or the centre: every Non-Radial element of a real form or of the centre is scalar, and the defective part of the discriminant cone lies over the nonzero isotropic vectors of the vector subspace.

## Matrix Readings

In the Pauli $2\times2$ representation $\mathsf M_2(\tilde Q)$ the characteristic polynomial is $(X-Q_t)^2$ when $B=0$. If $\vec Q=0$, then $\mathsf M_2(\tilde Q)=Q_t\mathrm I_2$ is scalar. If $\vec Q\neq0$, then $\mathsf M_2(\tilde Q)$ is not scalar and has only the eigenvalue $Q_t$; it is similar to the single Jordan block

$$
\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}.
$$

In the $4\times4$ Pauli representation the left matrix $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and the right matrix $R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$ have characteristic polynomial $(X-Q_t)^4$ when $B=0$. If $\vec Q=0$ they are the scalar matrix $Q_t\mathrm I_4$. If $\vec Q\neq0$ each is similar to $Q_t\mathrm I_4$ plus two size-two Jordan blocks, that is, Jordan type $(2,2)$. The condition is the same in the axis-free representation: its characteristic polynomial is $(X-Q_t)^4$ and its Jordan type is $(2,2)$ off the scalar line.

## Summary

An element is Non-Radial exactly when $B=0$, equivalently $B^2=Q_x^2+Q_y^2+Q_z^2=0$, equivalently $\vec Q^2=0$. Then the characteristic polynomial is $(X-Q_t)^2$, with a single eigenvalue $Q_t$ of multiplicity two. The discriminant cone is the scalar line together with the isotropic vector cone:

$$
\mathcal{S}=\mathbb{C}e_t\oplus\{V\in\mathbb{B}_V:V^2=0\}.
$$

On the scalar line $\vec Q=0$, the minimal polynomial is $X-Q_t$ and the element is semisimple. On the defective cone $\vec Q\neq0$, the element is $Q_t e_t+V$ with $V^2=0$, its minimal polynomial is $(X-Q_t)^2$, and left multiplication is not diagonalisable; in the Pauli models it has one $2\times2$ Jordan block in the $M_2$ representation and Jordan type $(2,2)$ in the $4\times4$ regular representations. The Non-Radial elements of the Hermitian and quaternion subspaces are the real scalars; those of the anti-Hermitian and anti-quaternion subspaces are the imaginary scalars; the whole centre is Non-Radial. The defective cone lies over the nonzero isotropic vectors of the vector subspace and meets none of the four real forms or the centre.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the discriminant square |
| $B=0$ | the Non-Radial condition |
| $\mathcal{S}=\{B=0\}$ | the discriminant cone |
| $V=\vec Q$, $V^2=0$ | the square-zero vector part on the cone |
| $p_{\tilde Q}(X)=(X-Q_t)^2$ | the characteristic polynomial |
| $m_{\tilde Q}=X-Q_t$ or $(X-Q_t)^2$ | the minimal polynomial on the scalar line and on the defective cone |
| Jordan type $(2,2)$ | the $4\times4$ regular-matrix type off the scalar line |

## Further Reading

- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for the definition of $B$ and its zero set.
- [Radial Elements in the Biquaternion Algebra](radial-elements-in-the-biquaternion-algebra.html), for the complementary case $B\neq0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms on which $B=0$ is only the scalar line.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the other pair of remarkable subspaces.
