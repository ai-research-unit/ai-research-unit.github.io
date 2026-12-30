# __Reduced Biquaternion Multi-Factor Registers: the Chain, the Central Involution and the Cut Bound__

## Introduction

For $n\ge2$ factors the reduced biquaternion register $A^{\otimes n}\cong\mathbb C^{2^{n}}$ (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*) carries a **chain** structure (the order of the factors and its adjacent bipartitions), a **central involution** (the exchange of the two labels of every factor), and a family of bipartitions (the **cuts**) with a bound on the correlation across a cut. This article develops these three structures.

**The results.**
1. **The chain.** The register $A^{\otimes n}$ with the factors ordered $1,\dots,n$; the **adjacent cut** at position $k$ is the bipartition $L_k=\{1,\dots,k\}\mid\{k+1,\dots,n\}$, $1\le k\le n-1$; there are $n-1$ adjacent cuts; the chain is the sequence $L_1,L_2,\dots,L_{n-1}$.
2. **The all-cuts count.** The ordered cuts (non-empty, proper) are the $2^{n}-2$ subsets $S\subset\{1,\dots,n\}$; the unordered bipartitions are $2^{n-1}-1$; the cuts of size $k$ are $\binom{n}{k}$.
3. **The central involution (the exchange).** The global factor flip $\iota=\otimes_j\mathrm{swap}_j$ on $A^{\otimes n}$: on the atomic idempotents, $\iota(f_\sigma)=f_{\bar\sigma}$ with $\bar\sigma=1-\sigma$; an involutive algebra automorphism commuting with the factor permutations, the partial traces and the exchange; it exchanges the pure states $\delta_\sigma\leftrightarrow\delta_{\bar\sigma}$ and fixes the uniform state.
4. **The exchange on the chain.** $\iota$ maps the adjacent cut at $k$ to the cut at $n-k$ with the two sides reversed: $\iota(L_k)=L_{n-k}$? — $\iota$ reverses the order of the labels: it maps the subset $S$ to the subset $\bar S$ whose indices are complemented, so the chain cut at $k$ (the first $k$ factors) maps to the cut at $n-k$.
5. **The sector structure of the register.** $A^{\otimes n}$ has the sector (informational vs material) decomposition with the sectors $A^{+,\otimes n}\cong\mathbb R^{2^{n}}$ and $A^{-,\otimes n}$? — the bar on the tensor product has the fixed algebra $\mathbb R^{2^{n}}$; the material part is $i$ times the informational part on every factor.
6. **The cut bound.** For every state and every cut $S|S^{c}$: $I(S:S^{c})=H(p^S)+H(p^{S^{c}})-H(p)\le\min(|S|,|S^{c}|)$ bits; the proof: each marginal has entropy at most its number of factors.
7. **The saturation.** The bound is attained for the classical perfectly correlated distributions $\tfrac12(\delta_{\sigma}\otimes\delta_{\sigma})$? — for the copy state $\tfrac12(\delta_{\sigma_0}+\delta_{\sigma_1})$ with $\sigma_1=\bar\sigma_0$: $I=1$ bit; for the full copy state on $S$ and $S^{c}$: $I=1$ bit; the $k$-bit saturation occurs for the distribution uniform on a set of $2^{k}$ atoms with $S$ determining $S^{c}$: $I=k$.
8. **The count of the cuts and the bound by size.** The number of cuts saturating the bound with correlation $k$ is $\binom{n}{k}$; the total correlation budget over all cuts: $\sum_S I(S:S^{c})\le\sum_S\min(|S|,|S^{c}|)$.
9. **The chain inequality.** For a chain: $H(p)\le\sum_{j=1}^{n}H(p_j)$ and $I(1:2:\cdots:n)\le?$ — the total correlation $T=\sum_jH(p_j)-H(p)$; $H(p)\ge\max_k H(p^{L_k})+H(p^{R_k})-H(p)$: the chain's cut inequalities hold simultaneously; the mutual information across the adjacent cuts satisfies $I(L_k:R_k)\le\min(k,n-k)$.

