# __The Classical Spin-One Fluid: The Proca Current, the Stiff Equation of State and the Constraint__

----> <a href="../articles_physics_simplified/the-classical-spin-one-fluid-the-proca-current-the-stiff-equation-of-state-and-the-constraint_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The non-quantum spin-one band](../physics.html) has a stress and no state. What are the fluid equations of a classical massive vector field, and what does the absence of a phase do to them?

**The answer.**

$$
\boxed{\;A_{\imath}=\varrho u_{\imath},\qquad \partial_{\imath}(\varrho u_{\imath})=0,\qquad \text{Euler}=\text{the part orthogonal to }u,\qquad \varepsilon_{\mathrm{den}}=p=\tfrac12m^{2}\varrho^{2},\qquad c_{s}=c.\;}
$$

Two statements, and the second is the rung's mark. The Proca chart is a density and a direction, and its fluid equations are exact: **continuity is the Lorenz condition**, which is the divergence of the field equation, and the Euler equation is the part of the field equation orthogonal to the flow, whose only force is the density gradient. The equation of state is stiff and barotropic, and the baroclinic torque vanishes identically. There is no phase and therefore no guidance equation: the field is the current, and the current's direction is the velocity.

**The article's thesis.** The classical spin-one fluid is the quantum Proca fluid with the quantum reading removed and nothing else changed. The chart has no phase at either rung, so the equations are the same; what the non-quantum band adds is the statement that the oscillation lives in the amplitude, that the slow ordering is unavailable, and that the third polarisation is a constraint rather than a mode.

**The scope.** A free real massive vector field, four components, one constraint, no charge, no spin transport. The band's thermal slot is [the classical spin-one thermodynamics](the-classical-spin-one-thermodynamics-a-stress-without-a-state.html), and this article supplies the stress it uses.

**Position.** The band's fluid slot, the non-quantum companion of [the Proca polar fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/spin-one-fluid-equations-from-the-proca-polar-action.html) and the vector member of the three non-quantum fluids.

## The Chart

Four parameters and two branches.

$$
\tilde A_\Phi=
\begin{cases}
\varepsilon_{\mathrm{wrd}}\,i\,\varrho\,\tilde U_{\Psi,\mathrm b}, & \langle\tilde A_\Phi\rangle_\natural=-\varrho^{2}<0,\\[2pt]
\varrho\,\tilde U_{\Psi,\mathrm b}\,\vec u_{\mathrm b}, & \langle\tilde A_\Phi\rangle_\natural=+\varrho^{2}>0,
\end{cases}
$$

with $\varrho>0$, $\varepsilon_{\mathrm{wrd}}=\pm1$ on the timelike branch, a signed rapidity on the spacelike one, and the axis locked to $\vec A$ there. The chart has a scale, a rapidity and two axis angles on each branch; it has no phase and no rotor, because the field is real and a real four-vector has nothing for a phase to act on.

Two brackets and not four. The derivative is

$$
\partial_{\imath}\tilde A_\Phi=\tilde A_\Phi\Bigl(\partial_{\imath}\ln\varrho+\Gamma_{\imath}\Bigr),
\qquad
\Gamma_{\imath}=\tilde A_\Phi^{-1}\partial_{\imath}\tilde A_\Phi-\partial_{\imath}\ln\varrho,
$$

the first a real central scalar and the second the boost's connection. The two brackets are the density's transport and the frame's; there is no phase bracket to carry a momentum and no rotor bracket to carry a spin. That absence is the field's reality and not a choice of chart.

## Continuity Is the Lorenz Condition

**The field equation.**

$$
\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi,
\qquad
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr).
$$

The divergence of the left side vanishes identically, because $\tilde F$ is antisymmetric.

$$
\partial_{\imath}\bigl(\text{the field equation}\bigr)_{\imath}=0
\quad\Longrightarrow\quad
m^{2}\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}A_{\imath}=0
\quad\Longrightarrow\quad
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\varrho u_{\imath})=0.
$$

The last display is the Lorenz condition, and because the field is the current it is the continuity equation. There is no step between the field and the current: $A_{\imath}=\varrho u_{\imath}$ is the chart's definition. The density is the modulus and the velocity is the direction, and the conserved current is the field itself.

