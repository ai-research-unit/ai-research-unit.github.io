# __The Biquaternion Algebra and Its Involution: Conventions for the Reduced Theory__

## Introduction

This article fixes the objects the section uses: the biquaternion algebra, its bitable star, the two sectors the star cuts, the trace, the state slice and the positive cone. Each is defined here and its first properties are proved here, so that no later article of the section has to borrow a definition. The choices are those of the corpus; the article adds the short proofs that the section needs and nothing else.

The order is the order of increasing structure: the algebra with its product, then the star, then the trace, then positivity. The star is the only map that is not algebraic in the product alone, and the cone is read from the spectrum, which is read from the minimal polynomial.

## The Algebra

**Definition.** The **biquaternion algebra** is
$$
\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H},
$$
the complexification of the quaternion algebra. Its $\mathbb{C}$-basis is $e_t,\vec e_x,\vec e_y,\vec e_z$, and the product is fixed by
$$
e_t^{2}=e_t,\qquad \vec e_k^{2}=-e_t,\qquad \vec e_x\vec e_y=\vec e_z
$$
and cyclic permutation of $x,y,z$. The central imaginary $i$ satisfies $i^{2}=-1$ and $i\tilde Q=\tilde Q i$ for every $\tilde Q$.

**The two coordinate readings.** An element is
$$
\tilde Q=Q_te_t+\vec Q,\qquad Q_t\in\mathbb{C},\quad \vec Q\in\mathbb{C}^{3},
$$
and, with $Q_t=q_t+iq_t'$ and $\vec Q=\vec q+i\vec q'$,
$$
\tilde Q=q_te_t+q_t'i e_t+\vec q+i\vec q',\qquad q_t,q_t'\in\mathbb{R},\quad \vec q,\vec q'\in\mathbb{R}^{3}.
$$
The complex reading is the one the products are computed in; the real reading is the one the dimensions are counted in. The real dimension is eight and the complex dimension is four.

**The vector square.** For a vector part $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ the anticommutation $\vec e_j\vec e_k+\vec e_k\vec e_j=-2\delta_{jk}e_t$ gives
$$
\vec Q^{2}=-(Q_x^{2}+Q_y^{2}+Q_z^{2})e_t,\qquad \vec Q_1\vec Q_2+\vec Q_2\vec Q_1=-2\,\vec Q_1\!\cdot\!\vec Q_2\,e_t .
$$
The dot is the complex bilinear pairing, not a sesquilinear one, and it is used throughout the section. Consequently $\vec Q^{2}$ is central: every element satisfies a quadratic relation with central coefficients.

**Proposition (the quadratic relation).** For every $\tilde Q$,
$$
\tilde Q^{2}-2Q_t\tilde Q+(Q_t^{2}+B^{2})e_t=0,\qquad B^{2}:=\vec Q\cdot\vec Q=Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$
*Proof.* Expand $(\tilde Q-Q_te_t)^{2}=\vec Q^{2}=-B^{2}e_t$. The two sides give the display.

**The two strata.** The quantity $B^{2}$ is the discriminant of the quadratic relation. An element is **radial** when $B^{2}\neq0$ and **non-radial** when $B^{2}=0$; the non-radial set is the cone $B^{2}=0$ of the algebra. It is not the zero divisor locus: the zero divisors are the elements with $\det\tilde Q=0$, a different set, as the Remark below records.

## The Star

**Definition.** The **quaternion conjugation** is the real-linear map ${}^{\natural}$ fixed by
$$
e_t^{\natural}=e_t,\qquad \vec e_k^{\natural}=-\vec e_k,\qquad (XY)^{\natural}=Y^{\natural}X^{\natural}.
$$
The **bar** is the coefficient conjugation, $\overline{a+ib}=a-ib$, extended to the basis coefficients. The **star** is their composite,
$$
\tilde Q^{*}:=\overline{(\tilde Q^{\natural})}.
$$

