# __The Dual-Quaternion Group of Invertibles as a Topological Group__

## Introduction

The group of invertibles $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is an open subset of $\mathbb{R}^8$ and a topological group. This article states its product structure, its deformation retraction onto the quaternion group, its connected components and the topological group operations.

## The Topological Group

**Theorem.** The group $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times=\{q_0+\varepsilon q_1:q_0\neq0\}$ with the Euclidean topology is a topological group; multiplication and inversion are continuous.

*Proof.* In coordinates, $(q_0,q_1)\mapsto(q_0r_0,q_0r_1+q_1r_0)$ is bilinear and continuous; the inverse
$$
(q_0,q_1)\longmapsto\bigl(q_0^{-1},-q_0^{-1}q_1q_0^{-1}\bigr)
$$
is rational on the open set $q_0\neq0$, hence continuous.

**Proposition.** The map
$$
\Phi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times\longrightarrow\mathbb{H}^\times\times\mathbb{H},\qquad q_0+\varepsilon q_1\longmapsto\bigl(q_0,\;q_0^{-1}q_1\bigr)
$$
is a homeomorphism, and $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is diffeomorphic to $(\mathbb{R}^4\setminus\{0\})\times\mathbb{R}^4$.

*Proof.* The inverse is $(q_0,x)\mapsto q_0+\varepsilon(q_0x)$; both maps are polynomial or rational with nonvanishing denominator, hence smooth. The identification $\mathbb{H}^\times=\mathbb{R}^4\setminus\{0\}$ is the coordinate map.

## Deformation Retraction and Components

**Proposition.** The group $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ deformation retracts onto the subgroup $\{q_1=0,\ q_0\in\mathbb{H}^\times\}$, by
$$
H_t(q_0+\varepsilon q_1)=q_0+\varepsilon((1-t)q_1),\qquad t\in[0,1].
$$
The retraction is through group homomorphisms and the retracted group is $\mathbb{H}^\times$.

*Proof.* $q_0+(1-t)\varepsilon q_1$ has primary part $q_0\neq0$, so it is invertible for all $t$; $H_0$ is the identity, $H_1$ projects onto the primary part, and $H_t$ is multiplicative because the product is bilinear in the dual part.

**Corollary.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is connected and simply connected; it is homotopy equivalent to $\mathbb{H}^\times$, and $\mathbb{H}^\times\cong S^3\times(0,\infty)$ is homotopy equivalent to $S^3$.

*Proof.* $\mathbb{H}^\times$ is connected and simply connected because $S^3$ is simply connected and $\mathbb{R}_{>0}$ is contractible; the deformation retraction preserves homotopy type.

**Proposition.** The group $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ has one connected component; the subgroup of unit dual quaternions is a closed connected subgroup of codimension two.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is the continuous image of the connected space $\mathbb{H}^\times\times\mathbb{H}$ under the homeomorphism above; the unit subgroup is the inverse image of the equations $\langle q_0\rangle=1$, $B(q_0,q_1)=0$, hence closed, and is $S^3\times\mathbb{R}^3$, connected.

## Summary

$\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is a topological group, diffeomorphic to $\mathbb{H}^\times\times\mathbb{H}$, hence connected and simply connected. It deformation retracts onto $\mathbb{H}^\times$ and is homotopy equivalent to $S^3$; the unit dual quaternions form a closed connected six-dimensional subgroup.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ | Group of invertibles |
| $\Phi(q_0+\varepsilon q_1)=(q_0,q_0^{-1}q_1)$ | Product homeomorphism |
| $\mathbb{H}^\times$ | Retract |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
