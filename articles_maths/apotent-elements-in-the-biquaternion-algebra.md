# __Apotent Elements in the Biquaternion Algebra__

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

This article treats the **apotent elements**. It defines potency and apotency, proves that the four classes partition the algebra, gives the parametrisations of the apotent elements, their description in the Hermitian and anti-Hermitian subspaces, and their three matrix representations in those two subspaces.

**Scope.** The product is the plain product of *Introduction to the Algebra of Biquaternions*; the coordinates and the conjugations are those of *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra*; the square of an element is *The Square of an Element in the Biquaternion Algebra*. The matrix models are *Matrix Representations Conventions*, *$M_4(\mathbb{C})$ Axis-Free Representation*, *$M_2(\mathbb{C})$ Pauli Representation* and *$M_4(\mathbb{C})$ Pauli Representation*.

## Potency and Apotency

**Definition (potency).** A scalar $c\in\mathbb{C}^{\times}$ is a **potency** of $\tilde Q\in\mathbb{B}$ when $c\tilde Q$ is nilpotent, idempotent or unipotent. An element is **potent** when it has a potency, and **apotent** when it has none. An element is a **non-trivial apotent**; the origin is not apotent, since every non-zero multiple of it is nilpotent.

**Definition (the four classes).** The three scaled classes are

$$
\mathcal{N}_{\mathrm{nil}}=\{\tilde Q:\tilde Q^2=0\},
$$

$$
\mathcal{N}_{\mathrm{sid}}=\{\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}:\ \digamma_{\mathrm{scl}}\in\mathbb{C}^{\times},\ \tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},\ \tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}\},
$$

$$
\mathcal{N}_{\mathrm{suni}}=\{Q_tu:\ Q_t\in\mathbb{C}^{\times},\ u\in\mathbb{B},\ (u-e_t)^2=0\}.
$$

The fourth class is the apotent set

$$
\mathcal{N}_{\mathrm{apo}}=\{\tilde Q:\text{ no }c\in\mathbb{C}^{\times}\text{ makes }c\tilde Q\text{ nilpotent, idempotent or unipotent}\}.
$$

**Theorem (partition by $N$ and $B^2$).** The algebra $\mathbb{B}$ is the disjoint union

$$
\boxed{\ \mathbb{B}=\mathcal{N}_{\mathrm{apo}}\;\sqcup\;\mathcal{N}_{\mathrm{sid}}\;\sqcup\;\mathcal{N}_{\mathrm{suni}}\;\sqcup\;\mathcal{N}_{\mathrm{nil}},\ }
$$

and the four members are described by the signs of vanishing of $N$ and $B^2$:

| class | condition |
|---|---|
| $\mathcal{N}_{\mathrm{nil}}$ | $N=0$, $B^2=0$ |
| $\mathcal{N}_{\mathrm{sid}}$ | $N=0$, $B^2\neq0$ |
| $\mathcal{N}_{\mathrm{suni}}$ | $N\neq0$, $B^2=0$ |
| $\mathcal{N}_{\mathrm{apo}}$ | $N\neq0$, $B^2\neq0$ |

In particular,

$$
\boxed{\ \tilde Q\text{ is apotent}\iff N(\tilde Q)\neq0\ \text{and}\ B^2(\tilde Q)\neq0.\ }
$$

*Proof.* The descriptions of the three non-apotent classes are proved in the companion articles: for nilpotent, $\tilde Q^2=0$ is equivalent to $Q_t=0$ and $B^2=0$, which is equivalent to $N=0$ and $B^2=0$; for scaled idempotent, $\tilde Q=\digamma_{\mathrm{scl}}\tilde\Pi_{\mathrm{id}}$ with $\tilde\Pi_{\mathrm{id}}$ non-trivial is equivalent to $N=0$ and $B^2\neq0$; for scaled unipotent, $\tilde Q=Q_tu$ with $(u-e_t)^2=0$ is equivalent to $N\neq0$ and $B^2=0$. These three conditions are mutually exclusive, and their complement in the four quadrants of $(N,B^2)$ is $N\neq0$, $B^2\neq0$.

