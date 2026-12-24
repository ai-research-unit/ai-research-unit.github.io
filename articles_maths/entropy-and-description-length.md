# __Entropy and Description Length__

## Introduction

The entropy of a distribution is the average length of the shortest description of a sample drawn from it, in the sense made precise by source coding. The minimum description length (MDL) principle and Kolmogorov complexity turn this identity into a method of inference: the best explanation of data is the one that compresses it most, the description length being the sum of the model description and the data-to-model code. This article develops the coding interpretation of entropy, the Kraft inequality, the MDL principle and the relation to Kolmogorov complexity. The Shannon definitions are in *Information Theory: Entropy, Rate and Capacity*; arithmetic coding and universal codes are described here.

## Codes and the Kraft inequality

**Definition.** A **binary prefix code** assigns to each symbol $x$ a finite binary word $c(x)$ such that no codeword is a prefix of another. Its length is $\ell(x)=|c(x)|$.

**Theorem (Kraft inequality).** A set of lengths $\ell_1,\dots,\ell_m$ can be the lengths of a binary prefix code iff

$$
\sum_{\imath=1}^m2^{-\ell_{\imath}}\le1.
$$

*Proof.* The intervals of length $2^{-\ell_{\imath}}$ in $[0,1)$ assigned by the binary expansion of the codewords are disjoint, giving the inequality; conversely, given the inequality, choose the intervals greedily and read off the binary words.

**Theorem (source coding).** For a source $p$ the minimal expected code length over prefix codes satisfies

$$
H(p)\le\mathbb E[\ell]\le H(p)+1.
$$

*Proof.* The upper bound takes $\ell(x)=\lceil\log_2(1/p(x))\rceil$, which is a prefix code by Kraft; the lower bound is $H(p)\le\sum p(x)\ell(x)$, which follows from the nonnegativity of $D(p\|q)$ with $q(x)=2^{-\ell(x)}/\sum2^{-\ell}$.

Thus ordinary entropy is the expected description length up to one bit; a block of $n$ independent symbols has expected description $nH(p)$ plus a constant, and **arithmetic coding** achieves the bound to within a few bits for the whole block by coding into a binary fraction in $[F(x),F(x)+p(x))$.

## Minimum description length

**Definition.** A **model class** $\mathcal M$ is a set of probability distributions $p_\tau$, each with a description length $\ell(\tau)$ of the parameter (the model code). For data $x^n$, the **two-part code** length is

$$
L(x^n,\tau)=\ell(\tau)+\log_2\frac1{p_\tau(x^n)}.
$$

The **MDL principle** chooses the pair minimising $L(x^n,\tau)$; the normalised maximum likelihood (NML) distribution is

$$
p_{\mathrm{nml}}(x^n)=\frac{p_{\hat\tau(x^n)}(x^n)}{\sum_{y^n}p_{\hat\tau(y^n)}(y^n)},
$$

and the denominator $S=\sum_{y^n}p_{\hat\tau(y^n)}(y^n)$ is the **Shtarkov sum**; the minimax redundancy is $\log_2 S$. The **stochastic complexity** of the data relative to $\mathcal M$ is the shortest description length using $\mathcal M$.

**Theorem (MDL redundancy).** For a regular parametric model of dimension $k$, the redundancy of the NML code relative to the true distribution is $\frac k2\log_2\frac n{2\pi}+O(1)$; the two-part code with a sharp prior has the same asymptotic redundancy. This connects description length with the BIC criterion and with the volume of the model.

**Example (Bernoulli source).** For $n$ trials with $k$ successes, a two-part code describes $k$ in $\log_2n$ bits and the sequence in $\log_2\binom nk$ bits; the total is $\log_2n+\log_2\binom nk$, which for $k\approx np$ is $nH(p)+\frac12\log_2n+O(1)$. The extra $\frac12\log_2n$ is the parameter cost.

## Kolmogorov complexity

**Definition.** Fix a universal prefix-free Turing machine $U$. The **Kolmogorov complexity** of a finite binary string $x$ is

$$
K_U(x)=\min\{|p|:U(p)=x\},
$$

and the conditional complexity $K(x\mid y)$ is defined by machines with oracle $y$. Changing the universal machine changes $K$ by at most an additive constant.

**Theorem (counting and randomness).** For every $n$ and $k$, at most $2^{k+1}-1$ strings of length $n$ have $K(x)\le k$; in particular a fraction at least $1-2^{-c}$ of length-$n$ strings have $K(x)\ge n-c$. Such strings are incompressible (random); $K(x)$ is not computable, but it is upper semicomputable.

**Theorem (entropy as expected complexity).** For an i.i.d. sequence $X^n$ with law $p$, the expected value of $K(X^n\mid p)$ is $H(X^n)+O(\log n)$ up to machine-dependent constants; more precisely, the coding theorem gives $\mathbb E K(X^n\mid p)\ge H(X^n)-O(1)$ and the Shannon–Fano code gives $\mathbb E K(X^n\mid p)\le H(X^n)+2\log_2n+O(1)$. Thus Shannon entropy is the expected Kolmogorov complexity for the source.

## Summary

Prefix codes obey the Kraft inequality; the optimal expected length of a prefix code for a source of entropy $H(p)$ lies between $H(p)$ and $H(p)+1$, and arithmetic coding approaches $nH(p)$ on blocks. Minimum description length chooses the model and parameter minimising the two-part code; its redundancy is $\frac k2\log_2n$ in regular models. Kolmogorov complexity is the length of the shortest program for a string, it is not computable, and its expected value under an i.i.d. source is the Shannon entropy up to logarithmic terms.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $c(x)$ | Codeword, length $\ell(x)$ |
| Kraft | $\sum_{\imath}2^{-\ell_{\imath}}\le1$ |
| $L(x^n,\tau)$ | Two-part description length |
| NML | Normalised maximum likelihood |
| $\log_2 S$ | Minimax redundancy; $S$ the Shtarkov sum |
| $K_U(x)$ | Kolmogorov complexity |
| $U$ | Universal prefix-free machine |

## Further Reading

- Thomas M. Cover and Joy A. Thomas, *Elements of Information Theory* (Wiley, 2nd ed. 2006).
- Peter D. Grünwald, *The Minimum Description Length Principle* (MIT Press, 2007).
- Ming Li and Paul Vitányi, *An Introduction to Kolmogorov Complexity and Its Applications* (Springer, 3rd ed. 2008).
- Jorma Rissanen, "Modeling by shortest data description", *Automatica* 14 (1978), 465–471.
- [Biquaternion Description Length and Prefix Codes](biquaternion-description-length-and-prefix-codes.html). The lift to finite biquaternion state spaces, with natural logarithms and explicit bit conversion.
