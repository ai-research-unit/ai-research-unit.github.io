# __The Dual-Quaternion Unit Sphere and the Rigid-Motion Group__

## Introduction

The unit dual quaternions form a six-dimensional manifold diffeomorphic to $S^3\times\mathbb{R}^3$ and double-cover the rigid-motion group $SE(3)$. This article states the manifold structure, the covering and the quotient by sign.

## The Unit Sphere

**Definition.** The **unit dual-quaternion sphere** is
$$
\mathrm{UDQ}=\{q=q_0+\varepsilon q_1:\langle q_0\rangle=1,\ B(q_0,q_1)=0\}.
$$

**Theorem.** $\mathrm{UDQ}$ is a closed embedded submanifold of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\cong\mathbb{R}^8$ of dimension six, diffeomorphic to $S^3\times\mathbb{R}^3$.

*Proof.* The equation $\langle q_0\rangle=1$ restricts $q_0$ to the unit sphere $S^3\subset\mathbb{H}$. For $q_0\in S^3$, write $q_1=q_0x$ with $x=\bar q_0q_1\in\mathbb{H}$. The condition $B(q_0,q_1)=\operatorname{Sc}(\bar q_0q_1)=\operatorname{Sc}(x)=0$ says that $x$ is a pure imaginary quaternion, so $x\in\operatorname{Im}\mathbb{H}\cong\mathbb{R}^3$. The map $(q_0,x)\mapsto q_0+\varepsilon q_0x$ is a diffeomorphism $S^3\times\mathbb{R}^3\to\mathrm{UDQ}$, with inverse $q\mapsto(q_0,\bar q_0q_1)$.

**Corollary.** $\mathrm{UDQ}$ is connected, simply connected and non-compact; it is a topological group under multiplication.

*Proof.* $S^3\times\mathbb{R}^3$ is connected and simply connected, non-compact because of $\mathbb{R}^3$; the product of units is a unit and the inverse of a unit is $q^c$, continuous.

## The Covering of $SE(3)$

**Proposition.** The action
$$
\Psi:\mathrm{UDQ}\to SE(3),\qquad q\longmapsto\bigl(p\mapsto q(1+\varepsilon p)q^\dagger-1\bigr)/\varepsilon
$$
is a surjective group homomorphism with kernel $\{\pm1\}$, hence a two-sheeted covering.

*Proof.* The homomorphism and surjectivity are computed in *The Unit Dual Quaternions and the Group of Invertibles*: the rotation is $p\mapsto q_0pq_0^{-1}$ and the translation is $2q_1\bar q_0$; the two choices $q$ and $-q$ give the same action.

**Corollary.** $\mathrm{UDQ}$ is the universal cover of $SE(3)$ and the quotient by the sign is $SE(3)\cong\mathrm{UDQ}/\{\pm1\}$.

*Proof.* $\mathrm{UDQ}$ is simply connected, so the two-sheeted cover is universal; the quotient by the kernel of the action is the image.

## The Quotient by Sign

**Proposition.** The involution $q\mapsto -q$ is free on $\mathrm{UDQ}$ and the quotient is the manifold $SE(3)$ of dimension six; the quotient map is the covering projection of degree two.

*Proof.* $-q=q$ would imply $q=0$, impossible for a unit; the quotient of a manifold by a free finite group action is a manifold and the map is a covering.

## Summary

The unit dual quaternions form the six-dimensional manifold $S^3\times\mathbb{R}^3$, a connected simply connected topological group; they double-cover $SE(3)$ with kernel $\{\pm1\}$ and are its universal cover. The quotient by the sign is the rigid-motion group.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathrm{UDQ}\cong S^3\times\mathbb{R}^3$ | Unit dual-quaternion sphere |
| $\Psi:\mathrm{UDQ}\to SE(3)$ | Two-sheeted covering |
| $\{\pm1\}$ | Kernel and deck group |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
