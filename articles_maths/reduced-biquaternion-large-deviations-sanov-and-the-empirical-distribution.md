# __Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution__

## Introduction

For a register of $n$ factors the outcomes are i.i.d. copies of a distribution $p$ on the two-point set ($\rho(p)$ of the segment). The empirical distribution $\hat p_n$ converges to $p$, and the probability of a fluctuation is governed by the relative entropy $D(q\|p)$ (**Sanov's theorem**). This article develops the large deviations of the reduced biquaternion register.

**The results.**
1. **The empirical distribution.** For $n$ i.i.d. draws $\sigma_1,\dots,\sigma_n\in\{0,1\}$ with law $p$: $\hat p_n=(\hat p_{n,+},\hat p_{n,-})$ the relative frequencies; $\hat p_n\in\Delta$; $\mathbb E\hat p_n=p$.
2. **The law of large numbers.** $\hat p_n\to p$ almost surely and in probability; the mean-squared error $\mathbb E\|\hat p_n-p\|^{2}=\tfrac{1}{n}\operatorname{Var}(\sigma)=\tfrac{p(1-p)}{n}$.
3. **The Sanov theorem.** For every closed $F\subset\Delta$ and open $G\supset\Delta$: $\limsup_n\tfrac1n\ln\mathbb P(\hat p_n\in F)\le-\inf_{q\in F}D(q\|p)$, $\liminf_n\tfrac1n\ln\mathbb P(\hat p_n\in G)\ge-\inf_{q\in G}D(q\|p)$; the rate function is the relative entropy $D(\cdot\|p)$.
4. **The Cramér theorem.** For the empirical mean $\tfrac1n\sum_j\sigma_j$: $\mathbb P(\tfrac1n\sum\sigma_j\ge a)\approx e^{-n\,I(a)}$ with $I(a)=\sup_\lambda[\lambda a-\ln(p e^{\lambda}+(1-p))]$: the Legendre transform of the log-moment generating function.
5. **The type method.** A type of length $n$ is a pair of counts $(k,n-k)$; the probability of a given sequence of type $q=(k/n,1-k/n)$ is $e^{-n[H(q)+D(q\|p)]}$ (natural logarithms); the number of such sequences is $e^{nH(q)}$; the trade-off gives Sanov.
6. **The contraction principle.** The rate function of a transformed variable $T\hat p_n$ is $\inf_{q:Tq=y}D(q\|p)$; in particular the rate of the outcome of a channel at the value $y$ is the infimum of $D$ over the fibres.
7. **The information-theoretic reading.** $D(q\|p)$ is the cost in bits of the mismatch between the empirical frequency $q$ and the true law $p$; the $n$-fold i.i.d. probability of the type $q$ is $2^{-n[H(q)+D(q\|p)]}$: the entropy counts the multiplicity and the relative entropy the bias.
8. **The hypothesis testing.** The error exponents of the binary testing between $p$ and $q$: the second-kind exponent is $D(p\|q)$ (the Chernoff–Stein lemma); the Chernoff exponent is $-\ln\inf_{s\in[0,1]}\sum_jp_j^{1-s}q_j^{s}$.
9. **The Gaussian case.** For the sample mean of the $\pm1$ variable: the rate is the quadratic $\tfrac{1}{2p(1-p)}(a-p)^{2}$ in the natural-log convention, matching the Cramér function near $a=p$.
10. **The interpretation.** Large deviations quantify the exponentially small probability that the empirical frequency of a memory deviates from the true law by the relative entropy; the exponent is a "distance" in the information geometry of the segment.

**The warning.** The conventions: in the information theory the logarithm is base $2$ (so exponents are $\tfrac{1}{n}\log_2$ with $D$ in bits); in the probability theory the logarithms are natural and the rate function is $D$ in nats. The two differ by $\ln2$.

**The boundaries.** The entropy: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the general theory: *Large Deviations and Sanov's Theorem for Informational Spectra*; the Cramér theory: *Cramér's Theorem and the Empirical Mean*.

**Notation.** $p$ the true law; $\hat p_n$ the empirical distribution; $D(q\|p)$; $H(q)$; $I(a)$ the Cramér rate.

## The Empirical Distribution

**Definition.** $\hat p_{n,\sigma}=\tfrac1n\#\{j:\sigma_j=\sigma\}$; $\hat p_n\in\Delta$; $\mathbb E\hat p_n=p$.

**Theorem (the convergence).** $\hat p_n\to p$ a.s.; $\mathbb E\|\hat p_n-p\|^{2}=\tfrac{p(1-p)}{n}$; $\mathbb P(|\hat p_{n,+}-p|\ge\epsilon)\le2e^{-2n\epsilon^{2}}$ (Hoeffding).

*Proof.* The strong law; the variance of a Bernoulli average; Hoeffding's inequality.

## Sanov and Cramér

**Theorem (Sanov).** With the rate function $D(\cdot\|p)$: for closed $F$ and open $G$ in $\Delta$, $\limsup\tfrac1n\ln\mathbb P(\hat p_n\in F)\le-\inf_FD(q\|p)$ and $\liminf\tfrac1n\ln\mathbb P(\hat p_n\in G)\ge-\inf_GD(q\|p)$.

*Proof.* The type method (below): the probability of a type $q$ is $e^{-n[H(q)+D(q\|p)]}$ times the number $e^{nH(q)}$ of sequences of that type, giving $e^{-nD(q\|p)}$; the union bound over the polynomially many types gives Sanov.

**Theorem (Cramér).** For the empirical mean $\bar\sigma_n=\tfrac1n\sum_j\sigma_j$: $\mathbb P(\bar\sigma_n\ge a)\le e^{-nI(a)}$ with $I(a)=\sup_\lambda(\lambda a-\ln(pe^{\lambda}+(1-p)))$; the rate is the Legendre transform; near $a=p$ it is $\tfrac{(a-p)^{2}}{2p(1-p)}$.

*Proof.* The Chernoff bound; the Legendre duality; the second-order Taylor expansion.

**Theorem (the type method).** $P(q)=2^{-n[H(q)+D(q\|p)]}$ (base $2$): the entropy counts the number of sequences of type $q$ and the relative entropy the bias of the type.

*Proof.* $p^{\text{type}}\cdot\#\{\text{sequences}\}=\prod_jp_j^{nq_j}\cdot e^{nH(q)}$.

## The Contraction Principle and the Testing

**Theorem (the contraction).** For a map $T$ of the segment: the rate of $T\hat p_n$ at $y$ is $\inf\{D(q\|p):Tq=y\}$.

*Proof.* The contraction principle for Sanov; the fibres of $T$.

**Theorem (the Chernoff–Stein lemma).** The optimal exponent of the second-kind error in testing $p$ against $q$ from $n$ samples is $D(p\|q)$ (nats); the Chernoff exponent is $-\ln\inf_{s\in[0,1]}\sum_jp_j^{1-s}q_j^{s}$.

*Proof.* The likelihood ratio test; the KL divergence as the exponent.

## The Geometry of the Segment

**Theorem (the rate function is the Bregman divergence).** The negative entropy is the Bregman generator: $D(q\|p)=H(q)-$? — $D(q\|p)=\sum_jq_j\ln\tfrac{q_j}{p_j}$ is the Bregman divergence of the convex function $-\sum q_j\ln q_j$ (the negative entropy): $D(q\|p)=(-H^{\mathrm{nat}}(q))-(-H^{\mathrm{nat}}(p))-\langle\nabla(-H^{\mathrm{nat}})(p),q-p\rangle$? — the Bregman divergence is the relative entropy in the exponential family coordinates.

*Proof.* The Legendre duality between the entropy and the log-partition function.

**Theorem (the information geometry).** The Fisher information metric of the segment is $g_{pp}=\tfrac{1}{p(1-p)}$ (in nats); the rate function is locally the squared Fisher distance: $D(q\|p)=\tfrac12g_{pp}(q-p)^{2}+O((q-p)^{3})$; the Cramér rate near $p$ matches.

*Proof.* The second derivative of the relative entropy at the diagonal.

## Summary

| object | reduced |
|---|---|
| empirical distribution | $\hat p_n$ on the segment |
| Sanov | rate $D(q\|p)$ |
| Cramér | rate $I(a)$ = Legendre transform; local $\tfrac{(a-p)^2}{2p(1-p)}$ |
| type | $P(q)=2^{-n[H(q)+D(q\|p)]}$ |
| contraction | $\inf_{Tq=y}D(q\|p)$ |
| testing | Chernoff–Stein exponent $D(p\|q)$ |
| geometry | $g_{pp}=\tfrac{1}{p(1-p)}$; $D$ is the Bregman divergence |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\hat p_n$ | empirical distribution | this article |
| $D(q\|p)$ | rate function | this article |
| $I(a)$ | Cramér rate | this article |

## Further Reading

- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the relative entropy.
- [Large Deviations and Sanov's Theorem for Informational Spectra](large-deviations-on-an-informational-sector.html), for the general theory.
- [Cramér's Theorem and the Empirical Mean](large-deviations-and-the-rate-function.html), for the Cramér theory.
