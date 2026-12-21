# __Regularity and Non-Regularity in the Biquaternion Algebra__

## Introduction

The biquaternion algebra carries one multiplicative norm, the quaternionic norm, the diagonal of the general quaternionic bilinear form. It alone decides regularity and, by the theorem proved here, invertibility. This article defines it, proves its multiplicative law, separates the elements of $\mathbb{B}$ into the two cases of its value — the **Regular** case of non-zero norm and the **Non-Regular** case of zero norm, the null cone — and proves that the Regular elements are exactly the invertible elements and form the group of invertibles. This article is the study of this one norm and of its two cases.

**Notation.** An element is $\tilde Q=Q_t e_t+\vec Q$, its quaternion conjugation is $\tilde Q^{\natural}=Q_t-\vec Q$, and the product of the article is the plain product $\tilde Q_2\tilde Q$ of the algebra, which is associative and has the two-sided unit $e_t$. The norm is $\langle\tilde Q\rangle_{\natural}=\sum_\mu Q_\mu^2$. A biquaternion is **Regular** when $\langle\tilde Q\rangle_{\natural}\neq0$ and **Non-Regular** when $\langle\tilde Q\rangle_{\natural}=0$, the two terms fixed in *The Table of the Four Algebraic Norms*, §*The Qualified Letter Conditions*. Invertibility is the algebraic property of having a two-sided inverse; the theorem below proves that for the plain product it is equivalent to Regularity. The product $\tilde Q_2^{\natural}\tilde Q$ has a left unit and no right unit; it is recorded in one remark in §*The Regular Case*, because only the plain product has a group of invertibles.

## The Quaternionic Norm

**Definition.** The **quaternionic norm**, also the **general quaternionic bilinear algebraic norm**, of $\tilde Q=Q_t e_t+\vec Q$ is the complex scalar

$$
\langle\tilde Q\rangle_{\natural}=\sum_{\mu}Q_{\mu}^{2}=Q_t^{2}+(\vec Q,\vec Q).
$$

**The identity of the norm.** Because $(Q_t-\vec Q)(Q_t+\vec Q)=Q_t^2-\vec Q^2$ and $\vec Q^2=-(\vec Q,\vec Q)$ for a vector part,

$$
\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t.
$$

The value is a complex scalar, not a length. Its vanishing set is the null cone in $\mathbb{B}$, not a sphere. The name records the algebra: $\mathbb{B}$ is the complexification of the quaternions, and $\langle\cdot\rangle_{\natural}$ is the quaternionic norm of that algebra.

**Theorem (multiplicativity).** For all $\tilde Q,\tilde Q_2\in\mathbb{B}$,

$$
\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}.
$$

*Proof.* The quaternion conjugation is an anti-automorphism, so $(\tilde Q_2\tilde Q)^{\natural}=\tilde Q^{\natural}\tilde Q_2^{\natural}$. Then

$$
(\tilde Q_2\tilde Q)(\tilde Q_2\tilde Q)^{\natural}
=\tilde Q_2\tilde Q\tilde Q^{\natural}\tilde Q_2^{\natural}
=\tilde Q_2\,\langle\tilde Q\rangle_{\natural}e_t\,\tilde Q_2^{\natural}
=\langle\tilde Q\rangle_{\natural}\tilde Q_2\tilde Q_2^{\natural}
=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}e_t,
$$

and the left side is $\langle\tilde Q_2\tilde Q\rangle_{\natural}e_t$ by the identity of the norm.

**Consequence.** The unit set $\{\langle\cdot\rangle_{\natural}\neq0\}$ and the null cone $\{\langle\cdot\rangle_{\natural}=0\}$ are both stable under the product.

## The Two Cases

The value of the norm separates the algebra into two parts.

