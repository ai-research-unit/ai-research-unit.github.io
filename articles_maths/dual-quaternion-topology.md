# __Dual-Quaternion Topology__

## Introduction

The dual quaternion algebra as a topological ring has a single closed maximal ideal, an open group of units and two natural strata. This article records the ring operations, the strata and the local structure at the zero divisors.

## The Topological Ring

**Proposition.** With the Euclidean topology of $\mathbb{R}^8$, the dual quaternion algebra $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is a topological ring: addition, multiplication, negation and scalar multiplication are continuous.

*Proof.* In the real coordinates, the product formula $pq=p_0q_0+\varepsilon(p_0q_1+p_1q_0)$ is bilinear, hence continuous; addition is linear and continuous.

**Proposition.** The radical $\varepsilon\mathbb{H}$ is a closed two-sided ideal and a closed subspace of real dimension four; the quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ is a Hausdorff topological division ring.

*Proof.* The ideal is the kernel of the continuous projection $\pi$; a quotient of a topological group by a closed subgroup is Hausdorff. The quotient is the quaternion division algebra with its Euclidean topology.

## The Strata

**Definition.** The algebra is the union of the two subsets
$$
\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times=\{q_0\neq0\},\qquad \varepsilon\mathbb{H}=\{q_0=0\},
$$
the **group of invertibles** and the **radical**.

**Theorem.** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is open in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$, $\varepsilon\mathbb{H}$ is closed, and $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is dense in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; hence the closure of the units is the whole algebra.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is the complement of the closed set $\varepsilon\mathbb{H}$, hence open. Every element $\varepsilon q_1$ is the limit of the units $t+\varepsilon q_1$ as $t\to0^+$, so $\varepsilon\mathbb{H}$ lies in the closure of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$, and $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\varepsilon\mathbb{H}\cup \mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ gives density.

**Corollary.** The set of zero divisors is exactly the closed radical $\varepsilon\mathbb{H}$; the set of non-zero-divisors is the open group of units.

*Proof.* The zero-divisor criterion is $q_0=0$.

## Local Structure at the Zero Divisors

**Proposition.** At $q=\varepsilon q_1\in\varepsilon\mathbb{H}$, every neighbourhood contains units and radical elements; the local ring of the topological ring at the maximal ideal is the ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ itself.

*Proof.* The ring $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ has the unique maximal ideal $\varepsilon\mathbb{H}$; the localization at that ideal is $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ because every element outside the ideal is already invertible.

**Proposition.** The algebra is connected and locally path-connected; the radical and the group of units are connected; the group of units is path-connected.

*Proof.* $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\cong\mathbb{R}^8$ is connected and locally path-connected; the radical is a linear subspace; $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times$ is homeomorphic to $\mathbb{H}^\times\times\mathbb{H}$ via $q_0+\varepsilon q_1\mapsto(q_0,q_0^{-1}q_1)$ and $\mathbb{H}^\times$ is connected because $\mathbb{H}\setminus\{0\}\cong S^3\times(0,\infty)$.

## Summary

$\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is a topological ring with the closed maximal ideal $\varepsilon\mathbb{H}$; the group of units is open and dense, the radical is closed and is the zero-divisor set, and the units are connected and path-connected. The quotient by the radical is the quaternion division ring.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times=\{q_0\neq0\}$ | Open group of units |
| $\varepsilon\mathbb{H}$ | Closed radical |
| $\pi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\mathbb{H}$ | Quotient map |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
