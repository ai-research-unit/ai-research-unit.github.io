# __The Square Roots of One in the Biquaternion Algebra__

## Introduction

This article computes the square roots of the central value $+1$ in the biquaternion algebra $\mathbb{B}$: the elements $\tilde{Ζ}\in\mathbb{B}$ with

$$
\tilde{Ζ}^2=e_t .
$$

The multiplication is the plain product $\tilde Q_1\tilde Q_2$ of *The Plain Bilinear Product*, and that product is the one read throughout.

**The fibre reading.** The value $+1$ is the non-zero complex scalar $qe_t$ with $q=1$. The fibre of the squaring map over $e_t$ is therefore the scalar line fibre of *The Square Roots of a Nonzero Complex Scalar*: the two scalar roots $\pm e_t$ together with the pure solutions of $(\vec{Ζ},\vec{Ζ})=-1$. The reduction below computes exactly this, and the result is that the non-trivial roots are the pure solutions of $(\vec{Ζ},\vec{Ζ})=-1$.

**The results.** The roots of $+1$ are the two **trivial roots** $\pm e_t$; the **purely imaginary roots** $\pm i\vec u$ over the real vectors $\vec u$ with $\vec u^2=-e_t$, a two-real-parameter family; and the **non-Hermitian roots** $\vec\zeta+i\vec\zeta'$ with $\vec\zeta\neq0$ and the two real conditions

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1,\qquad
\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0,
$$

a four-real-parameter family. There are no others. All roots except the trivial ones are pure. The roots are invertible with $\tilde{Ζ}^{-1}=\tilde{Ζ}$, and the root set is not closed under multiplication, hence not a group.

**The companion articles.** The roots of $-1$ are *The Square Roots of Minus One in the Biquaternion Algebra*; the roots of $0$ are *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*. The general fibre is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*, and the fibre over the scalar line is *The Square Roots of a Nonzero Complex Scalar*. The idempotents are not another family of roots: they are the image of the non-trivial roots under the halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$, and are classified in *The Idempotents of the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, and a root is $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$. The quaternionic conjugation is ${}^{\natural}$, the norm is $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$, and the vector square is $B^2=Q_x^2+Q_y^2+Q_z^2$. A root of a central value is written $\tilde{Ζ}$, an idempotent $\tilde Q_{\mathrm{id}}$, and the two members of a complete pair $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, in the notation of *Special Element and Peirce Conventions*.

The equations name a product, so the roots are relative to it. The general definition of the power, the square and the root of a central value, and the general definition of an idempotent with the orthogonal, complete and primitive families, are in *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*. The other three general products carry roots of their own, treated in *Square Roots of One and the Idempotents of the General Plain Sesqualgebra*, *Square Roots of One and the Idempotents of the General Quaternionic Algebra* and *Square Roots of One and the Idempotents of the General Quaternionic Sesqualgebra*.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction.

## The Roots of One

**The roots of $+1$ are exactly the trivial roots $\pm e_t$, the purely imaginary roots $\pm i\vec u$, and the non-Hermitian roots $\vec\zeta+i\vec\zeta'$; there are no others.**

A **root of $+1$** is an element $\tilde{Ζ}\in\mathbb{B}$ with $\tilde{Ζ}^2=e_t$, the square being the one of the general plain bilinear product.

### The Reduction

Write the root in scalar and vector parts,

$$
\tilde{Ζ}=Ζ_te_t+\vec{Ζ},\qquad \vec{Ζ}=Ζ_x\vec e_x+Ζ_y\vec e_y+Ζ_z\vec e_z,\qquad Ζ_k\in\mathbb{C},
$$

and write the complex coefficients as $Ζ_k=\zeta_k+i\zeta'_k$ with real $\zeta_k,\zeta'_k$, so that the vector part splits into two real vector parts,

