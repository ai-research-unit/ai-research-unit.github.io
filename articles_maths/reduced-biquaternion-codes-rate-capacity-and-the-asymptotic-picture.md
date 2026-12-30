# __Reduced Biquaternion Codes: Rate, Capacity and the Asymptotic Picture__

## Introduction

A **block code** on the reduced biquaternion register is a subset $\mathcal C\subset\{0,1\}^{n}$ of the atomic strings (the codewords), transmitted through a **channel** $W:\{0,1\}\to\{0,1\}$ (a binary symmetric channel or a general binary channel, a stochastic $2\times2$ matrix, *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*). This article develops the rate, the minimum distance, the capacity, the error exponents and the asymptotic picture for the binary Peirce alphabet.

**The results.**
1. **The block code.** A code $\mathcal C\subset\{0,1\}^{n}$ of size $M$; the **rate** $R=\tfrac1n\log_2M$; the minimum distance $d=\min_{\sigma\ne\tau\in\mathcal C}\operatorname{dist}(\sigma,\tau)$ (the Hamming distance); the code corrects $t$ errors iff $2t<d$.
2. **The binary symmetric channel.** The channel $W=\begin{pmatrix}1-\epsilon&\epsilon\\\epsilon&1-\epsilon\end{pmatrix}$; the **capacity** $C=1-H(\epsilon)$; the capacity is the maximum of the mutual information $\max_pI(X:Y)$ attained at $p=\tfrac12$ and equal to $1-H(\epsilon)$.
3. **The capacity of the general binary channel.** $C=\max_{p\in[0,1]}[H(p(1-\epsilon_0-\epsilon_1)+\epsilon_1)-pH(\epsilon_0)-(1-p)H(\epsilon_1)]$; the maximizing $p$ solves $W$'s symmetry; for the symmetric channel $C=1-H(\epsilon)$.
4. **The coding theorem.** For every rate $R<C$ there are codes of rate $\ge R$ with error probability $\to0$; for every rate $R>C$ every code has error probability $\to1$ (Fano's converse).
5. **The Hamming bound.** For a code correcting $t$ errors: $M\sum_{j=0}^{t}\binom{n}{j}\le2^{n}$; asymptotically $R\le1-H(t/n)$.
6. **The Gilbert–Varshamov bound.** There are codes of distance $d$ and size $M\ge2^{n}/\sum_{j=0}^{d-1}\binom{n}{j}$; asymptotically $R\ge1-H(d/n)$.
7. **The error exponent.** For the symmetric channel the optimal error exponent is $-\ln\inf_{s\in[0,1]}\sum_jp_j^{1-s}q_j^{s}$ at the relevant pair (the Chernoff exponent); the random coding exponent $E_r(R)$ is positive exactly below the capacity.
8. **The random coding.** A random code with i.i.d. uniform codewords has expected error probability $\le (M-1)\mathbb P[\text{a fixed wrong word is confused}]$, giving the random coding bound.
9. **The rate–distance trade-off.** The two bounds meet at the capacity: $1-H(\delta)=C$ for the symmetric channel with $d\approx n\delta$; the two-region picture (small $d$ linear, then the entropy curve).
10. **The interpretation.** The alphabet is the two atomic idempotent labels of the reduced register; the capacity is $1-H(\epsilon)$ bits per symbol; the coding theorems are the classical Shannon theorems for the binary channel.

**The warning.** The capacity equals $1$ bit exactly for the noiseless channel ($\epsilon=0$, $\epsilon=1$): the reduced bit carries at most one bit, and the reversible channels (the identity and the flip) are the two capacity-achieving noiseless channels.

**The boundaries.** The channels: *Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy*; the description length: *Reduced Biquaternion Description Length and Prefix Codes*; the method of types: *Reduced Biquaternion Method of Types and the Counting of Errors*; the capacity: *Information Theory: Entropy Rate and Capacity*.

**Notation.** $\mathcal C\subset\{0,1\}^{n}$; $M$ the size; $R$ the rate; $d$ the distance; $W$ the channel; $C$ the capacity; $\epsilon$ the error probability of the symmetric channel.

## The Codes and the Channel

**Definition.** A block code $\mathcal C\subset\{0,1\}^{n}$, $|\mathcal C|=M$, rate $R=\tfrac1n\log_2M$, distance $d$.

**Theorem (the correction radius).** The code corrects $t$ errors for every $t$ with $2t<d$; the Hamming balls of radius $t$ are disjoint.

*Proof.* The triangle inequality for the Hamming distance.

**Theorem (the capacity of the binary symmetric channel).** $C=\max_pI(X:Y)=1-H(\epsilon)$, attained at $p=\tfrac12$.

*Proof.* $I(X:Y)=H(Y)-H(Y\mid X)=H(p(1-\epsilon)+(1-p)\epsilon)-H(\epsilon)\le1-H(\epsilon)$ with equality iff the output is uniform, i.e. $p=\tfrac12$ (for $\epsilon\ne\tfrac12$).

**Theorem (Fano's inequality).** $H(X\mid Y)\le H(P_e)+P_e\log_2(M-1)$ for a code of size $M$; hence $P_e\ge\tfrac{R-C}{R}$? — for $R>C$, $P_e\ge1-\tfrac{C}{R}$.

*Proof.* The chain rule and the conditioning; the optimal decoder's error.

## The Bounds

**Theorem (Hamming).** $M\sum_{j=0}^{t}\binom{n}{j}\le2^{n}$; hence $R\le1-\tfrac1n\log_2\sum_{j\le t}\binom{n}{j}\approx1-H(t/n)$.

*Proof.* The disjoint balls of radius $t$; the asymptotics by Stirling.

**Theorem (Gilbert–Varshamov).** $M\ge2^{n}/\sum_{j=0}^{d-1}\binom{n}{j}$; asymptotically $R\ge1-H(d/n)$.

*Proof.* The greedy choice of the codewords.

**Theorem (the random coding bound).** For the symmetric channel the expected error probability of a random code is $\le$ $\exp(-nE_r(R))$ with $E_r(R)>0$ for $R<C$.

*Proof.* The union bound over the wrong codewords and the Chernoff bound.

## The Rate–Distance Trade-off

**Theorem (the symmetry).** At $R=1-H(\delta)$ one has $d\approx n\delta$: the two bounds of Hamming and Gilbert–Varshamov meet at the capacity; for $R<C$ codes of linear distance exist.

*Proof.* The asymptotics of the binomial sums; the substitution $\delta=t/n$.

**Theorem (the error exponent).** $E_r(R)\ge C-R$ near the capacity; the exponent is positive for every $R<C$ and vanishes at $C$.

*Proof.* The random coding exponent's expansion at $R=C$.

## Summary

| object | reduced |
|---|---|
| code | $\mathcal C\subset\{0,1\}^{n}$, rate $R=\frac1n\log_2M$, distance $d$ |
| symmetric channel | $C=1-H(\epsilon)$, at $p=\frac12$ |
| Hamming | $R\le1-H(t/n)$ |
| Gilbert–Varshamov | $R\ge1-H(d/n)$ |
| coding theorem | $R<C$: error $\to0$; $R>C$: error $\to1$ |
| error exponent | $E_r(R)>0$ iff $R<C$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $W$ | the binary channel | this article |
| $C$ | the capacity | this article |
| $d$ | the minimum distance | this article |

## Further Reading

- [Reduced Biquaternion Channels: Kraus Operators, Choi Rank and the Reversible–Irreversible Dichotomy](reduced-biquaternion-channels-kraus-operators-choi-rank-and-the-reversible-irreversible-dichotomy.html), for the channels.
- [Reduced Biquaternion Description Length and Prefix Codes](reduced-biquaternion-description-length-and-prefix-codes.html), for the prefix codes.
- [Reduced Biquaternion Method of Types and the Counting of Errors](reduced-biquaternion-method-of-types-and-the-counting-of-errors.html), for the error counting.
- [Information Theory: Entropy Rate and Capacity](information-theory-entropy-rate-and-capacity.html), for the general theory.
