# __The Classical Scalar Fluid: Energy Density, the Scalar Pressure and the Gradient Flow__

----> <a href="../articles_physics_simplified/the-classical-scalar-fluid-a-perfect-fluid-whose-density-is-the-energy-and-whose-flow-is-the-gradient_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The non-quantum spin-zero band](../physics.html) has a stress and no conserved number. Can a real classical scalar field be read as a fluid, and what plays the role of the density when the field has no phase?

**The answer.**

$$
\boxed{\;u_{\imath}=\frac{\partial_{\imath}\xi}{\sqrt{(\partial\xi)^{2}}},\qquad \varepsilon_{\mathrm{den}}=\tfrac12 n^{2}+V,\qquad p=\tfrac12 n^{2}-V,\qquad n^{2}=(\partial\xi)^{2},\qquad \omega_{\imath\jmath}=0.\;}
$$

Two statements, and the second is the rung's mark. The real scalar's stress is a **perfect fluid** wherever the gradient is timelike: the flow is the gradient's direction, the energy density and pressure are the two combinations of the gradient's norm and the potential, and **the vorticity vanishes identically** because the velocity is a gradient. But the fluid has no conserved particle number: the density is the energy, and the equation that plays continuity's role is the scalar field equation, not a conservation law.

**The article's thesis.** The classical scalar fluid is a perfect fluid with a potential flow and no equation of state in the barotropic sense. Its pressure depends on the field's value as well as on the energy, so two elements with the same energy can have different pressures; the thermodynamics' interval $w\in[-1,+1]$ is the range, not a curve.

**The scope.** A real central scalar field, one component, a potential $V(\xi)$, no charge, no spin. The band's thermal slot is [the classical scalar thermodynamics](the-classical-scalar-thermodynamics-an-interval-with-no-zero-point-sum.html), and this article supplies the stress and the flow it reads.

**Position.** The band's fluid slot, the non-quantum companion of [the Klein–Gordon polar fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/klein-gordon-fluid-equations-from-the-polar-action.html) and the scalar member of the three non-quantum fluids.

## The Field and Its Stress

The field and its equation.

$$
\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\xi=-g\rho_{\mathrm{src}},
\qquad
V(\xi)=\tfrac12m^{2}\xi^{2}+\cdots,
$$

with $\xi$ real and the source prescribed. The field is the band's central scalar; it has no phase, no direction and no internal label. Its only fluid data are the gradient's direction and the potential's value.

**The stress.**

$$
T_{\imath\jmath}=\partial_{\imath}\xi\,\partial_{\jmath}\xi
-\eta_{\imath\jmath}\Bigl(\tfrac12(\partial\xi)^{2}-V\Bigr),
$$

in the corpus's inertia $(+,-,-,-)$, so that $(\partial\xi)^{2}=\dot\xi^{2}-\lvert\nabla\xi\rvert^{2}$ in units $c=1$. Contracting with the flow's direction gives the perfect-fluid form; the identification requires the gradient to be timelike, because only then is there a unit timelike $u$.

**The two combinations.**

$$
n^{2}=(\partial\xi)^{2}>0,\qquad
u_{\imath}=\frac{\partial_{\imath}\xi}{n},\qquad
\varepsilon_{\mathrm{den}}=\tfrac12 n^{2}+V,\qquad
p=\tfrac12 n^{2}-V.
$$

The energy density is the kinetic term plus the potential and the pressure is the kinetic term minus the potential. The pair is the scalar's, and the ratio is the thermodynamics' $w$.

The flow is the gradient's direction, so the vorticity vanishes identically.

$$
\omega_{\imath\jmath}=\partial_{\imath}(n u_{\jmath})-\partial_{\jmath}(n u_{\imath})
=\partial_{\imath}\partial_{\jmath}\xi-\partial_{\jmath}\partial_{\imath}\xi=0.
$$

The flow is potential and hypersurface-orthogonal, and the statement is unconditional wherever the chart is defined. It is not a consequence of a barotropic equation of state, unlike the spin-one fluid's irrotationality; it is a consequence of the velocity's being a gradient.

## The Equations

The stress's conservation is the field equation, and it splits into two fluid equations.

