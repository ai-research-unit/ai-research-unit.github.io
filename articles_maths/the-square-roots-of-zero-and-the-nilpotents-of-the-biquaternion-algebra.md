# __The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra__

## Introduction

Of the four general products of *The Four General Products and Their Relations over the Biquaternion Algebra*, exactly one makes the underlying complex space of $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ an associative unital $\mathbb{C}$-algebra; the algebra is *Introduction to the Algebra of Biquaternions*, and its multiplication is the general plain bilinear product of two biquaternions, $\tilde Q_1\tilde Q_2$, the product being the one of the algebra. That product is the one read throughout this article.

The article treats two subjects, and in this order. The first is the square roots of the central value $0$, the elements $\tilde{Ζ}\in\mathbb{B}$ with

$$
\tilde{Ζ}^2=0 .
$$

The second is the nilpotents of the algebra, the nonzero elements whose square vanishes. The two subjects are one: the roots of $0$ are the element $0$ together with the square-zero elements, and the nonzero square-zero elements are exactly the nilpotents. The roots of $+1$ are the companion article *The Square Roots of One and the Idempotents of the Biquaternion Algebra*; the roots of the general quadratic $\tilde{Ζ}^2=\tilde Q$ are *The Square Roots of a General Element in the Biquaternion Algebra*.

**The results.** The roots of $0$ are the origin together with the nilpotent cone, the pure biquaternions whose complex vector part is isotropic, a four-real-parameter family. The nilpotents are exactly the nonzero pure elements with $Q_{1t}=0$ and $Q_{1x}^2+Q_{1y}^2+Q_{1z}^2=0$; they form the nilpotent cone of complex dimension two and real dimension four inside the vector subspace, and lie in no other remarkable subspace. Every nilpotent has index two, so $\tilde Q_1^3=0$ exactly when $\tilde Q_1^2=0$. Each nonzero nilpotent annihilates itself and is a two-sided zero divisor, the pure family of the zero-divisor set; and under the $2\times2$ matrix model the nilpotents are the nonzero trace-free singular matrices.

The article is algebraic. The zero-divisor set and the criterion on the central square are *N-Degenerate Elements in the Biquaternion Algebra*; the roots of $+1$ are *The Square Roots of One and the Idempotents of the Biquaternion Algebra*; the minimal ideals the nilpotents generate are *The Polarized Module of the Biquaternion Algebra*; and the same class read against the four general products is *Zero Divisors in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*.

$$
(\vec Q_1,\vec Q_2)=\sum_kQ_{1k}Q_{2k},
$$

and the square of a pure element is $\vec Q^2=-(\vec Q,\vec Q)e_t$. The **central square** is

$$
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=C(\tilde Q)e_t,\qquad C(\tilde Q)=\sum_{\mu\in\{t,x,y,z\}}Q_\mu^2.
$$

The remarkable subspaces $\mathbb{B}_{C}$, $\mathbb{B}_{V}$, $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. A root of a central value is written $\tilde{Ζ}$ (§*The Root Convention* of *Special Element and Peirce Conventions*), a nilpotent $\tilde\Pi_{\mathrm{nil}}$ (§*The Nilpotent Convention*), and a generic element $\tilde Q$.

The equations name a product, so the roots and the nilpotents are relative to it. The general definition of the power, the square, the root of a central value and the nilpotent, with the index of nilpotency and the square-zero element, is *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, §*Powers, the Square and the Roots*. Throughout this article the square is the one of the general plain bilinear product, the multiplication of the algebra; the other three general products carry roots of $0$ and square-zero sets of their own, and they are *Square Roots of Zero and the Nilpotents of the General Plain Sesqualgebra*, *Square Roots of Zero and the Nilpotents of the General Quaternionic Algebra* and *Square Roots of Zero and the Nilpotents of the General Quaternionic Sesqualgebra*.

## The Roots of Zero

**The roots of $0$ are exactly the origin and the nilpotent cone, the pure biquaternions with $(\vec{Ζ},\vec{Ζ})=0$, a four-real-parameter family; the nonzero roots are the nilpotents.**

A **root of $0$** is an element $\tilde{Ζ}\in\mathbb{B}$ with $\tilde{Ζ}^2=0$, the square being the one of the general plain bilinear product.

### The Reduction

Write the root in scalar and vector parts,

