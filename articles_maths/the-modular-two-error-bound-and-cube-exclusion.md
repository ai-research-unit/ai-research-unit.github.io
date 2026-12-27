# __The Modular Two-Error Bound and Cube-Exclusion Compression__

## Introduction

The modular comparison of tensors allows two simultaneous errors: a small entrywise error (the low error) and an error divisible by a high power of two (the high error). Sections 7–8 of the arithmetic tensor geometry proof state the resulting lower bound; Sections 9–15 then compress trivalent programs using the cube-exclusion obstruction of the previous dimension. This article gathers the quantitative content of Lemma 7.1, Theorem 8.1, Corollary 8.5 and Theorem 9.1. The qualitative comparison itself is in *Spectral Points and the Restriction Order* and *Modular Spectral Flats and Cube-Exclusion Acceleration*.

## Boundary flux

**Lemma 7.1 (boundary flux).** A modular spectral $k$-flat exists. Fix a terminal set and a product of shared labels tested on a large box. If the box carries high-precision data, then the boundary values force a lower bound by a flux through the boundary: the contribution of the interior data to the boundary wire capacity is at least the boundary flux, and only a surface layer of the box contributes to that flux.

The proof applies the modular comparison to the restriction that contracts the box to its boundary; the interior terms have small value under the flat functional and the boundary terms are counted by the wire cost of the boundary faces.

## The two-error bound

**Theorem 8.1 (modular approximation of shared labels).** Let $S$ be a finite point set, let $Y$ be a product of shared labels on $S$, and write

$$
Y=Z+L+G,\quad Z\in D^{-B}\mathbb Z,\quad G\in D^Q\mathbb Z ,
$$

with an even integer $D\ge2$, and set

$$
\epsilon=\frac{\|L\|_F}{\|Y\|_F},\qquad
\alpha=\log_2(1+3\epsilon),\qquad
\beta=\frac{B}{B+Q},\qquad
\gamma=1-\alpha-\beta .
$$

For $F=\mathbb R$ or $\mathbb C$ and $P_k$ the supremum of ordinary values over $F$ on the whole $k$-flat, if $\gamma>0$ then

$$
\gamma\,w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)\,h(\gamma,\alpha,\beta),
$$

where $h$ is the ternary entropy in bits and $K_A=\max\{0,P_k(A)-w(Y)\}$. A common geometric upper bound for $K_L,K_G$ is

$$
\chi=\min_{o\in\mathbb R^k}\sum_{\kappa=1}^{h}(\log_2q_\kappa)\sum_{x\in P_\kappa}\|x-o\|-w(Y).
$$

In particular, $P_k(Z)\ge w(Y)$ for every integer tensor $Z$ congruent to $Y$ modulo two. With $G=0$ the same bound holds for arbitrary $Z,L$ over $F$, taking $\beta=0$ and requiring $1-\alpha>0$.

*Proof architecture.* Arrange many copies of the decomposition in a lattice box and contract to the boundary. Terms with many error factors gain precision in proportion to the volume, whereas only a surface layer contributes boundary bits; the entropy term bounds the logarithm of the number of ways to place the corrections, normalised by the number of copies. The geometric quantities $K_L,K_G$ are bounded by the distance sum $\chi$; Corollary 8.4 averages the bound over all tests into one functional, and Corollary 8.5 packs it into the opposite-coordinate frame.

**Corollary 8.5 (opposite-coordinate terminals).** Assume a modular $k$-flat exists and let $E\ge1$, $B\ge0$. Take a product $W$ of $E$ binary wires joining $-e_{\jmath}$ to $e_{\jmath}$ for standard basis vectors in $\mathbb R^k$. If a dyadic tensor $Z$ with denominator dividing $2^B$ agrees with $W$ entrywise up to multiples of $2^{4E}$ and absolute errors at most $2^{-4E}$, then for fixed $k$ and $\log_2(B+1)=o(E)$,

$$
P_k(Z)\ge2E-O_k\bigl(1+\log_2(1+B/E)\bigr).
$$

Thus if $B\le E^{1+o(1)}$, the gap $2E-P_k(Z)$ cannot be as large as $E^{1-o(1)}$ as $E\to\infty$.

## Cube-exclusion compression

**Theorem 9.1 (acceleration under cube exclusion).** Suppose a modular $k$-flat exists and a modular $(k+1)$-flat does not. For each $\epsilon>0$, all sufficiently large $K$, and each fixed integer $A\ge1$, a tensor $R$ made of many copies of an elementary trivalent program has a dyadic sum of shorter programs $\widehat R$ on the same pins such that:

1. $R-\widehat R=C+G+L$, where $C$ has ordinary value at most $(2-d^*)E$ under every flat functional for some fixed $d^*>0$, $G$ is divisible by $2^{1000E}$, $L$ has entries of absolute value at most $2^{-1000E}$, and the denominators of $C$ are at most $2^{e^{h^{O(1)}}}$;
2. the sum ranges over valid descriptors of total length $V^{o(1)}$ and SIMD replication permits a compressed description of the program.

The compression proof divides computation traces into word records (Section 11), replaces permutations by tagged permutations with shorter addresses using the distance test (Section 12), proves one layer of tagged routing (Lemma 13.1), iterates (Lemma 14.1), and has the controller program the original network to execute a further compression and subtract, isolating the identity and contradicting Corollary 8.5 (Section 15).

## Summary

The boundary-flux lemma and the lattice-box replication give the two-error bound: a small error of relative size $\epsilon$ and a congruence error with $B$ denominator bits reduce the value by at most an $\alpha+\beta$ fraction, with an entropy term and a denominator term. The opposite-coordinate form says the identity on $E$ rails has value $2E-O(1+\log_2(1+B/E))$. Cube exclusion then accelerates trivalent programs in one dimension lower, the engine of the induction that proves existence of all modular flats.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $B$, $Q$ | Denominator and divisibility exponents |
| $\epsilon$ | Relative low error |
| $\alpha,\beta,\gamma$ | Error fractions |
| $h(\gamma,\alpha,\beta)$ | Ternary entropy |
| $\chi$ | Geometric bound |
| $E$ | Number of rails |
| $C,G,L$ | Low-value, divisible, small errors |

## Further Reading

- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- The corpus articles *Wire Capacity and the Two-Error Bound* and *Distance Changes Forced by Probes*.
- The corpus article [The Primal Face of the Two-Error Bound: Decompositions and the Achievability Question](the-primal-face-of-the-two-error-bound-decompositions-and-the-achievability-question.html), for the primal value and the exact zero-error value.
