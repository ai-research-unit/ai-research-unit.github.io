# __Base-Valued versus Internal Flow Velocity: A Test Separating Force Laws from Momentum Balances (simplified)__

----> <a href="../articles_physics/base-valued-versus-internal-flow-velocity-a-test-separating-force-laws-from-momentum-balances.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Whether a rung's fluid ends in a force law or in a momentum balance is decided at the first line of the derivation by a property of the velocity the rung supplies: is the fluid's velocity a single distinguished vector of the base, or a family of internal elements indexed by the base's directions? — and because a force law is an equation for the acceleration of a trajectory, while an internal velocity supplies no tangent vector to differentiate along, the matrix rung's equation relates a momentum's divergence to a curvature and is not an equation for an acceleration.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The test, as two clauses

The base is the material sector $\mathbb{B}_{\Phi}$ with gradient $\partial_{\imath}$, $\imath\in\{t,x,y,z\}$; the fibre is whatever the rung's word puts over the base (a phase circle, a frame, an $\mathrm{SU}(4)$ frame). A base vector is a section of $T\mathbb{B}_{\Phi}$: at each point one element of the tangent space, differentiable along itself. An internal element is a section of a bundle whose fibre is an algebra, its derivative along a base direction being a covariant derivative on the fibre. A connection is neither: it assigns one algebra element *per base direction*, a one-form with values in the algebra — it has four components where a base vector has one, and its index is a base index.

| clause | the question | what passing means |
|---|---|---|
| first | does the rung supply a *distinguished* base vector to be the flow? | the velocity is one vector field, not a family indexed by directions |
| second | is the velocity's value at each point an element of the base's tangent space? | the velocity can be differentiated along itself |

A force law is $a_{\imath}=F_{\imath}/m$ — an acceleration equated to a force, the acceleration being a derivative along a base vector. A momentum balance is $\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath}\Pi_{\jmath\imath}=\mathcal F_{\imath}$ — a divergence of a flux equated to a source, with no trajectory anywhere. Both are equations of motion; only the first is an equation for a worldline.

The first clause fails at the matrix rung structurally: $\Omega_{\imath}$ is indexed by $\imath$, there are four of them, and none is distinguished by the rung — "along itself" would require choosing one member as *the* direction, which the rung does not do. The second fails for any internal velocity: an internal value is not a tangent vector, so the derivative along the flow would be a covariant derivative on the fibre. The clauses are stated separately because the corpus's shorthand — *in* the base or *on* it — fuses them, and a future rung could fail only one. What the test does not ask: whether the rung is non-abelian, whether the fibre is trivial, whether the group is compact, how many internal indices the velocity carries — those are properties of the fibre, and the test is about the base.

### 2. Three encodings, three verdicts

| rung | the velocity | a distinguished base vector? | a base-valued value? | the verdict |
|---|---|---|---|---|
| Schrödinger, Klein–Gordon | $\vec\nabla_{\Phi}S/m$, $\partial_{\imath}S/m$ | yes, the gradient | yes | force law |
| Dirac, Proca | $ic\tilde U_{\Psi,\mathrm{b}}^{-2}$, $A_{\imath}/\varrho$ | yes, the frame's direction | yes | force law |
| $\mathrm{SU}(4)$ | $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ | no, four members, none distinguished | no | momentum balance |

The gradient rungs pass because a gradient of a scalar is a vector: $\vec\nabla_{\Phi}S$ is one field, distinguished by being the gradient of the action, tangent to the base, and $\vec v\cdot\vec\nabla_{\Phi}$ is a derivative along $\vec v$ because $\vec v$ is a base vector. The frame rungs pass because a direction is a vector: $A_{\imath}/\varrho$ is a unit vector at each point, distinguished by the field — and although the velocity being a direction rather than a gradient is why their manufacturing is a projection, the test's verdict is the same, because the direction is a base vector; S5 is about *where* the velocity lives, not *how* the law is obtained. The matrix rung fails both: $\Omega_{\imath}$ has a base index and an algebra value, its four members are the four directions' worth of frame change, none is distinguished (the frame's eigenvalue decomposition picks no base direction), so the rung has a connection and not a velocity — a fluid *on* the material sector (its variables are functions on the base) and not *in* it (they are not tangent to the base).

### 3. Why an internal velocity has no material derivative

For a base-valued velocity $u_{\imath}$ the material derivative of any quantity $\mathcal Q$ is

$$
\frac{\mathrm{D}\mathcal Q}{\mathrm{D}\tau}=\sum_{\imath}\varepsilon_{\imath}u_{\imath}\partial_{\imath}\mathcal Q ,
$$

and it exists because $u_{\imath}$ is a vector: the contraction eats the index; the acceleration is $\mathrm{D}u_{\imath}/\mathrm{D}\tau$, and a force law says it equals a force over a mass. Run the construction with $\Omega_{\imath}$ and it stops at the first symbol: the nearest analogue is $\sum_{\jmath}\varepsilon_{\jmath}u_{\jmath}\partial_{\jmath}\Omega_{\imath}$, but there is no $u$ — the only velocity-like object is $\Omega$ itself, and contracting it with $\partial$ would require choosing one of its four members as the direction, the very choice the rung does not make.

The honest repair fails: one *can* write $\sum_{\jmath}\varepsilon_{\jmath}\Omega_{\jmath}D_{\jmath}\Omega_{\imath}$, but the result contracts a one-form with a covariant derivative and produces a two-form, its meaning a curvature's derivative rather than a trajectory's acceleration, and it carries no trajectory — calling it an acceleration would be a naming, not a derivation.

What the rung has instead:

$$
\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath}\Pi_{\jmath,\imath,kl}=[\text{curvature}]_{kl}+[\text{transport}]_{kl}+\Omega_{kl}\partial_{\imath}q_{kl},
$$

