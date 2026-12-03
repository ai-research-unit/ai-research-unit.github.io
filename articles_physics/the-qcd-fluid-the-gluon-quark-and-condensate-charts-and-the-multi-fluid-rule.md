# __The QCD Fluid: The Gluon, Quark and Condensate Charts, and the Multi-Fluid Rule__

----> <a href="../articles_physics_simplified/the-qcd-fluid-the-gluon-quark-and-condensate-charts-and-the-multi-fluid-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** The element-to-fluid construction, applied to the three carriers of this category, produces three
charts and one rule for coupling them. The gluon chart is a vector fluid with a compressibility; the quark chart is a
Dirac fluid with a frame and no torque from the colour connection; the condensate chart is the block the group supplies,
with its densities and vorticities. The rule is that the three are coupled through one connection and are not
superposed.

**What "first-quantised" means here.** The single-particle reading: one chart per carrier, no occupation numbers, no
second quantisation. This is the fluid limit of the classical density, and it is the state the thermodynamic article
starts from. A reader who expects a plasma at this stage has skipped an article.

**Why the category has this section at all.** Because the architecture has it, and because the strong sector's fluid is
the one place where the colour connection does something visible: it transports the colour charge of a fluid element
without exerting a torque on its frame. That asymmetry — connection without rotation — is what distinguishes this fluid
from the electromagnetic one, and it is worth a chart.

## The Construction, in One Paragraph

The element $Q=q_\imath e_\imath$ is written in polar form, $Q=\sqrt\rho\,U$ with $U$ a unit element; the derivatives of
$\rho$ and of $U$ are separated; the density is rewritten in terms of $\rho$, the four-velocity read from $U$'s
derivatives, and the connection; and the result is a set of conservation laws for a fluid with three currents — energy,
momentum and charge. The construction is the same for every carrier, and what differs is the charge the connection
couples to.

## The Gluon Chart

**The currents.** Three: the energy current, the momentum current, and the colour current. The first two are the
energy-momentum tensor's rows; the third is $j_{a,\imath}=-f_{abc}\sum_\jmath G_{b,\jmath}G_{c,\imath\jmath}$, the
gluon's own colour current, which is nonzero because the gluon carries the adjoint.

**The compressibility.** The gluon fluid has one, because the curvature square is not conformally invariant at the
level of the trace: $\Theta^\imath_\imath=(\beta_{g_s}/2g_s)\sum GG$ is nonzero and the fluid is therefore not
conformally invariant even when the classical density is traceless. This is the fluid's reading of the trace anomaly.

**The Proca limit.** A mass term would add a constraint that fixes the density and removes one degree of freedom; the
gluon has no such term, so the fluid has two transverse modes and no longitudinal one. The statement "the gluon is
massless" is, in the fluid language, the statement that the compressibility is not stiffened by a mass.

**The colour charge's transport.** The colour current is covariantly conserved, not conserved: the fluid element's
colour changes as it moves, by precession in the adjoint. That precession is the subject of the force-on-a-trajectory
section, and the fluid chart is its Eulerian form.

## The Quark Chart

**The frame.** A Dirac fluid has a frame — a four-velocity and a spin — and the frame's transport is governed by the
spin connection, not by the colour connection. The colour connection acts on the triplet index carried by the density
and leaves the frame alone.

**No torque from the colour connection.** This is the structural point of the article, and it is a statement about
the *connection*, not about the field. The connection parallel-transports the colour index — it rotates the element's
charge in the adjoint — and it does that without touching the element's spacetime frame, which the spin connection
transports. The *curvature* is a different matter: $G_{a,\imath\jmath}$ accelerates the element exactly as the Lorentz
force does, by $\mathrm dp_\imath/\mathrm d\tau=g_sQ_aG_{a,\imath\jmath}u^\jmath$, so a coloured element's
trajectory is bent. What has no electromagnetic counterpart is that the charge the force acts on is itself moving: it
is a Lorentz force with a precessing charge, which is the Wong equation of the next section.

**The consequence for the equations.** The quark chart's momentum equation carries the colour current as a source,
$D_\imath T^{\imath\jmath}=g_s\sum_aG_{a,\jmath\imath}j_{a,\imath}$, and that current is itself not conserved but
covariantly conserved. So the colour field enters the spacetime equations twice: through the energy-momentum it carries
and through the force it exerts on a coloured current. What it does *not* do is rotate the element's frame, and that is
the exact sense in which the chart's spin is untorqued.

