# __The Classical Spin-Half Fluid: Continuity, the Lorentz Force and the BMT Spin Transport__

----> <a href="../articles_physics_simplified/the-classical-spin-half-fluid-continuity-the-lorentz-force-and-the-bmt-spin-transport_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The non-quantum spin-half band](../physics.html) has a classical spinning particle and a stress, and no state. What are the fluid equations of the Dirac wave in the non-quantum limit, and which of them survive when the quantum potential is dropped?

**The answer.**

$$
\boxed{\;\rho=\tilde\Xi^{\dagger}\tilde\Xi,\qquad \tilde J=\rho\tilde V,\qquad \partial_{\imath}(\rho V_{\imath})=0,\qquad \text{Lorentz force},\qquad \text{BMT precession}.\;}
$$

Two statements, and the second is the band's mark. The Dirac non-quantum limit produces **three transport laws**: continuity for the density, the Lorentz force for the velocity, and the Bargmann–Michel–Telegdi precession for the spin. **They are the fluid's equations**, and the spin is a transported polarisation, not a bilinear read off after the fact. The pressure is the stress's isotropic part, fixed by the trace identity $p=\tfrac13(\epsilon-mc^{2}\Omega)$, so the pressure follows from the energy density and one bilinear and the shear stays free; there is no barotropic law, and the thermal slot is the band's next article.

**The article's thesis.** The classical spin-half fluid is the Takabayasi fluid **with the order-two terms dropped**. The density, the current and the spin are exact in the parent and the limit does not touch them; the limit's order-one laws are the fluid's; the order-two quantum potential and the spin-dependent term are what the non-quantum band removes.

**The scope.** A Dirac field in the non-quantum limit: four components, a density, a velocity and a spin; free and charged; no pair creation; the spin magnitude is a parameter. The band's thermal slot is [the classical spin-half thermodynamics](../articles_internal/archives/Standard Model Approximations/the-classical-spin-half-thermodynamics-the-magnetic-moment-and-the-thermal-circle-that-is-not-this-bands.html), and this article supplies the stress and the flow it reads.

**Position.** The band's fluid slot, the non-quantum companion of [the spin-half polar fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/spin-half-fluid-equations-from-the-dirac-polar-action.html), and the spin member of the three non-quantum fluids.

## The Word and the Three Bilinears

**The polar word.**

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad
\varrho>0,
$$

with a scale, a phase, a boost and a rotor. The density is $\rho_{\mathrm{num}}=\varrho^{2}$; the current and the spin are

$$
\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi,
\qquad
\tilde V_\Phi=ic\,\tilde U_{\Psi,\mathrm b}^{-2},
\qquad
\tilde S_\Psi=\rho_{\mathrm{num}}\,\frac{h}{4\pi}\,i\,\vec u_s,
\qquad
\vec u_s=\tilde u_{\mathrm r}\,\vec e_z\,\tilde u_{\mathrm r}^{\natural}.
$$

The current is the density times the four-velocity and the spin is the density times the rotated axis. Both are exact in the parent; **the limit does not rescale either**, and that is the article's first inheritance.

The spin's magnitude is fixed and its direction is the rotor's. The factor $h/4\pi$ is the Dirac field's value; in the classical band the magnitude is a parameter $S_{0}$, and the equations below use $S_{0}$ where the parent writes $h/4\pi$. The direction $\vec u_s$ is a unit spacelike element orthogonal to $\tilde V_\Phi$, and the orthogonality is the spin's constraint.

The density is a scalar and the spin is a vector. The density's bracket is the phase's and the spin's is the rotor's; **the two are independent**, which is why the fluid has a continuity equation and a precession equation and no equation mixing them at order one.


## What the Coupling Can Reach, at This Rung

