# __Large Deviations and the Rate Function in Biquaternionic Form__

----> <a href="../articles_physics_simplified/large-deviations-and-the-rate-function-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The entropy rate gives the typical behaviour of a register. Large deviations give the probability of the atypical ones: for a sum or an empirical distribution, the probability is exponentially small in $n$ with an exponent given by the rate function. This is the second asymptotic lift. In the biquaternion framework the commuting case is a classical finite-alphabet theory read in the diagonal Peirce basis; the noncommuting matrix case is stated only where it is proved and not claimed beyond it.

**Statement.** Let $X_1,\dots,X_n$ be a stationary sequence of classical variables taking values in a finite alphabet (the diagonal Peirce outcomes), and let $S_n=\sum_{i=1}^n X_i$. The log-moment generating function is $\Lambda(\lambda)=\log\operatorname{E}[e^{\lambda X_1}]$, and the rate function is its Legendre–Fenchel transform

$$
I(x)=\sup_{\lambda\in\mathbb{R}}\bigl(\lambda x-\Lambda(\lambda)\bigr).
$$

Cramér's theorem (under the moment hypothesis) states $\operatorname{P}(S_n/n\in dx)\asymp e^{-nI(x)}$. Gärtner–Ellis gives the same conclusion when $\Lambda_n(\lambda)=\frac1n\log\operatorname{E}[e^{\lambda S_n}]$ converges to a differentiable limit. Sanov's theorem states that the empirical distribution $\mu_n$ has rate $D(q\|\mu)$ for the empirical measure $q$.

**Status.** Standard classical large-deviation theory. The biquaternion adaptation is the identification of the diagonal Peirce basis with the alphabet and of the relative entropy $D$ with the biquaternion relative entropy. The noncommuting case is not claimed.

## The Commuting Setting and the Biquaternion Reading

**The diagonal Peirce alphabet.** A commuting family of states of $\mathbb{B}^{\otimes n}$ is simultaneously diagonal in a Peirce basis; its spectrum is a probability distribution on the $2^n$ outcomes. The entropy, the relative entropy and the empirical measure of the diagonal article become the classical quantities.

**The biquaternion variables.** A biquaternion-valued random variable with commuting values has a log-moment generating function computed with the scalar part, $2\,\mathrm{Sc}(\cdot)$, and the rate function is the Legendre–Fenchel transform in the scalar parameter. The article uses this reading for the finite checks and states the classical theorems as the proofs.

## Cramér, Gärtner–Ellis and Sanov

**Cramér.** For i.i.d. variables with all exponential moments, the Chernoff bound gives the upper bound and a tilting argument gives the lower bound; the rate at the mean is zero, and the rate is convex. The Bernoulli example $X\in\{0,1\}$ with parameter $p$ gives $\Lambda(\lambda)=\log(1-p+pe^{\lambda})$ and

$$
I(x)=x\log\frac{x}{p}+(1-x)\log\frac{1-x}{1-p},
$$

the relative entropy of the empirical frequency from $p$.

**Gärtner–Ellis.** When the scaled cumulant generating function $\Lambda(\lambda)=\lim_n \frac1n\log\operatorname{E}[e^{\lambda S_n}]$ exists and is differentiable, the rate is its Legendre–Fenchel transform; the theorem is the Markov-chain generalisation of Cramér. It is used for correlated registers, where the cumulant generating function is the top eigenvalue of a deformed transfer matrix in the classical chain.

**Sanov.** For the empirical distribution of i.i.d. samples from $\mu$, the rate is the relative entropy $D(q\|\mu)$; combined with the contraction principle it recovers Cramér. In the biquaternion diagonal case the relative entropy is the biquaternion one; the finite-alphabet check is the two-outcome case.

## The Relative-Entropy Rate and the Noncommuting Caveat

**Relative-entropy rate.** For two stationary processes the relative entropy per site converges to the relative-entropy rate; in the classical case it is $D(q\|p)$ for ergodic measures. The article states the classical version and the finite-dimensional register version where the states commute.

**The caveat.** For noncommuting states the standard large-deviation statements require the noncommutative theory of $C^*$-algebras; a naïve replacement of the log-moment generating function by a matrix exponential does not respect the order of products. The article states the classical/diagonal theorems, not a noncommutative Gärtner–Ellis, and points to the mathematics article for the scope.

## Status Ledger

| Statement | Status |
|---|---|
| Cramér and Gärtner–Ellis | standard classical theorems |
| Sanov; contraction | standard classical theorem |
| Bernoulli and finite-alphabet checks | standard; numerical checks |
| Biquaternion reading in the diagonal Peirce basis | transcription |
| Noncommuting large deviations | outside this adaptation |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $X_i$ | classical variable, diagonal Peirce outcome |
| $\Lambda(\lambda)$ | log-moment generating function |
| $I(x)$ | rate function, Legendre–Fenchel transform |
| $D(q\|p)$ | relative entropy rate / Sanov rate |
| $\mu_n$ | empirical distribution |

## Further Reading

- [Biquaternion Large Deviations and the Rate Function](../articles_maths/biquaternion-large-deviations-and-the-rate-function.html), the proof primary.
- [Large Deviations and the Rate Function](../articles_maths/large-deviations-and-the-rate-function.html), the Part III primary.
- [Entropy Rates and Tensor Powers in Biquaternionic Form](entropy-rates-and-tensor-powers-in-biquaternionic-form.html), the first asymptotic lift.
- [Codes: Rate, Capacity and the Asymptotic Picture in Biquaternionic Form](codes-rate-capacity-and-the-asymptotic-picture-in-biquaternionic-form.html), the third lift.