| condition on $\langle\tilde Q\rangle_{\natural}$ | set | name |
|---|---|---|
| $\neq0$ | $\{\langle\cdot\rangle_{\natural}\neq0\}=\mathbb{B}^{\times}$ | the **Regular case**: the Regular set, which is the group of invertibles |
| $=0$ | the **null cone** $\mathcal{N}=\{\langle\cdot\rangle_{\natural}=0\}$ | the **Non-Regular case**: the origin together with the zero divisors |

The split is by the value of the norm, not by zero-divisorhood. The origin lies in the null cone, and it is not a zero divisor; every non-zero point of the cone is one. So the Regular case is exactly the group of invertibles, and the Non-Regular case is the cone, of which the zero-divisor set is the punctured part.

**Remark (the word regular).** In ring theory a regular element is a non-zero-divisor, and the origin qualifies, so the ring-regular elements are $\mathbb{B}^{\times}\cup\{0\}$. In this corpus **Regular** is the norm predicate: $\langle\tilde Q\rangle_{\natural}\neq0$. The ring-regular set is therefore the Regular set together with the origin, and the two readings differ at one point, the apex; the article follows the norm and writes *ring-regular* or *non-zero-divisor* for the ring-theoretic sense.

**Theorem (Regularity and invertibility).** For $\tilde Q\neq0$ the following are equivalent:

1. $\tilde Q$ is Regular, $\langle\tilde Q\rangle_{\natural}\neq0$;
2. $\tilde Q$ is invertible in the plain product, with inverse $\langle\tilde Q\rangle_{\natural}^{-1}\tilde Q^{\natural}$;
3. $\tilde Q$ is not a zero divisor;
4. the left translation $\tilde X\mapsto\tilde Q\tilde X$ is injective;
5. the right translation $\tilde X\mapsto\tilde X\tilde Q$ is injective.

*Proof.* (1)$\Rightarrow$(2): the inverse is $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, by the identity of the norm. (2)$\Rightarrow$(3): An invertible element cannot annihilate a non-zero element. (3)$\Rightarrow$(4): if the left translation is not injective, some $\tilde X\neq0$ has $\tilde Q\tilde X=0$, and $\tilde Q$ is a left zero divisor. (4)$\Rightarrow$(1): if $\langle\tilde Q\rangle_{\natural}=0$ then $\tilde Q\tilde Q^{\natural}=0$ with $\tilde Q^{\natural}\neq0$, so the left translation kills $\tilde Q^{\natural}$. The right-hand conditions are treated the same way.

Equivalently, for $\tilde Q\neq0$, the element is Non-Regular exactly when it is a zero divisor; the origin is Non-Regular and is neither. The norm therefore decides regularity in the precise sense that its non-vanishing set is the group of invertibles; and its vanishing set, minus the origin, is the zero-divisor set.

## The Regular Case: The Group of Invertibles

**Definition.** The **Regular set** is the set of Regular biquaternions,

$$
\mathbb{B}^{\times}=\{\tilde Q\in\mathbb{B}:\langle\tilde Q\rangle_{\natural}\neq0\},
$$

and it is the **group of invertibles** of the plain product.

By the criterion above it is the complement of the null cone: the algebra minus the origin and the zero divisors.

**Theorem.** $\mathbb{B}^{\times}$ is a group under the plain product.

*Proof.* Closure: $\langle\tilde Q_2\tilde Q\rangle_{\natural}=\langle\tilde Q_2\rangle_{\natural}\langle\tilde Q\rangle_{\natural}\neq0$. Associativity: the plain product is associative. Identity: $e_t$, with $\langle e_t\rangle_{\natural}=1$. Inverse: for $\tilde Q\in\mathbb{B}^{\times}$,

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{\langle\tilde Q\rangle_{\natural}},
$$

since $\tilde Q\tilde Q^{\natural}=\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t$.

**Remark (the inverse is the conjugate over the norm).** In the plain product the two-sided inverse is $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$. In the product $\tilde Q_2^{\natural}\tilde Q$ the one-sided solution is $\tilde Q/\langle\tilde Q\rangle_{\natural}$. The criterion $\langle\cdot\rangle_{\natural}\neq0$ is the same; the inverse is not. The group of invertibles is a plain-product object.

