# __Description Length on an Informational Sector__

## Introduction

Let $A$ be a finite-dimensional unital complex $\mathrm{C}^{*}$-algebra with canonical positive trace $\tau$. A finite projective measurement of a diagonal state of $A$ produces a classical finite-alphabet outcome. Coding the outcomes by binary strings gives a description length for that diagonal source, and the Shannon entropy of the resulting probability vector is the fundamental lower bound. This article proves Kraft's inequality, the source coding theorem $H(p)\le\mathbb E\ell<H(p)+1$, the block-coding statement, the diagonal specialization, and the two-part/NML description length for a finite statistical model. It ends with Kolmogorov complexity as a general, non-algebraic invariant.

The entropy and relative-entropy conventions are those of [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html); the measurements are those of [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). Base-$2$ logarithms are used for bit lengths; $\ln$ is reserved for nats.

## Projective Outcomes and Binary Codes

Let $\{e_a\}_{a=1}^r$ be a finite orthogonal family of projections in $A$ with $\sum_a e_a=1$ and $\tau(e_a)=1$ for every $a$, and let
$$
\rho=\sum_a p_a e_a
$$
be a diagonal state. Under the projective measurement $\{e_a\}$, the outcome $a$ has probability $p_a=\tau(e_a\rho)$. Repeating the preparation and measurement $n$ times produces a classical word $x^n=(x_1,\dots,x_n)\in\{1,\dots,r\}^n$ with probability
$$
p(x^n)=\prod_{i=1}^n p_{x_i}.
$$
A prefix code assigns to each word a finite binary string, with no codeword a prefix of another. Its length for word $x^n$ is $\ell(x^n)$ bits.

**Definition.** A **prefix code** is a set of binary strings such that no string is a prefix of another. Its **Kraft sum** is
$$
K=\sum_{w}2^{-\ell(w)}.
$$

**Theorem (Kraft inequality).** For every prefix code, $K\le1$. Conversely, for every finite or countable set of positive integers $\{\ell_i\}$ with $\sum_i2^{-\ell_i}\le1$, there is a prefix code with those lengths.

*Proof.* Interpret a binary string $w$ of length $\ell$ as the dyadic interval
$$
I_w=[0.w,\;0.w+2^{-\ell})\subseteq[0,1),
$$
where $0.w$ is the binary real. If $w$ is a prefix of $w'$, then $I_{w'}\subseteq I_w$. For a prefix-free set, the intervals $I_w$ are pairwise disjoint and all lie in $[0,1)$, so their total length $\sum_w2^{-\ell(w)}\le1$. Conversely, given lengths satisfying the bound, order the intervals by their left endpoints and assign the words in lexicographic order; the inequality wraps the intervals inside $[0,1)$ without overlap.

## The Source Coding Theorem

**Definition.** For a probability vector $p=(p_1,\dots,p_r)$, the **binary entropy** is
$$
H(p)=-\sum_{i=1}^rp_i\log_2p_i,
$$
and the **expected length** of a code with lengths $\ell_i$ is $L=\sum_i p_i\ell_i$ bits.

**Theorem (source coding).** For every binary prefix code for the source $p$,
$$
H(p)\le L< H(p)+1
$$
for an optimal code; more precisely, the lower bound holds for every prefix code, and there exists a prefix code with $L<H(p)+1$.

*Proof of lower bound.* Let $\ell_i$ be the code lengths and let $K=\sum_i2^{-\ell_i}\le1$. Define $q_i=2^{-\ell_i}/K$. Then $q$ is a probability vector and
$$
\log_2\frac1{q_i}=\ell_i+\log_2K.
$$
Taking the expectation under $p$ gives
$$
\sum_ip_i\log_2\frac1{q_i}
 =L+\log_2K
 =H(p)+D(p\|q),
$$
where $D(p\|q)=\sum_ip_i\log_2(p_i/q_i)\ge0$ by Gibbs' inequality. Since $K\le1$, $\log_2K\le0$, so
$$
L=H(p)+D(p\|q)-\log_2K\ge H(p).
$$
*Proof of upper bound.* Choose
$$
\ell_i=\left\lceil\log_2\frac1{p_i}\right\rceil.
$$
Then $2^{-\ell_i}\le p_i$, so $\sum_i2^{-\ell_i}\le\sum_ip_i=1$, and Kraft's converse gives a prefix code with these lengths. Also $\ell_i<\log_2(1/p_i)+1$, so
$$
L=\sum_ip_i\ell_i< H(p)+1.
$$

**Block coding.** For $n$ i.i.d. symbols, choose the ideal block lengths
$$
\ell(x^n)=\left\lceil-\log_2p(x^n)\right\rceil
 =\left\lceil-\sum_{i=1}^n\log_2p(x_i)\right\rceil.
$$
For every $n$, Kraft's inequality holds; the expected length satisfies
$$
nH(p)\le \mathbb E\ell(x^n)<nH(p)+1.
$$
Thus per-symbol length tends to $H(p)$ as $n\to\infty$, and the overhead is at most one bit per block, not per symbol.

**Arithmetic coding.** Arithmetic coding realizes the same length without enumerating codewords. Order the words $x^n$ lexicographically and assign to $x^n$ the dyadic interval of length $2^{-\ell(x^n)}$ that lies inside its cumulative-probability interval
$$
[F(x^n),\,F(x^n)+p(x^n)),
\quad
F(x^n)=\sum_{y^n<x^n}p(y^n).
$$
Because $2^{-\ell}\le p(x^n)$, the interval fits; its binary expansion gives a prefix-free codeword of length $\ell$. Therefore arithmetic coding achieves $\ell(x^n)=\lceil-\log_2p(x^n)\rceil+O(1)$, and the block source coding bound applies.