It remains to identify this complement with the apotent set. Let $\tilde Q$ satisfy $N\neq0$, $B^2\neq0$. If $c\in\mathbb{C}^{\times}$ makes $c\tilde Q$ nilpotent, then $N(c\tilde Q)=c^2N(\tilde Q)=0$, contradiction. If $c\tilde Q$ is idempotent, two cases occur. For a non-trivial idempotent $c\tilde Q$, $N(c\tilde Q)=0$, again a contradiction. For the trivial idempotent $c\tilde Q=e_t$, the scalar part of $\tilde Q$ is $1/c$ and its vector part is zero, hence $B^2(\tilde Q)=0$, a contradiction. If $c\tilde Q$ is unipotent, then $c\tilde Q=e_t+n$ with $n^2=0$ and pure vector part, so $B^2(c\tilde Q)=0$, hence $B^2(\tilde Q)=0$, a contradiction. Therefore $\tilde Q$ has no potency.

Conversely, if $\tilde Q$ is not in one of the three displayed classes, then it lies in the fourth quadrant $N\neq0$, $B^2\neq0$, by the partition already proved, and the preceding paragraph shows that it has no potency. This proves the partition and the boxed criterion.

**Open dense set.** The complement of the two quadrics $N=0$ and $B^2=0$ is a non-empty Zariski-open subset of $\mathbb{C}^4$. It is dense and has real dimension eight. The apotent elements are the generic elements of $\mathbb{B}$.

**Corollary (complement).** The potent elements are exactly the union of the two quadrics:

$$
\mathbb{B}\setminus\mathcal{N}_{\mathrm{apo}}=\{\tilde Q:N(\tilde Q)=0\ \text{or}\ B^2(\tilde Q)=0\}.
$$

## Parametrisation

**The coordinate parametrisation.** By the boxed criterion, the apotent set is

$$
\boxed{\ \mathcal{N}_{\mathrm{apo}}=\{Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z:\ Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0,\ Q_x^2+Q_y^2+Q_z^2\neq0\}.}
$$

It is the complex dimension-four space $\mathbb{C}^4$ with two complex hypersurfaces removed. The real parameters are the eight real coordinates of $Q_t,Q_x,Q_y,Q_z$. The condition $B^2\neq0$ excludes the vector part zero; the condition $N\neq0$ excludes the two isotropic scalar values for a given non-zero vector part.

**The eigenvalue form.** Put $\lambda_\pm=Q_t\pm iB$, where $B$ is any square root of $B^2$. Since $B^2\neq0$, the two eigenvalues are distinct, and each is non-zero because $\lambda_+\lambda_-=N\neq0$. They satisfy

$$
\lambda_++\lambda_-=2Q_t,\qquad \lambda_+\lambda_-=N,\qquad \lambda_+-\lambda_-=2iB.
$$

Define the pure vector root

$$
\vec Z=\frac{\vec Q}{iB}=-\frac{i\vec Q}{B}.
$$

Then $\vec Z^2=e_t$, since $\vec Q^2=-B^2e_t$. The pair

$$
\Pi_+=\tfrac12(e_t+\vec Z),\qquad \Pi_-=\tfrac12(e_t-\vec Z)
$$

are two complementary idempotents, with $\Pi_++\Pi_-=e_t$, $\Pi_+\Pi_-=0$, and $\Pi_\pm^2=\Pi_\pm$. Direct substitution gives

$$
\boxed{\ \tilde Q=\lambda_+\Pi_++\lambda_-\Pi_-=\tfrac12(\lambda_++\lambda_-)e_t+\tfrac12(\lambda_+-\lambda_-)\vec Z,\quad \lambda_\pm\in\mathbb{C}^{\times},\ \lambda_+\neq\lambda_-,\ }
$$

with $\vec Z$ a pure root of $e_t$. Conversely, every such expression is apotent: its eigenvalues are $\lambda_+\neq\lambda_-$ and both are non-zero, so $N=\lambda_+\lambda_-\neq0$, and its vector part is $\tfrac12(\lambda_+-\lambda_-)\vec Z\neq0$ with square $-(\lambda_+-\lambda_-)^2/4\,e_t$, so $B^2=-(\lambda_+-\lambda_-)^2/4\neq0$.

