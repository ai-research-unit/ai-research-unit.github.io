# __Introduction to Topology on the Dual Quaternions__

## Introduction

As an eight-dimensional real vector space, the dual quaternion algebra carries the Euclidean topology of $\mathbb{R}^8$. This article sets out the algebra, the radical, the quotient and the convergence, and compares them with the quaternion topology.

## The Topology of the Algebra

**Definition.** The **Euclidean topology** on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is the topology transferred from $\mathbb{R}^8$ by the real coordinates
$$
q=q_0+\varepsilon q_1=(a,v,b,w),\qquad a,b\in\mathbb{R},\ v,w\in\mathbb{R}^3.
$$

**Proposition.** The topology is independent of the chosen real basis; the norm
$$
\|q\|_{\mathbb{R}}^2=|q_0|^2+|q_1|^2
$$
is a Euclidean norm, and the topology is the metric topology of $\|q-r\|_{\mathbb{R}}$.

*Proof.* Any two bases of the eight-dimensional real space give equivalent norms; the displayed norm is the Euclidean norm in the basis $1,e_1,e_2,e_3,\varepsilon,\varepsilon e_1,\varepsilon e_2,\varepsilon e_3$.

**Proposition.** A sequence $q_n=q_{0,n}+\varepsilon q_{1,n}$ converges to $q=q_0+\varepsilon q_1$ if and only if $q_{0,n}\to q_0$ and $q_{1,n}\to q_1$ in $\mathbb{H}$; the topology is the product topology of $\mathbb{H}\times\mathbb{H}$.

*Proof.* The norm satisfies $\|q_n-q\|_{\mathbb{R}}^2=|q_{0,n}-q_0|^2+|q_{1,n}-q_1|^2$.

## The Radical and the Quotient

**Proposition.** The radical $\varepsilon\mathbb{H}=\{q_0=0\}$ is a closed linear subspace of real dimension four; the projection
$$
\pi:\mathbb{C}_{\mathrm{dln}}\mathbb{H}\to\mathbb{H},\qquad q_0+\varepsilon q_1\mapsto q_0
$$
is continuous, open and surjective, and $\mathbb{H}$ carries the quotient topology.

*Proof.* The radical is the kernel of the linear projection; a linear map between finite-dimensional spaces is continuous and open. The quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}$ is $\mathbb{H}$ and the quotient topology of a linear map is the Euclidean topology.

**Proposition.** The subspace topology on $\varepsilon\mathbb{H}$ is the Euclidean topology of $\mathbb{H}$, and the topology on $\mathbb{H}$ is the quaternion topology of $\mathbb{R}^4$.

*Proof.* The inclusion $\varepsilon\mathbb{H}\to \mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is the linear map $q_1\mapsto(0,q_1)$; the identification is the coordinate map.

## Comparison with the Quaternion Topology

**Proposition.** The primary-part projection is a continuous retraction of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ onto the subspace $\mathbb{H}\subset \mathbb{C}_{\mathrm{dln}}\mathbb{H}$; the quaternion topology is the topology of the quotient and of the subspace. The algebra is not homeomorphic to $\mathbb{H}$ because its real dimension is eight.

*Proof.* The map $q_0+\varepsilon q_1\mapsto q_0$ restricts to the identity on $\mathbb{H}$ and is continuous; the dimensions differ.

## Summary

The dual quaternion algebra has the Euclidean topology of $\mathbb{R}^8$ with norm $\|q\|_{\mathbb{R}}^2=|q_0|^2+|q_1|^2$, the product topology of $\mathbb{H}\times\mathbb{H}$. The radical $\varepsilon\mathbb{H}$ is a closed four-dimensional subspace, the quotient is $\mathbb{H}$ with the quaternion topology, and convergence is componentwise.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\|q\|_{\mathbb{R}}^2=|q_0|^2+|q_1|^2$ | Euclidean norm in real coordinates |
| $\varepsilon\mathbb{H}$ | Closed radical |
| $\pi(q)=q_0$ | Primary projection |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
