# __The Potencies of the Four Strata__

## Introduction

This article develops the notion of **potency** in the biquaternion algebra in general. An element is potent when some non-zero scalar multiple of it is one of the basic shapes of the algebra — nilpotent, idempotent or unipotent — and apotent when no multiple is. The shapes, their scaled versions and the reciprocal coefficient that produces them are introduced one at a time, in the order in which they arise from the square.

Only after the general vocabulary is in place does the article apply it to the four strata of regularity and radiality, introduced in *Introduction to the Four Strata of Regularity and Radiality*. The theorem of §*The Potency of Each Stratum* then proves which potency each stratum carries, and that every element has exactly one.

The individual conditions are *Regularity and Non-Regularity in the Biquaternion Algebra* and *The Spectrum of a Biquaternion*; the comparison of the two conditions is *Relations between the N Norm and the Regular and Radial Strata*; the shapes themselves are treated in *The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra*, *The Square Roots of One and the Idempotents of the Biquaternion Algebra* and *The Product of Two Unipotent Elements and Its Spectrum*.

**Conventions.** Throughout, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, with basis $e_t,\vec e_x,\vec e_y,\vec e_z$, $\vec e_x\vec e_y=\vec e_z$, $\vec e_k^2=-e_t$, and $\tilde Q=Q_te_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The quaternionic conjugation is ${}^{\natural}$, the norm is $N=\langle\tilde Q\rangle_{\natural}=\tilde Q^{\natural}\tilde Q=Q_t^2+B^2$, the vector square is $B^2=Q_x^2+Q_y^2+Q_z^2$, the null cone is $\mathcal N=\{N=0\}$ and the non-radial cone is $\mathcal S=\{B^2=0\}$. The product is the plain product unless stated otherwise, and $\mathbb{C}^\times=\mathbb{C}\setminus\{0\}$.

## Potency

**Definition (shapes).** Let $\tilde Q\in\mathbb{B}$. The **shapes** of the algebra are:

- $\tilde Q$ is **nilpotent** when $\tilde Q^2=0$;
- $\tilde Q$ is **idempotent** when $\tilde Q^2=\tilde Q$;
- $\tilde Q$ is **unipotent** when $(\tilde Q-e_t)^2=0$.

**Definition (scaled shapes and potency).**

- $\tilde Q$ is a **scaled idempotent** when $\tilde Q=\alpha\tilde\Pi_{\mathrm{id}}$ with $\alpha\in\mathbb{C}^\times$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent, $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ and $\tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}$;
- $\tilde Q$ is a **scaled unipotent** when $\tilde Q=\alpha u$ with $\alpha\in\mathbb{C}^\times$ and $u$ a unipotent, $(u-e_t)^2=0$;
- $\tilde Q$ is a **scaled nilpotent** when $\tilde Q=\alpha n$ with $\alpha\in\mathbb{C}^\times$ and $n$ nilpotent. Since $\tilde Q^2=\alpha^2n^2$, the scaled nilpotents are exactly the nilpotents: nilpotency is homogeneous.

The scalar $\alpha$ is the **coefficient** of the shape in the element. It is read from the element: the next sections give $\alpha=Q_t$ on the scaled unipotent class and $\alpha=2Q_t$ on the scaled idempotent class.

**Definition (potent and apotent).** A **potency** of $\tilde Q$ is a non-zero scalar $\alpha^{-1}$ such that $\alpha^{-1}\tilde Q$ is one of the shapes — nilpotent, idempotent or unipotent. The scalar $\alpha^{-1}$ is the **rescaling scalar**, the reciprocal of the coefficient. The element $\tilde Q$ is **potent** when it has a potency, and **apotent** when it has none, that is, when no non-zero scalar multiple of $\tilde Q$ is nilpotent, idempotent or unipotent.

**Remark (the qualifiers).** The shapes in the definition are read in the plain sense, and the trivial members are assigned once. The origin is nilpotent, and it is excluded from the scaled idempotents by $\tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}$ and from the scaled unipotents by $\alpha\neq0$ together with $u\neq0$. It is therefore nilpotent and not scaled idempotent or scaled unipotent. The identity $e_t$ is idempotent and unipotent; it is excluded from the scaled idempotents by $\tilde\Pi_{\mathrm{id}}\neq e_t$, and it is a unipotent of the unipotent class, hence a scaled unipotent at $\alpha=1$. A scalar multiple $\alpha e_t$ with $\alpha\neq0$ is a scaled unipotent. The apotent definition quantifies over all three shapes without qualifier, the trivial members $0$ and $e_t$ included.

