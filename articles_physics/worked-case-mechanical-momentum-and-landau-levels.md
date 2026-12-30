# __Worked Case: The Mechanical Momentum and the Landau Levels__

## Introduction

This is the fourth worked case in the series that reads one pair of elements — one material and one informational — and uses both sides as working objects. The pair is the mechanical momentum in the material sector and its central Hermitian reading:

$$
-i\tilde\pi_{\imath}\in\mathbb{B}_\Phi,
\qquad
\tilde\pi_{\imath}=(p_{\imath}-qA_{\imath})e_t\in\mathbb{B}_\Psi
\quad\text{(Hermitian and central)},
\qquad
\imath\in\{x,y,z\}.
$$

The material side is the spatial part of the minimally coupled four-momentum; its curvature is the commutator of the material mechanical momenta, a central real multiple of $-ie_t$. The informational side is the central Hermitian Hamiltonian built from the same operators: the commutator is a pure imaginary central element, the transverse pair is a canonical oscillator, and the spectrum is the Landau ladder with the flux degeneracy. The case is the standard Landau exercise read through the switch, and it shows that a field strength which is a curvature on the material side is a central commutator and a ladder spacing on the informational side.

The conventions are those of *The Switch Between the Material Elements and Their Informational Reading* and *Correspondences between the Common Elements of the Material and the Informational Sectors*. The reading of $-i\tilde\pi_{\imath}$ is $+i(-i\tilde\pi_{\imath})=\tilde\pi_{\imath}$. The Landau calculation is that of *Landau Levels in Biquaternionic Form*; the minimal coupling and the kinetic-momentum bracket are those of *The Minimal Coupling in Biquaternionic Form* and *The Kinetic Momentum: A Bracket That Does Not Close*. The charge convention is the Landau article's: $q$ is signed, and the mechanical momentum is $\tilde\pi_{\imath}=(p_{\imath}-qA_{\imath})e_t$. The minimal-coupling article writes the coupled four-momentum as $\tilde P_{\Phi,\mathrm{mech}}=\tilde P_\Phi+q\tilde A_\Phi$; the Landau spatial component $\tilde\pi_{\imath}=(p_{\imath}-qA_{\imath})e_t$ is the same expression with the sign of the charge reversed, and the two conventions differ only by that sign and not in content.

## The Pair and Its Form

**The material element.** The mechanical momentum is the spatial part of the minimally coupled four-momentum

$$
\tilde P_{\mathrm{mech},\Phi}=\tilde P_\Phi+q\tilde A_\Phi,
\qquad
\tilde P_\Phi=iE\,e_t+\vec p_\Phi,
\qquad
\tilde A_\Phi=ia'_t\,e_t+\vec A_\Phi,
$$

written in the coupling article's convention; in the Landau convention of this case the spatial part is $\tilde\pi_{\imath}=(p_{\imath}-qA_{\imath})e_t$. The material counterpart of the central Hermitian $\tilde\pi_{\imath}$ is

$$
-i\tilde\pi_{\imath}=-i\bigl(p_{\imath}-qA_{\imath}\bigr)e_t\in\mathbb{B}_\Phi,
$$

an element of the anti-Hermitian sector with a purely imaginary temporal slot and no vector slot. It is a central temporal four-vector element: it commutes with the algebra and carries the mechanical momentum in the temporal slot. Its quaternionic norm is

$$
N\bigl(-i\tilde\pi_{\imath}\bigr)=-\bigl(p_{\imath}-qA_{\imath}\bigr)^{2}.
$$

**The reading.** Multiplication by $i$ returns the central Hermitian element

$$
i\bigl(-i\tilde\pi_{\imath}\bigr)=\tilde\pi_{\imath}=\bigl(p_{\imath}-qA_{\imath}\bigr)e_t,
\qquad
\tilde\pi_{\imath}^{*}=\tilde\pi_{\imath},
\qquad
\tilde\pi_{\imath}\in\mathbb{B}_{C}\subset\mathbb{B}_\Psi.
$$

