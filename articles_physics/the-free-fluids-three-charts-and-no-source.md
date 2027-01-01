# __The Free Fluids: Three Carrier Charts and No Source__

----> <a href="../articles_physics_simplified/the-free-fluids-three-charts-and-no-source_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** A fluid is a density, a velocity and a stress. The free layer has three carriers, and each can be
written as a fluid. What are the three charts, what are their continuity and Euler equations, and why is there no
source?

**The answer.**

$$
\boxed{\;
\partial_{\imath}(\rho u_{\imath})=0,\qquad
u_{\imath}\partial_{\imath} u_{\jmath}=0,\qquad
\text{no source}.\;}
$$

The three charts are the scalar's Madelung chart, the Dirac field's frame chart and the vector's Proca chart. Each
has a conserved current and a free Euler equation. The source is zero because the connection is zero.

**Where the result sits.**
This is the fourteenth rung. [The Force
rung](the-force-free-trajectory-the-guidance-equation-with-no-connection.html) reads the trajectory; this rung
reads the field as a fluid. The fluid rung is the free layer's hydrodynamic face.

**What the article does not do.** It does not add a collision term, a viscosity or a source. It does not derive the
free equations; the Field Equation rung does. It writes the three charts and their conservation laws.

## The Polar Chart

The polar chart is the decomposition of a field into a density and a velocity:

$$
\xi=\sqrt{\rho}\,e^{2\pi\,iS},
\qquad
u_{\imath}=\frac{\partial_{\imath} S}{m}.
$$

The density is the modulus squared; the velocity is the phase gradient over the mass. The decomposition is exact for
the free equations, because the equations are linear and the phase and the modulus separate.

The chart is a rewriting, not an approximation. The free field is the fluid, and the fluid is the field. The
rewriting is the statement that the two descriptions carry the same information.

## The Three Charts

**The scalar chart.** The scalar's Madelung chart is the one above. The continuity equation is

$$
\partial_{\imath}(\rho u_{\imath})=0,
$$

and the Euler equation is

$$
u_{\imath}\partial_{\imath} u_{\jmath}=-\frac{1}{m}\partial_{\jmath} \digamma_{\mathrm{qnt}},
$$

where $\digamma_{\mathrm{qnt}}$ is the quantum potential. For a plane wave $\digamma_{\mathrm{qnt}}=0$, and the Euler equation is the free one.

**The Dirac chart.** The Dirac field is written as a density times a frame:

$$
\tilde{Ξ}=\sqrt{\rho}\,U\,\chi .
$$

The velocity is the frame's time direction, $u_{\imath}=ic\,U^{-2}$. The continuity equation is the conservation of the
Dirac current; the Euler equation is the frame's transport, with the spin connection absent.

**The vector chart.** The vector is written as

$$
A_{\imath}=\varrho\,u_{\imath},
\qquad
u_{\imath} u_{\imath}=-1 .
$$

The continuity equation is the conservation of the Proca current; the Euler equation is the free one, with the
vorticity equal to the field strength.

## The Continuity Equation

Each chart has a conserved current.

**The scalar.** The current is

$$
j_{\imath}=\rho u_{\imath}=\frac{i}{2m}\left(\xi^*\partial_{\imath}\xi-\xi\partial_{\imath}\xi^*\right),
$$

and it is conserved by the Klein–Gordon equation.

**The Dirac.** The current is

$$
j_{\imath}=i\bar{\tilde{Ξ}}\,\vec e_{\imath}\,\tilde{Ξ}\,\vec e_{\mathrm{spt}(\imath)},
$$

and it is conserved by the Dirac equation.

**The vector.** The current is the Proca current, and it is conserved by the Proca equation. The conservation is the
continuity equation of the fluid.

The three currents are the three fluids' densities. The conservation is exact, because the equations are the free
ones.

## The Euler Equation

The Euler equation is the momentum conservation. For the scalar it is

$$
u_{\imath}\partial_{\imath} u_{\jmath}=-\frac{1}{m}\partial_{\jmath} \digamma_{\mathrm{qnt}},
$$

