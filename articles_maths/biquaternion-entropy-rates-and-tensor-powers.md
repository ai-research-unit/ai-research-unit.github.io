# __Biquaternion Entropy Rates and Tensor Powers__

## Introduction

For a single biquaternion state $\tilde\rho$, the **entropy rate** of the tensor-power sequence $\tilde\rho^{\otimes n}$ is the entropy per site:
$$
\lim_{n\to\infty}\frac1nS(\tilde\rho^{\otimes n})=S(\tilde\rho).
$$
For a more general sequence of register states $\tilde\rho_n$ on $\mathbb B^{\otimes n}$, the entropy rate is the asymptotic entropy per site. This article proves additivity of the biquaternion entropy under tensor products, identifies the product-state rate, proves the existence of the limit for subadditive sequences, and computes two contrasting examples: a product of maximally mixed two-level states and a chain of disjoint Bell pairs, whose total entropy rate is zero even though each cut has entropy $\ln2$.

The conventions are those of *Informational Theory on Biquaternions* and *Biquaternion Registers*. The trace on $\mathbb B^{\otimes n}$ is $2^n\mathrm{Sc}$; the entropy is $S(\tilde\rho)=-2^n\mathrm{Sc}(\tilde\rho\log\tilde\rho)$ in nats. Entropies in bits are divided by $\ln2$.

## Tensor Powers and Additivity

**Definition.** The $n$-fold tensor power of a state $\tilde\rho$ is the state
$$
\tilde\rho^{\otimes n}=\tilde\rho\otimes\cdots\otimes\tilde\rho
\quad\text{on }\mathbb B^{\otimes_{\mathbb C}n}.
$$
It is normalized because the trace is multiplicative.

**Theorem (additivity).** For states $\tilde\rho_1,\dots,\tilde\rho_n$ on arbitrary biquaternion registers,
$$
S(\tilde\rho_1\otimes\cdots\otimes\tilde\rho_n)
 =S(\tilde\rho_1)+\cdots+S(\tilde\rho_n).
$$

*Proof.* Write the spectral resolutions $\tilde\rho_i=\sum_k p_{ik}P_{ik}$. The tensor product has spectral resolution
$$
\tilde\rho_1\otimes\cdots\otimes\tilde\rho_n
 =\sum_{k_1,\dots,k_n}\Bigl(\prod_ip_{ik_i}\Bigr)
 P_{1k_1}\otimes\cdots\otimes P_{nk_n}.
$$
The eigenvalues are the products $\prod_i p_{ik_i}$. Therefore
$$
\begin{aligned}
-S(\tilde\rho_1\otimes\cdots\otimes\tilde\rho_n)
 &=\sum_{k_1,\dots,k_n}\Bigl(\prod_i p_{ik_i}\Bigr)
   \sum_j\ln p_{jk_j}\\
 &=\sum_j\Bigl(\sum_{k_j}p_{jk_j}\ln p_{jk_j}\Bigr)
   \prod_{i\ne j}\Bigl(\sum_{k_i}p_{ik_i}\Bigr)\\
 &=\sum_j\sum_{k_j}p_{jk_j}\ln p_{jk_j}
 =-\sum_jS(\tilde\rho_j).
\end{aligned}
$$
The normalization of each factor is the sum $\sum_{k_i}p_{ik_i}=1$.

**Corollary.** For a single state,
$$
S(\tilde\rho^{\otimes n})=n\,S(\tilde\rho),
$$
so the tensor-power entropy rate is
$$
\lim_{n\to\infty}\frac1nS(\tilde\rho^{\otimes n})=S(\tilde\rho).
$$
In particular, the maximally mixed two-level state has rate $\ln2$ nats per site, and a pure state has rate $0$.

## General Sequences and Subadditivity

**Definition.** For a sequence of states $\tilde\rho_n$ on $\mathbb B^{\otimes n}$, the **entropy rate** is
$$
\underline S=\liminf_{n\to\infty}\frac{S(\tilde\rho_n)}{n},
\qquad
\overline S=\limsup_{n\to\infty}\frac{S(\tilde\rho_n)}{n}
$$
when these agree, the common value is called the entropy rate.

**Theorem (subadditive limit).** Suppose the sequence is consistent in the sense that
$$
S(\tilde\rho_{n+m})\le S(\tilde\rho_n)+S(\tilde\rho_m)
\qquad(n,m\ge1).
$$
Then the limit $S(\tilde\rho_n)/n$ exists and equals $\inf_{n\ge1}S(\tilde\rho_n)/n$.

