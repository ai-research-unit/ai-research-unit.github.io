# __Dual-Quaternion Metrics__

## Introduction

The dual quaternion algebra carries the Euclidean metric of $\mathbb{R}^8$, the degenerate metric from the scalar part of the dual-number norm, and left-invariant metrics on the group of invertibles. This article distinguishes the positive definite metrics from the pseudo-metrics vanishing on the radical.

## The Euclidean Metric

**Definition.** The **Euclidean metric** on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ is
$$
d_{\mathrm{E}}(p,q)=\|p-q\|_{\mathbb{R}}=\sqrt{|p_0-q_0|^2+|p_1-q_1|^2}.
$$

**Proposition.** $d_{\mathrm{E}}$ is a complete metric, invariant under the central scalar addition and under the action of the unit quaternions by left and right multiplication; it is not bi-invariant under the full group of invertibles.

*Proof.* $\mathbb{R}^8$ with the Euclidean metric is complete; multiplication by a unit quaternion is an orthogonal transformation of $\mathbb{H}$; multiplication by a non-unit scales the norm.

## The Dual-Number Norm and Its Modulus

**Definition.** The **modulus** of $q$ is
$$
|q|_0=\sqrt{\langle q_0\rangle}=|q_0|,
$$
the positive square root of the scalar part of the dual-number norm.

**Proposition.** The function $d_0(p,q)=|(p-q)_0|$ is a pseudo-metric on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; its kernel is the radical $\varepsilon\mathbb{H}$, and the quotient metric on $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\varepsilon\mathbb{H}\cong\mathbb{H}$ is the quaternion Euclidean metric.

*Proof.* $(p-q)_0$ is the difference of the primary parts and $|\cdot|$ is a metric on $\mathbb{H}$; $d_0=0$ iff the primary parts agree, that is $p-q\in\varepsilon\mathbb{H}$.

**Definition.** The **dual-number distance** is the function
$$
d_{\mathrm{dln}}(p,q)=\sqrt{\langle p-q\rangle}
=\sqrt{\langle (p-q)_0\rangle}
+\varepsilon\frac{B((p-q)_0,(p-q)_1)}{\sqrt{\langle (p-q)_0\rangle}},
$$
defined when $(p-q)_0\neq0$.

**Proposition.** $d_{\mathrm{dln}}$ is a dual-number-valued version of $d_0$; its scalar part is $d_0$ and it is undefined on pairs whose difference lies in the radical.

*Proof.* This is the square root of $\langle q\rangle$ from *Dual-Quaternion Norm and Invertibility*, and its real part is the positive square root of $\langle q_0\rangle$.

## Left-Invariant Metrics on the Group of Invertibles

**Definition.** Take an inner product $g_1$ on $T_1\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times=\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; the **left-invariant metric** is
$$
g_p(v,w)=g_1(p^{-1}v,p^{-1}w),\qquad p\in \mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times,\ v,w\in T_p(\mathbb{C}_{\mathrm{dln}}\mathbb{H}^\times).
$$

**Proposition.** $g_p$ is well defined, positive definite and left-invariant; it is not right-invariant in general, and its restriction to the subgroup of unit dual quaternions is a left-invariant Riemannian metric.

*Proof.* Left translation by $a$ has derivative $v\mapsto av$, so
$g_{ap}(av,aw)=g_1(p^{-1}a^{-1}av,p^{-1}a^{-1}aw)=g_p(v,w)$.
Right translation does not cancel the left factor $p^{-1}$, and non-commutativity obstructs right invariance. The restriction to $\mathrm{UDQ}$ is positive definite because $\mathrm{UDQ}$ is a submanifold.

## Summary

The Euclidean metric $d_{\mathrm{E}}$ is complete and positive definite; the modulus $|(p-q)_0|$ gives a pseudo-metric with kernel the radical $\varepsilon\mathbb{H}$ and quotient metric the quaternion metric. The dual-number distance is defined away from the radical, and the group of invertibles carries left-invariant but not right-invariant Riemannian metrics.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $d_{\mathrm{E}}$ | Euclidean metric on $\mathbb{R}^8$ |
| $d_0(p,q)=|(p-q)_0|$ | Pseudo-metric, kernel $\varepsilon\mathbb{H}$ |
| $d_{\mathrm{dln}}$ | Dual-number distance |
| $g_p$ | Left-invariant metric |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
