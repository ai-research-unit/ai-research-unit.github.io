# __The Tree-Level Fluid Above $M_{\mathrm{VR}}$: Vorticity Without Velocity, Two Pressures and the Exchange That Stays__

----> <a href="../articles_physics_simplified/the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The $\mathrm{SU}(4)$ fluid article](su4-fluid-equations-from-the-primordial-action.html) reads the full action as a fluid and evaluates its labels at a condensate. **What is that fluid at tree level, at the phase's own vacuum, where the condensate is zero?**

**The answer, in one table.** The sections below unpack these six rows; each carries its own display, and the substitution can be read down one side of the page.

| | the parent, at a condensate | this article, at $\Xi=0$ |
|---|---|---|
| **velocity** | the condensate's frame derivative, twelve physical directions | **undefined**: the polar frame degenerates, so the velocity is a gauge artefact |
| **vorticity** | the connection's curvature, dynamical, sourced | **unchanged**: dynamical, sourced, self-transporting |
| **stratification mass** | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$, six heavy vectors | **zero, identically** — not because $g_{4}=0$ but because all $\rho_{k}$ are equal |
| **pressures** | four, three sound speeds, one mixing angle | **two**, the traceless one threefold in the chart: $2\mu_{\Xi}$ and $2(\mu_{\Xi}+4\mu_{s})$ |
| **continuity** | covariant, with the exchange term | **covariant, with the exchange term** |
| **charges** | none — no combination of currents closes | **none, and for the same reason** |

**The thesis.** At tree level above $M_{\mathrm{VR}}$ the fluid has **vorticity and no velocity**: the symmetric phase has no condensate, so there is no frame to flow, and the only fluid object with content is the connection's curvature. **That is the exact mirror of the eight earlier rungs**, where the velocity was primary and the vorticity was derived — and it is the reason this chart is worth writing at the phase's vacuum and not only at a condensate.

**Two rows of the table look like the force-free article and are not, so read them together.** *Stratification mass: zero* appears in both, and the two zeros have different causes: at $g_{4}=0$ the coefficient vanishes, while here the coefficient is nonzero and the weight vanishes. **A zero produced by the coupling and a zero produced by the state are different zeros**, and only the first is a property of the theory.

**The scope.** Above $M_{\mathrm{VR}}$ only: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, fifteen massless connections, sixteen massless Weyl fields, sixteen real scalars. **The chart is an exact reparametrisation and therefore holds at every order in the coupling**; what "tree level" removes here is three numbers — the running, the anomaly and the zero-point sum — and no fluid statement changes because of them (§*What the Tree Level Does Not Change*).

**Position.** Third article of this category: [the action](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html) writes the functional, [the field equations](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html) solve it, and this one reads the solutions as a fluid. **Its parent is [the $\mathrm{SU}(4)$ fluid article](su4-fluid-equations-from-the-primordial-action.html) and its sibling at $g_{4}=0$ is [the force-free fluid](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html).**

**The received letters, recorded once.** The literature writes the sixteen scalar components φ; this article writes the components $\Xi_i$ of the condensate $\Xi$.

## The Chart at the Vacuum, and the Degeneracy That Is Physical

**The polar decomposition, and where it fails.**

$$
\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger},
\qquad
P=\operatorname{diag}(\rho_{1},\dots,\rho_{4}),
\qquad
\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}} .
$$

**At $\Xi=0$ every $\rho_{k}$ vanishes and the frame is undetermined**, so $U_{\mathrm{frm}}$ is an arbitrary unitary and $\Omega_{\imath}$ is a pure gauge artefact: with $A=0$ it is the Maurer–Cartan form $U^{\dagger}\partial_{\imath}U$, which is a pure gauge configuration and carries no physical flow. **The chart is not wrong at the vacuum; it is degenerate there**, and the degeneracy is the statement that the symmetric phase has no flow.

**The degeneracy is not a defect of the reading, and the parent article says why in one line.** At $\rho_{k}=\rho_{l}$ the frame's identification of that pair fails and the connection's coupling to it vanishes. **The chart's singularity and the restoration of the symmetry are the same point**, so a chart that is regular at $\Xi=0$ would be a chart that cannot see the symmetry.

**The count survives the degeneracy, and that is the useful part.** Four labels plus twelve frame directions is sixteen at the vacuum as anywhere else; **what changes is not the count but which of the sixteen is physical.** At the vacuum the twelve are pure gauge and the four are the scalars' radial directions, so the physical content is sixteen scalars and no flow.

**The kinetic term in the chart, at the vacuum, in one line.**