Changing the square root $B$ to $-B$ swaps $\lambda_+$ and $\lambda_-$ and replaces $\vec Z$ by $-\vec Z$; the element is unchanged. Thus the parameters $(\lambda_+,\lambda_-,\vec Z)$ count each apotent twice. With ordered $(\lambda_+,\lambda_-)$ the count is unique: the equation above is the unique decomposition into the two eigenvalue idempotents of $\tilde Q$.

**The root parametrisation.** Write $\vec Z=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'\in\mathbb{R}^3$. Since $\vec Z^2=-(\vec Z\cdot\vec Z)e_t$, the equation $\vec Z^2=e_t$ is

$$
|\vec\zeta|^2-|\vec\zeta'|^2=-1,\qquad \vec\zeta\cdot\vec\zeta'=0,
$$

that is,

$$
|\vec\zeta'|^2=|\vec\zeta|^2+1,\qquad \vec\zeta\perp\vec\zeta'.
$$

Equivalently, for $r=|\vec\zeta|\geq0$,

$$
\vec Z=r\vec u+i\sqrt{r^2+1}\,\vec u_\perp,\qquad \vec u,\vec u_\perp\in S^2,\quad \vec u\perp\vec u_\perp.
$$

The root parameter space is the real four-dimensional quadric $\{(\vec\zeta,\vec\zeta')\in\mathbb{R}^6:|\vec\zeta'|^2=|\vec\zeta|^2+1,\ \vec\zeta\perp\vec\zeta'\}$. Together with the two complex eigenvalues $\lambda_\pm$ on the open set $\lambda_\pm\in\mathbb{C}^{\times}$, $\lambda_+\neq\lambda_-$, this gives the eight real parameters of the apotent set, modulo the two-to-one involution $(\lambda_+,\lambda_-,\vec Z)\leftrightarrow(\lambda_-,\lambda_+,-\vec Z)$.

## The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_te_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3.
$$

Then $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The conditions $N\neq0$ and $B^2\neq0$ are

$$
\vec q\neq0,\qquad q_t^2\neq|\vec q|^2.
$$

Write $\vec q=q\vec u$ with $q=|\vec q|>0$ and $\vec u\in S^2$. Then

$$
\boxed{\ \mathcal{N}_{\mathrm{apo}}\cap\mathbb{B}_{\Psi}
=\{q_te_t+i q\vec u:\ q_t\in\mathbb{R},\ q>0,\ \vec u\in S^2,\ q_t\neq\pm q\}.}
$$

The eigenvalue form is particularly simple: $B^2=-q^2$, so take $B=iq$ and then

$$
\lambda_\pm=q_t\mp q,\qquad \vec Z=-\frac{i(i q\vec u)}{i q}=-i\vec u,\qquad \Pi_\pm=\tfrac12(e_t\mp i\vec u).
$$

Thus $\Pi_+$ and $\Pi_-$ are Hermitian idempotents, and

$$
\tilde Q=(q_t-q)\tfrac12(e_t-i\vec u)+(q_t+q)\tfrac12(e_t+i\vec u).
$$

The two eigenvalues are the distinct real numbers $q_t-q$ and $q_t+q$, both non-zero by $q_t\neq\pm q$. The real parameters are one for $q_t$, one for $q>0$ and two for $\vec u\in S^2$: four in all, the real dimension of the apotent set inside $\mathbb{B}_{\Psi}\cong\mathbb{R}^4$.

## The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_te_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3.
$$

Then $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The conditions $N\neq0$ and $B^2\neq0$ are

$$
\vec r\neq0,\qquad r_t^2\neq|\vec r|^2.
$$

Write $\vec r=r\vec u$ with $r=|\vec r|>0$ and $\vec u\in S^2$. Then

$$
\boxed{\ \mathcal{N}_{\mathrm{apo}}\cap\mathbb{B}_{\Phi}
=\{i r_te_t+r\vec u:\ r_t\in\mathbb{R},\ r>0,\ \vec u\in S^2,\ r_t\neq\pm r\}.}
$$

Here $B^2=r^2$, so take $B=r$ and then

$$
\lambda_\pm=i(r_t\pm r),\qquad \vec Z=-\frac{i\vec r}{r}=-i\vec u,\qquad \Pi_\pm=\tfrac12(e_t\mp i\vec u).
$$

The two idempotents $\Pi_\pm$ are Hermitian, and

$$
\tilde Q=i(r_t+r)\tfrac12(e_t-i\vec u)+i(r_t-r)\tfrac12(e_t+i\vec u).
$$

The two eigenvalues are the distinct purely imaginary numbers $i(r_t\pm r)$, both non-zero by $r_t\neq\pm r$. The real parameters are one for $r_t$, one for $r>0$ and two for $\vec u\in S^2$: four in all.

Multiplication by $i$ sends the Hermitian parametrisation $q_te_t+i q\vec u$ to $i q_te_t-q\vec u$. Since $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$, it preserves the apotent set and exchanges the Hermitian and anti-Hermitian halves. The inverse move is multiplication by $-i$.

## The Elements

Let $\tilde Q$ be apotent, with eigenvalues $\lambda_\pm=Q_t\pm iB$, distinct and non-zero, and eigenvalue idempotents $\Pi_\pm$.

**Semisimplicity.** The minimal polynomial is $(X-\lambda_+)(X-\lambda_-)$, because $\lambda_+\neq\lambda_-$ and $\tilde Q$ is not scalar: if $\tilde Q=Q_te_t$, then $B^2=0$, excluded. Hence $\tilde Q$ is diagonalisable in the sense of the algebra:

$$
\tilde Q=\lambda_+\Pi_++\lambda_-\Pi_-,\qquad \Pi_\pm^2=\Pi_\pm,\quad \Pi_+\Pi_-=0,\quad \Pi_++\Pi_-=e_t.
$$

**Powers.** For every integer $n\geq1$,

$$
\tilde Q^n=\lambda_+^n\Pi_++\lambda_-^n\Pi_-.
$$

For negative integers, $\tilde Q^{-n}=\lambda_+^{-n}\Pi_++\lambda_-^{-n}\Pi_-$, because both eigenvalues are non-zero.

**Invertibility.** $N=\lambda_+\lambda_-\neq0$, so every apotent element is invertible, and

$$
\tilde Q^{-1}=\lambda_+^{-1}\Pi_++\lambda_-^{-1}\Pi_-.
$$

**Centraliser.** The centraliser is the two-dimensional commutative subalgebra

$$
\mathbb{C}[\tilde Q]=\{a\Pi_++b\Pi_-\ :\ a,b\in\mathbb{C}\}\cong\mathbb{C}\oplus\mathbb{C}.
$$

The idempotents of the centraliser are $0,e_t,\Pi_+,\Pi_-$; the roots of the equation $X^2=e_t$ in it are $\pm e_t$ and $\pm(\Pi_+-\Pi_-)$.

**No annihilators.** Since $\tilde Q$ is invertible, the left and right annihilators are zero:

$$
A(\tilde Q)=\{\tilde X:\tilde Q\tilde X=0\}=\{0\},\qquad
B(\tilde Q)=\{\tilde X:\tilde X\tilde Q=0\}=\{0\}.
$$

Both left and right multiplication are bijective, of rank four.

**Products.** If $\tilde Q_1$ and $\tilde Q_2$ are apotent, then $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)\neq0$, while $B^2(\tilde Q_1\tilde Q_2)$ may vanish or not. Thus the apotent set is closed under multiplication with respect to $N$ but not with respect to $B^2$: a product of two apotent elements is apotent or scaled unipotent.

## The Three Matrix Representations

The three matrix models are: the axis-free $4\times4$ left regular matrix $L_{\mathrm{axf}}$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. In every model, an apotent element gives an invertible matrix with two distinct non-zero eigenvalues. The right matrices have the same trace, determinant, eigenvalues and characteristic polynomial.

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

For an apotent element, $N\neq0$, $B^2\neq0$, and the matrix is invertible of rank four. Its trace is $4Q_t$, its determinant is $N^2$, and its characteristic polynomial is

$$
(X-\lambda_+)^2(X-\lambda_-)^2,\qquad \lambda_\pm=Q_t\pm iB.
$$

The eigenvalues are $Q_t\pm iB$, each of multiplicity two. In the eigenvalue form, with $\Pi_\pm=\tfrac12(e_t\pm\vec Z)$,

$$
L_{\mathrm{axf}}(\tilde Q)=\lambda_+L_{\mathrm{axf}}(\Pi_+)+\lambda_-L_{\mathrm{axf}}(\Pi_-),\qquad
L_{\mathrm{axf}}(\Pi_\pm)=\tfrac12(\mathrm I_4\pm L_{\mathrm{axf}}(\vec Z)),
$$

and $L_{\mathrm{axf}}(\vec Z)^2=\mathrm I_4$.

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}.
$$

