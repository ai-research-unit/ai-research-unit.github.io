# __Thermodynamic Formalism: Pressure, Gibbs States and Variational Principles__

## Introduction

Thermodynamic formalism is the study, in ergodic theory, of weighted orbit sums. A potential assigns a weight to each orbit segment; the partition sum over orbit segments grows at the exponential rate of the topological pressure, the Gibbs state is the invariant measure whose local probabilities reproduce those weights, and the variational principle identifies the pressure with the supremum of entropy plus average potential. This article states the general theory; the hyperbolic specialisation is *The Bowen–Ruelle Measure and Equilibrium States*, the spectral-radius statement is in *Entropy Rates and the Spectrum of the Transfer Operator*, and the moment-sum specialisation is *Multifractal Analysis and the Legendre Transform*.

## Pressure and Gibbs states

Let $X$ be a compact metric space, $T:X\to X$ continuous, and $p:X\to\mathbb R$ a continuous potential. For $n\ge1$ let

$$
S_np(x)=\sum_{k=0}^{n-1}p(T^kx).
$$

**Definition.** The **topological pressure** is

$$
P(p)=\lim_{n\to\infty}\frac1n\log\sum_{x\in E_n}\exp\bigl(\sup_{y\in B_{n,\epsilon}(x)}S_np(y)\bigr),
$$

where $E_n$ is a maximal $(n,\epsilon)$-separated set; the limit exists and is independent of $\epsilon$ for a continuous potential. Equivalently, for an expanding map with a finite Markov partition, $P(p)$ is the logarithm of the spectral radius of the weighted transfer matrix.

**Definition.** A $T$-invariant probability measure $\mu$ is a **Gibbs state** for $p$ if there is a constant $C>0$ such that for every $n$ and every $n$-cylinder $[x_1\dots x_n]$,

$$
C^{-1}\exp\bigl(S_np(x)-nP(p)\bigr)\le\mu([x_1\dots x_n])\le C\exp\bigl(S_np(x)-nP(p)\bigr).
$$

**Theorem (Gibbs and equilibrium).** For a Hölder potential on a topologically mixing hyperbolic set there is a unique Gibbs state $\mu_p$; it is ergodic, is the unique equilibrium state for $p$, and satisfies the variational principle

$$
P(p)=h_{\mu_p}(T)+\int p\,d\mu_p
=\sup_{\mu\in\mathcal M_T}\left(h_\mu(T)+\int p\,d\mu\right).
$$

*Proof (sketch).* The pressure is subadditive in $n$, so the limit exists; the Gibbs property follows from the Ruelle transfer operator $\mathcal L_pf(x)=\sum_{Ty=x}e^{p(y)}f(y)$, whose spectral radius is $e^{P(p)}$ and whose positive eigenfunction and eigenmeasure produce the Gibbs state. The variational principle is obtained from the Gibbs property by comparing the local entropy and potential with the normalisation, and the converse inequality from the relative entropy $D(\mu\|\mu_p)\ge0$. The details are the standard theory of Ruelle and Bowen.

**Corollary (generating function and Legendre transform).** In the finite-state case with transfer matrix $A$, $P(p)=\log\rho(A)$; the Legendre transform of the pressure as a function of the potential parameter is the entropy spectrum. The normalised generating function is $F(\beta)=-\beta^{-1}P(-\beta p)$; it is a purely analytic normalisation of the pressure, with no extra structure assumed.

**Theorem (periodic orbits).** For a topologically mixing hyperbolic system and a Hölder potential,

$$
P(p)=\lim_{n\to\infty}\frac1n\log\sum_{T^nx=x}\exp S_np(x),
$$

the sum over fixed points of $T^n$. The proof compares the partition sum with the periodic-orbit sum using the Gibbs property and the specification property.

## Summary

The topological pressure $P(p)$ is the exponential growth rate of the partition sum of a potential $p$. A Gibbs state has cylinder probabilities comparable to $e^{S_np-nP(p)}$; it is the unique equilibrium state and satisfies the variational principle $P(p)=\sup_\mu(h_\mu+\int p\,d\mu)$. The pressure is the exponential rate of the partition sum; its normalised form $F(\beta)=-\beta^{-1}P(-\beta p)$ is a generating function, its Legendre transform gives the entropy spectrum, and for hyperbolic systems the pressure is the logarithm of the spectral radius of the weighted transfer operator.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $p$ | Continuous potential |
| $S_np$ | Birkhoff sum of $p$ |
| $P(p)$ | Topological pressure |
| $\mathcal M_T$ | $T$-invariant probability measures |
| $\mu_p$ | Gibbs/equilibrium state |
| $h_\mu$ | Measure-theoretic entropy |
| $\mathcal L_p$ | Weighted transfer operator |
| $\rho(A)$ | Spectral radius of the transfer matrix |

## Further Reading

- David Ruelle, *Thermodynamic Formalism* (Addison-Wesley, 1978).
- Rufus Bowen, *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms* (Springer, 1975).
- Peter Walters, *An Introduction to Ergodic Theory* (Springer, 1982).
- Gerhard Keller, *Equilibrium States in Ergodic Theory* (Cambridge University Press, 1998).
