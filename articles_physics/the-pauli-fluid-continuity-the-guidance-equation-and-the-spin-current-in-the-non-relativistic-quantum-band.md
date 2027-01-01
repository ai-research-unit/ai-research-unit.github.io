# __The Pauli Fluid: Continuity, the Guidance Equation and the Spin Current in the Non-Relativistic Quantum Band__

----> <a href="../articles_physics_simplified/the-pauli-fluid-continuity-the-guidance-equation-and-the-spin-current-in-the-non-relativistic-quantum-band_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** [The band's fluid slot](../physics.html) has a two-component spinor and no action. Can a fluid be read from the Pauli equation itself, and what does the spin add to the Schrödinger fluid one rung below?

**The answer.**

$$
\boxed{\;\rho=\chi^{\dagger}\chi,\qquad \vec v=\frac{1}{2\pi m}\nabla S-\frac{q}{m}\vec A,\qquad \vec s=\frac{1}{4\pi}\chi^{\dagger}\vec\sigma\chi;\qquad \partial_{t}\rho+\nabla\cdot(\rho\vec v)=0,\qquad \text{three forces and one precession.}\;}
$$

Two statements, and the second is the boundary. The Pauli equation supplies a complete fluid reading: a positive density, a velocity that is the phase gradient minus the vector potential, and a spin density that is the spinor's polarisation. Continuity is exact and spin-independent; the guidance equation carries the Lorentz force, the quantum potential and the Stern–Gerlach force; the spin precesses at the Larmor frequency. The band's action slot is empty, so the fluid is read from the equation and not varied from an action, and the pressure is a stress rather than a thermodynamic function.

**The article's thesis.** The Pauli fluid is the Schrödinger fluid with one more bilinear and one more force. The density and the flow are the Schrödinger fluid's; the spin density is new, and its two effects are the Stern–Gerlach force on the flow and the Larmor precession of the spin. Nothing else is added, and the absence of an action is the only gap.

**The scope.** Non-relativistic spin-$\tfrac12$, Galilean kinematics, the constant of action present, an external electromagnetic field, no pair creation. **The band's action slot is empty**; the equation is the band's content and the fluid is its reading.

**Position.** The band's fluid slot, between [the band's content](spin-1-2-quantum-physics-in-biquaternionic-form.html) and [the band's thermal slot](the-non-relativistic-spin-half-thermodynamics-the-pauli-gas-the-band-does-not-write-and-the-limit-that-would-produce-it.html). It is the Galilean companion of [the Schrödinger fluid](schrodinger-fluid-equations-from-the-polar-action.html).

The received letters, recorded once. The literature writes the electric scalar potential φ; this article writes $\omicron_{\mathrm{pot}}$.

## The Spinor and Its Three Bilinears

**One spinor, three objects.**

$$
\chi=\begin{pmatrix}\chi_{\uparrow}\\\chi_{\downarrow}\end{pmatrix},\qquad
\rho=\chi^{\dagger}\chi,\qquad
\vec s=\frac{1}{4\pi}\chi^{\dagger}\vec\sigma\chi,\qquad
\vec v=\frac{1}{4\pi m i}\frac{\chi^{\dagger}\nabla\chi-(\nabla\chi^{\dagger})\chi}{\rho}-\frac{q}{m}\vec A .
$$

The density is positive and vanishes only where both components vanish. The velocity is the phase gradient over the mass, shifted by the vector potential; it is the same object as the Schrödinger fluid's, with the minimal coupling included. The spin density is the polarisation vector: its magnitude is $\frac{1}{4\pi}\rho$ identically for a pure spinor, because a two-component spinor's Bloch vector has unit length. A mixed state would have a shorter Bloch vector, and the band's fluid is pure.

The spin is not the velocity and it is not independent of the density. The spinor's four real components are the density, the phase and the two angles of the spin direction; **the magnitude is fixed at $\frac{1}{4\pi}\rho$**, so the polarisation is a direction and not a fourth density. The fluid's element therefore carries a density, a flow and a polarisation, and the polarisation is the new object relative to the Schrödinger rung.

The word is the polar decomposition. Write

$$
\chi=\sqrt{\rho}\,e^{2\pi iS}\,\xi,\qquad
\xi^{\dagger}\xi=1,
$$

with $\xi$ a unit two-spinor modulo its own phase. The phase $S$ gives the velocity; the class of $\xi$ gives the spin direction, two angles. The density, the phase and the two angles of $\xi$ are four real data, which is the spinor's four real components. The word is exact wherever $\rho>0$.

## The Pauli Equation and Continuity

The equation, with the electromagnetic field and $g$ kept.

$$
i\frac{1}{2\pi}\frac{\partial\chi}{\partial t}
=\left[\frac{1}{2m}\Bigl(-i\frac{1}{2\pi}\nabla-q\vec A\Bigr)^{2}
-\frac{gq}{2m}\frac{1}{4\pi}\vec\sigma\cdot\vec B+q\,\omicron_{\mathrm{pot}}\right]\chi .
$$

Multiply by $\chi^{\dagger}$ and take the imaginary part.

$$
\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\vec v)=0,
\qquad
\vec v=\frac{1}{2\pi m}\nabla S-\frac{q}{m}\vec A .
$$