**Theorem (the star is a conjugate-linear anti-involution).** For all $\tilde Q,\tilde Q_1,\tilde Q_2\in\mathbb{B}$ and $\lambda\in\mathbb{C}$,
$$
(\tilde Q^{*})^{*}=\tilde Q,\qquad (\tilde Q_1\tilde Q_2)^{*}=\tilde Q_2^{*}\tilde Q_1^{*},\qquad (\lambda\tilde Q)^{*}=\bar\lambda\,\tilde Q^{*},\qquad e_t^{*}=e_t .
$$
*Proof.* The natural conjugation is a real-linear anti-involution and the bar is a field automorphism of the coefficient field, so the composite reverses products twice: $((\tilde Q_1\tilde Q_2)^{\natural})^{-}=(\tilde Q_2^{\natural}\tilde Q_1^{\natural})^{-}=\tilde Q_2^{*}\tilde Q_1^{*}$. The remaining items are the two factors read on the basis.

**Proposition (the star in coordinates).** For $\tilde Q=Q_te_t+\vec Q$,
$$
\tilde Q^{*}=\bar Q_te_t-\overline{\vec Q},
$$
the second term meaning coefficientwise conjugation of the three complex coordinates with the sign of the vector part reversed.
*Proof.* $\tilde Q^{\natural}=Q_te_t-\vec Q$ because the natural conjugation negates the basis $\vec e_k$; the bar then conjugates $Q_t$ and the components of $\vec Q$, and commutes with the basis.

**The two sectors.**

**Definition.** The **informational sector** and the **material sector** are the fixed and the anti-fixed spaces of the star:
$$
\mathbb{B}_\Psi=\{\tilde Q:\tilde Q^{*}=\tilde Q\},\qquad \mathbb{B}_\Phi=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}.
$$

**Theorem (the two sectors).** $\mathbb{B}_\Psi$ is the set $\{q_te_t+i\vec s:q_t\in\mathbb{R},\ \vec s\in\mathbb{R}^{3}\}$ and $\mathbb{B}_\Phi$ is the set $\{iq_t'e_t+\vec q:q_t'\in\mathbb{R},\ \vec q\in\mathbb{R}^{3}\}$. Both have real dimension four, and
$$
\mathbb{B}=\mathbb{B}_\Psi\oplus\mathbb{B}_\Phi,\qquad \tilde Q=\tfrac12(\tilde Q+\tilde Q^{*})+\tfrac12(\tilde Q-\tilde Q^{*}).
$$
*Proof.* In coordinates $\tilde Q^{*}=\bar Q_te_t-\overline{\vec Q}$, so the condition $\tilde Q^{*}=\tilde Q$ forces $\bar Q_t=Q_t$ (hence $Q_t$ real) and $\overline{\vec Q}=-\vec Q$ (hence the vector part is purely imaginary), and the condition $\tilde Q^{*}=-\tilde Q$ forces the opposite pair. The two conditions are complementary and the averaging formula is the standard one for the two eigenspaces of an involution.

The two sectors are exchanged by multiplication by $i$: $\mathbb{B}_\Phi=i\mathbb{B}_\Psi$, since $i^{*}=\bar i=-i$ and $i$ is central. This is the only use the section makes of the material sector, in [One Axis in the Two Sectors](one-axis-in-the-two-sectors-projectors-and-null-rays.html).

## The Trace and the Determinant

**Definition.** The **scalar functional** is $\mathrm{Sc}(\tilde Q)=Q_t$, and the **trace** is
$$
\tau(\tilde Q)=2\,\mathrm{Sc}(\tilde Q).
$$

**Theorem (the trace).** $\tau$ is $\mathbb{C}$-linear and cyclic, and
$$
\tau(e_t)=2,\qquad \tau(\tilde X\tilde Y)=\tau(\tilde Y\tilde X),\qquad \tau(\tilde Q^{*})=\overline{\tau(\tilde Q)} .
$$
*Proof.* The scalar part of a product is $\mathrm{Sc}(\tilde X\tilde Y)=X_tY_t-\vec X\cdot\vec Y$, symmetric in the two slots, which is the cyclicity. The value at the identity is the definition. For the third item, $\tau(\tilde Q^{*})=\tau(\bar Q_te_t-\overline{\vec Q})=2\bar Q_t=\overline{2Q_t}$. Consequently $\tau$ is real on $\mathbb{B}_\Psi$ and purely imaginary on $\mathbb{B}_\Phi$.

