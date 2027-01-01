# __The Force on a Trajectory in the Free Layer: The Guidance Equation With No Connection__

----> <a href="../articles_physics_simplified/the-force-free-trajectory-the-guidance-equation-with-no-connection_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The Field Equation article gives the four free equations and their solutions. What is the trajectory
of a free field, what is the force on it, and why is the answer "no force" a structural statement rather than a
missing term? The question is the classical face of the free layer: the equations are the fields' and the trajectory
is the reading of their solutions.

**The answer.**

$$
\boxed{\;
u_{\imath}=\frac{j_{\imath}}{\rho},\qquad
\partial_{\imath}(\rho u_{\imath})=0,\qquad
u_{\imath}\nabla_{\imath} u_{\jmath}=0,\qquad
\text{no connection.}\;}
$$

The free trajectory is the integral curve of the polar velocity. The velocity is built from the field and its
gradient; the continuity equation is the imaginary part of the free equation; the acceleration is zero because the
connection is zero. The three carriers have three velocities, and the three trajectories are the free ones.

**Where the result sits.**
This is the fifth rung. [The Field Equation
article](the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html) gives the equations;
this rung reads their solutions as trajectories; [the Promotion
rung](the-promotion-of-the-free-fields-four-canonical-quantisations-and-two-statistics.html) quantises them. The
trajectory is the classical face of the same free field the promotion quantises.

**What the article does not do.** It does not add a connection, a potential or a Lorentz force. It does not derive the
free equations; the previous rung does. It writes the polar form, states the three velocities, proves the absence of
the connection and states the limits.

## The Polar Form

Each free equation can be written in polar form. The form separates the equation into a continuity equation and a
velocity, and the separation is exact for the free equations.

**The scalar.** Write

$$
h=\sqrt{\rho}\,e^{2\pi iS}.
$$

The Klein–Gordon equation becomes

$$
\partial_{\imath}(\rho u_{\imath})=0,
\qquad
u_{\imath}=\frac{\partial_{\imath} S}{m},
$$

with a quantum potential

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Box\sqrt{\rho}}{\sqrt{\rho}}.
$$

For a plane wave $\rho$ is constant, and the quantum potential vanishes. The velocity is the gradient of the phase
over the mass, and the continuity equation is the conservation of the density current.

**The Dirac field.** Write the spinor as a density times a frame:

$$
\tilde{Ξ}=\sqrt{\rho}\,U\,\chi,
$$

where $U$ is a Lorentz transformation and $\chi$ is a fixed spinor. The free Dirac equation becomes a transport
equation for the frame, and the velocity is the frame's time direction:

$$
u_{\imath}=ic\,U^{-2}.
$$

The spin is the frame's third direction, and the transport is the free one.

**The vector.** Write

$$
A_{\imath}=\varrho\,u_{\imath},
\qquad
u_{\imath} u_{\imath}=-1 .
$$

The Proca equation becomes a continuity equation for $\varrho$ and a transport equation for $u_{\imath}$:

$$
\partial_{\imath}(\varrho u_{\imath})=0,
\qquad
u_{\imath}\nabla_{\imath} u_{\jmath}=0 .
$$

The vorticity is the field strength, and the free flow is irrotational where the field strength vanishes.

## The Three Velocities

| carrier | the velocity |
|---|---|
| spin-1 | $A_{\imath}/\varrho$ |
| spin-1/2 | $ic\,U^{-2}$ |
| spin-0 | $\partial_{\imath} S/m$ |

The three velocities are the free equations' characteristics. In each case the velocity is built from the field and
its gradient, and the trajectory is its integral curve. The three are not the same vector; they are the same
construction applied to the three carriers.

The construction is the polar decomposition. The decomposition is exact for the free equations, because the
equations are linear and the phase and the modulus separate. For an interacting equation the decomposition produces a
source term, and the source is the force; the free layer has no source, so the decomposition is clean.

## No Connection

The charge of the free layer is zero. The covariant derivative has become the ordinary derivative, and the
connection has become zero. The trajectory is therefore the free one:

$$
u_{\imath}\partial_{\imath} u_{\jmath}=0,
$$

with no Lorentz force and no potential. The acceleration is zero, and the integral curve is a straight line.

The absence of the connection is the content of the rung. A force in this series is a gauged generator; the free
layer has no generator gauged, so it has no force. The statement is not "the force is small" and not "the force is
neglected"; it is "the force is absent", because the generator that would produce it is not gauged.

The distinction is the same one the Origin article draws between an unused invariance and an absent one. The
massless sector's gauge invariance is present and unused; the massive sector's is absent. In both cases the
connection is zero, and in both cases the trajectory is free. The force is not switched off; it is not there.

## The Spin Transport

The spin is parallel-transported along the trajectory. With no field strength, the transport is trivial: the spin
does not precess. The spin is the residual frame, and the frame's third direction is constant along the free
trajectory.

