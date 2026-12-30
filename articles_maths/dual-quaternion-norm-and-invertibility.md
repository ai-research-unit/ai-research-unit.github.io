# __Dual-Quaternion Norm and Invertibility__

## Introduction

The norm of a dual quaternion is the dual-number product $q q^c$, where $c$ is quaternion conjugation; invertibility depends only on the primary part. This article defines the norm and the inner product, proves the invertibility criterion and gives the inverse formula.

## The Norm and the Inner Product

**Definition.** For $q=q_0+\varepsilon q_1$ the **dual-number norm** is
$$
\langle q\rangle=q q^c=(q_0+\varepsilon q_1)(\bar q_0+\varepsilon\bar q_1)
=\langle q_0\rangle+\varepsilon(q_1\bar q_0+q_0\bar q_1),
$$
where $\langle q_0\rangle=q_0\bar q_0\in\mathbb{R}$ is the quaternion norm. Equivalently
$$
\langle q\rangle=\langle q_0\rangle+\varepsilon\,2B(q_0,q_1),\qquad B(p,q)=\operatorname{Sc}(\bar p q).
$$

*Proof.* Expanding and using $\varepsilon^2=0$: $q q^c=q_0\bar q_0+\varepsilon(q_1\bar q_0+q_0\bar q_1)$. The identity $q_1\bar q_0+q_0\bar q_1=2\operatorname{Sc}(\bar q_0 q_1)$ is the standard identity for the scalar part of $q_1\bar q_0$ in $\mathbb{H}$.

**Proposition.** The norm is multiplicative, $\langle pq\rangle=\langle p\rangle\langle q\rangle$, and its values are dual numbers. Its scalar part $\langle q_0\rangle$ is non-negative, and $\langle q\rangle=0$ exactly when $q_0=0$.

*Proof.* $\langle pq\rangle=(pq)(pq)^c=pq q^c p^c=p\langle q\rangle p^c=\langle p\rangle\langle q\rangle$, because $\langle q\rangle$ is a dual scalar and hence central. The scalar part of $\langle q\rangle$ is $\langle q_0\rangle\ge0$; the dual part is $2B(q_0,q_1)$; hence $\langle q\rangle=0$ iff $q_0=0$.

**Definition.** The **inner product** is the dual-number-valued form
$$
B_{\mathrm{dln}}(p,q)=\operatorname{Sc}(p q^c)
=B(p_0,q_0)+\varepsilon\bigl(B(p_1,q_0)+B(p_0,q_1)\bigr).
$$

## Invertibility

**Theorem.** A dual quaternion $q=q_0+\varepsilon q_1$ is invertible if and only if $q_0\neq0$, equivalently if and only if the scalar part of $\langle q\rangle$ is nonzero.

*Proof.* If $q_0\neq0$, then $q=q_0(1+\varepsilon q_0^{-1}q_1)$ and $1+\varepsilon q_0^{-1}q_1$ has inverse $1-\varepsilon q_0^{-1}q_1$. If $q_0=0$, then $q^2=0$, so $q$ is a zero divisor and not invertible unless $q=0$.

**Corollary (the inverse).** If $q_0\neq0$, then
$$
q^{-1}=q_0^{-1}-\varepsilon\,q_0^{-1}q_1q_0^{-1}.
$$

*Proof.* Multiply $q_0+\varepsilon q_1$ by the displayed element: the primary part is $q_0q_0^{-1}=1$; the dual part is $q_0(-q_0^{-1}q_1q_0^{-1})+q_1q_0^{-1}=0$. Uniqueness of the inverse in an associative algebra gives the result.

**Corollary.** When $\langle q_0\rangle\neq0$,
$$
q^{-1}=\frac{q^c}{\langle q\rangle}.
$$

*Proof.* $q q^c=\langle q\rangle$ and $\langle q\rangle$ is a dual scalar with invertible real part $\langle q_0\rangle$.

## The Unit Conditions

**Definition.** $q$ is a **unit dual quaternion** when $\langle q\rangle=1$, equivalently
$$
\langle q_0\rangle=1,\qquad B(q_0,q_1)=0.
$$

**Proposition.** The unit dual quaternions form a group under multiplication, and the inverse of a unit is its quaternion conjugate $q^c$.

*Proof.* The product of units is a unit by multiplicativity of the norm; $q q^c=1$ for a unit; the norm of $q^c$ is the norm of $q$.

## Summary

The norm $\langle q\rangle=\langle q_0\rangle+\varepsilon\,2B(q_0,q_1)$ is a multiplicative dual number vanishing exactly on the radical $\varepsilon\mathbb{H}$. An element is invertible exactly when $q_0\neq0$, with inverse $q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1}$. A unit dual quaternion satisfies $\langle q_0\rangle=1$ and $B(q_0,q_1)=0$; the units form a group and the inverse is $q^c$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\langle q\rangle=\langle q_0\rangle+\varepsilon\,2B(q_0,q_1)$ | Dual-number norm |
| $B(p,q)=\operatorname{Sc}(\bar p q)$ | Quaternion inner product |
| $q^c=\bar q_0+\varepsilon\bar q_1$ | Quaternion conjugation |
| $q^\dagger=\bar q_0-\varepsilon\bar q_1$ | Dual conjugate, the antiautomorphism of the point action |
| $\langle q_0\rangle=1$, $B(q_0,q_1)=0$ | Unit conditions |
| $q^{-1}=q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1}$ | Inverse |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
- Ken Shoemake, *Animating rotation with quaternion curves* (SIGGRAPH 1985).
