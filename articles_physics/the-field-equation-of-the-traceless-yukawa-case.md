# __The Field Equation of the Traceless-Yukawa Case: The Parent's Connection Equation and a Fermion Mass Matrix That Is Traceless__

----> <a href="../articles_physics_simplified/the-field-equation-of-the-traceless-yukawa-case_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The ten-row action is written. What are its equations of motion, and what does the one deleted row change in them?

**The answer.**

$$
\boxed{\;\text{the parent's three equations, unchanged but for the mass matrix: }M(\Xi)=y\,\Xi_{0},\ \operatorname{tr}M=0,\ \text{so the four lines sum to zero mass at every trace.}\;}
$$

**The one new statement.** Two of the three equations are the parent's word for word, because $g_{4}\neq0$ keeps both currents and keeps the scalar potential. The third is the parent's Dirac equation with the mass insertion $y\Xi_{0}$ in place of $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1$. The insertion is the only object in the case that the deletion moves, and its trace is zero.

**The scope.** Above $M_{\mathrm{VR}}$, at $y'=0$. The variation is not performed here: [the density article](the-density-and-the-action-of-the-traceless-yukawa-case.html) writes the action and the parent derives the field equations. This article states the three equations of the case and reads the one that changed.

**Position.** The field-equation stage of *Biquaternion Universe Primordial Model Traceless-Yukawa*, between the action and the solutions. It is a connector: it states the section's content in the case's terms and defers the derivation to the parent.

## The Three Equations

**The connection equation.** The variation of $A_{a,\imath}$ gives the parent's sourced equation, because the case keeps $g_{4}$ and therefore keeps both currents:

$$
\sum_{\jmath}\varepsilon_{\jmath}\,D_{\jmath}F_{a,\imath\jmath}=g_{4}\bigl(J^{\xi}_{a,\imath}+J^{\Xi}_{a,\imath}\bigr),
\qquad
J^{\xi}_{a,\imath}=\sum_{f}\bar\xi_{f}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}t_{a}\xi_{f},
\qquad
J^{\Xi}_{a,\imath}=-i\sum_{b,c}f_{abc}\operatorname{tr}\bigl(\Xi[t_{b},\partial_{\imath}\Xi]\bigr).
$$

Nothing in either current depends on a Yukawa coefficient: the fermion current is built from the kinetic row and the scalar current from the covariant derivative. The equation is the parent's, term for term.

**The scalar equation.** The variation of $\Xi$ gives the parent's matrix wave equation with the Yukawa's source:

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}D_{\imath}\Xi+\frac{\partial V}{\partial\Xi^{\dagger}}=y\,\frac{\partial}{\partial\Xi^{\dagger}}\bigl(\bar\xi\,\Xi_{0}\,\xi\bigr).
$$

The left-hand side is the parent's: the covariant d'Alembertian of a Hermitian matrix and the gradient of the six-monomial potential. The right-hand side is the case's only change, and it is a projector derivative. With $\Xi=\Xi_{0}+\tfrac14(\operatorname{tr}\Xi)\mathbb 1$,

$$
\frac{\partial}{\partial\Xi^{\dagger}}\bigl(\bar\xi\,\Xi_{0}\,\xi\bigr)
=\bigl(\xi\bar\xi\bigr)_{0}=\xi\bar\xi-\tfrac14\operatorname{tr}\bigl(\xi\bar\xi\bigr)\mathbb 1,
$$

which is the traceless part of the fermion bilinear $\xi\bar\xi$: the projector on the fifteen traceless directions applied to it. In the trace direction the projector is zero.

**The fermion equation.** The variation of $\bar\xi$ gives

$$
\Bigl(-\sum_{\imath}\varepsilon_{\imath}L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}D_{\imath}+y\,\Xi_{0}\Bigr)\xi=0 .
$$

The kinetic operator is the parent's, with the covariant derivative that carries $g_{4}$. The mass insertion is $y\Xi_{0}$, and it is the whole difference between this equation and the parent's.

## The Mass Matrix

**At the symmetric point it vanishes.** At $\Xi=0$ the insertion is zero and the eight Weyl fields are massless — four Dirac fields, each built from a field of $\mathbf4$ and one of $\bar{\mathbf4}$. This is the parent's fermion masslessness, and the case inherits it: no Yukawa coefficient produces a mass at $\Xi=0$.

**On the reference direction it does not.** Write $\Xi=t\mathbb 1+vD$ with $D=\operatorname{diag}(-3,1,1,1)$. Then $\operatorname{tr}\Xi=4t$, so $\Xi_{0}=vD$ and

