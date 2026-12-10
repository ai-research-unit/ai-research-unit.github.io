# __Five Steps from a Lagrangian to Fluid Equations: A Derivation Common to Scalar, Spinor, Vector and Matrix Fields (simplified)__

----> <a href="../articles_physics/five-steps-from-a-lagrangian-to-fluid-equations.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The five fluid readings — Schrödinger, Klein–Gordon, Dirac, Proca, $\mathrm{SU}(4)$ — are one derivation, not five that resemble one another: the same five steps, in the same order, produce the fluid equations at every rung, and the differences between rungs sit in exactly one of the five steps and nowhere else; the skeleton was extracted from five finished articles written independently, so a sixth derivation that walks it is evidence for it rather than an application.

## The Load-Bearing Ideas

### 1. The five steps, each with what it supplies

| step | the claim | what it supplies |
|---|---|---|
| S1 | the action is a pairing of logarithmic derivatives against itself, plus one algebraic term | the two terms every slot is read from |
| S2 | the polar word factorises the field into real parameters, bijectively on the invertibles | the coordinates |
| S3 | the parts of the logarithmic derivative have distinct algebraic types and the pairing is diagonal on them; one variation per coordinate fills one slot per type | the slots |
| S4 | the phase and frame enter only through derivatives, so their equations are one order lower and leave a derivative available; the acceleration law is manufactured, never varied | the force term |
| S5 | whether the fluid's velocity is a section of the base's tangent bundle decides whether S4 yields a force law or a momentum balance | the sorting |

Two of these a reader will not have seen stated. S3 is usually compressed into "the polar substitution" and is really two statements — one about the action (the pairing does not mix types, S3a) and one about the variation (the type of a term decides which slot its equation fills, S3b). S4 is usually not stated at all, performed without comment at the scalar rungs: "Euler is not varied, it is differentiated" is treated as a remark rather than a step; it is a step, it is why a force exists at every rung, and its content is that the second derivative of the fast coordinate lives in the force slot and nowhere else.

### 2. S1 — two terms, and the logarithm is the mechanism

$$
S=\int d^{4}r\;\Bigl[\;\kappa\,\bigl\langle\textstyle\sum_{\imath}\mathcal A_{\imath}\mathcal A_{\imath}\bigr\rangle_{\natural}-V(\tilde\Xi)\Bigr],
$$

with $d^{4}r=d^{4}x=d^{4}r_{\Phi}$ the older measure (the frame article's normalisation is in the measure), $\mathcal A_{\imath}=\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi$ (the logarithmic derivative, one algebra element per direction), $\kappa$ a constant carrying units and sign, $V$ a scalar function of the field, and $\langle\cdot\rangle_{\natural}$ the scalar pairing the action integrates. The display is schematic in two respects that do not change the structure: the sum carries the metric's signs, and at the matrix rung the pairing is a trace.

The kinetic term is built from $\mathcal A_{\imath}$ and not from $\partial_{\imath}\tilde\Xi$, and that is the whole mechanism. A kinetic term $\langle\sum_{\imath}\partial_{\imath}\tilde\Xi\,\partial_{\imath}\tilde\Xi\rangle_{\natural}$ is invariant only under *global* multiplication by a constant element; the logarithmic form is invariant under $\tilde\Xi\mapsto\tilde\Xi\tilde G$ for any constant invertible $\tilde G$, because a right multiplication leaves $\mathcal A_{\imath}$ unchanged — the logarithm is what makes the internal frame a coordinate the fluid can carry rather than a fixed gauge choice. The algebraic term is a function of the invariants alone, and it is where the pressure comes from (the only term that is not a derivative) and where a mass comes from (quadratic in the field, no derivative). A derivation needing a third term is a different construction — the dissipative block has no action because a dissipative term is not the variation of anything, and that exclusion is a feature of the skeleton's boundary.

### 3. S2 — the word is a bijection, and the bijection is the requirement

At the spinor rung,

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm{r}},
$$