$$
\tilde{Ζ}=Ζ_te_t+\vec{Ζ},\qquad \vec{Ζ}=Ζ_x\vec e_x+Ζ_y\vec e_y+Ζ_z\vec e_z,\qquad Ζ_k\in\mathbb{C}.
$$

The square of a biquaternion is given by the product formula,

$$
\tilde{Ζ}^2=\bigl(Ζ_t^2-(\vec{Ζ},\vec{Ζ})\bigr)e_t+2Ζ_t\vec{Ζ},\qquad (\vec{Ζ},\vec{Ζ})=Ζ_x^2+Ζ_y^2+Ζ_z^2,
$$

so equating $\tilde{Ζ}^2$ to $0$ splits the equation into a vector part and a scalar part,

$$
2Ζ_t\vec{Ζ}=0,
$$

$$
Ζ_t^2-(\vec{Ζ},\vec{Ζ})=0 .
$$

Since $\mathbb{C}$ is a field, the vector equation holds exactly when $Ζ_t=0$ or $\vec{Ζ}=0$. The roots of $0$ therefore split into two disjoint cases: the root is a complex scalar, $\vec{Ζ}=0$, or the root is pure, $Ζ_t=0$.

### The Zero Element

In the scalar case $\tilde{Ζ}=Ζ_te_t$ and the scalar equation reads $Ζ_t^2=0$; since $\mathbb{C}$ is a field, $Ζ_t=0$. The root in this case is the single element

$$
\tilde{Ζ}=0,
$$

the origin.

### The Null Cone

In the pure case $\tilde{Ζ}=\vec{Ζ}$ and the scalar equation reads

$$
(\vec{Ζ},\vec{Ζ})=Ζ_x^2+Ζ_y^2+Ζ_z^2=0 .
$$

Write the complex coefficients as $Ζ_k=\zeta_k+i\zeta'_k$ with real $\zeta_k,\zeta'_k$, so that

$$
\vec{Ζ}=\vec\zeta+i\vec\zeta',\qquad \vec\zeta=\zeta_x\vec e_x+\zeta_y\vec e_y+\zeta_z\vec e_z,\qquad \vec\zeta'=\zeta'_x\vec e_x+\zeta'_y\vec e_y+\zeta'_z\vec e_z .
$$

Then

