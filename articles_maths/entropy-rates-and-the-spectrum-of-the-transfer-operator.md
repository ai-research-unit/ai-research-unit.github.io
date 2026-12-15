# __Entropy Rates and the Spectrum of the Transfer Operator__

## Introduction

For an expanding map the Ruelle–Perron–Frobenius operator acts on densities, its spectral radius is the exponential of the topological pressure, and the derivative of the pressure gives the entropy rate. This article states the spectral-radius theorem for the weighted transfer operator and its entropy-rate reading, and connects the transfer, Koopman and Markov operators. The elementary facts about the transfer operator are in *The Transfer Operator*; the general variational theory is in *Thermodynamic Formalism: Pressure, Gibbs States and Variational Principles*.

## The weighted transfer operator

Let $T:X\to X$ be a piecewise monotone expanding map of a compact interval or a hyperbolic map with a finite Markov partition, and let $p:X\to\mathbb R$ be a Hölder potential. The **weighted transfer operator** (Ruelle operator) is

$$
\mathcal P_p f(x)=\sum_{Ty=x}e^{p(y)}f(y).
$$

**Theorem (spectral radius and pressure).** The operator $\mathcal P_p$ is quasi-compact on a suitable space of Hölder or bounded-variation functions, its spectral radius is

$$
\rho(\mathcal P_p)=e^{P(p)},
$$

and the pressure $P(p)$ is the logarithm of the spectral radius. The leading eigenvalue is simple and positive, with a positive eigenfunction $h$ and an eigenmeasure $\nu$; the Gibbs state is $d\mu_p=h\,d\nu$.

*Proof (sketch).* The upper bound $\rho\le e^{P(p)}$ is the partition-sum estimate; the lower bound and simplicity are the Perron–Frobenius theorem on the quasi-compact positive operator. The identification with the variational pressure is the Gibbs/variational theorem of *Thermodynamic Formalism: Pressure, Gibbs States and Variational Principles*.

**Corollary (entropy rate).** For the potential $p=0$ the spectral radius is $e^{h_{\mathrm{tpl}}(T)}$, so the topological entropy is $\log\rho(\mathcal P_0)$. For a potential $p$ with equilibrium state $\mu_p$, the entropy rate is
$$
h_{\mu_p}(T)=P(p)-\int p\,d\mu_p,
$$
the Legendre transform of the pressure; along a one-parameter family $p_s$, the derivative $P'(s)$ gives the equilibrium average $\int \partial_s p_s\,d\mu_{p_s}$, not the entropy itself.

## Markov chains and duality

For a finite-state Markov chain with transition matrix $P$ the transfer operator on densities is the Markov operator $f\mapsto Pf$; the entropy rate of the chain is

$$
h=-\sum_{i,j}\pi_iP_{ij}\log P_{ij},
$$

where $\pi$ is the stationary distribution. The pressure of the potential $p(i,j)=\log P_{ij}$ is zero, since the associated weighted matrix is the stochastic matrix $P$ with spectral radius $1$; this is the pressure-zero case reflecting the normalisation $\sum_jP_{ij}=1$.

The **Koopman operator** $U_Tf=f\circ T$ and the transfer operator $\mathcal P_T$ are adjoint with respect to an invariant measure:

$$
\int \mathcal P_Tf\cdot g\,d\mu=\int f\cdot g\circ T\,d\mu=\int f\cdot U_Tg\,d\mu.
$$

Thus the spectrum of the transfer operator and the spectrum of the Koopman operator are dual, and the decay of correlations is the decay of the matrix coefficients of the Koopman representation. The detailed operator-theoretic statements are in *The Transfer Operator*.

## Summary

The weighted transfer operator $\mathcal P_p$ has spectral radius $e^{P(p)}$; its positive eigenfunction and eigenmeasure produce the Gibbs state. The pressure is the logarithm of the spectral radius, and the entropy rate of the equilibrium state is the Legendre transform $P(p)-\int p\,d\mu_p$; along a family of potentials, the derivative of the pressure gives the equilibrium average of the derivative of the potential. The transfer operator is the adjoint of the Koopman operator, so the entropy-rate computations are spectral computations.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal P_p$ | Weighted transfer (Ruelle) operator |
| $P(p)$ | Topological pressure |
| $\rho(\mathcal P_p)$ | Spectral radius |
| $h$ | Positive eigenfunction |
| $\nu$ | Eigenmeasure |
| $\mu_p$ | Gibbs state |
| $U_T$ | Koopman operator |
| $h_{\mathrm{tpl}}$ | Topological entropy |

## Further Reading

- David Ruelle, *Thermodynamic Formalism* (Addison-Wesley, 1978).
- Andrzej Lasota and Michael C. Mackey, *Chaos, Fractals, and Noise* (Springer, 2nd ed. 1994).
- Mark Pollicott and Michiko Yuri, *Dynamical Systems and Ergodic Theory* (Cambridge University Press, 1998).
- The corpus article *The Transfer Operator*.