**The warning.** The cut bound is the **classical** bound $I\le\min(|S|,|S^{c}|)$ bits; it is saturated by classical copy distributions, not by GHZ states (which do not exist here).

**The boundaries.** The registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the entropy inequalities: *Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound*; the register algebra: *Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts*; the Peirce families: *Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register*.

**Notation.** $f_\sigma$ the atomic idempotents; $L_k$ the adjacent cut; $\iota$ the exchange; $I(S:S^{c})$ the mutual information; $p^S$ the marginal.

## The Chain and the Cuts

**Definition (the chain).** The register $A^{\otimes n}$ with the factors ordered; the adjacent cut at $k$ is $L_k=\{1,\dots,k\}\mid\{k+1,\dots,n\}$; the chain is the sequence of the $n-1$ adjacent cuts.

**Theorem (the count of the cuts).** The ordered cuts (non-empty, proper subsets) are $2^{n}-2$; the unordered bipartitions $2^{n-1}-1$; the adjacent ones $n-1$; the cuts of size $k$ are $\binom{n}{k}$.

*Proof.* The subsets of an $n$-set excluding $\emptyset$ and the whole: $2^{n}-2$; pairing $S$ with $S^{c}$: $2^{n-1}-1$; the adjacent ones are the $n-1$ initial segments; the binomial count.

**Theorem (the coordinate structure of a cut).** For a cut $S|S^{c}$, the algebra factors as $A^{\otimes n}=A^{\otimes S}\otimes A^{\otimes S^{c}}$; the atomic idempotents factor as $f_\sigma=f_{\sigma_S}\otimes f_{\sigma_{S^{c}}}$; the states factor as distributions on the product cube.

*Proof.* The tensor product of the algebras and the corners; the atomic coordinates.

## The Central Involution

**Definition (the exchange).** The exchange is $\iota=\otimes_j\mathrm{swap}_j$, the product of the factor swaps $(q_+,q_-)\mapsto(q_-,q_+)$ (the star of *The Common Object on the Reduced Biquaternion Algebra: Space, Star, Forms, Trace and Cone*) on every factor.

**Theorem (the properties of the exchange).** $\iota$ is an involutive algebra automorphism of $A^{\otimes n}$; on the atomic idempotents $\iota(f_\sigma)=f_{\bar\sigma}$ ($\bar\sigma=1-\sigma$); $\iota$ commutes with the factor permutations, with the partial traces ($\iota\circ\operatorname{tr}_{S^{c}}=\operatorname{tr}_{S^{c}}\circ\iota$) and with the bar; $\tau\circ\iota=\tau$; $\iota$ fixes the uniform state $2^{-n}1$.

*Proof.* The star is an involutive automorphism of $A$ fixing the trace and swapping the coordinates; the tensor product of the swaps acts on the corners by complementing the index; the partial trace sums over the complement of the index, which commutes with the complementation.

**Theorem (the exchange on the chain).** $\iota(L_k)=L_{n-k}$ with the two sides exchanged: $\iota(\{1,\dots,k\})=\{k+1,\dots,n\}$; the exchange reverses the chain.

*Proof.* The complementation of the indices maps the first $k$ to the last $k$.

## The Cut Bound

**Theorem (the cut bound).** For every state $p$ of the register and every cut $S|S^{c}$:
$$
I(S:S^{c})=H(p^S)+H(p^{S^{c}})-H(p)\le\min(|S|,|S^{c}|)\ \text{bits}.
$$

