# __Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices__

## Introduction

This article is the public statement of the arithmetic tensor geometry theorem: a product of shared indices placed at points of a Euclidean plane has a geometric wire cost equal to the half-perimeter of the convex hull of the points times the number of bits, and this cost survives an approximation by a tensor with a small norm error and a congruence error. The theorem is the reason the Arithmetic information theory programme exists: it converts the combinatorial bit accounting of entropy into a Euclidean invariant of tensor placements, and the invariant transfers across the places of a number field. The detailed proofs are in the companion articles; this article gives the statement, the architecture and the arithmetic consequences.

## The theorem

Let $S\subset\mathbb R^2$ be a nonempty finite set of points. For $I\subseteq S$ let $\Delta(I)$ be half the perimeter of the convex hull of $I$, with length for a segment and zero for a point, and let

$$
D_I(d)=\sum_{\jmath=1}^d\bigotimes_{x\in I}e_{\jmath}
$$

be the shared index of size $d$ on $I$. Its wire cost is $w(D_I(d))=\Delta(I)\log_2d$, additive over products.

**Theorem (planar two-error bound).** There exist compatible ordinary complex spectral functionals $H$ on tensors placed at finite point sets $S\subset\mathbb R^2$ with $H(D_I(d))=\Delta(I)\log_2d$. On a set with $\Delta(S)>0$ one has $H(T)=\Delta(S)\log_2\sigma_S(T)$, where $\sigma_S\ge0$ is $1$ on nonzero simple tensors, $0$ on the zero tensor, monotone under restriction, multiplicative under tensor products and additive on direct sums of separate blocks; for $I\subseteq S$ of positive diameter and $V$ on $I$,
$$
\sigma_S(V\otimes1_{S\setminus I})=\sigma_I(V)^{\Delta(I)/\Delta(S)},
$$
so adjoining or deleting trivial factors leaves $H$ unchanged. Let $P$ be the pointwise supremum over all such complex systems on the plane. If a product $Y$ of shared indices on $S$ decomposes as

$$
Y=Z+G+L,\qquad Z\in2^{-b}\mathbb Z,\qquad G\in2^q\mathbb Z
$$

entrywise with $b\ge0$, $q\ge1$, and

$$
\alpha=\log_2\Bigl(1+3\frac{\|L\|_F}{\|Y\|_F}\Bigr),\qquad
\beta=\frac{b}{b+q},
$$

then whenever $\alpha+\beta<1$,

$$
(1-\alpha-\beta)\,P(Y)-P(Z)
\le(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+\Delta(S)\log_2 3,
$$

with $D_Y$ the number of entries of $Y$ including zeros. The displayed planar bound retains the $\Delta(S)\log_2 3$ term even when $L=0$; the sharper modular bound of Theorem 8.1 removes that loss and gives $P(Z)\ge w(Y)$ for $Y$ integral modulo two with no norm error.

**Per-copy corollary.** If $Y^{\otimes n}=Z_n+G_n+L_n$ with $b_n/q_n\to0$ and $\|L_n\|_F/\|Y\|_F^n\to0$, then

$$
\liminf_{n\to\infty}\frac1nP(Z_n)\ge w(Y).
$$

If in addition $Z_n$ is a sum of $2^{o(n)}$ tensor restrictions of products of wires on $S$, then some wire product in the sum has weighted wire length at least $n\,w(Y)-o(n)$. On the unit equilateral triangle this says that sharing $n$ bits among all three vertices costs at least $3n/2-o(n)$ bits of wire capacity in some summand.

## Why the invariant is Euclidean

The half-perimeter is the Gaussian mean width:

$$
\Delta(I)=\sqrt{2/\pi}\,\mathbb E_g\max_{x\in I}g\cdot x,
$$

and it is the Gaussian average of cut ranks. The Gaussian average alone fails the sum rule, so the proof takes the supremum over spectral functionals additive on direct sums. The diagonal is normalized by the flat diagonal law, which identifies the value of the diagonal with the mean width (the Bryant–Tupper diversity). Translations leave the value unchanged and dilations scale it linearly; complete geodesic spectral spaces are CAT(0). The three-point case is controlled by $2\delta(\{a,b,c\})\le d(a,b)+d(b,c)+d(c,a)$, proved by extracting diagonals from wires with Behrend's progression-free sets. The moving-one-index estimate and the sum bound then let the trace argument control all errors.

## Why the two errors are natural

A number-field trace produces an entrywise multiple of a power of two (the high error), while archimedean approximation produces a small norm error (the low error). The two-error bound controls both: a small low error of relative size $\epsilon$ costs an $\alpha$-fraction, and a high error with $b$ denominator bits and $q$ congruence bits costs a $\beta$-fraction, with an entropy term $h(\gamma,\alpha,\beta)$ counting the ways to place corrections and a denominator term $\Delta(S)\log_2(2+h_m)$ that cannot be dropped (here $h_m$ is the denominator exponent of the high-precision error, defined by $D^{h_m}N_m$ integral for an even modulus $D\ge2$ and the error tensor $N_m$). The archimedean transfer theorem then forbids a tensor with a certificate at all places and a close approximation at one place; the finite-prime theorem replaces the archimedean places by $p$-adic ones. Matrix-product circuits are excluded by the spectral bound of Section 17.

The architecture in one line: ordinary cut ranks → spectral points and half-perimeter → modular comparison with two errors → existence of modular flats by cube exclusion → number-field transfer. The proofs are in *Spectral Points and the Restriction Order*, *The Half-Perimeter Functional and the Sum Bound*, *The Modular Two-Error Bound and Cube-Exclusion Compression*, *Modular Spectral Flats and Cube-Exclusion Acceleration*, and *Arithmetic Rate Transfer Across Places*.

## Scope and limitations

The theory is a lower-bound theory: it does not compute exact asymptotic spectral values beyond the diagonal law and the Gaussian cut identities, and it does not give a general numerical method. The error conditions are asymmetric: the per-copy corollary requires $b_n/q_n\to0$ and $\|L_n\|_F/\|Y\|_F^n\to0$, while the divisible error $G_n$ may have arbitrarily large entries and only its divisibility is used; the planar inequality requires $\alpha+\beta<1$. The multiplicity of wire products is $2^{o(n)}$. The modular flat theorem is proved, not assumed, and the single-flattening and line versions avoid it.

## Summary

Arithmetic tensor geometry replaces bipartite flattening rank by a Euclidean functional on tensor placements: the half-perimeter of the convex hull of the points sharing an index, per bit. The planar two-error bound shows that this lower bound survives a small norm error and an error divisible by a power of two, exactly the two errors produced by a field trace across the places of a number field. Products of shared indices have additive cost, the asymptotic per-copy bound forces a single wire product to carry the full cost, and the arithmetic transfer excludes low-cost approximations at all places.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S$ | Finite set of points in the plane |
| $\Delta(I)$ | Half-perimeter of $\operatorname{conv}(I)$ |
| $D_I(d)$ | Shared index on $I$ |
| $w(Y)$ | Weighted wire cost |
| $P$ | Supremum spectral functional |
| $b,q$ | Denominator and divisibility exponents |
| $h(\gamma,\alpha,\beta)$ | Ternary entropy |

## Further Reading

- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- The corpus articles of the Arithmetic Tensor Geometry category: *Wire Capacity and the Two-Error Bound*, *The Modular Two-Error Bound and Cube-Exclusion Compression*, *Arithmetic Rate Transfer Across Places*.
- Claude E. Shannon, "A mathematical theory of communication", *Bell System Technical Journal* 27 (1948), 379–423 and 623–656, for the bit-counting origin of the entropy terms.