**Remark (the three approaches).** Nilpotency, idempotency and unipotency are not three copies of one notion: each reads the square of the element in a different way. The nilpotent reads $\tilde Q^2=0$, a repeated root at zero; the idempotent reads $\tilde Q^2=\tilde Q$, the pair $\{1,0\}$; the unipotent reads $(\tilde Q-e_t)^2=0$, the repeated pair $\{1,1\}$. Scaling the element does not disturb the first — the nilpotents form a cone — while it moves an idempotent off the pair $\{1,0\}$ and a unipotent off $\{1,1\}$, which is why the two scaled classes are introduced and the nilpotent class is not.

## The Scalar Part of the Shapes

**Lemma (the scalar part and the vector square of a shape).** Let $\tilde Q=Q_te_t+\vec Q$.

(i) If $\tilde Q$ is nilpotent, then $Q_t=0$ and $B^2=0$.

(ii) If $\tilde\Pi_{\mathrm{id}}$ is a non-trivial idempotent, then its scalar part is $\tfrac12$ and $B^2(\tilde\Pi_{\mathrm{id}})=-\tfrac14$.

(iii) If $u$ is unipotent, then its scalar part is $1$ and $B^2(u)=0$.

*Proof.* (i) The square is $\tilde Q^2=(Q_t^2-B^2)e_t+2Q_t\vec Q$. If $\tilde Q^2=0$, then $Q_t\vec Q=0$. If $Q_t\neq0$, then $\vec Q=0$, hence $B^2=0$, hence $Q_t^2=0$, a contradiction. So $Q_t=0$, and then $B^2=0$.

(ii) Write $\tilde\Pi_{\mathrm{id}}=p e_t+\vec\Pi$. The equation $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$ gives $(p^2-B^2)e_t+2p\vec\Pi=pe_t+\vec\Pi$. If $\vec\Pi=0$, then $p^2=p$, so $p\in\{0,1\}$ and $\tilde\Pi_{\mathrm{id}}\in\{0,e_t\}$, a contradiction. Hence $\vec\Pi\neq0$, and the vector part gives $2p=1$, that is $p=\tfrac12$. The scalar part then gives $\tfrac14-B^2=\tfrac12$, that is $B^2=-\tfrac14$.

(iii) Put $n=u-e_t$. Then $n^2=0$, so $n$ is nilpotent and by (i) $n_t=0$ and $B^2(n)=0$. Hence $u_t=1$ and $B^2(u)=B^2(n)=0$.

**Corollary (the coefficient of a scaled shape).** If $\tilde Q=\alpha\tilde\Pi_{\mathrm{id}}$ is a scaled idempotent, then $Q_t=\alpha/2$ and $B^2(\tilde Q)=-\alpha^2/4$, so $\alpha=2Q_t$. If $\tilde Q=\alpha u$ is a scaled unipotent, then $Q_t=\alpha$ and $B^2(\tilde Q)=0$, so $\alpha=Q_t$.

*Proof.* Scale the values of the lemma by $\alpha$ and $\alpha^2$ respectively.

## The Potency of Each Stratum

Recall the four strata $\Sigma_{11}=\{N\neq0,\ B^2\neq0\}$, $\Sigma_{10}=\{N\neq0,\ B^2=0\}$, $\Sigma_{01}=\{N=0,\ B^2\neq0\}$ and $\Sigma_{00}=\{N=0,\ B^2=0\}$; they are disjoint and exhaust $\mathbb{B}$.

**Theorem (the potency of each stratum).** Let $\tilde Q\in\mathbb{B}$. Then

(a) $\tilde Q\in\Sigma_{11}$ if and only if $\tilde Q$ is apotent;

(b) $\tilde Q\in\Sigma_{10}$ if and only if $\tilde Q$ is a scaled unipotent;

(c) $\tilde Q\in\Sigma_{01}$ if and only if $\tilde Q$ is a scaled idempotent;

(d) $\tilde Q\in\Sigma_{00}$ if and only if $\tilde Q$ is nilpotent.

In particular every element of each stratum has exactly one potency.

*Proof.*