**Theorem (the partition).** The algebra is the disjoint union of the invertible and the non-invertible biquaternions,

$$
\mathbb{B}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}\neq0\}\uplus\{\tilde Q:\langle\tilde Q\rangle_{\natural}=0\}=\mathbb{B}^{\times}\uplus\mathcal{N},
$$

and the second set, the null cone $\mathcal{N}$, is the origin together with the zero divisors, $\mathcal{N}=\{0\}\uplus\mathcal Z$. The first is the group of invertibles.

*Proof.* The two sets are complementary by the law of excluded middle on a complex number, and the cone splits into the origin and its punctured part, which is the zero-divisor set by §*The Zero Divisors*.

**Corollary (topology).** $\mathbb{B}^{\times}$ is open and dense in $\mathbb{B}$; $\mathcal{N}$ is closed, has empty interior, and is of real codimension $2$; and

$$
\partial\mathbb{B}^{\times}=\mathcal{N}.
$$

The origin is the only point of the cone that is not a zero divisor.

*Proof.* The cone is the zero set of a polynomial, hence closed, and it is a proper algebraic subset, hence of empty interior; its complement is open and dense. The boundary of the group is the intersection of the closures of the group and of its complement, that is the cone.

**Remark (the $\natural$-bilinear product).** For the product $\tilde Q_2^{\natural}\tilde Q$ the element $e_t$ is a left unit and there is no right unit, so no element has a two-sided inverse and there is no group of invertibles. The two one-sided equations with $e_t$ have the common unique solution $\tilde Q/\langle\tilde Q\rangle_{\natural}$ exactly when $\langle\tilde Q\rangle_{\natural}\neq0$. The criterion is unchanged; what is lost is the group, and with it the two-sided inverse $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$. That is why this article uses the plain product.

## The Non-Regular Case: the Origin Together with the Zero Divisors

**Definition.** Let $\cdot$ be a product on $\mathbb{B}$. A non-zero $\tilde Q$ is a **left zero divisor** of $\cdot$ if $\tilde Q\cdot\tilde X=0$ for some $\tilde X\neq0$, a **right zero divisor** if $\tilde X\cdot\tilde Q=0$ for some $\tilde X\neq0$, and a **zero divisor** if it is one or the other. The element $0$ is not a zero divisor of any product.

Throughout this section the product is the plain product $\tilde Q_1\tilde Q_2$ of the algebra, which is associative and has the two-sided unit $e_t$; it is the product in which the zero-divisor set is visible as a stratification.

**Theorem (the criterion).** A non-zero $\tilde Q$ is a zero divisor of the plain product exactly when $\langle\tilde Q\rangle_{\natural}=0$.

*Proof.* If $\langle\tilde Q\rangle_{\natural}=0$ and $\tilde Q\neq0$, then $\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}e_t=0$ with $\tilde Q^{\natural}\neq0$, so $\tilde Q$ is a left zero divisor. Conversely, if $\tilde Q\tilde X=0$ with $\tilde X\neq0$ and $\langle\tilde Q\rangle_{\natural}\neq0$, then $\tilde Q$ is invertible in the plain product, of inverse $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, and $\tilde X=\tilde Q^{-1}\tilde Q\tilde X=0$, a contradiction.

**Remark (one set for the four products).** The same set is selected by the $\natural$-bilinear product: there the relevant square is $\tilde Q^{\natural}\tilde Q=\langle\tilde Q\rangle_{\natural}e_t$, so a vanishing norm gives $\tilde Q^{\natural}\tilde Q=0$. The four general products have four different zero-divisor equations and, in this algebra, one and the same zero-divisor set.

**Definition (the two strata).** The **pure stratum** and the **non-pure stratum** of the null cone are

