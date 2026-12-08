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

The element $Q=q_{\imath} e_{\imath}$ is written in polar form, $Q=\sqrt\rho\,U$ with $U$ a unit element; the derivatives of
$\rho$ and of $U$ are separated; the density is rewritten in terms of $\rho$, the four-velocity read from $U$'s
derivatives, and the connection; and the result is a set of conservation laws for a fluid with three currents — energy,
momentum and charge. The construction is the same for every carrier, and what differs is the charge the connection
couples to.

## The Gluon Chart

**The currents.** Three: the energy current, the momentum current, and the colour current. The first two are the
energy-momentum tensor's rows; the third is $j_{a,\imath}=-f_{abc}\sum_{\jmath} G_{b,\jmath}G_{c,\imath\jmath}$, the
gluon's own colour current, which is nonzero because the gluon carries the adjoint.

**The compressibility.** The gluon fluid has one, because the curvature square is not conformally invariant at the
level of the trace: $\Theta^{\imath}_{\imath}=(\beta_{g_s}/2g_s)\sum GG$ is nonzero and the fluid is therefore not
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
force does, by $\mathrm dp_{\imath}/\mathrm d\tau=g_sQ_aG_{a,\imath\jmath}u^{\jmath}$, so a coloured element's
trajectory is bent. What has no electromagnetic counterpart is that the charge the force acts on is itself moving: it
is a Lorentz force with a precessing charge, which is the Wong equation of the next section.

**The consequence for the equations.** The quark chart's momentum equation carries the colour current as a source,
$D_{\imath} T^{\imath\jmath}=g_s\sum_aG_{a,\jmath\imath}j_{a,\imath}$, and that current is itself not conserved but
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

## The Element-to-Fluid Construction, Applied

**The rule.** One chart per carrier: the conserved currents of the single-particle theory become the fluid's fluxes,
and the fluid's variables are the chart's densities and flows. The construction is first-quantised, so there is no
occupation number and no statistics; the fluid is a description of a single element's possible motions, made
thermodynamic by a closure in the next article.

**The three carriers, and their charts.** The gluon gives a vector chart with an energy current, a momentum current and
a colour current; the quark gives a spinor chart with a particle current and a spin; the condensate gives a
colour-space matrix chart whose diagonal is three densities and whose off-diagonal is a set of vorticities.

**What the construction assumes.** That the currents are the Noether currents of the density, that they are conserved
(or covariantly conserved), and that the fluid's variables are local functions of them. The assumptions are the
standard ones and the category states them once rather than at each chart.

**What the construction does not assume.** An equation of state. The chart is a kinematic object; the closure is what
makes it a substance, and the closure is supplied separately.

**Why three charts and not one.** Because the three carriers have different currents: the gluon's is a vector with a
colour index, the quark's is a spinor bilinear, and the condensate's is a matrix. A single chart would have to carry all
three index structures, and the multi-fluid rule is the statement that the three are coupled rather than unified.

**What a chart is worth.** It is the classical description of a carrier's flow, and it is the object the thermodynamic
article closes. Its equations are the conservation laws; its content is the index structure; its usefulness is that the
index structure is exactly the colour's.

## The Gluon Chart, Written

**The currents.** The energy-momentum tensor

$$
T_{\imath\jmath}=\sum_{a,\varkappa}G_{a,\imath\varkappa}G_{a,\jmath\varkappa}
-\tfrac14\eta_{\imath\jmath}\sum_{a,\varkappa\lambda}G_{a,\varkappa\lambda}G_{a,\varkappa\lambda},
$$

and the colour current $J_{a,\imath}=g_sf_{abc}G_{b,\jmath}G_{c,\jmath\imath}$ carried by the field itself.

**The conservation law.** $\partial_{\imath} T_{\imath\jmath}=g_s\sum_aG_{a,\imath\jmath}j_{a,\imath}$, with $j$ the quark
current: the gluon chart's energy-momentum is not conserved alone, and the exchange is with the quark chart.

