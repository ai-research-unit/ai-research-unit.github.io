# __Scaled Idempotent Elements in the Biquaternion Algebra__

## Introduction

The biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and product $\tilde Q_1\tilde Q_2$. An element is written $\tilde Q=Q_te_t+\vec Q$, with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. Put

$$
B^2=Q_x^2+Q_y^2+Q_z^2,\qquad N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,
$$

so that

$$
\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q.
$$

The quaternionic conjugation is ${}^{\natural}$, and the Hermitian conjugation is ${}^{*}=\bar{\cdot}\circ{}^{\natural}$. The two subspaces used below are the Hermitian subspace $\mathbb{B}_{\Psi}=\{\tilde Q:\tilde Q^{*}=\tilde Q\}$ and the anti-Hermitian subspace $\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}$.

The four potency classes are read from the two quantities $N$ and $B^2$:

| class | condition | shape at scale one |
|---|---|---|
| nilpotent | $N=0$, $B^2=0$ | $\tilde Q^2=0$ |
| scaled idempotent | $N=0$, $B^2\neq0$ | non-zero multiple of a non-trivial idempotent |
| scaled unipotent | $N\neq0$, $B^2=0$ | non-zero multiple of a unipotent |
| apotent | $N\neq0$, $B^2\neq0$ | no non-zero multiple is nilpotent, idempotent or unipotent |

This article treats the **scaled idempotent elements**: the non-zero complex multiples of the non-trivial idempotents. It gives their characterisation and normal form, their parametrisation, their description in the Hermitian and anti-Hermitian subspaces, and their three matrix representations in those two subspaces.

**Scope.** The product is the plain product of *Introduction to the Algebra of Biquaternions*; the coordinates and the conjugations are those of *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra*; the square of an element is *The Square of an Element in the Biquaternion Algebra*; the idempotents are *The Square Roots of One and the Idempotents of the Biquaternion Algebra*. The matrix models are *Matrix Representations Conventions*, *$M_4(\mathbb{C})$ Axis-Free Representation*, *$M_2(\mathbb{C})$ Pauli Representation* and *$M_4(\mathbb{C})$ Pauli Representation*.

## Definition and Characterisation

**Definition.** A **scaled idempotent** is an element of the form $\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$, with $\digamma_{\mathrm{scl}}\in\mathbb{C}^{\times}$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent, that is $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}$. The class is

$$
\mathcal{N}_{\mathrm{sid}}=\{\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}\ :\ \digamma_{\mathrm{scl}}\in\mathbb{C}^{\times},\ \tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},\ \tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}\}.
$$

**Theorem (five descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q$ is a scaled idempotent;

(ii) $N=0$ and $B^2\neq0$;

(iii) $N=0$ and $Q_t\neq0$;

(iv) $\tilde Q^2=2Q_t\tilde Q$ with $Q_t\neq0$;

(v) the eigenvalues of $\tilde Q$ are $2Q_t$ and $0$, with $Q_t\neq0$.

*Proof.* (i) $\iff$ (ii): a non-trivial idempotent has scalar part $\tfrac12$. Writing $\tilde\Pi_{\mathrm{id}}=p e_t+\vec\Pi$ with $\vec\Pi\neq0$, the equation $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ gives $2p\vec\Pi=\vec\Pi$, hence $p=\tfrac12$; then $B^2(\tilde\Pi_{\mathrm{id}})=-\tfrac14$ and $N(\tilde\Pi_{\mathrm{id}})=0$. Therefore $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ has $N=0$ and $B^2=-\digamma_{\mathrm{scl}}^2/4\neq0$. Conversely, if $N=0$ and $B^2\neq0$, put $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$; the formula below gives $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$, and it is non-trivial because $B^2\neq0$. (ii) $\iff$ (iii): on $N=Q_t^2+B^2=0$ one has $B^2=-Q_t^2$, so $B^2\neq0$ exactly when $Q_t\neq0$. (iii) $\iff$ (iv): the identity $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$, with $B^2=-Q_t^2$, gives $\tilde Q^2=2Q_t^2e_t+2Q_t\vec Q=2Q_t\tilde Q$; conversely, comparing central parts in $\tilde Q^2=2Q_t\tilde Q$ gives $Q_t^2-B^2=2Q_t^2$, hence $B^2=-Q_t^2\neq0$. (iii) $\iff$ (v): the characteristic polynomial is $X^2-2Q_tX+N$; when $N=0$ it is $X(X-2Q_t)$, so the eigenvalues are $0$ and $2Q_t$, and the second is non-zero exactly when $Q_t\neq0$.

**Corollary (a bijection).** The map

$$
\mathbb{C}^{\times}\times\{\text{non-trivial idempotents}\}\longrightarrow\mathcal{N}_{\mathrm{sid}},\qquad (\digamma_{\mathrm{scl}},\tilde\Pi_{\mathrm{id}})\mapsto \digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}
$$