The continuity equation is exact, and the spin does not enter it. The reason is the same one the Dirac fluid gives: the spin's bracket is Hermitian and traceless, and the density's bracket is the identity; a variation of the phase cannot see the spin. The current is $\rho\vec v$, and the velocity is the gradient of the phase minus the vector potential.

The density is the conserved density. Unlike the relativistic scalar rung, there is one sheet and one sign: the Pauli density is positive and the flow is single-valued, and the branch sign of the relativistic word is absent.

## The Guidance Equation

Take the real part, or the gradient of the phase equation. The result is the quantum Hamilton–Jacobi equation with the spin force:

$$
m\frac{\mathrm{D}\vec v}{\mathrm{D}t}
=q\bigl(\vec E+\vec v\times\vec B\bigr)
-\nabla \digamma_{\mathrm{qnt}}
+\nabla\bigl(\vec\mu\cdot\vec B\bigr),
\qquad
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\nabla^{2}\sqrt{\rho}}{\sqrt{\rho}},
$$

with $\vec\mu=(gq/2m)\vec s$ the magnetic moment and $\mathrm{D}/\mathrm{D}t=\partial_{t}+\vec v\cdot\nabla$. **Three forces and no pressure**: the Lorentz force, the gradient of the quantum potential, and the Stern–Gerlach force. The quantum potential is the Schrödinger fluid's; the spin force is the new term.

The spin force is the gradient of the magnetic coupling. It is not a pressure and it is not null: it points along the gradient of $\vec s\cdot\vec B$, and it is the term that splits a beam in an inhomogeneous field. A fluid element with spin up and one with spin down feel opposite forces, and the two components separate.

The quantum potential is a stress, not an equation of state. The stress's divergence is minus the density times the gradient of $\digamma_{\mathrm{qnt}}$, and the stress is

$$
\sigma_{\mathrm{qnt},ij}=\frac{1}{16\pi^{2}m}\rho\,\partial_{i}\partial_{j}\ln\rho,
$$

which is the Schrödinger fluid's stress. The spin adds a momentum flux whose divergence is the Stern–Gerlach force; its explicit form is the gradient of the coupling $\vec\mu\cdot\vec B$, not a null pressure. Neither stress is a function of the density alone, so the fluid has no equation of state in the thermodynamic sense.

## The Spin Transport

The spin density obeys a continuity equation with a precession torque. At the Pauli level and for a uniform spin density the transport term vanishes and the equation is the precession alone:

$$
\frac{\partial s_{i}}{\partial t}
=\frac{gq}{2m}\bigl(\vec s\times\vec B\bigr)_{i},
$$

and the spin precesses at the Larmor frequency.

$$
\frac{\mathrm{d}\vec s}{\mathrm{d}t}=\frac{gq}{2m}\,\vec s\times\vec B
\quad\Longrightarrow\quad
\omega_{L}=\frac{\lvert gq\rvert B}{2m},
$$

which is the band's Larmor result, with $g=2$ for the electron and the sense of the rotation fixed by the sign of $\gamma=gq/2m$. For a non-uniform spin density the spin current $\rho v_{i}s_{j}$ carries the polarisation with the flow; **its divergence adds the transport term**, and the conservation law is the spin's.

The spin's equation is the rotor's. The band's content writes the spin as an idempotent's expectation; the fluid writes the same object as a density times a unit direction, and the two agree wherever the spinor is a pure spin state. The precession is the rotor's conjugation, and the Larmor frequency is its angle's rate.

