# __Potency Classes and the Four Strata__

## Introduction

The four strata of regularity and radiality are related to the shape of an element under squaring: nilpotent, idempotent or unipotent. This article defines the potency classes on an algebra with involution, proves the classification where the reduced polynomial is quadratic with constant term the norm, and records the biquaternion and quaternion instances. The biquaternion classification is [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html); the present article states the general version. The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{-}$ is its material sector, $N$ is the algebra norm, and $Z(A)$ is the centre. In the degree-two case the reduced polynomial of $x\in A^{-}$ is $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ with $\nu(x)=N(x)$; its discriminant is $\Delta(x)=\tau(x)^{2}-4N(x)$.

## The Potency Classes

**Definition.** Let $x\in A$.

- $x$ is **nilpotent** when $x^{n}=0$ for some $n\ge1$ (in the degree-two case, $x^{2}=0$).
- $x$ is **idempotent** when $x^{2}=x$, with $x\notin\{0,1\}$ when the trivial idempotents are excluded.
- $x$ is a **scaled idempotent** when $x=\alpha e$ with $\alpha\in Z(A)^{\times}$ and $e$ a non-trivial idempotent.
- $x$ is **unipotent** when $(x-1)^{2}=0$.
- $x$ is a **scaled unipotent** when $x=\alpha u$ with $\alpha\in Z(A)^{\times}$ and $u$ a unipotent.
- $x$ is **apotent** when no non-zero central scalar multiple of $x$ is nilpotent, idempotent or unipotent.

The rescaling scalar $\alpha$ lies in the centre; in the biquaternion algebra the centre is $\mathbb C$, so complex scalars are allowed. The idempotent or unipotent shape itself need not lie in $A^{-}$; the element $x\in A^{-}$ is a central multiple of a shape in $A$.

## The Classification in the Degree-Two Case

**Theorem (strata and potency).** Assume every $x\in A^{-}$ has reduced polynomial $p_x(\eta)=\eta^{2}-\tau(x)\eta+N(x)$ and that $\tau(x)$ lies in the centre and is a central scalar (as in the quaternion, split-quaternion and biquaternion algebras; the split-biquaternion algebra has a quartic reduced polynomial (its norm is still quadratic) and is not in this list). Then, with the four strata of [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html) defined by $N$ and $\Delta=\tau^{2}-4N$:

- (a) $x\in\Sigma_{11}$ (regular radial) if and only if $x$ is apotent.
- (b) $x\in\Sigma_{10}$ (regular non-radial) if and only if $x$ is a scaled unipotent.
- (c) $x\in\Sigma_{01}$ (non-regular radial) if and only if $x$ is a scaled idempotent.
- (d) $x\in\Sigma_{00}$ (non-regular non-radial) if and only if $x$ is nilpotent.

*Proof.* Write $p_x(\eta)=\eta^{2}-\tau\eta+N$.
- If $N=0$ and $\tau=0$, then $p_x(\eta)=\eta^{2}$ and $x^{2}=0$; conversely $x^{2}=0$ gives $N=0$ and $\tau=0$ (the constant term and the linear coefficient vanish). This is (d).
- If $N=0$ and $\tau\neq0$, then $x^{2}=\tau x$, so $e=\tau^{-1}x$ satisfies $e^{2}=e$. Since $\tau\in Z(A)^{\times}$ (central and non-zero), $x=\tau e$ is a scaled idempotent; conversely a scaled idempotent has $N=0$ and $\tau\neq0$ after computing the reduced polynomial of $\alpha e$. This is (c).
- If $N\neq0$ and $\Delta=\tau^{2}-4N=0$, then $p_x(\eta)=(\eta-\tau/2)^{2}$, so $(x-\tau/2)^{2}=0$. Put $u=1+2\tau^{-1}(x-\tau/2)$; then $(u-1)^{2}=0$, so $u$ is unipotent and $x=(\tau/2)u$ is a scaled unipotent. Conversely a scaled unipotent has $N\neq0$ and $\Delta=0$. This is (b).
- If $N\neq0$ and $\Delta\neq0$, the two roots of $p_x$ are distinct and neither is $0$ (their product is $N\neq0$). No non-zero central multiple can have the root pair $\{0,1\}$ (which would give a scaled idempotent) or a repeated root (which would give a scaled unipotent or a nilpotent). Thus $x$ is apotent; the converse follows from the exhaustion of the other three classes. This is (a). $\square$