The count is one and three. The four field equations split into the divergence, which is continuity, and the three components orthogonal to the flow, of which two are independent because $u$ is a unit vector. The scale's equation is the fourth component and it is not a fluid equation: it fixes the density's rate on the branch, and the Lorenz condition is its other reading.

## The Euler Equation

The part of the field equation orthogonal to the flow is the acceleration law.

$$
u^{\imath}\partial_{\imath}u_{\jmath}
=-\frac{1}{\varepsilon_{\mathrm{den}}+p}\Bigl(\partial_{\jmath}p+u_{\jmath}\,u^{\imath}\partial_{\imath}p\Bigr),
\qquad
p=\varepsilon_{\mathrm{den}}=\tfrac12m^{2}\varrho^{2},
$$

with the bracket the gradient projected orthogonal to the flow. The force is the gradient of the pressure over the enthalpy, and **there is no other force**: no charge, no spin, no baroclinic term.

The force is a density gradient and the equation of state is barotropic, so the vorticity has no source.

$$
\vec\nabla\varrho\times\frac{\vec\nabla p}{\varrho^{2}}
=\vec\nabla\varrho\times\frac{m^{2}\vec\nabla\varrho}{\varrho}
=0.
$$

A flow started from rest stays irrotational, and the statement is not a separate theorem: it is the mass term's having no derivatives.

The Euler equation is a projection and not a variation. There is no coordinate whose equation is the Euler equation; the frame has three and two of them are the independent acceleration components. That is the rung's price for a velocity that is a direction rather than a gradient.

## The Equation of State

The mass term is the only non-derivative term, and it is a pure power of the modulus.

$$
S[\tilde A_\Phi]=\int\mathrm{d}^{4}r\;\Bigl[\tfrac12\,\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\tfrac12\,4\pi^{2}\nu_m^{2}\langle\tilde A_\Phi\rangle_\natural\Bigr].
$$

Its stress is isotropic and its coefficient is a function of $\varrho$ alone, so the stress is a perfect fluid's with

$$
\varepsilon_{\mathrm{den}}=p=\tfrac12m^{2}\varrho^{2},\qquad
c_{s}^{2}=\frac{\mathrm{d}p}{\mathrm{d}\varepsilon_{\mathrm{den}}}=1.
$$

**The fluid is stiff.** The trace is $\varepsilon_{\mathrm{den}}-3p=-m^{2}\varrho^{2}$, so the conformal violation is the mass and nothing else; a massless vector field would have $\varepsilon_{\mathrm{den}}=3p$ and the stress would be traceless. The equation of state is barotropic in $\varrho$ alone, which is why the vector rung is the one with a clean closure and the scalar rung is not.

The pressure is not a thermal pressure. It is the mass term read through the stress, and it exists at zero temperature. The thermal article's $\varepsilon_{\mathrm{den}}$ and $p$ are this stress's, and the temperature enters only through the occupation of the modes.

## The Constraint in Place of the Third Polarisation

The chart's Hessian has rank three and not four. The missing direction is the one that changes the scalar potential at fixed vector potential; that is the primary constraint of a massive vector field, and the Lorenz condition is its secondary partner. The chart relabels both and removes neither.

The count of helicities is three, and the third is constrained. On the Lorenz surface the four equations reduce to three; the longitudinal mode is a functional of the transverse ones and not an independent degree of freedom. A fluid reading that counts four components and four equations has counted the constraint as a mode.

The non-quantum limit's statement is the same fact in another vocabulary. The free Proca word has no phase, so the parameter that measures slowness is unavailable; the amplitude carries the oscillation, and the limit exists only patchwise, near the extrema of $\varrho$. At an extremum the first of the parent's two equations reads

$$
\sum_{\imath}\mathrm{Sc}\bigl(\Gamma_{\imath}^{2}\bigr)=4\pi^{2}\nu_m^{2},
$$

a constraint on the frame and not a mass shell on a momentum. The sentence "there are no rays, no current and no spin in this chart" is about the limit's chart: there is no second current of a phase and no rotor, but the field itself is still the current $A=\varrho u$.