with $\varrho>0$ the scale, $\theta_{\mathrm{pha}}$ the phase, $\tilde U_{\Psi,\mathrm{b}}$ a Hermitian positive unit element carrying a rapidity and a real unit axis, and $\tilde u_{\mathrm{r}}$ a real unit quaternion carrying an angle and a real unit axis. The four factors are the four types of the algebra:

| type | dimension | what it is | the word's factor |
|---|---|---|---|
| real central | $1$ | the real line $\mathbb{R}e_t$ | the scale $\varrho$ |
| central imaginary | $1$ | the line $\mathbb{R}(ie_t)$ | the phase $e^{i\theta_{\mathrm{pha}}}$ |
| Hermitian traceless | $3$ | the boost's space | the boost $\tilde U_{\Psi,\mathrm{b}}$ |
| real traceless | $3$ | the rotor's space | the rotor $\tilde u_{\mathrm{r}}$ |

$1+1+3+3=8$ is the real dimension of $\mathbb{B}$: the parameters and the data have the same count, and the bijection (phase mod $2\pi$, rotor angle mod $4\pi$) turns the count into an identification. The matrix rung's word is the same word one group up: $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$, four eigenvalues and a twelve-parameter frame, $4+12=16$ against a Hermitian matrix's sixteen real components — the redundancy being $\mathrm{U}(1)^{4}$, the subgroup commuting with $P$.

Where the bijection fails, and the failure is part of the definition — three loci, one phenomenon at three rungs, because the word's map ceases to be a bijection in each: the zero-divisor cone $N(\tilde\Xi)=0$ (no polar decomposition, no density); the nodal set $\varrho=0$ (phase undefined, velocity divergent); the crossings $\rho_{k}=\rho_{l}$ (the pair's guidance entry is $0/0$). The fluid chart is a chart, and a chart has a singular locus; the field equations survive where the chart does not.

S2 supplies two things nothing else does: the coordinates (nothing to vary until the word exists), and the order separation — the word puts the phase and frame one order below the scale, and that spare derivative is what the force will be made of.

### 4. S3 — types decide slots, not a substitution

S3a. Differentiating and multiplying by $\tilde\Xi^{-1}$,

$$
\mathcal A_{\imath}=\underbrace{\partial_{\imath}\ln\varrho}_{\text{real central}}+\underbrace{i\partial_{\imath}\theta_{\mathrm{pha}}}_{\text{central imaginary}}+\underbrace{\tilde U_{\Psi,\mathrm{b}}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm{b}}}_{\text{Hermitian traceless}}+\underbrace{\tilde u_{\mathrm{r}}^{-1}\partial_{\imath}\tilde u_{\mathrm{r}}}_{\text{real traceless}},
$$

the four parts lying in four invariant subspaces. The scalar pairing is diagonal on them, so the kinetic term is four independent squares with no cross term — not an algebraic accident: the pairing returns a central element, the types are distinct subspaces, and a scalar pairing of two elements of different types vanishes identically. The action is four theories that share a field. A pairing that mixed types would put a kinetic coupling in and destroy the slot assignment.

S3b. Varying one coordinate gives one equation inheriting the type of the term the coordinate appears in:

| coordinate | its type | its equation's type | the slot it fills |
|---|---|---|---|
| $\varrho$ | real central | a real scalar, second order | the density's transport |
| $\theta_{\mathrm{pha}}$ | central imaginary | a divergence, first order | continuity |
| $\tilde U_{\Psi,\mathrm{b}}$ | Hermitian traceless | a vector-valued transport | the boost's transport |
| $\tilde u_{\mathrm{r}}$ | real traceless | a vector-valued transport | the rotor's transport |

