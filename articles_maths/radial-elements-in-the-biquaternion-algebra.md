# __Radial Elements in the Biquaternion Algebra__

## Introduction

An element of the biquaternion algebra is **Radial** when its discriminant does not vanish. The discriminant $B$ is the square root of

$$
B^2=Q_x^2+Q_y^2+Q_z^2,
$$

introduced in *The Discriminant $B$ of the Biquaternion Algebra*. The present article studies the Radial case $B\neq0$ using this quantity alone: the criterion in terms of the characteristic polynomial and the minimal polynomial, the spectral decomposition, the parametrisation of the Radial set, the six remarkable subspaces, and the matrix readings.

The complementary case is *Non-Radial Elements in the Biquaternion Algebra*. The algebra and its conventions are *The Plain Bilinear Product*; the subspaces are *The Hermitian Subspace and the Anti-Hermitian Subspace*, *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, unit $e_t$, $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically. An element is

$$
\tilde Q=Q_te_t+\vec Q,\qquad \vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
$$

with $Q_t,Q_x,Q_y,Q_z\in\mathbb{C}$, and $\tilde Q^{\natural}=Q_t-\vec Q$. The discriminant is $B^2=Q_x^2+Q_y^2+Q_z^2$, so that $\vec Q^2=-B^2e_t$. The characteristic polynomial is $p_{\tilde Q}(X)=X^2-2Q_tX+Q_t^2+B^2$, with discriminant $-4B^2$ and roots $Q_t\pm iB$; the letter $B$ denotes either of the two square roots of $B^2$, and all statements below use only $B\neq0$.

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
4. the characteristic polynomial $p_{\tilde Q}$ has discriminant $-4B^2\neq0$;
5. the characteristic polynomial has two distinct roots, $Q_t+iB$ and $Q_t-iB$;
6. the minimal polynomial of $\tilde Q$ is $p_{\tilde Q}$ and is squarefree;
7. the left multiplication $L_{\tilde Q}$ is diagonalisable over $\mathbb{C}$;
8. $\tilde Q$ admits a two-term spectral decomposition with distinct eigenvalues.

*Proof.* $(1)\iff(2)$: this is the definition of Radial.

$(2)\iff(3)$: the complex numbers $B$ and $B^2$ vanish together.

$(3)\iff(4)\iff(5)$: the discriminant of $p_{\tilde Q}$ is $-4B^2$, and a quadratic polynomial over $\mathbb{C}$ has distinct roots exactly when its discriminant is non-zero. Its roots are $Q_t\pm iB$, distinct exactly when $B\neq0$.

$(5)\iff(6)$: $B\neq0$ makes $\vec Q\neq0$, so $\tilde Q$ is not scalar, and therefore its minimal polynomial has degree two. Since it divides the characteristic polynomial, which also has degree two, the two polynomials coincide. It is squarefree because its two roots are distinct.

$(6)\iff(7)$: the left regular representation is faithful, so $\tilde Q$ and $L_{\tilde Q}$ have the same minimal polynomial. A complex matrix is diagonalisable exactly when its minimal polynomial is squarefree.

$(5)\implies(8)$: the construction of the next section gives the two-term decomposition, and the two projection identities give uniqueness.

$(8)\implies(2)$: a decomposition $\tilde Q=\lambda_+P_++\lambda_-P_-$ with $\lambda_+\neq\lambda_-$ forces the characteristic polynomial to have the two distinct roots $\lambda_+,\lambda_-$, hence discriminant non-zero, hence $B\neq0$. ∎

**Corollary (the vector part).** An element with $B\neq0$ has $\vec Q\neq0$ and $\vec Q^2\neq0$. Conversely a nonzero vector part with $\vec Q^2\neq0$ gives $B\neq0$. Thus the Radial set is the complement in $\mathbb{B}$ of the discriminant cone $\mathcal{S}=\{B=0\}$:

$$
\mathbb{B}\setminus\mathcal{S}=\{\tilde Q\in\mathbb{B}:B\neq0\}.
$$

## The Spectral Decomposition

