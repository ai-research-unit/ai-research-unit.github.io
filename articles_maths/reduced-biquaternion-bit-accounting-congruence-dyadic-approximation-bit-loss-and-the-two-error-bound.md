# __Reduced Biquaternion Bit Accounting: Congruence, Dyadic Approximation, Bit Loss and the Two-Error Bound__

## Introduction

**Bit accounting** is the bookkeeping of the bits of the reduced biquaternion register: the congruence of the lengths, the dyadic approximation of the probabilities, the bit loss of a channel and the two-error bound. The states are the points of the segment $\Delta$ with the binary entropy $H(p)$ (*Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*); the bits are counted in the dyadic lattice of the coordinates.

**The results.**
1. **The congruence.** The entropy is a continuous function on the segment with $H(0)=H(1)=0$ and $H(\tfrac12)=1$; the dyadic points $p=k/2^{m}$ are the lattice points; the bit content of a dyadic state $p=k/2^{m}$ is $H(p)=m-\tfrac{1}{2^{m}}\sum_{j}\dots$? — precisely $H(k/2^{m})=m-\tfrac{1}{2^{m}}[k\log_2k+(2^{m}-k)\log_2(2^{m}-k)]$.
2. **The dyadic approximation.** For every $p$ and every $m$ there is a dyadic $q=k/2^{m}$ with $|p-q|\le2^{-m}$; the continuity modulus: $|H(p)-H(q)|\le|p-q|\log_2\tfrac{e}{|p-q|}$; hence the dyadic approximation of the entropy up to $\epsilon$ needs $m=O(\log\tfrac1\epsilon)$.
3. **The bit loss.** A channel $\Phi$ (a stochastic matrix) loses the information $\Delta I=I(X:Y)$ between the input and the output; the loss is $H(p)-H(\Phi p)$ for the symmetric channels; it vanishes iff $\Phi$ is a permutation; the maximal loss is on the pure states (the reset kills $1$ bit).
4. **The two-error bound.** For the estimation of the state from $n$ samples: $\mathbb P(|\hat p_n-p|\ge\epsilon)\le2e^{-2n\epsilon^{2}}$ (Hoeffding); the dyadic rounding contributes at most $2^{-m}$; the total error $\le2e^{-2n\epsilon^{2}}+2^{-m}$: the "two errors" are the sampling error and the rounding error.
5. **The accounting identity.** For the prefix code: $L=H(p)+\text{redundancy}$, the redundancy $\le1$ bit per symbol and $=D(p\|2^{-\ell})$; for $n$ symbols the redundancy $\le1$ bit per block: $L_n=nH(p)+\theta$ with $\theta\in[0,1]$.
6. **The congruence of the code lengths.** The code lengths $\ell_\sigma$ satisfy the Kraft congruence $\sum2^{-\ell_\sigma}\le1$; the "congruence" of the bit accounting is the equality of the two counts: the entropy of the source and the length of the code, modulo the redundancy.
7. **The counting of the dyadic states.** The dyadic states of denominator $2^{m}$: $2^{m}+1$ points; the entropy at the dyadic point is the length of the binary expansion of $k$ in the $m$ bits; the sum $\sum_{k=0}^{2^{m}}H(k/2^{m})$? — the average entropy of the dyadic states of level $m$ is $m-\tfrac{1}{2^{m}}\sum\binom{m}{j}j$? — by the binomial expectation, the average over the dyadic grid is $m-2^{m-1}\dots$? — precisely $\mathbb E_k[-\log_2(k/2^{m})]$ with the uniform $k$.
8. **The bit loss of the reversible channels.** The permutations lose $0$ bits; the symmetric channels lose $H(p)-H(Tp)$; the resets lose $H(p)$; the loss is the athermality at $\beta=0$: $\Delta=D(p\|u)-D(Tp\|u)$.
9. **The two-error accounting.** The total cost of the protocol: sampling ($n$ samples, error $2e^{-2n\epsilon^{2}}$) + rounding ($2^{-m}$) + coding (redundancy $\le1$): the total bit budget $nH(p)+1+O(n\epsilon+m2^{-m})$.
10. **The interpretation.** The bit accounting counts the bits: the entropy of the source, the length of the code, the loss of the channel, the error of the estimate; the congruence is the equality of the counts up to the redundancies.

**The warning.** The "congruence" refers to the compatibility of the two bit counts (source and code) and to the Kcraf congruence $\sum2^{-\ell}\le1$; the two-error bound is the sum of the sampling and rounding errors, not a single exponential.