The equation is

$$
u_{\imath}\partial_{\imath} s=0,
$$

where $s$ is the spin vector. The equation is the free one; the interacting equation has a term proportional to the
field strength, and that term is the precession.

The absence of precession is the trajectory's statement of the same fact as the absence of the vertex: there is no
field strength to couple to the spin. The spin is a property of the carrier, and the free layer transports it without
changing it.

## The Quantum Potential

The scalar polar form has a quantum potential:

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Box\sqrt{\rho}}{\sqrt{\rho}}.
$$

The potential is not a force in the gauge sense; it is the term that the polar decomposition produces when the
density is not constant. For a plane wave it vanishes, and the trajectory is the classical straight line. For a
wave packet it is nonzero, and it produces the spreading of the packet.

The quantum potential is the one place where the free trajectory is not a straight line. It is a property of the
scalar carrier and not of the interaction; it survives the de-gauging because it comes from the kinetic term. The
Dirac and vector carriers have their own versions, and in each case the potential is a kinetic effect.

## The Limits

**The non-relativistic limit.** The trajectory is a straight line, and the velocity is constant. The quantum
potential becomes the Bohm potential of the Schrödinger equation.

**The massless limit.** The trajectory is a null geodesic, and the velocity is lightlike. The scalar and vector
carriers have no rest frame, and the trajectory is the light ray.

**The static limit.** The trajectory is a point at rest. The velocity is zero, and the continuity equation is
trivial.

The limits are the case tree's lower branches. Each deletes one term, and each leaves the trajectory free. The
non-relativistic limit deletes the relativistic correction; the massless limit deletes the mass; the static limit
deletes the motion.

## Five Checks

**The velocity check.** Each carrier has the velocity its polar form gives: \(A_\imath/\varrho\), \(ic\,U^{-2}\) and
\(\partial_\imath S/m\). The check is the integral curve.

**The continuity check.** Each carrier has a conserved current, and the continuity equation is the imaginary part of
the free equation. The check is the divergence.

**The connection check.** The connection is zero, so the acceleration is zero. The check is the straight line.

**The spin check.** The spin is parallel-transported and does not precess. The check is the constant frame.

**The limit check.** The non-relativistic, massless and static limits are the straight line, the null geodesic and
the point at rest. The check is the trajectory.

## The Interacting Contrast

The free trajectory is the zero-charge trajectory, and the contrast with the interacting one is the content of the
case.

**The Lorentz force.** In the display the trajectory obeys $m\,\mathrm du_{\imath}/\mathrm d\tau=eF_{\imath\jmath}u_{\jmath}$. In
the free layer the right-hand side is zero, because the charge is zero. The statement is not that the force is small;
it is that the charge that would produce it is not there.

**The spin precession.** In the display the spin obeys the Bargmann–Michel–Telegdi equation, and the field strength
precesses it. In the free layer the precession term is zero, because the field strength is zero.

**The Thomas precession.** In the display the acceleration produces a kinematic precession. In the free layer the
acceleration is zero, so the Thomas term is zero.

The three contrasts are the three faces of the same deletion. The free trajectory is the interacting trajectory with
the charge set to zero, and the set-to-zero is exact.

**The trajectory is the beable of a reading.** The integral curve of the polar velocity is the flow line, and reading it as the definite beable is the pilot-wave reading. The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The guidance is one-way — the curve is a function of the field and the field is not changed by the curve, which is why the free trajectory has no back-reaction — no slicing enters, the velocity being built from the boost, and the reading is exact off the zero-divisor cone. A particle beable and a configuration space are not added. The comparison with the Bohm–Hiley field form is the same form on a different arena: the field form guides a field configuration by the functional current over the functional density on the space of configurations, while this flow line is guided by the pointwise current over the pointwise density $u_{\imath}=j_{\imath}/\rho_{\mathrm{num}}$ at an event. The current-over-density form is shared; the arena is not, and the corpus carries no wave functional over field configurations, so the equality of the two guidances is not established here. See [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Summary

The free trajectory is the integral curve of the polar velocity. The three carriers have three velocities; the
connection is zero, so there is no force and no precession; the quantum potential is the one kinetic correction; the
limits are the straight line, the null geodesic and the point at rest.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\rho,\varrho$ | the scalar and vector densities |
| $S$ | the phase |
| $u_{\imath}$ | the velocity |
| $U$ | the spinor frame |
| $\digamma_{\mathrm{qnt}}$ | the quantum potential |

## Further Reading

- David Bohm, “A Suggested Interpretation of the Quantum Theory in Terms of ‘Hidden’ Variables,” *Physical Review* 85 (1952), for the guidance equation of the scalar case.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the polar reading of the Dirac and vector cases.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for the free equations and their characteristics.
- The internal note *Reducing the Complete Standard Model Density to Its Cases*, for the free-layer branch and its components.