*Proof.* This is Fekete's subadditivity lemma. For completeness, let $a_n=S(\tilde\rho_n)$. Fix $k$ and write $n=qk+r$ with $0\le r<k$. Subadditivity gives $a_n\le q a_k+a_r$, hence
$$
\limsup_{n\to\infty}\frac{a_n}{n}\le\frac{a_k}{k}.
$$
Taking the infimum over $k$ gives $\limsup a_n/n\le\inf a_k/k\le\liminf a_n/n$, so all three agree.

**Proposition (rates under marginals).** Let $\tilde\rho_{1\dots n}$ be a stationary register state, so that the entropy of a block depends only on its length; write $a_n=S(\tilde\rho_{1\dots n})$. Then subadditivity gives
$$
S(\tilde\rho_{1\dots n})\le S(\tilde\rho_{1\dots k})+S(\tilde\rho_{k+1\dots n})
\ \Longrightarrow\ a_{n}\le a_k+a_{n-k}.
$$
Thus $a_n$ is subadditive and the entropy rate exists as the limit $a_n/n$. For a nonstationary sequence the limit need not exist, and the block entropy $S(\tilde\rho_{1\dots k})$ is still defined but does not by itself determine a single-rate law. The finite-width block entropy is the object in the cut bound; the total entropy rate is the object in this article. They are different quantities: the first is a boundary/block quantity, the second a volume quantity unless the state is highly correlated.

## Product States

For a product state of non-identical states,
$$
\tilde\rho_{1\dots n}=\tilde\rho_1\otimes\cdots\otimes\tilde\rho_n,
$$
additivity gives
$$
S(\tilde\rho_{1\dots n})=\sum_{i=1}^nS(\tilde\rho_i).
$$
If the local states are all equal to $\tilde\rho$, the rate is $S(\tilde\rho)$. If they vary, the limit may fail unless Cesàro averages converge; the **average entropy density** is
$$
\frac1n\sum_{i=1}^nS(\tilde\rho_i),
$$
whose limit is the entropy rate when it exists.

**Example (maximally mixed chain).** Take $\tilde\rho_i=e_t/2$ for every site. Then $S(\tilde\rho_{1\dots n})=n\ln2$ and the rate is $\ln2$ nats per site (one bit per site). This is the volume-law benchmark.

## Disjoint Bell Pairs

**Definition.** For an even number $n=2m$ of sites, let
$$
\tilde\rho_{1\dots 2m}
 =\widetilde\Pi_{\mathrm{id},\epsilon_1}^{(1,2)}\otimes\widetilde\Pi_{\mathrm{id},\epsilon_2}^{(3,4)}
 \otimes\cdots\otimes\widetilde\Pi_{\mathrm{id},\epsilon_m}^{(2m-1,2m)},
$$
where each $\widetilde\Pi_{\mathrm{id},\epsilon_k}$ is one of the Bell idempotents of $\mathbb B\otimes\mathbb B$ from *Biquaternion Registers*, embedded in the indicated pair of sites.

**Theorem.** The total state is pure, so
$$
S(\tilde\rho_{1\dots2m})=0
$$
for every $m$, and the entropy rate is $0$. Nevertheless, a block of $2k+1$ consecutive sites splits exactly one Bell pair and has entropy $\ln2$.

*Proof.* Each Bell idempotent is a rank-one projection, and a product of rank-one projections is a rank-one projection; its entropy is zero. For the block, each Bell pair contributes $\ln2$ to the entropy of a region containing exactly one of its sites and $0$ if it contains both or neither. A contiguous block of odd length $2k+1$ splits exactly one adjacent pair; hence its entropy is $\ln2$. A general contiguous block splits at most two pairs and has entropy $0$, $\ln2$, or $2\ln2$.

**Reading.** The total entropy rate is zero: the number of independent Bell pairs grows like $n/2$, but they are pure correlations and contribute no total entropy. The cut entropy, in contrast, can equal $\ln2$ at every split boundary, which is the discrete area-law bound of *Biquaternion Entropy Inequalities* with one crossing bond. The two rates are not in conflict: $S(\tilde\rho_{1\dots n})/n$ is the entropy of the whole state per site, while the cut entropy is the entropy of a block. The former is zero and the latter is $\ln2$ at the cut.

## A Classical Markov Chain

