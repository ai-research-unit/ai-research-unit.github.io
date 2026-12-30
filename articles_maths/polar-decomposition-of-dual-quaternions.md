# __Polar Decomposition of Dual Quaternions__

## Introduction

An invertible dual quaternion factors into a positive real modulus and a unit dual quaternion. This article states the decomposition, the dual modulus and the chart.

## The Decomposition

**Theorem.** Every invertible dual quaternion $q=q_0+\varepsilon q_1$ has a unique decomposition
$$
q=|q|\,u,\qquad |q|=\sqrt{\langle q_0\rangle}\in(0,\infty),\quad u\in\mathrm{UDQ},
$$
where $|q|$ is the positive square root of the scalar part of the norm and $u=q/|q|$.

*Proof.* The scalar part $\langle q_0\rangle=q_0\bar q_0$ is positive because $q_0\neq0$. Set $u=q/|q|$. Then $\langle u_0\rangle=1$ and $B(u_0,u_1)=0$, so $u$ is a unit dual quaternion; uniqueness follows because $|q|$ is determined by the scalar part and $u=q/|q|$.

**Corollary.** The group of invertibles is diffeomorphic to $(0,\infty)\times\mathrm{UDQ}$.

*Proof.* The map $(r,u)\mapsto ru$ is a bijection with inverse $q\mapsto(|q|,q/|q|)$, and both maps are smooth.

## The Dual Modulus

**Definition.** The **dual modulus** is the dual number
$$
\mu(q)=\sqrt{\langle q\rangle}=\sqrt{\langle q_0\rangle}+\varepsilon\,\frac{B(q_0,q_1)}{\sqrt{\langle q_0\rangle}},
$$
where the square root of the dual number $\langle q_0\rangle+\varepsilon\,2B(q_0,q_1)$ is taken with positive real part.

**Proposition.** The dual modulus is multiplicative: $\mu(pq)=\mu(p)\mu(q)$.

*Proof.* $\mu(q)^2=\langle q\rangle$ and $\langle\cdot\rangle$ is multiplicative; the positive square root is multiplicative on dual numbers with positive real part.

## Summary

Every invertible dual quaternion is uniquely $q=|q|u$ with $|q|=\sqrt{\langle q_0\rangle}>0$ and $u$ a unit dual quaternion; the group of invertibles is $(0,\infty)\times\mathrm{UDQ}$. The dual modulus $\mu(q)=\sqrt{\langle q_0\rangle}+\varepsilon B(q_0,q_1)/\sqrt{\langle q_0\rangle}$ is multiplicative.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\|q\|=|q|=\sqrt{\langle q_0\rangle}$ | Real modulus |
| $u=q/|q|$ | Unit part |
| $\mu(q)=\sqrt{\langle q\rangle}$ | Dual modulus |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