The reading is central, Hermitian, and a pure multiple of the identity in the matrix image: $\mathsf M_2(\tilde\pi_{\imath})=(p_{\imath}-qA_{\imath})I_2$. The operator acts on the envelope; it does not touch the state module.

**The gauge shift.** Under a local phase with gauge function $\Gamma$, the potential shifts as $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ and the canonical momentum is replaced by the mechanical momentum, so

$$
\tilde\pi_{\imath,2}=\tilde\pi_{\imath}+q\,\frac{\partial\Gamma}{\partial r_{\imath}},
$$

up to the sign of the charge convention. The combination $\tilde\pi_{\imath}$ is the invariant object of the coupled kinetic term; the canonical $p_{\imath}$ and the potential $A_{\imath}$ are not separately invariant. In the material sector the shift is a real multiple of $-i e_t$, so it stays in the centre and leaves the central structure untouched.

## The Material Side: Curvature of the Coupled Momentum

**The commutator is the field strength.** The two transverse components do not commute:

$$
\bigl[\tilde\pi_x,\tilde\pi_y\bigr]=i\,\frac{1}{2\pi}\,qB_z\,e_t,
$$

where the factor $1/(2\pi)$ is the corpus's action convention and $B_z=(\vec\nabla_\Phi\times\vec A)_z$. On the material elements the bracket is

$$
\bigl[-i\tilde\pi_x,-i\tilde\pi_y\bigr]
=(-i)^{2}\bigl[\tilde\pi_x,\tilde\pi_y\bigr]
=\frac{qB_z}{2\pi}\,\bigl(-i e_t\bigr).
$$

The right-hand side is a real multiple of the material central element $-ie_t$. **The field strength is therefore central in the material sector too**: it is not a vector slot but the curvature of the central connection, the commutator of two covariant derivatives, and it is proportional to the central imaginary scalar. This is the same statement as $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ in *The Minimal Coupling in Biquaternionic Form*, read on the mechanical momenta: the commutator $[D_{\imath},D_{\jmath}]=i\kappa F_{\imath\jmath}$ is the curvature, and the field strength multiplies the identity.

**The gauge fixing leaves the curvature invariant.** In the Landau fixing condition $\vec A=(0,B r_x,0)$ the field is uniform and $B_z=B$. Under a gauge shift the mechanical momenta shift by a real gradient, the commutator is unchanged, and the spectrum is the same in every fixing condition. The material side thus supplies the minimal coupling, the gauge shift and the field strength as curvature; it does not supply the ladder.

**The canonical and the mechanical bracket.** The canonical momenta commute, $[p_{\imath},p_{\jmath}]=0$, and the canonical angular momentum is conserved; the mechanical momenta do not commute, and the mechanical angular momentum's bracket does not close. The non-closure is the curvature, and the curvature is the datum the material sector contributes.

## The Informational Side: Central Hamiltonian and Landau Spectrum

**The Hamiltonian is central.** The non-relativistic Hamiltonian of a charge in a vector potential is

$$
\tilde H_\Psi=\left[\frac{1}{2m}\left(\vec p-q\vec A\right)^{2}+q\xi_{\mathrm{scp}}\right]e_t
=\frac{1}{2m}\sum_{\imath\in\{x,y,z\}}\tilde\pi_{\imath}^{2}
\in\mathbb{B}_C\subset\mathbb{B}_\Psi,
$$

with $\xi_{\mathrm{scp}}$ the scalar potential. Every factor is a central Hermitian operator, so the Hamiltonian commutes with the state module and the module is a spectator. The magnetic field reshapes the envelope and the operator algebra; it does not act on the spin.

**The transverse algebra is an oscillator.** For $\vec B=B\vec u_z$ and $q>0$, define