## The Diagonal Specialization

**Proposition.** For the diagonal state $\rho=\sum_a p_a e_a$ and the projective measurement $\{e_a\}$, the finite-dimensional entropy in bits is
$$
S_{\text{bits}}(\rho)=-\sum_a \tau(e_a\rho)\log_2\tau(e_a\rho)=H(p).
$$
For $n$ independent copies, $S_{\text{bits}}(\rho^{\otimes n})=nH(p)$, and the block coding theorem gives an optimal binary prefix code with expected length between $nH(p)$ and $nH(p)+1$ bits.

*Proof.* In the projection basis the weights are $p_a$, and the entropy formula reduces to the Shannon entropy; additivity of the entropy gives the $n$-copy value. Apply the source coding theorem.

**Scope warning.** The specialization is for a diagonal state and a chosen projective measurement. For a general non-diagonal state, there is no unique classical probability distribution and hence no unique classical code; different projection bases (or more generally different POVMs) give different outcome distributions. A code for a non-commuting state requires specifying the measurement first.

## MDL and the NML Code

**The two-part code.** Let $\{p_\theta:\theta\in\Theta\}$ be a finite or finitely parametrised family of source distributions on words of length $n$. A two-part description consists of:
1. a code for the model index or parameter $\hat\theta$ (or the sufficient statistic);
2. an optimal Shannon code for the data conditional on that index.

For the Bernoulli model on $n$ bits, the minimal sufficient statistic is the count $m\in\{0,\dots,n\}$. Encode $m$ with $\lceil\log_2(n+1)\rceil$ bits, and encode the word given $m$ with the uniform code on the $\binom n m$ strings, requiring $\lceil\log_2\binom nm\rceil$ bits. By Stirling's formula, for $0<m<n$,
$$
\log_2\binom nm
 =n h_{\mathrm{bits}}\!\left(\frac mn\right)
  -\frac12\log_2 n+O(1)
 =-\log_2p_{\hat p}(x^n)-\frac12\log_2 n+O(1),
$$
where $p_{\hat p}$ is the maximum-likelihood Bernoulli distribution with $\hat p=m/n$ and $h_{\mathrm{bits}}$ is the binary entropy. Adding the count code gives
$$
L_{\text{two-part}}(x^n)
 =-\log_2p_{\hat p}(x^n)+\frac12\log_2 n+O(1)
$$
for interior counts. At $m=0$ or $m=n$ the count code contributes $\log_2n+O(1)$ and $-\log_2p_{\hat p}(x^n)=0$; these boundary words have probability $(1-p)^n$ or $p^n$ under any fixed nontrivial source $0<p<1$, and the asymptotic redundancy $\frac12\log_2n+O(1)$ is the statement for the interior and for the normalized NML code.

**The NML/Shtarkov code.** Define the **Shtarkov sum**
$$
C_n=\sum_{y^n\in\{0,1\}^n}p_{\hat\theta(y^n)}(y^n).
$$
The **normalized maximum likelihood** distribution is
$$
p_{\mathrm{NML}}(x^n)=\frac{p_{\hat\theta(x^n)}(x^n)}{C_n}.
$$
Its ideal code length is
$$
\ell_{\mathrm{NML}}(x^n)=-\log_2p_{\mathrm{NML}}(x^n)
 =-\log_2p_{\hat\theta(x^n)}(x^n)+\log_2C_n.
$$
By the definition of $C_n$, $\sum_{x^n}p_{\mathrm{NML}}(x^n)=1$, so the NML code is a probability distribution and Kraft's inequality gives a prefix code with lengths $\lceil\ell_{\mathrm{NML}}\rceil$. Its redundancy over the maximum-likelihood length is the constant $\log_2C_n$ (plus at most one bit from rounding); for a regular finite-dimensional model $C_n$ grows like $n^{k/2}$ up to a constant, which recovers the $\frac12\log_2n$ term in the Bernoulli case.

## Kolmogorov Complexity

Kolmogorov complexity is a description length defined for finite binary strings by the shortest program that outputs the string on a fixed universal machine. It is not tied to the algebra $A$ and is not a spectral or entropy invariant. Its relation to the finite-dimensional theory is by the coding interpretation: a prefix-free universal machine gives a prefix code and hence a Kraft inequality; the expected Kolmogorov length of a computable source is bounded below by its entropy up to a constant, but no equality with $S(\rho)$ is asserted for general states. The invariant is included to mark the boundary between the algebraic finite-dimensional theory and algorithmic information theory.

## Summary

| object | formula |
|---|---|
| Kraft inequality | $\sum_w2^{-\ell(w)}\le1$ |
| source coding | $H(p)\le\mathbb E\ell<H(p)+1$ |
| block length | $nH(p)\le\mathbb E\ell(x^n)<nH(p)+1$ |
| diagonal entropy | $S_{\text{bits}}(\rho)=H(p)$ |
| NML length | $-\log_2p_{\hat\theta}(x^n)+\log_2C_n$ |

## Further Reading

- [Entropy and Relative Entropy on an Informational Sector](entropy-and-relative-entropy-on-an-informational-sector.html). The entropy used in the bound.
- [Measurements: POVMs, Effects and the Positive Cone](measurements-povms-effects-and-the-positive-cone.html). Outcome probabilities.
- [Entropy and Description Length](entropy-and-description-length.html). The classical Part V treatment of Kraft, source coding and MDL.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The overview of the lifts.
