# __The Square Roots of One and the Idempotents of the Biquaternion Algebra__

## Introduction

The multiplication of the algebra $\mathbb{B}$ is the plain product $\tilde Q_1\tilde Q_2$ of *The Plain Bilinear Product*, and that product is the one read throughout this article.

The article treats two subjects, and in this order. The first is the square roots of the central value $+1$, the elements $\tilde{Ζ}\in\mathbb{B}$ with

$$
\tilde{Ζ}^2=e_t .
$$

The second is the idempotents of the algebra, the elements $\tilde Q_{\mathrm{id}}$ with $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$. The two subjects are one subject, because the **halving map**

$$
H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ}),\qquad \tilde{Ζ}^2=e_t,
$$

is a bijection from the roots of $+1$ other than the two scalar roots $\pm e_t$ onto the idempotents, with inverse $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$. The two scalar roots $\pm e_t$ give $e_t$ and $0$ under $H$; both satisfy $p^2=p$, but they are excluded from the idempotent class: $0$ is nilpotent and $e_t$ is unipotent. A non-trivial root carries two idempotents and not one: the halving map picks the member attached to $+1$, and the other is its value at $-\tilde{Ζ}$; with $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ and $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ})$, the two are a complete orthogonal pair, $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})+\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=e_t$ and $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=0$, and the root is their difference, $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$. The reason is a two-line computation: if $\tilde{Ζ}^2=e_t$ then $\tilde Q_{\mathrm{id}}^2=\tfrac14(e_t+2\tilde{Ζ}+e_t)=\tilde Q_{\mathrm{id}}$, and if $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ then $(2\tilde Q_{\mathrm{id}}-e_t)^2=4\tilde Q_{\mathrm{id}}^2-4\tilde Q_{\mathrm{id}}+e_t=e_t$. Every idempotent of the algebra is read through that map on the non-trivial roots of $+1$ alone, and the families of idempotents are the families of those roots read through it.

**The results.** The roots of $+1$ are the two **trivial roots** $\pm e_t$; the **purely imaginary roots** $\pm i\vec u$ over the real vectors $\vec u$ with $\vec u^2=-e_t$, a two-real-parameter family; and the **non-Hermitian roots** $\vec\zeta+i\vec\zeta'$ with $\vec\zeta\neq0$ and the two real conditions $\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1$ and $\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0$, a four-real-parameter family. There are no others. Every idempotent of the algebra is of the form $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+\tilde{Ζ})$ with $\tilde{Ζ}$ a non-trivial root of $+1$; the **purely imaginary roots** give the **Hermitian idempotents**, and the **non-Hermitian roots** give a four-real-parameter family of **non-Hermitian idempotents** lying in none of the four four-dimensional remarkable subspaces. The two scalar roots $\pm e_t$ give $e_t$ and $0$, which are unipotent and nilpotent and not idempotents. Each root carries the two idempotents $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ and $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=e_t-\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$, a complete orthogonal pair whose difference is the root; the class $\{\tilde{Ζ},-\tilde{Ζ}\}$ gives the same unordered pair.

The following table collects the results at a glance.

| Item | Result | Size |
|---|---|---|
| Roots of $+1$ | $\pm e_t$; $\pm i\vec u$; $\vec\zeta+i\vec\zeta'$ | two isolated, a two-parameter family, a four-parameter family |
| Roots of $-1$ | $\pm i$; $\pm\vec u$; $-\vec\zeta'+i\vec\zeta$ | two isolated, a two-parameter family, a four-parameter family |
| Root set | not closed under multiplication, hence not a group | — |
| Idempotents | $\tfrac12(e_t\pm i\vec u)$; $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ | a two-parameter family, a four-parameter family |
| Excluded scalar solutions | $0,e_t$ (satisfy $p^2=p$; nilpotent and unipotent, not idempotents) | two isolated |
| Hermitian idempotents | $\tfrac12(e_t\pm i\vec u)$, the star fixing them | a two-parameter family |
| Non-Hermitian idempotents | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$, not fixed by the star | a four-parameter family |
| Halving map | bijection from the non-trivial roots of $+1$ to the idempotents, $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | two-to-one on unordered pairs |
| Standard pair | $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$, orthogonal, complete and primitive | two elements |
| Zero divisors | every non-trivial idempotent; every non-pure zero divisor is $2Q_t\tilde Q_{\mathrm{id}}$ | two families |
| Involutions | the quaternion conjugation and the bar exchange the standard pair; the star fixes both | three involutions |

The article is algebraic. It does not treat the roots of the general quadratic $\tilde{Ζ}^2=\tilde Q$, which is *The Square Roots of a General Element in the Biquaternion Algebra*; the roots of $0$ and the nilpotents, which are *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*; the structure of the zero-divisor set, which is *Non-Regular Elements in the Biquaternion Algebra: the Zero Divisors*; or the corner decomposition the standard idempotents produce, which is *Peirce Decompositions of the Biquaternion Algebra*. The subsection §*The Roots of Minus One* records how the roots of $-1$ are read off the roots of $+1$; it is a remark, it is used nowhere, and it opens nothing.

$$
(\vec Q_1,\vec Q_2)=\sum_kQ_{1k}Q_{2k},
$$

and the square of a pure element is $\vec Q^2=-(\vec Q,\vec Q)e_t$. The remarkable subspaces $\mathbb{B}_{C}$, $\mathbb{B}_{V}$, $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. A root of a central value is written $\tilde{Ζ}$ (§*The Root Convention* of *Special Element and Peirce Conventions*), an idempotent $\tilde Q_{\mathrm{id}}$ (§*The Idempotent Convention*), the two members of a complete pair with the two signs, $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, the subscript $+$ naming the member attached to $+1$, and a generic element $\tilde Q$.

