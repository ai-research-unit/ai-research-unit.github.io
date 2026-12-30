# __Reduced Biquaternion Description Length and Prefix Codes__

## Introduction

A message of the reduced biquaternion register is a string $\sigma_1\cdots\sigma_n\in\{0,1\}^{n}$ of atomic idempotent labels (*Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*). A **code** assigns to each string a binary word; a **prefix code** is one whose words no one is a prefix of another. This article develops the description length, the Kraft inequality, the Shannon code, the source coding theorem and the optimal expected length for the Bernoulli source $\rho(p)$.

**The results.**
1. **The prefix codes.** A binary prefix code on a finite set of $M$ strings assigns words $w_\sigma$ with lengths $\ell_\sigma$ satisfying the **Kraft inequality** $\sum_\sigma2^{-\ell_\sigma}\le1$; the inequality is sufficient for the existence of a prefix code (Kraft's theorem).
2. **The expected length.** $L=\sum_\sigma p_\sigma\ell_\sigma$; the lower bound $L\ge H(p)$ for every prefix code; the equality iff $2^{-\ell_\sigma}=p_\sigma$.
3. **The Shannon code.** $\ell_\sigma=\lceil\log_2\tfrac{1}{p_\sigma}\rceil$: a prefix code (by Kraft); $L<H(p)+1$.
4. **The source coding theorem.** For the Bernoulli source of parameter $p$: the minimum expected length of a block code on $n$ symbols is $\tfrac{1}{n}L_n$ with $L_n\ge H(p)$ and $L_n<H(p)+1$; hence $\lim_n\tfrac1nL_n=H(p)$.
5. **The single-symbol code.** For the two-outcome alphabet: the code words $\{0,1\}$ (lengths $1,1$) give $L=1$; the code $\{0,10\}$? — the code $\{0,\ 1\}$ is optimal for $p=\tfrac12$; the Huffman code for the Bernoulli law: lengths $(1,1)$ for $p\in[\tfrac13,\tfrac23]$, and the unbalanced codes $\{0,10\}$? — with a one-word alphabet $M=2$ the Huffman code always has lengths $(1,1)$, since the two symbols are the tree's children: the improvement requires blocking.
6. **The Huffman code on blocks.** For the $n$-fold source the Huffman code has expected length $L_n$ with $H(p)\le L_n<H(p)+1$; the redundancy $L_n-H(p)$ is bounded by $1$ bit per block.
7. **The typical sequences.** The typical set $T_n^\epsilon=\{|\hat p_n-p|\le\epsilon\}$ has probability $\to1$ and size $2^{n(H(p)+O(\epsilon))}$; the description length of a typical sequence is $nH(p)+O(n\epsilon)$; the converse: no code can beat $H(p)$ on the average by the Gibb's inequality.
8. **The two-outcome description length.** The number of bits to describe an outcome of $\rho(p)$ is $-\log_2p$ or $-\log_2(1-p)$: the expected length $H(p)$; the "Kullback–Leibler" cost of using the wrong code length $\ell_\sigma$ is $\mathbb E\ell-H(p)=D(p\|2^{-\ell})$.
9. **The algebraic reading.** The code assigns to each atomic idempotent $f_\sigma$ a word length; the Kraft inequality is $\sum_\sigma2^{-\ell_\sigma}\le\tau(\sum_\sigma p_\sigma)$? — the Kraft sum is $\sum_\sigma2^{-\ell_\sigma}\le1$; the probabilities are the coordinates of the state $\rho$.
10. **The interpretation.** The description length is the number of bits needed to name the atomic idempotent; the entropy is the optimal average length; the structure is the classical source coding of the Bernoulli law.

**The warning.** On the two-symbol alphabet the optimal single-symbol prefix code has length $1$ bit for both symbols; the entropy $H(p)$ is approached only by blocking (the source coding theorem), not by single-symbol codes.

**The boundaries.** The states: *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*; the registers: *Reduced Biquaternion Registers: Tensor Products, Partial Trace and the Absence of Entanglement*; the logarithms: *Entropy and Description Length*.

**Notation.** $\sigma\in\{0,1\}^{n}$; $w_\sigma$ the code word; $\ell_\sigma$ its length; $L$ the expected length; $H(p)$ the binary entropy.

## The Prefix Codes and the Kraft Inequality

**Definition (prefix code).** A map $\sigma\mapsto w_\sigma\in\{0,1\}^{*}$ with no word a prefix of another.

**Theorem (Kraft).** The lengths $\ell_\sigma$ are the lengths of a prefix code iff $\sum_\sigma2^{-\ell_\sigma}\le1$.

*Proof.* Necessity: the cylinders $[w_\sigma]$ are disjoint in the boundary of the binary tree and have measure $2^{-\ell_\sigma}$ under the fair measure. Sufficiency: assign the words in the lexicographic order of the intervals of lengths $2^{-\ell_\sigma}$.

**Theorem (the lower bound).** For every prefix code: $L=\sum_\sigma p_\sigma\ell_\sigma\ge H(p)=-\sum_\sigma p_\sigma\log_2p_\sigma$, with equality iff $p_\sigma=2^{-\ell_\sigma}$ for all $\sigma$.

*Proof.* $L-H(p)=\sum_\sigma p_\sigma\log_2\tfrac{p_\sigma}{2^{-\ell_\sigma}}=D(p\|q)\ge0$ with $q_\sigma=2^{-\ell_\sigma}/Z$ and $Z=\sum_\sigma2^{-\ell_\sigma}\le1$; the Gibbs inequality (*Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy*).

## The Shannon Code and the Source Coding Theorem

**Definition (the Shannon code).** $\ell_\sigma=\lceil\log_2\tfrac{1}{p_\sigma}\rceil$.

**Theorem (the Shannon code exists and is near-optimal).** $\sum_\sigma2^{-\ell_\sigma}\le\sum_\sigma p_\sigma=1$ (Kraft); $L<\sum_\sigma p_\sigma(\log_2\tfrac1{p_\sigma}+1)=H(p)+1$.

*Proof.* $2^{-\lceil\log 1/p\rceil}\le p$; the ceiling bound.

**Theorem (the source coding theorem, single letter).** For the Bernoulli source of parameter $p$ on $n$ i.i.d. symbols: there is a prefix code with $\tfrac1nL_n<H(p)+\tfrac1n$ and every prefix code has $\tfrac1nL_n\ge H(p)$; hence $\lim_n\tfrac1nL_n=H(p)$.

*Proof.* The Shannon code on the $n$-fold alphabet with $H(p^{\otimes n})=nH(p)$; the lower bound from the single-letter inequality.

**Theorem (the Huffman code on the two-symbol alphabet).** The Huffman code of the two-symbol alphabet has lengths $(1,1)$ and $L=1$ for every $p$; the entropy is attained on the blocks: $L_n\le nH(p)+1$.

*Proof.* The binary tree with two leaves; the block code bound.

## The Typical Sequences and the Description Length

**Theorem (the typical set).** For $\epsilon>0$: $\mathbb P(|\hat p_n-p|>\epsilon)\to0$; every sequence of the typical set has $|\tfrac1n\log_2\tfrac1{p^{\otimes n}(\sigma)}-H(p)|\le\epsilon$; the number of the typical sequences is between $2^{n(H(p)-\epsilon)}$ and $2^{n(H(p)+\epsilon)}$.

*Proof.* The law of large numbers; the counting of the sequences with empirical frequency near $p$ (the type method, *Reduced Biquaternion Method of Types and the Counting of Errors*).

**Theorem (the description length of a typical sequence).** The code word of a typical sequence has length $\approx nH(p)$; the converse: a code of expected length $<nH(p)$ cannot have small error probability.

*Proof.* The typical set's size and probability; the Kraft inequality.

**Theorem (the cost of a wrong code).** For a fixed length assignment $\ell_\sigma$: $\mathbb E_\rho\ell-H(\rho)=D(\rho\|2^{-\ell})$; the excess length is the relative entropy to the sub-probability law $2^{-\ell}$.

*Proof.* The same computation as the lower bound.

## The Algebraic Reading

**Theorem (the code and the register).** A code is a function on the atomic idempotents $f_\sigma$ of the register; the expected length is the pairing $L=\tau(\rho\,\ell)$ with the "length observable" $\ell=\sum_\sigma\ell_\sigma f_\sigma$ in the symmetric slice; the entropy is the infimum of $L$ over the length observables satisfying the Kraft inequality.

*Proof.* $\rho=\sum_\sigma p_\sigma f_\sigma$ and $\tau(f_\sigma)=1$; the sum.

**Corollary (the length observable is an effect up to scale).** $\ell_\sigma\ge0$; $\ell$ is a positive element of the symmetric slice; the Kraft constraint is on the exponential $2^{-\ell}$.

*Proof.* The coordinates.

## Summary

| object | reduced |
|---|---|
| prefix code | words $w_\sigma$; Kraft $\sum_\sigma2^{-\ell_\sigma}\le1$ |
| expected length | $L\ge H(p)$; equality iff $p_\sigma=2^{-\ell_\sigma}$ |
| Shannon code | $\ell_\sigma=\lceil\log_2\frac1{p_\sigma}\rceil$; $L<H+1$ |
| source coding | $\frac1nL_n\to H(p)$ |
| two-symbol code | Huffman $(1,1)$; blocking reaches $H(p)$ |
| typical set | size $2^{n(H(p)\pm\epsilon)}$ |
| wrong code | excess $=D(\rho\|2^{-\ell})$ |

## Summary of Notation

| symbol | meaning | article |
|---|---|---|
| $\ell_\sigma$ | code word length | this article |
| $L$ | expected length | this article |
| $H(p)$ | binary entropy | *Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy* |

## Further Reading

- [Informational Theory on Reduced Biquaternions: States, Entropy and Relative Entropy](informational-theory-on-reduced-biquaternions-states-entropy-and-relative-entropy.html), for the entropy.
- [Reduced Biquaternion Method of Types and the Counting of Errors](reduced-biquaternion-method-of-types-and-the-counting-of-errors.html), for the typical set.
- [Reduced Biquaternion Codes: Rate, Capacity and the Asymptotic Picture](reduced-biquaternion-codes-rate-capacity-and-the-asymptotic-picture.html), for the block codes.
- [Entropy and Description Length](entropy-and-description-length.html), for the general theory.