$$
\vec{Ζ}=\vec\zeta+i\vec\zeta',\qquad \vec\zeta=\zeta_x\vec e_x+\zeta_y\vec e_y+\zeta_z\vec e_z,\qquad \vec\zeta'=\zeta'_x\vec e_x+\zeta'_y\vec e_y+\zeta'_z\vec e_z .
$$

The square of a biquaternion is given by the product formula,

$$
\tilde{Ζ}^2=\bigl(Ζ_t^2-(\vec{Ζ},\vec{Ζ})\bigr)e_t+2Ζ_t\vec{Ζ},\qquad (\vec{Ζ},\vec{Ζ})=Ζ_x^2+Ζ_y^2+Ζ_z^2,
$$

so equating $\tilde{Ζ}^2$ to $e_t$ splits the equation into a vector part and a scalar part,

$$
2Ζ_t\vec{Ζ}=0,
$$

$$
Ζ_t^2-(\vec{Ζ},\vec{Ζ})=1 .
$$

Since $\mathbb{C}$ is a field, the vector equation holds exactly when $Ζ_t=0$ or $\vec{Ζ}=0$. The roots of $+1$ therefore split into two disjoint cases: the root is a complex scalar, $\vec{Ζ}=0$, or the root is pure, $Ζ_t=0$. The split is collected in the table.

| Case | Equation | Solutions |
|---|---|---|
| Scalar | $Ζ_t^{2}=1$ | $\pm e_t$ |
| Pure | $(\vec{Ζ},\vec{Ζ})=-1$ | the purely imaginary and the non-Hermitian roots |

### The Trivial Roots

In the scalar case $\tilde{Ζ}=Ζ_te_t$ and the scalar equation reads $Ζ_t^2=1$, so $Ζ_t=\pm1$. The roots in this case are the two elements

$$
\tilde{Ζ}=+e_t,\qquad \tilde{Ζ}=-e_t,
$$

the **trivial roots** of $+1$. They are the only roots of $+1$ in the centre $\mathbb{C}e_t$, and the only ones with non-vanishing scalar part.

### The Non-Trivial Roots

**The non-trivial roots are the pure roots, $\tilde{Ζ}=\vec{Ζ}$ with $(\vec{Ζ},\vec{Ζ})=-1$; they split into the purely imaginary roots and the non-Hermitian roots.**

The pure case splits by whether the vector part is $i$ times a real vector. The first family is the purely imaginary roots; the second is the non-Hermitian roots.

#### The Purely Imaginary Roots

In the pure case $\tilde{Ζ}=\vec{Ζ}$ and the scalar equation reads

$$
(\vec{Ζ},\vec{Ζ})=Ζ_x^2+Ζ_y^2+Ζ_z^2=-1 .
$$

Take first the case in which the vector part is the central imaginary times a real vector, $\vec{Ζ}=i\vec u$ with $\vec u$ real. Since $i$ is central and $\vec u^2=-(u_x^2+u_y^2+u_z^2)e_t$, one has

$$
(i\vec u)^2=i^2\vec u^2=(-1)\bigl(-(u_x^2+u_y^2+u_z^2)e_t\bigr)=(u_x^2+u_y^2+u_z^2)e_t,
$$

so such an element is a root of $+1$ exactly when $u_x^2+u_y^2+u_z^2=1$, that is when $\vec u^2=-e_t$. The roots in this case are the elements

$$
\tilde{Ζ}=+i\vec u,\qquad \tilde{Ζ}=-i\vec u,\qquad \vec u\ \text{real with}\ \vec u^2=-e_t,
$$

a **two-real-parameter family**: three real coefficients of $\vec u$ carrying the single condition $u_x^2+u_y^2+u_z^2=1$. Its members are the only roots of $+1$ whose vector part is $i$ times a real vector, and each is Hermitian, $(\tilde{Ζ})^{*}=\tilde{Ζ}$.

