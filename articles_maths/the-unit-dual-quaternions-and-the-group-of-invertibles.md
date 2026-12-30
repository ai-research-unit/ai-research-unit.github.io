# __The Unit Dual Quaternions and the Group of Invertibles__

## Introduction

The invertible elements of the dual quaternion algebra form a group of real dimension eight; the unit dual quaternions form a subgroup of dimension six that double-covers the rigid-motion group $SE(3)$. This article states both groups and their relation.

## The Group of Invertibles

**Theorem.** The group of invertibles of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}=\{q_0+\varepsilon q_1:q_0\neq0\},
$$
an open subset of $\mathbb{R}^8$, hence a Lie group of dimension eight.

*Proof.* The invertibility criterion is $q_0\neq0$; the set $\{q_0\neq0\}=\mathbb{H}\setminus\{0\}\times\mathbb{H}$ is open in $\mathbb{R}^8$. Multiplication and inversion are rational maps in the coordinates, hence smooth.

**Proposition (the reduction).** The map
$$
\pi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}\to\mathbb{H}^{\times},\qquad q_0+\varepsilon q_1\mapsto q_0
$$
is a surjective group homomorphism with kernel
$$
1+\varepsilon\mathbb{H}=\{1+\varepsilon q_1\},
$$
a normal subgroup isomorphic as a group to $(\mathbb{H},+)$.

*Proof.* The primary part of a product is the product of the primary parts, and $q_0=1$ for an element with primary part one. The inverse of $1+\varepsilon q_1$ is $1-\varepsilon q_1$, so the kernel is the additive group of $\mathbb{H}$. The kernel is normal because $1+\varepsilon\mathbb{H}=\ker\pi$.

**Corollary.** There is a split short exact sequence
$$
1\to(\mathbb{H},+)\to\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}\to\mathbb{H}^{\times}\to1,
$$
and as a manifold the group is $\mathbb{H}^{\times}\times\mathbb{H}\cong(\mathbb{R}^4\setminus\{0\})\times\mathbb{R}^4$.

## The Unit Dual Quaternions

**Definition.** The group of **unit dual quaternions** is
$$
\mathrm{UDQ}=\{q:\langle q_0\rangle=1,\;B(q_0,q_1)=0\}.
$$

**Theorem.** $\mathrm{UDQ}$ is a closed subgroup of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}$, a Lie group of dimension six, diffeomorphic to $S^3\times\mathbb{R}^3$.

*Proof.* The conditions are two real equations, one on $q_0\in S^3\subset\mathbb{R}^4$ and one linear in $q_1$ orthogonal to $q_0$; the solution set is $S^3$ times the three-dimensional orthogonal complement of $q_0$ in $\mathbb{H}$, which is $\mathbb{R}^3$; hence $S^3\times\mathbb{R}^3$, dimension six. It is a subgroup because the norm is multiplicative and the dual part of a product of units has zero scalar part.

**Proposition (the action on space).** The map
$$
\Psi:\mathrm{UDQ}\to SE(3),\qquad q\mapsto\bigl(P\mapsto qPq^\dagger\bigr),
$$
for $P=1+\varepsilon p$ with $p\in\mathbb{R}^3$, is a surjective group homomorphism with kernel $\{\pm1\}$.

*Proof.* For a unit $q=q_0+\varepsilon q_1$ and $P=1+\varepsilon p$,
$$
qPq^\dagger=1+\varepsilon(q_0p q_0^{-1}+2q_1\bar q_0).
$$
The primary part $q_0$ acts by rotation; the dual part gives the translation. The kernel consists of the $q$ acting trivially on every $P$, namely $q_0=\pm1$ and $q_1=0$, hence $\{\pm1\}$. Surjectivity holds because every rotation is $q_0p q_0^{-1}$ and the translation is achieved by choosing $q_1$ accordingly.

**Corollary.** $\mathrm{UDQ}$ is the two-sheeted covering group of $SE(3)$, and since $S^3\times\mathbb{R}^3$ is simply connected it is the universal cover, with deck group $\{\pm1\}$.

## Summary

The invertibles $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}$ form an eight-dimensional Lie group with the split exact sequence $1\to(\mathbb{H},+)\to\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}\to\mathbb{H}^{\times}\to1$. The unit dual quaternions form the six-dimensional subgroup $S^3\times\mathbb{R}^3$ and double-cover $SE(3)$ with kernel $\{\pm1\}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^{\times}$ | Group of invertibles, dimension $8$ |
| $1+\varepsilon\mathbb{H}$ | Kernel of reduction to $\mathbb{H}^{\times}$ |
| $\mathrm{UDQ}$ | Group of unit dual quaternions, dimension $6$ |
| $SE(3)$ | Rigid-motion group |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Ladislav Kavan, Steven Collins, Jiří Žára and Carol O'Sullivan, *Dual quaternions for rigid transformation blending* (2006).