**Definition.** The **determinant** of $\tilde Q$ is
$$
\det\tilde Q:=Q_t^{2}+B^{2}=Q_t^{2}+\vec Q\cdot\vec Q=\tfrac12\bigl(\tau(\tilde Q)^{2}-\tau(\tilde Q^{2})\bigr).
$$

**Theorem (the determinant decides invertibility).** For $\tilde Q=Q_te_t+\vec Q$,
$$
\tilde Q\cdot\bigl(Q_te_t-\vec Q\bigr)=(\det\tilde Q)\,e_t .
$$
Hence $\tilde Q$ is invertible exactly when $\det\tilde Q\neq0$, with $\tilde Q^{-1}=(Q_te_t-\vec Q)/\det\tilde Q$. In particular every pure non-radial element ($Q_t=0$, $\vec Q\neq0$) is a non-zero zero divisor.
*Proof.* The product is $Q_t^{2}e_t-\vec Q^{2}=(Q_t^{2}+B^{2})e_t$, by the vector square. If $\det\tilde Q\neq0$ this is the inverse. If $\tilde Q$ is pure and non-radial, then $Q_t=0$, $\vec Q\neq0$ and $\vec Q^{2}=-B^{2}e_t=0$; then $(0-\vec Q)(\vec Q)=-\vec Q^{2}=0$, both factors being non-zero.

**Remark (what vanishes on the non-radial cone).** On the non-radial cone $B^{2}=0$ the **vector part** $\vec Q$ is a zero divisor, since $\vec Q^{2}=0$; the element $\tilde Q$ itself is a zero divisor exactly when $\det\tilde Q=Q_t^{2}+B^{2}=0$. The two loci are therefore different, and the section uses them for different purposes: the non-radial cone for the centraliser and the idempotents, the vanishing of the determinant for the state cone. On the Hermitian slice $Q_t=q_t$ is real and $B^{2}=-\lvert\vec v\rvert^{2}$, so $\det\tilde H=q_t^{2}-\lvert\vec v\rvert^{2}$, the product of the two eigenvalues; the locus of singular Hermitian elements is the light cone $q_t^{2}=\lvert\vec v\rvert^{2}$ of [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html).

## The State Slice and the Cone

**Definition.** An element is **Hermitian** when $\tilde H^{*}=\tilde H$, that is, when $\tilde H\in\mathbb{B}_\Psi$. It is **positive** when its image in $M_2(\mathbb{C})$ has a non-negative spectrum.

**Theorem (the spectrum of a Hermitian element).** For $\tilde H=q_te_t+i\vec v$ with $q_t\in\mathbb{R}$ and $\vec v\in\mathbb{R}^{3}$,
$$
\tilde H^{2}-2q_t\tilde H+(q_t^{2}-|\vec v|^{2})e_t=0,
$$
the spectrum is the pair $\{q_t+|\vec v|,\ q_t-|\vec v|\}$, and $\tilde H\ge0$ exactly when $q_t\ge|\vec v|$.
*Proof.* Put $\vec Q=i\vec v$ in the quadratic relation: $\vec Q\cdot\vec Q=-|\vec v|^{2}$, so the relation reads as displayed and its roots are the two numbers given. Positivity is the non-negativity of both.

**Definition.** The **positive cone** is
$$
C=\{\tilde H\in\mathbb{B}_\Psi:\tilde H\ge0\}=\{q_te_t+i\vec v:q_t\in\mathbb{R},\ \vec v\in\mathbb{R}^{3},\ q_t\ge|\vec v|\},
$$
a closed convex cone with the light cone of the theorem written as its boundary. A **state** is a positive element of trace one:
$$
\tilde\rho=\tfrac12(e_t+i\vec s),\qquad \vec s\in\mathbb{R}^{3},
$$
called the **Bloch vector** of $\tilde\rho$. The set $|\vec s|\le1$ is the **Bloch ball**; $\tilde\rho$ is **pure** when $|\vec s|=1$ and **mixed** when $|\vec s|<1$.