$$
a=\sqrt{\frac{1}{2\,\frac{1}{2\pi}\,m\,\omega_c}}\left(\tilde\pi_x+i\tilde\pi_y\right),
\qquad
a^{\dagger}=\sqrt{\frac{1}{2\,\frac{1}{2\pi}\,m\,\omega_c}}\left(\tilde\pi_x-i\tilde\pi_y\right),
\qquad
\omega_c=\frac{qB}{m}.
$$

The central commutator gives

$$
[a,a^{\dagger}]
=\frac{-2i\,[\tilde\pi_x,\tilde\pi_y]}{2\,\frac{1}{2\pi}\,m\,\omega_c}
=\frac{qB}{m\omega_c}\,e_t
=e_t,
$$

and the transverse Hamiltonian is

$$
\tilde H_\perp=\frac{1}{2m}\left(\tilde\pi_x^{2}+\tilde\pi_y^{2}\right)
=f_{\mathrm{frq}}\left(a^{\dagger}a+\tfrac12\right)e_t,
\qquad
f_{\mathrm{frq}}=\frac{\omega_c}{2\pi}.
$$

The ladder argument is the standard one: $\tilde H_\perp$ raises by $f_{\mathrm{frq}}$ under $a^{\dagger}$, $a^{\dagger}a\ge0$, and the ground state is annihilated by $a$. The state module does not enter: the spectrum is a spectrum of central operators.

**The Landau spectrum.** Including the free motion along the field,

$$
E_{n,\jmath_z}=f_{\mathrm{frq}}\left(n+\tfrac12\right)+\frac{\nu_z^{2}}{2m},
\qquad
n=0,1,2,\dots,
$$

with $\nu_z$ the conserved wave number along $\vec u_z$ (the Landau article writes the free term as $4\pi^{2}\nu_z^{2}/(8\pi^{2}m)=\nu_z^{2}/(2m)$). The transverse energy is quantised at half-integer multiples of the cyclotron quantum with zero-point floor $\frac12f_{\mathrm{frq}}$; the field direction is free. The spectrum is independent of the transverse conserved momentum, which is the degeneracy.

**The flux count.** In a rectangular sample of area $A=L_xL_y$ with periodic boundary conditions in $y$, the Landau fixing condition centres the oscillator at $x_0=\ell_B^{2}k\,\mathrm{sgn}(q)$ with

$$
\ell_B^{2}=\frac{1}{2\pi\lvert q\rvert B},
\qquad
k=\frac{2\pi j}{L_y}.
$$

The number of allowed centres inside the sample is the integer bracketing

$$
N_{\mathrm{scl},\xi}=\frac{A\,B}{\Xi_0},
\qquad
\Xi_0=\frac{1}{\lvert q\rvert},
$$

the number of magnetic flux quanta through the sample. The degeneracy per unit area is $\lvert q\rvert B=B/\Xi_0$. The lowest Landau level is the tower of angular momenta; the two fixing conditions give the same spectrum and the same count.

**The symmetric fixing condition.** In $\vec A=\frac12\vec B\times\vec r$ the guiding-centre coordinates $\vec R$ are a second canonical pair with central commutator $[R_x,R_y]=-i\,\mathrm{sgn}(q)\,\ell_B^{2}e_t$, a central area. The cyclotron ladder raises the energy; the guiding-centre ladder moves the degenerate orbit without changing the energy. Both are central oscillator algebras; both commute with the module.

## A Numerical Instance

Take $q=1$, $B=1$, $m=1$ in the Original Planck Units, and a uniform field along $z$. Then

$$
\omega_c=\frac{qB}{m}=1,
\qquad
f_{\mathrm{frq}}=\frac{1}{2\pi}\approx0.159155,
\qquad
\ell_B^{2}=\frac{1}{2\pi}\approx0.159155,
\qquad
\Xi_0=1,
\qquad
\frac{B}{\Xi_0}=1\ \text{state per unit area}.
$$