No rung can produce a spin equation from a scalar action, because the type is not there to vary — the slot list is a function of the type list. The honesty: the map is not onto the six slots — two are coordinate equations at the gradient rungs (continuity and the density's transport) and the other four are read from the same two terms; S3b assigns the slots that *can* be coordinate equations and says of the others that they are read. At the matrix rung the frame's variation gives $\Omega_{\imath,kl}=M_{kl}/q_{kl}$, algebraic rather than a divergence, because the frame enters through a first-order covariant derivative — same type, different shape, the one place S3b's output does not resemble its siblings'.

### 5. S4 — the acceleration law is manufactured, not varied

Three parts. First, the word separates the coordinates by order: the scale appears undifferentiated in the algebraic term, so its variation carries $\partial V/\partial\varrho$ and its equation has the field equation's order; the phase appears only as $\partial_{\imath}\theta_{\mathrm{pha}}$, so its variation is the vanishing of a divergence, one order lower; the frame appears only as $\tilde U^{-1}\partial_{\imath}\tilde U$, also one order lower. Second, the rung therefore carries a first-order relation defining the velocity — the guidance equation $\partial_{\imath}S=m v_{\imath}$ at the scalar rungs, $\Omega_{\imath,kl}=M_{kl}/q_{kl}$ at the matrix rung — and a first-order defining relation leaves exactly one derivative available. Third, the acceleration law is obtained from a coordinate's equation rather than varied: Euler is not varied, it is differentiated; differentiating the guidance relation consumes the available derivative and relates the velocity's own derivative to the other terms, which is what a force is. Continuity has only first derivatives, the quantum Hamilton–Jacobi equation has only first derivatives of the phase, and the second derivative of the phase appears nowhere else in the system.

The honesty about the frame rungs: at Proca and Dirac the frame's equation is already second order and the fluid's acceleration law is its component *transverse to the flow* — a projection. So the general statement is "manufacture from a coordinate's equation": a differentiation where the velocity is a gradient, a projection where it is a direction, a derivative of the algebraic guidance relation at the matrix rung. Three kinds of term come out and are not interchangeable: the genuine second derivative (the acceleration), the transport of the quantity carried, and a product-rule term from both varying — at the scalar rungs $\partial_{t'}\vec v$, $(\vec v\cdot\vec\nabla)\vec v$, and the gradient of the quantum potential; the product-rule term is never the force term. S4 adds no physics — the manufactured equation follows from one already in the rung — it changes the reading and supplies the *location*. At the matrix rung it manufactures a balance, because $\Omega_{\imath}$ is internal and no material derivative means no worldline and no $F=ma$; that is the manufacturing reporting a fact about the rung, which is S5's subject.

### 6. S5 — where the velocity lives sorts the output

The question is one line: is the fluid's velocity a section of the base's own tangent bundle? The base is the material sector $\mathbb{B}_{\Phi}$ at every rung; the fibre is what changes.

| rung | the velocity | in the base, or on it? | what S4 produces |
|---|---|---|---|
| Schrödinger, Klein–Gordon | $\vec\nabla_{\Phi}S/m$, $\partial_{\imath}S/m$: a gradient | in | a force law, by differentiating the transport |
| Dirac, Proca | $ic\tilde U_{\Psi,\mathrm{b}}^{-2}$; $A_{\imath}/\varrho$: a direction | in | a force law, by projecting the frame's equation |
| $\mathrm{SU}(4)$ | $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}\in\mathfrak{u}(4)$ | on | a momentum balance, no material derivative |

Why the internal case cannot produce a law: a force law is an equation for a trajectory's acceleration, and a trajectory needs a tangent vector that is an element of the base at each point plus a derivative along it; $\Omega_{\imath}$'s values are in $\mathfrak{u}(4)$ and its "derivative along the flow" is a covariant derivative on the *fibre*, so the object playing the role of $\sum_{\imath}\varepsilon_{\imath}v_{\imath}\partial_{\imath}$ does not exist — the equation is a balance among fibre-valued objects, relating a momentum's divergence to a curvature. The discriminator is not "abelian versus non-abelian": a non-abelian *base-valued* velocity (a charged fluid with an $\mathrm{SU}(2)$ charge) has a material derivative and obeys Wong's equations, a force law with a non-abelian charge, while an internal $\mathrm{U}(1)$ velocity would have none. Where the velocity lives, not which group it takes values in.

### 7. Five steps on five fields, and the protocol's failures

|  | Schrödinger | Klein–Gordon | Dirac | Proca | $\mathrm{SU}(4)$ |
|---|---|---|---|---|---|
| S1 | first order in time, kinetic $+\tfrac{h^{2}}{8\pi^{2}m}\lvert\nabla\tilde\Xi\rvert^{2}$, potential $V$ | second order, kinetic $+$ mass | first order, the Dirac kinetic term with the bispinor ideal | second order, kinetic $+\tfrac12m^{2}A^{2}$ | second order, $\mathrm{Tr}(D_{\imath}PD_{\imath}P)$ plus the eigenvalue potential |
| S2 | $\varrho e^{i\theta}\varepsilon e_t$, $2+1$ data | same | $\varrho e^{i\theta}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm{r}}$, $1+1+3+3$ | $\varepsilon i\varrho\tilde U_{\Psi,\mathrm{b}}$ | $U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$, $4+12$ |
| S3 | real central, central imaginary | same | four types | real central, Hermitian traceless | four eigenvalues, frame's twelve |
| S4 | phase first order, scale second | phase first order, scale second | phase first order, frame's | frame first order, scale second | frame's guidance algebraic, density second |
| S5 | gradient, in | four-gradient, in | direction, in | direction, in | internal, on |
| output | Euler with the quantum force | Euler with $\gamma^{-1}$ | the spin fluid's acceleration | Euler, projected | the momentum balance |