For an apotent element, $\det A=N\neq0$ and $\operatorname{tr}A=2Q_t$. The characteristic polynomial is

$$
X^2-2Q_tX+N=(X-\lambda_+)(X-\lambda_-),
$$

with distinct non-zero roots $\lambda_\pm=Q_t\pm iB$. The matrix is invertible of rank two and diagonalisable, with the two distinct eigenvalues $\lambda_+$ and $\lambda_-$ and one eigenline each. In the eigenvalue form,

$$
A=\lambda_+\mathsf M_2(\Pi_+)+\lambda_-\mathsf M_2(\Pi_-),\qquad
\mathsf M_2(\Pi_\pm)=\tfrac12(\mathrm I_2\pm\mathsf M_2(\vec Z)),
$$

and $\mathsf M_2(\vec Z)^2=\mathrm I_2$, $\operatorname{tr}\mathsf M_2(\vec Z)=0$, $\det\mathsf M_2(\vec Z)=\vec Z\cdot\vec Z=-1$, so $\mathsf M_2(\vec Z)$ has eigenvalues $1$ and $-1$.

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

For an apotent element, the block $A$ is invertible with distinct non-zero eigenvalues $\lambda_\pm$. The full matrix is invertible of rank four, has trace $4Q_t$, determinant $N^2$, and characteristic polynomial $(X-\lambda_+)^2(X-\lambda_-)^2$. The eigenvalues are $Q_t\pm iB$, each repeated twice. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties.

