# __The Heisenberg Ferromagnet in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-heisenberg-ferromagnet-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*The Generalized Bloch Ball for Spin 1 in the Biquaternion Framework* writes the spin-one operators and their state space; *Thermality: KMS States and the Modular Flow in Biquaternionic Form* and *Gibbs States and the Modular Hamiltonian in Biquaternionic Form* write the Gibbs and KMS layer. The exchange interaction and the spin-wave law are absent from the corpus. This article writes the Heisenberg ferromagnet on a lattice with the corpus's spin operators: the exchange Hamiltonian, the ferromagnetic ground state, the spin-wave dispersion and the $T^{3/2}$ law, the spherical model, and the question of spontaneous magnetisation where the standard results do not decide it.

## The Exchange Hamiltonian

Let $\Lambda$ be a finite lattice (hypercubic, nearest-neighbour) and let $\vec S_x$ be the spin operator at the site $x$; for spin $s$, $\vec S_x^2=s(s+1)$ and the components obey $[S_x^a,S_y^b]=i\epsilon_{abc}S_x^c\,\delta_{xy}$. The **Heisenberg ferromagnet** is
$$
H=-J\sum_{\langle x,y\rangle}\vec S_x\cdot\vec S_y,\qquad J>0,
$$
the sum over nearest-neighbour pairs. The exchange interaction $\vec S_x\cdot\vec S_y$ is the same spin operator of *The Generalized Bloch Ball for Spin 1 in the Biquaternion Framework* contracted at two sites; the Hamiltonian commutes with the total spin $\vec S_{\mathrm{tot}}=\sum_x\vec S_x$ and with the translation group of the lattice.

## The Ferromagnetic Ground State

For $J>0$ the ground state is the fully polarised state
$$
|\Omega\rangle=\bigotimes_{x\in\Lambda}|s,s\rangle_x ,
$$
with the energy $E_0=-J\,s^2\,|\langle x,y\rangle|$; the ferromagnetic state is an eigenvector of every $\vec S_x\cdot\vec S_y$ with eigenvalue $s^2$. The state is in the symmetric sector of the spin-one (or spin-$s$) register at every site; the state space and the operators are those of the Bloch-ball article. The ground state of the ferromagnetic sign is the standard one (standard literature, cited); the antiferromagnetic sign $J<0$ is a different model and is not treated here.

## Spin-Wave Theory

The **Holstein–Primakoff** representation writes the spin operators in terms of bosonic creation and annihilation operators on each site, $S_x^+=(\sqrt{2s}\,a_x^\dagger+\dots)$, and truncates at quadratic order about the polarised state. The quadratic Hamiltonian is diagonal in the Fourier modes,
$$
H=E_0+\sum_k \omega_k\,b_k^\dagger b_k,\qquad
\omega_k=2\,J\,s\,z\Bigl(1-\frac{1}{z}\sum_{\delta}e^{ik\cdot\delta}\Bigr)\ \approx\ J\,s\sum_\delta\bigl(k\cdot\delta\bigr)^2 ,
$$
with $z$ the number of nearest neighbours and $\delta$ the neighbour vectors. The **spin waves** are the bosonic excitations with this dispersion; the modes are the Fock modes of *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, and the diagonalising transformation is a Bogoliubov-type transformation of *Bogoliubov Transformations in Biquaternionic Form*. The quadratic truncation is the imported step (standard literature, cited).

## The $T^{3/2}$ Magnetisation Law

The spin-wave calculation gives the low-temperature magnetisation
$$
\frac{M(T)}{M(0)}=1-c\Bigl(\frac{k_BT}{Js}\Bigr)^{3/2}
$$
in three dimensions, with $c$ the positive constant of the standard spin-wave computation (proportional to $\zeta(3/2)/s$, with the prefactor fixed by the lattice and the convention of $J$) — the **Bloch $T^{3/2}$ law** (standard literature, cited). The exponent is read off the quadratic dispersion: the number of thermal spin waves is $\int d^3k\,(e^{\omega_k/k_BT}-1)^{-1}\propto T^{3/2}$ because $\omega_k\sim k^2$. The law is the low-temperature prediction of spin-wave theory; its correction from interactions is the standard subject of the higher-order spin-wave theory (cited). In one and two dimensions the integral diverges at small $k$, which is the analytic face of the absence of order (next section).

