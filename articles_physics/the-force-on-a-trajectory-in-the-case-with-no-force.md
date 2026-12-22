# __The Force on a Trajectory in the Case With No Force: The Two Wong Terms Vanish__

----> <a href="../articles_physics_simplified/the-force-on-a-trajectory-in-the-case-with-no-force_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The parent differentiates its guidance equation once and finds a force of Wong's shape in two pieces. What remains of a trajectory when the coupling that built both pieces is zero?

**The answer.**

$$
\boxed{\;\text{both Wong terms carry the connection, so both vanish identically: the worldline is straight, the momentum is conserved and the spin does not precess.}\;}
$$

**Two statements.** The straight line is a *theorem* and not an omission: a force would require the parameter the category has set to zero, and no other term in the balance survives to supply one. And the charges split in two, which is the part a one-line answer would lose: the **gauge** charges are zero, because nothing in the case carries a connection charge, while the **global** $\mathrm{SU}(4)$ charges are non-zero, conserved and non-precessing.

**The scope.** Above $M_{\mathrm{VR}}$, at $g_{4}=0$, along a flow of the internal frame. The parent's derivation is [the force-law article](the-primordial-force-law-and-the-two-wong-terms.html)'s; this article substitutes into its result and reads the consequence, and it does not re-derive the Wong structure.

**Position.** The trajectory shelf of *Biquaternion Universe Primordial Model Force-Free*, and the shortest page in the category. It exists because the architecture has a force section and because the honest fill of that section is one substitution and its consequences, not a derivation.

## The Two Terms and Their Factors

The parent's balance separates into a force-shaped piece and a precession-shaped piece, and each carries the connection once.

| term | what it carries | factor | at $g_{4}=0$ |
| --- | --- | --- | --- |
| the pair-momentum balance's transport | $f_{abc}A_{b,\imath}$ contracted with the flow | $g_{4}$ | $0$ |
| the frame's parallel transport | $D_{\imath}U_{\mathrm{frm}}=\partial_{\imath}U_{\mathrm{frm}}-ig_{4}A_{a,\imath}t_{a}U_{\mathrm{frm}}$ | $g_{4}$ | $\partial_{\imath}U_{\mathrm{frm}}$ |

**The first term dies because the structure constants are zero as well as the coupling.** At $g_{4}\ne0$ the transport term is $-g_{4}f_{abc}A_{b,\imath}$ acting on the pair's charge; at the value both the coupling and $f_{abc}$ are zero, so the vanishing is double and the term is not approximately small.

**The second term dies because the covariant derivative becomes ordinary.** The frame is still transported — its entries still change along the flow — but the transport no longer refers to the connection, so nothing rotates the pair label. The frame's own rotation $\Omega=U^{\dagger}\partial U$ survives as a pure Maurer–Cartan object, which is the fluid article's subject and not a force.

**What is not a term.** The centrifugal piece $+2q_{kl}\sum_{\imath}\varepsilon_{\imath}\lvert\Omega_{\imath,kl}\rvert^{2}$ survives, because it is built from the frame's own rotation and the density splitting and carries no connection. It is a self-pairing on the diagonal block and not a force between a charge and a curvature. The parent's article insists on the distinction and this one inherits it: the case has a centrifugal drive and no force.

## The Straight Line

With both terms zero the pair-momentum balance becomes a conservation statement.

$$
\frac{d\mathsf{P}_{\imath}}{d\tau}=0 .
$$

**Three readings, and they are one statement.** The worldline is straight, because the momentum that would bend it is conserved. The momentum is conserved, because no term remains to change it. And the trajectory is the free one, because the balance is the free balance. A reader who wants a "nearly straight" line will not find one: there is no small parameter left to make the bending small.

**Why this is a theorem and not an omission.** A force in this architecture is a transport of a charge by a connection. The case has the connections and has no charges under them, so the transport acts on nothing. Deleting the force by hand would be an omission; deriving its vanishing from a vanishing factor is a result.

**What the balance is not.** It is not Newton's second law with a zero right-hand side, because the object on the left is a matrix entry and not a three-vector. It is the parent's balance read at a value, and the parent's warning applies: the word *force* names the slot in the balance, not the operation that fills it.

## Two Kinds of Charge

This is the sentence the shelf exists to get right.