**The colour current's conservation.** $\partial_{\imath} J_{a,\imath}+g_sf_{abc}G_{b,\imath}J_{c,\imath}=0$: covariantly
conserved and not conserved, which is the fluid restatement of the field-equation article's statement.

**The trace.** $T^{\imath}_{\imath}=-\tfrac14G^2$ at the classical level, which is nonzero for a general configuration and
vanishes for a plane wave. The gluon chart is therefore not conformally invariant configuration by configuration, and
its equation of state has a trace anomaly term.

**The compressibility.** The chart has one because the trace is nonzero: a change of density costs energy in a way a
conformal fluid's would not. The compressibility's value is the closure's, and the thermodynamic article states where
it comes from.

**What the chart says about a single gluon.** Nothing directly: a single gluon is a quantum of the field and the chart
is a fluid description of a configuration. The chart's variables are the field's, coarse-grained, and the coarse-graining
is the chart's definition.

## The Quark Chart, Written

**The currents.** The particle current $j_{\imath}=i\bar q\,\vec e_{\imath}\,q\,\vec e_{\mathrm{spt}(\imath)}$, the axial current
$j^5_{\imath}=\bar q\,e_{\imath}q\,\vec e_z\vec e_{\mathrm{spt}(\imath)}$, and the energy-momentum tensor
$T_{\imath\jmath}=-\tfrac{1}{4}\bar q(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\overleftrightarrow{D}_{\jmath}+iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}} \overleftrightarrow{D}_{\imath})q$.

**The frame.** A Dirac fluid has a four-velocity and a spin, and the spin's transport is governed by the
Bargmann–Michel–Telegdi equation in the abelian case. The category's statement is that the colour connection does not
add a torque to the spin: the spin's precession is the electromagnetic one, and the colour only transports the momentum.

**Why no colour torque.** Because the colour acts on the triplet index and the spin acts on the spinor index, and the
two commute. The statement is the algebraic fact that $\Sigma_{\imath\jmath}$ and $T_a$ act on different factors of the
tensor product, and it is the chart's structural point.

**The chiral structure.** The massless chart has separate left and right densities, and the mass couples them. The
axial current's anomaly is the statement that the two densities are not separately conserved even when the mass
vanishes, and the chart's equations carry the anomaly term.

**The pressure.** A free Dirac fluid has $p=\tfrac13\rho$ at zero mass, the conformal value. The interaction changes it,
and the change is the closure's.

**What the chart inherits from the field equation.** The covariant derivative in the currents, hence the coupling to
the gluon chart. The chart's momentum equation has the colour current as a source, which is the multi-fluid rule's
first instance.

## The Condensate Chart, Counted

**What the chart is.** The $3\times3$ colour-space density matrix built from the quark bilinear
$\langle\bar q_iq_j\rangle$, decomposed into a singlet piece and an octet piece,
$\langle\bar q_iq_j\rangle=\tfrac13\delta_{ij}\langle\bar qq\rangle+\tfrac12\langle\bar q T_{a,ij}q\rangle T_a$.

**The three densities.** The diagonal of the matrix, one per colour. They are not independent: the singlet piece is
their sum and the octet pieces are their differences, so the matrix has nine entries and the physical content is the
singlet plus the octet's eight.

**The eight vorticities.** The off-diagonal entries, one per generator, read as the rotational parts of the colour
flow. The name is the fluid's: a vorticity is the antisymmetric part of a flow's gradient, and the octet's components
are the corresponding colour-space rotations.

**The six constraints.** The chart is the restriction of the parent's block to the $3\times3$ block, and the
restriction persists only if the off-block source vanishes. The six equations $J_{\mathrm{ofb}}=0$ are the price, and
they constrain the source rather than the flow.

**Why six and not eight.** Because the off-block directions of the $4\times4$ parent are six real dimensions in the
relevant decomposition, and the constraint count is the dimension of the source's off-block part. The count is a
statement about the enlarged carrier's decomposition and it is derived in the block-fluid article.

**What the chart is for.** It is the fluid reading of the condensate: a background whose gradients cost energy, whose
densities are the order parameters, and whose vorticities are the colour orientations. The chiral transition is the
chart's disappearance, and the thermodynamic article describes it as such.

