# __The Complete Action of Electrodynamics: The Integral of the Density (simplified)__

**Charge and action convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$ and the Coulomb field is $q\vec u_r/r^{2}$. Electromagnetism is unrationalized, so the Maxwell density is $-F^{2}/(16\pi)$ and the Coulomb energy density is $|\vec E|^{2}/(8\pi)$.


----> <a href="../articles_physics/the-complete-action-of-electrodynamics-the-integral-of-the-density.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The action is the four-volume integral of the density, $S=\int\mathrm d^{4}r_{\Phi}\,\mathcal L_{\mathrm{em}}$, with $\theta=2\pi S$ dimensionless and $[S]=ML^{3}T^{-2}=1$; the integral is linear and changes no count, the dimension is fixed twice over, and only the integral supports the corpus's operations.

## The Load-Bearing Ideas

### 1. The expression and linearity

Four pieces: $\mathcal L_{\mathrm{em}}$, a real scalar density, an energy per volume; $\mathrm d^{4}r_{\Phi}$, four lengths; the conversion of a temporal length into a time, which is one; $\Omega$, the region with boundary $\partial\Omega$. The older writing is the same number, since $\mathrm d^{4}x=\mathrm dt'\,\mathrm d^{3}r=\mathrm d^{4}r_{\Phi}$, so only the conversion's position differs. Linearity,
$$
S=\int_\Omega\mathrm d^{4}r_{\Phi}\sum_k\mathcal L^{(k)}=\sum_kS^{(k)},
$$
changes no coefficient, adds no row, removes none. The density is local, the integral is not: two configurations agreeing at a point and differing elsewhere have the same density there and different actions; a density of any order enters the same integral. That asymmetry is the whole content of the slot: the density is a function of the fields at a point and can be written down without choosing a region, while the action needs a region, a boundary and a measure before it is a number. The corpus integrates over four lengths rather than over a time and three lengths because the material time $r_t'=t'$ is a coefficient of the element; the element then carries four factors of one kind, and the dimension check becomes a count of those factors. A density carrying second derivatives is no exception: it differs only in the variation, where two integrations by parts replace one.

### 2. The dimension

The measure is one length per coordinate, the temporal coordinate is a length already, and the density is an energy per volume:
$$
[\mathrm d^{4}r_{\Phi}]=L^{4},\quad[\mathcal L_{\mathrm{em}}]=ML^{-1}T^{-2},
$$
$$
[S]=ML^{-1}T^{-2}\cdot L^{4}=ML^{3}T^{-2}.
$$
$L^{-1}$ against $L^{3}$ leaves $L^{2}$, $T^{-2}$ stays, and the mass is untouched; the grading is one factor of $L/T$, the speed, away from an action, and that factor is one. The older writing printed it as a conversion of dimension $TL^{-1}$ and reached $ML^{2}T^{-1}$ directly; the two gradings are the same number, and each is 1. The four appears twice — four coordinates, three inverse lengths divided out — and no row is multiplied by four. The object is $S$, dimension $ML^{3}T^{-2}$; divided by $2\pi$ it gives the pure number $\theta=2\pi S$. The exponents can be read as a table — density $ML^{-1}T^{-2}$, measure $L^{4}$, action $ML^{3}T^{-2}$ — and the last row is the product of the first two, which is the only arithmetic the slot performs.

### 3. The value on two configurations

For a plane wave, $\vec E\perp\vec B$ and $|\vec E|=|\vec B|$, so
$$
F^{2}=2\bigl(|\vec B|^{2}-|\vec E|^{2}\bigr)=0\quad\Longrightarrow\quad\mathcal L_{\mathrm{em}}=-\tfrac14F^{2}=0\quad\Longrightarrow\quad S_{\text{wave}}=0
$$
over every region — not a paradox, since the energy $\int(|\vec E|^{2}+|\vec B|^{2})/2$ is nonzero and the two densities are equal pointwise. A reader who confuses the two will think the result is wrong; the density and the Hamiltonian density are different objects, and their difference is exactly the energy the wave carries. For a Coulomb field $\vec E=q\vec u_r/r^{2}$, $\vec B=0$, the density is $-\frac{1}{8\pi}|\vec E|^{2}$, and over time $T$ and a ball of radius $r_0$,
$$
S=-\frac{T}{8\pi}\int_{r<r_0}\mathrm d^{3}r\,|\vec E|^{2}=-\frac{T}{8\pi}\cdot\frac{4\pi q^{2}}{r_0}=-\frac{q^{2}T}{2r_0},
$$
with energy $+q^{2}/(2r_0)$, divergent as $r_0\to0$. The divergence is the classical self-energy, recorded as a number and not as a defect, the quantum treatment of it belonging to the regulator slot. Two configurations are enough because they are the two whose integrals close and whose answers differ in sign, so the functional is neither identically zero nor identically positive. The negative sign is the one a static field must have: it sits at the bottom of the potential, so its action is minus the energy times the time.