$$
\mathcal{N}_{\mathrm p}=\{\langle\cdot\rangle_{\natural}=0,\ Q_t=0,\ \tilde Q\neq0\},\qquad
\mathcal{N}_{\mathrm{np}}=\{\langle\cdot\rangle_{\natural}=0,\ Q_t\neq0\}.
$$

**Observation.** On $\mathcal{N}$, $Q_t^2+\vec Q^2=0$, so

$$
Q_t=0\iff\vec Q^2=0\iff\tilde Q^2=0.
$$

The pure stratum is therefore the set of non-zero elements with vanishing square; on the non-pure stratum, where $Q_t\neq0$, the square is instead $\tilde Q^2=2Q_t\tilde Q$. No object outside the norm enters the characterisation.

**Theorem (the pure stratum).** Every element of $\mathcal{N}_{\mathrm p}$ is a nilpotent of index two: $\tilde Q=\vec Q$ and $\tilde Q^2=-\vec Q^2e_t=0$. The stratum is a complex cone of complex dimension $2$ and real dimension $4$ in the three vector coefficients, cut out by the single quadratic equation

$$
Q_x^2+Q_y^2+Q_z^2=0.
$$

*Proof.* On $\mathcal{N}_{\mathrm p}$ the scalar part vanishes and $Q_t^2+\vec Q^2=0$ gives $\vec Q^2=0$, so $\tilde Q=\vec Q$ and $\tilde Q^2=-\vec Q^2e_t=0$. The equation is one complex equation in the three complex vector coefficients, homogeneous of degree two, with gradient $2(Q_x,Q_y,Q_z)$ non-vanishing off the origin; its real dimension is $2\cdot3-2=4$ and its complex dimension is $3-1=2$.

**Real-coordinate form.** Write $\vec Q=\vec\rho+i\vec\rho'$ with $\vec\rho,\vec\rho'\in\mathbb{R}^3$. Then

$$
\vec Q^2=(|\vec\rho'|^2-|\vec\rho|^2)e_t-2i(\vec\rho\cdot\vec\rho')e_t,
$$

so the pure stratum is the set of bivectors with

$$
\vec\rho\cdot\vec\rho'=0,\qquad |\vec\rho|=|\vec\rho'|.
$$

Equivalently it is the set of elements $r(\vec u+i\vec u_\perp)$ with $r>0$, $\vec u$ a real unit vector and $\vec u_\perp$ a real unit vector perpendicular to $\vec u$: one radius, one direction and one perpendicular direction, that is $1+2+1=4$ real dimensions.

**Theorem (the non-pure stratum).** Every element of $\mathcal{N}_{\mathrm{np}}$ satisfies $\tilde Q^2=2Q_t\tilde Q$, and is therefore a non-zero complex multiple of a non-trivial idempotent:

$$
\tilde Q=2Q_t\tilde\Pi_{\mathrm{id}},\qquad \tilde\Pi_{\mathrm{id}}=\frac{\tilde Q}{2Q_t},\qquad \tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}.
$$

The stratum is open in $\mathcal{N}$, of real dimension $6$, and its complement in $\mathcal{N}$ is the pure stratum.

*Proof.* $\tilde Q^2=(Q_t^2-\vec Q^2)e_t+2Q_t\vec Q$; on $\mathcal{N}$ we have $\vec Q^2=-Q_t^2$, so $\tilde Q^2=2Q_t^2e_t+2Q_t\vec Q=2Q_t\tilde Q$. Dividing by $2Q_t\neq0$ gives $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$, and $\tilde\Pi_{\mathrm{id}}\neq0,e_t$ because $\tilde Q\neq0$ and $\tilde Q$ is not a scalar multiple of $e_t$. The stratum is the complement in $\mathcal{N}$ of the closed subset $\{Q_t=0\}$, hence open in $\mathcal{N}$, and it has the dimension of $\mathcal{N}$.

**Peirce factorisation.** Let $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$ be the idempotent of a non-pure zero divisor. The mixed Peirce corners contain elements

