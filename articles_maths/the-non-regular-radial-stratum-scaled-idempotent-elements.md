# __The Non-Regular Radial Stratum: Scaled Idempotent Elements__

## Introduction

This is stratum $01$ of the four-stratum arrangement of the two quadratic conditions

$$
\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,\qquad B^2=Q_x^2+Q_y^2+Q_z^2,
$$

the stratum on which the quaternionic norm vanishes and the vector square does not. It is the difference of the null cone and the non-radial cone,

$$
\Sigma_{01}=\mathcal{N}\setminus\mathcal S,
$$

and it is one of the two **mixed** strata: the two strata on which the norm problem and the spectral problem give different answers. The vocabulary, the two cones and the naming convention are those of *Regularity and Non-Regularity in the Biquaternion Algebra* and *The Spectrum of a Biquaternion*. The opposite corner $\Sigma_{00}$ is treated in *The Non-Regular Non-Radial Stratum: Nilpotent Elements*.

Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$; the conjugation is ${}^{\natural}$; the quaternionic norm is $\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q$, central; and the product is the plain product unless stated otherwise. The null cone is $\mathcal{N}=\{N=0\}$; the non-radial cone is $\mathcal S=\{B^2=0\}$; **Radial** means $B^2\neq0$.

**The name.** The elements of the stratum are the non-zero complex multiples $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ of the non-trivial idempotents, so the stratum is the *idempotent line*: it contains the idempotents and also their scalings, which satisfy $\tilde Q^2=\digamma_{\mathrm{scl}}\tilde Q$ rather than $\tilde Q^2=\tilde Q$. The name is exact up to one potency. Each element is idempotent at exactly one potency, $\digamma_{\mathrm{ptc}}=1/(2Q_t)$, equivalently at the one coefficient $\digamma_{\mathrm{scl}}=2Q_t$, where it equals its own $\tilde\Pi_{\mathrm{id}}$, and at no other. That is the word of the title: the stratum is the set of **scaled idempotents**, the non-zero complex multiples of the non-trivial idempotents, and the word *non-trivial* is what keeps the scalar multiples of $e_t$, which lie in $\Sigma_{10}$, out of it. The four names of the arrangement are defined and compared in *The Regular Radial Stratum: Apotent Elements*, §*The Name: Potent and Apotent*.

## Definition and Characterisation

**Definition.** The stratum $\Sigma_{01}$ is

$$
\Sigma_{01}=\{N=0,\ B^2\neq0\}=\{Q_t^2+B^2=0,\ B^2\neq0\}.
$$

**Theorem (five descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q\in\Sigma_{01}$;

(ii) $\langle\tilde Q\rangle_{\natural}=0$ and $Q_t\neq0$;

(iii) $\tilde Q^2=2Q_t\tilde Q$ with $Q_t\neq0$;

(iv) $\tilde Q=\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}\in\mathbb{C}^\times$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent;

(v) the spectrum of $\tilde Q$ is $\{\lambda,0\}$ with $\lambda\neq0$.

*Proof.* (i) $\iff$ (ii): on $\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2=0$, one has $B^2=-Q_t^2$, so $B^2\neq0$ exactly when $Q_t\neq0$.

(ii) $\iff$ (iii): the identity $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$, with $B^2=-Q_t^2$, gives $\tilde Q^2=2Q_t^2e_t+2Q_t\vec Q=2Q_t\tilde Q$. Conversely, $\tilde Q^2=2Q_t\tilde Q$ with $Q_t\neq0$ compares central parts and gives $Q_t^2-B^2=2Q_t^2$, hence $B^2=-Q_t^2\neq0$ and $\langle\tilde Q\rangle_{\natural}=0$.

(ii) $\iff$ (iv): put $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$; then $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ is (iii), and $\tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}$ because $\tilde Q\neq0$ and $B^2\neq0$. Conversely, a non-trivial idempotent has scalar part $\tfrac12$: writing $\tilde\Pi_{\mathrm{id}}=p e_t+\vec\Pi$ with $\vec\Pi\neq0$, the equation $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ gives $2p\vec\Pi=\vec\Pi$, hence $p=\tfrac12$; then $B^2(\tilde\Pi_{\mathrm{id}})=-\tfrac14$ and $\langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0$. So $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ has $\langle\tilde Q\rangle_{\natural}=0$ and $B^2=-\digamma_{\mathrm{scl}}^2/4\neq0$.

(ii) $\iff$ (v): the characteristic polynomial is $X^2-2Q_tX+N$. When $\langle\tilde Q\rangle_{\natural}=0$ it is $X(X-2Q_t)$, so the spectrum is $\{0,2Q_t\}$, and exactly one eigenvalue is zero exactly when $Q_t\neq0$.

**Corollary (a positive characterisation).** The stratum is the set of non-zero complex multiples of non-trivial idempotents:

$$
\Sigma_{01}=\{\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}\ :\ \digamma_{\mathrm{scl}}\in\mathbb{C}^\times,\ \tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},\ \tilde\Pi_{\mathrm{id}}\neq0,e_t\}.
$$

The scalar is fixed by the element: $\digamma_{\mathrm{scl}}=2Q_t$ and $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$. So the description is a bijection, not merely a parametrisation.

**Corollary (spectral character).** The stratum is characterised by the spectrum alone: it is the set of elements whose spectrum is $\{\lambda,0\}$ with $\lambda\neq0$.

**The scalar part is non-zero.** On $\Sigma_{01}$ one has $Q_t^2=-B^2\neq0$, so $Q_t\neq0$; this is what separates the stratum from the nilpotent stratum $\Sigma_{00}$, where $Q_t=0$ and $B^2=0$. The scalar part is not an extra hypothesis: on the null cone it *is* the Radiality condition. The same scalar part separates the semisimple case from the defective one throughout the arrangement: the idempotent has $Q_t\neq0$, the nilpotent has $Q_t=0$.

**The unique coefficient and the normal form.** For $\tilde Q\in\Sigma_{01}$ put

$$
\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad \digamma_{\mathrm{scl}}=2Q_t\in\mathbb{C}^\times,
$$

and the definitions give $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ from $\tilde Q^2=2Q_t\tilde Q$, with scalar part $\tfrac12$. The coefficient of the shape is therefore fixed by the element and equals twice the scalar part:

$$
\boxed{\ \tilde Q=\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}=(2Q_t)\,\tilde\Pi_{\mathrm{id}},\qquad \digamma_{\mathrm{scl}}=2Q_t\in\mathbb{C}^\times,\qquad \tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{\digamma_{\mathrm{scl}}},\ }
$$

so that $(\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})\mapsto\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ is a bijection $\mathbb{C}^\times\times\{\text{non-trivial idempotents}\}\to\Sigma_{01}$, not merely a parametrisation.

**Remark (coefficient against potency).** The reciprocal $\digamma_{\mathrm{ptc}}=1/(2Q_t)$ is the *potency*, the scalar at which $\tilde Q$ equals its own idempotent; it is not the coefficient. The coefficient of the shape is $\digamma_{\mathrm{scl}}=2Q_t$, and it is the one written $\digamma_{\mathrm{scl}}$ throughout this article. Both are read off the element, and neither is free.

## Geometry

**Theorem (an open subset of the null cone).** $\Sigma_{01}=\mathcal{N}\setminus\Sigma_{00}$ is a Zariski-open subset of the null cone, of complex dimension $3$ and real dimension $6$. It is smooth, connected, and not closed in $\mathbb{B}$; its closure is $\mathcal{N}$, and the boundary it loses is exactly $\Sigma_{00}$.

*Proof.* In $\mathcal{N}$ one has $B^2=-Q_t^2$, so $B^2=0$ is equivalent to $Q_t=0$, which is $\Sigma_{00}$. Hence $\Sigma_{01}=\mathcal{N}\setminus\{Q_t=0\}$ is Zariski-open in $\mathcal{N}$. The null cone is cut out by $\langle\tilde Q\rangle_{\natural}=0$, whose gradient $2\tilde Q$ does not vanish off the origin; the origin lies in $\Sigma_{00}$, so every point of $\Sigma_{01}$ is smooth. Its dimension is that of $\mathcal{N}$, namely $4-1=3$ over $\mathbb{C}$, hence $6$ over $\mathbb{R}$. The closure of a non-empty open subset of the irreducible variety $\mathcal{N}$ is $\mathcal{N}$ itself.

**Remark (a cone with the apex removed).** The stratum is stable under every non-zero complex scalar and under no zero scalar: $0\cdot\tilde Q=0$ lies in $\Sigma_{00}$. It is a cone with its apex deleted, and the apex belongs to its closure.

**Remark (homogeneity).** The stratum is a single orbit of $\mathbb{C}^\times\times\mathbb{B}^\times$ acting by scaling and inner automorphisms, because the group of invertibles acts transitively on the non-trivial idempotents. Nothing in the stratum is distinguished from anything else except by the value of $\digamma_{\mathrm{scl}}$.

## Parametrisation

**The general parametrisation.** The map

$$
\mathbb{C}^\times\times\{\text{non-trivial idempotents}\}\longrightarrow\Sigma_{01},\qquad (\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})\mapsto \digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}
$$

is a bijection. The non-trivial idempotents are $\tilde\Pi_{\mathrm{id}}=(e_t+\tilde{Ζ})/2$ with $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$; writing $\tilde{Ζ}=\zeta\vec e$ for $\zeta\in\mathbb{C}^3$, the root equation is

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2=1,
$$

a smooth affine quadric of complex dimension $2$. Deleting the two roots $\pm e_t$ and multiplying by $\mathbb{C}^\times$ gives complex dimension $1+2=3$ and real dimension $2+4=6$.

**The normal form through the root.** Divide by the scalar part. Since $B^2=-Q_t^2$, the pure vector

$$
\vec w=\frac{\vec Q}{Q_t}=\vec{Ζ}
$$

is the root attached to the idempotent, and it satisfies $\vec w^2=e_t$: a pure vector has $\vec w^2=-(\vec w\cdot\vec w)e_t$, so the root equation is the single complex equation $\vec w\cdot\vec w=-1$. Dividing the element by its scalar part gives the compact normal form