**The type argument, in one paragraph.** The word's logarithmic derivative splits into four brackets of four irreducible types — real central (density), central imaginary (phase, hence momentum), Hermitian (boost, hence rapidity and axis), real vector part (rotor, hence spin). Minimal coupling adds a **central** element, which is a combination of the first two types, and multiplication by a central element preserves type. So the connection reaches the phase and the boost and **cannot reach the density or the rotor**, at every order and every field strength. [The Electrodynamic Fluid](the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html) states the general form across the three carrier charts; this section reads it at this rung.

**What it explains here, and nothing in §*The Velocity Transport* or §*The Spin Transport* does.**

- **The Lorentz force is a force and not a torque.** The momentum balance gains $-ϙF_{\imath\jmath}J_{\jmath}$ and the spin term is the free one's; a torque would be a term in the rotor bracket, which is closed. **The magnetic moment is not a rotor rotation in this chart**, and a reader expecting Larmor precession written as a rotor equation will not find it — the absence is structural, not an omission.
- **The spin's kinematics is exact and coupling-blind.** The direction $\vec u_s$ is a function of the rotor alone, and a central phase cannot touch the rotor; the coupling does not weaken that.
- **The BMT equation is an addition, and visibly so.** §*The Spin Transport* has precession in the rotor's equation, and that is possible only because the BMT term is **non-central**. A term in the rotor bracket is the chart's definition of a non-minimal coupling, which is why the moment and the transport law arrive as additions rather than as consequences of minimal coupling.
- **Thomas precession is a composition, not a torque.** The field curves the boost and the spin's transport follows the boost's; the observed precession is the rotor's own rate composed with the frame's transport.

**What this buys for the open questions.** The shear and the rotor's transport cannot be reached by any abelian connection, so the open items in §*Open Questions* are **not waiting on a better calculation**: they are waiting on a non-central coupling, which the abelian construction does not contain. **A fluid whose closure could be bought with a coupling would be a fluid whose degrees of freedom were not its own**; this one's are.


## Continuity

The phase's equation is the current's conservation.

$$
\partial_{\imath}\bigl(\rho_{\mathrm{num}}V_{\imath}\bigr)=0
\qquad\Longleftrightarrow\qquad
\partial_{t}\rho_{\mathrm{chg}}+\vec\nabla\cdot(\rho_{\mathrm{chg}}\vec v)=0,
$$

with $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ the charge density and $\vec v$ the three-velocity of the boost. **The equation is exact and spin-independent**: the spin's bracket is real-vector and the phase's is central imaginary, so a variation of the phase cannot see the rotor.

The velocity is a unit timelike element and not a gradient. $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ has norm $-c^{2}$ exactly, and the density cancels out of it. The flow is the frame's, and the continuity equation is the only equation the density obeys.

The current is the fluid's current. There is no separate marker density: the Dirac density is the conserved density and the charge density is its time component, and the sign of the charge is the sign of the energy. The classical band keeps the two sheets and does not identify them.

## The Velocity Transport

The order-one part of the guidance equation is the Lorentz force.

$$
m\frac{\mathrm{D}V_{\imath}}{\mathrm{d}\tau}
=q\,F_{\imath\jmath}V^{\jmath},
\qquad
\frac{\mathrm{D}}{\mathrm{d}\tau}=V^{\jmath}\partial_{\jmath},
$$

with the spin's contribution at this order absent. The free flow is geodesic; the charged flow is the Lorentz force. The quantum potential is order two and the non-quantum band drops it; that is the only difference between this Euler equation and the polar fluid's.

The force is transverse to the flow, because $F_{\imath\jmath}$ is antisymmetric and $V$ is the contraction; the acceleration changes the direction and not the norm, which is the statement that the velocity is a unit element.

What is dropped is one term and it is the whole of the quantum potential. In the polar fluid the Euler equation carries $-\partial_{\imath}Q/m$ with $Q=-(h^{2}/4\pi^{2})\Box_\Phi\varrho/(2m\varrho)$; **here $Q$ is absent**, and the fluid is classical in the sense that its acceleration is the field's and not the amplitude's.

