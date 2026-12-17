# __Nilpotent Elements in the Biquaternion Algebra__

## Introduction

The biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_k^2=-e_t$, and product $\tilde Q_1\tilde Q_2$. An element is written $\tilde Q=Q_te_t+\vec Q$, with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. Put

$$
B^2=Q_x^2+Q_y^2+Q_z^2,\qquad N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2,
$$

so that the square of the element is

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

This article treats the **nilpotent elements**. It gives their characterisation and index, their parametrisation, their description in the Hermitian and anti-Hermitian subspaces, and their three matrix representations in those two subspaces.

**Scope.** The product is the plain product of *Introduction to the Algebra of Biquaternions*; the coordinates and the conjugations are those of *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra*; the square of an element is *The Square of an Element in the Biquaternion Algebra*. The matrix models are *Matrix Representations Conventions*, *$M_4(\mathbb{C})$ Axis-Free Representation*, *$M_2(\mathbb{C})$ Pauli Representation* and *$M_4(\mathbb{C})$ Pauli Representation*.

## Definition and Characterisation

**Definition.** A **nilpotent** is an element $\tilde Q\in\mathbb{B}$ with $\tilde Q^2=0$. The set of nilpotent elements is

$$
\mathcal{N}_{\mathrm{nil}}=\{\tilde Q\in\mathbb{B}:\tilde Q^2=0\}.
$$

The origin belongs to the set; a non-zero element of it is a nilpotent of index two.

**Theorem (three descriptions).** For $\tilde Q\in\mathbb{B}$ the following are equivalent:

(i) $\tilde Q$ is nilpotent;

(ii) $Q_t=0$ and $B^2=0$;

(iii) $N=0$ and $B^2=0$.

*Proof.* The identity

$$
\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q
$$

separates the central and the vector parts, so $\tilde Q^2=0$ exactly when $Q_t^2=B^2$ and $Q_t\vec Q=0$. If $Q_t\neq0$, the second equation gives $\vec Q=0$, hence $B^2=0$, hence $Q_t^2=0$, a contradiction. Therefore $Q_t=0$, and then $B^2=0$. Conversely, $Q_t=0$ and $B^2=0$ give $\tilde Q^2=-B^2e_t=0$. This proves (i) $\iff$ (ii). Since $N=Q_t^2+B^2$, the pair $N=0$, $B^2=0$ is equivalent to $Q_t^2=0$, $B^2=0$, that is to (ii). This proves (i) $\iff$ (iii).

Every non-zero nilpotent is a vector of the form $Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ whose coefficients lie on the complex quadric $Q_x^2+Q_y^2+Q_z^2=0$. The set is a complex cone of complex dimension two and real dimension four in $\mathbb{C}^4$. It is smooth away from the origin and singular at the origin.

## The Index

**Proposition (index two, and no higher).** For $\tilde Q\in\mathbb{B}$,

$$
\tilde Q^3=0\iff\tilde Q^2=0.
$$

The index is one at the origin and two at every non-zero nilpotent.

*Proof.* If $\tilde Q^2=0$ then $\tilde Q^3=\tilde Q\tilde Q^2=0$. Conversely, if $\tilde Q^3=0$, then the minimal polynomial of $\tilde Q$ divides $X^3$, so its characteristic polynomial is $X^2$; the characteristic polynomial is $X^2-2Q_tX+N$, hence $2Q_t=0$ and $N=0$. Cayley--Hamilton, $\tilde Q^2=2Q_t\tilde Q-Ne_t$, then gives $\tilde Q^2=0$. At the origin the minimal polynomial is $X$; at every non-zero nilpotent it is $X^2$, since $\tilde Q\neq0$ and $\tilde Q^2=0$. Consequently $\tilde Q^n=0$ for every $n\geq2$ on the set.

## Parametrisation

**The bivector split.** Write $\vec Q=\vec\rho+i\vec\rho'$ with $\vec\rho,\vec\rho'\in\mathbb{R}^3$. Then