### 4. The boundary and the operations

The variation is bulk plus surface,
$$
\delta S=\int_\Omega\mathrm d^{4}r\,(\text{field equations})\,\delta\phi+\oint_{\partial\Omega}\mathrm d\Sigma_{\imath}\,(\text{boundary current})\,\delta\phi,
$$
and the boundary condition that the variation vanish removes the surface term — the definition of the variational problem. The condition is not an extra physical assumption: a functional whose boundary data float has no stationary points to speak of. The $\theta$ term is a surface term at every order, $F\tilde F=\partial_{\imath} K_{\imath}$, so it enters no equation of motion. The surface term is also the energy flow through the boundary, and the condition that it vanish is the statement that the region is isolated; when the region is not isolated the term is kept, and it is what a heat bath or a radiating system adds to the account. Stationarity gives $\partial_{\imath} F_{\imath\jmath}=J_{\jmath}$ and $(i\mathbf{g}_{\imath} D_{\imath}-m)\psi=0$. The quantum weight is $\exp(2\pi iS)$; the effective action is the Legendre transform; the Euclidean continuation is $S\mapsto iS_{E}$ with period $h/(kT)$.

### 5. The frames, and what the integral does not change

In the $\mathbb{B}$ frame the measure is $\mathrm d^{4}r$; in the $\mathbb{B}_{\Phi}$ frame it is $\mathrm d^{4}r_{\Phi}=\mathrm dr'_{t}\,\mathrm d^{3}r$ with the conversion turning the material time into a length. The measure, the conversion and the interval's signs change; the value, the equations of motion and the predictions do not, because a frame is a coordinate, not a theory. The integral changes no term, vertex, block, parameter, row dimension, equation order or field content — only the status of each count. With a curved frame the measure acquires $\sqrt{|g|}$ and the boundary term a normal derivative, and neither factor changes the four statements. The additivity is the same statement twice: the integral is linear, so a sum of configurations gives a sum of actions, and on a periodic box each mode contributes the action of a harmonic oscillator with $\frac{1}{2\pi}$ in front. That constant is not new; it is the phase's $2\pi$ read backwards, and the quantum enters the weight $\exp(2\pi iS)$ and nowhere in $S$ itself. The overall sign is fixed by the positivity of the energy: with $\mathcal L_{\mathrm{em}}=-\tfrac14F^{2}$ the energy is $+\tfrac12(|\vec E|^{2}+|\vec B|^{2})$.

## What the Article Does Not Claim

- It does not vary the action, fix a gauge, or choose the density: those are the field-equation, gauge and fields slots.
- It does not add gravity: the measure is $\mathrm d^{4}r_{\Phi}$, not $\sqrt{|g|}\,\mathrm d^{4}r_{\Phi}$.
- It does not quantise: the path integral is named only for the dimension.
- It does not make the action the energy: a plane wave has zero action and nonzero energy.

## Five-Sentence Summary

1. The action is $\int_\Omega\mathrm d^{4}r_{\Phi}\,\mathcal L_{\mathrm{em}}$, with the density an energy per volume, the measure four lengths, the conversion and $\Omega$ the region.
2. The dimension is $ML^{-1}T^{-2}\cdot L^{4}=ML^{3}T^{-2}=1$, so $\theta=2\pi S$ is a pure number.
3. The integral is $S$, an action times a speed of one; no division remains.
4. On a plane wave $F^{2}=0$ and $S=0$ everywhere; on a Coulomb field $S=-q^{2}T/(2r_0)$ and the energy is $+q^{2}/(2r_0)$.
5. The boundary carries the total derivatives, and variation, exponentiation, the Legendre transform and continuation act on the integral, never the density.

## One-Sentence Version

Integrating the electrodynamic density over four material lengths gives an action of dimension $ML^{3}T^{-2}=1$ whose boundary carries the total derivatives and whose functional alone supports variation, exponentiation, the Legendre transform and continuation.

## What This Simplification Omits

- The fuller conventions, the piece-by-piece table, the older writing's conversion factor, the two-frames prose, the boundary's physical reading, the sign-vacuum discussion, the fourteen checks, the notation summary, the summary, and the further reading.

Kept: the expression with its four pieces and linearity; the dimension count with the four-volume reading and the twice-appearing four; the plane-wave and Coulomb evaluations with their signs; the boundary term and the $\theta$ total derivative; the variation, path-integral weight, Legendre transform and Euclidean continuation; frame invariance; and the sign convention.