The fluid equations do not need the limit. They hold for every solution of the Proca equation, because they are the chart's reading of the equation. The non-quantum band's contribution is the interpretation: the oscillation is in the amplitude, the flow has no guidance equation, and the third polarisation is the constraint.

## Their Solutions

Three configurations, and the first is the only homogeneous one.

*The constant field.* $A_{\imath}=\varrho u_{\imath}$ with $\varrho$ and $u$ constant. The density is uniform, the velocity is constant, the vorticity vanishes, and $\varepsilon_{\mathrm{den}}=p=\tfrac12m^{2}\varrho^{2}$. The fluid is at rest in its own frame and the pressure is the mass term.

*The plane wave.* $A_{\imath}=A_{0,\imath}\cos(k\cdot x)$ with $k^{2}=m^{2}$. The amplitude oscillates, so $\varrho=\lvert A_{0}\rvert\lvert\cos(k\cdot x)\rvert$; the density vanishes on the wave's nodes and the chart is defined only between them. The velocity is the wave's direction, and the flow is not steady. This is the configuration that shows why the non-quantum limit is patchwise: the amplitude carries the oscillation and the density has nodes.

*The vacuum.* $A_{\imath}=0$, $\varrho=0$. **The chart is not defined there**; the cone $\langle\tilde A_\Phi\rangle_\natural=0$ is its boundary, and the vacuum is the boundary's limit.

No static vortex is known. A massive vector field has no topology that would stabilise one, and the corpus does not claim a solution it does not have.

## Checks

1. The chart has four parameters and no phase and no rotor.
2. Continuity is the Lorenz condition, which is the divergence of the antisymmetric field equation.
3. The Euler equation is the orthogonal projection; the only force is the density gradient.
4. $\varepsilon_{\mathrm{den}}=p=\tfrac12m^{2}\varrho^{2}$ and $c_{s}=c$; the trace is $-m^{2}\varrho^{2}$.
5. The baroclinic torque vanishes because $p=p(\varrho)$.
6. The Hessian has rank three; the third polarisation is constrained.
7. The non-quantum limit is patchwise and adds no fluid equation.

## Open Questions

**The spacelike branch.** As at the polar rung, the second branch has a negative mass term. Whether its fluid reading is the same read with the opposite pressure sign is not settled.

**The constraint's fluid meaning.** The third polarisation is constrained rather than dynamical. Whether the fluid's incompressibility is the same statement or only its analogue is not settled.

## Summary

The classical spin-one fluid is the Proca chart read as a fluid: the field is the current, continuity is the Lorenz condition, the Euler equation is the transverse projection, and the equation of state is stiff and barotropic. The flow has no baroclinic source and no guidance equation, because the chart has no phase.

The third polarisation is a constraint and the non-quantum limit is patchwise. Those are the two statements the band contributes, and neither changes the fluid equations.

## Summary of Notation

| symbol | meaning |
|---|---|
| $A_{\imath}=\varrho u_{\imath}$ | the field, which is the current |
| $\varrho,u_{\imath}$ | the density and the unit direction |
| $\Gamma_{\imath}$ | the boost's connection |
| $\varepsilon_{\mathrm{den}},p$ | $\tfrac12m^{2}\varrho^{2}$ |
| $c_{s}$ | the sound speed, $c$ |
| $\nu_m$ | $mc/h$ |

## Further Reading

- [Spin-One Fluid Equations from the Proca Polar Action](../articles_internal/archives/Relativistic%20Quantum%20Theory/spin-one-fluid-equations-from-the-proca-polar-action.html). The quantum companion, whose equations these are.
- [The Proca Equation in the Non-Quantum Limit](../articles_internal/archives/Standard Model Approximations/the-proca-equation-in-the-non-quantum-limit.html). The patchwise limit and the constraint.
- [The Classical Spin-One Thermodynamics](the-classical-spin-one-thermodynamics-a-stress-without-a-state.html). The thermal slot that uses this stress.
- [The Spin-One Fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-spin-one-fluid.html). The equation route to the same equations.
