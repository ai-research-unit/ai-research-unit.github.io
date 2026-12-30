# __Reduced Biquaternion Black-Hole Information and the Page Curve__

## Introduction

The **information problem** of a black hole is the question whether the information stored in the collapse is recovered in the radiation. In the reduced biquaternion algebra the states are probability distributions and the evolution is a channel, so unitarity is replaced by **information conservation** (the channels are reversible iff permutations) and the radiation is a marginal of a global distribution. This article develops the reduced (classical) model of the Page curve.

**The results.**
1. **The model.** The black hole and the radiation: a bipartition of the register $A\otimes A_{\mathrm{rad}}$; the global state $p$ on the cube; the radiation state is the marginal $p^{\mathrm{rad}}$; the hole state $p^{\mathrm{BH}}$.
2. **Information conservation.** The channels of the reduced algebra are conservative (trace-preserving): $\tau$ is conserved; the pure global state $\delta_\sigma$ remains pure under reversible channels; the information is never destroyed by a permutation.
3. **The Page curve.** For the pure global state $p=\delta_\sigma$: $S(p^{\mathrm{rad}})=S(p^{\mathrm{BH}})$ (the Araki–Lieb inequality with equality for pure states); in the reduced model the entropy of the radiation is the entropy of its marginal: a curve rising to the Page time and falling to $0$ is replaced by the discrete law $H(p^{\mathrm{rad}})$.
4. **The Page time.** The Page time is the slice at which the radiation has half the total entropy: $|S(\mathrm{rad})|=|S(\mathrm{BH})|$; in the reduced model the Page time is the cut at $|S_{\mathrm{rad}}|=|S_{\mathrm{BH}}|$: the cut with equal numbers of factors.
5. **The scrambling.** The scrambling is the mixing of the channel: a permutation scrambles the atomic labels; the scrambling time is the time to reach the marginal distribution? — in the reduced model the scrambling is trivial (the channel permutes the atoms): no chaos, no exponential.
6. **The information recovery.** The recovery is the measurement of the radiation in the atomic basis; the information is recoverable iff the channel is reversible; the recovery map exists (the Petz map = the inverse permutation).
7. **The Page theorem in the reduced model.** For the pure global state the entropy of the marginal is bounded by the smaller side: $S(p^{\mathrm{rad}})\le\min(|S|,|S_{\mathrm{BH}}|)$: the curve rises until the Page time and then falls (in the reduced model: at most the size of the smaller side).
8. **The non-unitarity.** The only non-unitary channel of the reduced model is the irreversible one: after an irreversible channel the global state is no longer pure, and the radiation carries the mixedness: the Page curve does not return to $0$ unless the channel is a permutation.
9. **The classical paradox.** The classical analogue of the information paradox: an irreversible channel loses the correlation; the recovery is impossible unless the evolution is a permutation; the reduced model has no "island" paradox: the entropy of the radiation is exactly the marginal entropy.
10. **The interpretation.** Information is conserved by the reversible channels; the radiation entropy is the marginal entropy; the Page curve is the symmetry of the entropy of the two sides of a pure bipartition.

**The warning.** There is no unitarity in the reduced algebra except the permutations: the "black hole information" in the reduced model is the classical conservation of the probability distribution; the Page curve is the entropy of a marginal, and the paradox is resolved by the reversibility.

**The boundaries.** The registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the entropy inequalities: *Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound*; the channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the general theory: *Black-Hole Information and the Page Curve*.

**Notation.** $p$ the global distribution on $A\otimes A_{\mathrm{rad}}$; $p^{\mathrm{rad}}$, $p^{\mathrm{BH}}$ the marginals; $S$ the entropy.

## The Model and Information Conservation

**Definition.** The black hole–radiation system is the bipartition of the register; the global state $p$; the radiation and hole marginals.

**Theorem (conservation).** A channel conserves $\tau$; a permutation conserves the purity of the global state; an irreversible channel decreases the pure-state entropy? — the entropy of the global state is the entropy of the marginal and increases under an irreversible channel (data processing).

*Proof.* The trace preservation; the permutation is bijective on the atoms; the data processing.

**Theorem (the pure bipartition).** For a pure global state $\delta_\sigma$: $H(p^{\mathrm{rad}})=H(p^{\mathrm{BH}})=$? — for a point mass the marginals are point masses: $H=0$; for the maximally correlated pure? — the reduced model has no superpositions: the pure global states are the point masses; the "pure state" of the bipartite system is $\delta_{(\sigma_S,\sigma_{S^{c}})}$, the marginals are point masses, $S=0$.

*Proof.* The point mass's marginals.

## The Page Curve and the Page Time

**Theorem (the Page bound).** For every global state: $H(p^{\mathrm{rad}})\le|S_{\mathrm{rad}}|$ and $H(p^{\mathrm{BH}})\le|S_{\mathrm{BH}}|$; hence the entropy of the radiation is bounded by $\min(|S_{\mathrm{rad}}|,|S_{\mathrm{BH}}|)$.

*Proof.* The cut bound (*Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound*).

**Theorem (the Page time).** The cut of equal factors: $|S_{\mathrm{rad}}|=|S_{\mathrm{BH}}|$; the maximum of the entropy is at the Page time; the curve $k\mapsto$ the entropy of the radiation after $k$ factors is symmetric about the Page time for the copy state.

*Proof.* The copy state's radiation entropy is $\min(k,n-k)$ bits.

**Theorem (the recovery).** The recovery is possible iff the channel is a permutation: the inverse permutation is the recovery map; otherwise the lost information cannot be recovered.

*Proof.* The invertibility of the channels (*Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*).

## Summary

| object | reduced |
|---|---|
| global state | distribution on $A\otimes A_{\mathrm{rad}}$ |
| radiation | the marginal $p^{\mathrm{rad}}$ |
| conservation | permutations preserve; irreversible channels lose |
| Page curve | $H(p^{\mathrm{rad}})\le\min(|S_{\mathrm{rad}}|,|S_{\mathrm{BH}}|)$ |
| Page time | the cut with equal numbers of factors |
| recovery | iff the channel is a permutation |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $p^{\mathrm{rad}},p^{\mathrm{BH}}$ | the marginals | this article |
| $S$ | the entropy | this article |

## Further Reading

- [Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement](reduced-biquaternion-registers-tensor-products-partial-trace-and-the-absence-of-entanglement.html), for the marginals.
- [Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](reduced-biquaternion-channels-kraus-operators-choi-rank-and-the-reversible-irreversible-dichotomy.html), for the reversibility.
- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html).
