# __Dual-Quaternion Zero Divisors__

## Introduction

The dual quaternion algebra is not a division algebra: the radical $\varepsilon\mathbb{H}$ consists of zero divisors, and every element with zero primary part is one. This article states the criterion, the annihilators and the position of the zero-divisor set in the algebra.

## The Criterion

**Theorem.** An element $q=q_0+\varepsilon q_1$ is a zero divisor if and only if $q_0=0$. Equivalently, the zero divisors are exactly the nonzero elements of $\varepsilon\mathbb{H}$.

*Proof.* If $q_0=0$, then $q=\varepsilon q_1$ and $(\varepsilon q_1)(\varepsilon p_1)=0$ for every $p_1$, so $q$ is a zero divisor and $q^2=0$. Conversely, if $q$ is a zero divisor, then $q$ is not invertible, because an invertible element times a nonzero element is nonzero; hence $q_0=0$ by the invertibility criterion of *The Ideal and the Radical of the Dual-Quaternion Algebra*.

**Corollary.** The set of zero divisors is the punctured radical $\varepsilon\mathbb{H}\setminus\{0\}$, a four-dimensional real subspace with the origin removed. It is closed under multiplication by scalars and under multiplication by arbitrary elements, since it is an ideal.

## Annihilators

**Proposition (the annihilator).** For $0\neq q=\varepsilon q_1\in\varepsilon\mathbb{H}$,
$$
\operatorname{Ann}_L(q)=\operatorname{Ann}_R(q)=\varepsilon\mathbb{H}.
$$

*Proof.* For every $r=\varepsilon r_1\in\varepsilon\mathbb{H}$, $qr=\varepsilon^2q_1r_1=0$ and $rq=0$. Conversely, if $s=s_0+\varepsilon s_1$ satisfies $qs=0$, then $\varepsilon q_1s_0=0$, hence $q_1s_0=0$; since $\mathbb{H}$ is a division algebra and $q_1\neq0$, $s_0=0$, so $s\in\varepsilon\mathbb{H}$.

**Corollary.** Every nonzero element of the radical annihilates the whole radical on both sides. In particular the algebra has no nonzero element with a one-sided inverse but not a two-sided one: if $ab=1$ then $a$ is invertible, because the images in $\mathbb{H}$ multiply to $1$, so both primary parts are nonzero.

## The Zero-Divisor Set in the Algebra

**Proposition.** The set of zero divisors $\varepsilon\mathbb{H}\setminus\{0\}$ is:
- the complement of the group of invertibles in the algebra, together with the origin;
- the set of elements of square zero;
- the set on which the dual-number norm $\langle q_0\rangle+\varepsilon\,2B(q_0,q_1)$ equals $\varepsilon\,2B(q_0,q_1)$ with $q_0=0$, hence equals $0$;
- not a union of lines: it is the whole four-dimensional radical minus the origin.

*Proof.* The first two are the criterion and the square-zero identity $\varepsilon^2=0$. The norm value is computed by *Dual-Quaternion Norm and Invertibility*; with $q_0=0$ it is zero.

**Remark (contrast).** In the biquaternion algebra $\mathbb{B}$ the zero divisors form the null cone of the indefinite norm and in the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$ they are the two punctured idempotent lines; in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ the zero-divisor set is the radical, a whole four-dimensional ideal, because the primary part must vanish and the dual part is free.

## Summary

An element $q_0+\varepsilon q_1$ is a zero divisor exactly when $q_0=0$; the zero-divisor set is $\varepsilon\mathbb{H}\setminus\{0\}$ and is the whole square-zero ideal. Every nonzero element of $\varepsilon\mathbb{H}$ has both annihilators equal to $\varepsilon\mathbb{H}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\varepsilon\mathbb{H}$ | The radical, the zero-divisor ideal |
| $\operatorname{Ann}_L$, $\operatorname{Ann}_R$ | Left and right annihilators |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995).