$$
M(\Xi)=y\,\Xi_{0}=y\,vD,
\qquad
\operatorname{eig}M=\bigl(-3yv,\,+yv,\,+yv,\,+yv\bigr).
$$

The matrix is Hermitian, and it is the leading term of the fermion equation at every point of the plane. It is the object [the solutions article](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html) reads in full.

**Its trace is zero, at every point of field space.** $\operatorname{tr}M=y\operatorname{tr}\Xi_{0}=0$, because $\Xi_{0}$ is traceless by construction and not by a choice of direction. The consequence is a statement about the spectrum: the four eigenvalues sum to zero, so *one line is heavy exactly as much as the other three are light, in mass units*. On $D$ the heavy line is the lepton line at $-3yv$ and the three light lines are the quark lines at $+yv$.

**What tracelessness does not mean.** It does not mean the four masses are equal, and it does not mean the fermions are massless. It means their signed sum is zero. A reader who confuses the two will read the vanishing trace as a vanishing matrix and will then be surprised by the eigenvalues.

## What the Trace Component Does

**It is sourced by the potential and the gauge sector, not by the fermions.** Because the Yukawa source is projected on the traceless directions, the trace component of the scalar equation contains no $\bar\xi\xi$ term. The trace direction is fermion-blind at the level of the equation, not merely at the level of a coupling.

**It is not closed.** The trace component of the scalar equation is coupled to the traceless part through the potential: $\lambda_{3}(\operatorname{tr}\Xi)^{2}\operatorname{tr}\Xi^{2}$ and $\lambda_{4}(\operatorname{tr}\Xi)^{4}$ make the trace's gradient depend on $\operatorname{tr}\Xi_{0}^{2}$, and $\lambda_{1}\operatorname{tr}\Xi^{4}$ makes it depend on $\operatorname{tr}\Xi_{0}^{3}$. So the trace component is a genuine equation and not a constraint, and it is not a closed subsystem.

**The trace direction is closed.** The reduction obtained by setting $\Xi_{0}=0$ and keeping $t$ is consistent: the traceless components' equations are then satisfied by $\Xi_{0}=0$, and the trace equation reads

$$
4\partial_{\imath}\partial_{\imath}t+\bigl(8\mu_{\Xi}+16\mu_{s}\bigr)t+16\Lambda_{4}t^{3}=0,
\qquad \Lambda_{4}=\lambda_{1}+4\lambda_{2}+16\lambda_{3}+64\lambda_{4},
$$

This is the only closed reduction the case has, and it is the scalar's, not the fermion's. It is the reason the trace direction can be discussed as a degree of freedom at all.

## The Constraints and the Count

**The connection equation is not fifteen wave equations.** Its temporal component is a constraint. Writing $\imath=t$ in the connection equation and using $F_{a,t\jmath}$ for the electric field,

$$
\sum_{\jmath}\varepsilon_{\jmath}\,\partial_{\jmath}F_{a,t\jmath}=g_{4}\bigl(J^{\xi}_{a,t}+J^{\Xi}_{a,t}\bigr),
$$

which contains no second time derivative of $A_{a,t}$: it fixes the longitudinal electric field on each slice from the charges present. Because $g_{4}\neq0$, the right-hand side is not zero, and the constraint is a genuine Gauss law — fifteen of them, one per label.

**The count.** Fifteen connections give $4\times15=60$ pieces of initial data; fifteen first-class constraints remove fifteen and their fifteen associated gauge directions remove fifteen more, leaving $2\times15=30$ polarisations. The scalar contributes $16$ second-order components, hence $32$ data and $16$ modes, and the fermions contribute $16$ first-order states. The total is $62$, the parent's number, and the case does not move it.

**Why the count is worth printing here.** The force-free sibling's constraint is sourceless, so a reader who carries that picture across will think the case's Gauss law is a transversality condition on the connection alone. It is not: the case keeps the charges, so the Gauss law *determines* the longitudinal field from the matter rather than forbidding it. The distinction is the presence of the right-hand side, and the right-hand side is present because $g_{4}\neq0$.

**What the constraints do not do.** They do not remove a scalar mode. The scalar is not a gauge field, its sixteen components are physical, and its only reduction is the split into fifteen traceless modes and one trace — a split of the *spectrum*, at $\mu_{\Xi}$ and at $\mu_{\Xi}+4\mu_{s}$, and not a removal of anything.

