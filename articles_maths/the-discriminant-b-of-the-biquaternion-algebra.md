# __The Discriminant $B$ of the Biquaternion Algebra__

## Introduction

The biquaternion algebra carries a complex scalar attached to each element, the discriminant $B$. It is read from the vector part alone:

$$
B^2=Q_x^2+Q_y^2+Q_z^2 .
$$

The scalar $B$ is a square root of this quantity; its sign is immaterial, and its vanishing is the invariant. The discriminant decides whether the two eigenvalues of the element can be separated: the characteristic polynomial is $X^2-2Q_tX+Q_t^2+B^2$, of discriminant $-4B^2$, and the eigenvalues are $Q_t\pm iB$. Thus $B=0$ is exactly the case of a repeated eigenvalue.

This article introduces $B$, its coordinate and vector forms, its zero set and a parametrisation of that set, its restriction to the remarkable subspaces, and its reading in the Pauli representations. The two spectral classes cut by $B$ are the subject of the companion articles *Radial Elements in the Biquaternion Algebra* ($B\neq0$) and *Non-Radial Elements in the Biquaternion Algebra* ($B=0$). The algebra and its conventions are *The Plain Bilinear Product*; the subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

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

### The Reading in $\mathbb{C}^{3}$

The vector subspace $\mathbb{B}_V$ has complex dimension three, with basis $\vec e_x,\vec e_y,\vec e_z$. The coordinate map

$$
\iota:\mathbb{B}_V\to\mathbb{C}^{3},\qquad
\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\longmapsto(Q_x,Q_y,Q_z)
$$

is a $\mathbb{C}$-linear isomorphism onto *The Complex Three-Dimensional Space*. On $\mathbb{C}^{3}$ let

$$
\mathcal B(Q,R)=Q_1R_1+Q_2R_2+Q_3R_3
$$

be the standard symmetric complex-bilinear form of *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*, with Gram matrix $I_3$. Then for every $\tilde Q=Q_te_t+\vec Q$,

$$
B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=\mathcal B(\iota(\vec Q),\iota(\vec Q)).
$$

So $B^2$ is the diagonal of $\mathcal B$ on the vector part, and the complex scalar $B(\tilde Q)$ is a square root of that value, defined only up to sign. The form $\mathcal B$ is complex-bilinear and is not the Hermitian form $H(Q,R)=\sum_j Q_j\overline{R_j}$, which is positive definite: for $Q=(1,i,0)$ one has $\mathcal B(Q,Q)=0$ and $H(Q,Q)=2$. The letter $B$ names the biquaternion scalar here and the bilinear form in the $\mathbb{C}^{3}$ category; the bridge article *The Biquaternion Discriminant and the Bilinear Form on $\mathbb{C}^{3}$* keeps them apart as $B$ and $\mathcal B$.

The zero set of $B^2$ on $\mathbb{B}_V$ is carried by $\iota$ to the isotropic cone

$$
\mathcal C=\{Q\in\mathbb{C}^{3}:\mathcal B(Q,Q)=0\}=\{Q_1^2+Q_2^2+Q_3^2=0\}
$$

of *The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$*: an irreducible affine quadric cone of complex dimension $2$ and real dimension $4$, singular only at the origin, with projectivisation the smooth conic in $\mathbb{CP}^{2}$ isomorphic to $\mathbb{CP}^{1}$. Since $B^2$ does not depend on $Q_t$, the discriminant cone of the algebra is $\mathcal S=\mathbb{C}e_t\oplus\iota^{-1}(\mathcal C)$. Thus a biquaternion is Radial exactly when the image of its vector part lies off the isotropic cone of $\mathcal B$ in $\mathbb{C}^{3}$, and Non-Radial exactly when it lies on it; every scalar element is Non-Radial.

Writing $\vec Q=\vec q+i\vec q'$ with $\vec q,\vec q'\in\mathbb{R}^{3}$ gives

$$
B^2=\lVert\vec q\rVert^2-\lVert\vec q'\rVert^2+2i\,\vec q\cdot\vec q',
$$

so the vector part lies on the cone exactly when $\vec q$ and $\vec q'$ have equal Euclidean length and are orthogonal. On the Hermitian subspace $\vec Q=i\vec q'$ this gives $B^2=-\lVert\vec q'\rVert^2$, and on the anti-Hermitian subspace $\vec Q=\vec q$ it gives $B^2=\lVert\vec q\rVert^2$, the restrictions computed below. Finally, $\mathcal B$ is anti-invariant under the complex structure $J$ of $\mathbb{C}^{3}$, $\mathcal B(iQ,iR)=-\mathcal B(Q,R)$; the sign reversal between the two real slices is this identity read on the diagonal.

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

## $B$ on the Six Remarkable Subspaces

The six remarkable subspaces are read in the order of the three complementary pairs: the Hermitian pair, the centre--vector pair and the quaternion pair. On each of the four real-dimensional subspaces the vector part is constrained to a real three-plane, so $B^2$ is a real quadratic form of definite sign; on the two complex three-dimensional subspaces the vector part is a general point of $\mathbb{C}^{3}$, so $B^2$ has a nontrivial isotropic cone.