### The Forms in the Hermitian Subspace

Write $\tilde Q=q_te_t+i q\vec u$ with $q_t\in\mathbb{R}$, $q>0$, $\vec u=(u_x,u_y,u_z)\in S^2$, and $q_t\neq\pm q$. Thus the vector coefficients are $Q_x=iq u_x$, $Q_y=iq u_y$, $Q_z=iq u_z$.

**Axis-free.**

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
q_t&-i q u_x&-i q u_y&-i q u_z\\
i q u_x&q_t&-i q u_z&i q u_y\\
i q u_y&i q u_z&q_t&-i q u_x\\
i q u_z&-i q u_y&i q u_x&q_t
\end{pmatrix}.
$$

Its trace is $4q_t$, its determinant is $(q_t^2-q^2)^2$, and its characteristic polynomial is

$$
\bigl((X-q_t)^2-q^2\bigr)^2,
$$

with eigenvalues $q_t+q$ and $q_t-q$, each of multiplicity two. Both are real, distinct and non-zero.

**Pauli $2\times2$.** With $q'_k=qu_k$,

$$
A_{\Psi}=
\begin{pmatrix}
q_t+q u_z&q u_x-i q u_y\\
q u_x+i q u_y&q_t-q u_z
\end{pmatrix}
=q_t\mathrm I_2+q
\begin{pmatrix}
u_z&u_x-i u_y\\
u_x+i u_y&-u_z
\end{pmatrix}.
$$

The matrix is Hermitian of rank two, with trace $2q_t$, determinant $q_t^2-q^2\neq0$, and eigenvalues $q_t\pm q$. The traceless part has square $\mathrm I_2$.

**Pauli $4\times4$.** The left matrix is $\mathrm I_2\otimes A_{\Psi}$, namely

$$
L(\tilde Q)=
\begin{pmatrix}
q_t+q u_z&q(u_x-iu_y)&0&0\\
q(u_x+iu_y)&q_t-q u_z&0&0\\
0&0&q_t+q u_z&q(u_x-iu_y)\\
0&0&q(u_x+iu_y)&q_t-q u_z
\end{pmatrix}.
$$