## The Spin Transport

The rotor's order-one equation is the BMT precession.

$$
\frac{\mathrm{d}S_{\imath}}{\mathrm{d}\tau}
=\frac{q}{m}\left[\frac{g}{2}\sum_{\jmath}F_{\imath\jmath}S_{\jmath}
-\left(\frac{g}{2}-1\right)\frac{1}{c^{2}}\,V_{\imath}\,B\right],
\qquad
B=\sum_{k,\jmath}S_{k}F_{k\jmath}V^{\jmath}.
$$

The two coefficients are fixed by two requirements: the orthogonality $\langle\tilde S,\tilde V\rangle=0$ must be preserved, and the rest-frame equation must be the gyromagnetic torque. The first gives $\alpha+\beta c^{2}=1$ and the second gives $\alpha=g/2$, so the equation has no free coefficient beyond $g$.

The spin is Fermi–Walker transported and the torque is the field's. For $g=2$ the bracket's second term vanishes and the spin is transported exactly as the velocity; for $g\neq2$ the second term is the Thomas precession's anomalous part. The band's BMT article derives both, and this article cites the result rather than repeating the algebra.

The spin's equation is independent of the density. The density multiplies both sides and cancels; the spin direction obeys the same equation at every density, which is why the fluid's spin transport is a rotor equation and not a continuity equation.

The spin current is the density times the velocity times the spin. Its divergence is the torque; the conservation law is the spin's and it is not implied by the current's, because the spin is orthogonal to the flow and the current is along it.

## The Stress and the One-Line Equation of State

The Dirac stress is the parent's, and its isotropic part is the pressure.

$$
T_{\imath\jmath}=\frac{h}{2\pi}\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde\Xi^{*}\gamma_{\imath}\partial_{\jmath}\tilde\Xi\bigr)
-\eta_{\imath\jmath}L,
\qquad
p=\tfrac13\sum_{\imath}T_{\imath\imath}.
$$

The trace is the mass term, $\sum_{\imath}\varepsilon_{\imath}T_{\imath\imath}=mc^{2}\Omega$ with $\Omega=\rho_{\mathrm{num}}\cos\theta_{\mathrm{pha}}$; the stress is not traceless and the violation is the mass, exactly as the classical spin-one fluid's is. The pressure follows from the trace identity,

$$
p=\tfrac13\bigl(\epsilon-mc^{2}\Omega\bigr),
$$

so the isotropic part is fixed once the energy density is known, and the relation is a trace identity and not a barotropic law. The deviatoric part is not fixed: the shear is a function of the momentum's spread and not of the fluid's variables, and that is the band's honest boundary.

The thermal article's reading is the same stress's. [The classical spin-half thermodynamics](../articles_internal/archives/Standard Model Approximations/the-classical-spin-half-thermodynamics-the-magnetic-moment-and-the-thermal-circle-that-is-not-this-bands.html) says the band owns the magnetic moment and not its statistics; the stress is the fluid's, and the occupation is the thermal article's, and neither is a function of the other.

The fluid is not barotropic. The pressure depends on $\Omega=\rho_{\mathrm{num}}\cos\theta_{\mathrm{pha}}$ and therefore on the phase and not on the density alone, and the baroclinic torque does not vanish in general. That is the sharp difference from the spin-one rung, where the mass term is the only non-derivative and the equation of state is barotropic.

## Their Solutions

Four configurations, and the first two are exact.

*The homogeneous spinor.* $\rho$ constant, $\tilde V$ constant, $\vec u_s$ constant in the fluid frame, and a constant field. The density is uniform, the velocity is constant, and the spin precesses at the Larmor frequency. **This is the band's Larmor solution**, and it is the fluid at rest with a rotating polarisation.

*The plane wave.* $\tilde\Xi=\tilde\Xi_{0}e^{i(k\cdot x)}$ with $k^{2}=m^{2}$ and a constant spinor. The density is uniform, the velocity is $p/m$, and the spin precesses. **This is a polarised beam**, and it is the fluid's uniform-flow solution.