$$
u\in\tilde\Pi_{\mathrm{id}}\mathbb{B}(e_t-\tilde\Pi_{\mathrm{id}}),\qquad w\in(e_t-\tilde\Pi_{\mathrm{id}})\mathbb{B}\tilde\Pi_{\mathrm{id}},
$$

normalised so that $uw=\tilde\Pi_{\mathrm{id}}$, and both are square-zero: $u^2=w^2=0$. Hence every non-pure zero divisor is a scalar multiple of a product of two nilpotents,

$$
\tilde Q=2Q_t\,uw,\qquad u^2=w^2=0.
$$

The idempotents, their classification and their Peirce systems are *Peirce Decompositions of the Biquaternion Algebra*; the factorisation is recorded here because it places the non-pure zero divisors in the same Peirce framework as the pure ones.

**Remark (the two strata as idempotents and nilpotents).** The pure stratum is the set of non-zero nilpotents, with $B^2=\vec Q^2=0$. The non-pure stratum is the set of non-zero complex multiples of non-trivial idempotents; the idempotent itself, $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$, has $Q_t=\tfrac12$ and $B^2=-\tfrac14$, and a multiple $2Q_t\tilde\Pi_{\mathrm{id}}$ has $B^2=-Q_t^2\neq0$. Both strata consist of zero divisors and of non-invertible elements; they differ in the spectral condition, $B^2=0$ on the pure stratum and $B^2\neq0$ on the non-pure stratum. The status table is *Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra*.

**Theorem (the zero-divisor set).** The set

$$
\mathcal Z=\{\tilde Q\neq0:\langle\tilde Q\rangle_{\natural}=0\}=\mathcal{N}\setminus\{0\}
$$

is a complex cone of complex dimension $3$ and real dimension $6$ in $\mathbb{B}\cong\mathbb{C}^4$. It is the complement of the invertibles in the complement of the origin,

$$
\mathcal Z=\mathbb{B}\setminus\bigl(\{0\}\cup\mathbb{B}^{\times}\bigr),
$$

and it is stable under multiplication by non-zero complex scalars.

*Proof.* $\langle\cdot\rangle_{\natural}=0$ is one complex equation in the four complex coefficients, homogeneous of degree two, with non-vanishing gradient off the origin. The real dimension is $2\cdot4-2=6$ and the complex dimension is $4-1=3$; removing the origin changes neither.

**Correspondence (the remarkable subspaces).** By the inertias tabulated in §*The Two Cases on the Remarkable Subspaces*, the norm is anisotropic on the centre, the quaternion subspace and the anti-quaternion subspace: it vanishes only at the origin there, so none of the three contains a zero divisor; the zero-divisor set in the vector subspace is the pure stratum; and the Hermitian and anti-Hermitian subspaces each carry a null cone. A generic zero divisor has all four coefficients non-zero and lies in none of them.

**Remark (the spectral reading).** Inside $\mathcal{N}$ the pure stratum is cut out by $\vec Q^2=0$, which is the quadratic equation that also marks the non-radial elements. The strata here are defined by $Q_t$ alone; the comparison of the two cones belongs to *The Spectrum of a Biquaternion*.

The matrix reading of the split is in *The Forms, the Norms and the Singular Set of $M_4(\mathbb{C})$*, §*The Factorisation*: a non-zero null element is a rank-one matrix $uv^{\mathsf T}$, its scalar part is the contraction $\tfrac12 v^{\mathsf T}u$, the pure stratum is the locus $v^{\mathsf T}u=0$, and the square identity $\tilde Q^2=2Q_t\tilde Q$ is the rank-one identity.

## The Two Cases on the Remarkable Subspaces

The restriction of the norm to a remarkable subspace has a realified inertia, and the complex equation $\langle\cdot\rangle_{\natural}=0$ decides whether the subspace carries non-zero elements of norm zero. The values are computed in *Remarkable Subspaces under the General Quaternionic Algebra*.