$$
\boxed{\ \tilde Q=Q_t\bigl(e_t+\vec w\bigr),\qquad Q_t\in\mathbb{C}^\times,\quad \vec w\in\mathbb{B}_{V},\quad \vec w^2=e_t,\ }
$$

and the idempotent is

$$
\tilde\Pi_{\mathrm{id}}=\tfrac12\bigl(e_t+\vec w\bigr),
$$

the halving map applied to the root of $+1$. The coefficient is the scalar part doubled, $\digamma_{\mathrm{scl}}=2Q_t$, and it is unique.

**The Hermitian family.** Take the root imaginary, $\vec w=i\vec u$ with $\vec u\in S^2\subset\mathbb{R}^3$; then $\vec w\cdot\vec w=-|\vec u|^2=-1$, so the root equation holds and

$$
\boxed{\ \tilde Q=Q_t\bigl(e_t+i\vec u\bigr)=\frac{\digamma_{\mathrm{scl}}}{2}\bigl(e_t+i\vec u\bigr),\qquad \digamma_{\mathrm{scl}}=2Q_t\in\mathbb{C}^\times,\quad \vec u\in S^2.\ }
$$

These are the Hermitian idempotents rescaled: the idempotent $\tfrac12(e_t+i\vec u)$ is the member $\tilde\Pi_{\mathrm{id},+}$ of the standard pair of the imaginary root $\vec{Ζ}=i\vec u$ of *The Square Roots of One and the Idempotents of the Biquaternion Algebra*. The unit quaternions act on $\vec u$ through $SO(3)$, so the family is a single orbit up to the coefficient. Two real parameters from $Q_t$ and two from the axis $\vec u$, hence **real dimension $4$**: a codimension-two subset of the stratum. When $Q_t\in\mathbb{R}^\times$, the family lies in the Hermitian subspace $\mathbb{B}_{\Psi}=q_te_t+i(q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z)$; for general $Q_t\in\mathbb{C}^\times$ the scalar part is complex and the vector part is $iQ_t\vec u$, so it need not lie in $\mathbb{B}_{\Psi}$.

**The non-Hermitian family.** Write the root as $\vec w=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$. Then

$$
\vec w\cdot\vec w=\bigl(|\vec\zeta|^2-|\vec\zeta'|^2\bigr)+2i\,\vec\zeta\cdot\vec\zeta',
$$

so the root equation $\vec w\cdot\vec w=-1$ is the pair of real conditions

$$
|\vec\zeta'|^2=|\vec\zeta|^2+1,\qquad \vec\zeta\perp\vec\zeta',
$$

and the stratum reads

$$
\boxed{\ \tilde Q=\frac{\digamma_{\mathrm{scl}}}{2}\bigl(e_t+\vec\zeta+i\vec\zeta'\bigr),\qquad \digamma_{\mathrm{scl}}\in\mathbb{C}^\times,\quad |\vec\zeta'|^2=|\vec\zeta|^2+1,\quad \vec\zeta\perp\vec\zeta'.\ }
$$

Two real parameters from the coefficient, three from $\vec\zeta$ and one from $\vec\zeta'$ on the circle $\sqrt{|\vec\zeta|^2+1}\,S^1$ inside the plane $\vec\zeta^\perp$: **real dimension $6$**, the full stratum. These are the generic scaled idempotents, and the Hermitian family is the slice $\vec\zeta=0$, on which the constraint $\vec\zeta\perp\vec\zeta'$ is vacuous and $\vec\zeta'$ ranges over the sphere $|\vec\zeta'|=1$ — which is why the generic count loses two dimensions there.

**The count.** Both descriptions count the same surface. The quadric $\{\vec w\in\mathbb{B}_{V}:\vec w\cdot\vec w=-1\}$ is smooth, of complex dimension $2$ and real dimension $4$, and multiplying by $Q_t\in\mathbb{C}^\times$ adds two real parameters: real dimension $6$, the dimension of the stratum. In the split $\vec w=\vec\zeta+i\vec\zeta'$ the four real parameters of the root are the three of $\vec\zeta$ and the one of the position of $\vec\zeta'$ on the circle of radius $\sqrt{|\vec\zeta|^2+1}$ perpendicular to $\vec\zeta$. The Hermitian slice $\vec\zeta=0$ drops the three parameters of $\vec\zeta$ and frees the direction of $\vec\zeta'$ from that circle to the whole sphere: a net loss of two, leaving real dimension $2$, the two-sphere of axes.

## The Elements

Let $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}\in\Sigma_{01}$, with $\digamma_{\mathrm{scl}}=2Q_t\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent.

**Spectrum and minimal polynomial.** The spectrum is $\{\digamma_{\mathrm{scl}},0\}$, with distinct roots, and the minimal polynomial is $X(X-\digamma_{\mathrm{scl}})$. The element is semisimple: its two spectral idempotents are

$$
e_+=\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad e_-=e_t-\tilde\Pi_{\mathrm{id}},
$$

with $\tilde Qe_+=\digamma_{\mathrm{scl}}\,e_+$, $\tilde Qe_-=0$, $e_+^2=e_+$, $e_-^2=e_-$, $e_+e_-=0$, $e_++e_-=e_t$.

**Adapted Peirce decomposition.** Relative to the pair $(e_+,e_-)$ the Peirce form is diagonal:

$$
e_+\tilde Qe_+=\digamma_{\mathrm{scl}}\,e_+,\qquad
e_+\tilde Qe_-=0,\qquad
e_-\tilde Qe_+=0,\qquad
e_-\tilde Qe_-=0.
$$

The decomposition is a two-term writing with one coefficient zero, not a one-term writing: $e_-$ is present and non-trivial, although its coefficient vanishes. It is unique, because the spectral idempotents of an element with distinct eigenvalues are unique. This is the exact contrast with $\Sigma_{00}\setminus\{0\}$, where no Peirce decomposition relative to $\tilde Q$ exists.

**The spectral decomposition.** The eigenvalues are $\lambda_+=\digamma_{\mathrm{scl}}=2Q_t$ and $\lambda_-=0$, distinct, and
$$
\tilde Q=\digamma_{\mathrm{scl}}\,e_++0\cdot e_-,\qquad e_+=\tilde\Pi_{\mathrm{id}},\quad e_-=\tilde\Pi_{\mathrm{id}}'.
$$
The writing has two terms with one coefficient vanishing: it is not the one-term writing $\digamma_{\mathrm{scl}}\,e_+$, because $e_-$ is present and non-trivial. It is unique. An eigenbasis exists, since $B^2\neq0$; the construction in full generality is in *The Eigenbasis of a Radial Biquaternion*, §*The Eigenbasis*, and its specialisation to $\Sigma_{11}$ is in *The Regular Radial Stratum: Apotent Elements*, §*The Eigenbasis, the Nilpotents, and the Peirce Corners*.

**Powers.** For $n\geq1$, $\tilde Q^n=\digamma_{\mathrm{scl}}^n e_+$, and the polynomial calculus reads $f(\tilde Q)=f(\digamma_{\mathrm{scl}})e_++f(0)e_-=f(\digamma_{\mathrm{scl}})\tilde\Pi_{\mathrm{id}}+f(0)\tilde\Pi_{\mathrm{id}}'$. There is no inverse, since $\langle\tilde Q\rangle_{\natural}=0$; the image of the eigenvalue map on the stratum is the set of pairs $(\digamma_{\mathrm{scl}},0)$ with $\digamma_{\mathrm{scl}}\neq0$, so it is not surjective onto $\mathbb{C}^\times\times\mathbb{C}^\times$.

**Centraliser.** The centraliser is the plane

$$
\mathbb{C}[\tilde Q]=\mathbb{C}[\tilde\Pi_{\mathrm{id}}]=\{a\tilde\Pi_{\mathrm{id}}+b\tilde\Pi_{\mathrm{id}}'\ :\ a,b\in\mathbb{C}\}\cong\mathbb{C}\oplus\mathbb{C},
$$

with $\tilde\Pi_{\mathrm{id}}'=e_t-\tilde\Pi_{\mathrm{id}}$. Its idempotents are exactly $0$, $e_t$, $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}'$: an element $a e_t+b\tilde\Pi_{\mathrm{id}}$ is idempotent when $a^2=a$ and $2ab+b^2=b$, which gives $(a,b)=(0,0)$, $(1,0)$, $(0,1)$ or $(1,-1)$.

**Annihilators.** Let $A(\tilde Q)=\ker L_{\tilde Q}$ and $B(\tilde Q)=\ker R_{\tilde Q}$ be the left and right annihilators. Since $\tilde Q\tilde X=\digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}\tilde X$, the left annihilator is

$$
A(\tilde Q)=\{\tilde X:\tilde\Pi_{\mathrm{id}}\tilde X=0\}=\mathbb{B}_{\mathrm{nil},-}\oplus\mathbb{B}_{\mathrm{id},-},
$$

and the right annihilator is

$$
B(\tilde Q)=\{\tilde X:\tilde X\tilde\Pi_{\mathrm{id}}=0\}=\mathbb{B}_{\mathrm{id},-}\oplus\mathbb{B}_{\mathrm{nil},+},
$$

where the corners are taken relative to $(\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}')$. Each is a complex plane, and they meet in

$$
A(\tilde Q)\cap B(\tilde Q)=\mathbb{B}_{\mathrm{id},-}=\mathbb{C}\tilde\Pi_{\mathrm{id}}',
$$

the line of the **kernel projector** $e_-=\tilde\Pi_{\mathrm{id}}'$, which is the eigenspace of the eigenvalue $0$ and satisfies $e_-\tilde Q=\tilde Qe_-=0$. The line of $\tilde Q$ lies in neither annihilator, since $\tilde Q^2=\digamma_{\mathrm{scl}}\tilde Q\neq0$. In this stratum the annihilators are built from the Peirce lines of the spectral decomposition; in $\Sigma_{00}$ they are the two planes through $\tilde Q$ itself.

**Conjugation.** From $\tilde X\tilde Q=0\iff\tilde Q^{\natural}\tilde X^{\natural}=0$,

$$
A(\tilde Q)^{\natural}=B(\tilde Q^{\natural}).
$$

When $\tilde Q^{\natural}$ is proportional to $\tilde Q$ — in particular when $\tilde\Pi_{\mathrm{id}}$ is Hermitian, so that $\tilde Q^{\natural}=\bar \digamma_{\mathrm{scl}}\,\tilde\Pi_{\mathrm{id}}$ — the conjugation exchanges the two annihilators. For a non-Hermitian idempotent it exchanges the annihilator of $\tilde Q$ with that of a different element of the stratum.

**One-sided multiplication.** Left multiplication is $L_{\tilde Q}=\digamma_{\mathrm{scl}}\,L_{\tilde\Pi_{\mathrm{id}}}$, and $L_{\tilde\Pi_{\mathrm{id}}}$ is a projection, $L_{\tilde\Pi_{\mathrm{id}}}^2=L_{\tilde\Pi_{\mathrm{id}}}$. Hence

$$
L_{\tilde Q}^2=\digamma_{\mathrm{scl}}\,L_{\tilde Q}=2Q_tL_{\tilde Q},\qquad R_{\tilde Q}^2=2Q_tR_{\tilde Q}.
$$

Both operators have complex rank $2$, with images the minimal left and right ideals $\mathbb{B}\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}\mathbb{B}$, and kernels the two annihilator planes. They are **not** square-zero, in contrast with $\Sigma_{00}$: the element is a zero divisor, but its multiplication is a projection up to scale, not a nilpotent operator.

## Peirce Data

**The Peirce decomposition relative to $\tilde Q$ exists and is unique. It has two non-trivial idempotents and one vanishing coefficient: the $2\times2$ Peirce matrix of $\tilde Q$ on the two idempotents is $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$.**

Let $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}=2Q_t\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent, and put $\tilde\Pi_{\mathrm{id}}'=e_t-\tilde\Pi_{\mathrm{id}}$. The spectral idempotents are $e_+=\tilde\Pi_{\mathrm{id}}$ and $e_-=\tilde\Pi_{\mathrm{id}}'$. The four corners $\mathbb{B}_{st}=e_s\mathbb{B}e_t$ are one-dimensional lines, and the Peirce form is