a divergence of a matrix-valued flux equated to a matrix-valued source — a conservation law for the fibre's momentum, holding at every point. A force law would say how a test trajectory accelerates; the balance says how the field's momentum is transported; the two answer different questions and neither implies the other. The structural reason: a trajectory is a curve in the base with a base-vector tangent, and the matrix rung's fluid has no curve because it has no flow — the word decomposes the field into a frame and four densities, and neither carries a preferred base direction. A fluid without a direction has no streamlines, and without streamlines no acceleration along them.

### 4. The discriminator is not abelian-ness

The natural hypothesis — force laws are abelian, balances non-abelian — is false, and the corpus has both counterexamples. Wong's equations (a particle with an $\mathrm{SU}(2)$ charge moving on the base) are a force law, $\dot u_{\imath}=g\sum_{a}\sum_{\jmath}\varepsilon_{\jmath}Q_{a}F_{a,\imath\jmath}u_{\jmath}$ with $\dot Q_{a}$ given by the bracket — non-abelian and a law, because $u$ is a base vector and only the charge is internal. A $\mathrm{U}(1)$ connection $A_{\imath}$ is an internal velocity with values in $\mathfrak{u}(1)$, and its equation $\sum_{\jmath}\varepsilon_{\jmath}\partial_{\jmath}F_{\jmath\imath}=j_{\imath}$ is a balance — abelian and a balance, because the velocity is internal.

| | base-valued velocity | internal velocity |
|---|---|---|
| abelian fibre | a charged dust with a $\mathrm{U}(1)$ charge: force law | the $\mathrm{U}(1)$ connection itself: balance |
| non-abelian fibre | a particle with an $\mathrm{SU}(2)$ charge, Wong's equations: force law | the $\mathrm{SU}(4)$ frame's connection: balance |

The horizontal axis decides, the vertical does not. The corpus's own wording says this: in Wong's equations the velocity is a vector on the base and the charge is a matrix in the fibre, whereas in the primordial fluid the velocity *is* the matrix — not a vector velocity with extra indices but a different kind of object, and the kind decides. The table must not be read as saying an internal velocity's equation is "really" a force law in disguise, or vice versa: the two equations have different logical forms.

### 5. What each verdict buys, and what an internal rung loses

A force law buys trajectories and the classical vocabulary — a mass shell, a conserved energy and momentum per worldline, a test particle — so the gradient and frame rungs' fluids are fluids in the classical sense, their Euler equations being equations for streamlines, and a streamline a worldline. A balance buys a conservation law per point and the field-theoretic vocabulary — a conserved stress, a conserved momentum density, the fibre's momentum transported and created only by curvature — so the matrix rung's fluid has densities, fluxes and sources and no streamlines. It is not less than a fluid; it is a fluid of a different kind. The honest asymmetry: a force law determines a trajectory from initial data, a balance a field from initial data and boundary conditions — different kinds of prediction, and "which predicts more" has no answer until the comparison is made prediction by prediction. What the internal rung loses is the material derivative, and with it the acceleration slot as an equation for a rate: the six slots survive, but the acceleration slot's content is a balance's divergence, not a trajectory's rate.

### 6. The corpus's instance, and the natural objections