$$
B^2=(|\vec\rho|^2-|\vec\rho'|^2)+2i\,\vec\rho\cdot\vec\rho',
$$

so $B^2=0$ is equivalent to the two real conditions $|\vec\rho|=|\vec\rho'|$ and $\vec\rho\perp\vec\rho'$. Every nilpotent is therefore

$$
\boxed{\ \tilde Q=r(\vec u+i\vec u_\perp),\qquad r\geq0,\quad \vec u,\ \vec u_\perp\ \text{real unit vectors with}\ \vec u\perp\vec u_\perp.\ }
$$

The origin occurs at $r=0$. For $r>0$, the four real parameters are one for $r$, two for the axis $\vec u\in S^2$, and one for the position of $\vec u_\perp$ on the circle $S^1$ perpendicular to $\vec u$. This is the real dimension four of the cone.

**The rotation form.** Fix the standard nilpotent $\vec e_x+i\vec e_y$. Every nilpotent is a real rotation of it:

$$
\boxed{\ \tilde Q=\digamma_{\mathrm{scl}}\,g(\vec e_x+i\vec e_y),\qquad \digamma_{\mathrm{scl}}\in\mathbb{C}^{\times},\quad g\in SO(3),\ }
$$

with the origin obtained separately as $r=0$. The rotations in the $(\vec e_x,\vec e_y)$ plane act on the standard nilpotent by the phase of $\digamma_{\mathrm{scl}}$; the total number of real parameters is again $2+3-1=4$.

**The standard nilpotents at a declared frame.** Fix a real unit vector $\vec e_z$ and the orthonormal pair $\vec e_x,\vec e_y$ perpendicular to it. The two vectors

$$
\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(\pm\vec e_x+i\vec e_y)
$$

are nilpotent, because the two cross terms cancel. Every non-zero nilpotent is a non-zero complex multiple of a rotation of one of them.

## The Hermitian Subspace

In $\mathbb{B}_{\Psi}$ the element has the form

$$
\tilde Q=q_t e_t+i\vec q,\qquad q_t\in\mathbb{R},\quad \vec q\in\mathbb{R}^3.
$$

Then $B^2=-|\vec q|^2$ and $N=q_t^2-|\vec q|^2$. The condition $B^2=0$ forces $\vec q=0$, and then $Q_t=0$ forces $q_t=0$. Hence

$$
\mathcal{N}_{\mathrm{nil}}\cap\mathbb{B}_{\Psi}=\{0\}.
$$

The parametrisation is the single point $q_t=0$, $\vec q=0$. The origin is the only Hermitian nilpotent. Multiplication by $i$ carries the origin to itself and exchanges $\mathbb{B}_{\Psi}$ with $\mathbb{B}_{\Phi}$; the nilpotent set is preserved as a set because $N(i\tilde Q)=-N(\tilde Q)$ and $B^2(i\tilde Q)=-B^2(\tilde Q)$.

## The Anti-Hermitian Subspace

In $\mathbb{B}_{\Phi}$ the element has the form

$$
\tilde Q=i r_t e_t+\vec r,\qquad r_t\in\mathbb{R},\quad \vec r\in\mathbb{R}^3.
$$

Then $B^2=|\vec r|^2$ and $N=|\vec r|^2-r_t^2$. The condition $B^2=0$ forces $\vec r=0$, and then $Q_t=0$ forces $r_t=0$. Hence

$$
\mathcal{N}_{\mathrm{nil}}\cap\mathbb{B}_{\Phi}=\{0\}.
$$

The parametrisation is again the single point $r_t=0$, $\vec r=0$. Every non-zero nilpotent has both a Hermitian and an anti-Hermitian part; it is mixed.

## The Elements

Let $\tilde Q$ be a non-zero nilpotent.

**Square and powers.** $\tilde Q^2=0$, and $\tilde Q^n=0$ for every $n\geq2$. The minimal polynomial is $X^2$ and the characteristic polynomial is $X^2$. The element is defective: it is a single Jordan block of size two with eigenvalue zero in the algebra's $2\times2$ model.

**Annihilators.** In the plain product, the left and right annihilators

$$
A(\tilde Q)=\ker L_{\tilde Q}=\{\tilde X:\tilde Q\tilde X=0\},\qquad
B(\tilde Q)=\ker R_{\tilde Q}=\{\tilde X:\tilde X\tilde Q=0\}
$$

are distinct complex planes of $\mathbb{C}^4$, each of dimension two, meeting in the line $\mathbb{C}\tilde Q$. Both contain $\tilde Q$ because $\tilde Q^2=0$. The conjugation exchanges the two planes, $A(\tilde Q)^{\natural}=B(\tilde Q)$. One-sided multiplication has rank two and is square-zero:

$$
L_{\tilde Q}^2=L_{\tilde Q^2}=0,\qquad R_{\tilde Q}^2=R_{\tilde Q^2}=0.
$$

**Centraliser.** The centraliser is the plane

$$
\mathbb{C}[\tilde Q]=\{a e_t+b\tilde Q\ :\ a,b\in\mathbb{C}\}.
$$

Indeed, an element $X=x_0e_t+\vec x$ commutes with $\tilde Q$ exactly when $\vec x\times\vec Q=0$, that is, exactly when $\vec x$ is a multiple of $\vec Q$. Its only idempotents are $0$ and $e_t$.

**Products.** The product of two nilpotents lies either at the origin or in the scaled idempotent class. Writing two non-zero nilpotents as pure vectors $\vec u,\vec v$ with $\vec u^2=\vec v^2=0$,

$$
\vec u\vec v=-\vec u\cdot\vec v+\vec u\times\vec v.
$$

If the scalar part vanishes, the two isotropic vectors are proportional and the product is zero; otherwise the product has $N=0$ and $B^2=-(\vec u\cdot\vec v)^2\neq0$, so it is a scaled idempotent.

## The Three Matrix Representations

The three matrix models are: the axis-free $4\times4$ left regular matrix $L_{\mathrm{axf}}$, the compressed $2\times2$ Pauli image $A=\mathsf M_2(\tilde Q)$, and the repeated $4\times4$ Pauli left matrix $L(\tilde Q)=\mathrm I_2\otimes A$. In every model the matrix of a nilpotent is square-zero. The right matrices have the same properties, since $R_{\mathrm{axf}}(\tilde Q)$ and $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ have the same rank, trace, determinant and square-zero property.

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

For a nilpotent $Q_t=0$ and $Q_x^2+Q_y^2+Q_z^2=0$, so

$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
0&-Q_x&-Q_y&-Q_z\\
Q_x&0&-Q_z&Q_y\\
Q_y&Q_z&0&-Q_x\\
Q_z&-Q_y&Q_x&0
\end{pmatrix},
\qquad
L_{\mathrm{axf}}(\tilde Q)^2=0.
$$

The matrix is trace-free, has determinant zero and characteristic polynomial $X^4$. At a non-zero nilpotent it has rank two, with a two-dimensional kernel.

### The $M_2(\mathbb{C})$ Pauli Representation

The compressed Pauli image is

$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}.
$$