$$
\operatorname{tr}\bigl(D_{\imath}\Xi\bigr)^{\dagger}\bigl(D_{\imath}\Xi\bigr)
=\sum_{k}\bigl(\partial_{\imath}\rho_{k}\bigr)^{2}
+\sum_{k\ne l}\bigl|\Omega_{\imath,kl}\bigr|^{2}\bigl(\rho_{k}-\rho_{l}\bigr)^{2}.
$$

**At $\rho_{k}=0$ the second sum vanishes identically**, because every weight is a difference of two labels. **So the connection decouples from the scalar at the vacuum**, and the decoupling is exact rather than approximate: it is a factor, and the factor is a difference of equal numbers.

## The Vorticity, the Euler Equation, and the Exchange That Stays

**Three statements from the parent, unchanged, and one of them is the phase's whole fluid content.**

**The Euler equation is the Yang–Mills equation, sourced and self-transporting.**

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath},
\qquad
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}
=-g_{4}\sum_{\imath}\varepsilon_{\imath}f_{abc}A_{b,\imath}F_{c,\imath\jmath}+g_{4}j_{a,\jmath}.
$$

**The middle term is the exchange**, and at tree level it is present at full strength: **nothing in the corner suppresses it**, because the corner is a loop cut and the exchange is a classical term. **It is the same real number $-g_{4}$ that appears in the continuity equation's failure and in the Bianchi identity's**, and the three occurrences are one object counted three ways.

**Continuity is covariant and its ordinary version fails.**

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}j_{a,\imath}
=-g_{4}\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}\ne0 .
$$

**The failure is on shell and it is the exchange**: the fluid carries the charge it responds to, so it transports its own current. **At the phase's vacuum the current's scalar piece vanishes** — it is bilinear in $\Xi$ and carries a derivative — **so the current is the fermions' alone**, and the failure is the fermions' exchange with the flow.

**There is still no charge, and the argument is the algebra's.** A closed combination would need $\sum_{a}c_{a}f_{abc}=0$ for every pair, i.e. a central element of $\mathfrak{su}(4)$, and there is none. **So the fifteen transport one another and conserve nothing**, exactly as in the parent and exactly as in the force-free case — **the one place where the two extremes of the coupling agree.**

**At $g_{4}=0$ all three statements collapse together**, because the exchange is one factor. **The comparison is the article's sharpest**: the far end of the coupling ($g_{4}=0$) and the near end (tree level, full $g_{4}$, zero condensate) give the same verdict on charges and opposite verdicts on the vorticity's dynamics. **The reason is that the charge depends on the coupling and the vorticity depends on it too** — so the shared verdict is a coincidence of two different causes.

## The Stratification Mass: Zero for a Reason That Is Not $g_{4}=0$

**The parent's mass formula, and what the vacuum does to it.**

$$
m^{2}_{kl}=g_{4}^{2}\bigl(\rho_{k}-\rho_{l}\bigr)^{2}.
$$

**At the vacuum every difference vanishes, so all six off-diagonal connection directions are massless.** The formula is the parent's, the coupling is at full strength, and the mass is zero because the fluid is unstratified. **The six heavy vectors of the broken phase are therefore heavy only below $M_{\mathrm{VR}}$**, and their lightness above it is a statement about the state and not about the coupling.

**This is where a reader is most likely to lose the plot, so it is worth a paragraph.** Three statements sound alike and are different. *The vector mass is forbidden*: no coefficient makes $m^{2}A^{2}$ invariant, which is a theorem. *The vector mass vanishes at the vacuum*: the formula's weight is zero, which is a property of the state. *The vector mass vanishes at $g_{4}=0$*: the coefficient is zero, which is a property of the corner. **Only the first is a statement about the group**, and the second is the one that holds above $M_{\mathrm{VR}}$.

**The counting consequence is immediate and it is checked against the phase's dof count.** Fifteen massless connections contribute $30$ polarisations; the sixteen scalars contribute $16$; the sixteen Weyl fields $32$; and $30+16+32=78$. **Nothing is eaten, so no longitudinal mode is borrowed**, and the $78$ is the symmetric-phase count of [the mass content](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html).

**The objection.** *A "stratification mass" that is zero at the phase's own vacuum is a formula about a phase the article is not in.* **It is a formula about both phases and it is evaluated here at the one this category is about**: above $M_{\mathrm{VR}}$ the fluid is unstratified, so the formula's content is its *vanishing*, and the six-vector spectrum is the below-$M_{\mathrm{VR}}$ illustration the parent borrows. **The article's claim is the negative one: above $M_{\mathrm{VR}}$ there is no stratification to weigh.**

## The Equation of State: Two Pressures and Not Four

**The potential in the label chart, at the vacuum.**