**The chiral structure.** The massless quark chart has separate left and right chiral densities, and the mass term
couples them. In the fluid language the quark mass is what makes the two chiral fluids one, and the chiral limit is the
case in which they decouple.

## The Condensate Chart

**What the chart is.** The block the group supplies: the colour-space density matrix built from the quark bilinear,
with its diagonal read as three densities — one per colour — and its off-diagonal read as the vorticities of the
colour flow.

**The counts.** Three densities, one per colour; eight vorticities, one per generator; and six constraints — the
off-block components of the parent's four-by-four condensate, frozen when the chart is restricted to the three-by-three
block, so the six are the restriction's price and not a quotient of the adjoint. The three numbers are $N_c$,
$N_c^2-1$ and $2N_c$ read at $N_c=3$: the counts are the group's, and the group is imported. The block fluid in full is
[The $\mathrm{SU}(3)$ Block Fluid of the Chiral Condensate](the-su3-block-fluid-of-the-chiral-condensate-three-densities-eight-vorticities-and-six-constraints.html).

**What the chart is for.** It is the fluid reading of the condensate: a background whose gradients cost energy, whose
vorticity is the topological charge's density, and whose stiffness is the chiral Lagrangian's leading term. It is the
chart that connects this section to the effective-theory one.

## The Multi-Fluid Rule

**The rule.** The three charts are coupled through one connection — the same $G_{a,\imath}$ appears in all three — and
they are not superposed. Superposition would be the statement that the total current is the sum of three independent
currents; the rule says that the equations are coupled, that the coupling is the connection, and that the sum is only
valid in the limit where the coupling is negligible.

**The equilibrium limit.** When the three charts share a four-velocity and a temperature, the system is one fluid, and
the multi-fluid equations reduce to the single-fluid ones. This is the limit the thermodynamic article takes, and it is
a limit and not an identity.

**Why the rule matters.** Because the naive alternative — add the three stress tensors — is wrong in a way that is
invisible at leading order and visible at the first correction: the cross terms are the interaction energy, and in a
confining theory they are not small.

## What This Article Does Not Do

It does not close the system. Closure requires an equation of state, and the equation of state is the next article's.
It does not quantise: the occupation numbers are absent by construction, and the thermal state that supplies them is a
trace over the Fock space of the promotion. And it does not compute anything about a real plasma: the numbers in the
thermodynamic article are the lattice's and are quoted, not derived.

## Summary

Three charts — gluon, quark, condensate — and one rule: coupled through one connection, not superposed. The gluon chart
has a compressibility fixed by the trace anomaly and two transverse modes; the quark chart has a frame that the colour
connection does not rotate; the condensate chart carries the group's densities and vorticities. The equilibrium limit
is the single fluid, and the closure is the next section's.

## Further Reading

- [The Electrodynamic Fluid: Three Charts and the Multi-Fluid Rule](the-electrodynamic-fluid-three-charts-and-the-multi-fluid-rule.html) — the same construction where the connection does rotate the flow.
- [The Strong Force on a Trajectory: The Chromatic Wong Equation and the Precession of Colour](the-strong-force-on-a-trajectory-the-chromatic-wong-equation-and-the-precession-of-colour.html) — the colour precession in Lagrangian form.
- [The $\mathrm{SU}(3)$ Block Fluid of the Chiral Condensate: Three Densities, Eight Vorticities and Six Constraints](the-su3-block-fluid-of-the-chiral-condensate-three-densities-eight-vorticities-and-six-constraints.html) — the third chart worked out in full.
- [The Chiral Condensate and Dynamical Symmetry Breaking in Biquaternionic Form](the-chiral-condensate-and-dynamical-symmetry-breaking-in-biquaternionic-form.html) — the condensate the third chart reads.
- [The Trace Anomaly: The Same Coefficient Read as a Quantum Trace](the-trace-anomaly-the-same-coefficient-read-as-a-quantum-trace.html) — why the gluon fluid has a compressibility.
- [The QCD Thermodynamics: The Quark–Gluon Plasma, the Confinement Transition, and the Equation of State](the-qcd-thermodynamics-the-quark-gluon-plasma-the-confinement-transition-and-the-equation-of-state.html) — the closure of this system.