The equations name a product, so the roots and the idempotents are relative to it. The general definition of the power, the square and the root of a central value is *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, §*Powers, the Square and the Roots*, and the general definition of an idempotent, with the orthogonal, complete and primitive families and the Hermitian idempotent, is the same article. Throughout this article the square is the one of the general plain bilinear product, the multiplication of the algebra; the other three general products carry roots and idempotents of their own, and they are *Square Roots of One and the Idempotents of the General Plain Sesqualgebra*, *Square Roots of One and the Idempotents of the General Quaternionic Algebra* and *Square Roots of One and the Idempotents of the General Quaternionic Sesqualgebra*.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article — the axis, the ordered completion, the oriented orthonormal basis and the Peirce basis — is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article defines its object for its own sake and needs no declared direction; the reader who wants the chain reads it there.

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

### The Roots of Minus One

**Proposition (the roots of $-1$).** The equation $\tilde{Ζ}^{2}=-e_t$ has the two central scalars $\pm i$; the family $\pm\vec u$ over the real vectors $\vec u$ with $\vec u^2=-e_t$; and the family $-\vec\zeta'+i\vec\zeta$ with the same two real conditions as the non-Hermitian roots of $+1$, with the sign of the first reversed.

**Proof.** The central imaginary turns the roots of $+1$ into the roots of $-1$: if $\tilde{Ζ}^2=e_t$ then $(i\tilde{Ζ})^2=i^2\tilde{Ζ}^2=-e_t$, because $i$ is central, and since $i$ is invertible the map $\tilde{Ζ}\mapsto i\tilde{Ζ}$ is a bijection from the roots of $+1$ onto the roots of $-1$. The trivial roots go to $\pm i$, the purely imaginary roots to $\pm\vec u$, and the non-Hermitian roots to $-\vec\zeta'+i\vec\zeta$.

The result is collected in the table.

| Equation | Solutions | Size | Relation to the roots of $+1$ |
|---|---|---|---|
| $\tilde{Ζ}^{2}=-e_t$ | $\pm i$; $\pm\vec u$; $-\vec\zeta'+i\vec\zeta$ | two isolated, a two-parameter family, a four-parameter family | $i\{\text{the roots of }+1\}$ |

The mechanism is not universal. It needs a central scalar of square $-1$ that can be moved past the two slots of the product; in a sesquilinear product, where the second slot conjugates, scalar multiplication cannot flip the sign this way, and the roots of $-1$ are then read from the roots of $+1$ by no such map, or are absent altogether. The roots of $-1$ are quoted here and are used nowhere in this article.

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

## The Idempotents

**The idempotents of $\mathbb{B}$ are exactly the Hermitian idempotents $\tfrac12(e_t\pm i\vec u)$ and the non-Hermitian idempotents $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$; the standard pair is orthogonal, complete and primitive, and every idempotent is the image of exactly one non-trivial root of $+1$ under the halving map.**

The **idempotents** of $\mathbb{B}$ are the elements satisfying $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$, the square being the one of the general plain bilinear product. They correspond to projectors under multiplication, and in $\mathbb{B}$ they do two jobs at once: they classify the non-pure zero divisors, every one of which is a complex multiple of an idempotent; and they are in bijection with the non-trivial roots of $+1$ through the halving map, each non-trivial root carrying a complete orthogonal pair, so their classification is the classification of those roots. The definition and the families are the general ones of *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, read here in the general plain bilinear product.

### The Definition

**Definition.** An element $\tilde Q_{\mathrm{id}}$ of $\mathbb{B}$ is an **idempotent of the biquaternion algebra** when

$$
\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}\notin\{0,e_t\} .
$$

The two scalar solutions $0$ and $e_t$ satisfy the equation, but they are excluded from the potency idempotent class: $0$ is nilpotent and $e_t$ is unipotent, so neither is an idempotent. The equation names a product, and the notion is relative to it: throughout this article the product is the general plain bilinear product, the multiplication of the algebra, and another product is named where it is meant. The idempotents of the other three general products are not these; each is the subject of its own article, and the four sets are compared in *Square Roots of One and the Idempotents in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

Two idempotents $\tilde Q_{\mathrm{id}},\tilde Q_{\mathrm{id}}'$ are **orthogonal** when $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}'=\tilde Q_{\mathrm{id}}'\tilde Q_{\mathrm{id}}=0$; a family is **pairwise orthogonal** when its members are pairwise orthogonal, and **complete** when in addition their sum is $e_t$.

Idempotents encode direct summands of the algebra: an idempotent $\tilde Q_{\mathrm{id}}$ and its complement $e_t-\tilde Q_{\mathrm{id}}$ split the underlying complex vector space,

$$
\mathbb{B}=\mathbb{B}\tilde Q_{\mathrm{id}}\oplus\mathbb{B}(e_t-\tilde Q_{\mathrm{id}}),\qquad \mathbb{B}=\tilde Q_{\mathrm{id}}\mathbb{B}\oplus(e_t-\tilde Q_{\mathrm{id}})\mathbb{B},
$$

and every such decomposition arises from an idempotent. A **primitive** idempotent is one that is not a sum of two nonzero orthogonal idempotents. The general statements, with the orthogonal, complete and primitive families, the Hermitian idempotent and the Peirce decomposition, are *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

### The Two Idempotents of a Root

**A non-trivial root $\tilde{Ζ}$ of $+1$ carries the two idempotents $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ and $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=e_t-\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$; they are complete and orthogonal, and their difference is the root.**

**Theorem (the two idempotents of a root).** For a non-trivial root $\tilde{Ζ}$ of $+1$, the elements

$$
\boxed{\;
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ}),\qquad \tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})
\;}
$$

are idempotent, complete and orthogonal; the identities are collected in the table.

| Identity | Value |
|---|---|
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})^{2}$ | $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$ |
| $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})^{2}$ | $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$ | $0$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})+\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | $e_t$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | $\tilde{Ζ}$ |

**Proof.** The idempotence is the computation

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})^2=\tfrac14(e_t+\tilde{Ζ})^2=\tfrac14(e_t+2\tilde{Ζ}+\tilde{Ζ}^2)=\tfrac14(2e_t+2\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),
$$