$$
V=\mu_{\Xi}\sum_{k}\rho_{k}^{2}+\mu_{s}\Bigl(\sum_{k}\rho_{k}\Bigr)^{2}
+\lambda_{1}\sum_{k}\rho_{k}^{4}+\lambda_{2}\Bigl(\sum_{k}\rho_{k}^{2}\Bigr)^{2}
+\lambda_{3}\Bigl(\sum_{k}\rho_{k}\Bigr)^{2}\sum_{k}\rho_{k}^{2}+\lambda_{4}\Bigl(\sum_{k}\rho_{k}\Bigr)^{4}.
$$

**The parent's four pressures are the four eigenvalues of $\partial^{2}V/\partial\rho_{k}\partial\rho_{l}$, and at $\rho=0$ that matrix is two blocks.** The Hessian is

$$
\frac{\partial^{2}V}{\partial\rho_{k}\partial\rho_{l}}\Big|_{\rho=0}=2\mu_{\Xi}\,\delta_{kl}+2\mu_{s},
$$

**which has eigenvalue $2\mu_{\Xi}$ on the traceless directions — three of them in a four-label chart — and $2\mu_{\Xi}+8\mu_{s}=2(\mu_{\Xi}+4\mu_{s})$ on the trace.** So the four pressures collapse to **two**, and the traceless one is degenerate.

| direction | count in the chart | Hessian eigenvalue | mass$^{2}$ |
|---|---|---|---|
| traceless, $\sum_{k}\delta\rho_{k}=0$ | $3$ | $2\mu_{\Xi}$ | $\mu_{\Xi}$ |
| trace, $\delta\rho\propto(1,1,1,1)$ | $1$ | $2\mu_{\Xi}+8\mu_{s}$ | $\mu_{\Xi}+4\mu_{s}$ |

**The chart's four directions are four of the sixteen, and the twelve it omits are the frame's**: the frame's twelve sit at $\mu_{\Xi}$ as well, so the sixteen masses are fifteen at $\mu_{\Xi}$ and one at $\mu_{\Xi}+4\mu_{s}$ — [the mass content](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html)'s pattern, read through the chart.

**The factor of two between the Hessian and the mass is the chart's and not a convention's.** The label kinetic term is $\tfrac12\sum(\partial\rho_{k})^{2}$ in the parent's normalisation, so the label equation carries $\tfrac12\partial V/\partial\rho_{k}$ and the mass is half the Hessian. **The mass column is the one to quote**; the Hessian column is the one the parent's "sound speeds" name.

**The quartic contributes nothing at the vacuum, and this is the exact statement of it.** Every quartic monomial has degree four, so its second derivative at $\rho=0$ vanishes; **the four $\lambda$'s therefore enter no pressure at the symmetric point**, and the four-pressure structure of the parent is a broken-phase statement throughout. **What the quartics do supply is the amplitude dependence of the curvature on the trace direction**, which is exact: on $\Xi=c\,\mathbb 1$, with $c$ the canonically normalised trace amplitude, the potential is $\tfrac12(\mu_{\Xi}+4\mu_{s})c^{2}+\tfrac12\Lambda_{4}c^{4}$, so $V''(c)=\mu_{\Xi}+4\mu_{s}+6\Lambda_{4}c^{2}$ grows with the square of the field.

**The trace identity holds and is trivial at the vacuum.**

$$
\rho-3p=4V-\sum_{i}\dot\Xi_{i}^{2}.
$$

**At $\rho=0$ both sides vanish**, so the identity is satisfied by the empty state and carries no information there. **What it carries is the statement that only the scalar sector fills the trace**, which is a property of the stress tensor and not of the state, and which the mean-field article turns into a thermometer.

**The strongest objection.** *Two pressures, both constant, are not an equation of state.* **They are the equation of state of the phase's vacuum, and it is the only one available**: a pressure requires a configuration or a distribution, the vacuum supplies neither, and $p_{k}=0$ at $\rho=0$ is the whole content. **A reader who wants $p(\rho)$ is asking for the broken phase's equation of state**, which the parent computes at a condensate and this category does not reach.

## What the Tree Level Does Not Change

**The chart is exact, so three of the four loop corrections are invisible to it.**

| correction | in fluid variables | does it move a fluid statement? |
|---|---|---|
| the running of $g_{4}$ | the exchange's coefficient becomes a function of scale | **no** — the term's shape is unchanged |
| the anomaly | a source in the trace of the stress | **no** — the classical identity stands |
| the one-loop potential | a $\rho^{4}\ln\rho^{2}$ addition to $V$ | **no** — a modification of the pressures, not of the equations |
| the zero-point sum | a constant in $V$ | **no** — an additive constant |

