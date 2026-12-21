# __The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra__

## Introduction

This article computes the fibre of the squaring map $S(\tilde Q)=\tilde Q^2$ over the **origin**: the elements $\tilde{Ζ}\in\mathbb{B}$ with

$$
\tilde{Ζ}^2=0 .
$$

The multiplication is the plain product $\tilde Q_1\tilde Q_2$ of *The Plain Bilinear Product*, and that product is the whole of the algebra.

**The fibre reading.** The origin is the scalar $qe_t$ with $q=0$ on the scalar line of *The Square Roots of a Nonzero Complex Scalar*. Its fibre is the whole square-zero cone

$$
S^{-1}(0)=\Sigma_{00}=\{\tilde Q\in\mathbb{B}:\tilde Q^2=0\},
$$

the origin together with the non-zero nilpotents. This is the unique non-empty fibre over $\Sigma_{00}$: every non-zero nilpotent has empty fibre as a radicand, by *The Square Roots of a Nonzero Nilpotent: The Empty Fibre*. The same cone is the final stratum of the fibre classification, *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.

**The results.** The roots of $0$ are the origin together with the nilpotent cone, the pure biquaternions whose complex vector part is isotropic, a four-real-parameter family. The non-zero roots are exactly the **nilpotents**, the non-zero elements whose square vanishes; they are pure with $Q_{1t}=0$ and $Q_{1x}^2+Q_{1y}^2+Q_{1z}^2=0$, and they form the nilpotent cone of complex dimension two and real dimension four inside the vector subspace. Every nilpotent has index two, so $\tilde Q_1^3=0$ exactly when $\tilde Q_1^2=0$; each non-zero nilpotent annihilates itself and is a two-sided zero divisor, the pure family of the zero-divisor set.

The scalar $0$ is a root of itself and a nilpotent; it is not an idempotent in the biquaternion terminology, where an idempotent satisfies $p^2=p$ and $p\notin\{0,e_t\}$, and it is not a unipotent. The idempotents are *The Idempotents of the Biquaternion Algebra*.

**The companion articles.** The roots of $+1$ are *The Square Roots of One in the Biquaternion Algebra*; the roots of $-1$ are *The Square Roots of Minus One in the Biquaternion Algebra*; the general fibre is *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*; the fibre over a non-zero nilpotent is *The Square Roots of a Nonzero Nilpotent: The Empty Fibre*; and the potency reading is *Potency and Fibre Type in the Biquaternion Algebra*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, a generic element $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ and $Q_\mu\in\mathbb{C}$, and a root of a central value $\tilde{Ζ}=\mathsf Z_te_t+\vec{\mathsf Z}$. The complexified inner product is

$$
(\vec Q_1,\vec Q_2)=\sum_kQ_{1k}Q_{2k},
$$

the square of a pure element is $\vec Q^2=-(\vec Q,\vec Q)e_t$, and the **central square** is

$$
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=C(\tilde Q)e_t,\qquad C(\tilde Q)=\sum_{\mu\in\{t,x,y,z\}}Q_\mu^2.
$$

The quaternionic conjugation is ${}^{\natural}$, the norm is $N=\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q=Q_t^2+B^2$, and the vector square is $B^2=Q_x^2+Q_y^2+Q_z^2$. The remarkable subspaces $\mathbb{B}_{C}$, $\mathbb{B}_{V}$, $\mathbb{B}_{H}$, $\mathbb{B}_{iH}$, $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are *The Centre Subspace and the Vector Subspace*, *The Quaternion Subspace and the Anti-Quaternion Subspace* and *The Hermitian Subspace and the Anti-Hermitian Subspace*. A root of a central value is written $\tilde{Ζ}$ (§*The Root Convention* of *Special Element and Peirce Conventions*), a nilpotent $\tilde Q_{\mathrm{nil}}$ (§*The Nilpotent Convention*), and a generic element $\tilde Q$.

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

The nonzero roots of $0$ are **not units**. A root of $0$ other than $0$ is a nilpotent, hence a square-zero element, and a square-zero element is a zero divisor: it annihilates itself, and an invertible element is never a zero divisor. The roots of the three central values and their invertibility are read value by value in *The Square Roots of One in the Biquaternion Algebra* and *The Fibre Classification of the Squaring Map of the Biquaternion Algebra*.


## The Nilpotents

**The non-zero roots of $0$ are exactly the nilpotents of the algebra, the non-zero elements of vanishing square.**

The class is treated as a class, with its stratum, its spectral type, its conjugations, its matrix model and its remarkable subspaces, in *The Non-Regular Non-Radial Stratum: Nilpotent Elements* and in *The Potencies of the Four Strata*. Here it is enough to record the criterion: $\tilde Q^2=0$ if and only if $Q_t=0$ and $B^2=(\vec Q,\vec Q)=0$, so every nilpotent is pure and its vector part is isotropic; the non-zero elements of this cone are the non-zero nilpotents, and they have index two.

