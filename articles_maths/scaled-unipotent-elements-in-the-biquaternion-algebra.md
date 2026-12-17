# __Scaled Unipotent Elements in the Biquaternion Algebra__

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

This article treats the **scaled unipotent elements**: the non-zero complex multiples of the unipotents. It gives their characterisation and normal form, their parametrisation, their description in the Hermitian and anti-Hermitian subspaces, and their three matrix representations in those two subspaces.

**Scope.** The product is the plain product of *Introduction to the Algebra of Biquaternions*; the coordinates and the conjugations are those of *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra*; the square of an element is *The Square of an Element in the Biquaternion Algebra*. The matrix models are *Matrix Representations Conventions*, *$M_4(\mathbb{C})$ Axis-Free Representation*, *$M_2(\mathbb{C})$ Pauli Representation* and *$M_4(\mathbb{C})$ Pauli Representation*.

## Definition and Characterisation

**Definition.** A **unipotent** is an element $u\in\mathbb{B}$ with $(u-e_t)^2=0$. The identity $e_t$ is unipotent. A **scaled unipotent** is an element of the form $Q_tu$ with $Q_t\in\mathbb{C}^{\times}$ and $u$ unipotent. The class is

$$
\mathcal{N}_{\mathrm{suni}}=\{Q_tu:\ Q_t\in\mathbb{C}^{\times},\ u\in\mathbb{B},\ (u-e_t)^2=0\}.
$$