$$
e_+\tilde Qe_+=\digamma_{\mathrm{scl}}\,e_+,\qquad
e_+\tilde Qe_-=0,\qquad
e_-\tilde Qe_+=0,\qquad
e_-\tilde Qe_-=0.
$$

In the Peirce basis $(\tilde\Pi_{\mathrm{id}},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id}}')$, with the nilpotents normalised by $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id}}'$ and $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id}}$, the $2\times2$ Peirce matrix on the two idempotents is

$$
\begin{pmatrix}\digamma_{\mathrm{scl}}&0\\0&0\end{pmatrix}.
$$

The zero coefficient is the only trace of the norm degeneracy in the Peirce data. The idempotent $e_-$ is present and non-trivial, and the decomposition is genuinely two-term: the vanishing coefficient is a value, not a missing idempotent. Both mixed corners are non-zero, so both nilpotents exist.

**The eigenbasis.** Since $B^2\neq0$, the root $\vec{Ζ}=-i\vec Q/B$ and the pair $(\tilde\Pi_{\mathrm{id},+},\tilde\Pi_{\mathrm{id},-})$ are defined, and the eigenbasis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ exists. The pair is the pair $\{\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}'\}$, with the labels fixed by the chosen square root; the construction in full generality is in *The Eigenbasis of a Radial Biquaternion*, §*The Eigenbasis*, and its specialisation to $\Sigma_{11}$ is in *The Regular Radial Stratum: Apotent Elements*, §*The Eigenbasis, the Nilpotents, and the Peirce Corners*. With the branch $B=-iQ_t$ one has $\lambda_+=\digamma_{\mathrm{scl}}=2Q_t$, and the left action in the basis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},\tilde\Pi_{\mathrm{id},-})$ has the diagonal values $(\digamma_{\mathrm{scl}},\digamma_{\mathrm{scl}},0,0)$. The other branch exchanges the labels and gives $(0,0,\digamma_{\mathrm{scl}},\digamma_{\mathrm{scl}})$. The zero eigenvalue is carried by the two basis vectors of the $\lambda_-$-eigenspace $\tilde\Pi_{\mathrm{id},-}\mathbb{B}$, namely $\vec\Pi_{\mathrm{nil},+}$ and $\tilde\Pi_{\mathrm{id},-}$; the spectral decomposition, by contrast, has one zero coefficient.

### Peirce coordinates at a declared axis

Fix a real unit axis $\vec u_{\mathrm r}$ and an orthonormal pair $\vec u_{\mathrm r2},\vec u_{\mathrm r3}$ perpendicular to it, and write the vector part as $\vec Q=q_{\mathrm r}\vec u_{\mathrm r}+q_{\mathrm r2}\vec u_{\mathrm r2}+q_{\mathrm r3}\vec u_{\mathrm r3}$. Then the element is

$$
\tilde Q=Q_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},+}+Q_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},+}+Q_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},-}+Q_{\mathrm{id},-}\tilde\Pi_{\mathrm{id},-},
$$

with the scalar part split evenly over the two diagonal slots and the vector part in the table of *The Peirce Coordinates of the Vector Part*:

$$
Q_{\mathrm{id},+}=Q_t-iq_{\mathrm r},\qquad Q_{\mathrm{nil},+}=q_{\mathrm r2}-iq_{\mathrm r3},\qquad Q_{\mathrm{nil},-}=-q_{\mathrm r2}-iq_{\mathrm r3},\qquad Q_{\mathrm{id},-}=Q_t+iq_{\mathrm r}.
$$

**The two conditions in the frame.** Inverting the table, $Q_t=(Q_{\mathrm{id},+}+Q_{\mathrm{id},-})/2$, $q_{\mathrm r}=i(Q_{\mathrm{id},+}-Q_{\mathrm{id},-})/2$, $q_{\mathrm r2}=(Q_{\mathrm{nil},+}-Q_{\mathrm{nil},-})/2$ and $q_{\mathrm r3}=i(Q_{\mathrm{nil},+}+Q_{\mathrm{nil},-})/2$, so the norm reads off the diagonal and mixed slots as

$$
N=Q_{\mathrm{id},+}Q_{\mathrm{id},-}-Q_{\mathrm{nil},+}Q_{\mathrm{nil},-},
$$

and the stratum is

$$
N=Q_t^2+q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2=0,\qquad B^2=q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2\neq0.
$$

The three vector coordinates thus lie on the complex isotropic cone of $\mathbb{C}^3$ and not at its apex, and the scalar part is forced by $Q_t^2=-(q_{\mathrm r}^2+q_{\mathrm r2}^2+q_{\mathrm r3}^2)\neq0$. The diagonal entries are $Q_t\mp iq_{\mathrm r}$, the mixed ones $q_{\mathrm r2}-iq_{\mathrm r3}$ and $-q_{\mathrm r2}-iq_{\mathrm r3}$; a stratum element is one whose transverse triple is isotropic and non-zero.

**The corner it occupies.** In the Peirce frame of its own pair $(\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}')$ — the pair is *not* the declared frame above, whose idempotents are $\tfrac12(e_t\pm i\vec u_{\mathrm r})$; the two agree only for the Hermitian elements with $\vec w=\pm i\vec u_{\mathrm r}$ — the Peirce form is purely diagonal:

$$
\tilde\Pi_{\mathrm{id}}\tilde Q\tilde\Pi_{\mathrm{id}}=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}},\qquad
\tilde\Pi_{\mathrm{id}}\tilde Q\tilde\Pi_{\mathrm{id}}'=0,\qquad
\tilde\Pi_{\mathrm{id}}'\tilde Q\tilde\Pi_{\mathrm{id}}=0,\qquad
\tilde\Pi_{\mathrm{id}}'\tilde Q\tilde\Pi_{\mathrm{id}}'=0.
$$

A scaled idempotent lies wholly in the $++$ corner of its own pair, with the other three corners zero. This is the exact opposite of the nilpotent of $\Sigma_{00}$, which lies wholly in the $+-$ corner. The corner is the structural statement of semisimplicity: the element is its own spectral projection up to the coefficient.

## Spinors and the Peirce Index

**Each spinor space is a Peirce carrier, a complex plane with a basis made of one idempotent and one nilpotent; in this stratum it is also a minimal left ideal. In this stratum one eigenvalue is zero, so left multiplication acts on each Peirce copy as $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$, and the second Peirce copy is the right annihilator.**

The two spinor spaces are
$$
S_+=\mathbb{B}e_+=\mathbb{C}e_+\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+},
\qquad
S_-=\mathbb{B}e_-=\mathbb{C}\vec\Pi_{\mathrm{nil},-}\oplus\mathbb{C}e_-,
\qquad
\mathbb{B}=S_+\oplus S_-,
$$
each of complex dimension two. A **spinor of the first Peirce copy** is an element of $S_+$, a **spinor of the second Peirce copy** an element of $S_-$. The labelling is the one of §*Peirce Data*, with the branch $B=-iQ_t$, so that $\lambda_+=\digamma_{\mathrm{scl}}=2Q_t$ and $\lambda_-=0$. This is the specialisation of §*Spinors and the Peirce Index* of *The Eigenbasis of a Radial Biquaternion*.

### The Left Action

