# __Biquaternion Spectral Points and Entanglement Entropy: What Equality Cannot Hold__

## Introduction

On the biquaternion factor spaces $V_x=\mathbb C^4$ (the algebra factor) and $V_x=\mathbb C^2$ (the module factor), a tensor placement has a flattening rank, a reduced slice and an entropy. This article records the exact relation between them in the biquaternion setting:
$$
2^{S(\rho_S(T))}\ \le\ \operatorname{rank}_{S:S^c}(T),
$$
with equality if and only if the nonzero Schmidt weights of $T$ across the cut are all equal; and it records what equality cannot hold: the entropy of a reduced slice is not a spectral point, it is not equal to a flattening rank in general, it is not equality at all cuts at once, it is not the ternary counting entropy and it is not the coordinate bit count. The general statements and proofs are in [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html), and the biquaternion spectral points are in [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html); the warnings there are here made explicit with the biquaternion numbers. No general definition is repeated, and no proof is claimed beyond the specialisation.

The biquaternion factor spaces are those of [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html):
- for the algebra factor, $V_x=\mathbb C^4\cong\mathbb B$ with basis $\{e_t,\vec e_x,\vec e_y,\vec e_z\}$;
- for the module factor, $V_x=\mathbb C^2\cong S$, the two-level carrier;
- the two representations are fixed throughout a placement and are not mixed in a single tensor.

Entropies are in bits in this article.

## The Exact Relation

**Definitions.** For a nonzero placement $T\in V_S\otimes V_{S^c}$ and the cut $S:S^c$, let $M=T_{S:S^c}$ be the flattening, $r=\operatorname{rank}M$ its rank, $\sigma_1\ge\cdots\ge\sigma_r>0$ the nonzero singular values and $p_i=\sigma_i^2/\lVert T\rVert^2$ the Schmidt weights. The reduced slice is
$$
\rho_S(T)=\frac{M^*M}{\lVert T\rVert^2},
\qquad
S(\rho_S(T))=-\sum_{i=1}^{r}p_i\log_2 p_i .
$$

**Theorem (exact relation).** For every nonzero placement and every cut,
$$
S(\rho_S(T))\le\log_2 r=\log_2\operatorname{rank}_{S:S^c}(T),
\qquad\text{equivalently}\qquad
2^{S(\rho_S(T))}\le r,
$$
with equality if and only if $p_1=\cdots=p_r=1/r$, that is, if and only if $T$ is maximally entangled across the cut. In particular the equality $2^{S}=r$ is an equality case, not an identity; it is relative to the cut; and it fails whenever the nonzero Schmidt weights are unequal.

*Proof.* This is the rank-entropy inequality of [Spectral Points and Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html), applied to the matrix $M$; the biquaternion factor spaces are finite-dimensional complex vector spaces, so the singular-value argument is unchanged. $\square$

**The equality cases on the biquaternion representatives.** For the GHZ state $\frac1{\sqrt2}(v_{000}+v_{111})$ in $S^{\otimes3}=(\mathbb C^2)^{\otimes3}$ with a single-factor cut, the flattening rank is $2$, the weights are $(1/2,1/2)$, $S=1$ bit and $2^S=2=r$: equality. For the W state $\frac1{\sqrt3}(v_{001}+v_{010}+v_{100})$ with a single-factor cut, the flattening rank is $2$, the weights are $(2/3,1/3)$, $S=h_2(1/3)=0.918296\ldots$ bits and $2^S=1.889\ldots<2=r$: strict inequality. For the balanced two-term state at a two-factor cut, the same equality holds; for the one-excitation state it does not. For the simple tensor $e_0\otimes e_0$, $r=1$, $S=0$ and $2^S=1=r$: the trivial equality, not entanglement.

**Where equality cannot hold.** If the nonzero Schmidt weights are unequal (a generic cut of a generic state, and the W state at a single-factor cut), then $2^S<r$ strictly. If the tensor is simple across the cut, $2^S=1=r$ is the normalization of a spectral point, not an entanglement equality. If the cut changes, the rank and the weights change; a state maximally entangled across one cut need not be maximally entangled across another. No spectral point other than the flattening rank can replace $r$ in a general equality: a spectral point is an integer-valued (or normalized multiplicative) monotone functional, whereas $2^S$ is a real number between $1$ and $r$.

