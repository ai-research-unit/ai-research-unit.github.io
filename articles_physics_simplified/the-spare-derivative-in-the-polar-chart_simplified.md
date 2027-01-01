# __The Spare Derivative in the Polar Chart: Manufacturing the Acceleration Law from the Guidance Relation (simplified)__

----> <a href="../articles_physics/the-spare-derivative-in-the-polar-chart.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The polar word does not treat its coordinates alike — it leaves some *cyclic* (appearing in the action only through their derivatives), so their Euler–Lagrange equations carry one derivative fewer than the field equation's, a coordinate whose equation is one order low has a derivative still unspent, and the acceleration law is made from that spare derivative: the law is manufactured, not varied, and at no rung is it one of the action's variations.

## The Load-Bearing Ideas

### 1. Order is decided by the first term of the Euler–Lagrange equation

For an action $S=\int L$, the equation for a coordinate $q$ is

$$
\frac{\partial L}{\partial q}-\partial_{\imath}\frac{\partial L}{\partial(\partial_{\imath}q)}=0 ,
$$

and the second term is always second order in $q$, because it is a divergence of something first order. The first term decides the total order: if $\partial L/\partial q\neq0$ the equation equates a second-order object to a zeroth-order one and is second order; if $\partial L/\partial q$ vanishes — if $q$ appears only through its derivatives — the equation is $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}J_{\imath}=0$, a divergence of a first-order current, and it is first order. That is Noether's theorem read as an order statement: a cyclic coordinate's equation is the conservation of its conjugate momentum. The order of an equation is the order of its highest derivative of the field's data — second, first, or algebraic — and the field equations here are second order, with the stated exception of the first-order Schrödinger action.

### 2. Three of four coordinates are cyclic, for a structural reason

| factor | appears in the kinetic term as | appears in the algebraic term as | cyclic? |
|---|---|---|---|
| scale $\varrho$ | $\partial_{\imath}\ln\varrho$ | $\varrho$ itself | no |
| phase $\theta_{\mathrm{pha}}$ | $\partial_{\imath}\theta_{\mathrm{pha}}$ | nothing | yes |
| boost $\tilde U_{\Psi,\mathrm{b}}$ | $\tilde U^{-1}\partial_{\imath}\tilde U$ | nothing | yes |
| rotor $\tilde u_{\mathrm r}$ | $\tilde u^{-1}\partial_{\imath}\tilde u$ | nothing | yes |

The form is forced: the algebraic term is a scalar function of the field, and a scalar function of a unitary frame's factor is constant — a unit element contributes only through its derivatives, because any invariant built from it is fixed. So the frame is cyclic for a structural reason: there is nothing invariant to build from a unit element. The phase is cyclic for the same reason one level down, $e^{i\theta}$ being unitary. The scale is the only factor with an invariant to build from, and so the only non-cyclic one — so the rung carries three first-order equations and one second-order one, and that sentence is the article's accounting, exact where the action has the S1 form.

### 3. The scale's equation is the second-order one, and it holds no spare derivative

Because $\partial L/\partial\varrho\neq0$, the variation equates the divergence term to an algebraic term:

$$
\Box_{\Phi}\varrho-\varrho\sum_{\imath}\varepsilon_{\imath}\bigl(\partial_{\imath}\theta\bigr)\bigl(\partial_{\imath}\theta\bigr)+\nu_m^{2}\varrho+\frac{\partial V}{\partial\varrho}=0 ,
$$

schematic but right in structure: a second derivative of $\varrho$, the phase's gradient squared, the algebraic term's derivative. The second-order character is the scale's, and it is why the scale's equation is not a conservation law. The consequence for the manufacturing is negative: no spare derivative lives in it, and "differentiate the equation" and "take its gradient" are not the same operation — a gradient lowers nothing, it raises the tensor rank.

### 4. The phase's equation is continuity, and its order is what makes a derivative spare

The phase being cyclic, its variation gives $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}J_{\imath}=0$ with $J$ first order in the field — continuity, obtained by the same variation as any other equation and one order low because the phase is cyclic. Continuity contains the phase's gradient once, linearly, and no second derivative of the phase — a first-order equation cannot contain one, which sounds trivial and is the hinge: the spare derivative is real only because continuity is first order.

