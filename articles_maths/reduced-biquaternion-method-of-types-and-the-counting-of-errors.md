# __Reduced Biquaternion Method of Types and the Counting of Errors__

## Introduction

A **type** of a string $\sigma\in\{0,1\}^{n}$ is the pair of counts $(k,n-k)$ of the two atomic idempotent labels, i.e. the empirical distribution $\hat p_n\in\Delta$ of the reduced biquaternion register (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*). The **method of types** organizes the strings by their type and yields the exact combinatorial proofs of the description length, the large deviations and the coding theorems. This article develops the types, the counting, the typical set and the counting of errors.

**The results.**
1. **The type.** For $\sigma\in\{0,1\}^{n}$: the type $q=(k/n,1-k/n)\in\Delta$; the set $T_Q$ of the strings of type $q$; the **type class size** $|T_q|=\binom{n}{k}$.
2. **The probability of a type class.** For the source $\rho(p)$: $P(T_q)=|T_q|\,p^{k}(1-p)^{n-k}$; in base $2$, $\tfrac1n\log_2P(T_q)=-H(q)-D(q\|p)+O(\tfrac{\log n}{n})$.
3. **The exact size.** $\tfrac{1}{n+1}2^{nH(q)}\le|T_q|\le2^{nH(q)}$; $\binom{n}{k}\le2^{nH(q)}$.
4. **The number of types.** The types are the points $q\in\Delta$ with denominators $n$: there are $n+1$ of them; the total number of strings is $2^{n}=\sum_{q}|T_q|$.
5. **The typical set.** For the source $p$: $T_n^\epsilon=\{q:|\hat q-p|\le\epsilon\}$; $P(T_n^\epsilon)\to1$; $|T_n^\epsilon|\le2^{n(H(p)+\epsilon)}$ and $\ge(1-o(1))2^{n(H(p)-\epsilon)}$.
6. **The large-deviation estimate.** For the type $q$ with $k=nq$: $P(\hat q_n=q)=|T_q|p^{k}(1-p)^{n-k}=\binom nk p^k(1-p)^{n-k}$; the exponential rate $D(q\|p)$ (Sanov, *Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution*).
7. **The counting of errors.** For a code $\mathcal C$ and the channel $W$: the number of received words at distance $t$ from a codeword is $\binom nt$; the average error probability of a random code is bounded by $\tfrac{M}{2^{n}}\sum_{t}\binom nt W^{t}$ (the sphere-packing count); the Chernoff exponent follows.
8. **The channel coding estimate.** For the general binary channel $W=|W(y\mid x)|$: the probability of a received string of type $r$ given a transmitted string of type $q$ is $\approx2^{-nD(r\|Wq)}$; the union bound over the codewords of the wrong type gives the random coding bound.
9. **The conditional type.** For a joint type $q_{xy}$ of the pair $(X^{n},Y^{n})$: the conditional type $q_{y\mid x}$; the counting $2^{nH(Y\mid X)}$ of the conditionally typical sequences; the relative entropy identity $D(q_{xy}\|p\times W)=D(q_x\|p)+D(q_{y\mid x}\|W\mid q_x)$, hence the data processing $D(q_{xy}\|p\times W)\ge D(q_y\|pW)$.
10. **The interpretation.** The type is the empirical state of the reduced register; the entropy counts the strings; the relative entropy measures the bias; the error counting is the counting of the strings around the codewords.

**The warning.** The number of types is $n+1$, polynomial in $n$, which is why the union bound over the types is sharp; the type class is the level set of the empirical distribution.

**The boundaries.** The large deviations: *Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution*; the description length: *Reduced Biquaternion Description Length and Prefix Codes*; the codes: *Reduced Biquaternion Codes: Rate, Capacity and the Asymptotic Picture*; the method of types: *The Method of Types*.

**Notation.** $q$ a type; $T_q$ the type class; $|T_q|=\binom nk$; $H(q)$; $D(q\|p)$; $T_n^\epsilon$ the typical set.

## The Types and the Counting