The transverse spectrum is $E_{n,0}=f_{\mathrm{frq}}(n+\frac12)$: the ground energy is $f_{\mathrm{frq}}/2\approx0.0795775$, the first excited level is $3f_{\mathrm{frq}}/2\approx0.238732$, and the spacing is $f_{\mathrm{frq}}$. The commutator is $[\tilde\pi_x,\tilde\pi_y]=i\,\frac{1}{2\pi}e_t$, central and pure imaginary; on the material counterparts the commutator is $\frac{1}{2\pi}(-ie_t)$. In an area $A=2\pi\ell_B^{2}=1$ the flux count is $AB/\Xi_0=1$, so one state per Landau level; in a sample of area $A=10$ the count is $10$.

The gauge check in the same units: shifting the potential by $\vec A\mapsto\vec A-\vec\nabla_\Phi\Gamma$ with $\Gamma=0.3r_x$ shifts $\tilde\pi_y$ by the corresponding real gradient, leaves $[\tilde\pi_x,\tilde\pi_y]$ unchanged, and leaves the spectrum and the flux count unchanged.

## Checks

1. **Central Hermitian reading.** $\tilde\pi_{\imath}^{*}=\tilde\pi_{\imath}$, $\tilde\pi_{\imath}\in\mathbb{B}_C$, and $\mathsf M_2(\tilde\pi_{\imath})=(p_{\imath}-qA_{\imath})I_2$.
2. **Material counterpart.** $-i\tilde\pi_{\imath}\in\mathbb{B}_\Phi$; $i(-i\tilde\pi_{\imath})=\tilde\pi_{\imath}$; $N(-i\tilde\pi_{\imath})=-(p_{\imath}-qA_{\imath})^{2}$.
3. **Commutator.** $[\tilde\pi_x,\tilde\pi_y]=i\,\frac{1}{2\pi}qB\,e_t$ is central and pure imaginary; on the material counterparts it is $\frac{qB}{2\pi}(-ie_t)$.
4. **Oscillator.** $[a,a^{\dagger}]=\mathrm{sgn}(q)e_t$; for $q>0$ it is $e_t$, and $\tilde H_\perp=f_{\mathrm{frq}}(a^{\dagger}a+\frac12)e_t$.
5. **Spectrum.** $E_{n,\jmath_z}=f_{\mathrm{frq}}(n+\frac12)+\nu_z^{2}/(2m)$, independent of the transverse momentum; the spacing is $f_{\mathrm{frq}}$.
6. **Flux count.** $N_{\mathrm{scl},\xi}=AB/\Xi_0$ with $\Xi_0=1/\lvert q\rvert$; the degeneracy per area is $\lvert q\rvert B$; the count is unchanged by the gauge fixing.
7. **Gauge fixing.** The local shift changes $\tilde\pi_{\imath}$ by a real gradient, leaves the commutator and the field strength invariant, and leaves the spectrum unchanged.
8. **Module spectator.** The Hamiltonian and the ladder are central; the state module is unchanged, which is the spin-zero statement.

## What the Case Does Not Say

The mechanical momentum is not a state and its central reading is not a density matrix. The Hamiltonian is a central Hermitian element; its eigenvalues are energies and its ladder is an operator statement in the centre. The case does not add a Zeeman term, a spin coupling, or a spin-statistics argument: the spin-zero particle has no internal degree of freedom, and the degeneracy is the flux count of the central momentum algebra.

The commutator has the sign of the convention for $q$ and for $\vec B=\vec\nabla_\Phi\times\vec A$; the case uses the Landau article's signed $q$ and states the convention. The factor $1/(2\pi)$ belongs to the corpus's action convention and is kept visible where it appears.

The case does not derive the quantum Hall effect. It records the integer filling factor $\digamma_{\mathrm{fil}}=N_e/N_{\mathrm{scl},\xi}$ as the ratio of the electron count to the flux count; the fractional values require interactions outside the case.

## Summary