is a bijection. The coefficient and the idempotent are fixed by the element:

$$
\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad \digamma_{\mathrm{scl}}=2Q_t\in\mathbb{C}^{\times}.
$$

**Remark (coefficient and potency).** The reciprocal $\digamma_{\mathrm{ptc}}=1/(2Q_t)$ is the potency: it is the scalar at which $\tilde Q$ becomes an idempotent. The coefficient of the idempotent shape is $\digamma_{\mathrm{scl}}=2Q_t$. Both are read off the element.

**Normal form.** Divide the element by its scalar part. Since $B^2=-Q_t^2$, the pure vector

$$
\vec w=\frac{\vec Q}{Q_t}
$$

satisfies $\vec w^2=e_t$. A pure vector has $\vec w^2=-(\vec w\cdot\vec w)e_t$, so this is the single complex equation $\vec w\cdot\vec w=-1$. Hence

$$
\boxed{\ \tilde Q=Q_t\bigl(e_t+\vec w\bigr),\qquad Q_t\in\mathbb{C}^{\times},\quad \vec w\in\mathbb{B}_{V},\quad \vec w^2=e_t,\ }
$$

and the idempotent is $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec w)$.

## Parametrisation

**The general parametrisation.** The normal form above is one parametrisation: two real parameters from $Q_t\in\mathbb{C}^{\times}$ and four real parameters from the quadric $\{\vec w\in\mathbb{B}_V:\vec w\cdot\vec w=-1\}$, of complex dimension two and real dimension four. The total is complex dimension three and real dimension six.

**The component form.** Write $\vec w=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$. Then

