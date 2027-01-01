# __The Pauli Fluid: Continuity, the Guidance Equation and the Spin Current in the Non-Relativistic Quantum Band (simplified)__

----> <a href="../articles_physics/the-pauli-fluid-continuity-the-guidance-equation-and-the-spin-current-in-the-non-relativistic-quantum-band.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Pauli equation supplies a complete fluid reading — positive density $\rho=\chi^{\dagger}\chi$, velocity $\vec v=\frac{1}{2\pi m}\nabla S-\frac{q}{m}\vec A$, and spin density $\vec s=\frac{1}{4\pi}\chi^{\dagger}\vec\sigma\chi$ — in which the continuity equation $\partial_t\rho+\nabla\cdot(\rho\vec v)=0$ is exact and spin-independent, the guidance equation carries three forces and no pressure, and the spin precesses at the Larmor frequency $\omega_L=\frac{\lvert gq\rvert B}{2m}$: the Pauli fluid is the Schrödinger fluid with one more bilinear and one more force.

**Symbols:** $\chi=(\chi_\uparrow,\chi_\downarrow)$ the two-component spinor; $\rho$ the density; $S$ the phase; $\vec v$ the velocity; $\vec s$ the spin density; $\vec\sigma$ the Pauli matrices; $m$ the mass, $q$ the charge; $\vec A$ the vector potential, $\vec B$ the magnetic field, $\vec E$ the electric field; $\omicron_{\mathrm{pot}}$ the electric scalar potential (the literature's $\varphi$); $g$ the g-factor; $\digamma_{\mathrm{qnt}}$ the quantum potential; $\vec\mu=(gq/2m)\vec s$ the magnetic moment; $\mathrm D/\mathrm Dt=\partial_t+\vec v\cdot\nabla$ the material derivative.

## The Load-Bearing Ideas

### 1. One spinor, three bilinears, and the polar decomposition

The spinor's four real components are the density, the phase and the two angles of the spin direction: write $\chi=\sqrt{\rho}\,e^{2\pi iS}\xi$ with $\xi^{\dagger}\xi=1$ a unit two-spinor modulo its own phase. The density $\rho=\chi^{\dagger}\chi$ is positive and vanishes only where both components vanish; the velocity is the phase gradient over the mass shifted by the vector potential, the same object as the Schrödinger fluid's with minimal coupling; the spin density is $\vec s=\frac{1}{4\pi}\chi^{\dagger}\vec\sigma\chi$, whose magnitude is fixed at $\frac{1}{4\pi}\rho$, so the polarisation is a direction only. The spin is neither the velocity nor independent of the density: $\lvert\vec s\rvert\le\frac{1}{4\pi}\rho$.

### 2. The Pauli equation and the exact continuity

The equation, with the field and $g$ kept, is $i\frac{1}{2\pi}\partial_t\chi=[\frac{1}{2m}(-i\frac{1}{2\pi}\nabla-q\vec A)^{2}-\frac{gq}{2m}\frac{1}{4\pi}\vec\sigma\cdot\vec B+q\omicron_{\mathrm{pot}}]\chi$; multiplying by $\chi^{\dagger}$ and taking the imaginary part gives $\partial_t\rho+\nabla\cdot(\rho\vec v)=0$ with $\vec v=\frac{1}{2\pi m}\nabla S-\frac{q}{m}\vec A$. The continuity equation is exact, and the spin does not enter it: the spin's bracket is Hermitian and traceless while the density's bracket is the identity, so a variation of the phase cannot see the spin. Unlike the relativistic scalar rung there is one sheet and one sign: the Pauli density is positive and the flow single-valued, and the branch sign of the relativistic word is absent.

### 3. The guidance equation: three forces, no pressure

Taking the real part, or the gradient of the phase equation, gives $m\frac{\mathrm D\vec v}{\mathrm Dt}=q(\vec E+\vec v\times\vec B)-\nabla \digamma_{\mathrm{qnt}}+\nabla(\vec\mu\cdot\vec B)$ with $\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\nabla^{2}\sqrt{\rho}}{\sqrt{\rho}}$ and $\vec\mu=\frac{gq}{2m}\vec s$: three forces and no pressure — Lorentz, quantum potential, Stern–Gerlach. The spin force is the gradient of the magnetic coupling, not a pressure and not null: it points along $\nabla(\vec s\cdot\vec B)$ and splits a beam in an inhomogeneous field. The quantum potential is a stress, not an equation of state: its divergence is minus density times $\nabla \digamma_{\mathrm{qnt}}$, with $\sigma_{\mathrm{qnt},ij}=\frac{1}{16\pi^{2}m}\rho\,\partial_i\partial_j\ln\rho$, the Schrödinger fluid's stress; the spin adds a momentum flux whose divergence is the Stern–Gerlach force, again the gradient of the coupling, not a null pressure. Neither stress is a function of the density alone.

