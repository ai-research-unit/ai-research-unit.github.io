# __Wire Capacity and the Two-Error Bound__

## Introduction

A tensor placed at points of a Euclidean plane can copy a shared index between terminals; the cost of the copy is the half-perimeter of the convex hull of the terminals times the number of bits. A **wire** is the two-terminal case, with cost equal to distance times bits. The central theorem is that a planar spectral functional gives a lower bound on this wire cost which survives two simultaneous errors: a small norm error and an error divisible by a power of two. This article states the main theorem and its asymptotic corollary, and describes the proof architecture; the full arithmetic transfer is in *Arithmetic Rate Transfer Across Places*.

## Definitions and the main theorem

Let $S\subset\mathbb R^2$ be a nonempty finite set of points. For a nonempty $I\subseteq S$ and $d\ge1$ the shared index is

$$
D_I(d)=\sum_{\jmath=1}^d\bigotimes_{x\in I}e_{\jmath} ,
$$

with factor $1$ at points outside $I$. Its geometric cost is $w(D_I(d))=\Delta(I)\log_2d$, and for a product $Y$ of shared indices the cost is additive, $w(Y)=\sum_\kappa\Delta(I_\kappa)\log_2d_\kappa$.

**Theorem (Theorem 1.1, planar two-error bound).** There exist compatible ordinary complex spectral functionals $H$ on tensors placed at nonempty finite point sets $S\subset\mathbb R^2$ with $H(D_I(d))=\Delta(I)\log_2d$ for all nonempty $I\subseteq S$. On a set with $\Delta(S)>0$, $H(T)=\Delta(S)\log_2\sigma_S(T)$ for a functional $\sigma_S\ge0$ equal to $1$ on nonzero simple tensors and $0$ on the zero tensor, monotone under restriction, multiplicative under tensor products and additive on direct sums; for $I\subseteq S$ of positive diameter and $V$ on $I$,
$$
\sigma_S(V\otimes1_{S\setminus I})=\sigma_I(V)^{\Delta(I)/\Delta(S)},
$$
so adjoining or deleting trivial factors leaves $H$ unchanged. Let $P=P_2$ be the pointwise supremum of $H$ over all such complex systems on the plane. If

$$
Y=Z+G+L,\qquad Z\in2^{-b}\mathbb Z,\qquad G\in2^q\mathbb Z
$$

entrywise with $b\ge0$, $q\ge1$, and

$$
\alpha=\log_2\Bigl(1+3\frac{\|L\|_F}{\|Y\|_F}\Bigr),\qquad
\beta=\frac{b}{b+q},
$$

then whenever $\gamma=1-\alpha-\beta>0$, the planar bound is

$$
(1-\alpha-\beta)\,P(Y)-P(Z)
\le
(\alpha+\beta)\operatorname{diam}(S)\log_2D_Y+\Delta(S)\log_2 3 .
$$

Here $D_Y$ counts all entries of $Y$ including zeros. In the finite-dimensional modular version (Theorem 8.1, assuming a modular spectral $k$-flat exists, with an even modulus $D\ge2$),

$$
\gamma\,w(Y)-P_k(Z)
\le
\alpha K_L+\beta K_G+\Delta(S)h(\gamma,\alpha,\beta),
$$

where $P_k$ is the supremum over the $k$-flat, $K_A=\max\{0,P_k(A)-w(Y)\}$ for $A=L,G$, and $h(\gamma,\alpha,\beta)$ is the ternary entropy term of Section 8. The cardinality of $S$ and the basis are fixed; the constants are explicit.

**Corollary (unit triangle).** For the unit equilateral triangle and a product $Y$ of shared bits on its three vertices, the two-error bound forces at least $\frac32n-o(n)$ bits of wire capacity in some summand of a decomposition $Y^{\otimes n}=Z_n+G_n+L_n$ with $b_n/q_n\to0$ and $\|L_n\|/\|Y\|^n\to0$. The elementary count is that a pairwise wire has cost $1$ per bit while the three-terminal shared index has half-perimeter $3/2$, giving the excess $3n/2$ over $n$ bits.

## Proof architecture

1. **Ordinary spectral functionals and cuts.** The Gaussian cut integral computes the half-perimeter on products of shared indices. It is not multiplicative on sums; the proof passes to spectral points and takes the pointwise supremum over spectral functionals that are additive on direct sums, which gives the sum rule
   $$P(\sum_{\jmath}V_{\jmath})\le\Delta(S)\log_2(\sum_{\jmath}2^{P(V_{\jmath})/\Delta(S)})\le\max_{\jmath}P(V_{\jmath})+\Delta(S)\log_2m.$$

2. **Modular comparison.** For tensors with dyadic entries, $X\preceq_MY$ means that for every $\epsilon,c$ and all large $n$, $X^{\otimes n}=P_n+G_n+L_n$ where $P_n$ is a restriction of at most $2^{\epsilon n}$ copies of $Y^{\otimes n}$, $G_n\in2^{cn}\mathbb Z$, and $|L_n|\le2^{-cn}$. Monotonicity of flattening ranks under $\preceq_M$ is proved by a determinant argument modulo two.

3. **Two-error lower bound.** The high-precision lower bound (Theorem 6.1) allows a denominator exponent $h_m$, defined by $D^{h_m}N_m$ integral for the even modulus $D\ge2$ and the error tensor $N_m$, at a cost $\Delta(S)\log_2(2+h_m)$; the logarithmic term cannot be dropped. Boundary flux (Lemma 7.1) and lattice-box replication yield the two-error bound of Theorem 8.1 with the entropy term $h(\gamma,\alpha,\beta)$; the opposite-coordinate corollary gives $P_k(Z)\ge2E-O_k(1+\log_2(1+B/E))$ for $E$ binary wires.

4. **Existence of modular flats.** Section 9–15 prove that modular spectral $k$-flats exist for all $k$ by induction and trivalent-program compression; the derivation is in *Modular Spectral Flats and Cube-Exclusion Acceleration*. The theorem then yields the public two-error bound for planar point sets and the asymptotic form.

The details of the arithmetic transfer are in *Arithmetic Rate Transfer Across Places* and the public synthesis is *Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices*.

## Summary

The cost of a shared index is the half-perimeter of the convex hull of its terminals times the number of bits. The planar spectral functional satisfies the two-error bound: a small norm error and an error divisible by $2^q$ can change the value only by an $\alpha+\beta$ fraction plus an entropy/denominator term. On the unit equilateral triangle the bound gives at least $3n/2-o(n)$ bits of wire capacity in a product of shared indices.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $D_I(d)$ | Shared index of size $d$ on $I$ |
| $\Delta(I)$ | Half-perimeter of the convex hull |
| $w(Y)$ | Weighted wire cost |
| $P$ | Supremum spectral functional |
| $b,q$ | Denominator and divisibility exponents |
| $\alpha,\beta,\gamma$ | Norm, congruence and remainder parameters |
| $D_Y$ | Number of entries of $Y$ |

## Further Reading

- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- The corpus articles *The Modular Two-Error Bound and Cube-Exclusion Compression*, *Arithmetic Rate Transfer Across Places*, and *Arithmetic Tensor Geometry: The Two-Error Bound for Shared Indices*.