**Theorem (five descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q$ is a scaled unipotent;

(ii) $N\neq0$ and $B^2=0$;

(iii) $Q_t\neq0$ and $B^2=0$;

(iv) the vector part $\vec Q$ is nilpotent, $\vec Q^2=0$, and $Q_t\neq0$;

(v) the characteristic polynomial is $(X-Q_t)^2$ with $Q_t\neq0$.

*Proof.* (ii) $\iff$ (iii): since $N=Q_t^2+B^2$, on $B^2=0$ one has $N=Q_t^2$, and $N\neq0$ is $Q_t\neq0$. (iii) $\iff$ (iv): the vector part satisfies $\vec Q^2=-B^2e_t$, so $B^2=0$ is exactly $\vec Q^2=0$. (iv) $\implies$ (i): put $n=\vec Q/Q_t$ and $u=e_t+n$. Then $n^2=0$ and

$$
(u-e_t)^2=n^2=0,
$$

so $u$ is unipotent and $\tilde Q=Q_tu$. (i) $\implies$ (iii): write $\tilde Q=Q_tu$ with $Q_t\neq0$ and $u=e_t+v$, $v^2=0$. If $v=v_t e_t+\vec v$, then $0=v^2=(v_t^2-B^2(v))e_t+2v_t\vec v$. Comparing parts gives $v_t\vec v=0$ and $v_t^2=B^2(v)$. If $v_t\neq0$, then $\vec v=0$ and $v_t=0$, a contradiction; hence $v_t=0$ and $B^2(v)=0$. The scalar part of $u$ is therefore one, the scalar part of $\tilde Q$ is $Q_t\neq0$, and $B^2(\tilde Q)=Q_t^2B^2(v)=0$. (iii) $\iff$ (v): the characteristic polynomial is $X^2-2Q_tX+N$; on $B^2=0$ it is $X^2-2Q_tX+Q_t^2=(X-Q_t)^2$, and its constant term $N=Q_t^2$ is non-zero exactly when $Q_t\neq0$.

**Normal form.** Every scaled unipotent is

$$
\boxed{\ \tilde Q=Q_t(e_t+n),\qquad Q_t\in\mathbb{C}^{\times},\quad n\in\mathbb{B}_V,\quad n^2=0.\ }
$$

The unipotent is $u=e_t+n=e_t+\vec Q/Q_t$, and

$$
\bigl(\tilde Q-Q_te_t\bigr)^2=0.
$$

**Remark (coefficient and potency).** The coefficient is $Q_t$ and the potency is $\digamma_{\mathrm{ptc}}=1/Q_t$. The scalar line $\{Q_te_t:Q_t\neq0\}$ is the part of the class with $n=0$; every element of it is a non-zero multiple of the identity, and the identity is unipotent because $(e_t-e_t)^2=0$.

## Parametrisation

**The general parametrisation.** The normal form has one complex parameter $Q_t\in\mathbb{C}^{\times}$ and one pure vector $n$ with $n^2=0$. Write $n=r(\vec u+i\vec u_\perp)$ with $r\geq0$ and real orthonormal unit vectors $\vec u,\vec u_\perp\in S^2$. Then

$$
\boxed{\ \tilde Q=Q_te_t+r(\vec u+i\vec u_\perp),\qquad Q_t\in\mathbb{C}^{\times},\quad r\geq0,\quad \vec u,\vec u_\perp\in S^2,\quad \vec u\perp\vec u_\perp.\ }
$$

The real parameters are two from $Q_t$, one from $r$, two from the axis $\vec u\in S^2$, and one from the position of $\vec u_\perp$ on the circle perpendicular to $\vec u$: six in all. At $r=0$ the element is $Q_te_t$, with three real parameters.

**The rotation form.** Fix the standard nilpotent $\vec e_x+i\vec e_y$. Every pure null vector is a real rotation of $r(\vec e_x+i\vec e_y)$; hence

$$
\tilde Q=Q_te_t+r\,g(\vec e_x+i\vec e_y),\qquad Q_t\in\mathbb{C}^{\times},\quad r\geq0,\quad g\in SO(3).
$$

**The coordinate form.** In coordinates,

$$
Q_x^2+Q_y^2+Q_z^2=0,\qquad Q_t\neq0.
$$

The quadric $B^2=0$ is the complex cone of *Nilpotent Elements in the Biquaternion Algebra*; a scaled unipotent is the translation of that cone by a non-zero point of the scalar line with vector part zero.

## The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3.
$$

Then $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The condition $B^2=0$ forces $\vec q=0$, and $Q_t\neq0$ forces $q_t\neq0$. Hence

$$
\mathcal{N}_{\mathrm{suni}}\cap\mathbb{B}_{\Psi}
=\{q_t e_t:\ q_t\in\mathbb{R}^{\times}\}.
$$

The parametrisation is the real scalar line $q_t e_t$ with $q_t\neq0$. Every element of it is $q_t$ times the unipotent $e_t$.

## The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_t e_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3.
$$

Then $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The condition $B^2=0$ forces $\vec r=0$, and $Q_t\neq0$ forces $r_t\neq0$. Hence

$$
\mathcal{N}_{\mathrm{suni}}\cap\mathbb{B}_{\Phi}
=\{i r_t e_t:\ r_t\in\mathbb{R}^{\times}\}.
$$

The parametrisation is the purely imaginary scalar line $i r_t e_t$ with $r_t\neq0$. Every element of it is $i r_t$ times the unipotent $e_t$.

Multiplication by $i$ exchanges the two lines inside the class: $i(q_te_t)=i q_t e_t$ and $i(i r_t e_t)=-r_t e_t$. The class is preserved because $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$.

## The Elements

Let $\tilde Q=Q_t(e_t+n)$ be a scaled unipotent, with $Q_t\neq0$ and $n^2=0$. Put $u=e_t+n$ and $s=n/Q_t$, so $\tilde Q=Q_te_t+\vec Q$ and $\tilde Q-Q_te_t=\vec Q$.

**Eigenvalues and minimal polynomial.** The characteristic polynomial is $(X-Q_t)^2$, so the only eigenvalue is $Q_t$, with algebraic multiplicity two.

- If $n=0$, then $\tilde Q=Q_te_t$, the minimal polynomial is $X-Q_t$, and the element is scalar.
- If $n\neq0$, the minimal polynomial is $(X-Q_t)^2$, because $(\tilde Q-Q_te_t)^2=0$ and $\tilde Q\neq Q_te_t$. The element is a single non-trivial Jordan block at $Q_t$.

**Powers.** Since $(\vec Q)^2=0$ and $Q_t\vec Q$ commutes with $\vec Q$,

$$
\tilde Q^m=Q_t^m e_t+m Q_t^{m-1}\vec Q\qquad(m\geq1).
$$

In particular $\tilde Q^2=2Q_t\tilde Q-Q_t^2e_t$.

**Invertibility.** $N(\tilde Q)=Q_t^2\neq0$, so every scaled unipotent is invertible, with

$$
\tilde Q^{-1}=Q_t^{-1}e_t-Q_t^{-2}\vec Q.
$$

**Centraliser.** Taking $X=x_0e_t+\vec x$, the commutator is $[X,\vec Q]=2\vec x\times\vec Q$. Hence $X$ commutes with $\tilde Q$ exactly when $\vec x\times\vec Q=0$, that is, when $\vec x$ is a complex multiple of $\vec Q$. Thus

$$
\mathbb{C}[\tilde Q]=\{ae_t+b\vec Q\ :\ a,b\in\mathbb{C}\}.
$$

It is the same plane as the centraliser of the nilpotent part.

**One-sided multiplication.** Put $N_{\mathrm{op}}=L_{\vec Q}$. Then $N_{\mathrm{op}}^2=0$ and

$$
L_{\tilde Q}=Q_tL_{e_t}+L_{\vec Q}=Q_t\mathrm I+N_{\mathrm{op}},\qquad
(L_{\tilde Q}-Q_t\mathrm I)^2=0.
$$

The same identity holds for the right action. In the case $n=0$, $N_{\mathrm{op}}=0$ and $L_{\tilde Q}=Q_t\mathrm I$.

## The Three Matrix Representations

The three matrix models are: the axis-free $4\times4$ left regular matrix $L_{\mathrm{axf}}$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. In every model the matrix is the scalar part times the identity plus a square-zero matrix. The right matrices have the same trace, determinant, eigenvalues and nilpotent-shift identity.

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

For a scaled unipotent, $Q_t\neq0$ and $Q_x^2+Q_y^2+Q_z^2=0$. Equivalently, writing $\vec Q=(n_x,n_y,n_z)$,

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-n_x&-n_y&-n_z\\
n_x&Q_t&-n_z&n_y\\
n_y&n_z&Q_t&-n_x\\
n_z&-n_y&n_x&Q_t
\end{pmatrix}
=Q_t\mathrm I_4+L_{\mathrm{axf}}(\vec Q),
$$

with $L_{\mathrm{axf}}(\vec Q)^2=0$. The matrix has trace $4Q_t$, determinant $Q_t^4$, characteristic polynomial $(X-Q_t)^4$, and rank four. It is scalar exactly when $n=0$.

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}.
$$