| remarkable subspace | realified inertia of $\langle\cdot\rangle_{\natural}$ | elements of norm zero |
|---|---|---|
| $\mathbb{B}_{C}$, the centre | $(1,1)$ | $0$ alone |
| $\mathbb{B}_{V}$, the vector subspace | $(3,3)$ | the isotropic cone of the vector subspace |
| $\mathbb{B}_{H}$, the quaternion subspace | $(4,0)$ | $0$ alone |
| $\mathbb{B}_{iH}$, the anti-quaternion subspace | $(0,4)$ | $0$ alone |
| $\mathbb{B}_{\Psi}$, the Hermitian subspace | $(1,3)$ | the isotropic cone of $\mathbb{B}_{\Psi}$, all of it non-pure |
| $\mathbb{B}_{\Phi}$, the anti-Hermitian subspace | $(3,1)$ | the isotropic cone of $\mathbb{B}_{\Phi}$, all of it non-pure |

**Corollary.** Every non-zero element of the centre, the quaternion subspace and the anti-quaternion subspace is invertible. The vector, Hermitian and anti-Hermitian subspaces contain zero divisors, and the origin is the only element of norm zero in those subspaces that is not one.

*Proof.* The inertias give the values, and the criterion above converts the values into the two statements. On the centre the norm is $Q_t^2$, which vanishes only at the origin. On a pure element the norm is $(\vec Q,\vec Q)$ and on a Hermitian element it is $|a_0|^2-|\vec b|^2$, so a zero in $\mathbb{B}_{\Psi}$ or $\mathbb{B}_{\Phi}$ has non-zero scalar part and is non-pure.

**Remark.** The geometry also uses one mixed real subspace, the split form $W=\operatorname{span}_{\mathbb{R}}\{e_t,\vec e_x,i\vec e_y,i\vec e_z\}$ of real dimension four, on which $\langle\cdot\rangle_{\natural}|_W=a^2+b^2-c^2-d^2$, of inertia $(2,2)$.

## Summary

The biquaternion algebra carries one multiplicative norm, the quaternionic norm, $\langle\tilde Q\rangle_{\natural}=\sum_\mu Q_\mu^2$, and only it decides invertibility.

The plain product is associative and has the two-sided unit $e_t$. The invertible biquaternions are the units: they form the group $\mathbb{B}^{\times}$, with inverse $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$, and the algebra is the disjoint union $\mathbb{B}=\mathbb{B}^{\times}\uplus\mathcal{N}$ of the invertible and the non-invertible biquaternions. The group is open and dense, the cone is closed of real codimension $2$ and is its boundary. The $\natural$-bilinear product, which has a left unit and no right unit, is recorded in one remark: there the one-sided solution is $\tilde Q/\langle\tilde Q\rangle_{\natural}$, and the criterion is the same.

The Non-Regular case is the null cone, with the origin at its apex and the zero divisors at its punctured points. The zero-divisor set splits into the pure stratum, the nilpotents of index two, of real dimension $4$, and the non-pure stratum, the non-zero complex multiples of idempotents, of real dimension $6$, the split being by the scalar part $Q_t$. In the matrix model a non-zero null element is the rank-one matrix $uv^{\mathsf T}$; its scalar part is the contraction $\tfrac12 v^{\mathsf T}u$, the pure stratum is the locus $v^{\mathsf T}u=0$, and the identity $\tilde Q^2=2Q_t\tilde Q$ is the rank-one identity $\mathsf M_2(\tilde Q)^2=(v^{\mathsf T}u)\mathsf M_2(\tilde Q)$. The cone is not a subspace and is stable under the product. The norm vanishes only at the origin on the centre, the quaternion and the anti-quaternion subspaces, and the other three carry a null cone.


## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis, $e_t$ the identity |
| $\tilde Q=Q_t e_t+\vec Q$ | an element and its scalar–vector split |
| $\tilde Q^{\natural}=Q_t-\vec Q$ | the quaternion conjugation |
| $\tilde Q_2\tilde Q$ | the plain product, associative, with the two-sided unit $e_t$ |
| $\langle\tilde Q\rangle_{\natural}=\sum_\mu Q_\mu^2$ | the quaternionic norm, written $\langle\tilde Q\rangle_{\natural}$, the only multiplicative one |
| invertible | $\langle\tilde Q\rangle_{\natural}\neq0$; the group of invertibles |
| non-invertible | $\langle\tilde Q\rangle_{\natural}=0$; the null cone |
| $\mathbb{B}^{\times}=\{\tilde Q:\langle\tilde Q\rangle_{\natural}\neq0\}$ | the Regular set, the group of invertibles, with inverse $\tilde Q^{\natural}/\langle\tilde Q\rangle_{\natural}$ |
| $\mathcal{N}=\{\tilde Q:\langle\cdot\rangle_{\natural}=0\}$ | the null cone, the Non-Regular set |
| $\mathcal Z=\mathcal{N}\setminus\{0\}$ | the zero-divisor set |
| $\mathcal{N}_{\mathrm p}=\{Q_t=0,\ \tilde Q\neq0\}$ | the pure stratum, the nilpotents of index two |
| $\mathcal{N}_{\mathrm{np}}=\{Q_t\neq0\}$ | the non-pure stratum, complex multiples of non-trivial idempotents |
| $\mathsf M_2(\tilde Q)=uv^{\mathsf T}$ | the rank-one factorisation of a non-zero null element |
| $\tilde Q_2^{\natural}\tilde Q$ | the $\natural$-bilinear product, with a left unit and no right unit |
| $S(\tilde Q)=\tilde Q/\langle\tilde Q\rangle_{\natural}$ | the one-sided solution of that product |

## Further Reading

- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the quadratic condition $B^2$, the non-radial cone and the behaviour on it.
- [Relations between the N Norm and the Regular and Radial Strata](relations-between-the-n-norm-and-the-regular-and-radial-strata.html), for the comparison of the norm with the spectral condition, the four strata and the information each invariant carries.
- [The Regular stratum](the-regular-stratum.html), for the group of invertibles as a sector, its matrix model, its topology and its two spectral strata.
- [The Non-Regular stratum](the-non-regular-stratum.html), for the null cone, its three strata, its link and its degenerate polar decomposition.
- [Idempotents and Nilpotents as the Two Strata of the Zero-Divisor Cone in the Biquaternion Algebra](idempotents-and-nilpotents-as-the-two-strata-of-the-zero-divisor-cone.html), for the membership, the status table and the spectral split of the two strata.
- Richard D. Schafer, *An Introduction to Nonassociative Algebras* (Academic Press, 1966), for the norm and the one-sided inverses of a non-associative algebra.
- Nathan Jacobson, *Structure and Representations of Jordan Algebras* (American Mathematical Society, 1968), for a quadratic form defined by a product and its multiplicative law.
- J. P. Ward, *Quaternions and Cayley Numbers: Algebra and Applications* (Kluwer, Dordrecht, 1997), for the complex-valued norm of the biquaternion algebra.
- S. J. Sangwine, T. A. Ell and N. Le Bihan, "Fundamental representations and algebraic properties of biquaternions or complexified quaternions", *Advances in Applied Clifford Algebras* **21** (2011) 607–636, for the norm and its axioms.
- [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the definition of an algebraic norm and the separation of the four.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the Peirce factorisation of the strata.
- [The $M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the isomorphism $\mathsf M_2$, the determinant, the trace, the rank-one elements and the contraction of their factors.
- [The Biquaternion Group of Invertibles as a Topological Group](the-biquaternion-group-of-invertibles-as-a-topological-group.html), for the topology of $\mathbb{B}^{\times}$, its maximal compact subgroup and its homotopy.
- [Zero Divisors in the Algebraic Structures over the Biquaternion $\mathbb{C}$ Space](zero-divisors-in-the-algebraic-structures-over-the-biquaternion-c-space.html), for the comparison of the zero-divisor sets of the twelve products.