$$
\vec w\cdot\vec w=(|\vec\zeta|^2-|\vec\zeta'|^2)+2i\,\vec\zeta\cdot\vec\zeta',
$$

so the root equation $\vec w\cdot\vec w=-1$ is the pair of real conditions

$$
|\vec\zeta'|^2=|\vec\zeta|^2+1,\qquad \vec\zeta\perp\vec\zeta'.
$$

Thus every scaled idempotent is

$$
\boxed{\ \tilde Q=\frac{\digamma_{\mathrm{scl}}}{2}\bigl(e_t+\vec\zeta+i\vec\zeta'\bigr),\qquad \digamma_{\mathrm{scl}}\in\mathbb{C}^{\times},\quad |\vec\zeta'|^2=|\vec\zeta|^2+1,\quad \vec\zeta\perp\vec\zeta'.\ }
$$

The real parameters are two from $\digamma_{\mathrm{scl}}$, three from $\vec\zeta$, and one from the position of $\vec\zeta'$ on the circle $\sqrt{|\vec\zeta|^2+1}\,S^1$ in the plane perpendicular to $\vec\zeta$: six in all.

**The Hermitian family.** Take the root imaginary, $\vec w=i\vec u$ with $\vec u\in S^2\subset\mathbb{R}^3$. Then $\vec w\cdot\vec w=-|\vec u|^2=-1$, so the root equation holds. The family is

$$
\tilde Q=Q_t\bigl(e_t+i\vec u\bigr)=\frac{\digamma_{\mathrm{scl}}}{2}\bigl(e_t+i\vec u\bigr).
$$

Its further description in $\mathbb{B}_{\Psi}$ is given below. It has real dimension four: two parameters from $Q_t$ and two from $\vec u$.

## The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3.
$$

Then $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The conditions $N=0$ and $B^2\neq0$ give $q_t\neq0$ and $|\vec q|=|q_t|$. Hence

$$
\mathcal{N}_{\mathrm{sid}}\cap\mathbb{B}_{\Psi}
=\{q_t(e_t+i\vec u):\ q_t\in\mathbb{R}^{\times},\ \vec u\in S^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=q_t(e_t+i\vec u),\qquad q_t\in\mathbb{R}^{\times},\quad \vec u\in S^2.\ }
$$

The normal form is

$$
\tilde Q=c\,\tilde\Pi_{\mathrm{id}},\qquad c=2q_t\in\mathbb{R}^{\times},\qquad \tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+i\vec u),
$$

with $\tilde\Pi_{\mathrm{id}}$ Hermitian and idempotent. The eigenvalues are $2q_t$ and $0$, and $B^2=-q_t^2$. Thus every Hermitian scaled idempotent is a non-zero real multiple of a Hermitian idempotent.

## The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_t e_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3.
$$

Then $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The conditions $N=0$ and $B^2\neq0$ give $r_t\neq0$ and $|\vec r|=|r_t|$. Hence

$$
\mathcal{N}_{\mathrm{sid}}\cap\mathbb{B}_{\Phi}
=\{r_t(i e_t+\vec u):\ r_t\in\mathbb{R}^{\times},\ \vec u\in S^2\}.
$$

A parametrisation is

$$
\boxed{\ \tilde Q=r_t(i e_t+\vec u),\qquad r_t\in\mathbb{R}^{\times},\quad \vec u\in S^2.\ }
$$

The normal form is

$$
\tilde Q=c\,\tilde\Pi_{\mathrm{id}},\qquad c=2ir_t\in i\mathbb{R}^{\times},\qquad \tilde\Pi_{\mathrm{id}}=\tfrac12(e_t-i\vec u),
$$

with $\tilde\Pi_{\mathrm{id}}$ Hermitian and idempotent. The eigenvalues are $2ir_t$ and $0$, and $B^2=r_t^2$. Thus every anti-Hermitian scaled idempotent is a non-zero purely imaginary multiple of a Hermitian idempotent.

Multiplication by $i$ sends $q_t(e_t+i\vec u)$ to $q_t(ie_t-\vec u)$ and $r_t(ie_t+\vec u)$ to $-r_t(e_t-i\vec u)$. Since $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, the scaled idempotent class is preserved and its Hermitian and anti-Hermitian halves are exchanged. The inverse move is multiplication by $-i$.

## The Elements

Let $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ be a scaled idempotent, with $\digamma_{\mathrm{scl}}=2Q_t\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent. Put $\tilde\Pi_{\mathrm{id}}'=e_t-\tilde\Pi_{\mathrm{id}}$.

**Eigenvalues and minimal polynomial.** The eigenvalues are $\digamma_{\mathrm{scl}}=2Q_t$ and $0$, distinct. The element is semisimple, with minimal polynomial $X(X-\digamma_{\mathrm{scl}})$. Its two eigenvalue idempotents are

$$
e_+=\tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad e_-=e_t-\tilde\Pi_{\mathrm{id}},
$$

with $\tilde Qe_+=\digamma_{\mathrm{scl}}e_+$, $\tilde Qe_-=0$, $e_+^2=e_+$, $e_-^2=e_-$, $e_+e_-=0$ and $e_++e_-=e_t$.

**Powers.** For $n\geq1$,

$$
\tilde Q^n=\digamma_{\mathrm{scl}}^n\tilde\Pi_{\mathrm{id}}.
$$

In particular $\tilde Q^2=2Q_t\tilde Q$, and the element is not invertible because $N=0$.

**Centraliser.** The centraliser is the plane

$$
\mathbb{C}[\tilde Q]=\{a\tilde\Pi_{\mathrm{id}}+b\tilde\Pi_{\mathrm{id}}'\ :\ a,b\in\mathbb{C}\}\cong\mathbb{C}\oplus\mathbb{C}.
$$

Its idempotents are $0$, $e_t$, $\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}'$.

**Annihilators.** The left and right annihilators

$$
A(\tilde Q)=\ker L_{\tilde Q}=\{\tilde X:\tilde Q\tilde X=0\},\qquad
B(\tilde Q)=\ker R_{\tilde Q}=\{\tilde X:\tilde X\tilde Q=0\}
$$

are complex planes. Since $\tilde Q\tilde X=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}\tilde X$, the left annihilator is the set of $\tilde X$ with $\tilde\Pi_{\mathrm{id}}\tilde X=0$; the right annihilator is the set of $\tilde X$ with $\tilde X\tilde\Pi_{\mathrm{id}}=0$. Their intersection is the line $\mathbb{C}\tilde\Pi_{\mathrm{id}}'$ of the eigenvalue-zero idempotent. The line of $\tilde Q$ lies in neither annihilator, because $\tilde Q^2=\digamma_{\mathrm{scl}}\tilde Q\neq0$.

**One-sided multiplication.** Left multiplication satisfies

$$
L_{\tilde Q}^2=\digamma_{\mathrm{scl}}L_{\tilde Q}=2Q_tL_{\tilde Q},
$$

and the same identity holds for $R_{\tilde Q}$. Both operators have rank two, with images $\mathbb{B}\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}\mathbb{B}$ and kernels the two annihilator planes. They are projections up to the scalar $2Q_t$, not square-zero operators.

