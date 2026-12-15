# __Large Deviations and the Rate Function__

## Introduction

Large deviations studies the exponential probability of a rare event. For a sequence of random variables the probability of a set far from the typical value decays as $e^{-nI(x)}$, where the rate function $I$ is convex and, under the Legendre–Fenchel transform, is the dual of the limiting log-moment generating function. Entropy is the rate function for empirical measures (Sanov's theorem), and the method of types gives the finite combinatorial form of the same statement. This article states the general theorem; the moment-sum/Bowen-equation specialisation belongs to *Multifractal Analysis and the Legendre Transform*.

## The Cramér and Gärtner–Ellis theorems

Let $X_1,X_2,\dots$ be i.i.d. real random variables with law $\mu$ and log-moment generating function $\Lambda(\theta)=\log\mathbb E[e^{\theta X_1}]$.

**Theorem (Cramér).** If $\Lambda(\theta)<\infty$ in a neighbourhood of $0$ and $S_n=X_1+\dots+X_n$, then for every closed set $F$ and open set $G$,

$$
\limsup_{n\to\infty}\frac1n\log\mathbb P(S_n/n\in F)\le-\inf_{x\in F}I(x),
\qquad
\liminf_{n\to\infty}\frac1n\log\mathbb P(S_n/n\in G)\ge-\inf_{x\in G}I(x),
$$

where

$$
I(x)=\sup_{\theta\in\mathbb R}(\theta x-\Lambda(\theta)).
$$

*Proof (sketch).* The upper bound is Chernoff's inequality: for $\theta$ chosen at the minimising point, $\mathbb P(S_n/n\ge x)\le\exp(-n(\theta x-\Lambda(\theta)))$; the lower bound changes measure to the exponentially tilted law $\mu_\theta$ and uses the law of large numbers under $\mu_\theta$. The function $I$ is convex, lower semicontinuous, nonnegative, and vanishes at the mean.

**Theorem (Gärtner–Ellis).** Suppose the limit $\Lambda(\theta)=\lim_{n\to\infty}\frac1n\log\mathbb E[e^{n\theta Y_n}]$ exists as an extended-real convex function, $0$ belongs to the interior of its effective domain, and $\Lambda$ is differentiable on that interior and steep (equivalently essentially smooth in the standard formulation). Then $Y_n$ satisfies the large-deviation principle with rate function

$$
I(y)=\sup_\theta(\theta y-\Lambda(\theta)).
$$

The same statement holds for vector-valued random variables with $\theta\in\mathbb R^d$ and the Legendre–Fenchel transform.

## Sanov's theorem and entropy as a rate

**Theorem (Sanov).** Let $X_i$ be i.i.d. with law $Q$ on a finite alphabet, and let $L_n=\frac1n\sum_{i=1}^n\delta_{X_i}$ be the empirical measure. Then $L_n$ satisfies the large-deviation principle on the simplex of probability vectors with rate function

$$
I(P)=D(P\|Q)=\sum_a P(a)\log\frac{P(a)}{Q(a)}.
$$

The proof is the method of types: the number of sequences of type $P$ is $2^{nH(P)}$, and each has probability $2^{-n(H(P)+D(P\|Q))}$, so the probability of the type class is $2^{-nD(P\|Q)}$ up to a polynomial factor; summing over types and using the lower bound on the maximum gives the full large-deviation principle.

**Corollary (entropy as a rate).** Taking $Q$ uniform on an alphabet of size $2$ gives $D(P\|Q)=1-H(P)$; the probability that the empirical distribution is $P$ decays at rate $1-H(P)$, and the number of typical sequences grows at rate $H(P)$. Thus entropy is the exponential rate of the counting measure of types.

**Theorem (contraction principle).** If $L_n$ satisfies the large-deviation principle with rate $I$ and $F$ is continuous, then $F(L_n)$ satisfies the large-deviation principle with rate $J(y)=\inf\{I(x):F(x)=y\}$. The contraction principle is the mechanism by which the rate function of a statistic is obtained from the rate function of the empirical measure.

## Summary

Cramér's theorem and the Gärtner–Ellis theorem identify the exponential rate of a rare event as the Legendre–Fenchel dual of the limiting log-moment generating function. Sanov's theorem identifies the rate function of the empirical measure with relative entropy; the method of types proves it. Entropy is the rate of the counting measure, and contraction gives the rate function of a continuous image.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Lambda(\theta)$ | Log-moment generating function |
| $I(x)$ | Rate function |
| $D(P\|Q)$ | Relative entropy |
| $L_n$ | Empirical measure |
| LDP | Large-deviation principle |

## Further Reading

- Amir Dembo and Ofer Zeitouni, *Large Deviations Techniques and Applications* (Springer, 2nd ed. 1998).
- S. R. S. Varadhan, *Large Deviations* (Courant Lecture Notes, 2004).
- Frank den Hollander, *Large Deviations* (Courant Lecture Notes 14, AMS, 2000), for the probabilistic theory.
