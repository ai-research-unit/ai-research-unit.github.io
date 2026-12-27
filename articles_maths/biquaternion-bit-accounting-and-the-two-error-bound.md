# __Biquaternion Bit Accounting and the Two-Error Bound__

## Introduction

The biquaternion instance of the two-error bound of [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html) is the algebra
$$
A=\mathbb B\cong\mathbb C^4\cong\mathbb R^8,
\qquad
A\cong M_2(\mathbb C),
\qquad
d=\dim_{\mathbb C}A=4,
$$
with the coordinate lattice of [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html). This article records the identification of the lattice bits with the two-error parameters $\alpha,\beta,\gamma$, the shared index of size $d=4$, the ternary counting entropy and the status of the bound as a lower-bound theory. It is a bridge: the theorem is [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html) and its informational form is [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html); no theorem of Part IV is reproved here.

The distinctions that the article is written to preserve are:
- the bits counted in the dyadic lattice and the congruence class are **coordinate bits**, not a von Neumann entropy and not an entanglement measure;
- the ternary entropy $h(\gamma,\alpha,\beta)$ is the **counting entropy** of the three error classes, not the entropy of a reduced state;
- the two-error bound is a **lower bound** on the cost of a tensor with two errors; it does not prove the Riemann hypothesis, the ABC conjecture or Schanuel's conjecture, and no statement in the corpus does;
- the parameter $\beta$ is the dyadic fraction $b/(b+q)$ of the per-coordinate bit budget (the congruence class carries $q/(b+q)$), not a state-space parameter and not a probability of a reduced state.

## The Shared Index of the Biquaternion Algebra

**Definition.** In a chosen biquaternion basis $e_1,\dots,e_4$ of the complex vector space $\mathbb B$ (the basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$ in the quaternion convention), the shared index of the algebra factor is
$$
D_I(4)=\sum_{j=1}^{4}\bigotimes_{x\in I}e_j ,
$$
with factor $e_t$ at the points outside $I$.

**Proposition.** Across any cut $I=S_1\sqcup S_2$, the flattening of $D_I(4)$ is the identity $I_4$; its flattening rank is $4$; its reduced slice is $I_4/4$; and its entropy is
$$
S(\rho_{S_1})=\log_2 4=2\ \text{bits}.
$$
The equality $2^{S}=\operatorname{rank}$ of [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html) holds on this shared index, and only there as an equality case.

*Proof.* The tensor is $\sum_{j=1}^{4}e_j\otimes e_j$ across the cut; the flattening matrix is $\sum_j e_j e_j^{\mathsf T}=I_4$; the reduced slice is $I_4/4$; its entropy is $-\sum_{j=1}^{4}\frac14\log_2\frac14=2$ bits. $\square$

**The entropy here is the reduced-slice entropy of the shared index**, not the coordinate bit count of the next section; the two coincide numerically only on the maximally mixed slice $I_4/4$, and the identity $2^S=\operatorname{rank}$ is the equality case of the rank-entropy inequality, not a general identity.

## The Coordinate Bit Count

**The lattice.** In the quaternion basis, an element is
$$
\tilde Q=z_0e_t+z_1\vec e_x+z_2\vec e_y+z_3\vec e_z,
\qquad z_m=a_m+ib_m,\quad a_m,b_m\in\mathbb R,
$$
so $\tilde Q$ has four complex coordinates and eight real coordinates. The dyadic lattice is $\Lambda_b=2^{-b}\mathbb Z[i]^4$, and congruence modulo $2^q$ is difference in $2^q\mathbb Z[i]^4$; see [Biquaternion Bit Accounting](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html).

**The count.** On the full eight-real-coordinate algebra:
- congruence modulo $2^q$ fixes $8q$ bits;
- a dyadic denominator $2^{-b}$ carries $b$ fractional bits per real coordinate;
- the congruence-sector parameter is
$$
\beta=\frac{b}{b+q},
$$
the dyadic fraction of the per-coordinate bit budget (the complement $q/(b+q)$ is the congruence-class fraction), as defined in [Biquaternion Bit Accounting](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html); for $b=3$, $q=2$ it is $\beta=3/5=0.6$.

On the Hermitian slice $\mathbb B_\Psi$, which has four real coordinates, congruence modulo $2^q$ fixes $4q$ bits; the congruence-sector parameter retains the same definition $\beta=b/(b+q)$ with $b,q$ the same per-coordinate counts. The numbers at $b=3,q=2$ are:
$$
\text{full algebra: }8q=16\ \text{congruence bits},\qquad
\text{Hermitian slice: }4q=8\ \text{congruence bits},\qquad
\beta=0.6 .
$$

**The small-error parameter.** For a tensor decomposition $Y=Z+G+L$ with small error $L$ of norm $\lVert L\rVert_F$, the small-error fraction is
$$
\alpha=\log_2\bigl(1+3\lVert L\rVert_F/\lVert Y\rVert_F\bigr),
$$
as in [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html); the lower-bound fraction is
$$
\gamma=1-\alpha-\beta ,
$$
and the regime in which the bound is informative is $\gamma>0$.

**The three fractions.** At $b=3$, $q=2$, $\epsilon=\lVert L\rVert_F/\lVert Y\rVert_F=0$ (no small error), $\alpha=0$ and $\gamma=1-\beta=0.4$; for a nonzero small error $\alpha$ increases and $\gamma$ decreases until the bound becomes non-informative when $\alpha+\beta\ge1$. The fractions satisfy $\alpha,\beta,\gamma\ge0$ and $\alpha+\beta+\gamma=1$ when the bound applies.

## The Biquaternion Instance of the Modular Two-Error Bound