**Products.** If $\tilde Q_2$ is another scaled idempotent or a nilpotent, $N(\tilde Q_2\tilde Q)=N(\tilde Q_2)N(\tilde Q)=0$, so every product with a scaled idempotent stays on the hypersurface $N=0$; the product may be zero, a nilpotent, or a scaled idempotent.

## The Three Matrix Representations

The three matrix models are: the axis-free $4\times4$ left regular matrix $L_{\mathrm{axf}}$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. For a scaled idempotent the matrix satisfies the same quadratic identity as the element: $M^2=2Q_tM$. The right matrices have the same trace, determinant, eigenvalues and identity.

### The $M_4(\mathbb{C})$ Axis-Free Representation

In the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ the left regular matrix is

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix}.
$$

For a scaled idempotent, $N=0$, $B^2=-Q_t^2\neq0$, and $L_{\mathrm{axf}}(\tilde Q)^2=2Q_tL_{\mathrm{axf}}(\tilde Q)$. The matrix has trace $4Q_t$, determinant zero, characteristic polynomial

$$
X^2(X-2Q_t)^2,
$$

and rank two. In the normal form $\tilde Q=Q_t(e_t+\vec w)$ with $\vec w=w_x\vec e_x+w_y\vec e_y+w_z\vec e_z$ and $w_x^2+w_y^2+w_z^2=-1$,

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t
\begin{pmatrix}
1&-w_x&-w_y&-w_z\\
w_x&1&-w_z&w_y\\
w_y&w_z&1&-w_x\\
w_z&-w_y&w_x&1
\end{pmatrix}.
$$

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}.
$$

For a scaled idempotent, $\det A=N=0$ and $\operatorname{tr}A=2Q_t\neq0$. The eigenvalues are $2Q_t$ and $0$, the matrix has rank one, and $A^2=2Q_tA$. In the normal form,

$$
A=Q_t\bigl(\mathrm I_2+\mathsf M_2(\vec w)\bigr),\qquad
\mathsf M_2(\vec w)=
\begin{pmatrix}
-iw_z&-iw_x-w_y\\
-iw_x+w_y&iw_z
\end{pmatrix},
\qquad
\mathsf M_2(\vec w)^2=\mathrm I_2,\quad \det\mathsf M_2(\vec w)=-1.
$$

Hence $\mathrm I_2+\mathsf M_2(\vec w)$ is the rank-one projector of eigenvalue one and zero.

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

For a scaled idempotent the block satisfies $\det A=0$, $\operatorname{tr}A=2Q_t\neq0$, and $A^2=2Q_tA$. The full matrix has trace $4Q_t$, determinant zero, characteristic polynomial $X^2(X-2Q_t)^2$, rank two, and $L(\tilde Q)^2=2Q_tL(\tilde Q)$. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties.

### The Forms in the Hermitian Subspace