For a nilpotent,

$$
A=
\begin{pmatrix}
-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&iQ_z
\end{pmatrix},
\qquad Q_x^2+Q_y^2+Q_z^2=0.
$$

Thus $\operatorname{tr}A=0$, $\det A=Q_t^2+B^2=0$, and $A^2=0$. At a non-zero nilpotent the matrix is non-zero of rank one and is conjugate to the single Jordan block $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. For the standard nilpotent $\tilde Q=\digamma_{\mathrm{scl}}(\vec e_x+i\vec e_y)$,

$$
A=\begin{pmatrix}0&-2i\digamma_{\mathrm{scl}}\\0&0\end{pmatrix}.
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

For a nilpotent the entries are $a=-iQ_z$, $b=-iQ_x-Q_y$, $c=-iQ_x+Q_y$, $d=iQ_z$ with $Q_x^2+Q_y^2+Q_z^2=0$. The two blocks are equal, and $L(\tilde Q)^2=0$. At a non-zero nilpotent the matrix has rank two, trace zero, determinant zero and characteristic polynomial $X^4$. The right matrix $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ has the same properties.

### The Forms in the Hermitian Subspace

The only Hermitian nilpotent is $\tilde Q=0$. Its matrices are the zero matrices:

$$
L_{\mathrm{axf}}=0_4,\qquad A=0_2,\qquad L(\tilde Q)=0_4.
$$

Equivalently, in the general Hermitian coordinates $\tilde Q=q_te_t+i q'_x\vec e_x+i q'_y\vec e_y+i q'_z\vec e_z$, the condition $Q_t=0$, $B^2=0$ gives $q_t=0$ and $q'_x=q'_y=q'_z=0$.