**(d).** If $\tilde Q\in\Sigma_{00}$, then $N=0$ and $B^2=0$, so $Q_t^2=N-B^2=0$, hence $Q_t=0$ and $\tilde Q^2=-B^2e_t=0$. Thus $\tilde Q$ is nilpotent. Conversely, if $\tilde Q$ is nilpotent, then by Lemma (i) $Q_t=0$ and $B^2=0$, so $N=Q_t^2+B^2=0$ and $\tilde Q\in\Sigma_{00}$.

**(c).** If $\tilde Q\in\Sigma_{01}$, then $N=0$ and $B^2\neq0$, so $Q_t^2=-B^2\neq0$ and $Q_t\neq0$. The Cayley--Hamilton identity of the characteristic polynomial $X^2-2Q_tX+N$ is

$$
\tilde Q^2=2Q_t\tilde Q-Ne_t=2Q_t\tilde Q .
$$

Put $\tilde\Pi_{\mathrm{id}}=\tilde Q/(2Q_t)$. Then $\tilde\Pi_{\mathrm{id}}^2=\tilde Q^2/(4Q_t^2)=\tilde Q/(2Q_t)=\tilde\Pi_{\mathrm{id}}$, and its scalar part is $\tfrac12$, so $\tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}$. Thus $\tilde Q=(2Q_t)\tilde\Pi_{\mathrm{id}}$ is a scaled idempotent. Conversely, if $\tilde Q=\alpha\tilde\Pi_{\mathrm{id}}$ with $\alpha\neq0$ and $\tilde\Pi_{\mathrm{id}}$ a non-trivial idempotent, then by Lemma (ii) the scalar part of $\tilde Q$ is $\alpha/2$ and $B^2(\tilde Q)=\alpha^2(-1/4)\neq0$; hence $N(\tilde Q)=(\alpha/2)^2-\alpha^2/4=0$, so $\tilde Q\in\Sigma_{01}$.

**(b).** If $\tilde Q\in\Sigma_{10}$, then $N\neq0$ and $B^2=0$, so $Q_t^2=N\neq0$ and $Q_t\neq0$. Write $\tilde Q=Q_te_t+\vec Q$; then $\vec Q^2=-B^2e_t=0$. Put $u=\tilde Q/Q_t=e_t+\vec Q/Q_t$. Then $u-e_t=\vec Q/Q_t$ has square $\vec Q^2/Q_t^2=0$, so $u$ is unipotent and $\tilde Q=Q_tu$ is a scaled unipotent. Conversely, if $\tilde Q=\alpha u$ with $\alpha\neq0$ and $u$ unipotent, then by Lemma (iii) the scalar part of $\tilde Q$ is $\alpha$ and $B^2(\tilde Q)=\alpha^2B^2(u)=0$; hence $N(\tilde Q)=\alpha^2\neq0$, so $\tilde Q\in\Sigma_{10}$.

**(a).** By (b), (c) and (d), every element of $\Sigma_{10}$, $\Sigma_{01}$ and $\Sigma_{00}$ is a non-zero multiple of a shape (a unipotent, an idempotent, a nilpotent), so it is potent and not apotent. If $\tilde Q\in\Sigma_{11}$, no non-zero multiple of $\tilde Q$ can lie in $\Sigma_{10}$, $\Sigma_{01}$ or $\Sigma_{00}$: multiplication by a non-zero scalar $\alpha$ multiplies $N$ and $B^2$ by $\alpha^2$, so it preserves both predicates, and every shape lies in one of those three strata by (b), (c), (d). Hence no non-zero multiple of $\tilde Q$ is nilpotent, idempotent or unipotent, and $\tilde Q$ is apotent. Conversely, if $\tilde Q$ is apotent, then it is not nilpotent, not a scaled idempotent and not a scaled unipotent, so by (b), (c), (d) it lies in none of $\Sigma_{10}$, $\Sigma_{01}$, $\Sigma_{00}$, hence in $\Sigma_{11}$. $\square$

**Corollary (the partition by potency).** The potency classes are disjoint and exhaust the algebra:

$$
\mathbb{B}=\{\text{apotent}\}\ \sqcup\ \{\text{scaled unipotent}\}\ \sqcup\ \{\text{scaled idempotent}\}\ \sqcup\ \{\text{nilpotent}\},
$$

with the classes equal to $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$ and $\Sigma_{00}$ respectively.

*Proof.* The strata are disjoint and exhaust $\mathbb{B}$, and the theorem identifies each class with one stratum.