| charge | value | conserved? | precesses? |
| --- | --- | --- | --- |
| gauge, under $[\mathrm{U}(1)]^{15}$ | zero | vacuously | no |
| global, under $\mathrm{SU}(4)$ | non-zero | yes | no |

**The gauge charges are zero.** No fermion and no scalar carries a connection charge at this value, because the covariant derivative is ordinary and the vertex that would define the charge is proportional to $g_{4}$. The fifteen currents that would couple to $A_{a,\imath}$ therefore vanish identically, and the Ward identities they generate constrain only zero charges — a statement the identity article develops.

**The global charges are not zero.** The fifteen Noether currents of $\mathrm{SU}(4)$ close ordinarily at $g_{4}=0$, because the global symmetry is untouched by the value: the quartet index still contracts, the Yukawa still pairs a bilinear with a matrix, and the potential is still invariant. Those currents are conserved, and they are non-precessing because precession is transport by a connection and there is none.

**The distinction has a consequence that is easy to miss.** A reader who hears "the charges vanish" and stops has concluded that the case has no conserved quantities. It has fifteen, and they constrain the matter. What it has lost is the fifteen that would have fed a dynamics.

## Trivial Spin Transport

The spin does not precess either, and for the same reason as the global charge: the torque is built from the connection.

**What the parent's torque is.** A spin carried along the flow rotates by the field strength contracted with the velocity, which is Wong's second equation. At the value the field strength of an abelian connection is still non-zero — $F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$ — but the coupling that would convert it into a torque is zero, so the spin is transported trivially.

**Why the field strength's survival does not matter.** The curvature survives as a gauge-invariant two-form; it does not survive as a torque. A reader who sees $F\ne0$ and infers precession has multiplied by $g_{4}$ and forgotten the zero.

**The one residual.** The frame's rotation $\Omega$ still turns the frame's basis, so the *components* of a spin in the frame's chart change. That is a change of chart and not a precession: the spin vector is constant in the transported frame by construction, and the transport is the identity at this value.

## The Boundary of the Shelf

**This is the only trajectory statement in the category**, and the reason is structural. A trajectory needs a background to bend it, and the case has one background and no force. The parent's other trajectory statements — the pair's inertia, the centrifugal drive, the degenerate-pair singularity — belong to the fluid, whose article is cited, and none of them becomes a separate trajectory statement here.

**What the case cannot say.** Nothing about binding, deflection, radiation reaction or radiation from an accelerated charge: each needs a force and a charge, and the case has neither. The straight line is not a statement that trajectories are uninteresting; it is the statement that the case's content lies in the scalar and Yukawa sectors and not in the motion of anything through a connection.

**The refusal worth naming.** A reader could take the free connection equation and treat its solutions as the potentials through which a test charge moves, then compute a Lorentz force. That is not this case: it imports a charge the display does not contain, and the resulting force law is a different model's, not a limit of this one.

## The Balance in Components

The parent's balance is a matrix equation, and at the value it becomes fifteen scalar equations and no matrix at all. Writing it entry by entry makes the vanishing visible.

**The parent's entry.** For a pair $k\ne l$ the off-diagonal entry of the pair-momentum balance reads

