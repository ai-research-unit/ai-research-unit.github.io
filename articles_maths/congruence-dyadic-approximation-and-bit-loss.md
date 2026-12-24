# __Congruence, Dyadic Approximation and Bit Loss__

## Introduction

An integer modulo $2^q$ carries $q$ bits, and a dyadic number with denominator $2^b$ carries $b$ denominator bits. When one value is constrained modulo $2^q$ and another is rounded to a dyadic denominator $2^{-b}$, the two bit costs combine into the fraction $\beta=b/(b+q)$. This article records the bit accounting of congruence and dyadic rounding: residue classes, packing, the cost of the congruence condition and the entropy loss of admissible lifts. It is a statement about bits and finite residue classes, with no geometric placement.

## Integrality and congruence

Let $2^q$ be a power of two. An **integer modulo $2^q$** is an element of $\mathbb Z/2^q\mathbb Z$; its $q$ bits are the coefficients in the standard representation $0,1,\dots,2^q-1$. The ring $\mathbb Z/2^q\mathbb Z$ has $2^q$ elements; for $q\ge2$ it is not a field, while every odd element is invertible.

**Definition.** A tensor $Y$ with dyadic entries is **congruent to $Z$ modulo $2^q$** if $Y-Z\in2^q\mathbb Z$ entrywise. The difference $G=Y-Z$ is the **congruence error**; its entries are divisible by $2^q$. A tensor with entries in $2^{-b}\mathbb Z$ has **denominator exponent** $b$.

## Packing

**Proposition (packing).** A set of $m$ binary strings of length $q$ modulo $2^q$ can be encoded in $mq$ bits; the number of residue classes is $2^q$. If a target is specified only modulo $2^q$, the number of lifts to integers is infinite, but the first $q$ bits distinguish the residue classes. The congruence condition therefore costs $q$ bits per entry.

## Rounding and bit loss

**Proposition (rounding and bit loss).** Given a real number $x$, the nearest dyadic with denominator $2^b$ has error at most $2^{-b-1}$; to get error at most $2^{-p}$ one needs $b\ge p-1$ denominator bits. If one also imposes congruence modulo $2^q$ to a target $Z$, the admissible values lie in $(Z+2^q\mathbb Z)\cap2^{-b}\mathbb Z$, and the density of admissible points is reduced by $2^{-q}$. The entropy loss is the $\log_2$ of the number of excluded residue classes, namely $q$ bits per entry; the $\log_2$ of the number of allowed lifts is the bit count that remains.

## The congruence fraction

Let $b$ be the denominator exponent and $q$ the congruence exponent. Then

$$
\beta=\frac{b}{b+q}
$$

is the fraction of the total bit budget spent on the dyadic denominator (precision), while $q/(b+q)=1-\beta$ is the fraction carried by the congruence condition itself. As $b/q\to0$ the denominator cost disappears relative to the congruence cost, and as $q/b\to0$ the congruence cost disappears relative to the denominator cost.

## Summary

Integrality modulo $2^q$ imposes $q$ bits per entry, and rounding to a dyadic denominator $2^{-b}\mathbb Z$ costs $b$ denominator bits. The admissible lifts under both conditions have density $2^{-q}$ in the dyadic lattice, with entropy loss equal to $\log_2$ of the number of excluded residue classes, $q$ bits per entry. The fraction $\beta=b/(b+q)$ records the share of the bit budget spent on the dyadic denominator; the congruence share is $q/(b+q)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q$ | Congruence exponent, modulus $2^q$ |
| $b$ | Denominator exponent, lattice $2^{-b}\mathbb Z$ |
| $G\in2^q\mathbb Z$ | Congruence error |
| $\beta=b/(b+q)$ | Congruence fraction of the bit budget |

## Further Reading

- Jean-Pierre Serre, *A Course in Arithmetic* (Springer, 1973), for modular arithmetic and $p$-adic numbers.
- T. M. Cover and J. A. Thomas, *Elements of Information Theory* (Wiley, 2006), for bits, entropy and the counting of admissible sequences.
- The corpus article *Information Theory: Entropy, Rate and Capacity*.
- [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html). The lift to the coordinate lattice of the biquaternion algebra; coordinate bits are distinct from state entropy.