## The Spherical Model

The **spherical model** (Berlin–Kac) replaces the constraint $\vec S_x^2=s(s+1)$ at each site by a single global constraint $\sum_x\vec S_x^2=Ns(s+1)$, making the model solvable in every dimension: the partition function is a Gaussian integral with one Lagrange multiplier, the saddle-point fixes the multiplier, and the model has a phase transition in $d>2$. Its critical exponents differ from the Heisenberg model's in $d=3$; the spherical model is the exactly solvable comparison, not a reading of the Heisenberg model (standard literature, cited). The article records it as the solvable reference point.

## Spontaneous Magnetisation

The question is whether the Gibbs state of the Heisenberg ferromagnet on an infinite lattice has long-range order, $m=\lim_{|x-y|\to\infty}\langle\vec S_x\cdot\vec S_y\rangle\ne0$.

- **One dimension.** $m=0$ at every $T>0$ (standard literature, cited).
- **Two dimensions, isotropic.** $m=0$ at every $T>0$ by the Mermin–Wagner theorem: a continuous symmetry cannot be broken in $d\le2$ at $T>0$ (standard literature, cited).
- **Three dimensions.** $m\ne0$ at low temperature (standard literature: the infrared-bound and reflection-positivity arguments of Fröhlich–Simon–Spencer; cited).
- **Remaining cases.** The critical temperature in $d=3$ is not known in closed form; the two-dimensional anisotropic or long-range cases have partial results (cited) and open questions; the exact $T_c$ and the nature of the transition are questions.

## The Gibbs and KMS Reading

The finite-volume Gibbs state is the one of *Gibbs States and the Modular Hamiltonian in Biquaternionic Form*, $\rho=e^{-\beta H}/Z$, and its modular Hamiltonian is $\beta H$ up to the constant. The thermodynamic limit of the Gibbs states is the KMS state of *Thermality: KMS States and the Modular Flow in Biquaternionic Form*; the absence of spontaneous magnetisation in $d\le2$ is the statement that the KMS state is unique at every $\beta$, and the ordered phase in $d=3$ is the statement that the KMS state is not. The article records the dictionary and claims no new result.

## Summary

The Heisenberg ferromagnet is $H=-J\sum_{\langle x,y\rangle}\vec S_x\cdot\vec S_y$ with the corpus's spin operators. Its ground state is the fully polarised state; spin-wave theory gives the quadratic dispersion and the $T^{3/2}$ Bloch law; the spherical model is the exactly solvable comparison. Spontaneous magnetisation is absent in $d\le2$ at $T>0$, present in $d=3$ at low temperature, and the critical temperature and the remaining cases are questions.

## Summary of Notation

| symbol | meaning |
|---|---|
| $J>0$ | exchange coupling |
| $\vec S_x$ | spin operator at site $x$ |
| $z$, $\delta$ | coordination number, neighbour vectors |
| $\omega_k$ | spin-wave dispersion |
| $M(T)$ | magnetisation |
| $m$ | long-range order parameter |

## Further Reading

- Charles Kittel, *Quantum Theory of Solids* (Wiley, 1963), for the spin-wave calculation of the $T^{3/2}$ law.
- Freeman Dyson, *General Theory of Spin-Wave Interactions*, for the interaction corrections.
- Theodore H. Berlin and Max Kac, *The Spherical Model of a Ferromagnet*, for the spherical model.
- Jürg Fröhlich, Elliott H. Lieb and Thomas Spencer, *Phase Transitions and Reflection Positivity*, for the three-dimensional order.
- N. David Mermin and Herbert Wagner, *Absence of Ferromagnetism or Antiferromagnetism in One- or Two-Dimensional Isotropic Heisenberg Models*, for the two-dimensional statement.
