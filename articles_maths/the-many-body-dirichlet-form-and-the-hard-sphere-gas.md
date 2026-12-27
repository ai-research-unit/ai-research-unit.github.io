# __The Many-Body Dirichlet Form and the Hard-Sphere Gas__

## Introduction

A Dirichlet form on one register is the object of *Dirichlet Forms and the Hermitian Dirichlet Principle*: a closed, coercive, Markovian Hermitian form on a Hilbert space, its generator a self-adjoint positive operator. The present article writes the form on the configuration space of $N$ identical particles instead of on one register. The punctures of the configuration space — the coincidence sets — are the hard-core condition, and the form is the quadratic form of the hard-sphere gas. The article is definitional: it writes the space, the form, the ground state and the occupation questions, and cites the standard literature for the analysis.

## The Configuration Space and Its Punctures

Let $N\ge1$ and let the one-particle space be $L^2(\mathbb R^3)$. The configuration space of $N$ labelled particles is
$$
\Omega_N=\mathbb R^{3N}\setminus \Delta_N,\qquad \Delta_N=\{(x_1,\dots,x_N):x_i=x_j\ \text{for some }i\ne j\},
$$
the set of collision configurations removed. The symmetric group $S_N$ acts on $\Omega_N$ by permuting the labels; the bosonic sector is the symmetric subspace, the fermionic sector the antisymmetric one. The bosonic sector is the $L^2$-space of the quotient $\Omega_N/S_N$.

The symmetric $N$-particle space is constructed from the one-particle space by the symmetric power of *Symmetric Powers*; the antisymmetric sector by the exterior power of *Exterior Powers*. The tensor product and the partial trace of *Registers: Tensor Products, Partial Trace and Entanglement* give the two-sector decomposition.

## The Dirichlet Form

Let $\mathfrak{q}_0$ be the free one-particle form, $\mathfrak{q}_0(f)=\int|\nabla f|^2$. For a symmetric function $\Psi$ on $\Omega_N$, define
$$
\mathfrak{q}_N(\Psi)=\int_{\Omega_N}\sum_{i=1}^N|\nabla_{x_i}\Psi(x)|^2\,dx .
$$
The form domain is the closure of the smooth compactly supported functions vanishing near $\Delta_N$ in the norm $\mathfrak{q}_N+\|\cdot\|^2$. By *Closed Forms and the Associated Operator*, the form is closed and positive and determines a self-adjoint operator $H_N$, the $N$-particle hard-sphere Laplacian: the free Laplacian on $\Omega_N$ with Dirichlet boundary conditions on the collision set. The boundary condition is the hard-core condition: wave functions vanish when two particles coincide.

The form is Markovian (the truncation $(0\vee\Psi)\wedge1$ contracts the form in the sense of *The Markov Property and the Semigroup*), so $T_t=\exp(-tH_N)$ is a contraction semigroup and the associated process is the symmetric $N$-particle diffusion killed on the collision set.

## The Ground State and the Occupation Question

A ground state is a self-adjoint projection $P_0$ onto the lowest spectral value of $H_N$; the min–max principle of *The Spectra of Self-Adjoint Operators of the Form* identifies the lowest value with the infimum of the Rayleigh quotient,
$$
E_0(N)=\inf_{\Psi\in\mathcal D(\mathfrak{q}_N),\,\Psi\ne0}\frac{\mathfrak{q}_N(\Psi)}{\|\Psi\|^2}.
$$
The question the article records is the occupation of this ground state: whether a fixed one-particle orbital is macroscopically occupied, in the sense of the $N$-particle — cold-atom or Bose-gas — literature. For the free hard-sphere gas the ground state is known only through its variational character; the occupation question is stated here as a question, not as a theorem.

## The Mean-Field Reading and the Dilute Limit

For large $N$ the interaction region — the diagonal — is thin relative to the volume of the box, and the form scales. The mean-field reading replaces the $N$-particle form by the nonlinear one-particle functional of the Gross–Pitaevskii type; this is standard literature (cited) and is imported, not derived. The dilute limit, in which the particle diameter tends to zero while the scattering length is fixed, is the second question of the article: whether the $N$-particle form converges to the mean-field functional, and in which topology. The literature's answers are cited; the corpus states the question.

## Summary

The $N$-particle hard-sphere gas is the Dirichlet form $\mathfrak{q}_N$ on the punctured configuration space $\Omega_N$, closed and Markovian, with a self-adjoint generator $H_N$. The bosonic sector is the symmetric power of the one-particle space. The ground state has a variational characterisation; the occupation question and the dilute-limit convergence are open questions stated here and answered only in the cases the standard literature records.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$ | particle number |
| $\Omega_N$ | configuration space with the collision set removed |
| $\Delta_N$ | the collision (coincidence) set |
| $\mathfrak{q}_N$ | the many-body Dirichlet form |
| $H_N$ | its associated self-adjoint operator |
| $E_0(N)$ | ground-state energy |
| $\mathcal D(\mathfrak{q}_N)$ | form domain |

## Further Reading

- Masatoshi Fukushima, Yoichi Oshima and Masayoshi Takeda, *Dirichlet Forms and Symmetric Markov Processes* (De Gruyter, 2nd ed. 2011), for the single-register theory.
- Sergio Albeverio, Yuri Kondratiev and Michael Röckner, *Analysis and Geometry on Configuration Spaces*, for Dirichlet forms on configuration spaces.
- Elliott H. Lieb, Robert Seiringer, Jan Philip Solovej and Jakob Yngvason, *The Mathematics of the Bose Gas and Its Condensation* (Birkhäuser, 2005), for the hard-sphere gas and the dilute limit.