**Remark (hypotheses).** The theorem uses the identification of the constant term of the reduced polynomial with $N$ and the centrality of $\tau$; both hold in the quadratic algebras of the list. In a general algebra with a non-quadratic reduced polynomial the four strata and the potency classes need not coincide, and the classification is not asserted.

## Consequences

**Corollary (no material idempotent).** $A^{-}$ contains no non-zero idempotent.

*Proof.* If $e\in A^{-}$ and $e^{2}=e$, then $\sigma(e)=\sigma(e^{2})=\sigma(e)^{2}=(-e)^{2}=e^{2}=e$, while $\sigma(e)=-e$; hence $e=0$. This is [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html), §*Idempotents and Nilpotents*. $\square$

Thus the scaled idempotents of $\Sigma_{01}$ are not idempotents in $A^{-}$; they are central multiples of idempotents in $A$. For example in $\mathbb B_\Phi$ a non-regular radial element $\tilde Q$ has $Q_t\neq0$ and $e=\tilde Q/(2Q_t)$ is an idempotent of $\mathbb B$ with $e\notin\mathbb B_\Phi$ when $\mathrm{Im}(Q_t)\neq0$.

**Nilpotents.** In the biquaternion material sector $\Sigma_{00}=\{0\}$, so the only nilpotent is $0$ and the nilpotent class is trivial; in an algebra where $A^{-}$ contains a non-zero square-zero element (the symplectic $M_2(\mathbb R)$ example), $\Sigma_{00}$ is non-trivial. The general statement is the theorem above; the non-emptiness of each class is a property of the instance.

## The Biquaternion Table

For $A=\mathbb B$, $\sigma={}^{*}$ and $\tilde Q\in\mathbb B_\Phi$,
$$
N(\tilde Q)=-q'_t{}^2+|\vec q|^{2},\qquad \Delta(\tilde Q)=-4B^{2}=-4|\vec q|^{2},
$$
and the classification reads:

| stratum | conditions | potency |
| --- | --- | --- |
| $\Sigma_{11}$ | $N\neq0$, $|\vec q|\neq0$ | apotent |
| $\Sigma_{10}$ | $N\neq0$, $\vec q=0$ | scaled unipotent |
| $\Sigma_{01}$ | $N=0$, $\vec q\neq0$ | scaled idempotent |
| $\Sigma_{00}$ | $N=0$, $\vec q=0$ | nilpotent (only $0$) |

This is the general classification with $\Delta=-4B^{2}$; the detailed biquaternion computation is [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html).

## Summary

The potency classes are nilpotent, idempotent, scaled idempotent, unipotent, scaled unipotent and apotent. In the degree-two case where the reduced polynomial is $\eta^{2}-\tau\eta+N$ with central $\tau$, the four strata are exactly the potency classes: $\Sigma_{11}$ apotent, $\Sigma_{10}$ scaled unipotent, $\Sigma_{01}$ scaled idempotent, $\Sigma_{00}$ nilpotent. The material sector contains no non-zero idempotent in any algebra with involution; scalar multiples of idempotents may lie in it. The biquaternion table is the instance with $\Delta=-4B^{2}$ and $\Sigma_{00}=\{0\}$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| nilpotent | $x^{n}=0$ |
| idempotent | $x^{2}=x$ |
| scaled idempotent | central multiple of an idempotent |
| unipotent | $(x-1)^{2}=0$ |
| apotent | no non-zero central multiple is a nilpotent, idempotent or unipotent |
| $\Sigma_{ij}$ | the four strata |

## Further Reading

- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The four strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The biquaternion classification.
- [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). Idempotents and nilpotents in $A^{-}$.
- [The Squaring Map and its Singularities](the-squaring-map-and-its-singularities.html). The map $x\mapsto x^{2}$.