It has trace $4q_t$, determinant $(q_t^2-q^2)^2$, and eigenvalues $q_t\pm q$, each twice.

### The Forms in the Anti-Hermitian Subspace

Write $\tilde Q=i r_te_t+r\vec u$ with $r_t\in\mathbb{R}$, $r>0$, $\vec u=(u_x,u_y,u_z)\in S^2$, and $r_t\neq\pm r$. Thus $Q_t=ir_t$ and $Q_x=r u_x$, $Q_y=r u_y$, $Q_z=r u_z$.

**Axis-free.**

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
i r_t&-r u_x&-r u_y&-r u_z\\
r u_x&i r_t&-r u_z&r u_y\\
r u_y&r u_z&i r_t&-r u_x\\
r u_z&-r u_y&r u_x&i r_t
\end{pmatrix}.
$$

Its trace is $4ir_t$, its determinant is $(r^2-r_t^2)^2$, and its characteristic polynomial is

$$
\bigl((X-i r_t)^2+r^2\bigr)^2,
$$

with eigenvalues $i(r_t+r)$ and $i(r_t-r)$, each of multiplicity two. Both are purely imaginary, distinct and non-zero.

**Pauli $2\times2$.**

$$
A_{\Phi}=
\begin{pmatrix}
i(r_t-r u_z)&-i r u_x-r u_y\\
-i r u_x+r u_y&i(r_t+r u_z)
\end{pmatrix}
=i r_t\mathrm I_2+r
\begin{pmatrix}
-i u_z&-i u_x-u_y\\
-i u_x+u_y&i u_z
\end{pmatrix}.
$$

The matrix is anti-Hermitian of rank two, with trace $2ir_t$, determinant $r^2-r_t^2\neq0$, and eigenvalues $i(r_t\pm r)$. The traceless part has square $-\mathrm I_2$.

**Pauli $4\times4$.** The left matrix is $\mathrm I_2\otimes A_{\Phi}$, namely

$$
L(\tilde Q)=
\begin{pmatrix}
i(r_t-r u_z)&r(-i u_x-u_y)&0&0\\
r(-i u_x+u_y)&i(r_t+r u_z)&0&0\\
0&0&i(r_t-r u_z)&r(-i u_x-u_y)\\
0&0&r(-i u_x+u_y)&i(r_t+r u_z)
\end{pmatrix}.
$$

It has trace $4ir_t$, determinant $(r^2-r_t^2)^2$, and eigenvalues $i(r_t\pm r)$, each twice.

## Summary

| question | answer |
|---|---|
| definition | no non-zero scalar multiple is nilpotent, idempotent or unipotent |
| criterion | $N\neq0$ and $B^2\neq0$ |
| partition | $\mathbb B=\mathcal N_{\mathrm{apo}}\sqcup\mathcal N_{\mathrm{sid}}\sqcup\mathcal N_{\mathrm{suni}}\sqcup\mathcal N_{\mathrm{nil}}$, indexed by the vanishing of $N$ and $B^2$ |
| coordinate parametrisation | $Q_t^2+Q_x^2+Q_y^2+Q_z^2\neq0$ and $Q_x^2+Q_y^2+Q_z^2\neq0$ |
| eigenvalue form | $\tilde Q=\lambda_+\Pi_++\lambda_-\Pi_-$ with $\lambda_\pm=Q_t\pm iB\in\mathbb{C}^{\times}$ distinct, $\Pi_\pm=\tfrac12(e_t\pm\vec Z)$, $\vec Z^2=e_t$ |
| root parametrisation | $\vec Z=\vec\zeta+i\vec\zeta'$ with $|\vec\zeta'|^2=|\vec\zeta|^2+1$, $\vec\zeta\perp\vec\zeta'$, modulo $\vec Z\to-\vec Z$ with $\lambda_+\leftrightarrow\lambda_-$ |
| Hermitian subspace | $\tilde Q=q_te_t+i q\vec u$, $q_t\in\mathbb R$, $q>0$, $\vec u\in S^2$, $q_t\neq\pm q$; eigenvalues $q_t\pm q$ |
| anti-Hermitian subspace | $\tilde Q=i r_te_t+r\vec u$, $r_t\in\mathbb R$, $r>0$, $\vec u\in S^2$, $r_t\neq\pm r$; eigenvalues $i(r_t\pm r)$ |
| invertibility | $N\neq0$, so every apotent element is invertible |
| centraliser | $\mathbb C[\tilde Q]\cong\mathbb C\oplus\mathbb C$, with idempotents $0,e_t,\Pi_+,\Pi_-$ |
| annihilators | zero left and right annihilators |
| matrix ranks | full rank four in the axis-free model, two in the Pauli $2\times2$ model, four in the Pauli $4\times4$ model |
| matrix invariants | $\operatorname{tr}L_{\mathrm{axf}}=4Q_t$, $\det L_{\mathrm{axf}}=N^2$, $\operatorname{tr}A=2Q_t$, $\det A=N$ |

