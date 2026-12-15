# __Integrality Modulo a Power of Two and the Congruence Error__

## Introduction

The two-error bound controls a decomposition of a target tensor into a dyadic part, a part divisible by $2^q$, and a small error. The arithmetic origin of the divisible part is integrality modulo a power of two: the field trace produces an integer multiple of $2^q$, while the archimedean approximation produces the small error. This article records the elementary arithmetic of integrality modulo $2^q$—packing, rounding, the cost of congruence and the bit loss—and explains how it feeds the two error parameters. The analytic theorem is in *The Modular Two-Error Bound and Cube-Exclusion Compression*; the field-trace origin is in *Arithmetic Rate Transfer Across Places*.

## Integrality and congruence

Let $n$ be a positive integer and let $2^q$ be a power of two. An **integer modulo $2^q$** is an element of $\mathbb Z/2^q\mathbb Z$; its $q$ bits are the coefficients in the standard representation $0,1,\dots,2^q-1$. The ring $\mathbb Z/2^q\mathbb Z$ has $2^q$ elements and is not a field, but every odd element is invertible.

**Definition.** A tensor $Y$ with dyadic entries is **congruent to $Z$ modulo $2^q$** if $Y-Z\in2^q\mathbb Z$ entrywise. The difference $G=Y-Z$ is the **congruence error** (the high error); its entries are divisible by $2^q$. A tensor with entries in $2^{-b}\mathbb Z$ has **denominator exponent** $b$.

**Proposition (packing).** A set of $m$ binary strings of length $q$ modulo $2^q$ can be encoded in $mq$ bits; the number of residue classes is $2^q$. If a target is specified only modulo $2^q$, the number of lifts to integers is infinite, but the first $q$ bits distinguish the residue classes. The congruence condition therefore costs $q$ bits per entry, the quantity that appears as the numerator of $\beta=\frac{b}{b+q}$.

**Proposition (rounding and bit loss).** Given a real number $x$, the nearest dyadic with denominator $2^b$ has error at most $2^{-b-1}$; to get error at most $2^{-p}$ one needs $b\ge p$ denominator bits. If one also imposes congruence modulo $2^q$, the lattice of admissible values is $2^{-b}\mathbb Z\cap2^q\mathbb Z$ on the integer part, and the density of admissible points is reduced by $2^{-q}$; the entropy loss is the $\log_2$ of the number of allowed lifts, which is the entropy term $h(\theta,\alpha,\beta)$ in the lattice-box argument.

**Example (integer matrices modulo two).** For a matrix with entries in $\{0,1\}$ modulo $2$, the congruence condition says that the difference $G$ has even entries; the number of even-entry matrices in a box is $2^{-n^2}$ of all matrices. The modular comparison in Section 5 uses exactly this parity condition: a nonzero minor of an integer matrix mod $2$ yields a determinant that is a nonzero integer, while the approximation error drives the determinant below $1$, a contradiction.

## The loss of bits and the parameter $\beta$

In the two-error bound the high error is $G\in2^q\mathbb Z$ and the low error has relative size $\epsilon$. The parameters are

$$
\alpha=\log_2(1+3\epsilon),\qquad
\beta=\frac{b}{b+q},\qquad
\theta=1-\alpha-\beta.
$$

The interpretation of $\beta$ is the fraction of the budget spent on the congruence: if the denominator has $b$ bits and the congruence has $q$ bits, then the reduction of the effective precision is by the fraction $\frac{b}{b+q}$. As $b/q\to0$ the congruence cost disappears relative to the denominator, which is the regime of the per-copy corollary. The term $\Delta(S)\log_2(2+h_m)$ in the high-precision bound is the penalty for denominator exponent $h_m$ (defined by $D^{h_m}N_m$ integral for an even modulus $D\ge2$ and the error tensor $N_m$) and shows that the congruence correction cannot be dropped entirely.

**Proposition (integral modulo two gives the exact bound).** If $Z$ is an integer tensor congruent to $Y$ modulo two, then $Y=Z+G$ with $G\in2\mathbb Z$ and $L=0$; the displayed planar bound with $b=0$ and $q=1$ retains the $\Delta(S)\log_2 3$ loss, whereas the sharper modular bound of Theorem 8.1 gives $P(Z)\ge w(Y)$ exactly. More precisely, the modular entropy term $h(\theta,\alpha,\beta)$ vanishes in this integral case, while the planar constant term is not available to be dropped by a $b/q\to0$ limit.

## Summary

Integrality modulo $2^q$ imposes a congruence condition on the entries and costs $q$ bits per entry; rounding to a dyadic denominator $2^{-b}\mathbb Z$ costs $b$ denominator bits, and the parameter $\beta=b/(b+q)$ records the fraction spent on the congruence. The parity condition modulo two yields the determinant argument of the modular comparison. The exact inequality $P(Z)\ge w(Y)$ for an integral approximation modulo two comes from the modular bound of Theorem 8.1.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q$ | Congruence exponent, $2^q$ |
| $b$ | Denominator exponent, $2^{-b}$ |
| $G\in2^q\mathbb Z$ | Congruence (high) error |
| $L$ | Norm (low) error |
| $\beta=b/(b+q)$ | Congruence fraction |
| $\theta$ | Remaining fraction $1-\alpha-\beta$ |

## Further Reading

- The corpus articles *The Modular Two-Error Bound and Cube-Exclusion Compression* and *The Two-Error Bound for Products of Shared Indices*.
- Jean-Pierre Serre, *A Course in Arithmetic* (Springer, 1973), for modular arithmetic and $p$-adic numbers.