and the same computation with $\tilde{Ζ}$ replaced by $-\tilde{Ζ}$ gives the second identity. The sum is $\tfrac12(e_t+\tilde{Ζ})+\tfrac12(e_t-\tilde{Ζ})=e_t$. The product is

$$
\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac14(e_t+\tilde{Ζ})(e_t-\tilde{Ζ})=\tfrac14(e_t-\tilde{Ζ}^2)=0,
$$

and equally in the other order. The difference is $\tfrac12(e_t+\tilde{Ζ})-\tfrac12(e_t-\tilde{Ζ})=\tilde{Ζ}$.

The pair is written with the two signs rather than with two numbers, as §*The Idempotent Convention* of *Special Element and Peirce Conventions* provides for a complete pair: the subscript $+$ names the member attached to $+1$, the subscript $-$ the member attached to $-1$.

The trivial roots give the trivial pairs: the pair of $+e_t$ is $(e_t,0)$ and the pair of $-e_t$ is $(0,e_t)$. Every root therefore carries exactly two solutions of the idempotent equation; the two trivial roots produce the excluded scalars $0$ and $e_t$, while every non-trivial root produces a pair of potency idempotents. The next section computes what the two do together.

### The Arithmetic of the Pair

**The pair of a root is complete, $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t$; the root is its difference, $\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}=\tilde{Ζ}$; the pair is orthogonal, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$; and multiplication by the root is the sign change of the pair, $+1$ on $\tilde\Pi_{\mathrm{id},++}$ and $-1$ on $\tilde\Pi_{\mathrm{id},--}$.**

Throughout this section $\tilde{Ζ}$ is a non-trivial root of $+1$ and $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$, $\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ its two idempotents, as in §*The Two Idempotents of a Root*.

**Addition.** The pair is **complete**: the two idempotents sum to the unit,

$$
\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+\tilde{Ζ})+\tfrac12(e_t-\tilde{Ζ})=e_t .
$$

**Subtraction.** The two idempotents differ by the root,

$$
\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t+\tilde{Ζ})-\tfrac12(e_t-\tilde{Ζ})=\tilde{Ζ},
$$

so that the root is read on the pair as $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, equivalently $\tilde{Ζ}=2\tilde\Pi_{\mathrm{id},++} - e_t$. Each idempotent is the complement of the other, and replacing the root by $-\tilde{Ζ}$ interchanges them,

$$
\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ})=\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ}),\qquad \tilde\Pi_{\mathrm{id},--}(-\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}).
$$

**Multiplication.** The pair is **orthogonal**,

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tfrac14(e_t+\tilde{Ζ})(e_t-\tilde{Ζ})=\tfrac14(e_t-\tilde{Ζ}^2)=0,
$$

and equally $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$. The four products of the pair are collected in the multiplication table.

| $\cdot$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},++}$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $\tilde\Pi_{\mathrm{id},--}$ |

so the $\mathbb{C}$-span $\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ is a commutative subalgebra isomorphic to $\mathbb{C}\times\mathbb{C}$, with the componentwise product $(s\tilde\Pi_{\mathrm{id},++} + t\tilde\Pi_{\mathrm{id},--})(s'\tilde\Pi_{\mathrm{id},++} + t'\tilde\Pi_{\mathrm{id},--})=ss'\tilde\Pi_{\mathrm{id},++} + tt'\tilde\Pi_{\mathrm{id},--}$, and the root is the element $(+1,-1)$ of that algebra.

Multiplication by the root is diagonal on the pair. On the left,

$$
\tilde{Ζ}\tilde\Pi_{\mathrm{id},++}=\tfrac12(\tilde{Ζ}+\tilde{Ζ}^2)=\tfrac12(e_t+\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++},\qquad \tilde{Ζ}\tilde\Pi_{\mathrm{id},--}=\tfrac12(\tilde{Ζ}-\tilde{Ζ}^2)=-\tfrac12(e_t-\tilde{Ζ})=-\tilde\Pi_{\mathrm{id},--},
$$

and on the right $\tilde\Pi_{\mathrm{id},++}\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}\tilde{Ζ}=-\tilde\Pi_{\mathrm{id},--}$. Left multiplication by the root therefore acts by $+1$ on the subspace $\tilde\Pi_{\mathrm{id},++}\mathbb{B}$ and by $-1$ on $\tilde\Pi_{\mathrm{id},--}\mathbb{B}$, and right multiplication by the root acts by $+1$ on the subspace $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and by $-1$ on $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$. Since the pair is complete, every element splits on both sides,

$$
\mathbb{B}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\oplus\tilde\Pi_{\mathrm{id},--}\mathbb{B},\qquad \mathbb{B}=\mathbb{B}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{B}\tilde\Pi_{\mathrm{id},--},
$$

and these are exactly the signed-space decompositions of the two multiplications; the operator of left multiplication by the root is an involution, its square being the identity because $\tilde{Ζ}^2=e_t$. The action is collected in the table.

| Multiplication by $\tilde{Ζ}$ | On $\tilde\Pi_{\mathrm{id},++}$ | On $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|
| left | $+1$ | $-1$ |
| right | $+1$ | $-1$ |

### The Standard Idempotents

**The algebra carries the standard orthogonal idempotents $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z)$ and $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$, the two idempotents of the root $i\vec e_z$, with $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t$; each is primitive.** The pair is the standard one because a root is a choice and this is the frame's: at a state's own axis, the particular spatial direction $\vec u_{\mathrm r}$, the pair is $\tfrac12(e_t\pm i\vec u_{\mathrm r})$, and $\vec e_z$ is the worked example. Every statement below is about the pair at the root, so none of it depends on which unit is printed.

Put

$$
\tilde\Pi_{\mathrm{id},++}=\frac{e_t+i\vec e_z}{2},\qquad \tilde\Pi_{\mathrm{id},--}=\frac{e_t-i\vec e_z}{2}.
$$