Write a general element in the eigenbasis as
$$
\tilde Q_2=Q_{2,11}e_++Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,21}\vec\Pi_{\mathrm{nil},+}+Q_{2,22}e_-,
\qquad Q_{2,ij}\in\mathbb{C}.
$$
A spinor of the first Peirce copy is
$$
\zeta_+=Q_{2,11}e_++Q_{2,21}\vec\Pi_{\mathrm{nil},+},
$$
with coordinates $(Q_{2,11},Q_{2,21})$ in the basis $(e_+,\vec\Pi_{\mathrm{nil},+})$. Since $e_+\in\mathbb{B}_{\mathrm{id},+}$ and $\vec\Pi_{\mathrm{nil},+}\in\mathbb{B}_{\mathrm{nil},-}$, left multiplication by $\tilde Q=\digamma_{\mathrm{scl}}\,e_+$ gives
$$
\tilde Q\zeta_+=\digamma_{\mathrm{scl}}\,Q_{2,11}e_+,
\qquad
(Q_{2,11},Q_{2,21})\longmapsto(\digamma_{\mathrm{scl}}\,Q_{2,11},0).
$$
A spinor of the second Peirce copy is
$$
\zeta_-=Q_{2,12}\vec\Pi_{\mathrm{nil},-}+Q_{2,22}e_-,
$$
with coordinates $(Q_{2,12},Q_{2,22})$ in the basis $(\vec\Pi_{\mathrm{nil},-},e_-)$. Since $\vec\Pi_{\mathrm{nil},-}\in\mathbb{B}_{\mathrm{nil},+}$ and $e_-\in\mathbb{B}_{\mathrm{id},-}$,
$$
\tilde Q\zeta_-=\digamma_{\mathrm{scl}}\,Q_{2,12}\vec\Pi_{\mathrm{nil},-},
\qquad
(Q_{2,12},Q_{2,22})\longmapsto(\digamma_{\mathrm{scl}}\,Q_{2,12},0).
$$
Thus
$$
L_{\tilde Q}|_{S_+}=L_{\tilde Q}|_{S_-}=\operatorname{diag}(\digamma_{\mathrm{scl}},0).
$$
Each Peirce copy carries both eigenvalues, and one component of each is annihilated. This is the spinorial form of the Peirce matrix $\operatorname{diag}(\digamma_{\mathrm{scl}},0)$: the zero coefficient is a value on a component, not a missing direction.

### The Right Action and the Peirce Index

Right multiplication by $\tilde Q=\digamma_{\mathrm{scl}}\,e_+$ is
$$
\zeta_+\tilde Q=\digamma_{\mathrm{scl}}\,\zeta_+\quad(\zeta_+\in S_+),
\qquad
\zeta_-\tilde Q=0\quad(\zeta_-\in S_-),
$$
because $e_+$ acts as the identity on the right of $S_+$ and $S_-e_+=0$. The Peirce index is the right eigenvalue, as in the general article: here $R_{\tilde Q}$ is $\digamma_{\mathrm{scl}}$ on $S_+$ and $0$ on $S_-$. The second Peirce copy is therefore the right annihilator,
$$
S_-=\ker R_{\tilde Q}=B(\tilde Q),
$$
while the left annihilator $A(\tilde Q)=\ker L_{\tilde Q}$ is the other plane, spanned by $\vec\Pi_{\mathrm{nil},+}$ and $e_-$, which is the $\lambda_-$-eigenspace of $L_{\tilde Q}$.

The spinor spaces and the eigenspaces of $L_{\tilde Q}$ are transverse: each spinor space contains one vector of each eigenspace, and each eigenspace contains one vector of each spinor space. A Peirce copy is therefore not an eigenspace of $L_{\tilde Q}$.

### The Matrix Picture

Under the assignment
$$
e_+\mapsto E_{11},\qquad
\vec\Pi_{\mathrm{nil},-}\mapsto E_{12},\qquad
\vec\Pi_{\mathrm{nil},+}\mapsto E_{21},\qquad
e_-\mapsto E_{22},
$$
a general element is represented by
$$
\mathsf M_2^{Q}(\tilde Q_2)=
\begin{pmatrix}Q_{2,11}&Q_{2,12}\\Q_{2,21}&Q_{2,22}\end{pmatrix},
\qquad
\mathsf M_2^{Q}(\tilde Q)=
\begin{pmatrix}\digamma_{\mathrm{scl}}&0\\0&0\end{pmatrix}.
$$
The first column is $S_+$, the second is $S_-$, and the two rows are the two spectral eigenspaces of $L_{\tilde Q}$. A general element is a pair of spinors, one of each Peirce copy, and is not itself a spinor.

## Multiplication

**Products stay on the null cone.** The norm is multiplicative, so for $\tilde Q,\tilde Q_2\in\Sigma_{01}$,

$$
\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}=0,
$$

and the product lies in $\mathcal{N}=\Sigma_{00}\sqcup\Sigma_{01}$.

**Theorem (all three outcomes occur).**

$$
\Sigma_{01}\cdot\Sigma_{01}\subseteq\mathcal{N},
$$

and the product of two elements of the stratum can lie in $\Sigma_{01}$, can be $0$, and can be a non-zero element of $\Sigma_{00}$.

*Witnesses.* Take the standard pair of a root, $\tilde\Pi_{\mathrm{id},\pm}=(e_t\pm\tilde{Ζ})/2$, and the Peirce element of the mixed corner,

$$
\tilde\Pi_{\mathrm{id},+}=\frac{e_t+i\vec e_z}{2},\qquad
\tilde\Pi_{\mathrm{id},-}=\frac{e_t-i\vec e_z}{2},\qquad
E_{12}=\frac{\vec e_x+i\vec e_y}{2},
$$

which satisfy $\tilde\Pi_{\mathrm{id},\pm}^2=\tilde\Pi_{\mathrm{id},\pm}$, $E_{12}^2=0$, and $\tilde\Pi_{\mathrm{id},+}E_{12}=E_{12}=E_{12}\tilde\Pi_{\mathrm{id},-}$, $\tilde\Pi_{\mathrm{id},-}E_{12}=0=E_{12}\tilde\Pi_{\mathrm{id},+}$. Then:

- $\tilde\Pi_{\mathrm{id},+}^2=\tilde\Pi_{\mathrm{id},+}\in\Sigma_{01}$: the product stays in the stratum.
- $\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0$: the product is the origin.
- with $\tilde\Pi_{\mathrm{id}}'=\tilde\Pi_{\mathrm{id},-}+bE_{12}$ for $b\neq0$, the element $\tilde\Pi_{\mathrm{id}}'$ is a non-trivial idempotent, hence lies in $\Sigma_{01}$, and

$$
\tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id}}'=bE_{12}=\frac{b}{2}(\vec e_x+i\vec e_y)
$$

is a non-zero nilpotent of index two, hence lies in $\Sigma_{00}\setminus\{0\}$.

So the stratum is not closed under multiplication, and its product set meets both pieces of the null cone and contains the origin.

**Remark (a frequent confusion).** The pair $\vec e_x\pm i\vec e_y$ does **not** witness a product inside $\Sigma_{01}$: both factors are pure isotropic vectors, with $B^2=0$, so both lie in $\Sigma_{00}$, and their product

$$
(\vec e_x+i\vec e_y)(\vec e_x-i\vec e_y)=-2e_t-2i\vec e_z
$$

lies in $\Sigma_{01}$. That is the $\Sigma_{00}\times\Sigma_{00}\to\Sigma_{01}$ witness, not the reverse. The correct $\Sigma_{01}\times\Sigma_{01}\to\Sigma_{00}$ witness is the Peirce product above.

**Products of squares.** For $\tilde Q\in\Sigma_{01}$,

$$
\tilde Q^2=2Q_t\tilde Q,\qquad B^2(\tilde Q^2)=4Q_t^2B^2(\tilde Q)\neq0,
$$

so the square of an element of the stratum stays in the stratum.

## Relation to the Two Cones

**The stratum is the complement of one cone inside the other.** As point sets,

$$
\Sigma_{01}=\mathcal{N}\setminus\mathcal S,\qquad
\mathcal{N}=\Sigma_{00}\sqcup\Sigma_{01}.
$$

The closure of $\Sigma_{01}$ is $\mathcal{N}$; the boundary it loses is exactly its intersection with $\mathcal S$, which is $\Sigma_{00}$.

**The three strata of the null cone.** The splitting reads

$$
\mathcal{N}=\{0\}\uplus\mathcal{N}_{\mathrm p}\uplus\mathcal{N}_{\mathrm{np}},
\qquad
\mathcal{N}_{\mathrm p}=\Sigma_{00}\setminus\{0\}=\{Q_t=0,\ B^2=0,\ \tilde Q\neq0\},
\qquad
\mathcal{N}_{\mathrm{np}}=\Sigma_{01}=\{Q_t\neq0,\ N=0\},
$$

the **pure stratum** of the nilpotents and the **non-pure stratum** of the scaled idempotents. The word *pure* is the scalar part: the nilpotents are the purely vector elements of the cone, the scaled idempotents the ones with a surviving scalar part. On $\mathcal{N}$ the two predicates $Q_t=0$ and $B^2=0$ coincide, so the two strata are the two answers to one question, and the two answers are opposite in spectral type: the pure stratum is Non-Radial ($B^2=0$), the non-pure stratum Radial ($B^2=Q_x^2+Q_y^2+Q_z^2\neq0$). The membership and status table is *Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra*.

**Real slices.** On the real quaternion subspace $\mathbb{B}_{H}=\mathbb{H}$, where all four coefficients are real, $N=Q_t^2+Q_x^2+Q_y^2+Q_z^2\ge0$, so $N=0$ forces $\tilde Q=0$ and the stratum is **empty**. It is non-empty on the two indefinite real forms, where the form is the quaternionic norm $\langle\tilde Q\rangle_{\natural}=N$ read on the slice, of signature $(1,3)$ on $\mathbb{B}_{\Psi}$ and $(3,1)$ on $\mathbb{B}_{\Phi}$:

$$
\Sigma_{01}\cap\mathbb{B}_{\Psi}=\bigl\{q_te_t+i\vec q'\ :\ q_t^2=|\vec q'|^2,\ q_t\neq0\bigr\},
\qquad
\Sigma_{01}\cap\mathbb{B}_{\Phi}=\bigl\{iq'_te_t+\vec q\ :\ (q'_t)^2=|\vec q|^2,\ q'_t\neq0\bigr\},
$$

