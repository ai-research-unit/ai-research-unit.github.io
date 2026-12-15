# __Modular Spectral Flats and Cube-Exclusion Acceleration__

## Introduction

A modular spectral $k$-flat is the $k$-dimensional Euclidean space of modular spectral points on which the labelled distances behave as ordinary Euclidean distances. The main theorem of this part is that modular spectral flats exist for every dimension $k$. The proof is by induction on $k$: a modular line exists, and if a modular $k$-flat exists but a modular $(k+1)$-flat does not, the absence of the next flat gives a uniform obstruction to realizing the corner distances of a unit $(k+1)$-cube. Cube exclusion then compresses trivalent tensor networks, and the compression contradicts the quantitative lower bound of the $k$-flat. This article gives the full proof architecture and the acceleration theorem; the probe theorem used inside Section 12 is in *Distance Changes Forced by Probes*.

## Trivalent programs and rails

A **trivalent program** is a tensor network with binary indices whose local tables have at most three indices and entries in $\{0,1,-1\}$. A bounded number of gates implements Boolean operations, bit copies, tests and signs. The target identity on the coordinate frame

$$
S_k=\{-e_{\imath},e_{\imath}:1\le\imath\le k\}\subset\mathbb R^k
$$

is approximated by $E$ disjoint **rails**, each with one index at $-e_{\imath}$ and one at $e_{\imath}$. Each pair is at distance $2$, so the identity on $E$ rails has value $2E$ under any ordinary flat functional. The lower bound of Corollary 8.5 says this value cannot drop much.

**Theorem (9.1, acceleration under cube exclusion).** If a modular $k$-flat exists and a modular $(k+1)$-flat does not, then for each $\epsilon>0$, all sufficiently large $K$, and each fixed integer $A\ge1$, a tensor $R$ made of many copies of any elementary trivalent program has a dyadic sum of shorter programs $\widehat R$ on the same pins with:

1. $R-\widehat R=C+G+L$, where $C$ has low spectral value under every ordinary real $k$-flat functional (value at most $(2-d^*)E$ for fixed $d^*>0$), $G$ is divisible by $2^{1000E}$, $L$ has entries at most $2^{-1000E}$ in absolute value, and the denominators of $C$ are at most $2^{e^{h^{O(1)}}}$;
2. the sum ranges over valid descriptors whose total length is $V^{o(1)}$ and whose SIMD replication allows the program to be described in a compressed way.

## The compression proof

The proof of Theorem 9.1 occupies Sections 10–15 and follows the exact theory with the two-error bookkeeping.

- **Section 10.** Cube exclusion replaces groups of internal wires by wires of smaller total width (compression); the resulting signed contraction is a computation with bounded integer storage and communication. Since the dimension-$k$ distances cannot be realized by a $(k+1)$-cube, a hypothetical compression of the network is available and forces a reduction in total wire width.
- **Section 11.** Computation traces are divided into word records and memory accesses are verified with tagged permutation gates; this yields a smaller program on the same open indices (Lemma 11.1).
- **Sections 12–13.** Permutations are replaced by tagged permutations with shorter addresses. The distance test (Theorem 12.1, in *Distance Changes Forced by Probes*) says that if local distances fail, a wire substitution decreases a potential; if distances are consistent but too large, one adds links that force the distances to change. Section 13 proves one layer of tagged routing (Lemma 13.1).
- **Section 14.** The argument is iterated (Lemma 14.1 descends to a smaller trivalent stage). Terms with sufficiently low spectral value contribute to $C$; numerical truncations contribute to $G$ and $L$.
- **Section 15.** The controller programs the original network to execute a further compression of the shortened network and add the identity. The further compression introduces only numerical errors; subtraction isolates the identity and contradicts Corollary 8.5.

**Theorem (5.8, existence of modular spectral flats).** For every positive integer $d$ there is a modular spectral $d$-flat. The proof is the induction above, using Corollary 8.5 in dimension $k$ as the quantitative refutation of a missing $(k+1)$-flat.

**Corollary (Theorem 1.1 from Theorem 5.8).** A modular plane supplies ordinary rational evaluations, which extend to complex tensors by Proposition 3.1. The flat diagonal law fixes the normalisation; the two-error bound is obtained from the finite-dimensional bound by enlarging the point set with trivial points and taking the supremum. Thus the planar two-error bound of *Wire Capacity and the Two-Error Bound* follows.

## Summary

Modular spectral flats exist in every dimension. The proof is an induction whose key engine is acceleration under cube exclusion: absence of a $(k+1)$-flat gives a compression of trivalent programs with controlled small and divisible errors, and the compression contradicts the lower bound in the $k$-flat. The probe theorem supplies the distance test inside the compression, and the planar two-error bound follows from the existence of a modular plane.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S_k=\{\pm e_{\imath}\}$ | Coordinate frame |
| rail | Disjoint pair at distance $2$ |
| trivalent program | Binary tensor network with at most three indices per table |
| $C,G,L$ | Low-value, divisible and small error terms |
| $E$ | Number of rails |
| Theorem 9.1 | Acceleration under cube exclusion |
| Theorem 5.8 | Existence of modular spectral $k$-flats |

## Further Reading

- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- The corpus articles *The Modular Two-Error Bound and Cube-Exclusion Compression* and *Distance Changes Forced by Probes*.
