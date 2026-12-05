# __The Classical Scalar Fluid: Energy Density, the Scalar Pressure and the Gradient Flow (simplified)__

----> <a href="../articles_physics/the-classical-scalar-fluid-a-perfect-fluid-whose-density-is-the-energy-and-whose-flow-is-the-gradient.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A real classical scalar field is a perfect fluid wherever its gradient is timelike — $u_\imath=\partial_\imath\xi/\sqrt{(\partial\xi)^{2}}$, $\varepsilon_{\mathrm{den}}=\frac12 n^{2}+V$, $p=\frac12 n^{2}-V$, $n^{2}=(\partial\xi)^{2}$, $\omega_{\imath\jmath}=0$ — with a potential flow and no barotropic equation of state, because the pressure depends on the field's value as well as on the energy.

**Symbols:** $\xi$ the real central scalar with $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=-g\rho_{\mathrm{src}}$ and potential $V(\xi)=\frac12m^{2}\xi^{2}+\cdots$; $T_{\imath\jmath}$ the stress in the inertia $(+,-,-,-)$, so $(\partial\xi)^{2}=\dot\xi^{2}-\lvert\nabla\xi\rvert^{2}$ at $c=1$; $n^{2}=(\partial\xi)^{2}$; $u_\imath$ the unit flow; $\varepsilon_{\mathrm{den}}$ the energy density, $p$ the pressure; $\omega_{\imath\jmath}$ the vorticity; $w=p/\varepsilon_{\mathrm{den}}$; $c_s$ the sound speed; $Q$ the quantum potential; $\rho_{\mathrm{src}}$ the prescribed source.

## The Load-Bearing Ideas

### 1. The stress, the flow, and the two combinations

The stress is $T_{\imath\jmath}=\partial_\imath\xi\partial_\jmath\xi-\eta_{\imath\jmath}(\frac12(\partial\xi)^{2}-V)$; contracting with the flow's direction gives the perfect-fluid form, and the identification requires the gradient to be timelike, because only then is there a unit timelike $u$. Then $n^{2}=(\partial\xi)^{2}>0$, $u_\imath=\partial_\imath\xi/n$, $\varepsilon_{\mathrm{den}}=\frac12 n^{2}+V$ and $p=\frac12 n^{2}-V$: energy density is kinetic plus potential and pressure is kinetic minus potential. The flow is the gradient's direction, so the vorticity vanishes identically: $\omega_{\imath\jmath}=\partial_\imath(nu_\jmath)-\partial_\jmath(nu_\imath)=\partial_\imath\partial_\jmath\xi-\partial_\jmath\partial_\imath\xi=0$. The flow is potential and hypersurface-orthogonal, unconditionally wherever the chart is defined, and not as a consequence of a barotropic equation of state — it is a consequence of the velocity's being a gradient.

### 2. The field equation splits into two fluid equations

The stress's conservation is the field equation, $\partial_\imath T^{\imath\jmath}=0$ equivalent to $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=-g\rho_{\mathrm{src}}$, and the split is along and orthogonal to the flow. Along it is the energy equation $u^\imath\partial_\imath\varepsilon_{\mathrm{den}}+(\varepsilon_{\mathrm{den}}+p)\partial_\imath u^\imath=0$; orthogonal to it is the Euler equation $(\varepsilon_{\mathrm{den}}+p)u^\imath\partial_\imath u_\jmath=-(\partial_\jmath p+u_\jmath u^\imath\partial_\imath p)$, whose force is the pressure gradient projected orthogonal to the flow and nothing else. The potential enters through $p$ and $\varepsilon_{\mathrm{den}}$, so a spatially varying $\xi$ gives a pressure gradient even when the kinetic term is uniform. The continuity equation is not a conservation of number: there is no conserved current $nu^\imath$, since $\partial_\imath(nu^\imath)=\Box_\Phi\xi=4\pi^{2}\nu_m^{2}\xi-g\rho_{\mathrm{src}}$, vanishing only for the massless free field; the fluid's continuity is the energy equation, and the density it carries is the energy, not a marker count. The two equations are not independent: they are the two projections of one scalar equation, so the fluid has one degree of freedom and two equations that carry it — the overcount being the price of reading a scalar as a fluid.

### 3. The equation of state is a surface, not a line