**Proposition (the square-zero criterion).** $\tilde Q^2=0$ if and only if $Q_t=0$ and $B^2=0$. Hence $\Sigma_{00}$ is exactly the square-zero cone, and its non-zero points are the non-zero nilpotents.

**Proof.** From $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$ we get $Q_t^2-B^2=0$ and $2Q_t\vec Q=0$. If $Q_t\neq0$ the second gives $\vec Q=0$, and the first then gives $Q_t^2=0$, a contradiction. Hence $Q_t=0$ and then $B^2=0$; conversely $Q_t=0$ and $B^2=0$ give $\tilde Q^2=0$. ∎

The non-zero nilpotents are the empty-fibre locus of the squaring map: for $\tilde Q\in\Sigma_{00}\setminus\{0\}$ the equation $\tilde{Ζ}^2=\tilde Q$ has no solution, by *The Square Roots of a Nonzero Nilpotent: The Empty Fibre*. The origin is the exception: its fibre is the whole cone $\Sigma_{00}$ computed in this article.

## Summary

The square roots of $0$ are the origin together with the nilpotent cone, the pure biquaternions $\tilde{Ζ}=\mathsf Z_x\vec e_x+\mathsf Z_y\vec e_y+\mathsf Z_z\vec e_z$ with $\mathsf Z_x^2+\mathsf Z_y^2+\mathsf Z_z^2=0$, a four-real-parameter family. Writing $\mathsf Z_k=\zeta_k+i\zeta'_k$, the two real equations are

$$
\zeta_x^2+\zeta_y^2+\zeta_z^2-(\zeta'_x)^2-(\zeta'_y)^2-(\zeta'_z)^2=0,\qquad
\zeta_x\zeta'_x+\zeta_y\zeta'_y+\zeta_z\zeta'_z=0,
$$

and a worked instance is $\vec e_x+i\vec e_y$.

- The fibre over $0$ is the whole square-zero cone $\Sigma_{00}=\{0\}\cup(\Sigma_{00}\setminus\{0\})$; the non-zero roots are the nilpotents.
- Every non-zero nilpotent has empty fibre as a radicand; the origin is the unique point of $\Sigma_{00}$ with a non-empty fibre.
- The criterion is $Q_t=0$ and $B^2=(\vec Q,\vec Q)=0$; every nilpotent is pure with isotropic vector part, and index two is the only nilpotency index.
- The scalar $0$ is nilpotent; it is not an idempotent and not a unipotent.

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
| $\tilde Q_{\mathrm{nil}}$ | A nilpotent, $\tilde Q_{\mathrm{nil}}^2=0$ |
| $\{\tilde Q_{\mathrm{nil}}\}$ | The nilpotent cone, $\{Q_{1t}=0,\ (\vec Q_1,\vec Q_1)=0\}$ |
| $\vec p,\vec p'$ | The two real vector parts of a nilpotent, $\tilde Q_{\mathrm{nil}}=\vec p+i\vec p'$, orthogonal and of equal sum of squares |
| $r(\vec u_p+i\vec u_{p'})$ | The parametrisation of the cone over real pairs with vanishing dot product and unit square |
| $\tilde Q$ | The generic element of a statement that holds for every element |
| $\tilde Q_1$ | The element of the nilpotent criterion |
| $\tilde Q_2$ | The free element of the annihilator sets |

## Further Reading

- [The Square Roots of One in the Biquaternion Algebra](the-square-roots-of-one-in-the-biquaternion-algebra.html), for the fibre over $+1$.
- [The Square Roots of Minus One in the Biquaternion Algebra](the-square-roots-of-minus-one-in-the-biquaternion-algebra.html), for the fibre over $-1$.
- [The Idempotents of the Biquaternion Algebra](the-idempotents-of-the-biquaternion-algebra.html), for the idempotents, the non-trivial solutions of $p^2=p$.
- [The Square Roots of a Nonzero Nilpotent: The Empty Fibre](the-square-roots-of-a-nonzero-nilpotent-the-empty-fibre.html), for the non-zero nilpotents as radicands and their empty fibre.
- [The Fibre Classification of the Squaring Map of the Biquaternion Algebra](the-fibre-classification-of-the-squaring-map-of-the-biquaternion-algebra.html), for the four-row fibre table.
- [The Square Roots of a Nonzero Complex Scalar](the-square-roots-of-a-nonzero-complex-scalar.html), for the scalar-line fibre of which $q=0$ is one value.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the nilpotent stratum as a class.
- [Potency and Fibre Type in the Biquaternion Algebra](potency-and-fibre-type-in-the-biquaternion-algebra.html), for the potency classification and its match with the fibres.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two families of the zero-divisor set.
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the vector subspace and the nilpotent cone.
- S. J. Sangwine and D. Alfsmann, "Determination of the biquaternion divisors of zero, including the idempotents and nilpotents", *Advances in Applied Clifford Algebras* **20** (2010) 401–416.
- J. P. Ward, *Quaternions and Cayley Numbers* (Kluwer, 1997), for the algebraic properties of the biquaternions.