They are the pair of the root $\tilde{Ζ}=i\vec e_z$, that is $\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}(i\vec e_z)$ and $\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}(i\vec e_z)$ in the notation of §*The Two Idempotents of a Root*, and $i\vec e_z$ is a root of $+1$, since $(i\vec e_z)^2=i^2\vec e_z^2=(-1)(-1)=e_t$. Hence $\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$ by §*The Two Idempotents of a Root*, and

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=\frac{e_t-(i\vec e_z)^2}{4}=0,\qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t .
$$

So $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are orthogonal idempotents summing to the unit. They are not central, since $\vec e_x$ anticommutes with $i\vec e_z$ and so does not commute with either. Each is primitive, and these two are the standard idempotents of the algebra. The properties of the pair are collected in the table.

| Property | $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ |
|---|---|
| Orthogonal | $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$ |
| Complete | $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ |
| Central | no |
| Primitive | yes |
| Hermitian idempotent | yes, $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$ |
| Zero divisor | yes, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ |

Left multiplication by $\vec e_z$ and by $\vec e_y$ acts on them as

$$
\vec e_z\tilde\Pi_{\mathrm{id},++}=-i\tilde\Pi_{\mathrm{id},++},\qquad \vec e_z\tilde\Pi_{\mathrm{id},--}=i\tilde\Pi_{\mathrm{id},--},\qquad \vec e_y\tilde\Pi_{\mathrm{id},++}=i\vec e_x\tilde\Pi_{\mathrm{id},++},
$$

the first because $\vec e_z\tilde\Pi_{\mathrm{id},++}=(\vec e_z+i\vec e_z^2)/2=(\vec e_z-i)/2=-i\tilde\Pi_{\mathrm{id},++}$, and similarly for $\tilde\Pi_{\mathrm{id},--}$. The relations reduce the four products $e_\mu\tilde\Pi_{\mathrm{id},++}$ to $\tilde\Pi_{\mathrm{id},++}$ and $\vec e_x\tilde\Pi_{\mathrm{id},++}$, so that $\{\tilde\Pi_{\mathrm{id},++},\vec e_x\tilde\Pi_{\mathrm{id},++}\}$ is a $\mathbb{C}$-basis of the subspace $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$. The two subspaces, their direct-sum decomposition of $\mathbb{B}$, their bases and their structure are *Peirce Decompositions of the Biquaternion Algebra*.

### The Classification of the Idempotents

**Every solution of the idempotent equation of $\mathbb{B}$ is either trivial ($0$ or $e_t$) or of the form $\tilde Q_{\mathrm{id}}=\tfrac12(e_t+\tilde{Ζ})$ with $\tilde{Ζ}$ a non-trivial root of $+1$; in the potency vocabulary $0$ and $e_t$ are excluded, so every potency idempotent is of the second form. There are no others.**

**Theorem (the idempotents).** Every potency idempotent of $\mathbb{B}$ is of the form

$$
\boxed{\;
\tilde Q_{\mathrm{id}}=\tfrac12 e_t+\tfrac12\tilde{Ζ}
\;},
$$

where $\tilde{Ζ}\in\mathbb{B}$ is a non-trivial root of $+1$, that is $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$. Equivalently, every solution of the idempotent equation is one of the two trivial scalars $0,e_t$ or of this form. There are no other solutions of the idempotent equation in $\mathbb{B}$.

**Proof.** Write $\tilde Q_{\mathrm{id}}=Q_te_t+\vec Q$ with $Q_t\in\mathbb{C}$ and $\vec Q$ pure. Then

$$
\tilde Q_{\mathrm{id}}^2=\bigl(Q_t^2-(\vec Q,\vec Q)\bigr)e_t+2Q_t\vec Q,
$$

and equating this to $\tilde Q_{\mathrm{id}}=Q_te_t+\vec Q$ gives the two equations

$$
Q_t^2-(\vec Q,\vec Q)=Q_t,\qquad 2Q_t\vec Q=\vec Q .
$$

If $\vec Q=0$ then $Q_t^2=Q_t$, so $Q_t=0$ or $Q_t=1$; these two scalar solutions are excluded from the idempotent class. If $\vec Q\neq0$ then the second equation gives $Q_t=1/2$, and substituting into the first gives

$$
(\vec Q,\vec Q)=-\tfrac14 .
$$

Put $\tilde{Ζ}=2\vec Q$. Then $\tilde{Ζ}$ is pure and

$$
(\tilde{Ζ},\tilde{Ζ})=\sum_k(2\Pi_k)^2=4(\vec Q,\vec Q)=-1,
$$

so $\tilde{Ζ}^2=-(\tilde{Ζ},\tilde{Ζ})e_t=e_t$: the element $\tilde{Ζ}$ is a root of $+1$, and $\vec Q=\tilde{Ζ}/2$, whence $\tilde Q_{\mathrm{id}}=\tfrac12 e_t+\tfrac12\tilde{Ζ}$. The other member of the pair is obtained by replacing $\tilde{Ζ}$ by $-\tilde{Ζ}$, which is again a root of $+1$.

The excluded scalar roots $\tilde{Ζ}=\pm e_t$ correspond to $e_t$ and $0$ under $\tfrac12(e_t+\tilde{Ζ})$; they are the unipotent and nilpotent scalars, not idempotents.

### The Correspondence with the Roots of One

**The halving map $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ is a bijection from the non-trivial roots of $+1$ onto the idempotents; the pair map $\tilde{Ζ}\mapsto(\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ}))$ is a bijection from the non-trivial roots of $+1$ onto the ordered complete orthogonal pairs of idempotents; and the class $\{\tilde{Ζ},-\tilde{Ζ}\}$ gives the same unordered pair.**

**Theorem (the halving map).** The map

$$
\boxed{\;
H(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})
\;}
$$

is a **bijection** from the set of roots of $+1$ other than $\pm e_t$ onto the set of idempotents of $\mathbb{B}$.

