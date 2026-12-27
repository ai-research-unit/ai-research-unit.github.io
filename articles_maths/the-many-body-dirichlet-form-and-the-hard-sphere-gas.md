# __The Many-Body Dirichlet Form and the Hard-Sphere Gas__

## Introduction

A Dirichlet form on one register is the object of *Dirichlet Forms and the Hermitian Dirichlet Principle*: a closed, coercive, Markovian Hermitian form on a Hilbert space, its generator a self-adjoint positive operator. The present article writes the form on the configuration space of $N$ identical hard spheres of diameter $a>0$ instead of on one register. The excluded tubes $|x_i-x_j|<a$ around the coincidence sets are the hard-core condition, and the form is the quadratic form of the hard-sphere gas. The article is definitional: it writes the space, the form, the ground state and the occupation questions, and cites the standard literature for the analysis.

## The Configuration Space and the Hard Core

Let $N\ge1$, let the one-particle space be $L^2(\mathbb R^3)$, and let $a>0$ be the sphere diameter. The configuration space of $N$ labelled hard spheres is
$$
\Omega_N(a)=\{(x_1,\dots,x_N)\in\mathbb R^{3N}:|x_i-x_j|>a\ \text{for all } i\ne j\},
$$
the closed tubes $|x_i-x_j|\le a$ of the collision set $\Delta_N=\{x_i=x_j\}$ removed. The symmetric group $S_N$ acts on $\Omega_N(a)$ by permuting the labels; the bosonic sector is the symmetric subspace, the fermionic sector the antisymmetric one. The bosonic sector is the $L^2$-space of the quotient $\Omega_N(a)/S_N$.

The points themselves, $a=0$, are not a hard core: $\Delta_N$ has codimension $3$ in $\mathbb R^{3N}$ and $H^1$-capacity zero, so the closure of $C_c^\infty(\mathbb R^{3N}\setminus\Delta_N)$ in $H^1$ is $H^1(\mathbb R^{3N})$ and the form with the collision points removed is the free form, with no interaction. The hard-core condition is the exclusion of the tubes of radius $a$; the limit $a\to0$ is taken with $Na$ fixed, as below.

The symmetric $N$-particle space is constructed from the one-particle space by the symmetric power of *Symmetric Powers*; the antisymmetric sector by the exterior power of *Exterior Powers*. The tensor product and the partial trace of *Registers: Tensor Products, Partial Trace and Entanglement* give the two-sector decomposition.

## The Dirichlet Form

Let $\mathfrak{q}_0$ be the free one-particle form, $\mathfrak{q}_0(f)=\int|\nabla f|^2$. For a symmetric function $\Psi$ on $\Omega_N(a)$, define
$$
\mathfrak{q}_N(\Psi)=\int_{\Omega_N(a)}\sum_{i=1}^N|\nabla_{x_i}\Psi(x)|^2\,dx .
$$
The form domain is the closure of the smooth compactly supported functions on $\Omega_N(a)$ in the norm $\mathfrak{q}_N+\|\cdot\|^2$. By *Closed Forms and the Associated Operator*, the form is closed and positive and determines a self-adjoint operator $H_N$, the $N$-particle hard-sphere Laplacian: the free Laplacian on $\Omega_N(a)$ with Dirichlet boundary conditions on the tubes $\{|x_i-x_j|=a\}$. The boundary condition is the hard-core condition: wave functions vanish at contact, $|x_i-x_j|=a$.

The form is Markovian (the truncation $(0\vee\Psi)\wedge1$ contracts the form in the sense of *The Markov Property and the Semigroup*), so $T_t=\exp(-tH_N)$ is a contraction semigroup and the associated process is the symmetric $N$-particle diffusion killed on the boundary of the excluded tubes.

## The Ground State and the Occupation Question

A ground state is the spectral projection $P_0$ onto the lowest eigenspace of $H_N$; the min–max principle of *The Spectra of Self-Adjoint Operators of the Form* identifies the lowest value with the infimum of the Rayleigh quotient,
$$
E_0(N)=\inf_{\Psi\in\mathcal D(\mathfrak{q}_N),\,\Psi\ne0}\frac{\mathfrak{q}_N(\Psi)}{\|\Psi\|^2}.
$$
The question the article records is the occupation of this ground state: whether a fixed one-particle orbital is macroscopically occupied, in the sense of the $N$-particle — cold-atom or Bose-gas — literature. For the free hard-sphere gas the ground state is known only through its variational character; the occupation question is stated here as a question, not as a theorem.

## The Mean-Field Reading and the Dilute Limit

For large $N$ the excluded tubes around the collision set are thin relative to the volume of the box, and the form scales. The mean-field reading replaces the $N$-particle form by the nonlinear one-particle functional of the Gross–Pitaevskii type; this is standard literature (cited) and is imported, not derived. The dilute limit, in which the diameter $a$ (the scattering length of a hard sphere) tends to zero while $Na$ stays fixed, is the second question of the article: whether the $N$-particle form converges to the mean-field functional, and in which topology. The literature's answers are cited; the corpus states the question.

## Summary

The $N$-particle hard-sphere gas is the Dirichlet form $\mathfrak{q}_N$ on the configuration space $\Omega_N(a)$ with the tubes $|x_i-x_j|\le a$ removed, closed and Markovian, with a self-adjoint generator $H_N$; the collision points alone ($a=0$) carry no Dirichlet condition. The bosonic sector is the symmetric power of the one-particle space. The ground state has a variational characterisation; the occupation question and the dilute-limit convergence are open questions stated here and answered only in the cases the standard literature records.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$ | particle number |
| $\Omega_N(a)$ | configuration space with the tubes $|x_i-x_j|\le a$ removed |
| $a$ | sphere diameter |
| $\Delta_N$ | the collision (coincidence) set |
| $\mathfrak{q}_N$ | the many-body Dirichlet form |
| $H_N$ | its associated self-adjoint operator |
| $E_0(N)$ | ground-state energy |
| $\mathcal D(\mathfrak{q}_N)$ | form domain |

## Further Reading

- Masatoshi Fukushima, Yoichi Oshima and Masayoshi Takeda, *Dirichlet Forms and Symmetric Markov Processes* (De Gruyter, 2nd ed. 2011), for the single-register theory.
- Sergio Albeverio, Yuri Kondratiev and Michael Röckner, *Analysis and Geometry on Configuration Spaces*, for Dirichlet forms on configuration spaces.
- Elliott H. Lieb, Robert Seiringer, Jan Philip Solovej and Jakob Yngvason, *The Mathematics of the Bose Gas and Its Condensation* (Birkhäuser, 2005), for the hard-sphere gas and the dilute limit.