*The BMT solution in a constant field.* A constant electromagnetic field, a constant velocity, and the spin obeying the BMT equation; the solution is the band's classical spinning particle's, and the fluid reads it as a flow with a precessing polarisation.

*The free geodesic flow.* $q=0$, a constant velocity, and a spin that is parallel-transported. The spin's direction is fixed in the Fermi–Walker frame, and the fluid is the relativistic dust of the free Dirac wave.

No generic solution is known. The charged flow's trajectories and the spin's precession couple through the field, and the coupled system is not integrable in closed form.

## Checks

1. $\tilde J=\rho\tilde V$ and $\tilde S=\rho S_{0}i\vec u_s$ are exact in the parent; the limit does not rescale them.
2. Continuity is the phase's equation and is spin-independent.
3. The velocity transport is the Lorentz force; the quantum potential is order two and is dropped.
4. The spin transport is BMT; the coefficients are fixed by orthogonality and the rest-frame torque.
5. For $g=2$ the spin is transported as the velocity; for $g\neq2$ the Thomas term is the difference.
6. The stress's trace is $mc^{2}\Omega$; the pressure is $\tfrac13(\epsilon-mc^{2}\Omega)$ and is not a function of the density alone.
7. The fluid is not barotropic, unlike the spin-one rung; the shear is free.

## Open Questions

**The shear.** The deviatoric stress depends on the momentum's spread and not on the fluid's variables. Whether the classical band admits a closure for it is not known.

**The parent's claim.** [The polar companion](../articles_internal/archives/Relativistic%20Quantum%20Theory/spin-half-fluid-equations-from-the-dirac-polar-action.html) states that the spin-half rung has no independent acceleration law. Whether the order-one Lorentz force is that statement's limit or a separate equation is not settled here.

**Why no coupling closes it.** §*What the Coupling Can Reach, at This Rung* gives the reason the shear and the rotor cannot be reached by any abelian connection: the connection is central and the missing terms are not. The open items are therefore **not waiting on a better calculation**; they are waiting on a non-central coupling, which the abelian construction does not contain.

## Summary

The classical spin-half fluid has three equations: continuity, the Lorentz force and the BMT precession. The density, the current and the spin are exact in the parent; the non-quantum limit supplies the order-one laws and drops the quantum potential.

The pressure is the stress's isotropic part, fixed by one trace identity and not by a barotropic law. The spin's orientation enters the stress, so the fluid is not barotropic, and the thermal closure is the band's next slot.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\rho_{\mathrm{num}}=\varrho^{2}$ | the proper density |
| $\tilde V_\Phi=ic\tilde U_{\Psi,\mathrm b}^{-2}$ | the four-velocity |
| $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ | the current |
| $\tilde S_\Psi=\rho_{\mathrm{num}}S_{0}i\vec u_s$ | the spin element |
| $g$ | the gyromagnetic factor |
| $T_{\imath\jmath}$ | the stress |
| $p$ | the isotropic part of the stress |

## Further Reading

- [Spin-Half Fluid Equations from the Dirac Polar Action](../articles_internal/archives/Relativistic%20Quantum%20Theory/spin-half-fluid-equations-from-the-dirac-polar-action.html). The quantum companion, whose order-one laws these are.
- [The Dirac Equation in the Non-Quantum Limit](the-dirac-equation-in-the-non-quantum-limit.html). The three transport laws and the ordering.
- [The Classical Spinning Particle: The BMT Equation](../articles_internal/archives/Standard Model Approximations/the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.html). The spin transport.
- [The Classical Spin-Half Thermodynamics](../articles_internal/archives/Standard Model Approximations/the-classical-spin-half-thermodynamics-the-magnetic-moment-and-the-thermal-circle-that-is-not-this-bands.html). The thermal slot that reads this stress.