### The Hermitian Subspace

An element of the Hermitian subspace $\mathbb{B}_{\Psi}$ has the form

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'=(q_x',q_y',q_z')\in\mathbb{R}^3 ,
$$

that is, real scalar part and purely imaginary vector part. Then

$$
B^2=-(q_x'^2+q_y'^2+q_z'^2)=-\lVert\vec q'\rVert^2 .
$$

This is minus a sum of squares of real numbers, so it is real and non-positive, and it vanishes if and only if $\vec q'=0$. Hence

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Psi})
\iff \tilde Q\in\mathbb{R}e_t .
$$

On $\mathbb{B}_{\Psi}$ the discriminant is $B=\pm i\lVert\vec q'\rVert$, purely imaginary for nonzero $\vec q'$, and the two branches differ in sign. The real scalar line $\mathbb{R}e_t$ is the intersection $\mathbb{B}_{\Psi}\cap\mathcal{S}$; every non-scalar Hermitian element has $B^2<0$ and is therefore Radial. The characteristic polynomial is $X^2-2q_tX+q_t^2-\lVert\vec q'\rVert^2$, with real roots $q_t\pm\lVert\vec q'\rVert$ for $\vec q'\neq0$.

### The Anti-Hermitian Subspace

An element of the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ has the form

$$
\tilde Q=iq_t'e_t+\vec q,\qquad q_t'\in\mathbb{R},\quad \vec q=(q_x,q_y,q_z)\in\mathbb{R}^3 ,
$$

that is, purely imaginary scalar part and real vector part. Then

$$
B^2=q_x^2+q_y^2+q_z^2=\lVert\vec q\rVert^2 ,
$$

a sum of squares of real numbers. It is real and non-negative, and it vanishes if and only if $\vec q=0$. Hence

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{\Phi})
\iff \tilde Q\in i\mathbb{R}e_t .
$$

On $\mathbb{B}_{\Phi}$ the discriminant is $B=\pm\lVert\vec q\rVert$, real for nonzero $\vec q$. The imaginary scalar line $i\mathbb{R}e_t$ is the intersection $\mathbb{B}_{\Phi}\cap\mathcal{S}$; every non-scalar anti-Hermitian element has $B^2>0$ and is therefore Radial. The characteristic polynomial is $X^2-2iq_t'X-q_t'^2+\lVert\vec q\rVert^2$, with purely imaginary roots $i(q_t'\pm\lVert\vec q\rVert)$ for $\vec q\neq0$. Thus the two real forms of Hermitian conjugation meet the discriminant cone only in their scalar lines, with opposite signs of $B^2$ on their non-scalar parts.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes identically, so

$$
B^2(\tilde Q)=0,\qquad B(\tilde Q)=0\qquad\text{for every }\tilde Q\in\mathbb{B}_C .
$$

The whole centre lies in the discriminant cone $\mathcal{S}$, and it is the union of all complex scalar lines $\mathbb{C}e_t$. Every scalar element is Non-Radial in the sense of $B=0$; it is nevertheless semisimple, with characteristic and minimal polynomial $X-Q_t$ and single eigenvalue $Q_t$. The scalar lines cut out on the two real forms are the two real lines $\mathbb{R}e_t\subset\mathbb{B}_{\Psi}$ and $i\mathbb{R}e_t\subset\mathbb{B}_{\Phi}$.

### The Vector Subspace

The vector subspace is the kernel of the scalar part,

$$
\mathbb{B}_V=\{\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z:Q_k\in\mathbb{C}\},
$$

of complex dimension three. On it

$$
B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2=\mathcal{B}(\iota(\vec Q),\iota(\vec Q)),
$$

where $\iota(\vec Q)=(Q_x,Q_y,Q_z)\in\mathbb{C}^{3}$ and $\mathcal{B}$ is the standard symmetric bilinear form on $\mathbb{C}^{3}$; this is the reading developed in *The Reading in $\mathbb{C}^{3}$* above and in *The Biquaternion Discriminant and the Bilinear Form on $\mathbb{C}^{3}$*. The discriminant square is therefore the quadratic form of $\mathcal{B}$ on $\mathbb{C}^{3}$, homogeneous of degree two in the coordinates; $B=\pm\sqrt{Q_x^2+Q_y^2+Q_z^2}$ with the branch changing sign under $\vec Q\mapsto-\vec Q$. Its zero set on $\mathbb{B}_V$ is the isotropic cone

$$
\mathcal{S}\cap\mathbb{B}_V=\{\vec Q:Q_x^2+Q_y^2+Q_z^2=0\}=\iota^{-1}(\mathcal{C}),
$$

the union of the origin and the nonzero isotropic vectors; it has complex dimension two and projectivises to the smooth conic $\mathbb{CP}^{1}$ in $\mathbb{CP}^{2}$. Off the cone the spectrum is the pair $\pm iB$ of nonzero opposite eigenvalues; on the cone the characteristic polynomial is $X^2$, and every nonzero vector of the cone is square-zero, $\vec Q^2=-B^2e_t=0$. Thus $B$ is the obstruction to the pure vector being nilpotent.

### The Quaternion Subspace

The quaternion subspace is the real quaternion algebra

$$
\mathbb{B}_H=\{q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z:q_t,q_x,q_y,q_z\in\mathbb{R}\}.
$$

Writing $\vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$ and $\lVert\vec q\rVert^2=q_x^2+q_y^2+q_z^2$, the discriminant square is

$$
B^2=\lVert\vec q\rVert^2\ge0 ,
$$

the ordinary positive-definite Euclidean quadratic form on the real vector part $\mathbb{R}^{3}$. Choosing the non-negative branch $B=\lVert\vec q\rVert$, it vanishes exactly when $\vec q=0$:

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_H)
\iff \tilde Q\in\mathbb{R}e_t .
$$