*Proof.* $H(p^S)\le|S|\log_2 2=|S|$ because $p^S$ is a distribution on $2^{|S|}$ atoms; similarly $H(p^{S^{c}})\le|S^{c}|$; and $H(p)\ge0$ gives $I\le H(p^S)+H(p^{S^{c}})\le|S|+|S^{c}|=n$; the sharper bound: $I\le\min(H(p^S),H(p^{S^{c}}))\le\min(|S|,|S^{c}|)$ since $I(S:S^{c})\le H(p^S)$ (conditioning decreases the entropy: $I=H(p^S)-H(p^S\mid S^{c})$).

**Theorem (the saturation).** The bound is attained: for a distribution uniform on $2^{k}$ atoms on which $S$ determines $S^{c}$ (a copy correlation), with $k=\min(|S|,|S^{c}|)$, one has $I=k$.

*Proof.* Let $k=|S|\le|S^{c}|$ and let $p$ be uniform on the $2^{k}$ atoms $(\tau,\tau,0,\dots,0)$ for $\tau\in\{0,1\}^{S}$: then $H(p)=k$, $H(p^S)=k$, $H(p^{S^{c}})=k$, and $I=k$.

**Corollary (the correlation budget).** $\sum_{S}I(S:S^{c})\le\sum_S\min(|S|,|S^{c}|)$; the number of cuts saturating with correlation $k$ is at most $\binom{n}{k}$; the adjacent cuts satisfy $I(L_k:R_k)\le\min(k,n-k)$.

*Proof.* Summing the cut bound over the $2^{n}-2$ ordered cuts; the count of the cuts of size $k$; the adjacent case.

## The Chain Inequalities

**Theorem (the chain subadditivity).** For the chain of the $n$ factors: $H(p)\le\sum_{j=1}^{n}H(p^{j})$ with equality iff $p$ is a product distribution; and for every $k$: $H(p)\ge H(p^{L_k})+H(p^{R_k})-H(p)$? — the inequality $H(p)\ge H(p^{L_k})-H(p^{R_k})$ is the subadditivity $I(L_k:R_k)\ge0$.

*Proof.* The subadditivity of the Shannon entropy for the partition $L_k|R_k$; the induction on $n$ for the product case.

**Theorem (the total correlation).** $T(p)=\sum_{j=1}^{n}H(p^{j})-H(p)\ge0$, vanishing iff $p$ is a product distribution; $T$ is bounded by $\sum_{j=1}^{n}1=n$; the total correlation is the sum of the interactions of the chain.

*Proof.* The chain rule: $H(p)=\sum_jH(p^j\mid j-1,\dots,1)$; conditioning decreases.

## Summary

| object | reduced |
|---|---|
| chain | the $n-1$ adjacent cuts $L_k$ |
| cuts | $2^{n}-2$ ordered; $2^{n-1}-1$ unordered; $\binom{n}{k}$ of size $k$ |
| exchange $\iota$ | $\sigma\mapsto1-\sigma$; involutive automorphism; $\iota(L_k)=L_{n-k}$ |
| cut bound | $I(S:S^{c})\le\min(|S|,|S^{c}|)$ bits |
| saturation | the classical copy distributions |
| total correlation | $T=\sum_jH(p^j)-H(p)\ge0$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $L_k$ | the adjacent cut | this article |
| $\iota$ | the exchange | this article |
| $I(S:S^{c})$ | the mutual information across the cut | this article |
| $T(p)$ | the total correlation | this article |

## Further Reading

- [Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement](reduced-biquaternion-registers-tensor-products-partial-trace-and-the-absence-of-entanglement.html), for the registers.
- [Reduced Biquaternion Entropy Inequalities: Subadditivity, Monogamy and the Cut Bound](reduced-biquaternion-entropy-inequalities-subadditivity-monogamy-and-the-cut-bound.html), for the inequalities.
- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras $\mathbb C^{2^{n}}$ and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html), for the tensor products.
- [Registers of Two-Level Factors: the Peirce Families and the Partial Trace of a Reduced Register](registers-of-two-level-factors-the-peirce-families-and-the-partial-trace-of-a-reduced-register.html), for the partial trace.
