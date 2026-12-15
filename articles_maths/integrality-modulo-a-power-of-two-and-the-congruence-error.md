# __Integrality Modulo a Power of Two and the Congruence Error__

## Introduction

The two-error bound controls a decomposition of a target tensor into a dyadic part, a part divisible by $2^q$, and a small error. The arithmetic origin of the divisible part is integrality modulo a power of two: a field trace produces an integer multiple of $2^q$, while an archimedean approximation produces the small error. The general bit accounting of residue classes and dyadic rounding is in *Congruence, Dyadic Approximation and Bit Loss*; this article records the resulting two-error parameters, the modulo-two parity condition and the exact integral bound. The analytic theorem is in *The Modular Two-Error Bound and Cube-Exclusion Compression*; the field-trace origin is in *Arithmetic Rate Transfer Across Places*.

## The two-error parameters

In the two-error bound the high error is $G\in2^q\mathbb Z$ and the low error has relative size $\epsilon$. The parameters are

$$
\alpha=\log_2(1+3\epsilon),\qquad
\beta=\frac{b}{b+q},\qquad
\gamma=1-\alpha-\beta.
$$

The interpretation of $\beta$ is the fraction of the budget spent on the congruence: if the denominator has $b$ bits and the congruence has $q$ bits, then the reduction of the effective precision is by the fraction $\frac{b}{b+q}$. As $b/q\to0$ the congruence cost disappears relative to the denominator, which is the regime of the per-copy corollary. The term $\Delta(S)\log_2(2+h_m)$ in the high-precision bound is the penalty for denominator exponent $h_m$ (defined by $D^{h_m}N_m$ integral for an even modulus $D\ge2$ and the error tensor $N_m$) and shows that the congruence correction cannot be dropped entirely.

## The modulo-two parity condition

For a matrix with entries in $\{0,1\}$ modulo $2$, the congruence condition says that the difference $G$ has even entries; the number of even-entry matrices in a box is $2^{-n^2}$ of all matrices. The modular comparison in Section 5 uses exactly this parity condition: a nonzero minor of an integer matrix mod $2$ yields a determinant that is a nonzero integer, while the approximation error drives the determinant below $1$, a contradiction.

**Proposition (integral modulo two gives the exact bound).** If $Z$ is an integer tensor congruent to $Y$ modulo two, then $Y=Z+G$ with $G\in2\mathbb Z$ and $L=0$; the displayed planar bound with $b=0$ and $q=1$ retains the $\Delta(S)\log_2 3$ loss, whereas the sharper modular bound of Theorem 8.1 gives $P(Z)\ge w(Y)$ exactly. More precisely, the modular entropy term $h(\gamma,\alpha,\beta)$ vanishes in this integral case, while the planar constant term is not available to be dropped by a $b/q\to0$ limit.

## Summary

The two-error parameters are $\alpha=\log_2(1+3\epsilon)$, $\beta=b/(b+q)$ and $\gamma=1-\alpha-\beta$; the parameter $\beta$ records the congruence share of the bit budget. The parity condition modulo two yields the determinant argument of the modular comparison. The exact inequality $P(Z)\ge w(Y)$ for an integral approximation modulo two comes from the modular bound of Theorem 8.1.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q$ | Congruence exponent, $2^q$ |
| $b$ | Denominator exponent, $2^{-b}$ |
| $G\in2^q\mathbb Z$ | Congruence (high) error |
| $L$ | Norm (low) error |
| $\beta=b/(b+q)$ | Congruence fraction |
| $\gamma$ | Remaining fraction $1-\alpha-\beta$ |

## Further Reading

- The corpus articles *Congruence, Dyadic Approximation and Bit Loss*, *The Modular Two-Error Bound and Cube-Exclusion Compression* and *The Two-Error Bound for Products of Shared Indices*.
- Jean-Pierre Serre, *A Course in Arithmetic* (Springer, 1973), for modular arithmetic and $p$-adic numbers.