**In one line.** An apotent element is an element with $N\neq0$ and $B^2\neq0$: it has two distinct non-zero eigenvalues $\lambda_\pm=Q_t\pm iB$ and splits as $\lambda_+\Pi_++\lambda_-\Pi_-$, parametrised by $\lambda_\pm$ and a pure root $\vec Z$ of $e_t$, reduced in the Hermitian and anti-Hermitian subspaces to $q_te_t+i q\vec u$ with $q_t\neq\pm q$ and $i r_te_t+r\vec u$ with $r_t\neq\pm r$, and represented by invertible matrices with two distinct non-zero eigenvalues in all three models.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | a biquaternion and its scalar-vector decomposition |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic quantity of the element |
| $\tilde Q^{*}$ | the Hermitian conjugation |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and anti-Hermitian subspaces |
| $\mathcal N_{\mathrm{apo}},\mathcal N_{\mathrm{sid}},\mathcal N_{\mathrm{suni}},\mathcal N_{\mathrm{nil}}$ | apotent, scaled idempotent, scaled unipotent and nilpotent classes |
| $B$, $\lambda_\pm=Q_t\pm iB$ | a square root of $B^2$ and the two eigenvalues |
| $\vec Z$ | the pure root $\vec Q/(iB)$ with $\vec Z^2=e_t$ |
| $\Pi_\pm=\tfrac12(e_t\pm\vec Z)$ | the two eigenvalue idempotents |
| $q_t,q,\vec u$ | Hermitian parameters in $q_te_t+i q\vec u$ |
| $r_t,r,\vec u$ | anti-Hermitian parameters in $i r_te_t+r\vec u$ |
| $L_{\mathrm{axf}}(\tilde Q)$ | the left regular matrix in the coefficient basis |
| $A=\mathsf M_2(\tilde Q)$ | the compressed $2\times2$ Pauli image |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the repeated $4\times4$ Pauli left matrix |

## Further Reading

- [Introduction to the Algebra of Biquaternions](introduction-to-the-algebra-of-biquaternions.html), for the algebra, its basis and its multiplication table.
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the coordinates and the conjugations ${}^{\natural}$ and ${}^{*}$.
- [The Square of an Element in the Biquaternion Algebra](the-square-of-an-element-in-the-biquaternion-algebra.html), for the identity $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$ and the eigenvalues $Q_t\pm iB$.
- [Nilpotent Elements in the Biquaternion Algebra](nilpotent-elements-in-the-biquaternion-algebra.html), for the class $N=0$, $B^2=0$.
- [Scaled Idempotent Elements in the Biquaternion Algebra](scaled-idempotent-elements-in-the-biquaternion-algebra.html), for the class $N=0$, $B^2\neq0$.
- [Scaled Unipotent Elements in the Biquaternion Algebra](scaled-unipotent-elements-in-the-biquaternion-algebra.html), for the class $N\neq0$, $B^2=0$.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two subspaces and the matrix forms in the three models.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the three matrix models and their relations.
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the coefficient basis and the regular matrices $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$.
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the isomorphism $\mathsf M_2$ and its trace and determinant.
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the repeated block $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$.