Write $\tilde Q=q_t(e_t+i\vec u)$ with $q_t\in\mathbb{R}^{\times}$ and $\vec u=(u_x,u_y,u_z)\in S^2$. Thus the vector coefficients are $Q_x=iq_tu_x$, $Q_y=iq_tu_y$, $Q_z=iq_tu_z$.

**Axis-free.**

$$
L_{\mathrm{axf}}(\tilde Q)=q_t
\begin{pmatrix}
1&-i u_x&-i u_y&-i u_z\\
i u_x&1&-i u_z&i u_y\\
i u_y&i u_z&1&-i u_x\\
i u_z&-i u_y&i u_x&1
\end{pmatrix}.
$$

Its trace is $4q_t$, its determinant is zero, its characteristic polynomial is $X^2(X-2q_t)^2$, and its rank is two.

**Pauli $2\times2$.** With $q_t$ real and $q'_k=q_tu_k$,

$$
A_{\Psi}=q_t
\begin{pmatrix}
1+u_z&u_x-i u_y\\
u_x+i u_y&1-u_z
\end{pmatrix},
\qquad A_{\Psi}^2=2q_tA_{\Psi},\quad \operatorname{tr}A_{\Psi}=2q_t,\quad \det A_{\Psi}=0.
$$

The matrix is Hermitian of rank one, with eigenvalues $2q_t$ and $0$.

**Pauli $4\times4$.** The left matrix is $\mathrm I_2\otimes A_{\Psi}$, namely

$$
L(\tilde Q)=
\begin{pmatrix}
q_t(1+u_z)&q_t(u_x-iu_y)&0&0\\
q_t(u_x+iu_y)&q_t(1-u_z)&0&0\\
0&0&q_t(1+u_z)&q_t(u_x-iu_y)\\
0&0&q_t(u_x+iu_y)&q_t(1-u_z)
\end{pmatrix}.
$$

It has trace $4q_t$, determinant zero, and eigenvalues $2q_t$ and $0$, each twice.

### The Forms in the Anti-Hermitian Subspace

Write $\tilde Q=r_t(i e_t+\vec u)$ with $r_t\in\mathbb{R}^{\times}$ and $\vec u=(u_x,u_y,u_z)\in S^2$. Thus $Q_t=ir_t$ and $Q_x=r_tu_x$, $Q_y=r_tu_y$, $Q_z=r_tu_z$.

**Axis-free.**

$$
L_{\mathrm{axf}}(\tilde Q)=r_t
\begin{pmatrix}
i&-u_x&-u_y&-u_z\\
u_x&i&-u_z&u_y\\
u_y&u_z&i&-u_x\\
u_z&-u_y&u_x&i
\end{pmatrix}.
$$

Its trace is $4ir_t$, its determinant is zero, its characteristic polynomial is $X^2(X-2ir_t)^2$, and its rank is two.

**Pauli $2\times2$.**

$$
A_{\Phi}=r_t
\begin{pmatrix}
i(1-u_z)&-i u_x-u_y\\
-i u_x+u_y&i(1+u_z)
\end{pmatrix},
\qquad A_{\Phi}^2=2ir_tA_{\Phi},\quad \operatorname{tr}A_{\Phi}=2ir_t,\quad \det A_{\Phi}=0.
$$

The matrix is anti-Hermitian of rank one, with eigenvalues $2ir_t$ and $0$.

**Pauli $4\times4$.** The left matrix is $\mathrm I_2\otimes A_{\Phi}$, namely

$$
L(\tilde Q)=
\begin{pmatrix}
i r_t(1-u_z)&r_t(-i u_x-u_y)&0&0\\
r_t(-i u_x+u_y)&i r_t(1+u_z)&0&0\\
0&0&i r_t(1-u_z)&r_t(-i u_x-u_y)\\
0&0&r_t(-i u_x+u_y)&i r_t(1+u_z)
\end{pmatrix}.
$$

It has trace $4ir_t$, determinant zero, and eigenvalues $2ir_t$ and $0$, each twice.

## Summary