**Definition.** The type of $\sigma$ is $q_\sigma=(\tfrac1n\#\{j:\sigma_j=1\},\tfrac1n\#\{j:\sigma_j=0\})$; $T_q=\{\sigma:q_\sigma=q\}$.

**Theorem (the size).** $|T_q|=\binom{n}{k}$ for $q=(k/n,1-k/n)$; $\tfrac{1}{n+1}2^{nH(q)}\le|T_q|\le2^{nH(q)}$; $\sum_q|T_q|=2^{n}$.

*Proof.* The number of the positions of the ones: $\binom nk$; the binomial estimate by Stirling; the sum over the $n+1$ types.

**Theorem (the probability of a type class).** $P(T_q)=\binom nk p^{k}(1-p)^{n-k}$; $\tfrac1n\log_2P(T_q)=-H(q)-D(q\|p)+O(\tfrac{\log n}{n})$.

*Proof.* Each string of the type has the probability $p^{k}(1-p)^{n-k}$; the product of the size and the probability; the logarithm.

**Theorem (the number of types).** $n+1$ types; the maximum of $|T_q|$ is at $q=\tfrac12$ with $|T_{1/2}|\approx2^{n}/\sqrt{\pi n/2}$.

*Proof.* The type is the integer $k\in\{0,\dots,n\}$; the central binomial.

## The Typical Set

**Theorem (the typical set).** For $\epsilon>0$: $P(T_n^\epsilon)\to1$; every $\sigma\in T_n^\epsilon$ has $p^{\otimes n}(\sigma)\approx2^{-nH(p)}$; $|T_n^\epsilon|\le2^{n(H(p)+\epsilon)}$; $|T_n^\epsilon|\ge(1-o(1))2^{n(H(p)-\epsilon)}$.

*Proof.* The law of large numbers for $\hat q_n$; the product probability; the counting of the strings of the typical types.

**Corollary (the typical-set description).** Describing a typical string by its index in $T_n^\epsilon$ costs $nH(p)+o(n)$ bits; this is the achievability of the source coding theorem.

*Proof.* The size bound and the prefix code on the typical set (*Reduced Biquaternion Description Length and Prefix Codes*).

## The Counting of Errors

**Theorem (the sphere count).** For a code $\mathcal C$ of size $M$ and the symmetric channel: the probability of error of the maximum-likelihood decoder is bounded by the union bound over the codewords; the expected error probability of the uniform random code is $\le(M-1)\sum_{t:\text{decided}}\binom nt\epsilon^{t}(1-\epsilon)^{n-t}$.

*Proof.* The union bound; the counts of the words at distance $t$.

**Theorem (the conditional type).** For the joint type $q_{xy}$: $D(q_{xy}\|p\times W)=D(q_x\|p)+D(q_{y\mid x}\|W\mid q_x)$; the number of the conditionally typical sequences of the conditional type is $2^{nH(Y\mid X)}$.

*Proof.* The chain rule for the relative entropy; the counting of the conditionally typical strings.

**Corollary (the data processing of the exponent).** $D(q_{xy}\|p\times W)\ge D(q_y\|pW)$: the channel cannot increase the divergence; this is the method-of-types proof of the data processing.

*Proof.* The conditional expectation of the log-likelihood ratio.

## Summary

| object | reduced |
|---|---|
| type | $q=(\frac kn,1-\frac kn)$; $n+1$ types |
| type class | $|T_q|=\binom nk$; $2^{nH(q)}/(n+1)\le|T_q|\le2^{nH(q)}$ |
| type probability | $\binom nkp^k(1-p)^{n-k}\approx2^{-n(H(q)+D(q\|p))}$ |
| typical set | size $2^{n(H(p)\pm\epsilon)}$ |
| error count | union bound $\binom nt$; conditional types $2^{nH(Y\mid X)}$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $T_q$ | the type class | this article |
| $T_n^\epsilon$ | the typical set | this article |
| $D(q\|p)$ | the relative entropy | *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy* |

## Further Reading

- [Reduced Biquaternion Large Deviations: Sanov and the Empirical Distribution](reduced-biquaternion-large-deviations-sanov-and-the-empirical-distribution.html), for Sanov.
- [Reduced Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](reduced-biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html), for the coding theorems.
- [Reduced Biquaternion Description Length and Prefix Codes](reduced-biquaternion-description-length-and-prefix-codes.html), for the description length.
- [The Method of Types and the Counting of Errors](the-method-of-types-and-the-counting-of-errors.html), for the general theory.
