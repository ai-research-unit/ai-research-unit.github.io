# __The Dual-Quaternion Double Cover of $SE(3)$__

## Introduction

The unit dual quaternions form the universal cover of the rigid-motion group $SE(3)$. This article states the covering map, its kernel, the local sections and the relation with the spin cover of $SO(3)$.

## The Covering

**Theorem.** The map
$$
\Psi:\mathrm{UDQ}\to SE(3),\qquad q\mapsto\bigl(p\mapsto q(1+\varepsilon p)q^\dagger-1\bigr)/\varepsilon
$$
is a surjective Lie-group homomorphism with kernel $\{\pm1\}$. It is a two-sheeted covering, and $\mathrm{UDQ}\cong S^3\times\mathbb{R}^3$ is simply connected.

*Proof.* Surjectivity and the kernel are proved in *The Unit Dual Quaternions and the Group of Invertibles*; the manifold $S^3\times\mathbb{R}^3$ is simply connected because $S^3$ is simply connected. A covering with kernel of order two and simply connected total space is the universal cover.

**Corollary.** Every rigid motion has exactly two unit dual quaternion representatives, $q$ and $-q$; a path in $SE(3)$ lifts to a path in $\mathrm{UDQ}$ after choosing the initial sign.

*Proof.* The fibers of a two-sheeted cover have two points; path lifting is the covering property.

## Comparison with the Spin Cover

**Proposition.** The projection $\mathrm{UDQ}\to SO(3)$, $q_0+\varepsilon q_1\mapsto q_0$, is the composition of $\Psi$ with the projection $SE(3)\to SO(3)$; restricted to the subgroup $\{q_1=0,\ \langle q_0\rangle=1\}$ it is the spin double cover $S^3\to SO(3)$.

*Proof.* The rotation part of $\Psi(q)$ is $p\mapsto q_0p q_0^{-1}$, the standard quaternion rotation map.

## Summary

The unit dual quaternions double-cover $SE(3)$ with kernel $\{\pm1\}$; since $\mathrm{UDQ}\cong S^3\times\mathbb{R}^3$ is simply connected, this is the universal cover. On the subgroup of pure rotations it reduces to the spin cover $S^3\to SO(3)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Psi:\mathrm{UDQ}\to SE(3)$ | Covering map |
| $\{q_1=0,\ \langle q_0\rangle=1\}\cong S^3$ | Rotation subgroup |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