**Proof.** *Well defined:* if $\tilde{Ζ}^2=e_t$ and $\tilde{Ζ}\neq\pm e_t$, then $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})^2=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$ by §*The Two Idempotents of a Root*, and the image is neither $0$ nor $e_t$ because the preimages of $0$ and $e_t$ are $-e_t$ and $e_t$. *Injective:* $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}')$ gives $\tilde{Ζ}=\tilde{Ζ}'$, since $\tilde{Ζ}=2\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-e_t$. *Surjective:* the classification theorem says every idempotent is $\tfrac12(e_t+\tilde{Ζ})$ or $\tfrac12(e_t-\tilde{Ζ})$ for some root $\tilde{Ζ}$ of $+1$ other than $\pm e_t$; the first is $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$, and the second is $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ})$, while $-\tilde{Ζ}$ is again a root of $+1$.

**Theorem (the pair map).** The map

$$
\tilde{Ζ}\longmapsto\bigl(\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ}),\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})\bigr)
$$

is a **bijection** from the set of roots of $+1$ other than $\pm e_t$ onto the set of ordered pairs $(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ of idempotents that are complete and orthogonal, $\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t$ and $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$.

**Proof.** *Well defined:* the pair of a root is complete and orthogonal by §*The Arithmetic of the Pair*. *Injective:* the root is recovered from the pair, $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, so two roots with the same pair are equal. *Surjective:* an ordered complete orthogonal pair $(\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--})$ gives the element $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$, and

$$
\tilde{Ζ}^2=\tilde\Pi_{\mathrm{id},++}^2-\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} - \tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}=e_t,
$$

so $\tilde{Ζ}$ is a root of $+1$ and the pair is its pair.

The pair map is a bijection, so the idempotent classification and the root classification are the same classification read through it. The three root families and the idempotents they carry correspond as follows.

| Family | Root $\tilde{Ζ}$ | $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})$ | Unordered pair |
|---|---|---|---|---|
| Purely imaginary roots | $\pm i\vec u$ | $\tfrac12(e_t\pm i\vec u)$ | $\tfrac12(e_t\mp i\vec u)$ | $\{\tfrac12(e_t+i\vec u),\tfrac12(e_t-i\vec u)\}$ |
| Non-Hermitian roots | $\vec\zeta+i\vec\zeta'$ | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ | $\tfrac12(e_t-\vec\zeta-i\vec\zeta')$ | $\{\tfrac12(e_t+\vec\zeta+i\vec\zeta'),\tfrac12(e_t-\vec\zeta-i\vec\zeta')\}$ |

The signs in a row are correlated, and the third and fourth columns are the two members of the ordered pair. The two scalar roots $\pm e_t$ are excluded: their images are $e_t$ and $0$, which are unipotent and nilpotent and not idempotents.

Consequently the **complementary pairs** $\{\tilde Q_{\mathrm{id}},e_t-\tilde Q_{\mathrm{id}}\}$ of idempotents, unordered, are in bijection with the non-trivial roots of $+1$ modulo the sign identification $\tilde{Ζ}\sim-\tilde{Ζ}$, since

$$
\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=e_t-\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tilde\Pi_{\mathrm{id},++}(-\tilde{Ζ}).
$$

The inverse of the halving map is $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$, and the root is the difference of its pair, $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++} - \tilde\Pi_{\mathrm{id},--}$.

### The Families of Idempotents

**The idempotents fall into two families: the Hermitian idempotents and the non-Hermitian idempotents. The scalar solutions $0$ and $e_t$ are excluded from the class.**

The idempotents fall into the two following families; the two scalar solutions $0$ and $e_t$ are not idempotents.

| Family | Form | Real parameters | Size | Position | Fixed by the star? |
|---|---|---|---|---|---|
| Non-trivial Hermitian idempotents | $\tfrac12(e_t\pm i\vec u)$, with $\vec u^2=-e_t$ | two | two-parameter family | $\mathbb{B}_{\Psi}$ | yes |
| Non-Hermitian idempotents | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$, with $\vec\zeta\neq0$ and the two real conditions | four | four-parameter family | none of the four four-dimensional subspaces | no |