$$
\frac{d\mathsf{P}_{\imath,kl}}{d\tau}
=\underbrace{\bigl(\partial_{\imath}P\bigr)_{kl}}_{\text{the density's gradient}}
+\underbrace{[\Omega_{\imath},P]_{kl}}_{\text{the frame's rotation}}
-\underbrace{g_{4}f_{abc}A_{b,\imath}\,\mathsf{P}_{c,kl}}_{\text{the exchange}}
+\underbrace{g_{4}\bigl(A_{a,\imath}\mathsf{P}_{kl}\bigr)}_{\text{the transport of the label}} .
$$

**Which terms die and which do not.** The first two carry no coupling and stand: the density's gradient and the frame's rotation are the centrifugal block's contents, and the fluid article counts them as the drive. The third and fourth carry $g_{4}$, and the third carries $f_{abc}$ as well. So at the value the balance is the first two terms against nothing:

$$
\frac{d\mathsf{P}_{\imath,kl}}{d\tau}=\bigl(\partial_{\imath}P\bigr)_{kl}+[\Omega_{\imath},P]_{kl},
$$

which is a *kinematic* identity rather than an equation of motion — it says how the momentum changes when the frame turns, and not what makes it turn.

**Why that is the whole statement.** A force would be a term on the right that is not a rewriting of the left. The two survivors are exactly such a rewriting: $[\Omega_{\imath},P]$ is the frame's rotation acting on the density, and $\partial_{\imath}P$ is the density's own gradient. Neither transports a charge, so neither is a force, and the equation's content is that the momentum is a function of the field and the frame and of nothing else.

**The diagonal block.** At $k=l$ the commutator vanishes and only the gradient survives, so the diagonal entries are conserved separately. That is the density equation, and it is why the fifteen densities are the case's conserved quantities while the off-diagonal flows are determined rather than dynamical.

## What the Parent's Checks Become

The parent verifies its balance with nine numerical identities on random data. Six of the nine survive the value unchanged; three collapse, and the pattern of which is the article's sharpest evidence that the vanishing is structural.

| check | what it tests | at the value |
| --- | --- | --- |
| A | the chart identity, $M_{\imath}=\partial_{\imath}P+[\Omega_{\imath},P]$ | unchanged: no $g_{4}$ |
| B | the differentiating lemma | unchanged: no $g_{4}$ |
| C | the entry form, $M_{\imath,kl}=(\rho_{l}-\rho_{k})\Omega_{\imath,kl}$ | unchanged: no $g_{4}$ |
| D | the pair support of $[\Omega_{\jmath},M_{\imath}]$ at two species | unchanged: no $g_{4}$ |
| E | the same at three species | unchanged: no $g_{4}$ |
| F | the differentiated guidance equation | reduces to A–D composed |
| G | gauge invariance of the composite connection | **vacuous**: the composite connection is the frame's own |
| H | the spectral face of the force term, $-ig_{4}[\mathbb{F},\Xi]$ | **identically zero** |
| I | the premise of H, the curvature's Hermiticity | survives as $[D,D]\to[\partial,\partial]=0$ |

**Rows G and H are where the value shows.** Row H's object is the force term itself, and at $g_{4}=0$ both sides of the identity are zero: the check passes because there is nothing to check, which is the numerical signature of a structural vanishing rather than a cancellation. Row G's identity is the statement that the composite connection transforms as a connection; at the value the composite is the frame's Maurer–Cartan form alone, so the identity holds because a pure gauge transform of a pure gauge field is again pure gauge.

**Row I is the one that changes character.** In the parent the commutator of two covariant derivatives is $-ig_{4}\mathbb{F}$, and the row verifies that the curvature built from $A$ is Hermitian and that its eigenvalues are real. At the value the commutator is the commutator of two ordinary derivatives, which is zero, so the row verifies $0=0$. The curvature $\mathbb{F}$ still exists — it is $\partial A-\partial A$ — but no derivative of a field is compared to it, so the spectral statement has nothing to compare.

**What the table says that a sentence cannot.** The checks that survive are the ones that never contained the coupling; the checks that collapse are the ones whose object *is* the coupling. There is no row in between, and the absence of an intermediate row is the meaning of "the vanishing is exact".

## The Curvature Survives and the Force Does Not

The most common misreading of the case is to see a non-zero field strength and infer a non-zero force. The article separates the two objects once, with their counts.

**The curvatures.** $F_{a,\imath\jmath}=\partial_{\imath}A_{a,\jmath}-\partial_{\jmath}A_{a,\imath}$ is antisymmetric in four dimensions, so six independent components per label and ninety in all. They are gauge invariant, they satisfy the Bianchi identity identically, and they are the fluid article's vorticity content: fifteen vorticities, ninety components, rigid vortex lines.

**The force.** The force is $g_{4}$ times a curvature contracted with a charge and a velocity. At the value the factor is zero, so all ninety components multiply zero. The number that matters is not ninety but zero, and the two numbers describe different objects.

**Why the confusion is natural.** In the parent the curvature and the force are proportional, so a reader who tracks one tracks the other. At the value the proportionality constant is zero, and the curvature's survival is exactly the statement that the *kinematics* of the connection is untouched while its *dynamics* is empty. The fluid article calls the resulting vorticities *passive*: neither stirring nor being stirred.

**The count of what a force would need.** A force in this architecture needs three things — a curvature, a charge and a velocity — and the case has one of the three. Stating the inventory that way is more informative than stating the product, because it says *which* ingredient is missing rather than that the answer is zero.

## The Straight Line and the Solutions

**A trajectory exists only where a flow exists.** The guidance equation determines the off-diagonal flow $\Omega_{\imath,kl}=M_{\imath,kl}/(\rho_{l}-\rho_{k})$ from the field, and the flow is the case's only notion of motion. The solutions article's shells are the configurations in which the densities and the frame are given; the trajectory here is what the flow does in one of them.

**On a non-degenerate shell the flow is constant.** With the potential's gradient and the frame's rotation the only terms in the balance, the flow's rate of change is fixed by the field's own profile and not by any transport. A shell whose profile is stationary therefore carries a flow that does not accelerate: the trajectory is a straight line in the frame's chart, and the straightness is the statement $\dot{\mathsf{P}}=0$ read geometrically.

**On a degenerate shell nothing moves at all.** If a pair is degenerate the guidance equation is singular and the flow is undetermined, which the parent's article calls the case's most symmetric configuration. The vacuum $\Xi=0$ is the extreme instance: all six pairs degenerate, every frame parameter left to the constraint, no flow anywhere. A straight line needs a line to be straight along, and the vacuum supplies none.

**What the two cases share.** Both are statements that the case has no acceleration, and they differ in whether there is a velocity. The distinction is worth keeping because it is the only place in the category where the trajectory shelf and the solutions shelf touch: the solutions supply the shells, and the trajectory supplies the one dynamical statement the shells admit.

## Checks

1. Both Wong terms carry $g_{4}$; the first carries $f_{abc}$ as well, so its vanishing is double.
2. The covariant derivative becomes ordinary, so the frame's transport refers to no connection.
3. The centrifugal term survives and is a self-pairing, not a force.
4. The pair momentum is conserved, so the worldline is straight.
5. The straight line is derived from a vanishing factor, not imposed.
6. The gauge charges are zero and the currents that would couple to $A_{a,\imath}$ vanish identically.
7. The global $\mathrm{SU}(4)$ charges are non-zero, conserved and non-precessing.
8. The spin is transported trivially; $F\ne0$ survives but multiplies a zero torque.
9. In components the balance loses exactly the two terms carrying $g_{4}$, and the two survivors are a rewriting of the left side.
10. Of the parent's nine numerical checks, six survive unchanged and three collapse; none is intermediate.
11. The ninety components of the fifteen curvatures survive and multiply no charge and no velocity.
12. A force needs a curvature, a charge and a velocity; the case has one of the three.
13. On a stationary non-degenerate shell the flow does not accelerate; on a degenerate one there is no flow.
14. The shelf holds one statement, because the case has one background and no force.
15. No binding, deflection or radiation reaction is claimed.

## Summary

Both of the parent's Wong terms carry the connection, so at $g_{4}=0$ both vanish identically: the worldline is straight, the pair momentum is conserved and the spin does not precess. The vanishing is a theorem about a zero factor and not an omission, and it comes with a split that the shelf exists to state — the gauge charges are zero because nothing carries a connection charge, while the global $\mathrm{SU}(4)$ charges are non-zero, conserved and non-precessing, because the global symmetry is untouched. The centrifugal drive survives as a self-pairing, the curvature survives as a two-form, and neither is a force. Written in components the statement is starker than in words: the balance loses exactly the two terms that carry the coupling, the two that remain are a rewriting of the left-hand side, and of the parent's nine numerical checks the six that never contained the coupling survive while the three whose object is the coupling pass by having nothing to compare.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathsf{P}_{\imath,kl}$ | the pair momentum, a matrix entry |
| $q_{kl}=\rho_{k}-\rho_{l}$ | the density splitting, the pair's inertia |
| $\Omega_{\imath}=U^{\dagger}\partial_{\imath}U$ | the frame's pure Maurer–Cartan rotation |
| $U_{\mathrm{frm}}$ | the frame, transported by the covariant derivative |
| $f_{abc}$ | the structure constants, zero at this value |

## Further Reading

- [The Primordial Force Law](the-primordial-force-law-and-the-two-wong-terms.html). The derivation this article substitutes into.
- [The Fluid Equations of the Case With No Force](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html). The frame's decoupling and the centrifugal drive.
- [The Gauge Identity, the Anomaly and the Axioms of the Case With No Force](the-gauge-identity-the-anomaly-and-the-axioms-of-the-case-with-no-force.html). What the fifteen identities constrain.
- [Biquaternion Universe Primordial Model Force-Free](../physics.html). The category.
