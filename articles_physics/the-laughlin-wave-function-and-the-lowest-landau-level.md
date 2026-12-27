# __The Laughlin Wave Function and the Lowest Landau Level__

----> <a href="../articles_physics_simplified/the-laughlin-wave-function-and-the-lowest-landau-level_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*Landau Levels in Biquaternionic Form* writes the single-particle problem — the Landau fixing condition, the degeneracy and the flux quantum — and its *Open Questions* records the many-body problem as outside its range. *Anyons and Braid Statistics in Biquaternionic Form* writes the statistics of the excitations, not the many-body state. *Fock Space and Creation/Annihilation Operators in Biquaternionic Form* supplies the second-quantised language. This article writes the many-body state: the lowest Landau level as a polynomial space, the Laughlin wave function, the spherical geometry, the pseudopotential and zero-mode reading, and the gap and incompressibility as questions.

## The Lowest Landau Level as a Degeneracy Space

A particle of charge $q$ and mass $m$ in a perpendicular field $B$ has the energies $\hbar\omega_c(n+\tfrac12)$ with $\omega_c=qB/m$, and the ground level $n=0$ is degenerate. In the symmetric gauge $A=\tfrac12 B(-y,x)$ the lowest Landau level (LLL) is spanned by
$$
\varphi_l(z)=\frac{1}{\sqrt{2\pi\, 2^{l}l!\,\ell_B^{2(l+1)}}}\ z^{l}\,e^{-|z|^2/4\ell_B^2},\qquad l=0,1,2,\dots,\qquad \ell_B^2=\frac{\hbar}{qB},
$$
with $z=x+iy$; the degeneracy on a plane of area $A$ is $A/(2\pi\ell_B^2)$ (the flux quantum $\Phi_0=2\pi\hbar/q$ gives one state per flux quantum) — the degeneracy and flux quantum of *Landau Levels in Biquaternionic Form*. On a disk of radius $R$ with $N_\phi$ flux quanta, the LLL consists of the polynomials of degree $\le N_\phi-1$ in $z$ times the Gaussian: the **polynomial description**.

## The Many-Body Polynomial Description

For $N$ fermions the LLL many-body states are the antisymmetric polynomials $\psi(z_1,\dots,z_N)\,e^{-\sum_i|z_i|^2/4\ell_B^2}$, with $\psi$ antisymmetric and holomorphic. The polynomials are the antisymmetric sector of the polynomial ring — the exterior power of *Exterior Powers* on the register of the single-particle states — and the Vandermonde determinant
$$
\psi_{\mathrm{FQH}}(z_1,\dots,z_N)=\prod_{i<j}\bigl(z_i-z_j\bigr)\,\exp\Bigl(-\frac{1}{4\ell_B^2}\sum_i|z_i|^2\Bigr)
$$
is the integer-Hall ground state of $N$ filled LLL orbitals.

## The Laughlin Wave Function

The **Laughlin wave function** at filling $1/m$ (odd integer $m$) is
$$
\psi_{m}(z_1,\dots,z_N)=\prod_{i<j}\bigl(z_i-z_j\bigr)^{m}\exp\Bigl(-\frac{1}{4\ell_B^2}\sum_i|z_i|^2\Bigr),
$$
the antisymmetric state of $N$ fermions at angular momentum $m$ per pair (standard literature, Laughlin 1983; cited). For $m=1$ it is the Vandermonde determinant above; for $m$ odd and larger it vanishes as a pair of particles coincide, as $(z_i-z_j)^m$, the order that the Coulomb repulsion prefers. Its filling is $\nu=1/m$ with respect to the flux, and the state is the polynomial of degree $m(N-1)$ in each variable, i.e. it lives on the sphere of $N_\phi=m(N-1)$ flux quanta.

## The Spherical Geometry