Since $i\vec u$ is Hermitian for a real vector $\vec u$ with $\vec u^2=-e_t$, these are the non-trivial Hermitian idempotents, and they lie in the Hermitian subspace $\mathbb{B}_{\Psi}$. They are the idempotents attached to the Hermitian elements of the algebra. A Hermitian idempotent satisfies $\tilde Q_{\mathrm{id}}^{*}=\tilde Q_{\mathrm{id}}$, and two idempotents are orthogonal when their product vanishes. For the non-Hermitian root the vector part $\tfrac12(\vec\zeta+i\vec\zeta')$ carries both a nonzero real part $\vec\zeta$ and a nonzero imaginary part $\vec\zeta'$, so the idempotent lies in none of the four four-dimensional subspaces $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$. The halving map is a bijection on the non-trivial roots, so the purely imaginary roots give the two-real-parameter family of Hermitian idempotents, and the non-Hermitian roots give the four-real-parameter family of non-Hermitian idempotents. Every idempotent is a zero divisor, as §*Idempotents and the Zero Divisors* shows, so the idempotents lie in the zero-divisor set of *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors*; the excluded scalars $0$ and $e_t$ are outside it, $e_t$ being invertible and $0$ excluded by the zero-divisor convention.

### Idempotents and the Zero Divisors

**Every non-trivial idempotent is a zero divisor, and conversely every non-pure zero divisor is the complex multiple $\tilde Q=2Q_t\tilde Q_{\mathrm{id}}$ of a non-trivial idempotent.**

A non-trivial idempotent is a zero divisor, since

$$
\tilde Q_{\mathrm{id}}(e_t-\tilde Q_{\mathrm{id}})=\tilde Q_{\mathrm{id}}-\tilde Q_{\mathrm{id}}^2=0,
$$

and both factors are nonzero because $\tilde Q_{\mathrm{id}}\notin\{0,e_t\}$. Conversely, every non-pure zero divisor — every zero divisor with $Q_t\neq0$ — is a complex multiple of a non-trivial idempotent,

$$
\tilde Q=2Q_t\tilde Q_{\mathrm{id}},\qquad \tilde Q_{\mathrm{id}}=\frac{\tilde Q}{2Q_t}.
$$

**The two classes meet only at $0$.** If $\tilde Q_{\mathrm{id}}^2=\tilde Q_{\mathrm{id}}$ and $\tilde Q_{\mathrm{id}}^2=0$ then $\tilde Q_{\mathrm{id}}=0$, so no idempotent is a nonzero nilpotent.

The two kinds of zero divisor are collected in the table.

| Zero divisor | Form | Relation to the idempotents |
|---|---|---|
| Non-pure | $\tilde Q=2Q_t\tilde Q_{\mathrm{id}}$, $Q_t\neq0$ | a complex multiple of a non-trivial idempotent |
| Pure | separate family | not of this form |

The derivation, from the square relation $\tilde Q^2=2Q_t\tilde Q$ that the non-pure family satisfies, together with the structure of the two families of the zero-divisor set and their distribution among the remarkable subspaces, is *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors*.

**The norm and the spectrum.** A non-trivial idempotent has $Q_t=\tfrac12$ and $B^2=-\tfrac14$, so its norm is $N(\tilde Q_{\mathrm{id}})=\tfrac14-\tfrac14=0$. It is therefore Non-Regular, non-invertible and a point of the null cone. Its spectrum is $\{1,0\}$, with minimal polynomial $X(X-1)$; it is Radial. The non-pure family therefore consists of zero divisors that are Radial, while the pure family has $B^2=0$ and is Non-Radial. The status table for both classes is *Introduction to the Four Strata of Regularity and Radiality*.

### Idempotents and the Involutions

**For the standard pair, the quaternion conjugation and the bar exchange $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$, while the star fixes both.**

The action of the involutions on the idempotents is collected in the table.

| Involution | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| quaternion $\tilde Q^{\natural}=Q_t-\vec Q$ | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},--}$ | $\tilde\Pi_{\mathrm{id},++}$ |
| bar $\bar{\cdot}$ | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},--}$ | $\tilde\Pi_{\mathrm{id},++}$ |
| star $\tilde Q^{*}=\overline{Q_t}-\overline{\vec Q}$ | $0$ | $e_t$ | $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},--}$ |

The quaternion conjugation changes the sign of the vector part and fixes the central $i$, so it sends $i\vec e_z$ to $-i\vec e_z$ and exchanges the two idempotents. The bar conjugates the complex coefficient $i$ and fixes $\vec e_z$, so it also exchanges them. The star is the composite $\bar{\cdot}\circ{}^{\natural}$, so it fixes each: $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}^{*}=\tilde\Pi_{\mathrm{id},--}$. The excluded scalar solutions $0$ and $e_t$ are fixed by all three. The fixed idempotents of the star are the Hermitian idempotents of §*The Families of Idempotents*; the quaternion conjugation and the bar exchange the members of the standard pair without preserving the individual idempotent.

## The Idempotents in the Six Subspaces

The same computation can be read at the other two central values, and the result is a companion table.

**The roots of $0$** are $0$ and the **nilpotent cone**, by *Square Roots of Minus One, Zero and Plus One in the Biquaternion Algebra*; the nonzero ones are the pure solutions of $(\vec P,\vec P) = 0$, so they lie in the vector subspace and nowhere else. Each of the remarkable subspaces contains $0$, and only the vector subspace contains any other root of $0$.

**The roots of $+1$** are the images $\tilde{Ζ} i$ of the roots of $-1$, the map $\tilde{Ζ} \mapsto \tilde{Ζ} i$ being a bijection. Multiplication by $i$ carries the remarkable subspaces to the remarkable subspaces — it fixes the centre and the vector subspace and interchanges $\mathbb{B}_{H}$ with $\mathbb{B}_{iH}$, and $\mathbb{B}_{\Psi}$ with $\mathbb{B}_{\Phi}$ — so the table for $+1$ is the table for $-1$ transported by that interchange:

| subspace | the roots of $+1$ in it |
|---|---|
| $\mathbb{B}_{C}$ | $\pm 1$ |
| $\mathbb{B}_{V}$ | the images of the pure roots |
| $\mathbb{B}_{H}$ | $\pm 1$ |
| $\mathbb{B}_{iH}$ | the imaginary unit quaternions $i\vec p$ with $(\vec p,\vec p) = 1$ |
| $\mathbb{B}_{\Psi}$ | $\pm 1$ and the imaginary unit quaternions |
| $\mathbb{B}_{\Phi}$ | none |

So of the four four-dimensional subspaces, $\mathbb{B}_{\Phi}$ is the one that carries roots of $-1$ and no root of $+1$, $\mathbb{B}_{\Psi}$ is the one that carries roots of $+1$ and no root of $-1$, and $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$ are exchanged by the multiplication by $i$ that trades the two values. The centre carries the trivial roots of both.

**The idempotents of the algebra.** Every idempotent of $\mathbb{B}$ is of the form

$$
\tilde Q_{\mathrm{id}} = \tfrac{1}{2}\left(e_t + \tilde{Ζ} i\right) , \qquad \tilde{Ζ}^2 = -1 ,
$$

with $\tilde{Ζ}$ a root of minus one; there are no others. The scalars $0$ and $e_t$ also satisfy $p^2=p$ but are excluded, being nilpotent and unipotent. Writing the idempotent as $\tilde Q_{\mathrm{id}} = Q_te_t + \vec q$, with $Q_t$ the scalar part and $\vec q$ the vector part, and using $\vec q^2 = -(\vec q,\vec q)e_t$, the equation $\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}$ is the pair

$$
Q_t^2 - (\vec q,\vec q) = Q_t , \qquad 2Q_t\vec q = \vec q .
$$