**Theorem (the spectral projectors).** Let $B\neq0$, fix one square root $B$ of $B^2$, and put

$$
Z=-\frac{i}{B}\vec Q,\qquad
P_\pm=\frac{e_t\pm Z}{2},\qquad
\lambda_\pm=Q_t\pm iB .
$$

Then $Z$ is a pure vector with $Z^2=e_t$, the elements $P_\pm$ satisfy

$$
P_\pm^2=P_\pm,\qquad P_+P_-=P_-P_+=0,\qquad P_++P_-=e_t,
$$

with $P_\pm\neq0$, and

$$
\tilde Q\tilde P_\pm=\lambda_\pm P_\pm,\qquad
\tilde Q=\lambda_+P_++\lambda_-P_- .
$$

*Proof.* Since $\vec Q^2=-B^2e_t$ and $B\neq0$,

$$
Z^2=\frac{(-i)^2}{B^2}\vec Q^2=\frac{-1}{B^2}(-B^2e_t)=e_t .
$$

Consequently

$$
P_\pm^2=\frac{e_t\pm2Z+Z^2}{4}=\frac{e_t\pm Z}{2}=P_\pm,\qquad
P_+P_-=\frac{e_t-Z^2}{4}=0,
$$

and the sum is $e_t$. The elements $P_\pm$ are not zero because $Z$ has zero scalar part, so $Z\neq\pm e_t$. Finally $\vec Q=-iBZ$, so $\vec QZ=(-iB)Z^2=-iBe_t$ and

$$
\tilde QP_+=\frac{(Q_te_t+\vec Q)(e_t+Z)}{2}
=\frac{(Q_t-iB)(e_t+Z)}{2}
=\lambda_+P_+ .
$$

The computation with $P_-$ is identical. Adding the two identities multiplied by the corresponding eigenvalues gives the decomposition. ∎

**Corollary (Lagrange form and uniqueness).** The projectors are

$$
P_\pm=\frac{\tilde Q-\lambda_\mp e_t}{\lambda_\pm-\lambda_\mp},
\qquad
P_+=\frac{\tilde Q-\lambda_-e_t}{2iB},\quad
P_-=\frac{\lambda_+e_t-\tilde Q}{2iB}.
$$

They are the unique spectral projectors attached to $\tilde Q$.

*Proof.* Substituting $\tilde Q=Q_te_t+\vec Q$ gives $\tilde Q-\lambda_-e_t=\vec Q+iBe_t=iB(e_t+Z)$ and similarly for the other sign, hence the formulas. For uniqueness, if $\tilde Q=\mu_+E_++\mu_-E_-$ is another two-term decomposition with distinct $\mu_\pm$, then multiplying by $E_+$ and using $E_+^2=E_+$ gives $(\tilde Q-\mu_-e_t)E_+=(\mu_+-\mu_-)E_+$, hence $E_+=(\tilde Q-\mu_-e_t)/(\mu_+-\mu_-)$; the same with the signs exchanged gives $E_-$. The roots must be the two roots $\lambda_\pm$, so $E_\pm=P_\pm$. ∎

**Corollary (eigenvectors).** For each sign, the set

$$
\ker(L_{\tilde Q}-\lambda_\pm)=\{X\in\mathbb{B}:(\tilde Q-\lambda_\pm e_t)X=0\}
$$

equals $P_\pm\mathbb{B}$, and it is a right ideal of complex dimension two. Thus each of the two eigenvalues has multiplicity two as an eigenvalue of $L_{\tilde Q}$.

*Proof.* Since $\tilde Q-\lambda_+=iB(Z-e_t)=-2iBP_-$, the equation $(\tilde Q-\lambda_+)X=0$ is $P_-X=0$, which is $X=P_+X$ by $P_++P_-=e_t$. Hence $X\in P_+\mathbb{B}$. The same computation with the signs exchanged gives the other eigenspace. The right ideal $P_+\mathbb{B}$ has complex dimension two because $P_+$ is a non-trivial projector. ∎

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

