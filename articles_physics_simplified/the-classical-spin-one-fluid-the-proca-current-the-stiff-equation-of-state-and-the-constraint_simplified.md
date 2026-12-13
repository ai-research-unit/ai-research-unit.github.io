# __The Classical Spin-One Fluid: The Proca Current, the Stiff Equation of State and the Constraint (simplified)__

----> <a href="../articles_physics/the-classical-spin-one-fluid-the-proca-current-the-stiff-equation-of-state-and-the-constraint.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A classical massive vector field is a fluid — $A_{\imath}=\varrho u_{\imath}$ with continuity $\partial_{\imath}(\varrho u_{\imath})=0$, an Euler equation that is the part of the field equation orthogonal to $u$, and the stiff equation of state $\epsilon=p=\frac12m^{2}\varrho^{2}$ with $c_s=1$ — and it is the quantum Proca fluid with the quantum reading removed and nothing else changed.

**Symbols:** $\tilde A_\Phi$ the real word with scale $\varrho>0$, sign $\varepsilon=\pm1$, boost $\tilde U_{\Psi,\mathrm b}$ and, on the spacelike branch, unit axis $\vec u_{\mathrm b}$; $\langle\cdot\rangle_{\natural}$ the biquaternion norm; $A_{\imath}=\varrho u_{\imath}$ with $u_{\imath}$ the unit flow; $\Gamma_{\imath}=\tilde A_\Phi^{-1}\partial_{\imath}\tilde A_\Phi-\partial_{\imath}\ln\varrho$ the boost's connection; $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the field strength; $\nu_m=m$; $\varepsilon$ the energy density, $p$ the pressure, $c_s$ the sound speed; $S$ the action.

Throughout, the boost factor $\tilde U_{\Psi,\mathrm b}$ is the rotor of the rapidity $\theta_{\mathrm{rap}}$, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$, with $\vec u_{\mathrm{rap}}$ its direction.

## The Load-Bearing Ideas

### 1. The chart: four parameters, no phase, no rotor

On the timelike branch $\tilde A_\Phi=\varepsilon i\varrho\tilde U_{\Psi,\mathrm b}$ with $\langle\tilde A_\Phi\rangle_{\natural}=-\varrho^{2}<0$; on the spacelike branch $\tilde A_\Phi=\varrho\tilde U_{\Psi,\mathrm b}\vec u_{\mathrm b}$ with $\langle\tilde A_\Phi\rangle_{\natural}=+\varrho^{2}>0$, a signed rapidity, and the axis locked to $\vec A$. The chart has a scale, a rapidity and two axis angles on each branch; it has no phase and no rotor. The derivative is $\partial_{\imath}\tilde A_\Phi=\tilde A_\Phi(\partial_{\imath}\ln\varrho+\Gamma_{\imath})$ — the first bracket a real central scalar, the second the boost's connection — so there are two brackets and not four: no phase bracket to carry a momentum, no rotor bracket to carry a spin. That absence is the field's reality, and it is what the non-quantum band inherits.

### 2. Continuity is the Lorenz condition

From $\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$, the divergence of the left side vanishes identically because $\tilde F$ is antisymmetric, so $\partial_{\imath}(\text{the field equation})_{\imath}=0$ implies $m^{2}\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} A_{\imath}=0$, i.e. $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\varrho u_{\imath})=0$. That last display is the Lorenz condition, and because the field is the current it is the continuity equation: there is no step between the field and the current, since $A_{\imath}=\varrho u_{\imath}$ is the chart's definition. The count is one and three: four field equations split into the divergence, which is continuity, and the three components orthogonal to the flow, of which two are independent because $u$ is a unit vector.

### 3. The Euler equation, with one force

The part of the field equation orthogonal to the flow is the acceleration law, $u^{\imath}\partial_{\imath} u_{\jmath}=-\frac{1}{\epsilon+p}(\partial_{\jmath} p+u_{\jmath} u^{\imath}\partial_{\imath} p)$ with $p=\epsilon=\frac12m^{2}\varrho^{2}$, the bracket being the gradient projected orthogonal to the flow. The force is the gradient of the pressure over the enthalpy, and there is no other force: no charge, no spin, no baroclinic term. The equation of state is barotropic, so the vorticity has no source: $\vec\nabla\varrho\times\vec\nabla p/\varrho^{2}=\vec\nabla\varrho\times m^{2}\vec\nabla\varrho/\varrho=0$, and a flow started from rest stays irrotational — not a separate theorem but the mass term's having no derivatives. The Euler equation is a projection and not a variation: no coordinate has it as its own equation, the frame has three and two of them are the independent acceleration components, and that is the rung's price for a velocity that is a direction.