### 4. Spin transport is precession

The spin density obeys a continuity equation with a precession torque; for a uniform spin density the transport term vanishes and $\partial_t s_i=\frac{gq}{2m}(\vec s\times\vec B)_i$, so $\frac{d\vec s}{dt}=\frac{gq}{2m}\vec s\times\vec B$ and $\omega_L=\frac{\lvert gq\rvert B}{2m}$ — the band's Larmor result, with $g=2$ for the electron and the sense fixed by the sign of $\gamma=gq/2m$. For a non-uniform spin density the spin current $\rho v_is_j$ carries the polarisation with the flow, and its divergence adds the transport term. The band writes the spin as an idempotent's expectation; the fluid writes the same object as a density times a unit direction, and the two agree wherever the spinor is a pure spin state.

### 5. Four configurations, two of them exact

| Configuration | Density and flow | Spin |
| --- | --- | --- |
| homogeneous spinor | $\rho$, $\xi$ constant, $\vec A=0$, velocity zero | precesses at $\omega_L$ |
| plane wave | uniform $\rho$, $\vec v=\frac{1}{2\pi m}\vec k-\frac{q}{m}\vec A$ | precesses |
| Stern–Gerlach beam | $\vec B=B(z)\vec e_z$, the two components follow different guidance equations | beam splits |
| harmonic oscillator | Schrödinger fluid's $\rho$ and $S$, constant spinor | passenger |

The first two are exact: the homogeneous case is the fluid at rest with a rotating polarisation, the plane wave a polarised beam. No generic solution is known: the three forces couple density, phase and spin, and the system is not integrable in closed form for a general field. Not claimed: the band's action slot is empty — the fluid is read from the equation, not varied — and whether a canonical spin current exists, and which known ambiguity the Pauli equation prefers, is not settled.

## Five-Sentence Summary

1. One spinor gives a positive density, a Schrödinger-like velocity and a spin density of fixed magnitude $\frac{1}{4\pi}\rho$.
2. The Pauli equation yields an exact continuity equation in which the spin does not appear.
3. The guidance equation has three forces and no pressure, the spin force being the gradient of $\vec\mu\cdot\vec B$.
4. The spin precesses at $\omega_L=\frac{\lvert gq\rvert B}{2m}$ with $g=2$, the band's Larmor result.
5. Four configurations cover the exact cases and the Stern–Gerlach split, but no generic solution is known.

## One-Sentence Version

The Pauli fluid is the Schrödinger fluid plus a spin density, which adds one gradient force and one precession and changes neither the density nor the flow.

## What This Simplification Omits

- The introduction's positioning and notation remarks; the relativistic comparison; the open questions beyond the spin-current ambiguity; the notation table and further reading; the six checks, folded into the text above.

Kept: the claim; the symbol list; the polar decomposition with the magnitude bound; the exact continuity and its reason; the guidance equation with both stresses; Larmor precession with $g=2$; and the four solution classes.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the fluid's spin transport, and the projection read is the spin weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