**The boundaries.** The description length: *Reduced Biquaternion Description Length and Prefix Codes*; the states: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the general theory: *Bit Accounting on an Informational Sector*.

**Notation.** $p\in[0,1]$; $H(p)$; the dyadic $q=k/2^{m}$; $\hat p_n$ the sample frequency; $\Phi$ a channel; $\Delta$ the bit loss.

## The Congruence and the Dyadic Approximation

**Theorem (the dyadic formula).** For $p=k/2^{m}$: $H(p)=m-\tfrac{1}{2^{m}}[k\log_2k+(2^{m}-k)\log_2(2^{m}-k)]$.

*Proof.* $-p\log_2p=\tfrac{k}{2^{m}}(m-\log_2k)$ and similarly for $1-p$.

**Theorem (the dyadic approximation).** For every $p$ there is $q=k/2^{m}$ with $|p-q|\le2^{-m}$; $|H(p)-H(q)|\le|p-q|(\log_2\tfrac1{|p-q|}+1)$; the approximation up to $\epsilon$ needs $m\ge\log_2\tfrac1\epsilon+O(\log\log\tfrac1\epsilon)$.

*Proof.* The grid; the modulus of continuity of the entropy on the segment (the derivative $\log_2\tfrac{1-p}{p}$ is unbounded at the endpoints: the bound with the $\log$ factor).

**Theorem (the count of the dyadic states).** The dyadic points of level $m$ are $2^{m}+1$; the entropy is symmetric about $\tfrac12$; the average entropy over the grid $\sum_{k=0}^{2^{m}}H(k/2^{m})/(2^{m}+1)$ is between $m-2$ and $m$ for large $m$.

*Proof.* The symmetry $H(p)=H(1-p)$; the estimate of the sum by the integral $\int_0^1H(p)dp=\tfrac{1}{2\ln2}$ times $2^{m}$.

## The Bit Loss and the Two-Error Bound

**Theorem (the bit loss).** For a channel $\Phi$: the loss of the mutual information is $\Delta=H(p)-H(\Phi p)$ for the symmetric channels; $\Delta\ge0$; $\Delta=0$ iff $\Phi=\mathrm{id}$ or $F$ (the permutations); the reset gives $\Delta=H(p)$.

*Proof.* The entropy of the image; the contraction; the equality case (*Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*).

**Theorem (the accounting).** $\Delta=D(p\|u)-D(\Phi p\|u)$: the bit loss is the decrease of the relative entropy to the uniform state.

*Proof.* $D(p\|u)=1-H(p)$; the difference.

**Theorem (the two-error bound).** $|\hat p_n$ rounded to the grid $-p|\le\epsilon+2^{-m}$ with probability $\ge1-2e^{-2n\epsilon^{2}}$; the total error $\le2e^{-2n\epsilon^{2}}+2^{-m}$.

*Proof.* The Hoeffding inequality for the sample frequency; the triangle inequality with the rounding.

**Corollary (the bit budget).** The round-trip (sample, round, code) costs $nH(p)+1+O(n\epsilon+m2^{-m})$ bits with error $\le2e^{-2n\epsilon^{2}}+2^{-m}$; optimizing $\epsilon$ and $m$ gives the budget $nH(p)+1+O(\sqrt n)$.

*Proof.* The coding redundancy $\le1$; the two-error bound; the choice $\epsilon=\sqrt{\tfrac{\ln n}{2n}}$, $m=\lceil\log_2 n\rceil$.

## Summary

| object | reduced |
|---|---|
| dyadic state | $p=k/2^m$; $H(p)=m-\frac{1}{2^m}[k\log k+(2^m-k)\log(2^m-k)]$ |
| dyadic approximation | error $\le 2^{-m}$; entropy error $\le|p-q|(\log\frac{1}{|p-q|}+1)$ |
| bit loss | $\Delta=H(p)-H(\Phi p)=D(p\|u)-D(\Phi p\|u)$ |
| reset loss | $1$ bit (maximal) |
| two-error bound | $2e^{-2n\epsilon^2}+2^{-m}$ |
| bit budget | $nH(p)+1+O(\sqrt n)$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $q=k/2^m$ | the dyadic state | this article |
| $\Delta$ | the bit loss | this article |
| $\hat p_n$ | the sample frequency | this article |

## Further Reading

- [Reduced Biquaternion Description Length and Prefix Codes](reduced-biquaternion-description-length-and-prefix-codes.html), for the code length.
- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the entropy.
- [Bit Accounting on an Informational Sector](bit-accounting-on-an-informational-sector.html), for the general theory.
