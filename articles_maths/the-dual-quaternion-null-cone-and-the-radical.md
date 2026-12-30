# __The Dual-Quaternion Null Cone and the Radical__

## Introduction

The null set of the norm of the dual quaternion algebra is the radical. This article proves the identification and records the geometry of the null set and its complement.

## The Null Cone

**Definition.** The **null cone** of the dual quaternion algebra is
$$
\mathcal{N}=\{q\in\mathbb{C}_{\mathrm{dln}}\mathbb{H}:\langle q\rangle=0\}.
$$

**Theorem.** $\mathcal{N}=\varepsilon\mathbb{H}$. Its dimension is four, it is a linear subspace, and it is the radical of the algebra.

*Proof.* $\langle q\rangle=\langle q_0\rangle+\varepsilon\,2B(q_0,q_1)$. This is zero iff $\langle q_0\rangle=0$ and $B(q_0,q_1)=0$. Since $\mathbb{H}$ is a division algebra and $\langle q_0\rangle=q_0\bar q_0$ is the square of the Euclidean norm of $q_0$, $\langle q_0\rangle=0$ iff $q_0=0$. Then $B(0,q_1)=0$ automatically. Hence $\mathcal{N}=\{q_0=0\}=\varepsilon\mathbb{H}$.

**Corollary.** The null cone is not a cone in the usual sense of a union of lines through a non-zero vector with a quadratic equation: it is the linear subspace $\varepsilon\mathbb{H}$. Every element of $\mathcal{N}$ is a zero divisor; the complement $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\setminus\mathcal{N}$ is the group of invertibles.

*Proof.* The null condition reduces to a linear condition $q_0=0$ because the quaternion norm is positive definite; the rest follows from the zero-divisor criterion.

## The Geometry

**Proposition.** The set $\mathcal{N}$ is closed and has real codimension four. The quotient $\mathbb{C}_{\mathrm{dln}}\mathbb{H}/\mathcal{N}$ is the Euclidean space $\mathbb{H}$ with the positive-definite quaternion norm. In the real coordinates $(a,b)\in\mathbb{R}^4\times\mathbb{R}^4$, $\mathcal{N}=\{a=0\}$.

*Proof.* The coordinates identify the algebra with $\mathbb{R}^8$; $\langle q\rangle$ is the dual number $|a|^2+2\varepsilon(a\cdot b)$; it vanishes iff $a=0$.

## Summary

The null cone of the dual quaternion norm is the four-dimensional radical $\varepsilon\mathbb{H}$, the subspace $\{a=0\}$ in real coordinates. Its complement is the group of invertibles, and the quotient is $\mathbb{H}$ with the positive-definite norm.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{N}=\{q:\langle q\rangle=0\}=\varepsilon\mathbb{H}$ | Null cone, radical |
| $q=a+\varepsilon b$ | Real coordinates |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