## The Four Families That Are Exact

**A solution family is exact when the terms omitted from the equation vanish identically on it, not when they are small.** The case has four, and they are the parent's four with one substitution.

**The connections alone.** Set $\Xi=\xi=0$. Both currents vanish, the equation is $\sum_{\jmath}\varepsilon_{\jmath}D_{\jmath}F_{a,\imath\jmath}=0$, and it is exact at any amplitude because the omitted source is exactly zero and not approximately so. The equation is still nonlinear, because $D$ still contains the commutator.

**The scalar alone.** Set $A=\xi=0$. The equation is the matrix wave equation with the potential's gradient and no Yukawa source. It is exact and nonlinear, and it has one closed reduction — the trace line — because the quartics couple the trace to the traceless part through $\operatorname{tr}\Xi_{0}^{2}$ and $\operatorname{tr}\Xi_{0}^{3}$.

**The fermions in a prescribed scalar.** Take $\Xi$ as a fixed background and solve $(\mathbf{D}+y\Xi_{0})\xi=0$. This is exact, because the equation is linear in $\xi$; what it omits is the back-reaction of $\xi$ on $\Xi$, which is the source term of the scalar equation. In the case the omission is smaller than in the parent in one precise sense: the back-reaction is the traceless part of $\xi\bar\xi$, so a fermion distribution that is flavour-isotropic in the trace sense exerts no force on the trace direction at all.

**The coupled system.** It is never exact in closed form, and the reason is the same in both theories: the source is quadratic in the fermion field and the potential is quartic in the scalar, so no superposition principle survives.

| family | what is set to zero | what is omitted | exactness |
| --- | --- | --- | --- |
| connections | $\Xi$, $\xi$ | both currents | exact at any amplitude |
| scalar | $A$, $\xi$ | the Yukawa source | exact, nonlinear |
| fermions | the back-reaction | $\bar\xi\xi$ in the scalar equation | exact, linear |
| coupled | nothing | nothing | not closed |

## The Dispersions

**Linearising about $\Xi=0$ and $A=0$** gives four dispersion relations, and the case's one number appears in the last two.

| field | equation | dispersion | multiplicity |
| --- | --- | --- | --- |
| connection | $k^{2}=0$ | massless | $2\times15=30$ |
| scalar, traceless | $k^{2}+\mu_{\Xi}=0$ | $m^{2}=\mu_{\Xi}$ | $15$ |
| scalar, trace | $k^{2}+\mu_{\Xi}+4\mu_{s}=0$ | $m^{2}=\mu_{\Xi}+4\mu_{s}$ | $1$ |
| fermion, light | $k^{2}+y^{2}v^{2}=0$ | $m^{2}=y^{2}v^{2}$ | $3\times2$ |
| fermion, heavy | $k^{2}+9y^{2}v^{2}=0$ | $m^{2}=9y^{2}v^{2}$ | $1\times2$ |

**The two fermion rows are one matrix's eigenvalues.** They are not two species with two couplings: they are the four eigenvalues of $y\Xi_{0}$ on the reference direction, and the ratio of their squares is $9$, which is the ratio of the masses $3$, squared. A reader who expects the $27$ of the effective potential to appear here should see where it comes from: $27=81/3$ is the ratio of the *fourth* powers, because the one-loop potential is quartic in the mass.

**The trace row is the one that does not couple to fermions.** Its mass $\mu_{\Xi}+4\mu_{s}$ is the parent's, and the fermion rows do not depend on it. A background that moves only $t$ therefore shifts the trace dispersion and leaves the fermion dispersions untouched — the spectral form of the statement the force article makes about the force.

**What linearisation does not settle.** The scalar's two masses are the quadratic terms' and not the spectrum's, because the quartics shift them once a background is present. The dispersions above are the ones about the symmetric point, which is where the phase sits.

## What the Equations Are Not

**They are not Maxwell's.** Fifteen of the fifteen connection equations are sourced and nonlinear. The case is force-*carrying*; the sibling category is the force-free one and is a different branch.

**They are not Proca's.** No connection acquires a mass at any background, because a mass term would have to be built from a condensate, and no condensate exists above $M_{\mathrm{VR}}$. The Proca form is what a vacuum expectation value does to a connection below the restructuring scale.

**They are not Dirac's.** The fermion equation is first order and matrix-valued in the quartet index, with a mass term that is a $4\times4$ matrix of couplings and not a number. The four-component Dirac field and its single mass are below-VR objects.