### 4. The equation of state is stiff

The mass term is the only non-derivative term and a pure power of the modulus: from $S[\tilde A_\Phi]=\int d^{4}r[\frac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\frac12 4\pi^{2}\nu_m^{2}\langle\tilde A_\Phi\rangle_{\natural}]$ its stress is isotropic with a coefficient depending on $\varrho$ alone, so the stress is a perfect fluid's with $\epsilon=p=\frac12m^{2}\varrho^{2}$ and $c_s^{2}=dp/d\epsilon=1$. The fluid is stiff; the trace is $\epsilon-3p=-m^{2}\varrho^{2}$, so the conformal violation is the mass and nothing else, and a massless vector field would have $\epsilon=3p$ and a traceless stress. The pressure is not thermal: it is the mass term read through the stress and exists at zero temperature; the thermal article's $\epsilon$ and $p$ are this stress's, with temperature entering only through the occupation of the modes.

### 5. The constraint in place of the third polarisation

The chart's Hessian has rank three and not four; the missing direction changes the scalar potential at fixed vector potential, which is the primary constraint of a massive vector field, with the Lorenz condition its secondary partner. The count of helicities is three and the third is constrained: on the Lorenz surface the four equations reduce to three, and the longitudinal mode is a functional of the transverse ones rather than an independent degree of freedom. The non-quantum limit states the same fact differently: the free word has no phase, so the slowness parameter is unavailable, the amplitude carries the oscillation, and the limit exists only patchwise near the extrema, where it reads $\sum_{\imath}\mathrm{Sc}(\Gamma_{\imath}^{2})=4\pi^{2}\nu_m^{2}$ — a constraint on the frame, not a mass shell on a momentum. "No rays, no current and no spin" is about the limit's chart: there is no second current of a phase and no rotor, but the field itself is still the current. And the fluid equations do not need the limit: they hold for every solution of the Proca equation, because they are the chart's reading of it — the band's contribution is the interpretation.

### 6. Solutions

The constant field, $A_{\imath}=\varrho u_{\imath}$ with $\varrho$ and $u$ constant, is the only homogeneous one: uniform density, constant velocity, vanishing vorticity, $\epsilon=p=\frac12m^{2}\varrho^{2}$, at rest in its own frame. The plane wave, $A_{\imath}=A_{0,\imath}\cos(k\cdot x)$ with $k^{2}=m^{2}$, oscillates in amplitude, so $\varrho=\lvert A_0\rvert\lvert\cos(k\cdot x)\rvert$: the density vanishes on the wave's nodes and the chart is defined only between them. The vacuum $A_{\imath}=0$, $\varrho=0$ is where the chart is not defined; the cone $\langle\tilde A_\Phi\rangle_{\natural}=0$ is its boundary, and the vacuum is the boundary's limit. No static vortex is known: a massive vector field has no topology that would stabilise one, and the corpus does not claim a solution it does not have.

## What the Article Does Not Claim

It does not claim a phase or a rotor in this chart, hence no momentum bracket and no spin transport, and no second current. It does not claim the Euler equation as a variation, only as a projection. It does not claim a thermal reading of the pressure, and it does not claim a static vortex. The scope is a free real massive vector field: four components, one constraint, no charge, no spin transport; the thermal slot belongs to the companion thermodynamics article.

## Five-Sentence Summary

1. The Proca chart is a scale and a direction with four parameters and no phase or rotor, so it has two brackets and not four.
2. The divergence of the antisymmetric field equation makes the Lorenz condition the continuity equation.
3. The orthogonal part of the field equation is Euler's, with the density gradient as the only force and no vorticity source.
4. The mass term alone gives an isotropic stress with $\epsilon=p=\frac12m^{2}\varrho^{2}$ and $c_s=1$, so the fluid is stiff.
5. The Hessian's rank of three makes the third polarisation a constraint, and the limit's patchwise frame condition is the same fact in another vocabulary.

## One-Sentence Version

The classical massive vector field is a stiff, irrotational, perfect fluid whose continuity equation is the Lorenz condition, whose Euler equation is the field equation projected orthogonal to the flow, and whose third polarisation is a constraint rather than a degree of freedom.

## What This Simplification Omits

- The open questions; the notation table and further reading; the checks list, whose items are absorbed above; the fuller detail on the plane-wave velocity and on the secondary constraint.

Kept: the claim; the symbol list; both branches and the two-bracket derivative; the continuity derivation and the one-and-three count; the Euler equation and vorticity argument; the action, the stiff equation of state and the trace; the rank-three constraint and the limit's frame condition; all three solution classes and the no-vortex statement; the scope.