On the sphere of radius $R=S\ell_B$, $N_\phi=2S$ flux quanta pass through the surface; the LLL orbitals are
$$
\varphi_{l}(u,v)=\sqrt{\tfrac{2S+1}{4\pi R^2}}\binom{2S}{l}^{1/2}u^{l}v^{2S-l},\qquad (u,v)\in\mathbb C^2,\ |u|^2+|v|^2=1,
$$
with the spinor coordinates $u=\cos(\theta/2)e^{i\phi/2}$, $v=\sin(\theta/2)e^{-i\phi/2}$ (standard literature, cited). The Laughlin state on the sphere is
$$
\psi_{m}=\prod_{i<j}\bigl(u_iv_j-u_jv_i\bigr)^{m},\qquad N_\phi=m(N-1),
$$
the rotational invariant of maximal angular momentum — the spherical conventions are imported (standard literature, cited). The sphere is the geometry in which the state is rotationally invariant and the finite-size spectrum is cleanly labelled by the total angular momentum.

## Zero-Mode and Pseudopotential Reading

The **Haldane pseudopotentials** $V_l$ are the energies assigned to a pair of particles in relative angular momentum $l$; a model Hamiltonian with pseudopotentials $V_l$ is a sum over pairs of projectors onto the relative-angular-momentum channels (standard literature, cited). For the Laughlin state $\psi_m$ the key statement is: $\psi_m$ is the unique zero-energy eigenstate of the Hamiltonian that penalises the relative angular momenta $l<m$ (for fermions $l$ odd, $l\le m-2$) and vanishes otherwise (standard literature, cited). Equivalently: every pair in $\psi_m$ has relative angular momentum $\ge m$, and the state is the unique polynomial with that property — the **zero-mode** reading of the Laughlin state. The zero-mode count is the combinatorial count of the polynomial (the "squeezing" of the partition), not the spectral count.

## The Gap

Whether the realistic Coulomb Hamiltonian (the LLL projection of the $1/r$ interaction plus the background) has a **gap** above the Laughlin ground state in the thermodynamic limit is a question. Numerical work gives the finite-size spectra and the gap for small systems (standard literature, cited); the rigorous statement in the thermodynamic limit is open. The article states the question; it does not claim the gap.

## Incompressibility

**Incompressibility** is the statement that the bulk density cannot be changed by a local perturbation at fixed chemical potential — the finite energy cost of a density change, the compressibility zero. The standard statement for the Laughlin state is that the trial state is incompressible in the sense of the plasma analogy (the two-dimensional Coulomb gas is in a screening phase at the Laughlin plasma parameter $m$) — standard literature, cited. Whether the realistic Coulomb ground state is incompressible is a question; the article states the question and the analogy as the standard one.

## The Single-Particle Result at the End of the Chain

The chain ends in the single-particle result of *Landau Levels in Biquaternionic Form*: the degeneracy, the flux quantum, the Landau fixing condition, and the relativistic oscillator; the biquaternion algebra supplies the single-particle level. The many-body state of this article is imported in its standard form; the corpus's anyon article supplies the statistics of the excitations (the quasiparticles with charge $e/m$ and statistics $\theta=\pi/m$, standard literature, cited) and not the state. What the framework could add is the algebra of the many-body polynomial — the symmetric and exterior powers of the single-particle module; the article records that this is the corpus's language, not a new result.

## Summary

The lowest Landau level is the polynomial space of degree at most $N_\phi$ in $z$ times the Gaussian; the Laughlin state $\psi_m=\prod_{i<j}(z_i-z_j)^m$ (spherical $\prod(u_iv_j-u_jv_i)^m$) is the antisymmetric zero mode of the pseudopotential that penalises relative angular momentum below $m$. The gap above the Laughlin state in the thermodynamic limit and the incompressibility of the Coulomb ground state are questions.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\ell_B$ | magnetic length |
| $z_i$ | particle coordinate |
| $m$ | odd integer of the Laughlin state |
| $N_\phi$ | number of flux quanta |
| $V_l$ | Haldane pseudopotential |
| $u,v$ | spinor coordinates on the sphere |

## Further Reading

- Robert B. Laughlin, *Anomalous Quantum Hall Effect: An Incompressible Quantum Fluid with Fractionally Charged Excitations*, Physical Review Letters (1983), for the state.
- F. Duncan M. Haldane, *Fractional Quantization of the Hall Effect: A Hierarchy of Incompressible Quantum Fluid States*, for the pseudopotentials and the sphere.
- Robert B. Laughlin, *Elementary Theory: The Incompressible Quantum Fluid*, and the standard quantum-Hall reviews, for the plasma analogy and the gap.