Take the two Peirce projections $\widetilde\Pi_{\mathrm{id},--},\widetilde\Pi_{\mathrm{id},++}$ at each site, and let $X_1,\dots,X_n$ be a stationary binary Markov chain represented by the diagonal register state
$$
\tilde\rho_n=\sum_{x_1,\dots,x_n}p(x_1,\dots,x_n)\,
 \widetilde\Pi_{\mathrm{id},\sigma(x_1)}\otimes\cdots\otimes\widetilde\Pi_{\mathrm{id},\sigma(x_n)},\qquad \sigma(0)=--,\quad \sigma(1)=++.
$$
The entropy is the classical Shannon entropy of the chain, and the marginal of the first $k$ symbols gives the block entropy.

**Example (binary symmetric Markov chain).** Suppose the transition matrix is
$$
P=\begin{pmatrix}1-\varepsilon&\varepsilon\\ \varepsilon&1-\varepsilon\end{pmatrix},
\qquad 0<\varepsilon<1,
$$
with stationary distribution $(1/2,1/2)$. Then
$$
S(\tilde\rho_n)=\ln2+(n-1)h_{\mathrm{nat}}(\varepsilon),
$$
and the entropy rate is
$$
\lim_{n\to\infty}\frac{S(\tilde\rho_n)}{n}=h_{\mathrm{nat}}(\varepsilon).
$$
For $\varepsilon=0$ the chain is constant, $h(0)=0$, and the rate is $0$; for $\varepsilon=1$ it alternates deterministically, $h(1)=0$, and the rate is $0$; at $\varepsilon=1/2$ the symbols are independent and the rate is $\ln2$.

*Proof.* The joint distribution is $p(x_1)\prod_{i=1}^{n-1}p(x_{i+1}|x_i)$ by the Markov property. The entropy chain rule gives
$$
S(X_1,\dots,X_n)=S(X_1)+\sum_{i=1}^{n-1}S(X_{i+1}|X_1,\dots,X_i)
=\ln2+(n-1)h_{\mathrm{nat}}(\varepsilon),
$$
because the chain is stationary and conditionally the next symbol depends only on the previous one with error probability $\varepsilon$.

## Relative Entropy Rate

For product states the relative entropy is also additive:
$$
S(\tilde\rho^{\otimes n}\|\sigma^{\otimes n})=n\,S(\tilde\rho\|\sigma).
$$
Hence the **relative entropy rate** of two product sequences is
$$
\lim_{n\to\infty}\frac1nS(\tilde\rho^{\otimes n}\|\sigma^{\otimes n})
 =S(\tilde\rho\|\sigma).
$$
The finite-n relative entropy is the exponent in the likelihood ratio test and is the quantity whose asymptotic rate is the Chernoff/Sanov rate of *Biquaternion Large Deviations and the Rate Function*.

## Summary

| quantity | definition | value |
| --- | --- | --- |
| tensor-power entropy | $S(\tilde\rho^{\otimes n})$ | $nS(\tilde\rho)$ |
| product entropy rate | $\lim S(\tilde\rho^{\otimes n})/n$ | $S(\tilde\rho)$ |
| maximally mixed two-level rate | $\tilde\rho=e_t/2$ | $\ln2$ per site |
| pure product rate | $\tilde\rho$ pure | $0$ |
| Bell-pair chain total rate | disjoint Bell pairs | $0$ |
| Bell-pair cut entropy | one Bell pair split | $\ln2$ |
| symmetric Markov rate | error $\varepsilon$ | $h_{\mathrm{nat}}(\varepsilon)$ |
| relative-entropy product rate | $\tilde\rho\|\sigma$ | $S(\tilde\rho\|\sigma)$ |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). The entropy and relative-entropy conventions.
- [Biquaternion Registers: Tensor Products, Partial Trace and Entanglement](biquaternion-registers-tensor-products-partial-trace-and-entanglement.html). Tensor products, Bell idempotents and the partial trace.
- [Entropy Rates and the Shannon–McMillan–Breiman Theorem](entropy-rates-and-the-shannon-mcmillan-breiman-theorem.html). The classical entropy-rate theorem.
- [Biquaternion Large Deviations and the Rate Function](biquaternion-large-deviations-and-the-rate-function.html). The relative-entropy rate and its large-deviation interpretation.
- [Entropy Rates and Tensor Powers on an Informational Sector](entropy-rates-and-tensor-powers-on-an-informational-sector.html). The general finite-dimensional upstream.