**The purely imaginary roots are the unit sphere of the traceless Hermitian plane.** Since $\mathbb{B}_{\Psi}=\{X:X^{*}=X\}$ and $(i\vec u)^{*}=i\vec u$ for real $\vec u$, the family $\{i\vec u:\lvert\vec u\rvert=1\}$ is the unit sphere of the three-dimensional space $\{i\vec h:\vec h\in\mathbb{R}^{3}\}$ under the form $\mathrm{Sc}(X^{*}Y)$; it is the traceless part of $\mathbb{B}_{\Psi}$, not the whole of it, whose unit sphere is a three-sphere in which this two-sphere sits as the set $\mathrm{Sc}\,X=0$. The Hermitian roots are therefore the directions of the Hermitian half, and the non-Hermitian roots of §*The Non-Hermitian Roots* leave that half.

#### The Non-Hermitian Roots

Let now the vector part be genuinely complex, $\vec{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta,\vec\zeta'$ real pure. Then

$$
(\vec{Ζ},\vec{Ζ})=\sum_k(\zeta_k+i\zeta'_k)^2=\bigl(\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2\bigr)+2i\bigl(\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z\bigr),
$$

so the single complex equation $(\vec{Ζ},\vec{Ζ})=-1$ is the two real equations

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1,\qquad \zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0 .
$$

The case $\vec\zeta=0$ requires $(\zeta'_x)^2+(\zeta'_y)^2+(\zeta'_z)^2=1$ and is the two-real-parameter family of the previous paragraph. The remaining case is $\vec\zeta\neq0$: six real coefficients carrying the two constraints, hence a four-real-parameter family. Its elements are the **non-Hermitian roots** of $+1$, the roots that are not fixed by the star, $\tilde{Ζ}^{*}\neq\tilde{Ζ}$,

$$
\tilde{Ζ}=\vec\zeta+i\vec\zeta',\qquad \vec\zeta\neq0,
$$

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1,\qquad \zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0,
$$

equivalently $\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta=0$. For such a root the imaginary part is automatically nonzero: if $\vec\zeta'=0$ the first equation would give $\zeta_x^2+\zeta_y^2+\zeta_z^2=-1$, impossible, the three squares being non-negative.

#### The Hyperbolic Normal Form

**The form.** The two real vectors of a non-Hermitian root are orthogonal, and the imaginary one is the longer. The root is therefore written with one real number and one orthonormal frame.

**Theorem (the hyperbolic normal form).** Let $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ be a non-Hermitian root and put

$$
r=\lvert\vec\zeta\rvert,\quad s=\lvert\vec\zeta'\rvert,\quad
\vec e_3=\frac{\vec\zeta}{r},\quad \vec e_2=\frac{\vec\zeta'}{s},\quad
\vec e_1=\vec e_2\times\vec e_3,\quad t=\operatorname{arsinh}r .
$$

Then $\vec e_1,\vec e_2,\vec e_3$ is a right-handed orthonormal frame, $s=\cosh t=\sqrt{1+r^{2}}$, and

$$
\boxed{\;\tilde{Ζ}=\sinh t\,\vec e_3+i\cosh t\,\vec e_2\;}.
$$

**Proof.** The vector $\vec\zeta$ is nonzero by hypothesis, so $r>0$ and $\vec e_3$ is defined; the vector $\vec\zeta'$ is nonzero, so $s>0$ and $\vec e_2$ is defined. The second condition reads $\vec\zeta\cdot\vec\zeta'=0$, so $\vec e_2$ and $\vec e_3$ are orthonormal, and $\vec e_1$ completes a right-handed frame. The first condition reads $s^{2}-r^{2}=1$, so $s=\sqrt{1+r^{2}}=\cosh t$ for $t=\operatorname{arsinh}r$, and $\sinh t=r$. Then $\vec\zeta=r\vec e_3=\sinh t\,\vec e_3$ and $\vec\zeta'=s\vec e_2=\cosh t\,\vec e_2$.

**The parameters.** The rapidity $t\ge0$ is one real parameter, the direction $\vec e_3$ of the real part is two, and the direction $\vec e_2$ of the imaginary part in the circle orthogonal to $\vec e_3$ is one; the total is the four real parameters of the family. The frame is determined by the root, and no frame is chosen in the form. The inverse is immediate: $t=\operatorname{arsinh}\lvert\vec\zeta\rvert=\operatorname{arcosh}\lvert\vec\zeta'\rvert$, $\vec e_3=\vec\zeta/\lvert\vec\zeta\rvert$ and $\vec e_2=\vec\zeta'/\lvert\vec\zeta'\rvert$.

**The imaginary part dominates.** From $s^{2}=1+r^{2}$ the inequality $s>r$ is strict for every non-Hermitian root: the imaginary vector is longer than the real one, and the difference of the two squares is exactly $1$. The relative length is the rapidity, $\lvert\vec\zeta'\rvert/\lvert\vec\zeta\rvert=\coth t$, and the ratio tends to $1$ as $t\to\infty$ and to infinity as $t\to0$.

**The boundary is the purely imaginary family.** As $t\to0$ the real part tends to $0$ and the root tends to $i\vec e_2$, a purely imaginary root. The non-Hermitian family therefore approaches the purely imaginary family along the vanishing real part, and the two frames of the two families meet at the boundary: the direction $\vec e_3$ is lost in the limit, the direction $\vec e_2$ survives as $\pm\vec u$. The non-Hermitian roots are the hyperbolic interior of the complexified family whose boundary is the two-sphere of purely imaginary roots.

**The form in the notation of the transport.** The root is the conjugate of $i\vec e_2$ by $\cosh\tfrac t2-i\sinh\tfrac t2\,\vec e_1$, an element of quaternionic norm one that is not unitary; the conjugation is carried out in *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*, §*The Transport*. The argument of *The Hamilton Root Pairing of the Complete Polar Decomposition of a Regular Biquaternion*, §*The Root From Its Coordinates*, reads the two triples of the polar word from this form, $\vec e_2$ being its normal axis.

### Statement of the Theorem

**Theorem (the roots of $+1$).** The roots of $+1$ in $\mathbb{B}$ are exactly the elements of the three following families.

**The trivial roots.** The two central elements

$$
\tilde{Ζ}=+e_t,\qquad \tilde{Ζ}=-e_t .
$$

**The purely imaginary roots.** The two-real-parameter family

$$
\boxed{\;
\tilde{Ζ}=+i\vec u,\qquad \tilde{Ζ}=-i\vec u,\qquad \vec u=u_x\vec e_x+u_y\vec e_y+u_z\vec e_z,\ u_k\in\mathbb{R},\ u_x^2+u_y^2+u_z^2=1
\;},
$$

equivalently over the real vectors with $\vec u^2=-e_t$; since $i$ is central the family is also written $\tilde{Ζ}=\pm\vec u i$.

**The non-Hermitian roots.** The four-real-parameter family

$$
\tilde{Ζ}=\vec\zeta+i\vec\zeta'=\bigl(\zeta_x\vec e_x+\zeta_y\vec e_y+\zeta_z\vec e_z\bigr)+i\bigl(\zeta'_x\vec e_x+\zeta'_y\vec e_y+\zeta'_z\vec e_z\bigr),\qquad \vec\zeta\neq0,
$$

whose six real coefficients satisfy the two conditions

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1,\qquad \zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0,
$$

equivalently $\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta=0$.

The three families are disjoint, and together they are all the roots.

**Proof.** The reduction splits the equation into $2Ζ_t\vec{Ζ}=0$ and $Ζ_t^2-(\vec{Ζ},\vec{Ζ})=1$. If $\vec{Ζ}=0$ then $Ζ_t=\pm1$, the two trivial roots. If $Ζ_t=0$ then $(\vec{Ζ},\vec{Ζ})=-1$; writing $\vec{Ζ}=\vec\zeta+i\vec\zeta'$ with real $\vec\zeta,\vec\zeta'$ turns this into the two real equations of the theorem. The case $\vec\zeta=0$ is the purely imaginary family, and the case $\vec\zeta\neq0$ is the non-Hermitian family. The cases $\vec{Ζ}=0$ and $Ζ_t=0$ are disjoint and exhaustive by the reduction, and within the pure case the two subcases are disjoint and exhaustive; hence the list is complete.

The roots fall into the three following families.

| Family | Form | Real parameters | Size | Position | Fixed by the star? |
|---|---|---|---|---|---|
| Trivial roots | $\tilde{Ζ}=\pm e_t$ | none | two elements | the centre $\mathbb{C}e_t$ | yes |
| Purely imaginary roots | $\tilde{Ζ}=\pm i\vec u$, with $\vec u^2=-e_t$ | two | two-parameter family | the pure subspace | yes |
| Non-Hermitian roots | $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$, with $\vec\zeta\neq0$ and the two real conditions | four | four-parameter family | the pure subspace | no |

### Verification

Each family consists of roots of $+1$.

**Trivial roots.** $(\pm e_t)^2=e_t$.

**Purely imaginary roots.** For $\vec u^2=-e_t$, $(i\vec u)^2=i^2\vec u^2=(-1)(-e_t)=e_t$.

**Non-Hermitian roots.** Expanding,

$$
\tilde{Ζ}^2=(\vec\zeta+i\vec\zeta')^2=\vec\zeta^2-(\vec\zeta')^2+i\bigl(\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta\bigr).
$$

Now $\vec\zeta^2=-\bigl(\zeta_x^2+\zeta_y^2+\zeta_z^2\bigr)e_t$, $(\vec\zeta')^2=-\bigl((\zeta'_x)^2+(\zeta'_y)^2+(\zeta'_z)^2\bigr)e_t$, and the mixed term is a central multiple,

$$
\vec\zeta\vec\zeta'+\vec\zeta'\vec\zeta=-2\bigl(\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z\bigr)e_t=0,
$$

by the second condition. Hence

$$
\tilde{Ζ}^2=-\bigl(\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2\bigr)e_t=-(-1)e_t=e_t,
$$

by the first condition.

The three checks are collected in the table.

| Family | Square | Value |
|---|---|---|
| Trivial roots | $(\pm e_t)^{2}$ | $e_t$ |
| Purely imaginary roots | $(i\vec u)^{2}$ | $e_t$ |
| Non-Hermitian roots | $(\vec\zeta+i\vec\zeta')^{2}$ | $e_t$ |


### Status of the Roots

**Proposition (the roots are not closed under multiplication).** The product of two roots of $+1$ need not be a root of $+1$: the purely imaginary roots $i\vec e_x$ and $i\vec e_y$ are roots of $+1$, but

$$
(i\vec e_x)(i\vec e_y)=i^{2}\vec e_x\vec e_y=-\vec e_z
$$

is invertible and not a root of $+1$. Hence the roots form no group.

**Proof.** $(i\vec e_x)^{2}=(i\vec e_y)^{2}=e_t$, because $i^{2}=-1$ and $\vec e_x^{2}=\vec e_y^{2}=-e_t$; their product is $-\vec e_z$, whose square is $\vec e_z^{2}=-e_t\neq e_t$, and which is invertible with inverse $\vec e_z$.

**Proposition (the roots are invertible).** Every root of $+1$ is invertible, with $\tilde{Ζ}^{-1}=\tilde{Ζ}$, and no root is a zero divisor.

**Proof.** $\tilde{Ζ}^2=e_t$ reads $\tilde{Ζ}\tilde{Ζ}=e_t$, so $\tilde{Ζ}$ is invertible with inverse $\tilde{Ζ}$. An invertible element is not a zero divisor.

**Proposition (purity and the common element).** Every root except the trivial ones is pure, and the roots of $+1$ and the idempotents are disjoint; the only common solution of $\tilde Ζ^2=e_t$ and $\tilde Ζ^2=\tilde Ζ$ is $e_t$, which is excluded from the idempotent class.

**Proof.** The reduction shows that a root is either a complex scalar, hence one of $\pm e_t$, or pure. If $\tilde{Ζ}$ is both a root of $+1$ and an idempotent, then $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}^2=\tilde{Ζ}$, hence $\tilde{Ζ}=e_t$; this scalar is unipotent and excluded from the idempotent class, so no idempotent is a root of $+1$.

Counting the free real parameters: the trivial roots are two isolated elements, the purely imaginary roots are a two-real-parameter family, and the non-Hermitian roots are a four-real-parameter family.

The non-trivial roots therefore lie in the six-real-dimensional vector subspace of pure biquaternions, while the trivial roots lie in the centre. The status of the roots is collected in the table.

| Property | Result |
|---|---|
| Closed under multiplication? | no; $(i\vec e_x)(i\vec e_y)=-\vec e_z$ is not a root |
| Group? | no |
| Units? | yes, $\tilde{Ζ}^{-1}=\tilde{Ζ}$ |
| Zero divisors? | no |
| Position | the trivial roots in the centre, the non-trivial roots in the pure subspace |
| Common with the idempotents | none; the only common solution of the two equations is the excluded scalar $e_t$ |

### The Matrix Reading of a Root

**A root is a reflection.** In the model $\mathsf M_2(\tilde Q)=Q_t\mathrm I_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ the image of a non-trivial root is an involution with eigenvalues $+1$ and $-1$.

**Proposition.** Let $\tilde{Ζ}$ be a root of $+1$ other than $\pm e_t$. Then

$$
\operatorname{tr}\mathsf M_2(\tilde{Ζ})=0,\qquad \det\mathsf M_2(\tilde{Ζ})=-1,\qquad \mathsf M_2(\tilde{Ζ})^{2}=\mathrm I_2,
$$

and the eigenvalues of $\mathsf M_2(\tilde{Ζ})$ are $+1$ and $-1$.

**Proof.** The trace is $2Ζ_t=0$, the root being pure. The determinant is the quaternionic norm, $\det\mathsf M_2(\tilde{Ζ})=\langle\tilde{Ζ}\rangle_{\natural}=Ζ_t^{2}+(\vec{Ζ},\vec{Ζ})=0-1=-1$. A $2\times2$ matrix with trace $0$ and determinant $-1$ has characteristic polynomial $\lambda^{2}-1$, hence eigenvalues $\pm1$, and $\mathsf M_2(\tilde{Ζ})^{2}=\mathrm I_2$ by Cayley–Hamilton.

**The two eigenlines are the pair.** Since $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+\tilde{Ζ})$, the image of $\tilde\Pi_{\mathrm{id},++}$ is the $+1$ eigenspace, and the image of $\tilde\Pi_{\mathrm{id},--}$ is the $-1$ eigenspace. The pair of a root is therefore the pair of eigenlines of a reflection, and the two idempotents are the two projections onto them.

**The two families of roots are the two kinds of reflection.** At a purely imaginary root $\mathsf M_2(i\vec u)=\sum_ku_k\sigma_k$ is Hermitian and unitary, so the reflection is unitary and its two eigenlines are orthogonal. At a non-Hermitian root the matrix is neither Hermitian nor unitary, the eigenlines are not orthogonal, and the reflection is diagonalised by a hyperbolic element of $SL_2(\mathbb{C})$ rather than by a unitary; the conjugating element is written in *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*, §*The Transport*.

**The trivial roots are the two scalars.** The images of $\pm e_t$ are $\pm\mathrm I_2$, the two central involutions, and the pair they carry is degenerate. The pair $\{\tilde{Ζ},-\tilde{Ζ}\}$ goes to $\{A,-A\}$, and the product of the two matrices is $-\mathrm I_2$.


## The Halving Map

**The non-trivial roots of $+1$ are in bijection with the potency idempotents by $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$, with inverse $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$.**

The two trivial roots $\pm e_t$ give $e_t$ and $0$ under $H$; both satisfy $p^2=p$, but they are excluded from the idempotent class: $0$ is nilpotent and $e_t$ is unipotent. A non-trivial root carries two idempotents, not one: the halving map picks the member attached to $+1$, and the other is its value at $-\tilde{Ζ}$, with

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ}),\qquad
\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ}).
$$