$$
(\vec{Ζ},\vec{Ζ})=\sum_k(\zeta_k+i\zeta'_k)^2=\bigl(\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2\bigr)+2i\bigl(\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z\bigr),
$$

so the single complex equation $(\vec{Ζ},\vec{Ζ})=0$ is the two real equations

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=0,\qquad \zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0 .
$$

Six real coefficients carry two constraints, so the roots in this case form a **four-real-parameter family**, the **null cone** of the pure subspace; equivalently its two real vector parts $\vec\zeta$ and $\vec\zeta'$ satisfy $\vec\zeta\cdot\vec\zeta'=0$ and $\vec\zeta\cdot\vec\zeta=\vec\zeta'\cdot\vec\zeta'$. Its nonzero elements are the nilpotents of the algebra.

### Statement of the Theorem

**Theorem.** The roots of $0$ in $\mathbb{B}$ are exactly the following.

**The origin.** The element

$$
\tilde{Ζ}=0 .
$$

**The null cone.** The pure biquaternions of vanishing complex square, a four-real-parameter family,

$$
\boxed{\;
\tilde{Ζ}=Ζ_x\vec e_x+Ζ_y\vec e_y+Ζ_z\vec e_z,\qquad Ζ_x^2+Ζ_y^2+Ζ_z^2=0
\;},
$$

that is, writing $Ζ_k=\zeta_k+i\zeta'_k$, the pair of real equations $\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=0$ and $\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0$. Its nonzero elements are the nilpotents of the algebra.

### Verification

For a pure $\tilde{Ζ}$ with $(\vec{Ζ},\vec{Ζ})=0$ the scalar part of $\tilde{Ζ}^2$ is $-(\vec{Ζ},\vec{Ζ})=0$ and the vector part is $2Ζ_t\vec{Ζ}=0$, since $Ζ_t=0$; so such an element is a root of $0$. The scalar case gives only the origin, and the two cases are exhaustive by the reduction, because the vector equation forces $Ζ_t=0$ or $\vec{Ζ}=0$.

A worked instance is

$$
\tilde{Ζ}=\vec e_x+i\vec e_y,\qquad (\vec e_x+i\vec e_y)^2=\vec e_x^2+i^2\vec e_y^2+i(\vec e_x\vec e_y+\vec e_y\vec e_x)=-1+1+0=0 .
$$

### The Roots of Zero and the Nilpotents

The nonzero roots of $0$ are exactly the **nilpotents** of the algebra. This is the criterion of §*The Criterion*: an element has vanishing square exactly when it is pure with isotropic vector part, $Q_{1t}=0$ and $(\vec Q_1,\vec Q_1)=0$, which is the defining equation of the null cone above with the origin removed. The roots of $0$ are therefore the origin together with the nilpotent cone, and the remainder of this article studies that cone.

The nonzero roots of $0$ are **not units**. A root of $0$ other than $0$ is a nilpotent, hence a square-zero element, and a square-zero element is a zero divisor: it annihilates itself, and an invertible element is never a zero divisor. The roots of the three central values and their invertibility are read value by value in *The Square Roots of One and the Idempotents of the Biquaternion Algebra* and *The Square Roots of a General Element in the Biquaternion Algebra*.

## The Nilpotents

**The nilpotents of the plain algebra are exactly the nonzero pure elements with isotropic vector part, $Q_{1t}=0$ and $Q_{1x}^2+Q_{1y}^2+Q_{1z}^2=0$; they form the nilpotent cone of complex dimension two and real dimension four inside the vector subspace; every nilpotent has index two.**

The **nilpotents** of the biquaternion algebra are the nonzero elements whose square vanishes. The class is small and rigid. A nilpotent has vanishing scalar part, so it is a pure biquaternion; its vector part is isotropic for the complex dot product $\vec Q\cdot\vec Q$; and those two conditions together are equivalent to the vanishing of the square. Nothing of the kind happens at index three: an element whose cube vanishes already has vanishing square, so the algebra carries no nilpotent of higher index. Each nonzero nilpotent annihilates itself, $\tilde\Pi_{\mathrm{nil}}\tilde\Pi_{\mathrm{nil}}=0$, and is therefore a zero divisor of a particularly simple kind, its own two-sided annihilating partner. The nilpotents are exactly the pure family of the zero divisors of *N-Degenerate Elements in the Biquaternion Algebra*.

### The Definition

**Definition.** A **nilpotent** of the biquaternion algebra is an element $\tilde\Pi_{\mathrm{nil}}\in\mathbb{B}$ with vanishing square,

$$
\tilde\Pi_{\mathrm{nil}}^2=0 .
$$

The element $0$ is a nilpotent, the trivial one, and the article is concerned with the nonzero ones. A nilpotent is of **index two**: its square vanishes while it does not, and no higher power is needed. The equation names a product, and the notion is relative to it; the general definition, with the index of nilpotency and the square-zero element, is *Definitions for the Study of the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space*, §*Powers, the Square and the Roots*. Throughout this article the product is the general plain bilinear product, the multiplication of the algebra, and where another of the four general products is meant it is named.

The square is the only power that has to be checked. Since $\tilde\Pi_{\mathrm{nil}}^3=\tilde\Pi_{\mathrm{nil}}\tilde\Pi_{\mathrm{nil}}^2=\tilde\Pi_{\mathrm{nil}}^2\tilde\Pi_{\mathrm{nil}}$, a square-zero element has every higher power zero, and §*Index Two* shows conversely that a vanishing cube already forces a vanishing square. Index two is therefore the only index the algebra carries, and the two clauses of the definition are exhaustive: the nilpotents are exactly the nonzero square-zero elements, with no further stratification.

The star and the quaternion conjugation preserve nilpotency, since conjugation is multiplicative and carries a vanishing square to a vanishing square,

$$
(\tilde\Pi_{\mathrm{nil}}^{*})^2=(\tilde\Pi_{\mathrm{nil}}^2)^{*}=0,\qquad (\tilde\Pi_{\mathrm{nil}}^{\natural})^2=(\tilde\Pi_{\mathrm{nil}}^2)^{\natural}=0 .
$$

The nilpotents are thus a conjugation-stable class, and a statement about one nilpotent is a statement about its two conjugates.

### The Criterion

**An element is a nilpotent exactly when it is pure and its vector part is isotropic, $Q_{1t}=0$ and $(\vec Q_1,\vec Q_1)=0$; every nilpotent is then a zero divisor and its powers stop at the second.**

The square of a general element closes in two terms, one central and one along the vector part, because the vector part is a pure quaternion combination and its own square is central:

$$
\tilde Q^2=\bigl[Q_t^2-(\vec Q,\vec Q)\bigr]e_t+2Q_t\vec Q .
$$

**Theorem (the criterion for a nilpotent).** For $\tilde Q_1\in\mathbb{B}$ the following are equivalent: $\tilde Q_1^2=0$; $\tilde Q_1$ is pure, $Q_{1t}=0$, and its vector part is isotropic, $(\vec Q_1,\vec Q_1)=0$; and $Q_{1t}=0$ and $C(\tilde Q_1)=0$.

**Proof.** The displayed formula expands the square. If $Q_{1t}\neq0$ then the vector part $2Q_{1t}\vec Q_1$ vanishes only for $\vec Q_1=0$, and then the scalar part is $Q_{1t}^2\neq0$; so a nilpotent is pure. For a pure $\tilde Q_1$ the formula reads $\tilde Q_1^2=-(\vec Q_1,\vec Q_1)e_t$, a central element, which vanishes exactly when $(\vec Q_1,\vec Q_1)=0$. Finally, for pure $\tilde Q_1$ the central square is $C(\tilde Q_1)=Q_{1t}^2+(\vec Q_1,\vec Q_1)=(\vec Q_1,\vec Q_1)$, so the two conditions agree.

**Corollary.** Every nilpotent is pure, and every nonzero nilpotent is a zero divisor. Its only nonzero power relation is $\tilde\Pi_{\mathrm{nil}}^2=0$, the central zero, so its powers stop at the second.

The criterion separates the class sharply: the nilpotents are the elements of the vector subspace, the kernel of the scalar part, whose vector part is isotropic for the complex dot product $\vec Q\cdot\vec Q$. An element with a nonzero scalar part is never nilpotent.

### The Nilpotent Cone

**The nilpotents form the cone $\{Q_{1x}^2+Q_{1y}^2+Q_{1z}^2=0\}$ in the vector subspace, of complex dimension two and real dimension four; its nonzero elements are $r(\vec u_p+i\vec u_{p'})$ with $r>0$, $\vec u_p\cdot\vec u_{p'}=0$ and $\vec u_p\cdot\vec u_p=\vec u_{p'}\cdot\vec u_{p'}=1$.**

The set of nilpotents is the vanishing set of the two conditions of the criterion, and it is a cone. The vector part of a nilpotent is a complex vector $\vec Q_1=(Q_{1x},Q_{1y},Q_{1z})$, and its coefficients split into a real and an imaginary part, $Q_{1k}=p_k+ip'_k$ with real $p_k,p'_k$, so that the vector part splits into two real vector parts carrying the central imaginary on the second,

$$
\vec Q_1=\vec p+i\vec p',\qquad \vec p=\sum_kp_k\vec e_k,\qquad \vec p'=\sum_kp'_k\vec e_k .
$$

The single complex equation $(\vec Q_1,\vec Q_1)=Q_{1x}^2+Q_{1y}^2+Q_{1z}^2=0$ is then the two real equations

$$
\vec p\cdot\vec p=\vec p'\cdot\vec p',\qquad \vec p\cdot\vec p'=0,
$$

that is $\sum_kp_k^2=\sum_k(p'_k)^2$ and $\sum_kp_kp'_k=0$: the two real parts of a nilpotent are orthogonal and have equal sum of squares.

**Proposition (the cone).** The nilpotents form the **nilpotent cone**

$$
\boxed{\;
\{\tilde\Pi_{\mathrm{nil}}=Q_{1x}\vec e_x+Q_{1y}\vec e_y+Q_{1z}\vec e_z : Q_{1x}^2+Q_{1y}^2+Q_{1z}^2=0\}
\;},
$$

a complex cone of complex dimension two and real dimension four, a four-real-parameter family. Its nonzero elements are written

$$
\tilde\Pi_{\mathrm{nil}}=\vec p+i\vec p',\qquad \vec p\cdot\vec p=\vec p'\cdot\vec p',\qquad \vec p\cdot\vec p'=0,
$$

and equivalently, with $r>0$ and $\vec u_p,\vec u_{p'}$ the two orthogonal real unit directions, so that $r^2=\vec p\cdot\vec p=\vec p'\cdot\vec p'$,

$$
\boxed{\;
\tilde\Pi_{\mathrm{nil}}=r(\vec u_p+i\vec u_{p'}),\qquad r>0,\qquad \vec u_p\cdot\vec u_p=\vec u_{p'}\cdot\vec u_{p'}=1,\qquad \vec u_p\cdot\vec u_{p'}=0
\;}.
$$

**Proof.** The first is the criterion. The complex equation cuts a complex-quadric cone in $\mathbb{C}^3$, of complex dimension two; as a real cone it is the two real equations displayed, whose independence away from the origin gives real dimension four. For the parametrisation, the two real equations say that the real part $\vec p$ and the imaginary part $\vec p'$ are orthogonal and have equal sum of squares, which is the stated form; conversely such a pair satisfies both.

The cone is stable under complex scaling, $\tilde\Pi_{\mathrm{nil}}\mapsto\lambda\tilde\Pi_{\mathrm{nil}}$ for $\lambda\in\mathbb{C}$, because the isotropy condition is homogeneous of degree two; it is stable under the star, which conjugates the two real parts; and the quaternion conjugation sends $\tilde\Pi_{\mathrm{nil}}$ to $-\tilde\Pi_{\mathrm{nil}}$. The parameter $r$ is fixed by $r^2=\vec p\cdot\vec p=\vec p'\cdot\vec p'$, and the pair $(\vec u_p,\vec u_{p'})$ is determined up to the simultaneous sign change $(\vec u_p,\vec u_{p'})\mapsto(-\vec u_p,-\vec u_{p'})$.

### Index Two

**Every nilpotent has index two: $\tilde Q_1^3=0$ exactly when $\tilde Q_1^2=0$, and the algebra carries no nilpotent of index three or more.**

**Theorem (no higher index).** For the biquaternion algebra, $\tilde Q_1^3=0$ exactly when $\tilde Q_1^2=0$. Every nilpotent is of index two, and the algebra carries none of index three or more.

**Proof.** The cube follows from the displayed square,

$$
\tilde Q_1^3=\tilde Q_1\,\tilde Q_1^2=Q_{1t}\bigl[Q_{1t}^2-3(\vec Q_1,\vec Q_1)\bigr]e_t+\bigl[3Q_{1t}^2-(\vec Q_1,\vec Q_1)\bigr]\vec Q_1 .
$$

If $\vec Q_1=0$ then $\tilde Q_1=Q_{1t}e_t$ and $\tilde Q_1^3=Q_{1t}^3e_t$, which vanishes only for $Q_{1t}=0$, that is for $\tilde Q_1=0$, and then $\tilde Q_1^2=0$ as well. If $\vec Q_1\neq0$ then the vanishing of the vector part of $\tilde Q_1^3$ forces $(\vec Q_1,\vec Q_1)=3Q_{1t}^2$, and the scalar part is then $Q_{1t}[Q_{1t}^2-3\cdot3Q_{1t}^2]=-8Q_{1t}^3$, which vanishes only for $Q_{1t}=0$, whereupon $(\vec Q_1,\vec Q_1)=0$. In both cases $\tilde Q_1^3=0$ gives $Q_{1t}=0$ and $(\vec Q_1,\vec Q_1)=0$, which is $\tilde Q_1^2=0$. The converse is immediate.

The theorem is the reason the word "nilpotent" needs no index qualifier here. It also fixes the shape of the powers of an element: a nilpotent has the two-term power string $\tilde\Pi_{\mathrm{nil}},\tilde\Pi_{\mathrm{nil}}^2=0$ and no longer one, whereas a non-pure zero divisor has the infinite string $\tilde Q^k=2^{k-1}Q_t^{k-1}\tilde Q$ of *N-Regularity and N-Degeneracy in the Biquaternion Algebra*, §*The Zero Divisors*.

### The Nilpotents and the Zero Divisors

**Every nonzero nilpotent is a two-sided zero divisor that annihilates itself: the pair $(\tilde\Pi_{\mathrm{nil}},\tilde\Pi_{\mathrm{nil}})$ is a pair of nonzero elements with vanishing product, and the nilpotents are the pure family of the zero-divisor set.**

A nonzero nilpotent is a zero divisor, and in the strongest possible way: it annihilates itself.

**Proposition.** A nonzero nilpotent $\tilde\Pi_{\mathrm{nil}}$ satisfies $\tilde\Pi_{\mathrm{nil}}\tilde\Pi_{\mathrm{nil}}=0$ on both sides, so it lies in its own left annihilator and in its own right annihilator; the pair $(\tilde\Pi_{\mathrm{nil}},\tilde\Pi_{\mathrm{nil}})$ is a pair of nonzero elements with vanishing product, and $\tilde\Pi_{\mathrm{nil}}$ is a two-sided zero divisor.

**Proof.** The relation $\tilde\Pi_{\mathrm{nil}}^2=0$ is the product of $\tilde\Pi_{\mathrm{nil}}$ with itself, on either side, which is exactly the statement.

This is the property that singles the nilpotents out among the zero divisors. A non-pure zero divisor $\tilde Q$ with $Q_t\neq0$ has $\tilde Q^2=2Q_t\tilde Q\neq0$, so it never annihilates itself; its annihilator is a plane transverse to it. A nilpotent, by contrast, is its own annihilating partner: the left annihilator of $\tilde\Pi_{\mathrm{nil}}$ contains $\tilde\Pi_{\mathrm{nil}}$ itself, whereas for a non-pure zero divisor the annihilator is a plane transverse to it.

**The norm and the spectrum.** A non-zero nilpotent has $Q_t=0$ and $B^2=0$, so its norm is $N(\tilde\Pi_{\mathrm{nil}})=0$. It is therefore norm-degenerate, non-invertible and a point of the null cone. Its spectrum is $\{0\}$, with minimal polynomial $X^2$; it is spectrally degenerate. The non-pure zero divisors, by contrast, have $B^2\neq0$ and are spectrally regular. The two classes are the two strata of the punctured cone, and their status table is *Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra*.

The nilpotents are one of the two families of the zero-divisor set, and the family split is the vanishing of the scalar part: *N-Regularity and N-Degeneracy in the Biquaternion Algebra*, §*The Zero Divisors* calls the elements with $Q_t=0$ the **pure** family and those with $Q_t\neq0$ the **non-pure** family, and the pure family is exactly the nonzero nilpotents. The zero-divisor set of the algebra is the union of the two, a complex cone of complex dimension three and real dimension six, of which the nilpotent cone is the two-dimensional complex part carried by the vector subspace and the non-pure family is the rest.

### The Conjugations

**The conjugations act on the nilpotent cone as real-linear bijections of the cone onto itself: the quaternion, the star and the Hermitian conjugation each send a nilpotent to a nilpotent, and the star fixes no nonzero nilpotent, so it pairs the nilpotents two by two.**

The conjugations act on the nilpotent cone in a simple way, and the action is worth recording because the two families of the zero divisors are separated by it.

| conjugation | effect on a nilpotent $\tilde\Pi_{\mathrm{nil}}=r(\vec u_p+i\vec u_{p'})$ |
|---|---|
| quaternion, ${}^{\natural}$ | $-\tilde\Pi_{\mathrm{nil}}=-r(\vec u_p+i\vec u_{p'})$, a nilpotent |
| star, ${}^{*}$ | $\overline{\tilde\Pi_{\mathrm{nil}}}=r(\vec u_p-i\vec u_{p'})$, a nilpotent |
| Hermitian, ${}^{\natural}\circ{}^{*}={}^{*}\circ{}^{\natural}$ | $-\overline{\tilde\Pi_{\mathrm{nil}}}=-r(\vec u_p-i\vec u_{p'})$, a nilpotent |
| reversal | the reversed element and the three above according to the layer |

The star fixes no nonzero nilpotent: a star-fixed element has real coefficients, and a pure real vector $\vec p$ with $\vec p\cdot\vec p=p_1^2+p_2^2+p_3^2=0$ vanishes, since the three squares are non-negative. So the star pairs the nilpotents two by two. The class is a cone, and each conjugation is a real-linear bijection of the cone onto itself.

The real and imaginary parts make the same point. Writing $\tilde\Pi_{\mathrm{nil}}=\vec p+i\vec p'$ with $\vec p,\vec p'$ real pure vectors, the nilpotency is the pair of real equations of §*The Nilpotent Cone*: the two real parts of a nilpotent are orthogonal and have equal sum of squares. This is a real condition, and the class is real-algebraically defined even though the algebra is complex.

### The 2×2 Matrix Model

**Under the isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$ the nilpotents are exactly the nonzero matrices that are trace-free and singular, equivalently the nonzero rank-one matrices conjugate to the strictly triangular matrix $\begin{pmatrix}0&1\\0&0\end{pmatrix}$.**

In the model $\mathbb{B}\cong M_2(\mathbb{C})$ of *$M_2(\mathbb{C})$ Pauli Representation*, the criterion becomes the linear algebra of a trace-free singular matrix.

**Theorem.** Under the isomorphism $\mathsf M_2$ with $\mathsf M_2(\tilde Q_1)=Q_{1t}\mathrm I_2-iQ_{1x}\sigma_1-iQ_{1y}\sigma_2-iQ_{1z}\sigma_3$, the following coincide: $\tilde Q_1$ is a nilpotent; $\mathsf M_2(\tilde Q_1)$ is a nonzero nilpotent matrix; and $\mathsf M_2(\tilde Q_1)$ is trace-free, $\operatorname{tr}\mathsf M_2(\tilde Q_1)=2Q_{1t}=0$, and singular, $\det\mathsf M_2(\tilde Q_1)=C(\tilde Q_1)=0$.

**Proof.** The trace is $2Q_{1t}$ and the determinant of the $2\times2$ image is $C(\tilde Q_1)$; the criterion is $Q_{1t}=0$ and $C(\tilde Q_1)=0$, which is the stated pair. A nonzero two-by-two complex matrix that is singular and trace-free is nilpotent, and conversely a nilpotent matrix is singular and trace-free.

### The Nilpotents and the Remarkable Subspaces

**The nilpotent cone lies in the vector subspace and in no other remarkable subspace: the centre, the quaternion subspace, the anti-quaternion subspace, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ contain no nilpotent.**

Since a nilpotent is pure, its scalar part vanishes, and the vanishing of the scalar part is the defining condition of the vector subspace $\mathbb{B}_{V}$, the kernel of the scalar part (*The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*). The nilpotents therefore lie in $\mathbb{B}_{V}$ and nowhere else.

| remarkable subspace | nilpotents |
|---|---|
| $\mathbb{B}_{C}$, the centre | none |
| $\mathbb{B}_{H}$, the quaternion subspace | none |
| $\mathbb{B}_{iH}$, the anti-quaternion subspace | none |
| $\mathbb{B}_{V}$, the vector subspace | the nilpotent cone, of real dimension four |
| $\mathbb{B}_{\Psi}$, the Hermitian subspace | none |
| $\mathbb{B}_{\Phi}$, the anti-Hermitian subspace | none |

The entries are forced: the centre, the quaternion subspace and the anti-quaternion subspace consist of invertibles and $0$ and carry no zero divisor; in the two Hermitian subspaces the square of an element is $2a_0\tilde Q$ and the Hermitian part of a nilpotent is $0$, so a Hermitian nilpotent vanishes. The vector subspace is thus the only remarkable subspace with a nonzero nilpotent, and every nonzero nilpotent lies in it. The vector subspace is not a subalgebra, but it is exactly the union of the scalar multiples of the nilpotents together with the origin, as the criterion shows.

## Summary

The general plain bilinear product of *The Four General Products and Their Relations over the Biquaternion Algebra* is the multiplication of the algebra $\mathbb{B}$ of *Introduction to the Algebra of Biquaternions*. The square roots of $0$ in that product are the origin together with the nilpotent cone, the pure biquaternions $\tilde{Ζ}=Ζ_x\vec e_x+Ζ_y\vec e_y+Ζ_z\vec e_z$ with $Ζ_x^2+Ζ_y^2+Ζ_z^2=0$, a four-real-parameter family; writing $Ζ_k=\zeta_k+i\zeta'_k$, the two real equations are $\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=0$ and $\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0$, and a worked instance is $\vec e_x+i\vec e_y$.

The nonzero roots of $0$ are exactly the nilpotents of the algebra, the nonzero elements of vanishing square. The criterion is $Q_{1t}=0$ and $(\vec Q_1,\vec Q_1)=0$, so every nilpotent is pure and its vector part is isotropic for the complex dot product $\vec Q\cdot\vec Q$; the class is the nilpotent cone, a complex cone of complex dimension two and real dimension four, parametrised as $r(\vec u_p+i\vec u_{p'})$ over pairs of real vectors with $\vec u_p\cdot\vec u_{p'}=0$ and $\vec u_p\cdot\vec u_p=\vec u_{p'}\cdot\vec u_{p'}=1$. The algebra has no nilpotent of index three: $\tilde Q_1^3=0$ exactly when $\tilde Q_1^2=0$, so index two is the only index, and the powers of a nilpotent stop at the second.

Every nonzero nilpotent annihilates itself, so it is a two-sided zero divisor; the nilpotents are the pure family of the zero-divisor set, the non-pure family being its complement. The star preserves the nilpotent set and fixes none of it, the quaternion conjugation sends $\tilde\Pi_{\mathrm{nil}}$ to $-\tilde\Pi_{\mathrm{nil}}$, and in the model $M_2(\mathbb{C})$ the nilpotents are the nonzero trace-free singular matrices, the conjugates of the strictly triangular matrix, with the two standard nilpotents as a pair. Of the remarkable subspaces only the vector subspace contains one, and it contains all of them.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_x\vec e_y=\vec e_z$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\tilde{Ζ}$ | A root of $0$, $\tilde{Ζ}^2=0$ |
| $\tilde{Ζ}=Ζ_te_t+\vec{Ζ}$, $\vec{Ζ}=\vec\zeta+i\vec\zeta'$ | Scalar and vector parts of a root; $\vec\zeta,\vec\zeta'$ real pure |
| $(\vec Q_1,\vec Q_2)=\sum_kQ_{1k}Q_{2k}$ | Complex dot product of two vector parts |
| $C(\tilde Q_1)=\sum_\mu Q_{1\mu}^2$ | The central square, $\tilde Q_1\tilde Q_1^{\natural}=C(\tilde Q_1)e_t$ |
| $\tilde\Pi_{\mathrm{nil}}$ | A nilpotent, $\tilde\Pi_{\mathrm{nil}}^2=0$ |
| $\{\tilde\Pi_{\mathrm{nil}}\}$ | The nilpotent cone, $\{Q_{1t}=0,\ (\vec Q_1,\vec Q_1)=0\}$ |
| $\vec p,\vec p'$ | The two real vector parts of a nilpotent, $\tilde\Pi_{\mathrm{nil}}=\vec p+i\vec p'$, orthogonal and of equal sum of squares |
| $r(\vec u_p+i\vec u_{p'})$ | The parametrisation of the cone over real pairs with vanishing dot product and unit square |
| $\tilde Q$ | The generic element of a statement that holds for every element |
| $\tilde Q_1$ | The element of the nilpotent criterion |
| $\tilde Q_2$ | The free element of the annihilator sets |

## Further Reading

- [Idempotents](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the roots of $+1$ and the idempotents, the other two central element classes.
- [Square Roots of an Element](the-square-roots-of-a-general-element-in-the-biquaternion-algebra.html), for the roots of the general quadratic $\tilde{Ζ}^2=\tilde Q$, of which the roots of $0$ here are one case.
- [N-Regularity and N-Degeneracy in the Biquaternion Algebra](n-regularity-and-n-degeneracy-in-the-biquaternion-algebra.html), for the two families of the zero-divisor set, the pure family being exactly these nilpotents.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the membership, the status table and the spectral split of the two classes.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the off-diagonal units $\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-}$ and the Peirce basis.
- [The $M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the isomorphism $\mathsf M_2$, the trace and determinant, and the strictly triangular form.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the vector subspace and its intersections with the other remarkable subspaces.
- [Zero Divisors in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space](zero-divisors-in-the-algebraic-structures-over-the-biquaternion-c-space.html), for the same class read against the four general products, where only the plain product has this square-zero set.
- S. J. Sangwine and D. Alfsmann, "Determination of the biquaternion divisors of zero, including the idempotents and nilpotents", *Advances in Applied Clifford Algebras* **20** (2010) 401–416.
- J. P. Ward, *Quaternions and Cayley Numbers* (Kluwer, 1997), for the algebraic properties of the biquaternions.