**The theorem (statement; Theorem 8.1 of Part IV).** Assume a modular spectral $k$-flat exists. Let $P_k$ be the supremum of ordinary values on the flat, let $h$ be the ternary entropy in bits, and let $K_A=\max\{0,P_k(A)-w(Y)\}$ for $A=L,G$. If $\gamma>0$, then
$$
\gamma\,w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)\,h(\gamma,\alpha,\beta),
$$
where
$$
h(\gamma,\alpha,\beta)=-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta,
\qquad \gamma+\alpha+\beta=1 .
$$

**The biquaternion values.** For $\mathbb B$ with $d=4$:
- the shared index is $D_I(4)$ of flattening rank $4$ and reduced-slice entropy $2$ bits;
- the coordinate counts are $8q=16$ congruence bits on the full algebra and $4q=8$ on the Hermitian slice, with $b=3,q=2$;
- the fractions are $\alpha=\log_2(1+3\lVert L\rVert_F/\lVert Y\rVert_F)$, $\beta=b/(b+q)$, $\gamma=1-\alpha-\beta$;
- the entropy term is $\Delta(S)h(\gamma,\alpha,\beta)$, the ternary counting entropy of the three classes of corrections, not the $2$-bit reduced-slice entropy of the shared index and not the von Neumann entropy of any biquaternion register state.

**The bound is a lower bound.** It forbids a cheap decomposition of a tensor with a small error and a congruence error; it is not an upper bound, not a construction, and not a positivity statement. In particular it does not establish the Riemann hypothesis, the ABC conjecture or Schanuel's conjecture. For the biquaternion algebra the statement is the general theorem applied at $A=\mathbb B$; no special biquaternion improvement is claimed.

## What the Bits Are and Are Not

**Coordinate bits.** The bits $8q$, $4q$, $b$ are bits of the coordinates of $\tilde Q$ in the lattice $\Lambda_b$ and the congruence class modulo $2^q$. They count the precision of an element of $\mathbb B$ or of its Hermitian slice. They are not the von Neumann entropy of a state and not an entanglement measure; the warning is stated in [Biquaternion Bit Accounting](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html) and holds here.

**Counting entropy.** The ternary entropy $h(\gamma,\alpha,\beta)$ is the Shannon entropy of a three-outcome type; it counts the type class of correction placements in the two-error bound and is multiplied by the half-perimeter $\Delta(S)$. It has no state space, no reduced slice and no monotonicity under the restriction order; it is not a spectral point and not a von Neumann entropy.

**The shared-index entropy.** The value $2$ bits for $D_I(4)$ is the von Neumann entropy of the reduced slice $I_4/4$ of a maximally entangled shared index; it is the equality case of $2^S=\operatorname{rank}$ and is not the coordinate bit count $4q$ or $8q$ and not the ternary entropy. The three numbers $2$, $4q$ (or $8q$), and $h(\gamma,\alpha,\beta)$ are different quantities attached to different objects; the article records them side by side so that they are not conflated.

**Two-error bound versus entropy inequalities.** The entropy inequalities of [Biquaternion Entropy Inequalities](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html) concern reduced states of biquaternion registers; the two-error bound concerns lattice approximations of tensors and spectral functionals of placements. The two theories share the algebra $\mathbb B$ and the spectral point language, but neither implies the other; in particular $S(\rho_A)\le\lvert\partial A\rvert\ln2$ (cut-factorized) and $\gamma w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)h$ are different inequalities.

## Summary

| object | biquaternion value / statement |
|---|---|
| algebra | $\mathbb B\cong M_2(\mathbb C)$, $d=\dim_{\mathbb C}\mathbb B=4$ |
| shared index | $D_I(4)$; flattening rank $4$; reduced slice $I_4/4$; entropy $2$ bits |
| coordinate lattice | $\Lambda_b=2^{-b}\mathbb Z[i]^4$; full algebra $8$ real coordinates, Hermitian slice $4$ |
| congruence bits | $8q$ on the full algebra, $4q$ on the Hermitian slice; at $b=3,q=2$: $16$ and $8$ |
| congruence-sector parameter | $\beta=b/(b+q)$ (dyadic fraction; congruence class $q/(b+q)$); at $b=3,q=2$: $0.6$ |
| small-error fraction | $\alpha=\log_2(1+3\lVert L\rVert_F/\lVert Y\rVert_F)$ |
| lower-bound fraction | $\gamma=1-\alpha-\beta$; informative when $\gamma>0$ |
| counting entropy | $h(\gamma,\alpha,\beta)=-\sum P_i\log_2P_i$; not a von Neumann entropy |
| modular bound | $\gamma w(Y)-P_k(Z)\le\alpha K_L+\beta K_G+\Delta(S)h(\gamma,\alpha,\beta)$ |
| status | lower-bound theory; not a proof of RH, ABC or Schanuel |

## Further Reading

- [Biquaternion Bit Accounting: Congruence, Dyadic Approximation and Bit Loss](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html). The coordinate lattice and the bit counts.
- [The Two-Error Bound on an Informational Sector](the-two-error-bound-on-an-informational-sector.html). The general informational form and the biquaternion instance.
- [The Modular Two-Error Bound and Cube-Exclusion Compression](the-modular-two-error-bound-and-cube-exclusion.html). Theorem 8.1 and the entropy term.
- [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html). The rank-entropy inequality and the ternary counting entropy.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The entropy inequalities of the biquaternion registers.
- [Biquaternion Spectral Points and Entanglement Entropy: What Equality Cannot Hold](biquaternion-spectral-points-and-entanglement-entropy-what-equality-cannot-hold.html). The non-equality statement.