**Theorem (the idempotents of the remarkable subspaces).** The subspaces $\mathbb{B}_{C}$, $\mathbb{B}_{H}$, $\mathbb{B}_{V}$, $\mathbb{B}_{iH}$ and $\mathbb{B}_{\Phi}$ contain no idempotent; the idempotents of $\mathbb{B}_{\Psi}$ are the family of elements $\tfrac{1}{2}(e_t + i\vec q_a)$ with $\vec q_a$ a real vector of $(\vec q_a,\vec q_a) = 1$.

**Proof.** Read the two equations of the display above on each subspace, whose elements are enumerated in the sections. The second equation is the one that does the work: it forces $\vec q = 0$ unless the scalar part is exactly $\tfrac{1}{2}$, and the scalar part is real only on the centre and in the Hermitian subspace. *Centre:* $\vec q = 0$ and $Q_t^2 = Q_t$, so $Q_t \in \{0,1\}$; these two scalar solutions are excluded. *Vector:* $Q_t = 0$, and $2Q_t\vec q = \vec q$ gives $\vec q = 0$ directly. *Quaternion:* $Q_t = h_0$ real and $\vec q$ a real vector; $2h_0\vec q = \vec q$ gives $\vec q = 0$ or $h_0 = \tfrac{1}{2}$, and $h_0 = \tfrac{1}{2}$ in the first equation gives $(\vec q,\vec q) = -\tfrac{1}{4}$, impossible for a real vector, so $\vec q = 0$ and $h_0 \in \{0,1\}$, again excluded scalar solutions. *Anti-quaternion:* $Q_t$ is purely imaginary and $\vec q$ is real; $2Q_t\vec q = \vec q$ forces $\vec q = 0$ since $2Q_t \neq 1$, and the first equation then gives $Q_t^2 = Q_t$ with $Q_t$ purely imaginary, so $Q_t = 0$. *Hermitian:* $Q_t = a_0$ real and $\vec q = i\vec p$ with $\vec p$ real, so $(\vec q,\vec q) = -(\vec p,\vec p)$; the second equation gives $\vec p = 0$ or $a_0 = \tfrac{1}{2}$, and with $\vec p = 0$ the first gives $a_0 \in \{0,1\}$ while with $a_0 = \tfrac{1}{2}$ it gives $(\vec p,\vec p) = \tfrac{1}{4}$; the $a_0\in\{0,1\}$ endpoint is excluded. *Anti-Hermitian:* $Q_t$ is purely imaginary and $\vec q$ is real; the second equation forces $\vec q = 0$, and the first gives $Q_t = 0$.

**Corollary.** The idempotents present in the remarkable subspaces are exactly the **Hermitian idempotents** $\tfrac{1}{2}(e_t + i\vec q_a)$, and they all lie in the Hermitian subspace. Each is a zero divisor, since $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}^{\natural}=\tfrac{1}{4}(1-(\vec q_a,\vec q_a))e_t=0$; so is its complement, and the two are orthogonal and sum to $e_t$. Every idempotent of the algebra not of this form — every idempotent built on a non-Hermitian root of minus one — lies in none of the remarkable subspaces, its vector part mixing a real and an imaginary direction. So the remarkable subspaces see exactly one nontrivial family of idempotents, in exactly one subspace.

## Summary

