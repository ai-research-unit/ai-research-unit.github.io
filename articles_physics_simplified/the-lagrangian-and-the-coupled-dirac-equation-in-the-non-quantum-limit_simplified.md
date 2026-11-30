# __The Lagrangian and the Coupled Dirac Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-coupled-dirac-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The parent prints two actions, one for the operator setting with the frame's gradient terms and one boxed without them, and the boxed action is the non-quantum one because the deleted terms are exactly the quantum potential's in the spin-half-fluid form: three gradients, all order two, and nothing else.

**Symbols:** $S_{\mathrm{op}}$ the operator-setting action and $S_{\mathrm{box}}$ the boxed one, $S_{\mathrm{box}}=\int d^{4}\varrho[-\frac{h}{2\pi}c\rho_{\mathrm{num}}\partial_{r_t'}\theta_{\mathrm{pha}}-\rho_{\mathrm{num}}V-mc^{2}\varrho^{2}]$ with $\rho_{\mathrm{num}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$; $\varrho$ the scale, $\theta_{\mathrm{pha}}$ the phase, $\theta_{\mathrm{rpd}}$ the rapidity, $\theta_{\mathrm{axr}}$ the rotor's angle; $V$ the potential; $ϙ=-q$ the parent's coupling letter, with $q$ the charge, $\vec A$ the vector potential, $\vec\pi=\vec p-q\vec A$ and $\mathcal E=E-q\omicron_{\mathrm{pot}}$ the mechanical variables; $\epsilon$ the slowness parameter.

## The Load-Bearing Ideas

### 1. The two displays, and the whole premise

The operator-setting action carries terms in $\vec\nabla_\Phi\varrho$ and $\vec\nabla_\Phi\theta_{\mathrm{pha}}$; the boxed action keeps only the phase's rate, the frame potential and the mass term. The parent states that the gradient terms are the quantum potential's in the spin-half-fluid form, and that is the article's entire premise: the boxed action is the operator-setting action with those terms deleted. Unlike the scalar families, where the deleted term sits in the same display as the rest, here the two displays are printed side by side, so the limit's ledger is an inspection and not a reconstruction — the only family in the corpus where that is true.

### 2. What is deleted, and what survives

$\Delta S=-\int d^{4}\varrho[\text{terms in }\vec\nabla_\Phi\varrho,\vec\nabla_\Phi\theta_{\mathrm{rpd}},\vec\nabla_\Phi\theta_{\mathrm{axr}}]$ — three gradients and not eight: the phase's gradient is not among them, and neither are the rotor's angles, because those enter the one-form and not the potential. The ledger: the $\lvert\nabla\varrho\rvert^{2}$-type term at order $2$ was the density's curvature, the scalar quantum potential; the $\lvert\nabla\theta_{\mathrm{rpd}}\rvert^{2}$-type at order $2$ was the velocity field's curvature; the $\lvert\nabla\theta_{\mathrm{axr}}\rvert^{2}$-type at order $2$ was the spin field's curvature. All three are order two and quadratic in gradients, so the deletion removes the entire order-two content and nothing else, and their size is the free size, $\epsilon^{2}$ against the leading term. What survives is one term linear in the phase's rate, the frame potential and the mass term: the surviving action is first order in the phase and algebraic in the frame, so its Euler–Lagrange equations are the guidance equation and the constraints.

### 3. The coupling's reach is fixed by type

| Bracket | Type | Temporal slot | What the potential does |
| --- | --- | --- | --- |
| scale | real central scalar | density | nothing |
| phase | central imaginary | guidance | shifts the momentum |
| boost | Hermitian | spatial slots | shifts the velocity |
| rotor | real vector part | none | nothing |

The potential is central and Hermitian, so it joins the phase bracket where the momentum is read and the boost bracket where the velocity is read; it cannot join the scale's, which is real central, and it cannot join the rotor's, which is a real vector part. In the one-form the only change is $d\theta_{\mathrm{pha}}\mapsto d\theta_{\mathrm{pha}}-\frac{2\pi ϙ}{h}\tilde A_\Phi$, and the rotor's term is untouched because the connection is central. Hence the density and the spin direction are exactly where the coupling does not reach; order zero's polarisation condition is unaffected, order one's density law is unaffected except through the velocity it carries, and order one's velocity law carries the connection.

### 4. Cost and gain

It costs the spin's curvature and the velocity's curvature — the order-two terms that would bend the density, the velocity field and the spin's frame. It costs nothing of the coupling, since the potential sits in the phase and boost slots while the deleted terms are gradients of the scale, the rapidity and the rotor angle — the two sets are disjoint. It buys the constraint structure as an exact statement: the boxed action's equations are the frame's algebra and the guidance equation, both exact about the chart, whereas a principle that kept the gradients would have a quantum potential in the way. It buys the comparison above, which no other family can make by inspection.

### 5. The variation: seven momenta and two evolution equations

The boxed action is first order in seven of the eight coordinates, containing $\partial_{r_t'}\theta_{\mathrm{pha}}$ and no other rate, so seven momenta are $p_x=A_x(q)=0$ or fixed, and the phase gives the one non-trivial momentum $p_{\theta_{\mathrm{pha}}}=-\frac{h}{2\pi}c\rho_{\mathrm{num}}$. The Euler–Lagrange equations of the density and the guidance angle give the two evolution equations, the continuity equation for $\rho_{\mathrm{num}}$ and the guidance equation; the six remaining equations are the vanishing momenta. No boundary term appears, because a first-order action has no second derivative to integrate by parts, so the variation produces no surface term and no boundary condition. No multiplier is introduced: the parameterisation is exact, so the unit conditions of the boost and the rotor hold identically, and the constraints are the frame's algebra — the rapidity, the boost's axis and the rotor's three angles determined by the coordinates they are conjugate to.

### 6. Currents, and what survives

The phase's momentum is $-\frac{h}{2\pi}c\rho_{\mathrm{num}}$, so the particle density is $\rho_{\mathrm{num}}=\varrho^{2}\cosh\theta_{\mathrm{rpd}}$ and the charge density follows, untouched by the coupling. The spin current is the free one, the rotor's conjugate momentum $-\frac{h}{2\pi}c\varrho^{2}\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}$, because the rotor's bracket is a real vector part and the connection is central. The mass term removes the phase from the dynamics of the density and puts it into the guidance equation, so the charge is conserved without the mass appearing in its conservation law; the energy carries the mass. Covariance survives: the parent action is invariant and the limit touches no term, so the truncated functional is invariant and the truncation cannot break the local symmetry, because there is no truncation.

## What the Article Does Not Claim

It does not derive the force: the type table says where the potential acts, not what the resulting motion is — the force is read from the gradient of the mass shell, in the equation-route companion. It does not settle the constraint algebra: whether the six constraints are first class or second class is the parent's central open question, and the limit inherits it. It does not produce a second current: the action has one symmetry and the word has two flows, and the mismatch is inherited. It does not make the anomalous moment appear: the rotor's bracket is unreachable by the coupling, so the boxed action has no slot for a moment that rotates the spin independently of the boost. It does not select a class of solutions, because it is not an approximation to anything: nothing is lost and nothing gained. The word exists where $N(\tilde\Xi)\ne0$, and the action is written in the chart's eight real coordinates.

## Five-Sentence Summary

1. The boxed action is the operator-setting action with the frame's gradient terms deleted, and those terms are the quantum potential's.
2. Three quadratic gradient terms go, all at order two — the curvatures of density, rapidity and rotor angle — and nothing else.
3. The potential reaches the phase and boost brackets and never the scale or rotor brackets, so the charge and the spin current are untouched.
4. The variation gives seven fixed or vanishing momenta, one momentum $-\frac{h}{2\pi}c\rho_{\mathrm{num}}$, and two evolution equations, with no boundary term and no multiplier.
5. Covariance survives exactly, while the constraint algebra, the force and any anomalous moment remain outside the article's reach.

## One-Sentence Version

The coupled Dirac non-quantum limit is the parent's boxed action, obtained by deleting three quadratic frame gradients — the quantum potential's terms — which leaves the guidance equation and the frame's constraints exact while the coupling reaches the phase and boost brackets only.

## What This Simplification Omits

- The conventions section; the notation table and further reading; the verification notes; the extended discussion of the Madelung–Takabayasi correspondence.

Kept: the claim; the symbol list; both displays and the premise; the deletion list and the three-row ledger; the bracket table and the type argument; the cost-and-gain accounting; the variation with its momentum count; the currents and the mass term's role; every non-claim and the domain restriction.