The Radial condition $B\neq0$ is read on each of the six remarkable subspaces, in the order of the three complementary pairs: the Hermitian pair, the centre--vector pair and the quaternion pair. On the four real forms the condition reduces to non-scalarity; on the centre it is empty; on the vector subspace it is the complement of the isotropic cone.

### The Hermitian Subspace

An element of $\mathbb{B}_{\Psi}$ is

$$
\tilde Q=q_te_t+i\vec q',\qquad q_t\in\mathbb{R},\quad \vec q'\in\mathbb{R}^3 .
$$

Its discriminant square is $B^2=-\lVert\vec q'\rVert^2$, which is real and non-positive. Hence it is Radial exactly when $\vec q'\neq0$, that is exactly when $\tilde Q$ is not a real scalar. Choosing $B=i\lVert\vec q'\rVert$, the spectrum is

$$
\lambda_\pm=q_t\pm\lVert\vec q'\rVert,
$$

a pair of distinct real numbers. Thus the Radial Hermitian elements are the non-scalar Hermitian elements, and their two eigenvalues are real and distinct. The Radial set meets $\mathbb{B}_{\Psi}$ in $\mathbb{B}_{\Psi}\setminus\mathbb{R}e_t$.

For the branch $B=i\lVert\vec q'\rVert$ the spectral projectors are

$$
Z=-\frac{i\vec q'}{\lVert\vec q'\rVert},\qquad
P_\pm=\frac{e_t\pm Z}{2}\in\mathbb{B}_{\Psi},
$$

and choosing the other branch replaces $Z$ by $-Z$ and interchanges the two labels. Here $Z^2=e_t$ and $Z$ lies in the imaginary vector triple of $\mathbb{B}_{\Psi}$.

### The Anti-Hermitian Subspace

An element of $\mathbb{B}_{\Phi}$ is

$$
\tilde Q=iq'_te_t+\vec q,\qquad q'_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3 .
$$

Its discriminant square is $B^2=\lVert\vec q\rVert^2$, a real non-negative number, so it is Radial exactly when $\vec q\neq0$, again exactly when $\tilde Q$ is not a scalar element of its real form. Choosing $B=\lVert\vec q\rVert$, the spectrum is

$$
\lambda_\pm=i(q'_t\pm\lVert\vec q\rVert),
$$

a pair of distinct purely imaginary numbers. Thus the Radial anti-Hermitian elements are the non-scalar anti-Hermitian elements, and their two eigenvalues are purely imaginary and distinct. The Radial set meets $\mathbb{B}_{\Phi}$ in $\mathbb{B}_{\Phi}\setminus i\mathbb{R}e_t$.

With the same branch, $Z=-i\vec q/\lVert\vec q\rVert$ satisfies $Z^2=e_t$ and the projectors $P_\pm=(e_t\pm Z)/2$ are the spectral projectors of $\tilde Q$; they lie in the Hermitian subspace $\mathbb{B}_{\Psi}$, as the spectral idempotents of an anti-Hermitian element do. Choosing the other branch replaces $Z$ by $-Z$ and interchanges the labels.

### The Centre Subspace

The centre subspace is

$$
\mathbb{B}_C=\mathbb{C}e_t=\{\tilde Q=Q_te_t:Q_t\in\mathbb{C}\}.
$$

Its vector part vanishes, so $B^2(\tilde Q)=0$ and $B(\tilde Q)=0$ for every $\tilde Q\in\mathbb{B}_C$. The centre contains no Radial element:

$$
\mathbb{B}_C\cap\{\tilde Q\in\mathbb{B}:B\neq0\}=\varnothing .
$$

Every scalar element is semisimple with characteristic and minimal polynomial $X-Q_t$ and single eigenvalue $Q_t$; its failure to be Radial is the coalescence of a single eigenvalue with itself, not a defect of diagonalisability. In the language of the discriminant cone, the whole centre is the scalar part of $\mathcal{S}$.

### The Vector Subspace

An element of the vector subspace is

$$
\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}_V,\qquad Q_k\in\mathbb{C}.
$$