the light cone of each slice with its apex removed: real dimension $3$, two sheets, and on it $B^2=-q_t^2\neq0$ in $\Psi$ and $B^2=|\vec q|^2=(q'_t)^2\neq0$ in $\Phi$. These are the **lightlike elements**; the coefficient is $\digamma_{\mathrm{scl}}=2Q_t$, equal to $2q_t$ on the Hermitian slice and to $2iq'_t$ on the anti-Hermitian one, which is why the Hermitian idempotents $\tfrac12(e_t+i\vec u)$ lie in $\mathbb{B}_{\Psi}$ while $\mathbb{B}_{\Phi}$ contains no non-zero idempotent: an anti-Hermitian idempotent would have $2p\vec\Pi=\vec\Pi$ with $p$ imaginary, which forces $\vec\Pi=0$ and then $p\in\{0,1\}$, both real. The contrast with $\Sigma_{00}$ is total: the nilpotent stratum meets every real slice in the origin alone, while the scaled idempotents meet the two indefinite slices in whole cones.

**No intersection, no tangency.** On $\Sigma_{01}$ one has $N=0$ and $B^2\neq0$, so the stratum lies on $\mathcal{N}$ and is disjoint from $\mathcal{S}$. The gradients are

$$
\nabla N=2(Q_t,\vec Q),\qquad \nabla B^2=2(0,\vec Q),
$$

and they are proportional only if $Q_t=0$ or $\vec Q=0$. On $\Sigma_{01}$ one has $Q_t\neq0$ and $\vec Q\neq0$, so the gradients are independent there; but this is not a transversality of the two cones, whose intersection is only $\Sigma_{00}$. The tangency of the two cones is a phenomenon of that boundary, where both gradients become $2(0,\vec Q)$.

**Independence witness.** Every element of the stratum is **Non-Regular ($N=0$)** and **non-invertible**, with **distinct eigenvalues**: $\langle\tilde Q\rangle_{\natural}=0$, so it is a zero divisor of the plain product, while $B^2=-Q_t^2\neq0$, so its two eigenvalues $0$ and $2Q_t$ are separated. The standard example is

$$
\tilde Q=e_t+i\vec e_x,\qquad N=0,\qquad B^2=-1,\qquad \tilde Q^2=2\tilde Q,
$$

with spectral idempotents $\tilde\Pi_{\mathrm{id},\pm}=(e_t\pm i\vec e_x)/2$, spectrum $\{2,0\}$ and Peirce form $2\tilde\Pi_{\mathrm{id},+} + 0\cdot\tilde\Pi_{\mathrm{id},-}$ relative to $\tilde Q$. This is the element that prevents the null cone from being identified with the non-radial cone.

## Comparison with the Other three strata

| stratum | conditions | elements | spectrum | Peirce decomposition | product |
|---|---|---|---|---|---|
| **doubly regular** $\Sigma_{11}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2\neq0$ | $\lambda_+e_++\lambda_-e_-$, $\lambda_\pm$ distinct and non-zero | $\{\lambda_+,\lambda_-\}$, distinct and non-zero | exists, unique | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **Non-Regular Radial** $\Sigma_{01}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2\neq0$ | $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, $\digamma_{\mathrm{scl}}\neq0$, $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent; the scaled idempotents | $\{\digamma_{\mathrm{scl}},0\}$, $\digamma_{\mathrm{scl}}\neq0$ | exists, unique; one term vanishes | stays on $\mathcal N$; lands in $\Sigma_{01}$, $0$ or $\Sigma_{00}\setminus\{0\}$ |
| **Regular Non-Radial** $\Sigma_{10}$ | $\langle\tilde Q\rangle_{\natural}\neq0$, $B^2=0$ | $Q_tu$, $u$ unipotent; the scaled unipotents | $\{Q_t\}$, repeated, $Q_t\neq0$ | fails on $\Sigma_{10}^{\mathrm{J}}$, one-term and non-unique on $\Sigma_{10}^{\mathrm{s}}$ | stays in $\mathbb{B}^\times$; lands in $\Sigma_{11}$ or $\Sigma_{10}$ |
| **doubly degenerate** $\Sigma_{00}$ | $\langle\tilde Q\rangle_{\natural}=0$, $B^2=0$ | non-zero nilpotents of index two, plus the origin | $\{0\}$ | fails off the origin | lands in $0$ or $\Sigma_{01}$ |

**The two mixed strata.** $\Sigma_{01}$ and $\Sigma_{10}$ are the independence witnesses: $\Sigma_{01}$ is a zero divisor with a full eigenbasis, $\Sigma_{10}$ is invertible with none. Neither cone contains the other, and these are the strata that show it.

**Position among the four strata.** Stratum $01$ is the **scaled idempotent stratum** of the null cone: the elements $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent. It is the only stratum on which the norm vanishes while the spectrum stays separated, so it is one of the two independence witnesses. Every element of the stratum is a zero divisor, non-invertible and in the null cone; the membership and the status table are *Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra*. The finer split inside $\Sigma_{10}$ and $\Sigma_{00}$ is by the minimal polynomial, not by the two predicates; it is recorded in *Relations between the N Norm and the Regular and Radial Strata*, §*The Chain of Invariants*.

## Consequences

**Eigenbasis.** It exists. The spectral idempotents are $e_+=\tilde Q/(2Q_t)$ and $e_-=e_t-e_+$, and they are unique. The normalised Peirce eigenbasis is unique with the normalisation fixed. The Peirce decomposition relative to $\tilde Q$ is the only one.

**The flow.** The root $\vec U=\vec Q/B$ exists and is pure, and $e^{\theta\tilde Q}=e^{\theta Q_t}W(-\theta,B/2\pi)$, with $W$ the Fourier kernel of *Biquaternion Continuous Harmonic Analysis*, §*The Fourier Kernel*. This holds even though $\langle\tilde Q\rangle_{\natural}=0$ and the element is a zero divisor. The exponential is invertible, like every exponential. The Hermitian norm, $\langle\tilde X\rangle_*=\operatorname{Sc}(\tilde X\tilde X^*)$, is

$$
\langle e^{\theta\tilde Q}\rangle_*
=\lvert e^{\theta Q_t}\rvert^2
\left(\lvert\cos(B\theta)\rvert^2+\lvert\sin(B\theta)\rvert^2\,\lVert\vec U\rVert^2\right),
\qquad
\lVert\vec U\rVert^2\ge1,
$$

with equality exactly when the element is normal: $\tilde Q\tilde Q^*=\tilde Q^*\tilde Q$, with $\tilde X^*=\overline{\tilde X^\natural}$ (*The Biquaternion Eigenvalue Decomposition*, §*The Hermitian Case*). The flow is $*$-unitary for the Hermitian form exactly when $Q_t\in i\mathbb{R}$ and $\vec Q\in\mathbb{R}^3$ — the massless material case — and self-adjoint exactly when $Q_t\in\mathbb{R}$ and $\vec Q\in i\mathbb{R}^3$. Radiality, not invertibility, is what the Fourier dictionary needs.

**The exponential in closed form.** Since $\tilde Q^2=2Q_t\tilde Q$, the powers collapse, $\tilde Q^k=(2Q_t)^{k-1}\tilde Q$ for $k\ge1$, and the series sums in closed form:

$$
\boxed{\ e^{\theta\tilde Q}=e_t+\bigl(e^{\theta\digamma_{\mathrm{scl}}}-1\bigr)\tilde\Pi_{\mathrm{id}},\qquad \digamma_{\mathrm{scl}}=2Q_t.\ }
$$

This is the specialisation of the Fourier-kernel identity above to $B^2=-Q_t^2$, with $\cos(B\theta)=\cosh(Q_t\theta)$ and $e^{\theta Q_t}$ combining into the single exponential $e^{2\theta Q_t}$. Every exponential is a unit, so the flow leaves the stratum at once: on it $N=e^{\theta\digamma_{\mathrm{scl}}}$, never zero, and $B^2=-(e^{\theta\digamma_{\mathrm{scl}}}-1)^2/4$, zero exactly at $e^{\theta\digamma_{\mathrm{scl}}}=1$. Away from those points the trajectory lies in $\Sigma_{11}$, leaving the scalar line $\mathbb{C}e_t$ of $\Sigma_{10}$ and approaching the complex line $\mathbb{C}\tilde\Pi_{\mathrm{id}}$ of the stratum as $\Re\theta\to\infty$ without ever meeting it. The generator is a zero divisor; its one-parameter group is a curve of units. The exponential carries $\Sigma_{01}$ into $\Sigma_{11}$, and no exponential lands in $\Sigma_{01}$: the inclusion is one-way, and the zero eigenvalue of the generator is what forbids the return.

**Polar decomposition.** The modulus is $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt{\langle\tilde Q\rangle_{\natural}}=0$, so the modulus–unit polar decomposition of *The Complete Polar Decomposition of a Regular Biquaternion* has no value on the stratum. The failure is caused by the norm, not by the spectrum.

**One-sided operators.** Rank $2$, equal to $2Q_t$ times a projection, with kernel the corresponding annihilator plane. Neither multiplication is invertible on either side.

**The "clean degenerate" stratum.** It is the stratum in which invertibility fails and nothing else does: the eigenvalues are separated, the Peirce decomposition relative to $\tilde Q$ exists and is unique, the annihilators are the two Peirce planes, and the only pathology is the zero eigenvalue, which is exactly the norm condition.

## The Generators, the Eigenvalues, and the Element

**The two idempotents and the root.**

$$
\boxed{\ e_+=\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}=\frac12 e_t+\frac{Q_x}{2Q_t}\vec e_x+\frac{Q_y}{2Q_t}\vec e_y+\frac{Q_z}{2Q_t}\vec e_z\ }
$$