**Corollary (every element has exactly one potency class).** For every $\tilde Q\in\mathbb{B}$, exactly one of apotent, scaled idempotent, scaled unipotent or nilpotent holds.

*Proof.* Immediate from the theorem and the partition of $\mathbb{B}$ into the four strata.

## The Rescaling Scalar on Each Stratum

The scalar at which a multiple of the element equals its shape is read off the element. On the two strata of scaled shapes it is unique:

| stratum | element | rescaling scalar $\alpha^{-1}$ | coefficient $\alpha$ |
|---|---|---|---|
| $\Sigma_{10}$ | $\tilde Q=Q_tu$ | $1/Q_t$ | $Q_t$ |
| $\Sigma_{01}$ | $\tilde Q=(2Q_t)\tilde\Pi_{\mathrm{id}}$ | $1/(2Q_t)$ | $2Q_t$ |
| $\Sigma_{00}$ | $\tilde Q$ nilpotent | every $\alpha^{-1}\in\mathbb{C}^\times$ | every $\alpha\in\mathbb{C}^\times$ |
| $\Sigma_{11}$ | apotent | none | none |

On $\Sigma_{10}$ one has $\alpha=Q_t\neq0$; on $\Sigma_{01}$ one has $\alpha=2Q_t\neq0$, twice the scalar part. On $\Sigma_{00}$ every non-zero scalar is a rescaling scalar because the stratum is a cone, and no coefficient is distinguished. On $\Sigma_{11}$ there is no rescaling scalar, by the apotent definition.

## Summary

The shapes of the biquaternion algebra are the nilpotents ($\tilde Q^2=0$), the idempotents ($\tilde Q^2=\tilde Q$) and the unipotents ($(\tilde Q-e_t)^2=0$). An element is potent when some non-zero multiple of it is one of them, that is, when it is a scaled idempotent, a scaled unipotent or a nilpotent; it is apotent when no multiple is.

Applied to the four strata: the elements of $\Sigma_{11}$ are apotent, the elements of $\Sigma_{10}$ are scaled unipotent, the elements of $\Sigma_{01}$ are scaled idempotent, and the elements of $\Sigma_{00}$ are nilpotent. The four classes are disjoint and exhaust $\mathbb{B}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde Q^2=0$ | nilpotent |
| $\tilde Q=\alpha\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}}$, $\tilde\Pi_{\mathrm{id}}\notin\{0,e_t\}$ | scaled idempotent |
| $\tilde Q=\alpha u$, $(u-e_t)^2=0$ | scaled unipotent |
| no non-zero scalar multiple is a shape | apotent |
| $\alpha$ | coefficient of the shape in the element |
| $\alpha^{-1}$ | rescaling scalar |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | apotent, scaled unipotent, scaled idempotent, nilpotent classes |

## Further Reading

- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two conditions, the two cones and the four strata.
- [The Regular Radial Stratum: Apotent Elements](the-regular-radial-stratum-apotent-elements.html), for the apotent stratum $\Sigma_{11}$.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the scaled unipotent stratum $\Sigma_{10}$.
- [The Non-Regular Radial Stratum: Scaled Idempotent Elements](the-non-regular-radial-stratum-scaled-idempotent-elements.html), for the scaled idempotent stratum $\Sigma_{01}$.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the nilpotent stratum $\Sigma_{00}$.
- [Regularity and Non-Regularity in the Biquaternion Algebra](regularity-and-non-regularity-in-the-biquaternion-algebra.html), for the norm and the null cone.
- [The Spectrum](the-spectrum-of-a-biquaternion.html), for the discriminant and the non-radial cone.
- [Relations between the N Norm and the Regular and Radial Strata](relations-between-the-n-norm-and-the-regular-and-radial-strata.html), for the comparison of the two conditions and the fine chain of invariants.
- [The Square Roots of Zero and the Nilpotents of the Biquaternion Algebra](the-square-roots-of-zero-and-the-nilpotents-of-the-biquaternion-algebra.html), for the nilpotent shape.
- [The Square Roots of One and the Idempotents of the Biquaternion Algebra](the-square-roots-of-one-and-the-idempotents-of-the-biquaternion-algebra.html), for the idempotent shape.
- [The Product of Two Unipotent Elements and Its Spectrum](the-product-of-two-unipotent-elements-and-its-spectrum.html), for the unipotent shape.