For a scaled unipotent, $\det A=N=Q_t^2\neq0$ and $\operatorname{tr}A=2Q_t$. The characteristic polynomial is $(X-Q_t)^2$, so both eigenvalues are $Q_t$; the matrix is invertible and has rank two. Writing $\vec Q=(n_x,n_y,n_z)$,

$$
A=Q_t\mathrm I_2+
\begin{pmatrix}
-in_z&-in_x-n_y\\
-in_x+n_y&in_z
\end{pmatrix},
\qquad
\begin{pmatrix}
-in_z&-in_x-n_y\\
-in_x+n_y&in_z
\end{pmatrix}^2=0.
$$

At $n\neq0$ the matrix is conjugate to $\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$. For the standard scaled unipotent $\tilde Q=Q_te_t+r(\vec e_x+i\vec e_y)$,

$$
A=\begin{pmatrix}Q_t&-2ir\\0&Q_t\end{pmatrix}.
$$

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

For a scaled unipotent, $Q_x^2+Q_y^2+Q_z^2=0$ and $Q_t\neq0$. The matrix has trace $4Q_t$, determinant $Q_t^4$, characteristic polynomial $(X-Q_t)^4$, and rank four; it satisfies $(L(\tilde Q)-Q_t\mathrm I_4)^2=0$. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties.

### The Forms in the Hermitian Subspace

Write $\tilde Q=q_te_t$ with $q_t\in\mathbb{R}^{\times}$. The vector part is zero, so all three matrices are scalar multiples of the identity:

$$
L_{\mathrm{axf}}(\tilde Q)=q_t\mathrm I_4,\qquad
A=q_t\mathrm I_2,\qquad
L(\tilde Q)=q_t\mathrm I_4.
$$

They have eigenvalues $q_t$ and minimal polynomial $X-q_t$, and zero square-zero part. In the general Hermitian coordinates $\tilde Q=q_te_t+i q'_x\vec e_x+i q'_y\vec e_y+i q'_z\vec e_z$, the condition $B^2=0$ gives $q'_x=q'_y=q'_z=0$.

### The Forms in the Anti-Hermitian Subspace

Write $\tilde Q=i r_t e_t$ with $r_t\in\mathbb{R}^{\times}$. Again the vector part is zero, and all three matrices are scalar multiples of the identity:

$$
L_{\mathrm{axf}}(\tilde Q)=i r_t\mathrm I_4,\qquad
A=i r_t\mathrm I_2,\qquad
L(\tilde Q)=i r_t\mathrm I_4.
$$