On it $B^2=Q_x^2+Q_y^2+Q_z^2$ is the isotropic quadratic form of the standard bilinear form on $\mathbb{C}^{3}$ under the coordinate identification $\iota(\vec Q)=(Q_x,Q_y,Q_z)$. Hence $\tilde Q$ is Radial exactly when

$$
Q_x^2+Q_y^2+Q_z^2\neq0,
$$

that is, exactly when its image lies off the isotropic cone $\mathcal{C}$ of $\mathbb{C}^{3}$:

$$
\{\tilde Q\in\mathbb{B}_V:B\neq0\}
=\mathbb{B}_V\setminus\iota^{-1}(\mathcal{C}).
$$

The origin lies on $\mathcal{C}$ and is Non-Radial. For a Radial vector the scalar part is zero, $B\neq0$, and the spectrum is the opposite pair $\lambda_\pm=\pm iB$. The spectral projectors are again $P_\pm=(e_t\pm Z)/2$ with $Z=-i\vec Q/B$ satisfying $Z^2=e_t$; now $Z$ is a pure vector proportional to $\vec Q$. In the direction form, every Radial pure vector is uniquely $\vec Q=B\vec\zeta$ with $\zeta_x^2+\zeta_y^2+\zeta_z^2=1$; a Non-Radial nonzero pure vector has $\vec Q^2=0$ and is nilpotent, as in *Non-Radial Elements in the Biquaternion Algebra*.

### The Quaternion Subspace

An element of the quaternion subspace is an ordinary real quaternion

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z,\qquad q_t,q_x,q_y,q_z\in\mathbb{R}.
$$

Writing $\vec q=q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, its discriminant square is

$$
B^2=\lVert\vec q\rVert^2\ge0 ,
$$

the positive-definite Euclidean form on the real vector part. It is Radial exactly when $\vec q\neq0$, i.e. exactly when $\tilde Q$ is not a real scalar. Choosing the non-negative branch $B=\lVert\vec q\rVert$, the spectrum is the complex-conjugate pair

$$
\lambda_\pm=q_t\pm i\lVert\vec q\rVert,
$$

which is non-real and distinct for every Radial quaternion. The spectral projectors are $P_\pm=(e_t\pm Z)/2$ with

$$
Z=-\frac{i\vec q}{\lVert\vec q\rVert},\qquad Z^2=e_t ,
$$

and they lie in $\mathbb{B}_{\Psi}$. The Radial set meets $\mathbb{B}_H$ in $\mathbb{B}_H\setminus\mathbb{R}e_t$.

### The Anti-Quaternion Subspace

An element of the anti-quaternion subspace is