**All four are numbers multiplying or shifting terms the chart already has**, and none introduces a new fluid object. **So the fluid reading is a tree-level reading without loss**, which is the one place in this category where "tree level" costs nothing at all.

**The honest qualification.** The anomaly is the one correction that *is* a fluid statement in disguise — a nonzero trace of the stress in a conformal theory — and above $M_{\mathrm{VR}}$ the classical trace vanishes at the vacuum. **So the fluid of this article is trace-free, and the trace is exactly what the mean-field article's identity measures.**

## Checks

1. At $\rho_{k}=0$ every weight $(\rho_{k}-\rho_{l})^{2}$ vanishes, so the second sum of the kinetic term is identically zero.
2. The Hessian at $\rho=0$ is $2\mu_{\Xi}\delta_{kl}+2\mu_{s}$; the all-ones vector is its eigenvector with eigenvalue $2\mu_{\Xi}+8\mu_{s}$.
3. Halving the Hessian gives $\mu_{\Xi}$ and $\mu_{\Xi}+4\mu_{s}$, which are the masses of [the tree-level action](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html).
4. $30+16+32=78$: the symmetric-phase count, with nothing eaten.
5. The exchange coefficient is one real number, $-g_{4}$, in the transport, the continuity failure and the Bianchi identity.
6. No central element of $\mathfrak{su}(4)$ exists, so no combination of the fifteen currents closes.
7. Every quartic monomial has degree four, so its second derivative at $\rho=0$ vanishes and no $\lambda$ enters a pressure there.
8. On $\Xi=c\,\mathbb 1$ the potential is $\tfrac12(\mu_{\Xi}+4\mu_{s})c^{2}+\tfrac12\Lambda_{4}c^{4}$, so $V'(c)/c=\mu_{\Xi}+4\mu_{s}+2\Lambda_{4}c^{2}$ and $V''(c)=\mu_{\Xi}+4\mu_{s}+6\Lambda_{4}c^{2}$.

## Summary

**At the phase's vacuum the fluid has vorticity and no velocity.** The polar frame degenerates at $\Xi=0$, so the velocity is a gauge artefact and the chart's twelve frame directions carry no physics; the connection's curvature is unchanged and remains the only fluid object with content.

**Two zeros that look alike are different.** The stratification mass vanishes here because the weight $(\rho_{k}-\rho_{l})^{2}$ vanishes, not because the coupling does; **so above $M_{\mathrm{VR}}$ the six heavy vectors are light for a reason about the state**, and the phase has $78$ degrees of freedom with nothing eaten.

**The exchange survives at full strength**, and with it the covariant continuity, the self-transporting vorticity and the absence of any conserved combination of the fifteen currents. **The pressures collapse from four to two** — three traceless directions at $\mu_{\Xi}$ in the chart and the trace at $\mu_{\Xi}+4\mu_{s}$, with the frame's twelve joining the traceless value — because the Hessian at the origin is two blocks and the quartics contribute nothing there.

## Summary of Notation

| symbol | meaning |
|---|---|
| $U_{\mathrm{frm}}$, $P$ | the polar frame and the four eigenvalues; both degenerate at $\Xi=0$ |
| $\Omega_{\imath}$ | the frame velocity, $U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$; a gauge artefact at the vacuum |
| $\rho_{k}$, $\rho$ | the eigenvalue labels and the energy density of the chart |
| $p_{k}$ | the label pressures, the eigenvalues of the Hessian divided by two |
| exchange term | $-g_{4}f_{abc}A_{b}X_{c}$, with $X$ the object being transported |
| stratification mass | $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$, zero at the symmetric vacuum |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action](su4-fluid-equations-from-the-primordial-action.html). The parent chart, at a condensate.
- [The Fluid Equations of the Case With No Force](the-fluid-equations-of-the-case-with-no-force-fifteen-passive-vorticities-one-decoupled-frame-and-fifteen-ordinary-continuities.html). The far end of the coupling, where four statements reverse.
- [The Tree-Level Field Equations Above $M_{\mathrm{VR}}$](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html). The Euler equation and the continuity this article reads.
- [The Mass Content Above $M_{\mathrm{VR}}$](the-mass-content-above-m-c-fifteen-zeros-by-theorem-two-by-choice-and-two-masses-by-parameter.html). The $78$ and the three verdicts.
- [The Primordial Potential](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The Hessian at the origin and the $\mathrm{U}(4)$ degeneracy.
- [Mean Field Above $M_{\mathrm{VR}}$](mean-field-above-m-c-one-quarter-two-invariants-and-the-trace-that-only-the-scalar-sector-fills.html). The trace identity at the vacuum.