### The Forms in the Anti-Hermitian Subspace

The only anti-Hermitian nilpotent is again $\tilde Q=0$. Its matrices are

$$
L_{\mathrm{axf}}=0_4,\qquad A=0_2,\qquad L(\tilde Q)=0_4.
$$

In the general anti-Hermitian coordinates $\tilde Q=i r_te_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$, the condition $B^2=0$ gives $r_x=r_y=r_z=0$, and $Q_t=0$ gives $r_t=0$.

## Summary

| question | answer |
|---|---|
| definition | $\tilde Q^2=0$ |
| three descriptions | $\tilde Q^2=0$; $Q_t=0$ and $B^2=0$; $N=0$ and $B^2=0$ |
| index | two at every non-zero nilpotent, one at the origin; $\tilde Q^3=0\iff\tilde Q^2=0$ |
| parametrisation | $\tilde Q=r(\vec u+i\vec u_\perp)$, $r\geq0$, $\vec u,\vec u_\perp$ real unit vectors with $\vec u\perp\vec u_\perp$ |
| rotation form | $\tilde Q=\digamma_{\mathrm{scl}}\,g(\vec e_x+i\vec e_y)$ with $\digamma_{\mathrm{scl}}\in\mathbb{C}^{\times}$ and $g\in SO(3)$ |
| Hermitian subspace | only $\tilde Q=0$ |
| anti-Hermitian subspace | only $\tilde Q=0$ |
| annihilators | two distinct complex planes of dimension two meeting in $\mathbb{C}\tilde Q$, exchanged by ${}^{\natural}$ |
| centraliser | $\mathbb{C}[\tilde Q]=\{ae_t+b\tilde Q\}$ |
| products | product of two nilpotents is $0$ or a scaled idempotent |
| matrix models | $L_{\mathrm{axf}}^2=0$; $A^2=0$; $L(\tilde Q)^2=0$, of ranks $2,1,2$ at a non-zero nilpotent |

**In one line.** A nilpotent is a purely vector element with $Q_x^2+Q_y^2+Q_z^2=0$: $\tilde Q^2=0$, of index two off the origin, parametrised as $r(\vec u+i\vec u_\perp)$, zero on both the Hermitian and the anti-Hermitian subspace, and represented by square-zero matrices of rank two, one and two in the axis-free, Pauli $2\times2$ and Pauli $4\times4$ models.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q=Q_te_t+\vec Q$ | a biquaternion and its scalar-vector decomposition |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the quaternionic quantity of the element |
| $\tilde Q^{*}$ | the Hermitian conjugation |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and anti-Hermitian subspaces |
| $r,\vec u,\vec u_\perp$ | the parametrisation $r(\vec u+i\vec u_\perp)$ with real orthonormal $\vec u,\vec u_\perp$ |
| $\vec\Pi_{\mathrm{nil},\pm}$ | the standard pair $\tfrac12(\pm\vec e_x+i\vec e_y)$ |
| $L_{\mathrm{axf}}(\tilde Q)$ | the left regular matrix in the coefficient basis |
| $A=\mathsf M_2(\tilde Q)$ | the compressed $2\times2$ Pauli image |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the repeated $4\times4$ Pauli left matrix |
| $A(\tilde Q),B(\tilde Q)$ | the left and right annihilators |

## Further Reading

- [Introduction to the Algebra of Biquaternions](introduction-to-the-algebra-of-biquaternions.html), for the algebra, its basis and its multiplication table.
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the coordinates and the conjugations ${}^{\natural}$ and ${}^{*}$.
- [The Square of an Element in the Biquaternion Algebra](the-square-of-an-element-in-the-biquaternion-algebra.html), for the identity $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$.
- [N-Degenerate Elements in the Biquaternion Algebra](n-degenerate-elements-in-the-biquaternion-algebra.html), for the annihilators and the zero divisors.
- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the two subspaces and the matrix forms in the three models.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the three matrix models and their relations.
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the coefficient basis and the regular matrices $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$.
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the isomorphism $\mathsf M_2$ and its trace and determinant.
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the repeated block $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the square-root equation $\tilde Z^2=0$ and the nilpotent elements.