**The price, stated once.** Where the quark source populates the off-block direction, the chart is a parametrisation
and not a solution. The category says so in the block-fluid article and repeats it here, because the chart is used in
the thermodynamics and a reader should know its standing.

## The Multi-Fluid Rule, and Why Superposition Fails

**The rule.** The three charts share one connection. The same $G_{a,\imath}$ appears in the gluon's currents, the
quark's covariant derivative and the condensate's covariant derivative, so the charts are coupled through the
connection and not through a potential.

**Why adding the stress tensors is wrong.** Because the sum of three conserved tensors is conserved only if the three
are separately conserved. The gluon's is not, the quark's is not, and the exchange terms cancel only when the equations
are solved together. The sum is a conserved total and the individual pieces are not, which is exactly the structure the
field-equation article's covariant conservation states.

**The total current.** $\partial_{\imath}\bigl(T^{\text{gluon}}+T^{\text{quark}}+T^{\text{condensate}}\bigr)_{\imath \jmath}=0$,
with the exchange terms cancelling pairwise. The statement is the energy-momentum conservation of the
coupled system and it is the multi-fluid rule's content.

**The equilibrium limit.** When the three charts share a four-velocity and a temperature, the system is one fluid with
an effective equation of state. The limit is the thermodynamic article's starting point and it is exact only when the
exchange terms vanish.

**Why superposition fails even for small couplings.** Because the coupling's presence changes the conserved quantities:
the gluon's colour current is covariantly conserved, and a covariantly conserved current's integral over a volume is not
constant unless the connection's contribution is included. The failure is structural and not a matter of the coupling's
size.

**What the rule buys.** A consistent set of equations for the three charts, and a statement of what "one fluid" means
when it is true. The article's value is in the second: a reader who knows when the charts unify knows when the
thermodynamic description applies.

## Checks

**The current count.** Gluon: two (energy-momentum and colour). Quark: three (vector, axial, energy-momentum).
Condensate: one matrix. The counts are the charts' definitions and they are the article's first table.

**The conservation check.** $\partial_{\imath} T_{\imath\jmath}=g_sG_{\imath\jmath}j_{\imath}$ for the gluon, with the
opposite sign in the quark's equation, so the total is conserved. The check is the pairwise cancellation.

**The trace check.** $T^{\imath}_{\imath}=-\tfrac14G^2$ classically and $(\beta/2g_s)G^2$ at the quantum level. The
difference is the anomaly, and both expressions are used in the thermodynamic article.

**The index check.** The gluon's colour current carries an adjoint index and a spacetime index; the quark's carries a
spacetime index only; the condensate's carries two triplet indices. The three charts' index structures are different,
which is why the multi-fluid rule is a coupling and not a unification.

**The constraint check.** Three densities, eight vorticities, six constraints: $3+8-6=5$ independent variables per
element, matching the block's $3\times3$ Hermitian matrix's nine entries minus the four off-diagonal constraint
directions counted twice. The arithmetic is the block-fluid article's.

**The consistency check with the field equation.** The gluon chart's colour current is the field equation's source, and
its covariant conservation is the field equation's Bianchi identity. The two articles' statements agree. What the slot
carries is therefore a colour charge and not the fluid's density, and its ordinary divergence is not zero: the continuity
equation here is an identity of the field equation's structure, which is the ladder's third degradation reached by gauging.

**The consistency check with the thermodynamics.** The closure the thermodynamic article supplies is the equation of
state this article's charts lack, and the two articles' variables are the same. A reader should be able to move from one
to the other without changing notation, and the notation tables are written to make that possible.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $T_{\imath\jmath}$ | energy-momentum tensor |
| $j_{a,\imath}$ | colour current |
| $j^5_{\imath}$ | axial current |
| $G_{a,\imath\jmath}$ | field strength |
| $\langle\bar q_iq_j\rangle$ | the condensate matrix |
| $J_{\mathrm{ofb}}$ | off-block source |
| $T_a$ | generators |
| $f_{abc}$ | structure constants |
| $\rho$, $p$ | density and pressure |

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