## Their Solutions

Four configurations, and the first two are exact.

*The homogeneous spinor.* $\rho$ and $\xi$ constant, $\vec A=0$, $\vec B$ uniform. The velocity vanishes, the continuity is trivial, and the spin precesses at $\omega_{L}$. **This is the band's Larmor solution**, and it is the fluid at rest with a rotating polarisation.

*The plane wave.* $\chi=\sqrt{\rho}\,e^{i(\vec k\cdot\vec r-\omega t)}\xi$ with $\xi$ constant. The density is uniform, the velocity is $\frac{1}{2\pi m}\vec k-\frac{q}{m}\vec A$, and the spin precesses. **This is a polarised beam**, and it is the fluid's uniform-flow solution.

*The Stern–Gerlach beam.* A spinor in a field with a linear gradient, $\vec B=B(z)\vec e_{z}$. The spin force $\nabla(\vec\mu\cdot\vec B)$ splits the up and down components; the two components follow different guidance equations, and the beam splits. The solution is the band's Stern–Gerlach article's, read as a two-fluid flow.

*The harmonic oscillator.* $\rho$ and $S$ the Schrödinger fluid's ground and excited states, with a constant spinor. **The spin is a passenger**, and the density oscillates as the Schrödinger fluid's.

No generic solution is known. The three forces couple the density, the phase and the spin, and the system is not integrable in closed form for a general field.

## Checks

1. $\rho=\chi^{\dagger}\chi$ is positive; $\vec v=\frac{1}{2\pi m}\nabla S-\frac{q}{m}\vec A$; $\lvert\vec s\rvert\le\frac{1}{4\pi}\rho$.
2. Continuity is exact and spin-independent; the spin's bracket is traceless.
3. The guidance equation has three forces: Lorentz, quantum, Stern–Gerlach.
4. The spin precesses at $\omega_{L}=gqB/2m$; $g=2$ is the band's value.
5. The quantum and spin stresses are not functions of the density alone; there is no equation of state.
6. The band's action slot is empty; the fluid is read from the equation and not varied.

## Open Questions

**The spin current's form.** The spin's conservation law is written with the transport term. Whether a canonical spin current exists, and which of the known ambiguities the Pauli equation prefers, is not settled here.

**The relativistic corrections.** The band has no spin–orbit term, because it has no action. The fluid reading of that term belongs to the Dirac rung.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the fluid's spin transport, and the projection read is the spin weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

The Pauli equation supplies a complete Galilean spin-$\tfrac12$ fluid: density, velocity, spin density, exact continuity, a guidance equation with three forces and a Larmor precession. The spin adds one bilinear and two effects; the density and the flow are the Schrödinger fluid's.

The band's missing action is the only gap. The fluid has stresses and no equation of state, and the thermal closure that would need one is the band's next slot.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\chi$ | the two-component Pauli spinor |
| $\rho=\chi^{\dagger}\chi$ | the density |
| $S$ | the phase, $\chi=\sqrt{\rho}e^{2\pi iS}\xi$ |
| $\vec v$ | $\frac{1}{2\pi m}\nabla S-\frac{q}{m}\vec A$ |
| $\vec s=\frac{1}{4\pi}\chi^{\dagger}\vec\sigma\chi$ | the spin density |
| $\vec\mu=\frac{gq}{2m}\vec s$ | the magnetic moment |
| $\digamma_{\mathrm{qnt}}$ | the quantum potential |
| $\sigma_{\mathrm{qnt}}$ | the quantum stress; the spin momentum flux is $\nabla(\vec\mu\cdot\vec B)$ |

## Further Reading

- [Spin-1/2 Quantum Physics in Biquaternionic Form](spin-1-2-quantum-physics-in-biquaternionic-form.html). The spinor and its bilinears.
- [The Schrödinger Fluid](schrodinger-fluid-equations-from-the-polar-action.html). The spin-zero Galilean fluid this one extends.
- [The Stern–Gerlach Experiment in Biquaternionic Form](the-stern-gerlach-experiment-in-biquaternionic-form.html). The spin force's solution.
- [The Non-Relativistic Spin-Half Thermodynamics](the-non-relativistic-spin-half-thermodynamics-the-pauli-gas-the-band-does-not-write-and-the-limit-that-would-produce-it.html). The thermal slot that follows this fluid.