$$
\boxed{\ e_-=\tilde\Pi_{\mathrm{id}}'=e_t-\frac{\tilde Q}{2Q_t}=\frac12 e_t-\frac{Q_x}{2Q_t}\vec e_x-\frac{Q_y}{2Q_t}\vec e_y-\frac{Q_z}{2Q_t}\vec e_z\ }
$$

$$
\boxed{\ \vec{Ζ}=2\tilde\Pi_{\mathrm{id}}-e_t=\frac{\vec Q}{Q_t}=\frac{Q_x}{Q_t}\vec e_x+\frac{Q_y}{Q_t}\vec e_y+\frac{Q_z}{Q_t}\vec e_z,\qquad \vec{Ζ}^2=e_t\ }
$$

**The two nilpotents.** They are the closed form of *The Eigenbasis of a Radial Biquaternion*, §*The Transverse-Vector Construction*, read with $B=-iQ_t$, the branch that puts $\lambda_+=2Q_t$; the other branch exchanges the two labels. With $\vec w=\vec e_x+\vec e_y+\vec e_z$ and $\Sigma=Q_x+Q_y+Q_z$,

$$
\boxed{\ \vec\Pi_{\mathrm{nil},+}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q+\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}},\qquad B=-iQ_t\ }
$$

$$
\boxed{\ \vec\Pi_{\mathrm{nil},-}=\frac{B\,\vec w-\dfrac{\Sigma}{B}\,\vec Q-\dfrac{i}{2}\,[\vec Q,\vec w]}{2\sqrt{\Sigma^2-3B^2}},\qquad B=-iQ_t\ }
$$

with the normalisation $\vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=e_-$ and $\vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=e_+$ for one fixed branch of the square root; on the exceptional cone the axis charts replace the symmetric formula.

**The two eigenvalues.**

$$
\boxed{\ \lambda_+=2Q_t\ }
$$

$$
\boxed{\ \lambda_-=0\ }
$$

The other branch, $B=+iQ_t$, gives $\lambda_+=0$ and $\lambda_-=2Q_t$ and exchanges the two labels; the unordered spectrum is unchanged.

**The element.** In the eigenbasis $(e_+,\vec\Pi_{\mathrm{nil},-},\vec\Pi_{\mathrm{nil},+},e_-)$,

$$
\boxed{\ \tilde Q=2Q_t\,e_++0\cdot\vec\Pi_{\mathrm{nil},-}+0\cdot\vec\Pi_{\mathrm{nil},+}+0\cdot e_-\ }
$$

$$
\boxed{\ \tilde Q=2Q_t\,e_++0\cdot e_-=2Q_t\,\tilde\Pi_{\mathrm{id}}\ }
$$

In this basis $L_{\tilde Q}$ has the values $(2Q_t,2Q_t,0,0)$ and $R_{\tilde Q}$ the values $(2Q_t,0,2Q_t,0)$. In the fixed basis,

$$
\boxed{\ \tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_t\neq0,\quad B^2=-Q_t^2\ }
$$

## The Hermitian Subspace and the Anti-Hermitian Subspace

The two subspaces are the eigenspaces of the Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ for the eigenvalues $+1$ and $-1$:

$$
\mathbb{B}_{\Psi}=\{\tilde Q:\tilde Q^{*}=\tilde Q\},\qquad
\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}.
$$

Each has real dimension four. On $\mathbb{B}_{\Psi}$ the element is $\tilde Q=q_te_t+i\vec q'$ with $q_t\in\mathbb{R}$ and $\vec q'\in\mathbb{R}^3$, so

$$
B^2=-|\vec q'|^2,\qquad N=q_t^2-|\vec q'|^2;
$$

on $\mathbb{B}_{\Phi}$ it is $\tilde Q=iq'_te_t+\vec q$ with $q'_t\in\mathbb{R}$ and $\vec q\in\mathbb{R}^3$, so

$$
B^2=|\vec q|^2,\qquad N=|\vec q|^2-q'_t{}^2.
$$

In both spaces $B^2$ is, up to sign, a sum of three real squares, so $B^2\neq0$ is exactly the non-vanishing of the vector part, and $N=0$ is the real quadric cone over the vector part. Multiplication by $i$ exchanges the two subspaces and negates both invariants, $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, so it preserves every stratum and exchanges $\Sigma_{01}\cap\mathbb{B}_{\Psi}$ and $\Sigma_{01}\cap\mathbb{B}_{\Phi}$.

### The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the conditions $N=0$ and $B^2\neq0$ read $q_t^2=|\vec q'|^2$ and $\vec q'\neq0$. Hence $q_t\neq0$ and $\vec q'=q_t\vec u$ with $\vec u\in S^2$; conversely such a vector gives $|\vec q'|^2=q_t^2$. Therefore

$$
\Sigma_{01}\cap\mathbb{B}_{\Psi}
=\{q_t(e_t+i\vec u):\ q_t\in\mathbb{R}^{\times},\ \vec u\in S^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_t(e_t+i\vec u),\qquad q_t\in\mathbb{R}^{\times},\quad \vec u\in S^2.\ }
$$

The parameters are one non-zero real number $q_t$ and two real coordinates on $S^2$: the intersection has real dimension $3$. It has two components, $q_t>0$ and $q_t<0$. Its invariants are $B^2=-q_t^2\neq0$ and $N=0$. The normal form is

$$
\tilde Q=c\,\tilde\Pi_{\mathrm{id}},\qquad c=2q_t\in\mathbb{R}^{\times},\qquad
\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u),$$
with $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ Hermitian. The spectrum is $\{2q_t,0\}$, the minimal polynomial is $X(X-2q_t)$, and $B^2=-q_t^2$.

Multiplication by $i$ sends $q_t(e_t+i\vec u)$ to $q_t(ie_t-\vec u)=q'_t(ie_t+\vec u')$ with $q'_t=q_t$ and $\vec u'=-\vec u$, an element of the anti-Hermitian family below.

### The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the conditions $N=0$ and $B^2\neq0$ read $|\vec q|^2=q'_t{}^2$ and $\vec q\neq0$. Hence $q'_t\neq0$ and $\vec q=q'_t\vec u$ with $\vec u\in S^2$. Therefore

$$
\Sigma_{01}\cap\mathbb{B}_{\Phi}
=\{q'_t(ie_t+\vec u):\ q'_t\in\mathbb{R}^{\times},\ \vec u\in S^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q'_t(ie_t+\vec u),\qquad q'_t\in\mathbb{R}^{\times},\quad \vec u\in S^2.\ }
$$

Again there are three real parameters and two components. The invariants are $B^2=q'_t{}^2\neq0$ and $N=0$. The normal form is

$$
\tilde Q=c\,\tilde\Pi_{\mathrm{id}},\qquad c=2iq'_t\in i\mathbb{R}^{\times},\qquad
\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t-i\vec u),
$$

with $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ Hermitian. The spectrum is $\{2iq'_t,0\}$, the minimal polynomial is $X(X-2iq'_t)$, and $B^2=q'_t{}^2$.

## The Centre Subspace and the Vector Subspace

The two subspaces are the eigenspaces of the quaternion conjugation ${}^{\natural}$ for $+1$ and $-1$:

$$
\mathbb{B}_{C}=\{\tilde Q:\tilde Q^{\natural}=\tilde Q\}=\mathbb{C}e_t,\qquad
\mathbb{B}_{V}=\{\tilde Q:\tilde Q^{\natural}=-\tilde Q\}=\{\tilde Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\}.
$$

On the centre $B^2=0$ and $N=Q_t^2$; on the vector subspace $Q_t=0$ and $N=B^2$.

### The Centre Subspace

On $\mathbb{B}_{C}$ the element is $\tilde Q=Q_te_t$ with $Q_t\in\mathbb{C}$, so $B^2=0$ identically. The condition $B^2\neq0$ fails everywhere, and

$$
\Sigma_{01}\cap\mathbb{B}_{C}=\varnothing.
$$

The centre meets only the two strata of the non-radial cone: $\Sigma_{10}\cap\mathbb{B}_{C}=\mathbb{C}^{\times}e_t$ and $\Sigma_{00}\cap\mathbb{B}_{C}=\{0\}$.

### The Vector Subspace

On $\mathbb{B}_{V}$ the element is $\tilde Q=\vec Q$ with $\vec Q\in\mathbb{C}^3$, $Q_t=0$, so $N=B^2$. The two conditions $N=0$ and $B^2\neq0$ are contradictory, and

$$
\Sigma_{01}\cap\mathbb{B}_{V}=\varnothing.
$$

The vector subspace is the disjoint union of $\{\vec Q:B^2\neq0\}\subset\Sigma_{11}$ and the nilpotent cone $\{\vec Q:\vec Q\cdot\vec Q=0\}\subset\Sigma_{00}$; neither mixed stratum meets it.

## The Quaternion Subspace and the Anti-Quaternion Subspace

The two subspaces are the fixed and anti-fixed spaces of the coefficient conjugation $\bar{\cdot}$:

$$
\mathbb{B}_{H}=\{\tilde Q:\bar{\tilde Q}=\tilde Q\},\qquad
\mathbb{B}_{iH}=\{\tilde Q:\bar{\tilde Q}=-\tilde Q\}=i\mathbb{B}_{H}.
$$

On $\mathbb{B}_{H}$ the coordinates $q_t,q_x,q_y,q_z$ are real, so $B^2=|\vec q|^2$ and $N=q_t^2+|\vec q|^2$; on $\mathbb{B}_{iH}$ the element is $i(r_te_t+\vec r)$ with real coordinates, so $B^2=-|\vec r|^2$ and $N=-(r_t^2+|\vec r|^2)$.

### The Quaternion Subspace

In $\mathbb{B}_{H}$ the condition $N=0$ is $q_t^2+|\vec q|^2=0$. Both summands are non-negative real numbers, so $q_t=0$ and $\vec q=0$. That point has $B^2=0$ and so does not satisfy $B^2\neq0$. Hence

$$
\Sigma_{01}\cap\mathbb{B}_{H}=\varnothing.
$$

The quaternion subspace is a division algebra: its norm vanishes only at the origin, which lies in $\Sigma_{00}$. The whole scaled idempotent stratum is therefore outside the real quaternion copy of $\mathbb{H}$.

### The Anti-Quaternion Subspace

In $\mathbb{B}_{iH}$ the condition $N=0$ is $r_t^2+|\vec r|^2=0$. Again both summands are non-negative, so $r_t=0$ and $\vec r=0$, a point with $B^2=0$. Hence