They have eigenvalue $i r_t$ and minimal polynomial $X-i r_t$. In the general anti-Hermitian coordinates $\tilde Q=i r_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$, the condition $B^2=0$ gives $r_x=r_y=r_z=0$.

## Summary

| question | answer |
|---|---|
| definition | $\tilde Q=Q_tu$ with $Q_t\in\mathbb{C}^{\times}$ and $(u-e_t)^2=0$ |
| descriptions | $N\neq0$ and $B^2=0$; $Q_t\neq0$ and $B^2=0$; $\vec Q^2=0$ with $Q_t\neq0$; characteristic polynomial $(X-Q_t)^2$ |
| normal form | $\tilde Q=Q_t(e_t+n)$ with $Q_t\in\mathbb{C}^{\times}$ and $n^2=0$ |
| parametrisation | $\tilde Q=Q_te_t+r(\vec u+i\vec u_\perp)$, $Q_t\in\mathbb{C}^{\times}$, $r\geq0$, $\vec u,\vec u_\perp$ real orthonormal unit vectors |
| Hermitian subspace | $\tilde Q=q_te_t$, $q_t\in\mathbb{R}^{\times}$ |
| anti-Hermitian subspace | $\tilde Q=i r_te_t$, $r_t\in\mathbb{R}^{\times}$ |
| coefficient and potency | $Q_t$, and $\digamma_{\mathrm{ptc}}=1/Q_t$ |
| eigenvalues | $Q_t$ only, of multiplicity two in the $2\times2$ model and four in the $4\times4$ models |
| scalar case | $n=0$: scalar matrix; $n\neq0$: single Jordan block |
| matrix identities | $L=Q_t\mathrm I+N_{\mathrm{op}}$ with $N_{\mathrm{op}}^2=0$ in all three models |
| rank and determinant | full rank in the three models; $\det L_{\mathrm{axf}}=Q_t^4$, $\det A=Q_t^2$ |

**In one line.** A scaled unipotent is $Q_t$ times $e_t$ plus a nilpotent vector: $B^2=0$ and $N=Q_t^2\neq0$, with $\tilde Q=Q_t(e_t+n)$ and $n^2=0$, parametrised as $Q_te_t+r(\vec u+i\vec u_\perp)$, reduced to the scalar lines $q_te_t$ and $i r_te_t$ in the Hermitian and anti-Hermitian subspaces, and represented by scalar matrices plus square-zero matrices in all three models.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | a biquaternion and its scalar-vector decomposition |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic quantity of the element |
| $\tilde Q^{*}$ | the Hermitian conjugation |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and anti-Hermitian subspaces |
| $u=e_t+n$ | a unipotent, with $n^2=0$ |
| $Q_t$ | the scaling coefficient, equal to the scalar part |
| $\digamma_{\mathrm{ptc}}=1/Q_t$ | the potency |
| $r,\vec u,\vec u_\perp$ | the nilpotent parametrisation of $\vec Q$ |
| $L_{\mathrm{axf}}(\tilde Q)$ | the left regular matrix in the coefficient basis |
| $A=\mathsf M_2(\tilde Q)$ | the compressed $2\times2$ Pauli image |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the repeated $4\times4$ Pauli left matrix |
| $N_{\mathrm{op}}=L_{\vec Q}$ | the square-zero shift operator |

## Further Reading

- [Introduction to the Algebra of Biquaternions](introduction-to-the-algebra-of-biquaternions.html), for the algebra, its basis and its multiplication table.
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the coordinates and the conjugations ${}^{\natural}$ and ${}^{*}$.
- [The Square of an Element in the Biquaternion Algebra](the-square-of-an-element-in-the-biquaternion-algebra.html), for the identity $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$.
- [Nilpotent Elements in the Biquaternion Algebra](nilpotent-elements-in-the-biquaternion-algebra.html), for the vector nilpotents $r(\vec u+i\vec u_\perp)$ and their annihilators.
- [N-Degenerate Elements in the Biquaternion Algebra](n-degenerate-elements-in-the-biquaternion-algebra.html), for the inverse of an invertible element and the zero divisors.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two subspaces and the matrix forms in the three models.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the three matrix models and their relations.
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the coefficient basis and the regular matrices $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$.
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the isomorphism $\mathsf M_2$ and its trace and determinant.
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the repeated block $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$.
