# __The Lagrangian and the Proca Equation in the Non-Quantum Limit__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction
The finding, in one sentence. The variational route confirms the local-form companion's result and makes it quantitative: in the Proca action the amplitude's kinetic term and the mass term are of the same size, so deleting one is not an approximation but a change of theory.

The action and the two terms that decide the article.

$$
S=\int\mathrm{d}^{4}\varrho\;\Bigl\{\tfrac12\sum_{\imath}\varepsilon_{\imath}\bigl(\partial_{\imath} \varrho\bigr)^{2}-\tfrac124\pi^{2}\nu_m^{2}\varrho^{2}+\text{(the frame's terms)}\Bigr\},
$$

in the timelike branch's word $\tilde A_\Phi=\varepsilon i \varrho\tilde U$, with $\varepsilon_{\imath}$ the metric signs of the material sector. The first and second terms are the amplitude's kinetic term and the mass term, and the frame's terms carry the boost's connection.

Why the two terms are the same size, in one line. For a real plane wave $\varrho=\lvert\vec A_0\rvert\lvert\cos(\omega t')\rvert$ with $\omega^{2}-\lvert2\pi\vec\nu_{\Phi}\rvert^{2}=4\pi^{2}\nu_m^{2}$, the kinetic term is $\omega^{2}\varrho^{2}\tan^{2}$ and the mass term is $\nu_m^{2}\varrho^{2}$, so their ratio is $\omega^{2}/\nu_m^{2}$ up to the tangent. The ratio is of order one, so neither term dominates and no truncation of the pair is controlled.

What that does to the standard story. In the Klein–Gordon family the deleted term is one derivative order above the kept ones, so the limit is an expansion and its error is a power of $\epsilon$. Here the two terms carry the same two derivatives, one on the amplitude and one from the mass, and there is no order difference to exploit. The truncation's error is of the same size as the truncated term's content.

The variational reason, stated once. The Proca action's amplitude sector is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\varrho$ and both terms come from the same operator. A term that is half of an operator cannot be dropped from the operator's own equation, and the variational principle makes this visible because both terms appear as separate blocks with the same derivative count.

What the article establishes, in four sentences. The Proca action, with the real word substituted, has an amplitude sector whose two terms are the amplitude's Laplacian and the mass term, both of order $\nu_m^{2}$. For a solution the two are comparable, so the non-quantum truncation is not a controlled approximation in this family. The variational route's contribution is therefore negative and precise: it quantifies the obstruction the local-form companion found by order counting. What survives variationally is the frame's sector and the Lorenz constraint, and those are the chart's genuine content.

What is not new. The Proca action's decomposition into an amplitude and a frame, the Lorenz constraint as a trace, and the fact that a massive vector field's amplitude oscillates are standard. Added here: the statement that the two amplitude blocks carry the same derivative count, and the reading of the variational route as the place where the family's obstruction is quantified rather than merely observed.

The restriction. The word is defined for $\varrho>0$ on one branch; the boundary is the lightlike set where the norm vanishes.
## Conventions
The conventions are restated here so that every sign below is checkable from this page alone. Those of the polar parent and its variational companion: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_{t}=1$ and $\vec e_{\imath}^{2}=-e_{t}$; $\mathrm{Sc}$ the coefficient of $e_{t}$; $\tilde A_\Phi=a'_{t}e_{t}+\vec A$ real; $\Gamma_{\imath}$ the frame's connection; $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r_{t}^{\prime\,2}$; $\nu_m=m$.
## The Action in the Non-Quantum Limit
The blocks.

| block | derivative count | order in $\nu_m$ |
|---|---|---|
| $\tfrac12\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath} \varrho)^{2}$ | two, on the amplitude | $\nu_m^{2}$ |
| $-\tfrac12\nu_m^{2}\varrho^{2}$ | none | $\nu_m^{2}$ |
| the frame's terms | two, on the boost's connection | $\nu_m^{2}$ |

All three carry $\nu_m^{2}$ and two derivatives, and that is the whole of the difficulty: there is no hierarchy among them.

The frame's terms. The boost's connection enters the kinetic term through the covariant derivative, so the action is the free scalar action of the amplitude plus a sigma-model term for the frame. The parent's two boxed equations are exactly the two variations of this display.

The constraint. The Lorenz condition is the scalar part of the equation, $\mathrm{Sc}(\tilde\nabla_\Phi^{\natural}\tilde A_\Phi)=0$, which in the chart is one real equation among four. It is a constraint on the frame and on the amplitude together, and it is the chart's version of the transversality of a massive vector field.

The pairing. Inherited, and the deletion is the check. The parent pairs the field term with $\mathrm{Re}\,\mathrm{Sc}$ and the mass term with $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$. The limit writes the vector as a density times a direction and truncates the field term at the order the deletion leaves. Each kept term is real, and no kept term is a new type of object.

The type of the coefficient. The mass and the truncation's coefficients. $\nu_m^{2}$ is real and is kept. The truncated field term's coefficients are the metric's weights, which are $\pm1$ and not free.

The selection rule. The constraint is not one. The Proca action has no potential to select among. The Lorenz condition is a constraint the variation imposes, and the limit's own statement about it is the question *The Limits and the Truncation’s Error* answers: what survives.

What reality does not buy. Reality does not tell us what the truncation keeps. The kept and the dropped terms are equally real; which of them survives is decided by the power counting and not by the reality, and the obstruction the limit leaves is the article's structural consequence.

What is deleted. The Proca action's amplitude sector is $\tfrac12(\partial\varrho)^{2}-\tfrac12\nu_m^{2}\varrho^{2}$ plus the frame's terms, and the limit deletes the first block: **the amplitude's kinetic term, a two-derivative object, is removed and the mass term is kept.** The frame's terms carry two derivatives as well and are kept, which is the first sign that this family is not the scalar one.

Why the deletion is the natural one. The parameter counts spatial derivatives of the scale, so a block with two scale derivatives is order two and every block without them is order zero. The deletion is therefore the removal of the only order-two scale block, and it is a subtraction of one term and not a reorganisation of the action.

Why it is still a deletion and not a truncation. In the scalar family the deleted block is small compared with the mass term, and the limit is an approximation with a stated error. **Here the two amplitude blocks are comparable at every time for a real plane wave**, with a ratio of order one, so the deletion is not a controlled approximation and the article does not present it as one. That distinction is the article's main claim, and the section exists to state the deletion before the claim is made.

What the deletion does not touch. The frame's terms, the mass term, the constraint that the scalar part of the conjugate gradient vanishes. None of the three carries a scale derivative, so none of them is affected, and the truncated action's frame sector is the parent's exactly.

Why the section comes before the variations. Because the variations of the truncated action are the variations of a different functional, and a reader has to know which term is missing before reading them. The three variations are then three statements about the surviving blocks, and the article's order — deletion, then variations, then what survives — is the order of the argument and not a convenience.

### The Limits and the Truncation’s Error

What a non-quantum limit would delete. The amplitude's kinetic term, by analogy with every other family. What remains is $-\tfrac12\nu_m^{2}\varrho^{2}$ plus the frame's terms, that is an algebraic amplitude and a dynamical frame.

Why that is not an approximation here. The deleted term is of the same size as the kept one for every solution, as the ratio $\omega^{2}/\nu_m^{2}$ shows. **An approximation whose discarded term equals the retained term is not an approximation**, and the article's claim is exactly this and no more.

The comparison with the other families, in one table.

| family | deleted term | size ratio to the kept terms | controlled |
|---|---|---|---|
| Klein–Gordon | $(\partial \varrho)^{2}$ | $\epsilon^{2}$ or $\delta^{2}$ | yes |
| Dirac | the frame's gradients | $\epsilon^{2}$ | yes |
| free Proca | $(\partial \varrho)^{2}$ | of order one | no |

The third row is the article's result, and the second row's entry is the reason the Dirac family could be treated at all: there the deleted terms are gradients of a frame that follows the momentum.

What the variational route can still do. It can state the constraint and the frame's transport as variations, which is exact. It cannot justify a truncation, and the honest move is to say so and stop, rather than to present a truncation whose error is unestimated because it is large.

The frame's sector. The variation of the frame's angles returns the parent's second boxed equation, and it is the chart's genuine dynamical content. The frame of a real massive vector field is a dynamical object and its transport is exact.

The constraint. The Lorenz condition is exact and it is one equation among four. In the other families the analogous condition is the transversality of the polarisation, and here it comes from the action's own structure.

The absence of a quantum potential. With no small parameter there is no term that plays the role of a correction, so nothing in this family deserves the name. **The corpus's language about a quantum potential does not transfer to the free Proca chart**, and the article records that rather than inventing one.

## The Variation: Two of Them
Two variations of one display, and a third for the constraint. The chart's action has an amplitude block with two derivatives, a mass block with none, and the frame's sigma-model term. Varying the amplitude gives an equation with a second derivative and the mass term; varying the frame's angles gives the transport of the boost, which is the article's *What Survives*; varying the connection gives the Lorenz condition.

The boundary term. The amplitude's variation produces one, because its block carries two derivatives; on a region with fixed amplitude on the boundary it vanishes, and on a region that reaches infinity the fall-off kills it. The frame's variation produces none, because the frame enters algebraically through $\vec A=-\varrho\sinh\frac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm b}$ with $\theta_{\mathrm{rap}}$ the rapidity and through no derivative of its own beyond the covariant one.

Why the constraint is not a choice. The Lorenz condition is the scalar part of the connection's variation, so it is one of the Euler–Lagrange equations and not a fixing. In the massless limit the same variation gives an identity instead, and that change of status is the article's *The Truncation and Its Error* read from the variation side.

## The Constraints the Action Imposes: The Constraint Survives the Truncation

Three variations give one constraint and two transports. The amplitude's block is deleted, so the amplitude's equation carries no rate, and the mass term is the only other place the amplitude appears. It determines $\varrho$ at each instant and advances nothing: that is the constraint.

The truncation moves the transports and leaves the constraint. The frame's transport loses the deleted block's contribution and remains an equation of motion. The amplitude's equation loses nothing that could have made it an evolution equation, because the deleted block was the only candidate. That asymmetry is the whole content of the limit, and it is why the constraint is untouched while everything else is corrected.

The constraint is second class. The mass term breaks the local invariance of the field it multiplies, so the constraint does not generate a transformation; it pairs with the fixing condition the chart inherits, and the count of degrees falls by one pair rather than by two. Nothing here needs a multiplier.

What the section does not claim. It does not re-derive the Lorenz condition in this chart's variables: the condition is read in the element and polar readings. It claims that the limit's constraint structure is the parent's, stated in the chart the limit uses.

## Four Equations from One System: The Reversal Parities

**The Proca equation is not one equation in a list of four. It is one half of one equation, and the list of four is one system.** Lanczos's coupled first-order system sits beneath the whole classical layer,

$$
\tilde\nabla_\Phi\tilde Q_1=m\tilde Q_2,\qquad \tilde\nabla_\Phi\tilde Q_2=m\tilde Q_1,
$$

and its four descendants are reached by four different algebraic operations: the **Dirac** equation by the idempotent superposition of the two fields; the **Proca** equation by combining the second Lanczos equation with its **order reverse**; the **Maxwell** equation as Proca's massless limit; the **Klein–Gordon** equation by restricting the pair to scalars. The observation is Gsponer and Hurni's, and Gürsey's theorem is its general form: the wave equations of all scalar, vector, pseudoscalar and pseudovector particles are degenerate cases of Lanczos's fundamental system.

**Why the combination is a split and not an addition.** Combining an equation with its own order reverse gives not two independent equations but the two **reversal parities** of one. With the second gradient acting to the right on the reversed field strength,

$$
\tfrac12\Bigl(\tilde\nabla_\Phi\tilde{F}+\tilde{F}^{\sim}\tilde\nabla_\Phi\Bigr)=4\pi^{2}\nu_m^{2}\tilde{A}_{\Phi},
\qquad
\tfrac12\Bigl(\tilde\nabla_\Phi\tilde{F}-\tilde{F}^{\sim}\tilde\nabla_\Phi\Bigr)=0 .
$$

The **reversal-even** combination is Proca's equation and the **reversal-odd** one is the vanishing of the odd source. The mass term is reversal-even and the vanishing constraint is reversal-odd, so the two are halves of one equation — the massless Maxwell equation being what the even half becomes at $m=0$. The splitting assumes that the potential is **ordinal invariant**, $\tilde{A}_{\Phi}=+\tilde{A}_{\Phi}^{\sim}$, and that is the assumption made silently wherever Maxwell's equation is first written; it is the same assumption under which the field strength is the vector part of the conjugate gradient of the potential.

**The other parity is a second particle.** Take $\tilde{A}_{\Phi}=-\tilde{A}_{\Phi}^{\sim}$ instead — a reversal-**odd** potential, the pseudovector case — and the construction yields another fully covariant equation differing from Proca's **only in the sign of the mass term**. The massive vector and the massive pseudovector are the two reversal parities of one descendant, exactly as their massless counterparts are. No separate first-order system is needed for each spin-and-parity assignment: one system contains them, distinguished by the reversal parity of the potential and by which superposition of the two Lanczos fields is taken.

**What this buys, stated as a gain and not as a taxonomy.**

- **Why Proca and Maxwell share their left-hand side.** They are the same descendant in massive and massless form; the mass touches only the right-hand side, which is why the two equations differ there and nowhere else. The Maxwell article's one-term equation is the massless even half of this split, and its "silent assumption" of ordinal invariance is the hypothesis just named.
- **Why the vanishing odd source is not an independent law.** It is the odd half of one equation, not a second equation imposed from outside.
- **Why the classical layer is a family and not a list.** Dirac, Proca, Maxwell and the massive pseudovector are one system's descendants.

**What it does not do.** It does not fix the mass: the Lanczos parameter $m$ is an input of the system, and the algebra supplies no value for it. And it does not decide that a given particle is the vector or the pseudovector branch — the reversal parity of its potential is a property of the field it is given, not a consequence of the system.

## The Structural Consequence: The Obstruction Is Visible in the Coefficients
The claim. In this chart no non-quantum limit exists as an approximation, and the reason is visible in two coefficients of one display rather than in an order count. **A limit that deletes half of an operator is a change of theory**, and the article's contribution is to show that the Proca amplitude's block is one operator with two halves.

Why the coefficients settle it. The amplitude's sector of the action is read off the display of *The Action in the Word*:

$$
\mathcal{L}_{\varrho}=\tfrac12\sum_{\imath}\varepsilon_{\imath}\bigl(\partial_{\imath}\varrho\bigr)^{2}-\tfrac124\pi^{2}\nu_m^{2}\varrho^{2},
$$

and the two blocks are the two terms of $(\Box_\Phi-4\pi^{2}\nu_m^{2})\varrho$. The first carries two derivatives and the second carries the mass squared, and for a solution both are of order $\nu_m^{2}$, because the dispersion relation puts $\omega^{2}-\lvert\vec\nu_{\Phi}\rvert^{2}$ at $\nu_m^{2}$. Deleting the first leaves an algebraic amplitude with the frame still dynamical; that is a different action, not a smaller one.

What the claim rules out, and what it leaves standing. It rules out an eikonal expansion, a ray equation and any statement of a truncation error as a power of a small parameter, since no such parameter exists in the sector. It leaves standing the frame's transport and the Lorenz condition, both exact, both variations of the same functional, and both stated in *What Survives*. The negative result and the positive one are the same observation read in two directions.

What it does not claim. It does not claim that the Proca field has no classical limit: the parent equation is that limit and it is exact. It does not claim that the chart is useless: the frame's sector is what the chart is good for. It claims one thing, that the deleted term and the retained term are the same size, and *The Truncation and Its Error* is where the size is computed.
## The Noether Currents: The Stress and No Charge
No charge, because there is no phase. The Proca potential is real on the material sector, so a central phase rotation is not a symmetry of the action; the element article proves it and the chart inherits it. The parameter that would carry a charge, $\theta_{\mathrm{pha}}$, is not a variable of the branch, so there is no momentum to conserve and no density to call a charge.

The stress. Translation invariance gives the energy–momentum of the field, and in the chart its temporal component is the energy density,

$$
\mathcal{H}=\tfrac12\bigl(\epsilon\vec E^{2}+\vec B^{2}/\mu+4\pi^{2}\nu_m^{2}\lvert\vec A\rvert^{2}\bigr),
$$

with $\vec E$ and $\vec B$ the chart's fields. The energy is what the frame's transport conserves, and it is the only conserved quantity the free Proca action has.

What the absence says about the limit. A non-quantum limit is usually read as a particle limit, with a density and a flux. This family has neither, so the limit's language does not transfer: what survives is a field's stress and a constraint. That is the sharpest negative result of the family, and it is why the article refuses a truncation.
## What the Principle Adds and What It Relabels: To the Family
Adds.

*The obstruction as a comparison of coefficients.* A reader can see in one display that the amplitude's two blocks carry the same derivative count. **No order-counting argument is as convincing as two blocks with the same count.**

*The constraint's origin.* The Lorenz condition is a variation and not an extra assumption.

*The frame's dynamics as the surviving content.* What the chart is good for is stated positively: the boost's transport and the constraint.

Does not add.

*No controlled limit.* The article's negative result.

*No ray.* There is no phase to vary into a guidance equation.

*No estimate.* With no small parameter there is nothing to estimate, and no claim is made.

## The Coupled Limit

**The same deletion, a different carrier, and the opposite verdict.** The section exists because every negative statement above is a statement about the *real* word, and the coupled field's word is complex. The action with the complex word substituted,

$$
S=\int\mathrm{d}^{4}\varrho\;\Bigl\{\tfrac12\sum_{\imath}\varepsilon_{\imath}\bigl(\partial_{\imath}\varrho\bigr)^{2}
+\tfrac12\varrho^{2}\sum_{\imath}\varepsilon_{\imath}\bigl(\kappa_{\mathrm{kin},\imath}\bigr)^{2}
-\tfrac12 4\pi^{2}\nu_m^{2}\varrho^{2}\mathcal{V}
+\text{(the frame's terms)}\Bigr\},
\qquad
\kappa_{\mathrm{kin},\imath}=\frac{\partial\theta_{\mathrm{pha}}}{\partial R_{\imath}}+2\pi qA_{\imath},
$$

with $\mathcal V$ the invariant length's frame factor, is the free action plus one block and one substitution. The block ledger is the section's content:

| block | derivative count | order |
|---|---|---|
| $\tfrac12\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\varrho)^{2}$ | two on the amplitude | $2$ |
| $\tfrac12\varrho^{2}\sum_{\imath}\varepsilon_{\imath}(\kappa_{\mathrm{kin},\imath})^{2}$ | two on the phase | $0$ |
| $-\tfrac12 4\pi^{2}\nu_m^{2}\varrho^{2}\mathcal{V}$ | none, but depends on the frame | $0$ |
| the frame's terms | two on the frame's connections | $2$ |

**The deletion is across two orders, so it is controlled.** The amplitude's block is order two; the mass block and the phase block are order zero; and the deletion of the first against the second is a deletion of $\epsilon^{2}$ with $\epsilon=1/(\pi_\Phi L)$. That is the whole difference from the free case, and it is a difference of carrier and not of action: a complex word's phase absorbs the oscillation, so the amplitude's gradient is a slow gradient, while a real word has no phase and its amplitude's gradient is the oscillation itself.

**One block, two verdicts.** The ledger across the two Proca articles:

| action | carrier | deleted block | ratio to the kept blocks | exact on |
|---|---|---|---|---|
| free Proca | real | $\tfrac12(\partial\varrho)^{2}$ | order one | nothing |
| coupled Proca | complex | $\tfrac12(\partial\varrho)^{2}$ | $\epsilon^{2}$ | constant envelopes |

For $\tilde A=A_0e^{i(2\pi\vec\nu_\Phi\cdot\vec r-\omega r'_t)}\tilde U$ with constant $A_0$ and $\tilde U$, the amplitude's kinetic term vanishes identically, so the truncated action reproduces every constant-envelope plane wave exactly and its corrections are what a varying envelope costs. The limit's error is exactly the envelope's curvature and nothing else, which is the strongest statement available in the family. **A reader who carries the free article's verdict across to the coupled field will be wrong, and the error is the word's second factor.**

**The three variations, and which are constraints.** Varying the phase returns the covariant transport,

$$
\partial_{r'_t}\bigl(\rho_{\mathrm{num}}\mathcal E\bigr)+\vec\nabla_\Phi\cdot\bigl(\rho_{\mathrm{num}}\vec\pi\bigr)=0,
\qquad
\vec\pi=\frac{1}{2\pi}\vec\kappa_{\mathrm{kin}},
$$

the continuity equation for the charge density and the mechanical current — exact in the pair and unchanged by the deletion, because the deleted block carries no phase. Varying the amplitude with the block deleted gives the mass shell as a constraint,

$$
\sum_{\imath}\varepsilon_{\imath}\bigl(\kappa_{\mathrm{kin},\imath}\bigr)^{2}+4\pi^{2}\nu_m^{2}\mathcal V=0
\qquad\Longleftrightarrow\qquad
\mathcal E^{2}-\lvert\vec\pi\rvert^{2}=m^{2}\mathcal V ,
$$

and keeping the block would add $\Box_\Phi\varrho/\varrho$, the quantum potential, to the right. Varying the frame gives the polarisation's transport, exact as an Euler–Lagrange system and not as a formula, since the invariant length is not displayed in closed form in the six angles. **The amplitude's equation is the constraint because no term of the truncated density carries a time derivative of $\varrho$**; at $\nu_m=0$ that right side vanishes and $\varrho$ propagates, which is the massless chart's different count. One term is outside this ledger: a background with curvature adds the contraction $\mathrm{Sc}(\tilde F_\Phi\tilde F)$ to the constraint's right side, as the element form's §*The Lorenz Condition and Its Source* shows, so "the mass shell as a constraint" is exact in a flat background and sourced in a curved one.

**The coupling reaches the constraint and not the mass.** Two brackets out of four: the potential is central with a temporal and a spatial slot, so it enters the phase's bracket and the frame's transport through the covariant derivative, and it enters neither the mass block nor the rotor. The structural ledger is three statements, each exact: the Lorenz condition is covariantised, because it is the scalar part of a covariant divergence; the mass shell is not, because the mass term is unchanged; and the spin direction is not, because the connection cannot reach it. Set the connection to a pure gradient, $\tilde A_\Phi=\partial\Lambda$: the covariant derivative shifts by a central element, the curvature is unchanged, the constraint's scalar part is unchanged because the extra term is a divergence, and the mass block never sees it. So the orbit is a direction in which only the phase moves, and the three-way split is visible in one choice.

**What this section adds, and what it still does not.** It adds the phase's guidance equation, which the free rung does not have — the "no ray" of the section above becomes a ray here — and it adds the controlled limit, which the free rung does not have. It does not add a closed mass term in the six angles, a constraint algebra, or a derivation of the force; the frame's variation stays formal, and the Lorentz force is read from the shell's gradient as before. The coupled field's equation still does not descend from a variational principle in the chart alone — it descends from the element form's action, which is [The Coupled Proca Equation in Biquaternionic Form](the-coupled-proca-equation-in-biquaternionic-form.html)'s, and the chart reads it.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the non-quantum limit's frame, and the projection read is the classical value.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary
With the real word substituted, the Proca action's amplitude sector is $\tfrac12(\partial \varrho)^{2}-\tfrac12\nu_m^{2}\varrho^{2}$ plus the frame's terms, and both amplitude blocks carry two derivatives and a factor $\nu_m^{2}$.

For a real plane wave the two blocks are comparable at every time, with a ratio $\omega^{2}/\nu_m^{2}$ of order one. So the non-quantum truncation, which would delete the amplitude's kinetic term, is not a controlled approximation in this family, and the variational route's contribution is the precise form of that statement.

What survives is exact: the frame's transport and the Lorenz constraint, both variations of the same action. What does not survive is the language of a discarded term and a quantum potential, because there is no small parameter to make either meaningful.

The comparison with the other families is the ledger: the Klein–Gordon and Dirac truncations are controlled by $\epsilon$, and the Proca one is not controlled by anything.
## Summary of Notation
| Symbol | Meaning |
|---|---|
| $\tilde A_\Phi=a'_{t}e_{t}+\vec A$ | The real material four-vector |
| $\varrho>0$ | The scale; $\varrho^{2}=\mp\langle\tilde A_\Phi\rangle_\natural$ by branch |
| $\tilde U_{\Psi,\mathrm b}$ | The boost |
| $\Gamma_{\imath}$ | The frame's connection |
| $\varepsilon_{\imath}$ | The metric signs of the material sector |
| $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r_{t}^{\prime\,2}$ | The d'Alembertian of the material sector |
| $\nu_m=m$ | The mass wave number |
| $\omega$ | The real plane wave's frequency, $\omega^{2}-\lvert2\pi\vec\nu_{\Phi}\rvert^{2}=4\pi^{2}\nu_m^{2}$ |
## Further Reading
- [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html), the element parent.
- [The Coupled Proca Equation in Biquaternionic Form](the-coupled-proca-equation-in-biquaternionic-form.html), for the complex carrier, the covariant field strength and the charge that the coupled chart's phase bracket carries.
- [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html), for the parameter and the difference between the limit and the approximation.
## Verification
The derivative counts were checked from the display. The amplitude's kinetic term carries two derivatives on $\varrho$; the mass term carries none; the frame's terms carry two on the connection. The counts are an inspection and they are exact.

The size ratio was checked on a real plane wave. With $\varrho=\lvert\vec A_0\rvert\lvert\cos(\omega t')\rvert$ and the Proca dispersion, the kinetic density is $\tfrac12\omega^{2}\lvert\vec A_0\rvert^{2}\sin^{2}(\omega t')$ and the mass density is $\tfrac12\nu_m^{2}\lvert\vec A_0\rvert^{2}\cos^{2}(\omega t')$; the ratio is $\omega^{2}\tan^{2}/\nu_m^{2}$, which is of order one at every time and unbounded near the zeros of the cosine. The claim that the two are comparable holds at every time and fails only more strongly near the nodes.

The constraint was checked to be the trace. Contracting the equation with the invertibles and taking the scalar part returns $\mathrm{Sc}(\tilde\nabla_\Phi^{\natural}\tilde A_\Phi)=0$, which is one real equation. The count matches the parent's.

What was not checked. No solution of the two boxed equations was integrated, and no error estimate was attempted. The second omission is the result: an error estimate would be an estimate of a quantity of order one.