The material element $-i\tilde\pi_{\imath}$ is the central anti-Hermitian temporal part of the minimally coupled four-momentum; its commutator is $\frac{qB}{2\pi}(-ie_t)$, the field strength as a central curvature. Its reading $\tilde\pi_{\imath}=(p_{\imath}-qA_{\imath})e_t$ is the central Hermitian mechanical momentum. The Hamiltonian $\frac{1}{2m}\sum_{\imath}\tilde\pi_{\imath}^{2}$ is central; the transverse pair has the commutator $[\tilde\pi_x,\tilde\pi_y]=i\,\frac{1}{2\pi}qB\,e_t$, the oscillator ladder has $[a,a^{\dagger}]=e_t$, and the spectrum is $E_{n,\jmath_z}=f_{\mathrm{frq}}(n+\frac12)+\nu_z^{2}/(2m)$, with $f_{\mathrm{frq}}=\omega_c/(2\pi)$ and $\omega_c=qB/m$. The degeneracy is the flux count $N_{\mathrm{scl},\xi}=AB/\Xi_0$ with $\Xi_0=1/\lvert q\rvert$ and magnetic length $\ell_B^{2}=1/(2\pi\lvert q\rvert B)$. The material sector carries the minimal coupling, the gauge shift and the curvature; the informational sector carries the Hamiltonian, the ladder, the spectrum and the degeneracy; the state module is a spectator.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\pi_{\imath}=(p_{\imath}-qA_{\imath})e_t$ | central Hermitian mechanical momentum |
| $-i\tilde\pi_{\imath}$ | material counterpart, in $\mathbb{B}_\Phi$ |
| $q$ | signed charge; $\vec B=\vec\nabla_\Phi\times\vec A$ |
| $\omega_c=qB/m$ | cyclotron frequency |
| $f_{\mathrm{frq}}=\omega_c/(2\pi)$ | cyclotron quantum / level spacing |
| $a,a^{\dagger}$ | central oscillator ladder, $[a,a^{\dagger}]=\mathrm{sgn}(q)e_t$ |
| $\tilde H_\perp=f_{\mathrm{frq}}(a^{\dagger}a+\frac12)e_t$ | transverse Hamiltonian |
| $E_{n,\jmath_z}=f_{\mathrm{frq}}(n+\frac12)+\nu_z^{2}/(2m)$ | Landau spectrum |
| $\ell_B^{2}=1/(2\pi\lvert q\rvert B)$ | magnetic length squared |
| $\Xi_0=1/\lvert q\rvert$ | magnetic flux quantum |
| $N_{\mathrm{scl},\xi}=AB/\Xi_0$ | degeneracy per Landau level |
| $[R_x,R_y]=-i\,\mathrm{sgn}(q)\ell_B^{2}e_t$ | guiding-centre commutator |
| $\mathsf M_2$ | matrix image, $\mathsf M_2(e_t)=I_2$, $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$ |

## Further Reading

In *Biquaternion Universe Informational-Material Relations*. [The Switch Between the Material Elements and Their Informational Reading](the-switch-between-the-material-elements-and-their-informational-reading.html) fixes the reading and its inverse; [Correspondences between the Common Elements of the Material and the Informational Sectors](correspondences-between-the-common-elements-of-the-material-and-the-informational-sectors.html) places the mechanical momentum and its reading in the two lists; the other worked cases place the states, the spin observable and the four-momentum in the same framework.

In *Biquaternion Universe Informational Quantum Physics*. *Landau Levels in Biquaternionic Form* derives the central commutator, the oscillator ladder, the Landau spectrum and the flux degeneracy; *The Kinetic Momentum: A Bracket That Does Not Close* treats the mechanical angular momentum; *The Minimal Coupling in Biquaternionic Form* derives the connection and the curvature; *The Klein–Gordon Equation in Biquaternionic Polar Variables* is the scalar companion whose coupled pair records the same central field strength.