$$
\partial_{\imath}T^{\imath\jmath}=0
\quad\Longleftrightarrow\quad
\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\xi=-g\rho_{\mathrm{src}}.
$$

The split is along and orthogonal to the flow. Along the flow is the energy equation,

$$
u^{\imath}\partial_{\imath}\varepsilon_{\mathrm{den}}+(\varepsilon_{\mathrm{den}}+p)\partial_{\imath}u^{\imath}=0,
$$

and orthogonal to it is the Euler equation,

$$
(\varepsilon_{\mathrm{den}}+p)\,u^{\imath}\partial_{\imath}u_{\jmath}
=-\Bigl(\partial_{\jmath}p+u_{\jmath}\,u^{\imath}\partial_{\imath}p\Bigr).
$$

The force is the pressure gradient projected orthogonal to the flow, and there is no other force. The potential enters through $p$ and $\varepsilon_{\mathrm{den}}$; a spatially varying $\xi$ gives a pressure gradient even when the kinetic term is uniform.

The continuity equation is not a conservation of number. There is no current $n u^{\imath}$ that is conserved: its divergence is

$$
\partial_{\imath}(n u^{\imath})=\Box_\Phi\xi=+4\pi^{2}\nu_m^{2}\xi-g\rho_{\mathrm{src}},
$$

which vanishes only for the massless free field. The fluid's "continuity" is the energy equation above, and the density it carries is the energy and not a marker count.

The two equations are not independent of the field. The energy equation and the Euler equation are the two projections of one scalar equation; the fluid has one degree of freedom and two equations that carry it, and the overcount is the price of reading a scalar as a fluid.

## The Equation of State

The pressure is a function of two variables, not one.

$$
p=p(\varepsilon_{\mathrm{den}},\xi)=\varepsilon_{\mathrm{den}}-2V(\xi),
\qquad
w=\frac{p}{\varepsilon_{\mathrm{den}}}=1-\frac{2V}{\varepsilon_{\mathrm{den}}}.
$$

For a fixed potential, the pair $(\varepsilon_{\mathrm{den}},p)$ traces a curve parametrised by $n^{2}$; for a fixed $\varepsilon_{\mathrm{den}}$, $p$ still depends on $\xi$. Two fluid elements with the same energy density and different field values have different pressures, so **the fluid is not barotropic** and the equation of state is a surface and not a line.

The interval is the thermodynamics'.

$$
V\ge0\ \Longrightarrow\ -1\le w\le+1,
$$

with $w=-1$ at the potential's dominance, $w=+1$ at the kinetic dominance, and $w=0$ at $n^{2}=2V$. The classical band's interval has no zero-point sum, and the endpoints are the two limits of the same field, not two different fields.

The sound speed is not the ratio $p/\varepsilon_{\mathrm{den}}$. For a canonical scalar the adiabatic sound speed is $c_{s}^{2}=1$ in the short-wavelength limit, because the kinetic term is canonical; the background's $p/\varepsilon_{\mathrm{den}}$ sweeps the interval and is not a propagation speed. The article states the distinction to keep the two uses apart.

## The Non-Quantum Limit

The complex scalar's chart is a different object, and the difference is the phase. [The Klein–Gordon polar fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/klein-gordon-fluid-equations-from-the-polar-action.html) has a phase, a velocity that is the phase's gradient, a conserved current $\rho_{\mathrm{num}}V$, and no pressure: its quantum term is a stress and not a pressure, and [the spin-zero fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-spin-zero-fluid.html) states that absence as the rung's own result.

The real scalar has none of these. Its velocity is the field's gradient, its density is the energy, its current is not conserved, and its pressure is the potential's. **The classical band's scalar is real**, and the two fluids are not the same object; the non-quantum limit removes the quantum potential and does not turn one into the other.

The corpus's quantum potential is a stress and not a pressure. Its divergence is minus the density times its gradient, and the classical band removes it; the pressure that remains is the potential's, and it is the one the thermodynamics reads.

## Their Solutions

Four configurations, and the first is the fluid's only homogeneous solution.

