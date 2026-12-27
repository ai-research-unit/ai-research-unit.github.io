# __The Sherrington–Kirkpatrick Model and the Parisi Functional__

## Introduction

A spin glass is a disordered spin system whose couplings are random and whose quenched free energy is the quantity of interest. The Sherrington–Kirkpatrick model is the mean-field spin glass: $N$ spins, all coupled to all, with independent Gaussian couplings of variance $1/N$. The present article states the model, the quenched pressure, the Parisi functional and the variational formula, and distinguishes the replica computation — which is a heuristic derivation — from the theorem, which is the standard literature's (Guerra's interpolation, Talagrand's proof). The corpus's thermodynamic formalism and large deviations supply the vocabulary; no result is claimed here.

## The Model

Let $(\sigma_1,\dots,\sigma_N)\in\{-1,+1\}^N$ and let $(g_{ij})_{1\le i<j\le N}$ be independent standard Gaussian variables. The Hamiltonian is
$$
H_N(\sigma)=-\frac{1}{\sqrt N}\sum_{1\le i<j\le N} g_{ij}\,\sigma_i\sigma_j ,
$$
and the partition function at inverse temperature $\beta>0$ is
$$
Z_N(\beta)=\sum_{\sigma\in\{-1,+1\}^N}\exp\bigl(-\beta H_N(\sigma)\bigr).
$$
The quenched pressure is
$$
p(\beta)=\lim_{N\to\infty}\frac{1}{N}\,\mathbb E\log Z_N(\beta),
$$
where the expectation is over the couplings and the limit exists (a priori bound plus the interpolation comparison; standard literature, cited). The quenched pressure is the mean-field analogue of the pressure of *Thermodynamic Formalism: Pressure, Gibbs States and Variational Principles*.

## The Quenched Pressure and the Replica Computation

The replica computation writes the quenched average $\mathbb E\log Z_N$ as the limit of the moments $\mathbb E Z_N^n$ as $n\to0$, computes the moments by Gaussian integration over the couplings, and obtains an expression in the overlap matrix $q_{ab}=\frac1N\sum_i\sigma_i^a\sigma_i^b$ for replicas $a,b$: Gaussian integration gives
$$
\mathbb E Z_N(\beta)^n=\sum_{\sigma^1,\dots,\sigma^n}\exp\Bigl(\frac{\beta^2 N}{4}\sum_{a,b}q_{ab}^2-\frac{\beta^2 n}{4}\Bigr),
$$
and the replica method then continues the functional of the $q_{ab}$ to $n\to0$. The computation is a heuristic: the analytic continuation in $n$ is not justified at the level of the computation, and the symmetry among replicas is an assumption. The replica computation and the replica identity are the subject of *Replica Moments and the Area Law on a Register*.

## The Parisi Functional

The Parisi functional is built from a nondecreasing function $x:[0,1]\to[0,1]$ with $x(1)=1$, the **Parisi order parameter**, by a recursion over the jumps of $x$: one starts from $\Phi_0(u)=\log\cosh u$ and applies, at each step of the (finite) order parameter, the operation that averages $\Phi$ against a centred Gaussian of the variance fixed by the jump and takes the logarithm divided by the jump. The resulting number is
$$
P_\beta(x)=\text{the value at the origin}-\frac{\beta^2}{2}\int_0^1 x(t)\,dt ,
$$
with the explicit recursion given in the standard references (cited); the notation here is only the shape. The Parisi formula states
$$
p(\beta)=\inf_{x}P_\beta(x),
$$
where the infimum is over the nondecreasing order parameters (Parisi; proved by Talagrand for the pure model and by Panchenko for the mixed model — standard literature, cited). The minimiser exists and is unique (strict convexity of the Parisi functional; Auffinger–Chen, standard literature, cited); the structure of the Gibbs measure at low temperature belongs to the Parisi theory and is not restated here.

## The Variational Principle and the Gaussian Process

The leading-order term of the Parisi functional can be read as a variational principle over the Gaussian process of covariances $q$. The variational principle is the one of *Thermodynamic Formalism: Pressure, Gibbs States and Variational Principles* with the energy replaced by the random Hamiltonian. The large-deviations rate function of *Large Deviations on an Informational Sector* gives the entropy of the overlap distribution; the combination is the standard interpolation argument of the literature (cited), not a new derivation.

## Summary

The SK model is the mean-field spin glass; its quenched pressure is given by the infimum of the Parisi functional, a theorem of the standard literature. The replica computation is a heuristic derivation; the theorem is the interpolation formula. The minimiser is unique and the pressure is the value of the functional at it; the replica computation is a heuristic and the interpolation argument is the proof.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$ | number of spins |
| $g_{ij}$ | Gaussian couplings |
| $H_N$ | SK Hamiltonian |
| $Z_N$, $p(\beta)$ | partition function and quenched pressure |
| $q_{ab}$ | replica overlap |
| $x(t)$ | Parisi order parameter |
| $P_\beta(x)$ | Parisi functional |

## Further Reading

- Dmitry Panchenko, *The Sherrington–Kirkpatrick Model* (Springer, 2013), for the Parisi formula and the interpolation argument.
- Michel Talagrand, *The Parisi Formula*, Annals of Mathematics (2006), for the proof of the formula for the SK model.
- Francesco Guerra, *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*, for the interpolation bound.