The two are a complete orthogonal pair, $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})+\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=e_t$ and $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=0$, and the root is their difference, $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$.

**Proof.** If $\tilde{Ζ}^2=e_t$ then

$$
\tfrac14(e_t+\tilde{Ζ})^2=\tfrac14(e_t+2\tilde{Ζ}+e_t)=\tfrac12(e_t+\tilde{Ζ}),
$$

and if $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ then $(2\tilde Q_{\mathrm{id}}-e_t)^2=4\tilde Q_{\mathrm{id}}^2-4\tilde Q_{\mathrm{id}}+e_t=e_t$. The two maps are inverse on the non-trivial roots and the potency idempotents. The complete orthogonal pair and the difference identity are the computations of *The Idempotents of the Biquaternion Algebra*, §*The Two Idempotents of a Root*. ∎

Every idempotent of the algebra is read through that map on the non-trivial roots of $+1$ alone, and the families of idempotents are the families of those roots read through it. The details are in *The Idempotents of the Biquaternion Algebra*.

## Summary

The roots of $+1$ in $\mathbb{B}$ are, by the vector–scalar split and the product formula $\tilde{Ζ}^2=(\mathsf Z_t^2-(\vec{\mathsf Z},\vec{\mathsf Z}))e_t+2\mathsf Z_t\vec{\mathsf Z}$:

1. **Trivial roots:** $\tilde{Ζ}=\pm e_t$.
2. **Purely imaginary roots:** $\tilde{Ζ}=\pm i\vec u$, where $\vec u$ is real with $\vec u^2=-e_t$, a two-real-parameter family.
3. **Non-Hermitian roots:** $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta\neq0$ and the two real conditions $\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1$ and $\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0$, a four-real-parameter family.

All roots except the trivial ones are pure. Every root of $+1$ is invertible, with $\tilde{Ζ}^{-1}=\tilde{Ζ}$, and the root set is not closed under multiplication, hence not a group. The roots of $-1$ are read off the roots of $+1$ by the central imaginary, $\tilde{Ζ}\mapsto i\tilde{Ζ}$, a bijection that turns the three families into the two central scalars $\pm i$, the family of pure real roots $\pm\vec u$, and the family $-\vec\zeta'+i\vec\zeta$; the mechanism needs a central scalar of square $-1$ and is not universal.

The root set is the fibre over $e_t$: the two trivial roots are the scalar roots, and the non-trivial roots are the pure solutions of $(\vec{\mathsf Z},\vec{\mathsf Z})=-1$. Under the halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ the non-trivial roots correspond to the potency idempotents, classified in *The Idempotents of the Biquaternion Algebra*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | The quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | The central scalar imaginary, $i^2=-1$ |
| $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$ | A root of $+1$, $\tilde{Ζ}^2=e_t$ |
| $\vec{\mathsf Z}=\vec\zeta+i\vec\zeta'$ | Its vector part, with $\vec\zeta,\vec\zeta'$ real pure |
| $N=Q_t^2+B^2$, $B^2=Q_x^2+Q_y^2+Q_z^2$ | Quaternionic norm and vector square |
| $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | The halving map from non-trivial roots of $+1$ to the idempotents |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | The two idempotents carried by the root |

## Further Reading

- [The Square Roots of Minus One in the Biquaternion Algebra](the-square-roots-of-minus-one-in-the-biquaternion-algebra.html), for the roots of $-e_t$.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the roots of $0$ and the nilpotent cone.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the halving map, the idempotents and their geometry.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the general scalar line fibre of which $q=+1$ is one value.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce decomposition attached to a root of $+1$.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the basis carried by a root.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68, for the central case.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the algebraic properties of the biquaternions.