**Theorem (the states are the Bloch ball).** $\tilde\rho=\tfrac12(e_t+i\vec s)$ is a state exactly when $|\vec s|\le1$.
*Proof.* The trace is $\tau(\tilde\rho)=2\cdot\tfrac12=1$ for every $\vec s$. The vector part of $\tilde\rho$ is $\tfrac12\vec s$, so positivity is $q_t\ge|\vec v|$ read as $\tfrac12\ge\tfrac12|\vec s|$, which is $|\vec s|\le1$.

**Corollary (the pure states).** The pure states are $\tfrac12(e_t+i\vec n)$ with $\vec n$ a real unit vector, and $\vec n\mapsto\tfrac12(e_t+i\vec n)$ is a bijection from the unit sphere onto the pure states.
*Proof.* Purity is a zero eigenvalue, that is $|\vec s|=1$ in the theorem, and the boundary of the ball is the unit sphere.

## What the Article Does Not Define

The article does not define a channel, an entropy, a tensor product or a normaliser; those are the objects of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html), [The Boolean Algebra of $n$ Declared Axes](the-boolean-algebra-of-n-declared-axes.html) and [The Normaliser](the-normaliser-the-unitaries-that-keep-one-axis.html). It does not assume an interpretation of the trace or of the cone; both are identities of the algebra.

## Summary

- $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is the complex four-dimensional algebra with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and a central $i$.
- Every element satisfies $\tilde Q^{2}-2Q_t\tilde Q+(Q_t^{2}+B^{2})e_t=0$ with $B^{2}=\vec Q\cdot\vec Q$; the sign of $B^{2}$ in the sense of vanishing is the radial–non-radial split.
- The star ${}^{*}=\overline{{}^{\natural}}$ is a conjugate-linear anti-involution; its fixed space $\mathbb{B}_\Psi$ is the Hermitian slice and its anti-fixed space is $\mathbb{B}_\Phi=i\mathbb{B}_\Psi$.
- The trace is $\tau=2\,\mathrm{Sc}$, cyclic and real on $\mathbb{B}_\Psi$; the determinant is $\tfrac12\bigl(\tau(\tilde Q)^{2}-\tau(\tilde Q^{2})\bigr)$.
- The states are $\tfrac12(e_t+i\vec s)$ with $|\vec s|\le1$; the pure ones have $|\vec s|=1$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the $\mathbb{C}$-basis; $\vec e_k^{2}=-e_t$ |
| $i$ | the central imaginary, $i^{2}=-1$ |
| $\tilde Q=Q_te_t+\vec Q$ | an element, complex coordinates |
| $B^{2}=\vec Q\cdot\vec Q$ | the discriminant of the quadratic relation |
| ${}^{*}=\overline{{}^{\natural}}$ | the star |
| $\mathbb{B}_\Psi,\mathbb{B}_\Phi$ | the informational and the material sector |
| $\mathrm{Sc},\tau=2\,\mathrm{Sc}$ | the scalar functional and the trace |
| $\det\tilde Q=\tfrac12\bigl(\tau(\tilde Q)^{2}-\tau(\tilde Q^{2})\bigr)$ | the determinant |
| $\tilde\rho=\tfrac12(e_t+i\vec s)$ | a state; $\vec s$ the Bloch vector |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html), the algebra and its multiplication table in the corpus's convention.
- [Jordan Algebras and the Positive Cone](jordan-algebras-and-the-positive-cone.html), for the cone-of-squares identity $\tilde H=\tilde X\bullet\tilde X$ on the Hermitian slice.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html), the sector $\mathbb{B}_\Psi$ with its strata and its squaring map.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html), the general definition of the sector.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the glyphs and the two coordinate readings.
- [The Centraliser in the Biquaternion Algebra](the-centraliser-in-the-biquaternion-algebra.html), where the radial–non-radial split is used to classify the centralisers.
- [The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone](the-common-object-on-the-reduced-biquaternion-algebra-space-star-forms-trace-and-cone.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