with the quantum potential $\digamma_{\mathrm{qnt}}$. For a plane wave $\digamma_{\mathrm{qnt}}=0$, and the equation is the free one:

$$
u_{\imath}\partial_{\imath} u_{\jmath}=0 .
$$

For the Dirac and vector charts the Euler equation is the same free one, with the spin connection and the field
strength absent. The flow is the free flow.

## The Stress

The fluid's stress is the field's stress. For the scalar it is

$$
T_{\imath\jmath}=\rho\,u_{\imath} u_{\jmath}-\delta_{\imath\jmath}\mathcal L_0,
$$

with the energy density $\rho$ and the pressure $\mathcal L_0$. For the vector it is the Proca stress; for the Dirac
it is the Dirac stress.

The stress is conserved line by line, because there is no exchange vertex. The conservation is the fluid's Euler
equation in its covariant form.

## The Vorticity

The vorticity is the antisymmetric part of the velocity gradient. For the scalar it is zero, because the velocity is
a gradient:

$$
\omega_{\imath\jmath}=\partial_{\imath} u_{\jmath}-\partial_{\jmath} u_{\imath}=0 .
$$

For the vector it is the field strength:

$$
\omega_{\imath\jmath}=F_{\imath\jmath} .
$$

The vector's flow is therefore rotational where the field strength is nonzero, and irrotational where it vanishes. The
scalar's flow is always irrotational.

## No Source

The source is zero. In the display the fluid's Euler equation has a source term proportional to the field strength and
the charge; in the free layer the charge is zero, so the source is zero.

The no-source statement is the fluid's version of the no-vertex theorem. The fluid is free because the field is free;
the field is free because the vertex is deleted.

## The Case Tree

The fluid rung is one branch of the case tree, and its position is fixed by the carrier.

**The parent.** The display's fluid has a source and a collision term; the free fluid has neither.

**The children.** The three charts are the three carriers. Maxwell's fluid is the photon's, Proca's is the $W$'s,
Dirac's is the electron's and Klein–Gordon's is the scalar's.

**The siblings.** The interacting fluids have the source and the collisions; the free fluid has neither. The difference
is the vertex.

**The corner.** At $m=0$ the chart has no value: the density vanishes while the current stays finite, so what remains is a
wave with momentum and intensity and no rest frame. The massless limit is not a fourth child but the boundary at which the
fluid reading stops.

## Five Checks

**The continuity check.** Each chart has a conserved current. The check is the divergence.

**The Euler check.** Each chart's Euler equation is the free one. The check is the acceleration.

**The stress check.** The fluid stress is the field stress. The check is the conservation.

**The vorticity check.** The scalar's vorticity is zero; the vector's is the field strength. The check is the
antisymmetric derivative.

**The source check.** The source is zero. The check is the charge.

## The Fluid Ledger

| column | the free fluid |
|---|---|
| charts | three |
| currents | three, conserved |
| Euler equations | three, free |
| stress | the field's |
| vorticity | zero or the field strength |
| source | zero |

## Summary

The free layer has three fluid charts: the scalar's Madelung chart, the Dirac field's frame chart and the vector's
Proca chart. Each has a conserved current and a free Euler equation; the stress is the field's stress; the vorticity
is zero for the scalar and the field strength for the vector; the source is zero because the charge is zero.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\rho,\varrho$ | the densities |
| $u_{\imath}$ | the velocity |
| $j_{\imath}$ | the current |
| $T_{\imath\jmath}$ | the stress |
| $\omega_{\imath\jmath}$ | the vorticity |

## Further Reading

- Erwin Madelung, “Quantentheorie in hydrodynamischer Form,” *Zeitschrift für Physik* 40 (1927), for the scalar chart.
- Takehiko Takabayasi, “Relativistic Hydrodynamics of the Dirac Matter,” *Progress of Theoretical Physics* 4 (1949), for the Dirac chart.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the polar reading of the free fields.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer fluid branch.
- [The Massless Fluid, Where the Label and Value Charts Both Fail](the-massless-fluid-where-the-label-and-value-charts-both-fail.html), for the corner.