What continuity conserves changes up the ladder, and its order does not: the proper density at the gradient rungs (strict), the charge at the spinor rung, an identity whose divergence does not vanish at the vector rung. What degrades is what the equation conserves, not its order, and the article keeps the two facts independent.

### 5. The manufacturing at the gradient rungs — three equalities, each named

The guidance relation is

$$
\vec v=\frac{1}{m}\vec\nabla_{\Phi}S ,
$$

first order in $S$ (the action, $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$). Differentiating with respect to $r'_{t}$ and eliminating $\partial_{t'}S$ with the field equation,

$$
\partial_{t'}\vec v=\frac{1}{m}\vec\nabla_{\Phi}\partial_{t'}S
=\frac{1}{m}\vec\nabla_{\Phi}\Bigl(-\frac{1}{2m}\lvert\vec\nabla_{\Phi}S\rvert^{2}-V-\digamma_{\mathrm{qnt}}\Bigr)
=-\bigl(\vec v\cdot\vec\nabla_{\Phi}\bigr)\vec v-\frac{1}{m}\vec\nabla_{\Phi}(V+\digamma_{\mathrm{qnt}}),
$$

Euler with the quantum force ($\digamma_{\mathrm{qnt}}$ the quantum potential). First equality: the guidance relation differentiated — nothing else, and where the second derivative of $S$ enters. Second: the quantum Hamilton–Jacobi equation (the scale's equation) substituted. Third: the renaming, $\vec\nabla_{\Phi}S/m$ as $\vec v$ and the gradient of $\tfrac12\lvert\vec\nabla S\rvert^{2}/m^{2}$ as the convective term. The force is the gradient of the scale's equation, the acceleration the derivative of the phase's guidance relation, and the two meet in the convective term. The chain is an identity on solutions and involves no approximation — the substitution is the field equation itself and the third step a renaming — so the article quotes no residual: a numerical check would measure the finite-difference step, not the identity. The number of derivatives is conserved across the manufacturing, and it can be because one was spare at the start.

What the third equality hides: the renaming is legitimate only where the guidance relation holds, so the acceleration law inherits the chart's singular locus — at a node the phase is undefined and the renaming fails, and the matrix rung's analogue fails at a crossing. It also hides that $\partial_{t'}\vec\nabla_{\Phi}S$ and $\vec\nabla_{\Phi}\partial_{t'}S$ agree because partial derivatives commute, a statement about the chart; the material derivative $\mathrm{D}/\mathrm{D}t=\partial_{t'}+\vec v\cdot\vec\nabla_{\Phi}$ is the object that appears, and the manufacturing produces it from the product rule.

### 6. Three kinds of term, and the product-rule term is never a force

Differentiating a transport law $\partial_{t'}\mathcal Q+\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\mathcal Q v_{\imath})=0$ once more gives terms of three kinds:

| kind | the term | what it is | what it is not |
|---|---|---|---|
| acceleration | the second derivative of the transported quantity | the rate of change of the rate of change | — |
| transport | the first derivative of $\mathcal Q$ times the flow's derivative | the quantity carried along a changing flow | — |
| product-rule | the term from both $\mathcal Q$ and $v$ varying | a bookkeeping term of the chart | never a force term |

The prohibition is a prohibition, not a preference: the product-rule term does not vanish when the force vanishes and does not appear where the flow is constant, so calling it a force attributes a chart artefact to the physics — the corpus's error log records one such display and its repair. At the matrix rung the correspondence is exact: acceleration is the derivative of the pair momentum, transport is the commutator with the connection, and the product-rule term is the connection's own variation $\Omega_{kl}\partial_{\imath}q_{kl}$.

### 7. At the frame rungs the manufacturing is a projection

At the vector and spinor rungs the velocity is a *direction*, not a gradient — $A_{\imath}/\varrho$ at Proca, $ic\tilde U_{\Psi,\mathrm{b}}^{-2}$ at Dirac — and a direction has no potential to differentiate, so there is no gradient-kind guidance relation to differentiate. What the rung has is a second-order equation for the field, and the fluid's acceleration law is its component transverse to the flow: a projection because the equation is already second order and the projection is what extracts the fluid's content from it. The projection's price: it is defined only where the frame exists and only along the directions the flow selects, so it is the weakest of the three fillings — the scalar rung's is a variation's consequence, the frame rung's a projection, and only the first is close to a coordinate's equation. At Proca the mass term is algebraic in the field and depends on the scale, so the scale's equation is second order while the direction is cyclic and has a transport; the fluid reads the acceleration from the second-order equation because the first-order one is the transport. The article does not claim the projection is a differentiation.

### 8. At the matrix rung the separation is total: an algebraic guidance and a balance

The word is $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$; the algebraic term $V(P)$ contains no frame, so the frame is cyclic and the eigenvalues are not — the scalar division one group up, with the frame in the phase's role and the eigenvalues in the scale's. The frame's Euler–Lagrange equation is the guidance equation and it is algebraic rather than a divergence:

$$
\Omega_{\imath,kl}=M_{kl}/q_{kl},\qquad q_{kl}=\rho_{k}-\rho_{l},
$$

with $M_{kl}$ the pair momentum — because the frame enters through the *first-order* covariant derivative $D_{\imath}P$, so the variation relates $\Omega_{\imath}$ to $D_{\imath}P$ algebraically. It is first order in the sense that matters (no second derivative) and not a divergence, because the object it solves for is a connection and not a gradient — the one place the first-order equation's *shape* differs. Differentiating it and using the eigenvalues' second-order equation gives the pair's momentum balance,

$$
\partial_{\jmath}\Pi_{\imath,kl}=(\text{curvature term})+(\text{transport term})+(\text{product-rule term}),
$$

with the three kinds assigned as in the table. The spare derivative is spent the same way; only the shape of the first-order equation changed. And here the manufactured equation is a balance, not a law — S4 produced the equation, and S5 says what kind it is; the manufacturing does not know whether the flow is internal.

### 9. The counterfactual, and the classical layer where there is nothing to spend

A phase potential — $V$ containing $\cos\theta_{\mathrm{pha}}$, as a Josephson or axionic coupling would — makes $\partial L/\partial\theta\neq0$, so continuity gains a source:

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}J_{\imath}=\frac{\partial V}{\partial\theta_{\mathrm{pha}}} .
$$

Still first order, the source algebraic, so the spare derivative survives; a phase potential does not destroy it, it gives continuity a source. A stronger counterfactual does destroy it: a phase entering the kinetic term twice differentiated would make its equation second order and continuity no longer a conservation law — the corpus has no such rung, and the counterfactual marks where the premise is used. The conclusion in one line: the order of a coordinate's equation is decided by whether the action contains the coordinate, and the acceleration law is manufactured from the coordinates it does not contain.

The classical fluid is the degenerate case: the flow element $\tilde V_{\Phi}=i\,e_t+\vec v$ has no phase coordinate, hence no coordinate one order below anything. Its trajectory derivative is the pairing $\langle\tilde V_{\Phi},\tilde\nabla_{\Phi}f\rangle_{\natural}=\partial_{t'}f+\vec v\cdot\nabla f=\mathrm{D}_{\mathrm{mat}}f$, and Euler's equation $\mathrm{D}_{\mathrm{mat}}\tilde V_{\Phi}=-\vec\nabla_{\Phi}p_{\mathrm{th}}/\rho_{\mathrm{mass}}+\vec f_{\mathrm{ext}}$ holds because the left side *is* the acceleration of the markers by definition — the manufacturing returns a definition, and the content is on the right side, which is why a classical fluid needs the pressure as an extra datum. The difference from the field is the constant on the temporal slot: with a phase the derivative is a frequency and the guidance is first order; with $ic$ the first-order statement is a divergence, and differentiating a divergence does not produce an acceleration law. Viscosity is the opposite failure: a dissipative term has a fixed sign under $t'\mapsto-t'$ while anything manufactured from an action is even, so it is inserted on the right-hand side — the classical layer exhibits S4's two boundaries, a first-order equation with nothing below it and a term with nothing above it.

### 10. The order table across the ladder

| rung | cyclic coordinates | the first-order equation | the second-order equation | the manufacturing |
|---|---|---|---|---|
| Schrödinger | phase | continuity | amplitude, the quantum Hamilton–Jacobi equation | gradient of the amplitude's equation, after differentiating the guidance relation |
| Klein–Gordon | phase | continuity | amplitude, the mass shell | the same, with $\gamma^{-1}=\operatorname{sech}\theta_{\mathrm{rap}}$ in the force |
| Dirac | phase, rotor | charge continuity; the rotor's transport | the field's equation (rank 3 of 4) | projection of the frame's equation along the flow |
| Proca | the direction | the direction's transport | the field's equation, second order in $A$ | transverse projection of the frame's equation |
| $\mathrm{SU}(4)$ | the frame | the guidance equation, algebraic | the eigenvalues' equation, $\Box_{\Phi}\rho_{k}$ sourced | derivative of the algebraic guidance |

The invariant is that the number of first-order equations equals the number of cyclic coordinates at every rung; the manufacturing operation is not invariant — the spare derivative is always there, and what is done with it is a fact about how the rung encodes the velocity. The Dirac entry needs a footnote about rank, not order: its action is first order, so its Hessian vanishes and the order language is replaced by the kinetic matrix's rank (three of four), and the rank test belongs to the criterion article, not this one. The acceleration law's warrant is a function of the order structure alone, and a scalar rung's Euler is "more derived" than a vector rung's only in this precise sense: one is a differentiation of an equation of motion, the other a projection of one.

## What the Article Does Not Claim

- It does not claim "Euler is differentiated" derives a new law: it derives an equation already implied by the rung, exactly, and the claim is about where the equation comes from.
- It does not claim every rung's acceleration law comes by differentiation: the vector and spinor rungs' is a projection, stated three times because "manufacturing" is not a synonym for "differentiation".
- It does not claim the spare derivative is a conserved quantity in any deeper sense: it is an order count, not a Noether charge — what is conserved is the number of derivatives across the manufacturing, an identity about operations.
- It does not claim the order accounting replaces the rank test: the Dirac rung passes the order accounting and fails rank, and a complete declension runs both.
- It does not claim the phase-potential counterfactual is a corpus result: it marks a premise, and no such rung exists here.
- It does not claim the three kinds of term are exhaustive: a transport law with a source, a nonlocal term or a constraint produces others, and only the product-rule prohibition survives.

## Five-Sentence Summary

1. The order of a coordinate's equation is set by the first term of its Euler–Lagrange equation, so a cyclic coordinate's equation is a divergence one order low.
2. Three of four factors are cyclic — phase, boost, rotor — because nothing invariant can be built from a unit element, while the scale is not, so each rung has three first-order equations and one second-order one.
3. The first-order equation leaves one derivative unspent, and at the gradient rungs differentiating the guidance relation and substituting the Hamilton–Jacobi equation yields Euler with the quantum force, an identity quoting no residual.
4. Differentiating a transport law yields acceleration, transport and product-rule terms, and the product-rule term is never a force; at the frame rungs the manufacturing is instead a transverse projection, and at the matrix rung the derivative of an algebraic guidance gives a balance.
5. The number of first-order equations equals the number of cyclic coordinates at every rung, and the manufacturing operation differs because the rungs encode the velocity differently.

## One-Sentence Version

The polar word leaves the phase and frame cyclic, their equations one order low, and the acceleration law is manufactured from the derivative they leave spare — differentiated at the gradient and matrix rungs, projected at the frame rungs — never varied.

## What This Simplification Omits

- The introduction's framing and position, the conventions on the algebra and the material sector, the "what the third equality hides" expansion in full, the classical layer's linearisation paragraph (Hopf, Burgers, KdV) and the quaternion-product remark, the adds-and-relabels ledger, and the open questions, summary, notation table and further reading.

Kept: the Euler–Lagrange order argument; the four-factor cyclicity table; the scale's equation; the phase's continuity with its three-rung honesty; the three-equality manufacturing chain; the three-kinds table with the matrix correspondence; the projection at frame rungs; the matrix rung's algebraic guidance and balance; both counterfactuals; and the order table with its invariant.