| Item | Result |
|---|---|
| Roots of $+1$ | $\pm e_t$; $\pm i\vec u$ over real $\vec u$ with $\vec u^2=-e_t$; $\vec\zeta+i\vec\zeta'$ with $\vec\zeta\neq0$ and the two real conditions |
| Roots of $-1$ | $\pm i$; $\pm\vec u$ over real $\vec u$ with $\vec u^2=-e_t$; $-\vec\zeta'+i\vec\zeta$ |
| Root set | not closed under multiplication: $(i\vec e_x)(i\vec e_y)=-\vec e_z$ is invertible but not a root of $+1$, hence not a group |
| Idempotents | $\tfrac12(e_t\pm i\vec u)$; $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$ with the same conditions |
| Excluded scalar solutions | $0,e_t$ (satisfy $p^2=p$; nilpotent and unipotent, not idempotents) |
| Hermitian idempotents | $\tfrac12(e_t\pm i\vec u)$, the star fixing them; a two-parameter family |
| Non-Hermitian idempotents | $\tfrac12(e_t+\vec\zeta+i\vec\zeta')$, a four-parameter family |
| Halving map | bijection from the non-trivial roots of $+1$ to the idempotents, $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$, inverse $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$ |
| Standard pair | $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$, orthogonal, complete and primitive |
| Zero divisors | every non-trivial idempotent; every non-pure zero divisor is $2Q_t\tilde Q_{\mathrm{id}}$; the pure ones form a separate family |
| Involutions | the quaternion conjugation and the bar exchange the standard pair; the star fixes both |

The roots of $+1$ in $\mathbb{B}$ are, by the vector–scalar split and the product formula $\tilde{Ζ}^2=(Ζ_t^2-(\vec{Ζ},\vec{Ζ}))e_t+2Ζ_t\vec{Ζ}$:

1. **Trivial roots:** $\tilde{Ζ}=\pm e_t$.
2. **Purely imaginary roots:** $\tilde{Ζ}=\pm i\vec u$, where $\vec u$ is real with $\vec u^2=-e_t$, a two-real-parameter family.
3. **Non-Hermitian roots:** $\tilde{Ζ}=\vec\zeta+i\vec\zeta'$ with $\vec\zeta\neq0$ and the two real conditions $\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=-1$ and $\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0$, a four-real-parameter family.

All roots except the trivial ones are pure. Every root of $+1$ is invertible, with $\tilde{Ζ}^{-1}=\tilde{Ζ}$. The roots of $-1$ are read off the roots of $+1$ by the central imaginary, $\tilde{Ζ}\mapsto i\tilde{Ζ}$, a bijection that turns the three families into the two central scalars $\pm i$, the family of pure real roots $\pm\vec u$, and the family $-\vec\zeta'+i\vec\zeta$; the mechanism needs a central scalar of square $-1$ and is not universal.

The idempotents are the elements $\tilde Q_{\mathrm{id}}=\tfrac12(e_t\pm\tilde{Ζ})$ with $\tilde{Ζ}$ a non-trivial root of $+1$; the scalars $0$ and $e_t$ are excluded. Each non-trivial root carries the two idempotents $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ and $\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})=e_t-\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})$, a complete orthogonal pair: their sum is $e_t$, their product is $0$, their difference is the root, and multiplication by the root acts by $+1$ on $\tilde\Pi_{\mathrm{id},++}$ and $-1$ on $\tilde\Pi_{\mathrm{id},--}$, so that the pair splits the algebra into the $+1$ and $-1$ spaces of that multiplication. The **halving map** $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ is a bijection from the non-trivial roots of $+1$ onto the idempotents, with inverse $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$, and the class $\{\tilde{Ζ},-\tilde{Ζ}\}$ gives the complementary pair $\{\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}\}$. The two non-trivial families of roots give the Hermitian idempotents in $\mathbb{B}_{\Psi}$ (a two-real-parameter family) and the non-Hermitian idempotents, lying in none of the four four-dimensional subspaces (a four-real-parameter family); the two trivial roots give the excluded scalars $0$ and $e_t$. The standard pair $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z)$ and $\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z)$ is orthogonal, sums to $e_t$, is primitive. An idempotent and its complement split the algebra, $\mathbb{B}=\tilde Q_{\mathrm{id}}\mathbb{B}\oplus(e_t-\tilde Q_{\mathrm{id}})\mathbb{B}$, the algebraic form of a projector and its complementary projector. Every idempotent is a zero divisor, and every non-pure zero divisor is the complex multiple $2Q_t\tilde Q_{\mathrm{id}}$ of an idempotent, developed in *Introduction to the Four Strata of Regularity and Radiality*, §*The Non-Regular Case: the Origin Together with the Zero Divisors*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The biquaternion algebra |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | The quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | The central scalar imaginary, $i^{2}=-1$ |
| $\tilde{Ζ}$ | A root of $+1$, $\tilde{Ζ}^{2}=e_t$ |
| $\tilde{Ζ}=Ζ_te_t+\vec{Ζ}$, $\vec{Ζ}=\vec\zeta+i\vec\zeta'$ | The scalar and vector parts of a root; $\vec\zeta,\vec\zeta'$ real pure |
| $(\vec Q_1,\vec Q_2)=\sum_kQ_{1k}Q_{2k}$ | The complex dot product of two vector parts |
| $\tilde Q_{\mathrm{id}}$ | An idempotent, $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$ |
| Hermitian idempotent | An idempotent fixed by the star, $\tilde Q_{\mathrm{id}}^{*}=\tilde Q_{\mathrm{id}}$ |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ | The standard idempotents, the pair of the root $i\vec e_z$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ}),\quad \tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=\tfrac12(e_t-\tilde{Ζ})$ | The two idempotents carried by the root $\tilde{Ζ}$ |
| $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})+\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=e_t$, $\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})=0$ | Completeness and orthogonality of the pair |
| $\tilde{Ζ}=\tilde\Pi_{\mathrm{id},++}(\tilde{Ζ})-\tilde\Pi_{\mathrm{id},--}(\tilde{Ζ})$ | The root as the difference of its pair |
| $H(\tilde{Ζ})=\tfrac12(e_t+\tilde{Ζ})$ | The halving map from the roots of $+1$ to the idempotents |
| $H^{-1}(\tilde Q_{\mathrm{id}})=2\tilde Q_{\mathrm{id}}-e_t$ | The inverse halving map |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | The quaternion conjugation |
| $\bar{\tilde Q}=\bar Q_t+\bar{\vec Q}$ | The coefficient conjugation, the bar |
| $\tilde Q^{*}=\overline{Q_t}-\overline{\vec Q}$ | The star involution, the composite of the bar and the quaternion conjugation |

| $\mathbb{B}_{\Psi}$ | The Hermitian subspace, containing the Hermitian idempotents |
| $\tilde Q$ | The generic element of a statement that holds for every element |

## Further Reading

- [Square Roots of an Element](the-square-roots-of-a-general-element-in-the-biquaternion-algebra.html), for the roots of the general quadratic $\tilde{Ζ}^2=\tilde Q$, of which the roots of $+1$ here are one case.
- [Nilpotents](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the roots of $0$ and the nilpotents, the second central value.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two families of the zero-divisor set, of which the non-pure family consists of the complex multiples of the non-trivial idempotents.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the membership, the status table and the spectral split of the two classes.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce decomposition the standard idempotents drive.
- [Square Roots of One and the Idempotents of the Split-Complex Algebra](square-roots-of-one-and-the-idempotents-of-the-split-complex-algebra.html), the real commutative case, where the roots of $+1$ are four points, the equation $p^2=p$ has four solutions and two potency idempotents after excluding $0$ and $1$, and there is no root of $-1$.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), the complex commutative case, where the roots of $+1$ are four points, the equation $p^2=p$ has four solutions and two potency idempotents after excluding $0$ and $1$, and the roots of $-1$ are four.
- S. J. Sangwine, "Biquaternion (complexified quaternion) roots of $-1$", *Advances in Applied Clifford Algebras* **16** (2006) 63–68.
- S. J. Sangwine and D. Alfsmann, "Determination of the biquaternion divisors of zero, including the idempotents and nilpotents", *Advances in Applied Clifford Algebras* **20** (2010) 401–416.
- William Kingdon Clifford, "Preliminary Sketch of Biquaternions" (1873), for the first systematic treatment of biquaternions.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for idempotents and minimal left ideals in Clifford algebras.
- J. P. Ward, *Quaternions and Cayley Numbers* (Kluwer, 1997), for the idempotents of the biquaternion algebra.