## The Entropy Is Not a Spectral Point: Biquaternion Counterexamples

A spectral point on placements is normalized on simple tensors, multiplicative under tensor products, additive under direct sums in separate blocks, and monotone under the restriction order, as in [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html). The exponential $\sigma_S(T)=2^{S(\rho_S(T))}$ satisfies normalization and multiplicativity, but fails monotonicity and direct-sum additivity. The following examples live in the biquaternion module factor $S\cong\mathbb C^2$ (and in the algebra factor $\mathbb C^4$ using the first two basis vectors), so they are placements on biquaternion factor spaces.

**Counterexample (monotonicity fails).** Let
$$
T=e_0\otimes e_0+2\,e_1\otimes e_1\in\mathbb C^2\otimes\mathbb C^2,
$$
with $S=\{1\}$ the cut, and let $L=\operatorname{diag}(1,\tfrac12)$ on the first factor. Then
$$
T'=(L\otimes I)T=e_0\otimes e_0+e_1\otimes e_1,
$$
so $T'\le T$ in the restriction order. The Schmidt weights are:
- $T$: $(1/5,4/5)$, $S=h_2(1/5)=0.721928\ldots$ bits, $2^S=1.649385\ldots$;
- $T'$: $(1/2,1/2)$, $S=1$ bit, $2^S=2$.
Both have flattening rank $2$, but $S(\rho_S(T'))=1>0.721928=S(\rho_S(T))$. Hence neither $S$ nor $2^S$ is monotone under restriction; the flattening rank, being $2$ on both, is not contradicted.

**Counterexample (direct-sum additivity fails).** In separate blocks take
$$
T_1=e_0\otimes e_0,\qquad T_2=2\,e_1\otimes e_1 .
$$
Each has flattening rank one and entropy $0$, $2^{S}=1$. The direct sum $T_1\oplus T_2$ has flattening $\operatorname{diag}(1,2)$, weights $(1/5,4/5)$ and entropy $h_2(1/5)=0.721928\ldots$ bits, so
$$
2^{S(\rho_S(T_1\oplus T_2))}=1.649385\ldots\ \ne\ 1+1=2=2^{S(T_1)}+2^{S(T_2)}.
$$
The flattening rank is additive here, $2=1+1$, so the failure belongs to the entropy and not to the rank. Hence $S$ and $2^S$ are not direct-sum additive and are not spectral points.

**Consequence.** The entropy of a reduced slice is not to be counted among the spectral points of [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html). The flattening ranks and the support functionals are the spectral points; the entropy is a concave function of a state and an entanglement measure on pure bipartite cuts, related to the rank only by the one-sided inequality above.

## What Other Equalities Cannot Hold

**Not the counting entropy.** The ternary entropy of the two-error bound,
$$
h(\gamma,\alpha,\beta)=-\gamma\log_2\gamma-\alpha\log_2\alpha-\beta\log_2\beta,
\qquad \gamma+\alpha+\beta=1,
$$
is the Shannon entropy of a three-outcome type; it counts the type class of corrections and has no state space, no reduced slice and no tensor placement argument. It is not the reduced-slice entropy $S(\rho_S(T))$, even when both are written in bits, and it is not a spectral point. The two appear together in [Biquaternion Bit Accounting and the Two-Error Bound](biquaternion-bit-accounting-and-the-two-error-bound.html).

**Not the coordinate bit count.** The bits $8q$ or $4q$ of the dyadic/congruence lattice of [Biquaternion Bit Accounting](biquaternion-bit-accounting-congruence-dyadic-approximation-and-bit-loss.html) count coordinate precision; they are not $S(\rho_S(T))$ and not $2^S$. For example, the shared index $D_I(4)$ has reduced-slice entropy $2$ bits, while the full biquaternion lattice at $q=2$ carries $8q=16$ congruence bits; the numbers $2$ and $16$ are attached to different objects.

**Not the asymptotic spectrum and not the entropy rate.** The asymptotic spectrum of Strassen is a compact set of multiplicative monotone functionals on tensor placements; the maximum of its points is the asymptotic rank $R_\infty$, and none of its points is the von Neumann entropy. The entropy rate $h(\rho)=\lim_n S(\rho_n)/n$ is a limit of state entropies and has no tensor-rank argument. The phrase "asymptotic entropy spectrum" does not identify these two objects; the biquaternion versions are in [Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum](biquaternion-asymptotic-tensor-rank-and-the-asymptotic-spectrum.html) and the general warning is in [Spectral Points and Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html).

**Not all cuts at once.** A tensor in $(\mathbb C^2)^{\otimes3}$ has three single-factor cuts; the GHZ state is maximally entangled (equal weights, $2^S=r=2$) at each single-factor cut, while the W state has unequal weights at each and satisfies strict inequality $2^S=1.889<2$ at each. In a two-factor tensor the two sides of the cut have the same nonzero spectrum, so the entropy is the same on both sides; in a three-factor tensor different cuts have different spectra and no single equality can hold across all of them unless every cut is maximally entangled in the same tensor, which is the exceptional case.

**Not a tensor rank.** The flattening rank and the entropy read one cut at a time; the tensor rank of the W state $\frac1{\sqrt3}(e_{001}+e_{010}+e_{100})$ is $3$, and no single flattening rank (which is $2$ at each single-factor cut) and no reduced-slice entropy sees the value $3$. The flattening rank is a lower bound on the tensor rank, not an equality in general.

## Summary

| statement | value / status |
|---|---|
| exact relation | $2^{S(\rho_S(T))}\le r=\operatorname{rank}_{S:S^c}(T)$ |
| equality case | iff the nonzero Schmidt weights are equal (maximally entangled across the cut) |
| GHZ, single-factor cut | $r=2$, weights $(1/2,1/2)$, $S=1$ bit, $2^S=2$: equality |
| W, single-factor cut | $r=2$, weights $(2/3,1/3)$, $S=0.918296\ldots$ bits, $2^S=1.889\ldots<2$: strict |
| monotonicity counterexample | $T=e_0\otimes e_0+2e_1\otimes e_1$, $L=\operatorname{diag}(1,1/2)$; $S(T')=1>S(T)=0.721928$ bits; ranks both $2$ |
| direct-sum counterexample | $T_1=e_0\otimes e_0$, $T_2=2e_1\otimes e_1$; $2^{S(T_1\oplus T_2)}=1.649385\ne2$; ranks add |
| counting entropy | not a von Neumann entropy; no state space |
| coordinate bits | $8q$/$4q$; not a von Neumann entropy |
| spectral points | flattening ranks and support functionals; not the von Neumann entropy |
| asymptotic spectrum vs entropy rate | distinct objects; no identification |

## Further Reading

- [Spectral Points and Entropy: Rank, von Neumann and the Counting Entropy](spectral-points-and-entropy-rank-von-neumann-and-the-counting-entropy.html). The general theorem, the counterexamples and the distinctions.
- [Biquaternion Spectral Points and the Restriction Order](biquaternion-spectral-points-and-the-restriction-order.html). The biquaternion placements and spectral points.
- [Biquaternion Asymptotic Tensor Rank and the Asymptotic Spectrum](biquaternion-asymptotic-tensor-rank-and-the-asymptotic-spectrum.html). The biquaternion asymptotic spectrum.
- [Biquaternion Three-Factor Registers: GHZ, W and the Tangle](biquaternion-three-factor-registers-ghz-w-and-the-tangle.html). The GHZ and W values.
- [Biquaternion Bit Accounting and the Two-Error Bound](biquaternion-bit-accounting-and-the-two-error-bound.html). The coordinate bits and the counting entropy.
- [Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html). The biquaternion entropy values.
- [Biquaternion Replica Moments and the Area Law](biquaternion-replica-moments-and-the-area-law.html). The replica moments and the area-law hypothesis.
