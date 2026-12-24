# __Biquaternion Description Length and Prefix Codes__

## Introduction

A biquaternion measurement in a Peirce basis produces a classical binary outcome. Coding the outcomes by binary strings gives a description length for the diagonal source, and the Shannon entropy of the resulting probability vector is the fundamental lower bound. This article proves Kraft's inequality, the source coding theorem $H(p)\le \mathbb E\ell<H(p)+1$, the block-coding and arithmetic-coding statements, the Peirce-diagonal specialization, and the MDL two-part/NML description length for a finite statistical model. It ends with Kolmogorov complexity as a general, non-biquaternion invariant.

The entropy and relative-entropy conventions are those of *Informational Theory on Biquaternions*. Base-$2$ logarithms are used for bit lengths; $\ln$ is reserved for nats.

The general finite-dimensional counterpart is [Description Length on an Informational Sector](description-length-on-an-informational-sector.html).

## Peirce Outcomes and Binary Codes

Let $\widetilde\Pi_{\mathrm{id},++},\widetilde\Pi_{\mathrm{id},--}$ be the two orthogonal primitive idempotents of a Peirce basis of $\mathbb B$ (in the matrix model, the diagonal idempotents of the declared display). A diagonal state
$$
\tilde\rho=\sum_{\sigma=\pm}p_\sigma\widetilde\Pi_{\mathrm{id},\sigma\sigma}
$$
produces outcome $\sigma$ with probability $p_\sigma=2\,\mathrm{Sc}(\widetilde\Pi_{\mathrm{id},\sigma\sigma}\tilde\rho)$ under the Peirce measurement. Repeating the preparation and measurement $n$ times produces a classical word $x^n=(x_1,\dots,x_n)\in\{0,1\}^n$ with probability
$$
p(x^n)=\prod_{i=1}^np_{x_i}.
$$
A binary prefix code assigns to each word a finite binary string, with no codeword a prefix of another. Its length for word $x^n$ is $\ell(x^n)$ bits.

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

## The Diagonal/Peirce Specialization

**Proposition.** For the diagonal state $\tilde\rho=\sum_\sigma p_\sigma\widetilde\Pi_{\mathrm{id},\sigma\sigma}$ and the Peirce measurement, the biquaternion entropy in bits is
$$
S_{\text{bits}}(\tilde\rho)=-\sum_xp_x\log_2p_x=H(p).
$$
For $n$ independent copies, $S_{\text{bits}}(\tilde\rho^{\otimes n})=nH(p)$, and the block coding theorem gives an optimal binary prefix code with expected length between $nH(p)$ and $nH(p)+1$ bits.

*Proof.* In the Peirce basis the eigenvalues are $p_x$, and the entropy formula reduces to the Shannon entropy; additivity of the biquaternion entropy gives the $n$-copy value. Apply the source coding theorem.

**Scope warning.** The specialization is for a diagonal state and a chosen Peirce measurement. For a general non-diagonal biquaternion state, there is no unique classical probability distribution and hence no unique classical code; different Peirce bases (or more generally different POVMs) give different outcome distributions. A code for a non-commuting state requires specifying the measurement first.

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
L_{\mathrm{NML}}(x^n)
 =-\log_2p_{\mathrm{NML}}(x^n)
 =-\log_2p_{\hat\theta(x^n)}(x^n)+\log_2C_n.
$$
It is the shortest code that is optimization-complete for the model (minimizes the worst-case regret), and its list of lengths satisfies Kraft equality.

**Redundancy.** For a regular $k$-parameter model, the Bayes/Laplace or Shtarkov asymptotics give
$$
\log_2C_n=\frac k2\log_2n+O(1).
$$
For the Bernoulli model $k=1$, so $\log_2C_n=\frac12\log_2n+O(1)$; for a two-level state with a real $3$-parameter Bloch model, $k=3$ and the redundancy is $\frac32\log_2n+O(1)$. The two-part code has the same $\frac12\log_2n$ leading term for Bernoulli after optimizing the count code.