$$
\Sigma_{01}\cap\mathbb{B}_{iH}=\varnothing.
$$

Thus the only points of $\Sigma_{01}$ lying in one of the six subspaces are the two three-real-dimensional families in $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$; the generic scaled idempotent, of real dimension $6$, lies in none of the six.

## The Three Matrix Representations

The three matrix models are the axis-free left regular matrix $L_{\mathrm{axf}}(\tilde Q)$ in the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. The right matrices $R_{\mathrm{axf}}(\tilde Q)$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ have the same trace, determinant, characteristic polynomial, rank and spectrum as their left counterparts. In every model the invariants of the element are the coefficients of the characteristic polynomial: $\operatorname{tr}L_{\mathrm{axf}}=4Q_t$, $\det L_{\mathrm{axf}}=N^2$, $\operatorname{tr}A=2Q_t$, $\det A=N$, and

$$
\chi_{L_{\mathrm{axf}}}(X)=\chi_{L(\tilde Q)}(X)=\bigl(X^2-2Q_tX+N\bigr)^2,\qquad \chi_A(X)=X^2-2Q_tX+N.
$$

### The $M_4(\mathbb{C})$ Axis-Free Representation

In the coefficient basis the left regular matrix is

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix}.
$$

For $\tilde Q\in\Sigma_{01}$ one has $N=0$ and $Q_t\neq0$, and the matrix satisfies

$$
L_{\mathrm{axf}}(\tilde Q)^2=2Q_tL_{\mathrm{axf}}(\tilde Q).
$$

Its trace is $4Q_t$, its determinant is zero, its characteristic polynomial is

$$
X^2(X-2Q_t)^2,
$$

and its rank is two. Writing $\tilde Q=Q_t(e_t+\vec w)$ with $\vec w=(w_x,w_y,w_z)$ obeying $w_x^2+w_y^2+w_z^2=-1$, one has

$$
L_{\mathrm{axf}}(\tilde Q)=Q_tM,\qquad
M=
\begin{pmatrix}
1&-w_x&-w_y&-w_z\\
w_x&1&-w_z&w_y\\
w_y&w_z&1&-w_x\\
w_z&-w_y&w_x&1
\end{pmatrix},
\qquad M^2=2M,
$$

so that $M/2=L_{\mathrm{axf}}(\tilde\Pi_{\mathrm{id}})$ and $\mathrm I_4-M/2$ are complementary projectors in the algebra generated by $L_{\mathrm{axf}}(\tilde Q)$.

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix},
\qquad \det A=N,\quad \operatorname{tr}A=2Q_t.
$$

For $\tilde Q\in\Sigma_{01}$ one has $\det A=0$, $\operatorname{tr}A=2Q_t\neq0$, and $A^2=2Q_tA$. The eigenvalues are $2Q_t$ and $0$, the matrix has rank one, and it is the rank-one projector $\tfrac12(\mathrm I_2+\mathsf M_2(\vec w))$ scaled by $2Q_t$:

$$
A=Q_t\bigl(\mathrm I_2+\mathsf M_2(\vec w)\bigr),\qquad
\mathsf M_2(\vec w)=
\begin{pmatrix}
-iw_z&-iw_x-w_y\\
-iw_x+w_y&iw_z
\end{pmatrix},
$$

with $\mathsf M_2(\vec w)^2=\mathrm I_2$ and $\det\mathsf M_2(\vec w)=-1$.

### The $M_4(\mathbb{C})$ Pauli Representation

The repeated $4\times4$ Pauli left matrix is

$$
L(\tilde Q)=\mathrm I_2\otimes A=
\begin{pmatrix}
a&b&0&0\\
c&d&0&0\\
0&0&a&b\\
0&0&c&d
\end{pmatrix},
\qquad
a=Q_t-iQ_z,\quad b=-iQ_x-Q_y,\quad c=-iQ_x+Q_y,\quad d=Q_t+iQ_z.
$$

For $\tilde Q\in\Sigma_{01}$ the block satisfies $\det A=0$, $\operatorname{tr}A=2Q_t\neq0$ and $A^2=2Q_tA$. The full matrix has trace $4Q_t$, determinant zero, characteristic polynomial $X^2(X-2Q_t)^2$, rank two, and $L(\tilde Q)^2=2Q_tL(\tilde Q)$. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties.

### The Matrix Forms in the Subspaces

Substituting the coordinates of the six subspaces into the displays above, with $\vec q'=(q'_x,q'_y,q'_z)$ and $\vec q=(q_x,q_y,q_z)$ real, gives the following forms. In every row $L(\tilde Q)=\mathrm I_2\otimes A$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$.

**Hermitian.** With $Q_t=q_t\in\mathbb{R}$ and $Q_k=iq'_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-iq'_x&-iq'_y&-iq'_z\\
iq'_x&q_t&-iq'_z&iq'_y\\
iq'_y&iq'_z&q_t&-iq'_x\\
iq'_z&-iq'_y&iq'_x&q_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
q_t+q'_z&q'_x-iq'_y\\
q'_x+iq'_y&q_t-q'_z
\end{pmatrix}.
$$

On $\Sigma_{01}$ one has $q_t\neq0$, $q'_k=q_tu_k$ and $u\in S^2$:

$$
L_{\mathrm{axf}}(\tilde Q)=q_t
\begin{pmatrix}
1&-iu_x&-iu_y&-iu_z\\
iu_x&1&-iu_z&iu_y\\
iu_y&iu_z&1&-iu_x\\
iu_z&-iu_y&iu_x&1
\end{pmatrix},
\qquad
A=q_t\begin{pmatrix}
1+u_z&u_x-iu_y\\
u_x+iu_y&1-u_z
\end{pmatrix}.
$$

The matrix $A$ is Hermitian of rank one, with eigenvalues $2q_t$ and $0$, trace $2q_t$, determinant $0$, and $A^2=2q_tA$.

**Anti-Hermitian.** With $Q_t=iq'_t$ and $Q_k=q_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
iq'_t&-q_x&-q_y&-q_z\\
q_x&iq'_t&-q_z&q_y\\
q_y&q_z&iq'_t&-q_x\\
q_z&-q_y&q_x&iq'_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
iq'_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&iq'_t+iq_z
\end{pmatrix}.
$$

On $\Sigma_{01}$ one has $q'_t\neq0$, $q_k=q'_tu_k$ and $u\in S^2$:

$$
L_{\mathrm{axf}}(\tilde Q)=q'_t
\begin{pmatrix}
i&-u_x&-u_y&-u_z\\
u_x&i&-u_z&u_y\\
u_y&u_z&i&-u_x\\
u_z&-u_y&u_x&i
\end{pmatrix},
\qquad
A=q'_t\begin{pmatrix}
i(1-u_z)&-iu_x-u_y\\
-iu_x+u_y&i(1+u_z)
\end{pmatrix}.
$$

The matrix $A$ is anti-Hermitian of rank one, with eigenvalues $2iq'_t$ and $0$, trace $2iq'_t$, determinant $0$, and $A^2=2iq'_tA$.

**Centre.** With $Q_t\in\mathbb{C}$ and $\vec Q=0$,

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4,\qquad A=Q_t\mathrm I_2.
$$

The centre contains no point of $\Sigma_{01}$.

**Vector.** With $Q_t=0$ and $\vec Q\in\mathbb{C}^3$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
0&-Q_x&-Q_y&-Q_z\\
Q_x&0&-Q_z&Q_y\\
Q_y&Q_z&0&-Q_x\\
Q_z&-Q_y&Q_x&0
\end{pmatrix},
\qquad
A=\begin{pmatrix}
-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&iQ_z
\end{pmatrix}.
$$

The vector subspace contains no point of $\Sigma_{01}$.

**Quaternion.** With $q_t,q_k\in\mathbb{R}$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-q_x&-q_y&-q_z\\
q_x&q_t&-q_z&q_y\\
q_y&q_z&q_t&-q_x\\
q_z&-q_y&q_x&q_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
q_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&q_t+iq_z
\end{pmatrix}.
$$

The quaternion subspace contains no point of $\Sigma_{01}$.

**Anti-quaternion.** With $Q_t=ir_t$ and $Q_k=ir_k$,

$$
L_{\mathrm{axf}}(\tilde Q)=
i\begin{pmatrix}
r_t&-r_x&-r_y&-r_z\\
r_x&r_t&-r_z&r_y\\
r_y&r_z&r_t&-r_x\\
r_z&-r_y&r_x&r_t
\end{pmatrix},
\qquad
A=\begin{pmatrix}
ir_t+r_z&r_x-ir_y\\
r_x+ir_y&ir_t-r_z
\end{pmatrix}.
$$

The anti-quaternion subspace contains no point of $\Sigma_{01}$.

## Summary