The matrix rung is the corpus's one internal-velocity fluid: $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$, densities the four eigenvalues, "velocity" $\Omega_{\imath}\in\mathfrak{u}(4)$, the manufactured equation the pair's momentum balance. Why the eigenvalues cannot supply the flow: their gradients are base vectors, but no one of them is distinguished — the four are symmetric under the frame's permutations and the algebraic term is symmetric up to the recorded splitting, so choosing one would be a choice the rung does not make; a gradient of a symmetric function of the four is the direction in which that function changes, not the fluid's velocity. Why the frame cannot either: an $\mathrm{SU}(4)$ element has no preferred vector — its action is a rotation, and a rotation in four dimensions has no axis the way one in three does — so the connection is the closest thing to a velocity the rung has.

The phrase does not demote: *on* is not "not really a fluid"; the balance is the strongest statement the corpus makes about the primordial fluid's dynamics, and it is a balance because the physics is a balance. Objection — "the real velocity is whatever moves the energy": at this rung the energy flux $\Pi_{\imath,kl}$ is matrix-valued too, so there is no base-valued energy current for the internal velocity to stand in for; the test is not a choice of variables but a statement about what the rung contains. Objection — "then drop the word velocity": the word is retained with its meaning narrowed — the velocity is the object entering the transport terms, and here that is a connection. Objection — "does the test depend on the chart?" No: both clauses are chart-independent statements about the bundle, and the word's singular locus does not affect the verdict, which is about the velocity's *type*.

### 7. Three limits the test has to survive

The massless limit answers "no" by having no velocity to sort: at $m=0$ there is no rest frame, the boost chart does not exist, and the velocity is not a section of anything — the question is not reached, and this is one of the few places where the honest answer to a two-way test is that the object has left its domain. In one spatial dimension the first clause is vacuous: a one-form in one dimension is always closed, every flow is a gradient and irrotational, and the answer is "base-valued" before the field is inspected; what decides there is the pressure alone — no pressure gives Hopf's equation, a diffusive term Burgers', a dispersion Korteweg–de Vries, the last the only one with a soliton — so the test must be applied in two or more spatial dimensions. The condensate is where the two answers coincide and the objects differ: the Gross–Pitaevskii velocity $(\frac{1}{2\pi m})\vec\nabla\theta$ is a gradient, base-valued, with a law, but the condensate has a healing length set by the interaction and the density, and the reading's field has no such length — the formulas agree and the objects do not, and the healing length is the test that shows it. None of the three limits is about a group: one is decided by the mass, one by the dimension, one by the interaction.

## What the Article Does Not Claim

- It does not claim a momentum balance is a defective force law: they are different logical forms, and a balance is the correct form at a rung with no flow; the ladder is not a ranking.
- It does not claim the test is a theorem: it is a diagnosis agreeing with the corpus's five rungs and the table's four cells, and it states what would refute it — an internal velocity whose equation is a trajectory's, or a base-valued velocity whose equation is a balance.
- It does not claim a non-abelian charge makes an equation a balance: the vertical axis is inert.
- It does not claim the matrix rung's fluid has no velocity in any sense: it has one in the narrowed sense, and that object is a connection, not a vector.
- It does not claim the eigenvalues supply no dynamics: they do — their equation is second order and sourced; what they do not supply is a direction.
- It does not claim the balance's three terms are settled here: their assignment belongs to the primordial force law article.

## Five-Sentence Summary

1. The test has two clauses — a distinguished base vector, and a base-valued value — and the gradient and frame rungs pass both while the matrix rung fails both.
2. The matrix rung's object is a connection, one algebra element per base direction, so it has no single direction and cannot be differentiated along itself.
3. Without a velocity there is no material derivative, so the manufactured equation is a divergence of a matrix-valued flux equated to a matrix-valued source, not an acceleration equated to a force.
4. The discriminator is where the velocity lives, not abelian-ness: Wong's non-abelian equations are a law, a $\mathrm{U}(1)$ connection's equation a balance.
5. A balance is a law of a different kind — it determines a field, not a trajectory — and the test is falsifiable in both directions.

## One-Sentence Version

A fluid's force law requires a distinguished, base-valued velocity, and where the rung supplies only a connection — one algebra element per base direction, as at the matrix rung — the manufactured equation is necessarily a momentum balance, and the group's size has nothing to do with it.

## What This Simplification Omits

- The introduction's framing and position as S5, the conventions on the fibre and connection, the objections section in full, the adds-and-relabels ledger, and the open questions, summary, notation table and further reading.

Kept: the two-clause test with its force-law and balance definitions and the "does not ask" list; the three-encoding table; the material-derivative construction with the failed repair; the balance display; the two-by-two table with Wong's and $\mathrm{U}(1)$ counterexamples; what each verdict buys; the eigenvalue and frame objections; the three limits (massless, one dimension, condensate); and every qualification.