$p=p(\varepsilon_{\mathrm{den}},\xi)=\varepsilon_{\mathrm{den}}-2V(\xi)$ and $w=p/\varepsilon_{\mathrm{den}}=1-2V/\varepsilon_{\mathrm{den}}$: for a fixed potential the pair $(\varepsilon_{\mathrm{den}},p)$ traces a curve parametrised by $n^{2}$, but for fixed $\varepsilon_{\mathrm{den}}$, $p$ still depends on $\xi$, so two elements with the same energy density and different field values have different pressures and the fluid is not barotropic. For $V\ge0$ the interval is $-1\le w\le+1$, with $w=-1$ at potential dominance, $w=+1$ at kinetic dominance and $w=0$ at $n^{2}=2V$; the endpoints are two limits of the same field, not two different fields, and the classical band's interval has no zero-point sum. The sound speed is not the ratio $p/\varepsilon_{\mathrm{den}}$: for a canonical scalar the adiabatic sound speed is $c_s^{2}=1$ in the short-wavelength limit, while the background's $p/\varepsilon_{\mathrm{den}}$ sweeps the interval and is not a propagation speed.

### 4. The non-quantum limit, and the real scalar's difference

The complex scalar's chart is a different object, and the difference is the phase: the polar fluid has a phase, a velocity that is the phase's gradient, a conserved current $\rho_{\mathrm{num}}V$, and no pressure. The real scalar has none of these: its velocity is the field's gradient, its density is the energy, its current is not conserved, and its pressure is the potential's. The non-quantum limit removes the corpus's quantum potential, which is a stress and not a pressure — its divergence is minus the density times its gradient; the pressure that remains is the potential's, and it is the one the thermodynamics reads.

### 5. Solutions

The homogeneous rolling field $\xi=\xi(t)$, $\nabla\xi=0$: then $n=\dot\xi$, $\varepsilon_{\mathrm{den}}=\frac12\dot\xi^{2}+V$, $p=\frac12\dot\xi^{2}-V$, and the field equation is $\ddot\xi+V'(\xi)=0$; the fluid is at rest in the comoving frame, its flow $u=e_t$, and its equation of state sweeps the interval — the fluid's only homogeneous solution. The static field $\xi=\xi(\vec r)$, $\dot\xi=0$: the gradient is spacelike, so there is no unit timelike $u$ and the perfect-fluid reading is not available; the stress is a pure pressure gradient and the configuration is the central scalar's Yukawa field, with the chart defined only where the gradient is timelike. The massless plane wave $\xi=\xi_0\cos(k\cdot x)$ with $k^{2}=0$: the gradient is null everywhere, so $n^{2}=0$ and the chart is not defined; the stress is a null dust, $T_{\imath\jmath}\propto k_\imath k_\jmath$, carrying no rest frame and no pressure. The massive plane wave with $k^{2}=m^{2}>0$: the gradient is timelike except on the nodes, so the chart is defined patchwise and the stress is a perfect fluid with $\varepsilon_{\mathrm{den}}$ and $p$ oscillating between nodes. No generic solution is known: the field equation is nonlinear for a non-quadratic potential, and the fluid's two projections are not integrable in closed form.

## What the Article Does Not Claim

It does not claim a barotropic equation of state, and it does not claim $p/\varepsilon_{\mathrm{den}}$ is a propagation speed. It does not claim a conserved number current: the density is the energy. It does not claim the perfect-fluid reading for a spacelike or null gradient. It does not attempt a second chart for the static field, and it does not test the Gibbs relation's integrability, which belongs to the thermal slot. It does not claim a generic solution.

## Five-Sentence Summary

1. The stress is a perfect fluid wherever the gradient is timelike, with velocity along the gradient and vanishing vorticity.
2. The field equation splits into an energy equation along the flow and an Euler equation across it, with no conserved number current.
3. The equation of state is a surface $p=\varepsilon_{\mathrm{den}}-2V(\xi)$, not barotropic, with $w$ between $-1$ and $+1$ for $V\ge0$.
4. The real scalar differs from the polar fluid by having no phase, no conserved current and a pressure that is the potential's.
5. Four configurations are read: the homogeneous rolling field, the static field with no fluid chart, the massless null dust and the patchwise massive plane wave.

## One-Sentence Version

A real scalar field is a perfect fluid with a potential gradient flow, an energy density and pressure built from the gradient and the potential, vanishing vorticity, and a non-barotropic equation of state that is a surface rather than a line.

## What This Simplification Omits

- The open questions; the notation table and further reading; the checks list, absorbed above.

Kept: the claim; the symbol list; the stress and two combinations; the vorticity identity; the split into energy and Euler equations, the non-conserved current and the overcount; the equation of state, interval and sound-speed distinction; the contrast with the polar fluid and the quantum potential's status; all four solutions and the no-generic-solution statement; every non-claim.
