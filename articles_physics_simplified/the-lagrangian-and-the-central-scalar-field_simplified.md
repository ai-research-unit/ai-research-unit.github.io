# __The Lagrangian and the Central Scalar Field (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-central-scalar-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The real central scalar field is the extremum of $S[\xi]=\int d^4r[-\frac12\sum_{\imath}\frac{\partial\xi}{\partial R_{\imath}}\frac{\partial\xi}{\partial R_{\imath}}-\frac12 4\pi^{2}\nu_m^{2}\xi^{2}+g\rho\xi]$, whose Euler–Lagrange equation is the parent's $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=-g\rho$; the action is the standard real scalar action, and the corpus's contribution is the identification of $\Box_\Phi$ with the norm of the gradient, the componentwise reading of the central operator, and the statement of the boundary.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $\mathbb{B}_\Phi$ the material sector; $\xi$ the single real function with $\tilde\Xi=\xi e_t$ the element it defines; $\tilde\nabla_\Phi=e_t\partial/\partial r_t'+\sum_j\vec e_j\partial/\partial R_j$ and $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ the central d'Alembertian; $\rho$ a prescribed real density, $g$ a real coupling, $\nu_m$ the mass; $\mathrm{Sc}$ the scalar part; $\mathcal L$ the Lagrangian density, $T_{\imath\jmath}$ the stress–energy tensor.

## The Load-Bearing Ideas

### 1. The action, in scalar and element form

The scalar form is $S[\xi]=\int d^4r[-\frac12\sum_{\imath}\partial_{\imath}\xi\partial_{\imath}\xi-\frac12 4\pi^{2}\nu_m^{2}\xi^{2}+g\rho\xi]$; the element form is $S[\tilde\Xi]=\int d^4r[-\frac12\mathrm{Sc}((\tilde\nabla_\Phi\tilde\Xi)^{\natural}\tilde\nabla_\Phi\tilde\Xi)-\frac12 4\pi^{2}\nu_m^{2}\mathrm{Sc}(\tilde\Xi^{\natural}\tilde\Xi)+g\rho\,\mathrm{Sc}(\tilde\Xi)]$, and for $\tilde\Xi=\xi e_t$ each term reduces to the scalar expression. The element form is not an alternative notation: it is the statement that the action is a central element and can be read as a single number in the centre. The reduction is exact and not approximate, because $\Box_\Phi$ is central, acts componentwise, and does not mix the four components — for $\tilde\Xi=\xi e_t$ there is one nonzero component, so the two forms agree exactly. The mass term's sign makes the dispersion relation $k^{2}=4\pi^{2}\nu_m^{2}$ rather than a tachyon; the source term is linear, shifting the minimum without changing the quadratic structure, and its sign is fixed by the requirement that like sources attract. The action has no cubic or quartic term built from the algebra, no derivative coupling (no connection in this sector), and no term of the algebra's own kind; the selection rule is Poincaré invariance and reality, leaving the three terms as the most general of dimension at most four.

### 2. The variation gives one component, one equation

With $\delta\xi$ vanishing at the boundary, $\delta S=\int d^4r\,\delta\xi[\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi\xi-4\pi^{2}\nu_m^{2}\xi+g\rho]=0$, the integration by parts legitimate because $\tilde\nabla_\Phi$ is real and the boundary term vanishes; stationarity for every $\delta\xi$ gives $(\Box_\Phi-4\pi^{2}\nu_m^{2})\xi=-g\rho$. $\Box_\Phi$ is second order in time, so the equation needs the field and its first time derivative as initial data, as any classical wave field does; a first-order action would need one piece of data and would not describe a wave. The sign is checked against the static limit: for a static source the equation reduces to $\nabla^{2}\xi-4\pi^{2}\nu_m^{2}\xi=-g\rho$, whose solution for a point source is the Yukawa profile $-g\,e^{-\nu_mr}/(4\pi r)$, negative for a positive source, as attraction requires. The action's kernel is $\Box_\Phi-4\pi^{2}\nu_m^{2}$, so the propagator is its inverse; the variation gives the equation and the inverse gives the response, two different objects.

### 3. There are no constraints

One real function, one second-order equation, one degree of freedom: no local symmetry, no Gauss law, no constraint surface to restrict the variation. This is worth a section because every other article in the family has a constraint — the Proca field its Lorenz condition, the connections their Gauss laws, the sigma model its unit-norm surface — and the scalar's absence is structural. The canonical momentum is $\pi=\partial\mathcal{L}/\partial\dot\xi=\dot\xi$, and the relation is invertible, so there is no primary constraint and no Dirac bracket.

### 4. The centre acts componentwise

$\Box_\Phi$ is central, so it acts on each of the four components of $\tilde\Xi$ separately and identically: a field with all four components active is four decoupled copies of the scalar, not one interacting system. This is a boundary and not a defect: the family's other sectors need a noncentral operator to couple components — the Proca field strength, the Dirac $\gamma$-insertion, the connection's commutator. What the centre does carry is exact: the mass and the wave operator, hence the classical dynamics, the Green functions and the Yukawa profile. The structure predicts that a real scalar's action needs no constraint, that its degree-of-freedom count is one, and that its quantisation is the simplest in the family — all three true and all three following from centrality.

### 5. Energy–momentum and nothing else

