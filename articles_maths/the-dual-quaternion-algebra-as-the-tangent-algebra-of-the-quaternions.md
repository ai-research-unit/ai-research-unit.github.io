# __The Dual-Quaternion Algebra as the Tangent Algebra of the Quaternions__

## Introduction

The dual numbers $\mathbb{R}[\varepsilon]/(\varepsilon^2)$ describe first-order displacements, so $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is the algebra of first-order jets on the quaternions: a base point and a tangent vector. This article makes the identification, the semidirect product and the derivative reading of identities.

## The First-Order Identification

**Definition.** A first-order jet at $q_0\in\mathbb{H}$ is a pair $(q_0,q_1)$ representing the curve $q(t)=q_0+tq_1+o(t)$; the algebra of first-order jets is $\mathbb{H}[\varepsilon]/(\varepsilon^2)$ with $\varepsilon$ the nilpotent parameter.

**Theorem.** The map
$$
q_0+\varepsilon q_1\longmapsto (q_0,q_1)\in\mathbb{H}\times\mathbb{H}
$$
is a bijection between $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and the space of first-order jets on $\mathbb{H}$; the pair is the value and the tangent vector.

*Proof.* The algebra $\mathbb{H}[\varepsilon]/(\varepsilon^2)$ consists of pairs modulo the relation $\varepsilon^2=0$; the pairing is unique because the basis $1,\varepsilon$ is free over $\mathbb{H}$.

**Proposition.** The tangent bundle of $\mathbb{H}$ at the identity is the vector space $\mathbb{H}$ of tangent vectors; the first-order jet algebra is the algebra of functions on the trivial tangent bundle $\mathbb{H}\times\mathbb{H}$ of the manifold $\mathbb{H}$.

*Proof.* $\mathbb{H}$ is a real vector space, so its tangent bundle is trivial $T\mathbb{H}\cong\mathbb{H}\times\mathbb{H}$; the jet at $q_0$ is the tangent vector $q_1$.

## The Semidirect Product

**Theorem.** Under the pairing, the product becomes
$$
(q_0,q_1)(r_0,r_1)=(q_0r_0,\;q_0r_1+q_1r_0),
$$
the semidirect product of the base $\mathbb{H}$ and the tangent module $\mathbb{H}$ with the left and right action.

*Proof.* Expand $(q_0+\varepsilon q_1)(r_0+\varepsilon r_1)$ using $\varepsilon^2=0$.

**Corollary.** For invertible $q_0$ the tangent coordinate is $v=q_0^{-1}q_1$; the product in the trivialisation is determined by the exact untrivialised formula
$$
(q_0,q_1)(r_0,r_1)=(q_0r_0,\;q_0r_1+q_1r_0),
$$
and the dual part of the product is the tangent vector of the product curve.

*Proof.* Substitute $q_1=q_0v$, $r_1=r_0w$ and expand; the formula above is exact.

## Identities as Value and Derivative

**Proposition.** Every identity $F(p,q)=0$ in the dual quaternion algebra, written for $p=p_0+\varepsilon p_1$, $q=q_0+\varepsilon q_1$, is equivalent to the pair
$$
F_0(p_0,q_0)=0,\qquad \mathrm{d}F_{(p_0,q_0)}(p_1,q_1)=0,
$$
the value and the derivative of the identity.

*Proof.* The identity is the vanishing of the primary and dual parts of $F$; the primary part is $F_0$, and the dual part is the derivative in the directions $(p_1,q_1)$.

**Example.** The identity $q q^{-1}=1$ gives the value $q_0q_0^{-1}=1$ and the derivative equation
$$
q_0x_1+q_1q_0^{-1}=0,
\qquad x_1=-q_0^{-1}q_1q_0^{-1},
$$
which gives $q^{-1}=q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1}$.

*Proof.* Expand $q x=1$ with $x=x_0+\varepsilon x_1$ and compare parts; $x_0=q_0^{-1}$ and $q_0x_1+q_1x_0=0$ give the dual part.

## Summary

$\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$ is the first-order jet algebra on $\mathbb{H}$, with $q_0+\varepsilon q_1$ the value and tangent vector; the product is the semidirect product $(q_0,q_1)(r_0,r_1)=(q_0r_0,q_0r_1+q_1r_0)$. Every dual-quaternion identity is a pair consisting of a quaternion identity and its derivative.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q_0+\varepsilon q_1\leftrightarrow(q_0,q_1)$ | Value and tangent vector |
| $(q_0,q_1)(r_0,r_1)=(q_0r_0,q_0r_1+q_1r_0)$ | Semidirect product |
| $F_0=0$, $\mathrm{d}F=0$ | Value and derivative of an identity |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
