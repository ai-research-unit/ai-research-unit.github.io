# __The Ideal and the Radical of the Dual-Quaternion Algebra__

## Introduction

The dual quaternion algebra is local: it has one proper nonzero two-sided ideal, the radical $\varepsilon\mathbb{H}$, and its quotient is the division algebra $\mathbb{H}$. This article proves the classification of the ideals and identifies the maximal ideal and the residue algebra.

## Ideals

**Theorem.** The two-sided ideals of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ over $\mathbb{R}$ are
$$
(0),\qquad \varepsilon\mathbb{H},\qquad \mathbb{C}_{\mathrm{dln}}\mathbb{H}.
$$

*Proof.* Let $I$ be a nonzero two-sided ideal and let $q=q_0+\varepsilon q_1\in I$ with $q\neq0$. If $q_0\neq0$, then $q_0$ is invertible in $\mathbb{H}$ and
$$
q_0^{-1}q=1+\varepsilon q_0^{-1}q_1=1+\varepsilon r
$$
lies in $I$. Multiplying by $1-\varepsilon r$ gives $1$, so $I$ is the whole algebra. If $q_0=0$, then $q=\varepsilon q_1\in\varepsilon\mathbb{H}$; if $q_1\neq0$, then for every $h\in\mathbb{H}$,
$$
\varepsilon h=(\varepsilon q_1)\,(q_1^{-1}h)\in I,
$$
so $\varepsilon\mathbb{H}\subset I$; and every element with primary part zero lies in $\varepsilon\mathbb{H}$. Hence $I=\varepsilon\mathbb{H}$. The zero ideal is a case of the same dichotomy.

**Corollary.** The algebra has a unique maximal two-sided ideal, the radical $\varepsilon\mathbb{H}$, and the quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ is a simple artinian ring, indeed a division algebra.

*Proof.* The ideals are linearly ordered and $\varepsilon\mathbb{H}$ is proper, so it is the unique maximal ideal; the quotient is $\mathbb{H}$ by the first isomorphism theorem.

**Corollary (local ring).** An element $q=q_0+\varepsilon q_1$ is invertible exactly when $q_0\neq0$, and the non-units are exactly the elements of $\varepsilon\mathbb{H}$.

*Proof.* If $q_0\neq0$, the element $1+\varepsilon q_0^{-1}q_1$ has inverse $1-\varepsilon q_0^{-1}q_1$, so $q=q_0(1+\varepsilon q_0^{-1}q_1)$ is a product of units. If $q_0=0$, then $q^2=0$ and $q$ is not a unit unless $q=0$; in a local ring the non-units form the maximal ideal, here $\varepsilon\mathbb{H}$.

## The Radical

**Definition.** The **Jacobson radical** of the algebra is the intersection of its maximal two-sided ideals, hence $\varepsilon\mathbb{H}$. It is nilpotent of index two: $(\varepsilon\mathbb{H})^2=0$.

**Proposition.** The radical is $\varepsilon\mathbb{H}=\{q\in\mathbb{C}_{\mathrm{dln}}\mathbb{H}:q^n=0\text{ for some }n\}$, the set of nilpotent elements.

*Proof.* Every $\varepsilon q_1$ has square zero. Conversely if $q=q_0+\varepsilon q_1$ is nilpotent then its image $q_0$ in the quotient $\mathbb{H}$ is nilpotent; $\mathbb{H}$ is a division algebra and has no nonzero nilpotents, so $q_0=0$.

## Summary

The two-sided ideals of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ are $(0)$, $\varepsilon\mathbb{H}$ and the whole algebra; $\varepsilon\mathbb{H}$ is the unique maximal ideal, the Jacobson radical, and the nilradical, with square zero. The quotient is $\mathbb{H}$, and an element is invertible exactly when its primary part is nonzero.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\varepsilon\mathbb{H}$ | Radical, maximal ideal |
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ | Quotient by the radical |
| $q_0$ | Primary part |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- T. Y. Lam, *A First Course in Noncommutative Rings* (Springer, 2001), for local rings, radicals and nilpotents.
