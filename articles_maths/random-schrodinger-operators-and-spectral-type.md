# __Random Schrödinger Operators and Spectral Type__

## Introduction

Every Schrödinger operator in the corpus is written with a deterministic potential. The present article writes the potential as a random variable and asks which spectral types the resulting operator has. The model is the discrete one on the lattice $\mathbb Z^d$, the Anderson model, and the questions are the almost-sure spectrum and the pure-point, singular-continuous and absolutely-continuous parts of the spectral measure. The article is a survey of definitions and of the standard results; it proves nothing new, and it records where the literature leaves an open question.

## The Model

Let $d\ge1$ and let $\{\omega_x\}_{x\in\mathbb Z^d}$ be independent identically distributed real random variables with bounded density. On $\ell^2(\mathbb Z^d)$ let
$$
(H_\omega\psi)(x)=\sum_{\lvert y-x\rvert=1}\bigl(\psi(y)-\psi(x)\bigr)+\lambda\,\omega_x\,\psi(x),
$$
where $\lambda>0$ is the disorder. The operator is bounded and self-adjoint. The shifts of the lattice act on the environment, so the family $(H_\omega)$ is ergodic under $\mathbb Z^d$; the almost-sure spectrum $\Sigma$ is a fixed closed set, and the spectral types of $H_\omega$ are deterministic almost surely.

## The Almost-Sure Spectrum

**Standard result (Pastur).** The almost-sure spectrum is
$$
\Sigma=[-2d,\,2d]+\operatorname{supp}(\lambda\omega),
$$
up to the standard hypotheses on the distribution (Pastur; standard literature, cited). On $\ell^2(\mathbb Z)$ with $\operatorname{supp}\omega=[-1,1]$ one gets $\Sigma=[-2+\lambda,2+\lambda]\cap[-2-\lambda,2+\lambda]$ in the small-disorder regime, and the interval shape is the standard picture.

The spectral theorem of *Unbounded Operators and Spectral Measures* applies to $H_\omega$ and gives the decomposition of the spectral measure of any vector into its absolutely continuous, singular continuous and pure-point parts. The question is which parts are non-zero.

## The Three Spectral Types

A self-adjoint operator has a spectral measure whose absolutely continuous part is carried by an absolutely continuous measure, whose singular continuous part is carried by a measure singular to Lebesgue but with no atoms, and whose pure-point part is the sum of the point masses. For the Anderson model the three possibilities are not symmetric:

- **Pure point.** For $d=1$ and every $\lambda>0$, $H_\omega$ has pure-point spectrum and exponentially decaying eigenfunctions almost surely (Pastur; Kunz–Souillard; Goldsheid–Molchanov–Pastur; standard literature, cited). The same conclusion holds in every $d$ at large disorder (Fröhlich–Martinelli–Scoppola–Spencer; standard literature, cited).
- **Absolutely continuous.** For $d\ge3$ and small disorder, the spectrum contains an interval of absolutely continuous spectrum (Kiselev–Last–Simon; Germinet–Klein; standard literature, cited). The mechanism is the extended-state regime near the band centre.
- **Singular continuous.** Whether singular continuous spectrum occurs for this operator in the standard models is a question; the literature contains results for related models and the status is recorded as a question here.

## What Is Open

The dimension contrast is the classical open-problem area. In $d=2$, the question of whether the spectrum is pure point for all $\lambda$ or whether an absolutely continuous part survives at small disorder is open (and the weak-disorder regime in $d=2$ is the standard formulation of the question). In $d\ge3$, whether the entire spectrum is pure point at large disorder and whether the absolutely continuous part at weak disorder extends to the whole band are questions with partial answers in the literature. This article states these as questions; it does not settle them.

## The Capacitary Side

The corpus's *Potential Theory* supplies the capacity and the equilibrium measure. In the random-operator literature the capacity enters through the multiscale analysis: a singular measure of finite capacity is controlled by the capacity of cubes, and the capacity of a cube of side $L$ in $\mathbb Z^d$ grows like $L^{d-2}$. The corpus's note that capacity is the commodity that multiscale analysis spends is the right reading; the article records the dictionary between the corpus's $\operatorname{cap}(K)$ and the Wiener criterion of *Potential Theory*, and leaves the multiscale argument to the literature.

## Summary

The Anderson model on $\mathbb Z^d$ is the standard random Schrödinger operator. Its almost-sure spectrum is deterministic by ergodicity; in $d=1$ and at large disorder the spectrum is pure point, in $d\ge3$ at small disorder there is absolutely continuous spectrum in a band, and the remaining cases are open questions stated here. The corpus has no random potential elsewhere; this article supplies the definitions and cites the standard literature for the theorems.

## Summary of Notation

| symbol | meaning |
|---|---|
| $d$ | lattice dimension |
| $\omega_x$ | independent random potential values |
| $\lambda$ | disorder |
| $H_\omega$ | Anderson Hamiltonian on $\ell^2(\mathbb Z^d)$ |
| $\Sigma$ | almost-sure spectrum |
| $N(V)$, $R_T$, $\sigma(T)$ | as in *The Spectra of Self-Adjoint Operators of the Form* |
| $\operatorname{cap}$ | capacity of *Potential Theory* |

## Further Reading

- Werner Kirsch, *An Invitation to Random Schrödinger Operators* (2008), for the model and the spectral-type results.
- Leonid Pastur and Alexander Figotin, *Spectra of Random and Almost-Periodic Operators* (Springer, 1992), for the ergodic spectrum.
- Abel Klein, *Absolutely Continuous Spectrum in a Class of Random Schrödinger Operators*, and the multiscale-analysis papers of the field, for the absolutely continuous part.