$$
\tilde Q=i(q_t'e_t+q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z),\qquad q_t',q_x',q_y',q_z'\in\mathbb{R}.
$$

Writing $\vec q'=q_x'\vec e_x+q_y'\vec e_y+q_z'\vec e_z$, its discriminant square is

$$
B^2=-\lVert\vec q'\rVert^2\le0 ,
$$

the negative-definite form on the real vector part. It is Radial exactly when $\vec q'\neq0$, i.e. exactly when $\tilde Q$ is not an imaginary scalar. Choosing $B=i\lVert\vec q'\rVert$, the spectrum is

$$
\lambda_\pm=iq_t'\pm iB=iq_t'\mp\lVert\vec q'\rVert,
$$

that is the two values $iq_t'\pm\lVert\vec q'\rVert$; they are distinct and differ by $2\lVert\vec q'\rVert$ in the real direction, with common imaginary part $q_t'$. The spectral projectors are again $P_\pm=(e_t\pm Z)/2$ with

$$
Z=-\frac{i\vec q'}{\lVert\vec q'\rVert},\qquad Z^2=e_t ,
$$

which lie in $\mathbb{B}_{\Psi}$. The Radial set meets $\mathbb{B}_{iH}$ in $\mathbb{B}_{iH}\setminus i\mathbb{R}e_t$.

Thus the four real forms meet the Radial set in their non-scalar parts, the centre meets it in nothing, and the vector subspace meets it in the complement of the isotropic cone.

## Matrix Readings

In the Pauli $2\times2$ representation $\mathsf M_2(\tilde Q)$ the characteristic polynomial is the same $X^2-2Q_tX+Q_t^2+B^2$. Hence $B\neq0$ means that $\mathsf M_2(\tilde Q)$ has two distinct eigenvalues $Q_t\pm iB$ and is diagonalisable. Its spectral projectors are the matrices $\mathsf M_2(P_\pm)$, which satisfy the same identities and are the Lagrange projectors

$$
\mathsf M_2(P_\pm)=\frac{\mathsf M_2(\tilde Q)-\lambda_\mp\mathrm I_2}{\lambda_\pm-\lambda_\mp}.
$$

In the $4\times4$ Pauli representation the left matrix $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and the right matrix $R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$ each have the two distinct eigenvalues $Q_t\pm iB$, each with multiplicity two, and each is diagonalisable. The condition is invariant under the choice of representation: the axis-free representation has the same two distinct eigenvalues.

## Radiality and Products

The condition $B\neq0$ is not preserved by multiplication in either direction.

- The two Radial factors $e_t+\vec e_x$ and $e_t-\vec e_x$ have $B^2=1$, while their product $2e_t$ has $B^2=0$.
- The two Non-Radial factors $\vec e_x+i\vec e_y$ and $\vec e_x-i\vec e_y$ have $B=0$, while their product is $-2e_t-2i\vec e_z$, with vector part $-2i\vec e_z$ and $B^2=-4\neq0$.

Thus the Radial set is not a multiplicative subset of $\mathbb{B}$; it is a condition on the vector part of each element separately.

## Summary

An element is Radial exactly when $B\neq0$, equivalently $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$, equivalently $\vec Q^2\neq0$. In that case the characteristic polynomial is $X^2-2Q_tX+Q_t^2+B^2$, with discriminant $-4B^2$ and two distinct roots $Q_t\pm iB$; the minimal polynomial equals the characteristic polynomial and is squarefree, so left multiplication is diagonalisable. The spectral projectors are

$$
P_\pm=\frac{e_t\pm Z}{2},\qquad Z=-\frac{i}{B}\vec Q,\qquad Z^2=e_t,
$$

and $\tilde Q=(Q_t+iB)P_++(Q_t-iB)P_-$. Every Radial element is uniquely $Q_te_t+B\vec\zeta$ with $B\neq0$ and $\zeta_x^2+\zeta_y^2+\zeta_z^2=1$. On $\mathbb{B}_{\Psi}$ the Radial condition is non-scalarity and gives two distinct real eigenvalues; on $\mathbb{B}_{\Phi}$ it is non-scalarity and gives two distinct purely imaginary eigenvalues. The centre contains no Radial element; on $\mathbb{B}_V$ the Radial set is the complement of the isotropic cone, with spectrum $\pm iB$; on $\mathbb{B}_H$ and $\mathbb{B}_{iH}$ the Radial condition is non-scalarity again, with spectra $q_t\pm i\lVert\vec q\rVert$ and $iq_t'\pm\lVert\vec q'\rVert$ respectively.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+\vec Q$ | an element |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the discriminant square |
| $B\neq0$ | the Radial condition |
| $\mathcal{S}=\{B=0\}$ | the discriminant cone |
| $\lambda_\pm=Q_t\pm iB$ | the two distinct eigenvalues |
| $Z=-i\vec Q/B$ | the pure vector with $Z^2=e_t$ |
| $P_\pm=(e_t\pm Z)/2$ | the spectral projectors |
| $\vec\zeta=\vec Q/B$ | the direction, $\zeta_x^2+\zeta_y^2+\zeta_z^2=1$ |

## Further Reading

- [The Discriminant $B$ of the Biquaternion Algebra](the-discriminant-b-of-the-biquaternion-algebra.html), for the definition of $B$ and its zero set.
- [Non-Radial Elements in the Biquaternion Algebra](non-radial-elements-in-the-biquaternion-algebra.html), for the complementary case $B=0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two real forms and their spectra.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the scalar--vector decomposition.
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the other pair of remarkable subspaces.