Thus the discriminant cone meets $\mathbb{B}_H$ in the real scalar line; every non-scalar quaternion is Radial, with $B^2>0$ and characteristic polynomial $X^2-2q_tX+q_t^2+\lVert\vec q\rVert^2$, whose roots $q_t\pm i\lVert\vec q\rVert$ form a complex-conjugate pair. The positive definiteness over $\mathbb{R}$ is the reason the isotropic cone of $\mathbb{C}^{3}$ has no nonzero real point: $\mathcal{S}\cap\mathbb{B}_H=\mathbb{R}e_t$.

### The Anti-Quaternion Subspace

The anti-quaternion subspace is $i\mathbb{B}_H$:

$$
\mathbb{B}_{iH}=\{i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z):q_t',q_x',q_y',q_z'\in\mathbb{R}\}.
$$

Writing $\vec q'=q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z$ and $\lVert\vec q'\rVert^2=q_x'^2+q_y'^2+q_z'^2$, all four coordinates are purely imaginary, so

$$
B^2=Q_x^2+Q_y^2+Q_z^2=-\bigl(q_x'^2+q_y'^2+q_z'^2\bigr)=-\lVert\vec q'\rVert^2\le0 .
$$

Choosing $B=\pm i\lVert\vec q'\rVert$, the discriminant is purely imaginary and vanishes exactly when $\vec q'=0$:

$$
B(\tilde Q)=0\quad(\tilde Q\in\mathbb{B}_{iH})
\iff \tilde Q\in i\mathbb{R}e_t .
$$

Thus the discriminant cone meets $\mathbb{B}_{iH}$ in the imaginary scalar line; every non-scalar anti-quaternion is Radial, with $B^2<0$ and characteristic polynomial

$$
X^2-2iq_t'X-q_t'^2-\lVert\vec q'\rVert^2,
$$

whose roots $iq_t'\pm iB$ are the two distinct values $iq_t'\pm\lVert\vec q'\rVert$ (with the sign of the branch interchanging them). Together with the quaternion subspace, this gives the two opposite signs of $B^2$ on the two real three-dimensional vector parts.

## Matrix Readings

Let $\mathsf M_2(\tilde Q)$ be the Pauli $2\times2$ image of the algebra. The two eigenvalues of the matrix are the roots of the characteristic polynomial, hence $Q_t\pm iB$. In the $4\times4$ Pauli representation the left and right matrices are $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and $R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$; each of the two eigenvalues $Q_t\pm iB$ occurs with multiplicity two. The vanishing of $B$ is therefore read in every faithful matrix representation as the coincidence of the two eigenvalues, and its non-vanishing as their separation. The discriminant is a coordinate invariant: it is the same in the axis-free, the compressed Pauli $2\times2$ and the Pauli $4\times4$ representations.

## Summary

The discriminant of $\tilde Q=Q_te_t+\vec Q$ is a complex square root of

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

equivalently $\vec Q^2=-B^2e_t$. It depends only on the vector part, is homogeneous of degree two, and vanishes exactly when the vector part is isotropic. The characteristic polynomial is $X^2-2Q_tX+Q_t^2+B^2$, with discriminant $-4B^2$ and eigenvalues $Q_t\pm iB$; thus $B$ is the half-separation of the spectrum and $B=0$ is the repeated-eigenvalue case. On the centre $B=0$ identically; on the vector subspace its zero set is the isotropic cone; on the Hermitian and quaternion subspaces it is the real scalar line, and on the anti-Hermitian and anti-quaternion subspaces the imaginary scalar line.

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

- [The Biquaternion Discriminant and the Bilinear Form on $\mathbb{C}^{3}$](the-biquaternion-discriminant-and-the-bilinear-form-on-c3.html), for the dictionary with the bilinear form on $\mathbb{C}^{3}$.
- [The Isotropic Cone of the Bilinear Form on $\mathbb{C}^{3}$](the-isotropic-cone-of-the-bilinear-form-on-c3.html), for the cone of $B^2$ on the vector part.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c3.html), for the form $\mathcal B$.
- [Radial Elements in the Biquaternion Algebra](radial-elements-in-the-biquaternion-algebra.html), for the case $B\neq0$.
- [Non-Radial Elements in the Biquaternion Algebra](non-radial-elements-in-the-biquaternion-algebra.html), for the case $B=0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms on which $B$ is purely imaginary and real.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the other pair of remarkable subspaces.