The skeleton is the rows; the declension is the column. A new Lagrangian is a new column, and whether it is a fluid is whether its column can be filled. The two ends are the hard cases for opposite reasons: Schrödinger's action is first order, so its Hessian vanishes and S4's language must be the kinetic matrix; $\mathrm{SU}(4)$'s velocity is internal, so S5 sends it to a balance. In the middle, Klein–Gordon's $\gamma^{-1}$ is the rung's signature (the velocity's magnitude is not free, so the acceleration carries the constraint's price), Dirac's rotor transport is the spin's equation and is a transport not an acceleration, and Proca's projection is why its Euler equation is two of the frame's components and not all four.

Five questions, five failure modes. S1: is the action a pairing plus one algebraic term? (fails when there is no action — the dissipative block, whose Israel–Stewart equations no Lagrangian produces). S2: is the field invertible and the word a bijection? (fails for a pure spinor, $\varrho=0$ identically, and for a constrained field). S3: are the parts of distinct types and unmixed? (fails for any term with two derivatives and two types in it — a mixed Chern–Simons, a non-minimal coupling, a Pauli term with arbitrary coefficient — which puts a cross term in the kinetic energy). S4: is a derivative available? (fails when every coordinate's equation is the field equation's order — a set of coupled wave equations wearing a fluid's names, and the failure that looks like success). S5 is a branch, not a pass-or-fail: a rung reporting "internal" has not failed, it has produced a balance, which is what its physics is.

Two ways a rung can be ill-defined, and only one is S4's: for want of order (S4 detects it) and for want of rank — the highest-derivative form must be nondegenerate on the physical subspace; the Dirac rung's four vanishing momenta are the example of a rung that passes the count and fails the rank, and the skeleton's five steps do not include the rank test, which the criterion article owns.

### 8. The classical layer, and the three equivalences kept separate

An ordinary fluid is the skeleton's degenerate case: the element has $8=1+1+3+3$ data; a general fluid $5$ ($\rho_{\mathrm{num}}$, $\vec v$, $s_{\mathrm{spc}}$); a barotropic fluid $4$ (no independent entropy, removed by the law of state); a barotropic irrotational fluid $2$ ($\rho_{\mathrm{num}}$ and a potential, the vorticity removed). S2 closes at the top rung and the bottom rung and at no rung in between: at the top $8$ against $5$, a map onto five of the eight; at the bottom $2=2$ exactly. So the fluid of a field is barotropic and irrotational by construction — one phase, its gradient for the velocity, no second thermodynamic datum anywhere in the algebra. The three data that do not survive are each removed by a named structure, not by counting: the velocity's excess is the vorticity (restoring it needs three Clebsch functions, a condition on the flow's *rank*), the entropy is a second thermal coordinate the algebra does not carry, and the pressure is a *term* rather than a datum. At the classical layer each step takes a limiting form: S1 fails for the viscous fluid (dissipation has a fixed sign under time reversal), S2 closes only at the bottom, S3 has nothing to do (no type decomposition), S4 has no spare derivative (the acceleration law is the *definition* of the material derivative, which is why the classical fluid has Euler and no wave equation), and S5 is answered before it is asked (a classical velocity is a base vector).

| question | the answer | why it matters |
|---|---|---|
| same content? | yes: the bijection means the same solution set | S2's bijection is what makes the chart lossless |
| same warrant? | no: a fluid equation is a coordinate's Euler–Lagrange equation; the equation route's output is a combination | S3b's slot assignment is what the criterion grades |
| same domain? | no: the bijection holds on the invertibles only | S2's failure table is the chart's boundary |

Same solutions, different warrant, smaller domain — and a derivation confusing them claims either too much (a new theory) or too little (only a rewriting).

## What the Article Does Not Claim

- It does not claim the skeleton is a theorem: it is an extraction whose warrant is five independent derivations, and a sixth that fails at a step is a result rather than a refutation.
- It does not claim a fluid equation is better than the field equation: they are the same on the chart's domain, and the field equation survives where the chart does not.
- It does not claim the steps derive the equations from nothing: each rung's equations were already there, and the reading predicts nothing the field equation does not.
- It does not claim S4 is original mathematics: every rung with a force slot performed it before this article named it.
- It does not claim the ladder closes uniformly: continuity's warrant degrades monotonically, and the top rung's continuity is an identity that fails in a stated sense.
- It does not claim "fluid" is a claim about a medium, nor that the failure modes are exhaustive (they cover no action, no bijection, mixed types, no order reduction).
- It does not claim the equations are equal across rungs — they are not, and the differences are the rungs' physics.

## Five-Sentence Summary

1. The action is a pairing of logarithmic derivatives plus one algebraic term, and the logarithm is what makes the internal frame a coordinate the fluid carries.
2. The polar word is a bijection on the invertibles with $1+1+3+3=8$ parameters, and its three singular loci — cone, node, crossing — are one phenomenon.
3. The pairing is orthogonal across the four distinct types, so the kinetic term is four squares, and the type of a term decides which slot its equation fills.
4. The phase and frame equations are one order lower, so a derivative is available and the acceleration law is manufactured from it — differentiated, projected or derived from an algebraic relation — never varied.
5. Whether the velocity is a section of the base sorts a force law from a momentum balance, and the three equivalences are separate: same solutions, different warrant, smaller domain.

## One-Sentence Version

Five independently written fluid derivations share one skeleton — action as pairing plus algebraic term, bijective polar word, diagonal type decomposition fixing the slots, an acceleration law manufactured from a lower-order relation, and a base-versus-internal test for the velocity — so that the rungs are columns of one table and each failure names its step.

## What This Simplification Omits

- The introduction's account of the warrant and position, the conventions on the four conjugations and six subspaces, the S3a discussion of excluded theories and the informational reduction, the classical-layer limiting forms in full prose, the adds-and-relabels ledger, and the open questions, summary, notation table and further reading.

Kept: all five step statements with the summary table; the action display and the logarithm argument; the four-type table and the bijection with its three failure loci; the $\mathcal A_{\imath}$ decomposition; the coordinate-to-slot table; S4's three parts, three operations and three kinds of term; the S5 table and the Wong's-equations discriminator; the five-by-five matrix; the five questions with five failure modes; the classical counts $8/5/4/2$; and the three-equivalence table.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