| question | answer |
|---|---|
| definition | $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ |
| descriptions | $\mathcal{N}\setminus\mathcal S$; $Q_t\neq0$ on $\mathcal{N}$; $\tilde Q^2=2Q_t\tilde Q$; $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent; spectrum $\{\digamma_{\mathrm{scl}},0\}$ |
| normal form | $\tilde Q=Q_t(e_t+\vec w)$ with $Q_t\in\mathbb{C}^\times$ and $\vec w^2=e_t$; $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec w)$ |
| scalar part | $Q_t=\digamma_{\mathrm{scl}}/2\neq0$; the coefficient is $\digamma_{\mathrm{scl}}=2Q_t$, unique |
| vector square | $B^2=-Q_t^2=-\digamma_{\mathrm{scl}}^2/4\neq0$ |
| families | Hermitian $Q_t(e_t+i\vec u)$, $\vec u\in S^2$: real dimension $4$, inside $\mathbb{B}_{\Psi}$; non-Hermitian $\tfrac{\digamma_{\mathrm{scl}}}{2}(e_t+\vec\zeta+i\vec\zeta')$ with $\lvert\vec\zeta'\rvert^2=\lvert\vec\zeta\rvert^2+1$ and $\vec\zeta\perp\vec\zeta'$: real dimension $6$ |
| subspaces | $\mathbb{B}_{\Psi}$: $q_t(e_t+i\vec u)$ with $q_t\in\mathbb{R}^{\times}$ and $\vec u\in S^2$; $\mathbb{B}_{\Phi}$: $q'_t(ie_t+\vec u)$ with $q'_t\in\mathbb{R}^{\times}$ and $\vec u\in S^2$; $\mathbb{B}_{C}$, $\mathbb{B}_{V}$, $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$: empty |
| matrix models | $L_{\mathrm{axf}}^2=2Q_tL_{\mathrm{axf}}$ and $L^2=2Q_tL$ with characteristic polynomial $X^2(X-2Q_t)^2$, determinant $0$, rank $2$; $A^2=2Q_tA$ with characteristic polynomial $X(X-2Q_t)$, determinant $0$, rank $1$ |
| geometry | Zariski-open and dense in $\mathcal{N}$; complex cone of complex dimension $3$ and real dimension $6$; smooth, connected; apex removed |
| elements | semisimple zero divisors; minimal polynomial $X(X-\digamma_{\mathrm{scl}})$ |
| Peirce decomposition | exists, unique, diagonal on $(e_+,e_-)$; the element occupies the $++$ corner of its own pair |
| Peirce coordinates | $Q_{\mathrm{id},+}=Q_t-iq_{\mathrm r}$, $Q_{\mathrm{id},-}=Q_t+iq_{\mathrm r}$, $Q_{\mathrm{nil},+}=q_{\mathrm r2}-iq_{\mathrm r3}$, $Q_{\mathrm{nil},-}=-q_{\mathrm r2}-iq_{\mathrm r3}$; $N=Q_{\mathrm{id},+}Q_{\mathrm{id},-}-Q_{\mathrm{nil},+}Q_{\mathrm{nil},-}$ |
| eigenbasis | normalised Peirce basis; unique with the normalisation fixed |
| spinors | $S_\pm=\mathbb{B}e_\pm$, Peirce carriers (minimal left ideals here); $L_{\tilde Q}=\operatorname{diag}(\digamma_{\mathrm{scl}},0)$ on each, $R_{\tilde Q}=\digamma_{\mathrm{scl}}$ on $S_+$ and $0$ on $S_-$ |
| centraliser | $\mathbb{C}[\tilde\Pi_{\mathrm{id}}]\cong\mathbb{C}\oplus\mathbb{C}$, with the four idempotents $0,e_t,\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}'$ |
| annihilators | two distinct planes meeting in $\mathbb{C}\tilde\Pi_{\mathrm{id}}'$, the kernel projector; $\tilde Q$ lies in neither |
| multiplication | $\Sigma_{01}\cdot\Sigma_{01}\subseteq\mathcal{N}$, with $\Sigma_{01}$, $0$ and $\Sigma_{00}\setminus\{0\}$ all attained |
| relation to the cones | $\Sigma_{01}=\mathcal{N}\setminus\mathcal S$; disjoint from $\mathcal S$; gradients independent on the stratum; intersection and tangency only on $\Sigma_{00}$ |
| place in the arrangement | the zero-divisor stratum: non-invertibility with full Radiality |

The stratum is the scaled idempotent stratum. It is the set of non-zero scalar multiples of non-trivial idempotents, the complement of the nilpotent stratum inside the null cone, and the one place in the degenerate half of the arrangement where the spectrum is as clean as it can be. Its elements are exactly those whose eigenvalues are one zero and one non-zero: the zero makes them zero divisors, the non-zero makes their spectral decomposition exist.

**In one line.**

$$
\boxed{\ \Sigma_{01}=\{\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}:\ \digamma_{\mathrm{scl}}\in\mathbb{C}^\times,\ \tilde\Pi_{\mathrm{id}}\ \text{non-trivial}\}=\{Q_t(e_t+\vec w):\ Q_t\in\mathbb{C}^\times,\ \vec w^2=e_t\}\ }
$$

$$
\boxed{\ \Sigma_{01}=\{N=0,\ B^2\neq0\},\qquad \digamma_{\mathrm{scl}}=2Q_t,\qquad \tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec w)\ }
$$

A scaled idempotent has scalar part $Q_t=\digamma_{\mathrm{scl}}/2\neq0$, vector square $B^2=-Q_t^2$, norm $0$, spectrum $\{\digamma_{\mathrm{scl}},0\}$ distinct, minimal polynomial $X(X-\digamma_{\mathrm{scl}})$ squarefree. It is Non-Regular Radial, semisimple, a zero divisor and non-invertible, and it lies wholly in the $++$ corner of its own Peirce pair. Its two families are the Hermitian $Q_t(e_t+i\vec u)$ and the generic $\tfrac{\digamma_{\mathrm{scl}}}{2}(e_t+\vec\zeta+i\vec\zeta')$ with $|\vec\zeta'|^2=|\vec\zeta|^2+1$ and $\vec\zeta\perp\vec\zeta'$. It is the **non-pure stratum** of the null cone, complementary to the nilpotents, which are the pure stratum.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Sigma_{ij}$ | the stratum with $i=1$ iff $\langle\tilde Q\rangle_{\natural}\neq0$, $j=1$ iff $B^2\neq0$ |
| $\Sigma_{01}$ | the Non-Regular Radial Stratum, this article |
| $\mathcal{N}=\{N=0\}$ | the null cone of the quaternionic norm |
| $\mathcal S=\{B^2=0\}$ | the non-radial cone |
| $\mathcal{N}_{\mathrm{np}}=\Sigma_{01}$ | the non-pure stratum of the null cone |
| $\mathbb{B}_{V}$, $\mathbb{B}_{H}$, $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the vector subspace, the quaternion subspace, the Hermitian and anti-Hermitian subspaces |
| $\tilde\Pi_{\mathrm{id}},\tilde\Pi_{\mathrm{id}}'=e_t-\tilde\Pi_{\mathrm{id}}$ | a non-trivial idempotent and its complement |
| $\vec{Ζ}=2\tilde\Pi_{\mathrm{id}}-e_t$ | the pure root of $+1$ attached to the idempotent, $\vec{Ζ}^2=e_t$ |
| $\vec w=\vec{Ζ}=\vec Q/Q_t$ | the root in the normal form $\tilde Q=Q_t(e_t+\vec w)$, with $\vec w\cdot\vec w=-1$ |
| $\vec\zeta,\vec\zeta'$ | the real and imaginary parts of the root, $\vec w=\vec\zeta+i\vec\zeta'$; the generic family has $\lvert\vec\zeta'\rvert^2=\lvert\vec\zeta\rvert^2+1$ and $\vec\zeta\perp\vec\zeta'$ |
| $q_{\mathrm r},q_{\mathrm r2},q_{\mathrm r3}$ | the components of $\vec Q$ on the declared frame $(\vec u_{\mathrm r},\vec u_{\mathrm r2},\vec u_{\mathrm r3})$ |
| $Q_{\mathrm{id},+},Q_{\mathrm{nil},+},Q_{\mathrm{nil},-},Q_{\mathrm{id},-}$ | the Peirce coordinates of the element, $Q_{\mathrm{id},+}=Q_t-iq_{\mathrm r}$ and so on |
| $\tilde\Pi_{\mathrm{id},\pm}=(e_t\pm\vec{Ζ})/2$ | the standard pair of a root |
| $E_{12}=(\vec e_x+i\vec e_y)/2$ | the nilpotent of the mixed corner $\mathbb{B}_{\mathrm{nil},+}$ |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication, with $L_{\tilde Q}^2=2Q_tL_{\tilde Q}$ |
| $A(\tilde Q)=\ker L_{\tilde Q}$ | the left annihilator, a right ideal |
| $B(\tilde Q)=\ker R_{\tilde Q}$ | the right annihilator, a left ideal; equal to $S_-$ |
| $S_\pm=\mathbb{B}e_\pm$ | the spinor spaces, the two Peirce copies |
| $Q_{2,ij}$ | the coordinates of a general element in the eigenbasis |
| $\mathsf M_2^{Q}$ | the matrix model attached to the eigenbasis |
| $L_{\mathrm{axf}}(\tilde Q)$ | the left regular matrix in the coefficient basis |
| $A=\mathsf M_2(\tilde Q)$ | the compressed $2\times2$ Pauli image |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the repeated $4\times4$ Pauli left matrix |

## Further Reading

- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for $\Sigma_{11}$, the generic stratum that avoids both cones.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the partner mixed stratum $\Sigma_{10}$, the scaled unipotents and the scalar line.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the construction in full generality, the normalisation, the expansion of an arbitrary biquaternion and the spinor reading.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the opposite corner $\Sigma_{00}$, the nilpotents and the origin.
- [Regularity and Non-Regularity in the Biquaternion Algebra](regularity-and-non-regularity-in-the-biquaternion-algebra.html), for the null cone and its two strata.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the spectral criterion and the non-radial cone.
- [Relations between the N Norm and the Regular and Radial Strata](relations-between-the-n-norm-and-the-regular-and-radial-strata.html), for the four strata and the comparison of the two cones.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the idempotent stratum as a class of zero divisors, with the status table.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce corners and the nilpotents $E_{ij}$.
- [Idempotents](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the root variety $\tilde{Ζ}^2=e_t$ and the idempotent manifold.
- [The Complete Polar Decomposition of a Regular Biquaternion](the-complete-polar-decomposition-of-a-regular-biquaternion.html), for the modulus $\varrho\,e^{i\theta_{\mathrm{pha}}}=\sqrt N$ and its failure at $\langle\tilde Q\rangle_{\natural}=0$.
- [Relations between the Biquaternion Exponential and the Fourier Kernel](relations-between-the-biquaternion-exponential-and-the-fourier-kernel.html), for the exponential as a Fourier kernel, the root supplied by the element and the Hermitian norm of the flow.
- [Potency, the N Norm and the Regular and Radial Strata](potency-the-n-norm-and-the-regular-and-radial-strata.html), for the classification of every element and the place of $\Sigma_{01}$ in it.