**Bernoulli worked check.** Let $n=2$ and let $m$ be the number of ones. The Shtarkov sum is
$$
C_2=\sum_{x^2}p_{\hat p}(x^2).
$$
For $00$ and $11$, $\hat p=1$ or $0$ and the likelihood is $1$. For each of $01$ and $10$, $\hat p=1/2$ and the two-symbol likelihood is $\tfrac12\cdot\tfrac12=\tfrac14$. Thus
$$
C_2=1+1+\frac14+\frac14=\frac52,\qquad \log_2 C_2=\log_2\frac52\approx1.322.
$$
The NML probabilities are $2/5$ for $00$ and $11$, and $1/10$ for $01$ and $10$, summing to $1$. The $\frac12\log_2n+O(1)$ law is only asymptotic; at $n=2$ the exact value is $\log_2(5/2)$.

**Small code check.** Take the source $p=(1/2,1/4,1/8,1/8)$ and code lengths $(1,2,3,3)$ bits. The Kraft sum is
$$
\frac12+\frac14+\frac18+\frac18=1,
$$
so a complete prefix code exists. Its expected length is
$$
L=\frac12\cdot1+\frac14\cdot2+\frac18\cdot3+\frac18\cdot3
 =\frac74=1.75\text{ bits}
 =H(p),
$$
since $H(p)=1.75$ bits. This attains the lower bound exactly because the code lengths equal $\log_2(1/p_i)$.

## Kolmogorov Complexity

**Definition.** Fix a universal prefix machine $U$ (a universal program interpreter with prefix-free domain). For a binary string $x$,
$$
K(x)=\min\{|p|:U(p)=x\},
$$
where $|p|$ is the length of the program $p$ in bits. The **conditional complexity** is
$$
K(x|y)=\min\{|p|:U(p,y)=x\}.
$$

**Theorem (invariance).** If $U$ and $V$ are universal prefix machines, then there is a constant $c_{U,V}$ such that for all $x$,
$$
|K_U(x)-K_V(x)|\le c_{U,V}.
$$
Hence $K$ is defined up to an additive constant.

*Proof.* A universal machine can simulate the other with a fixed interpreter program of constant length; the simulation overhead is constant.

**Counting bound.** There are fewer than $2^{\ell+1}$ binary programs of length at most $\ell$. Therefore the number of strings $x$ with $K(x)\le\ell$ is at most $2^{\ell+1}$. In particular, for strings of length $n$, at least one string has
$$
K(x)\ge n-1,
$$
and for every $\ell<n$, the fraction with $K(x)\le\ell$ is at most $2^{\ell+1-n}$. This is the counting proof that incompressible strings exist.

**Scope.** $K(x)$ is a general computability-theoretic invariant of finite binary strings, not a biquaternion-specific quantity. It can be applied to the classical outcome strings of a biquaternion measurement, but the property “the description is short” depends only on the string and the universal machine, not on the biquaternion algebra. A generalization to complex-state models is not asserted here.

## Summary of Checks

| item | formula / code | check |
| --- | --- | --- |
| Kraft | $K=\sum2^{-\ell}\le1$ | $(1,2,3,3)$ has $K=1$ |
| source coding | $H(p)\le L<H(p)+1$ | $p=(1/2,1/4,1/8,1/8)$ has $L=H=1.75$ bits |
| block coding | $\mathbb E\ell(x^n)<nH(p)+1$ | per-symbol error $<1/n$ |
| diagonal entropy | $S_{\text{bits}}(\tilde\rho)=H(p)$ | Peirce basis |
| Bernoulli Shtarkov | $C_2=\tfrac52$ | $\log_2C_2\approx1.322$ |
| NML redundancy | $\log_2C_n=\frac12\log_2n+O(1)$ | $k=1$ |
| Kolmogorov | $K(x)\le n+O(1)$, incompressible exist | counting |

## Further Reading

- [Informational Theory on Biquaternions: States, Entropy and Relative Entropy](biquaternion-information-theory-states-entropy-and-relative-entropy.html). Entropy and relative entropy used in the lower bound.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](biquaternion-measurements-povms-effects-and-the-positive-cone.html). Peirce outcomes and probabilities.
- [Entropy and Description Length](entropy-and-description-length.html). The general Part V treatment of prefix codes and MDL.
- [Biquaternion Method of Types and the Counting of Errors](biquaternion-method-of-types-and-the-counting-of-errors.html). Type-class counting used in the block coding and MDL asymptotics.
- [The Finite-Dimensional Lifts of the Classical Asymptotic Theorems](finite-dimensional-lifts-of-the-classical-asymptotic-theorems.html). The general finite-dimensional upstream.