*The homogeneous rolling field.* $\xi=\xi(t)$, $\nabla\xi=0$. Then $n=\dot\xi$, $\varepsilon_{\mathrm{den}}=\tfrac12\dot\xi^{2}+V$, $p=\tfrac12\dot\xi^{2}-V$, and the field equation is $\ddot\xi+V'(\xi)=0$. The fluid is at rest in the comoving frame, its flow is $u=e_{t}$, and its equation of state sweeps the interval as $\dot\xi$ falls. This is the band's scalar condensate, and it is the fluid solution.

*The static field.* $\xi=\xi(\vec r)$, $\dot\xi=0$. The gradient is spacelike, so there is no unit timelike $u$ and **the perfect-fluid reading is not available**; the stress is a pure pressure gradient and the configuration is the central scalar's Yukawa field. The chart is defined only where the gradient is timelike, and this configuration is outside it.

*The massless plane wave.* $\xi=\xi_{0}\cos(k\cdot x)$ with $k^{2}=0$. The gradient is null everywhere, so $n^{2}=0$ and **the perfect-fluid chart is not defined**; the stress is a null dust, $T_{\imath\jmath}\propto k_{\imath}k_{\jmath}$, which carries no rest frame and no pressure, and the wave is the chart's boundary.

*The massive plane wave.* $k^{2}=m^{2}>0$: the gradient is timelike except on the nodes, where it vanishes; **the chart is defined patchwise** and the stress is a perfect fluid with $\varepsilon_{\mathrm{den}}$ and $p$ oscillating between the nodes.

No generic solution is known. The field equation is nonlinear for a non-quadratic potential, and the fluid's two projections are not integrable in closed form.

## Checks

1. The flow is $u=\partial\xi/n$ and the vorticity vanishes identically.
2. $\varepsilon_{\mathrm{den}}=\tfrac12 n^{2}+V$ and $p=\tfrac12 n^{2}-V$; $w\in[-1,+1]$ for $V\ge0$.
3. The stress's conservation is the field equation; the energy and Euler equations are its two projections.
4. The current $n u$ is not conserved: its divergence is the field equation's right side.
5. The pressure depends on $\xi$ as well as $\varepsilon_{\mathrm{den}}$; the fluid is not barotropic.
6. The static field has a spacelike gradient and no fluid reading; the massless plane wave is a null dust and the massive one is a patchwise perfect fluid.
7. The non-quantum pair is the quantum pair with $Q=0$; the real scalar has no phase.

## Open Questions

**The static field's reading.** A spacelike gradient has no perfect-fluid chart. Whether a second chart — an elastic or an elliptic reading of the same stress — covers the static solution is not attempted.

**The pressure's thermodynamics.** The equation of state is a surface. The Gibbs relation built on it belongs to the thermal slot, and its integrability is not tested here.

## Summary

The classical scalar fluid is a perfect fluid with a potential flow: the velocity is the field gradient's direction, the density is the energy, the pressure is the kinetic term minus the potential, and the vorticity vanishes identically. The equation of state is a surface, not a line, and the interval is the thermodynamics' $[-1,+1]$.

There is no conserved particle number and no phase. The scalar's continuity is the energy equation, its density is the energy, and its flow is the gradient; the non-quantum band's contribution is the removal of the quantum potential and nothing else.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\xi$ | the real central scalar |
| $n^{2}=(\partial\xi)^{2}$ | the gradient's norm |
| $u_{\imath}=\partial_{\imath}\xi/n$ | the flow |
| $\varepsilon_{\mathrm{den}}=\tfrac12 n^{2}+V$ | the energy density |
| $p=\tfrac12 n^{2}-V$ | the pressure |
| $w=p/\varepsilon_{\mathrm{den}}$ | the equation-of-state parameter |
| $Q$ | the quantum potential, absent in the classical band |

## Further Reading

- [The Central Scalar Field: Classical Dynamics](../articles_internal/archives/Standard Model Approximations/the-central-scalar-field-classical-dynamics-in-the-biquaternion-centre.html). The field and its static solution.
- [The Klein–Gordon Fluid Equations from the Polar Action](../articles_internal/archives/Relativistic%20Quantum%20Theory/klein-gordon-fluid-equations-from-the-polar-action.html). The complex companion, with a phase and a conserved current.
- [The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html). The quantum potential and its order.
- [The Classical Scalar Thermodynamics](the-classical-scalar-thermodynamics-an-interval-with-no-zero-point-sum.html). The thermal slot that reads this stress.