**They are not sixteen Klein–Gordon equations.** The scalar's equation is one matrix equation, and its trace and traceless parts are coupled by the quartics. Writing sixteen equations would hide the split that the spectrum is built on.

**And they are not the parent's equations with a term deleted in the naive sense.** The naive deletion — put $y'=0$ in the parent's two-row Yukawa block — leaves the operator $y\bar\xi\Xi\xi$, whose mass matrix has a trace. The case's equations carry $y\bar\xi\Xi_{0}\xi$, and the difference is the term $\tfrac{y}{4}(\operatorname{tr}\Xi)\bar\xi\xi$ that the projector removes. That is the fork, and the field equation is where it is most visible: the two readings differ by a source term in the scalar equation and by a mass term in the fermion equation.

## What the Article Does Not Do

**It does not re-derive the variation.** The three equations are the parent's and are not re-derived here. The case's contribution is the substitution $y\Xi+y'(\operatorname{tr}\Xi)\mathbb 1\to y\Xi_{0}$.

**It does not restate the number.** The ratio $-3$ is [the solutions article](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html)'s. This article states the matrix and its trace; the eigenvalues are quoted once, in passing, because the matrix is displayed on $D$.

**It does not claim a new constraint.** The Gauss law, the fifteen first-class constraints and the count $4\times15-30=30$ are the parent's, and they are unchanged because the connection sector is unchanged.

## Checks

1. The connection equation keeps both currents, because $g_{4}\neq0$ and the two covariant derivatives keep their connections.
2. The scalar equation's left-hand side is the parent's six-monomial potential; only the right-hand side changes.
3. The Yukawa source is the traceless part of $\xi\bar\xi$, so its trace is zero and the trace direction is unsourced by fermions.
4. The fermion equation is the parent's with $y\Xi_{0}$ inserted; at $\Xi=0$ the insertion is zero and the four Dirac fields are massless.
5. $\operatorname{tr}M=0$ holds at every point of field space, not only on $D$.
6. On $D$ the eigenvalues are $-3yv$ and $+yv$ three times; they sum to zero.
7. The trace component is sourced only by the potential and the gauge sector, and it is not closed once $\lambda_{3}$ and $\lambda_{4}$ are present.
8. The trace-direction reduction is consistent, and it is the only closed reduction of the case; its cubic coefficient is $16\Lambda_{4}$, which reduces to $16\lambda_{4}$ when the other three quartics vanish.
9. The fifteen Gauss laws are sourced, so they determine the longitudinal field rather than forbidding it, and they leave the count at $62$.
10. The fermion rows of the dispersion table are one matrix's eigenvalues, and their mass-squared ratio is $9$, not $27$.

## Summary

The case's equations of motion are the parent's three, with one substitution. The connection equation keeps both currents and is unchanged. The scalar equation keeps the parent's potential and gains a Yukawa source that is projected on the fifteen traceless directions, so the trace component is fermion-blind — and, once the quartics are present, not closed. The fermion equation is the parent's with $y\Xi_{0}$ in the mass slot; the mass matrix vanishes at the symmetric point, equals $yvD$ on the reference direction, and is traceless everywhere. Tracelessness is a spectral statement: the four lines sum to zero mass at every trace, with nothing implied about their equality.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $y$, $y'$ | the coefficients of rows $10$ and $11$; the case sets $y'=0$ |
| $\Xi$, $\Xi_{0}$ | the Hermitian scalar and its traceless part |
| $D$ | the reference direction $\operatorname{diag}(-3,1,1,1)$ |
| $M(\Xi)$ | the field-dependent fermion mass matrix, $y\Xi_{0}$ |
| $J^{\xi}$, $J^{\Xi}$ | the fermion and scalar currents that source the connection |
| $\varepsilon_{\imath}$ | the metric signs, $\sum_{\imath}\varepsilon_{\imath}X_{\imath}Y_{\imath}=-X\cdot Y$ |

## Further Reading

- [The Density and the Action of the Traceless-Yukawa Case](the-density-and-the-action-of-the-traceless-yukawa-case.html). The action these equations vary.
- [The Traceless Yukawa: The Mass Matrix, the Factor Three and the Trace That Does Not Enter](the-traceless-yukawa-the-mass-matrix-the-factor-three-and-the-trace-that-does-not-enter.html). The eigenvalues, the ratios and the fork.
- [Biquaternion Universe Primordial Model Traceless-Yukawa](../physics.html). The category.