Translation invariance gives $T_{\imath\jmath}=\frac{\partial\xi}{\partial R_{\imath}}\frac{\partial\xi}{\partial R_{\jmath}}-g_{\imath\jmath}\mathcal L$, whose time–time component is $\frac12(\dot\xi^{2}+\sum_j(\partial_j\xi)^{2}+\nu_m^{2}\xi^{2})-g\rho\xi$; the tensor is symmetric by construction, since the field is a single scalar and there is no spin part. There is no vector current: a real field has no phase symmetry, so no $\mathrm{U}(1)$-kind conserved current exists; the charged-scalar article adds the complex structure and gets one, and this one does not. There is no topological current: a single scalar with no winding has no topological charge, unlike the group-valued Skyrme and connection fields. The trace is $\sum_{\imath}\epsilon_{\imath} T_{\imath\imath}=4\pi^{2}\nu_m^{2}\xi^{2}-g\rho\xi$ up to a total derivative, nonzero for a massive field: the classical trace is the mass's measure, and the quantum trace anomaly is another subject. The sector's current content is one tensor — the minimum any relativistic field can have.

### 6. What a quartic would do: a mass that depends on the density

**A self-interaction raises no constraint and no force of a new kind.** The term $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, with $N=\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)$, carries no derivative, so it enters the equation as a coefficient: **a coefficient that depends on the field is not a condition on the field** — it changes the equation and leaves the data free. The count stays at one function, one equation, no Gauss law.

**In the dispersion relation it turns a constant into a function.** For a constant-amplitude wave,

$$\Bigl(\omega^{2}-4\pi^{2}\nu_{\Phi}^{2}\Bigr)\tilde\Xi_{0}=\bigl(4\pi^{2}\nu_m^{2}+\varpi_{\mathrm{cpl}}N\bigr)\tilde\Xi_{0},$$

so the coefficient in the mass's place has become $4\pi^{2}\nu_m^{2}+\varpi_{\mathrm{cpl}}N$: **a denser field is a heavier field**, and not a potential energy between particles, of which there are none.

**The coupling's sign is a stability statement needing no quantisation.** For $\varpi_{\mathrm{cpl}}<0$ the coefficient goes negative once $N>4\pi^{2}\nu_m^{2}/\lvert\varpi_{\mathrm{cpl}}\rvert$. But the shape of that instability differs from a tachyonic mass: a negative $\nu_m^{2}$ makes the vacuum unstable at every amplitude, whereas here the symmetric point **is** a minimum and what fails is a solution of large enough amplitude. **The instability is a ceiling on the amplitude, not a property of the vacuum** — a phase transition in one case, a maximum density in the other. That makes the potential **metastable** rather than tachyonic, and [The Landau Pole, Triviality, and Vacuum Stability](../articles_physics_simplified/the-landau-pole-triviality-and-vacuum-stability_simplified.html) computes the tunnelling out of this same shape.

### 7. What the principle adds and relabels

Adds: the operator's identity, since the action shows the equation's operator is the norm of the gradient, which the equation alone states without explaining; the source's sign, since the attraction of like sources is a statement about the action's sign convention, checkable from the static limit; and the absence of constraints as a structural fact, since the unconstrained variation is what makes the canonical treatment trivial. Relabels: the "central" of the field's name is not a location but the statement that the operator is central and the components decouple; and the scalar's simplicity is not a simplification of the other sectors but a different structure, the difference being the missing noncentral operator. The distinction that matters: the action is unconstrained and the operator is central — every property of this sector follows from those two facts, and every contrast with the rest of the family from their absence elsewhere.

## What the Article Does Not Claim

It does not claim the action as new: it is the standard real scalar action, and what the corpus contributes is the norm identification, the componentwise reading and the boundary statement. It does not supply a spin, a $\mathrm{U}(1)$ charge or an interaction of the algebra's own kind — a quartic term can be written and is not the algebra's. It does not claim that the algebra can produce a scalar self-interaction through a noncentral insertion: whether a $\xi^{4}$ term is the algebra's or an addition is left open. The quartic's *reading* in §6 is not a claim that the theory is well posed with one: integrability, global existence of solutions and a bounded-below energy are properties of the potential that the section does not establish, and the maximum amplitude it names is where the constant-amplitude solution stops being one, not where the field stops existing. It does not claim that the scalar's operator couples components, and it does not treat quantisation. The field is a real function and the source is prescribed data.

## Five-Sentence Summary

1. The action is the standard real scalar action, written equally as a central element, with the operator identified as the norm of the gradient.
2. Its variation gives the parent's equation, checked against the Yukawa profile of a static point source.
3. There are no constraints: one function, one second-order equation, one degree of freedom, and an invertible canonical momentum.
4. The centre acts componentwise, so four active components are four decoupled copies, which is a boundary rather than a defect.
5. The only current is the symmetric energy–momentum tensor, with no vector or topological current and a trace equal to the mass's measure.

## One-Sentence Version

The central scalar field is the standard real scalar action with the biquaternion norm of the gradient as its operator, and its whole structure — no constraint, componentwise action, one current — follows from the centrality of that operator.

## What This Simplification Omits

- The conventions section; the notation table and further reading; the open question's detail and the summary's restatement of the action.

Kept: the claim; the symbol list; both action forms and the exactness of the reduction; the mass and source sign remarks; the selection rule; the variation, initial-data order and Yukawa check; the constraint count and canonical momentum; the componentwise statement and its contrasts; the stress tensor, its time–time component, the absent currents and the trace; what the permitted quartic does — a mass coefficient $4\pi^{2}\nu_m^{2}+\varpi_{\mathrm{cpl}}N$, the ceiling $N=4\pi^{2}\nu_m^{2}/\lvert\varpi_{\mathrm{cpl}}\rvert$, and the instability as a maximum amplitude rather than a phase transition; the adds-and-relabels distinction; every non-claim.