| question | answer |
|---|---|
| definition | $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\digamma_{\mathrm{scl}}\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent |
| descriptions | $N=0$ and $B^2\neq0$; $N=0$ and $Q_t\neq0$; $\tilde Q^2=2Q_t\tilde Q$ with $Q_t\neq0$; eigenvalues $2Q_t$ and $0$ |
| normal form | $\tilde Q=Q_t(e_t+\vec w)$ with $Q_t\in\mathbb{C}^{\times}$ and $\vec w^2=e_t$; $\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t+\vec w)$ |
| parametrisation | $\tilde Q=\tfrac{\digamma_{\mathrm{scl}}}{2}(e_t+\vec\zeta+i\vec\zeta')$ with $\digamma_{\mathrm{scl}}\in\mathbb{C}^{\times}$, $|\vec\zeta'|^2=|\vec\zeta|^2+1$, $\vec\zeta\perp\vec\zeta'$ |
| Hermitian subspace | $\tilde Q=q_t(e_t+i\vec u)$, $q_t\in\mathbb{R}^{\times}$, $\vec u\in S^2$ |
| anti-Hermitian subspace | $\tilde Q=r_t(i e_t+\vec u)$, $r_t\in\mathbb{R}^{\times}$, $\vec u\in S^2$ |
| coefficient | $\digamma_{\mathrm{scl}}=2Q_t$, and potency $\digamma_{\mathrm{ptc}}=1/(2Q_t)$ |
| eigenvalues | $2Q_t$ and $0$ |
| matrix identity | $M^2=2Q_tM$ in all three models |
| ranks | $2$ in the axis-free model, $1$ in the Pauli $2\times2$ model, $2$ in the Pauli $4\times4$ model |

**In one line.** A scaled idempotent is a non-zero complex multiple of a non-trivial idempotent: $N=0$ and $B^2\neq0$, with $\tilde Q^2=2Q_t\tilde Q$, normal form $Q_t(e_t+\vec w)$ with $\vec w^2=e_t$, Hermitian slice $q_t(e_t+i\vec u)$, anti-Hermitian slice $r_t(i e_t+\vec u)$, and rank-one blocks repeated twice in the $4\times4$ models.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | a biquaternion and its scalar-vector decomposition |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic quantity of the element |
| $\tilde Q^{*}$ | the Hermitian conjugation |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and anti-Hermitian subspaces |
| $\tilde\Pi_{\mathrm{id}}$ | a non-trivial idempotent |
| $\digamma_{\mathrm{scl}}$, $\digamma_{\mathrm{ptc}}$ | coefficient of the shape, and potency $1/\digamma_{\mathrm{scl}}$ |
| $\vec w$ | the pure root $\vec Q/Q_t$ with $\vec w^2=e_t$ |
| $\vec\zeta,\vec\zeta'$ | real vectors in $\vec w=\vec\zeta+i\vec\zeta'$ |
| $q_t,\vec u$ | Hermitian parameters in $\tilde Q=q_t(e_t+i\vec u)$ |
| $r_t,\vec u$ | anti-Hermitian parameters in $\tilde Q=r_t(i e_t+\vec u)$ |
| $L_{\mathrm{axf}}(\tilde Q)$ | the left regular matrix in the coefficient basis |
| $A=\mathsf M_2(\tilde Q)$ | the compressed $2\times2$ Pauli image |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the repeated $4\times4$ Pauli left matrix |

## Further Reading

- [Introduction to the Algebra of Biquaternions](introduction-to-the-algebra-of-biquaternions.html), for the algebra, its basis and its multiplication table.
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the coordinates and the conjugations ${}^{\natural}$ and ${}^{*}$.
- [The Square of an Element in the Biquaternion Algebra](the-square-of-an-element-in-the-biquaternion-algebra.html), for the identity $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$.
- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the idempotents $\tfrac12(e_t+\vec w)$ with $\vec w^2=e_t$.
- [N-Degenerate Elements in the Biquaternion Algebra](n-degenerate-elements-in-the-biquaternion-algebra.html), for the zero divisors and the annihilators.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two subspaces and the matrix forms in the three models.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the three matrix models and their relations.
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the coefficient basis and the regular matrices $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$.
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the isomorphism $\mathsf M_2$ and its trace and determinant.
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the repeated block $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$.
