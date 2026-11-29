# __The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action: Fifteen Vorticities, a Four-Component Condensate and One Covariant Continuity__

> **Scope.** This article is a chart of the action **above VR**: the polar decomposition $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ is a reparametrisation of the sixteen real components and holds wherever $\Xi$ is defined, so the Euler equation, the covariant continuity and the vorticity identity below are statements of the primordial force and of nothing else. **Every place this article evaluates at $P_{0}=\operatorname{diag}(v,v,v,-3v)$ — the four densities, the six heavy vectors, the four pressures — is a below-VR illustration borrowed from *Biquaternion Universe Vacuum Restructuring (VR)*, where the condensate is taken and the pairs split.** Above VR the same chart reads $\rho_{k}=0$ on all four labels and the split is absent; the pattern is what survives, not the numbers.

> **Status of this revision.** This is a **fluid-like chart** of the $\mathrm{SU}(4)$ action — an exact algebraic re-charting — **not** a hydrodynamic limit and **not** a derivation of Euler's equation. Throughout, "Euler equation" is shorthand for the Yang–Mills equation and carries the scare quotes; the velocity is an *internal* frame derivative, so there is no material derivative $d/ds$ and the force slot is a momentum balance, not a force law. Six claims of the first version are corrected here, each at the section named: (i) the four eigenvalues are **signed labels, not densities**, and the frame weights $(\rho_{k}-\rho_{l})^{2}$ are **not** invariant under flipping the sign of one of them (§*Densities, Signed Labels, and the Weight*); (ii) the frame is **dynamical**, with the second-order equation of the off-diagonal scalar modes, not an algebraic constraint, and $\Omega$ is $\mathfrak{u}(4)$-valued with sixteen (not twelve) real components (§*The Rung's Mark*); (iii) covariant continuity is an **on-shell** consequence of the Yang–Mills equation, not an off-shell identity (§*The Euler Equation, and the Continuity That Is Covariant*); (iv) "$\mathbb{F}$ is fundamental" is replaced by "$\mathbb{F}$ obeys an equation first order in $\mathbb{F}$," the second-order formulation being the one used (§*The Rung's Mark*); (v) the mode count is stated in **both** phases (§*Objections*); (vi) the ordinary divergence of the current carries the real coefficient $-g_{4}$, not $+ig_{4}$ — the apparent "$-i$" belongs to the commutator form and is not a second term (§*Appendix A*). A **second pass**, after a further report, additionally: (vii) states $\Omega_{\imath}$ as *covariant* ($\Omega\to W^{\dagger}\Omega W$), with only the weighted sum $\sum|\Omega_{kl}|^{2}(\rho_{k}-\rho_{l})^{2}$ invariant, not $\Omega$ itself (§*Conventions*); (viii) fixes the terminology once — **eigenvalue labels**, with “density” reserved for the $P\ge0$ branch (§*Conventions*, and the section titles and Summary); (ix) states that the Hessian and sound-speed discussion uses the **six-term truncation** explicitly (§*The Equation of State*); and (x) qualifies “vorticity is initial data” as a **Palatini** statement, since in second order the electric part is momentum and the magnetic part is fixed by $A$ (§*The Rung's Mark*, §*The Equation of State*). A convention check (§*Appendix A*), a symbolic Hessian check (§*Appendix B*) and a two-round response to the referee (§*Appendix C*) close the article.

## Introduction

[The Lagrangian and the Primordial Model](the-lagrangian-and-the-primordial-model.html) writes the $\mathrm{SU}(4)$ action in one display, varies it, and obtains one equation and fifteen Gauss laws. It says nothing about a fluid, and neither does any other article of the primordial block: the block has a mechanics, a mass matrix, a potential and an instanton, and no hydrodynamics.

This article supplies the missing reading, and it is exact rather than analogical. **The Yang–Mills equation is the statement that the covariant divergence of an antisymmetric two-form equals a current, and the Bianchi identity that the two-form is a covariant curl** — the two statements a fluid's vorticity satisfies. So the fifteen connections are read as fifteen vorticity potentials, and the sixteen Weyl fields as the source that rides them.

**The rung's mark, and it is the reason the article is not an exercise in vocabulary.** At all eight earlier rungs the fluid was **one** object. The velocity was the field's phase-gradient, frame or direction; the vorticity was derived from it, and the only questions were whether it vanishes and how it is transported. **Here the fluid is two objects.** The velocity comes from the condensate, through the frame of the scalar matrix's polar decomposition; the vorticity comes from the connection, and it obeys an equation first order in itself. Neither is derived from the other, and the coupling is what relates them. (**Vorticity is not fundamental in the field-theoretic sense**: $\mathbb{F}$ is the curvature of $A$, so the Bianchi identity is an identity precisely because it is a curl; what is first order in $\mathbb{F}$ is the Yang–Mills equation, and a Palatini formulation that promoted $\mathbb{F}$ to an independent variable would turn the Bianchi identity into an equation of motion and change the count — see §*The Rung's Mark*.)

**The consequence, stated as the article's thesis.** Once the flow carries the charge it responds to, every conservation law splits in two. The covariant statements hold — continuity, Helmholtz, the conservation of the current. The ordinary statements fail, and **the failure is one and the same term in all three**: the connection contracted with the field it transports — proved for continuity in §*The Fifteen Divergences Are One Object*, for the vorticity in §*Helmholtz Fails Covariantly Only*, and for the constraint in §*The Gauss Law Is the Constraint*.

**The strongest objection.** *Nothing in the fluid reading constrains the theory, so the reading is decoration; a fluid has a velocity, a density and an equation of state, and the fifteen connections supply none of the three.* The objection is right about what a fluid needs and wrong about what this action supplies. The candidate densities are the four eigenvalues of $Ξ$ (signed labels; §*Densities, Signed Labels, and the Weight*), and this article computes their chart; the velocity is the frame, from the same computation; the equation of state is $V(Ξ)$, a function of the eigenvalues alone because the invariants $\operatorname{tr}Ξ^{n}$ are. The fifteen connections supply the vorticity, which the eight earlier rungs had to derive. **So the count closes here for the first time, all four objects present and independent.**

**Position in the block.** The variational companion of [The Lagrangian and the Primordial Model](the-lagrangian-and-the-primordial-model.html), and the last rung of the fluid ladder whose eight matter rungs are [the Schrödinger pair](schrodinger-fluid-equations-from-the-polar-action.html), [the Klein–Gordon pair](klein-gordon-fluid-equations-from-the-polar-action.html), [the Dirac pair](spin-half-fluid-equations-from-the-dirac-polar-action.html) and [the Proca pair](spin-one-fluid-equations-from-the-proca-polar-action.html). Its nearest neighbour is the charged vector rung, where the ordinary divergence already failed to vanish and its value was the field's own amplitude; here the failure is the exchange between the fifteen, and no amplitude carries it.

## Conventions

**The conventions are the Lagrangian article's, restated so that every sign on this page is checkable from it alone.** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; the coordinates are $R_{\imath}$, all indices are low, the measure is $d^4r$, and every contraction carries its weight: $\sum_{\imath}\varepsilon_{\imath}$ with $\varepsilon_{\imath}=(1,-1,-1,-1)$.

The algebra and the generators. $t_{a}$, $a=1,\dots,15$, are the normalised Hermitian generators with $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$; the printed anti-Hermitian arrays $G_{a}$ and the integer rotation $A_{j}=\sum_{k}M_{k}-2M_{j}$ are what the normalisation is computed from and never what a coefficient is read off. The bracket is $[t_{a},t_{b}]=i\sum_{c}F^{c}{}_{ab}t_{c}$, with $F$ totally antisymmetric.

The connection and the curvature. $A_{\imath}=\sum_{a}A_{a,\imath}t_{a}$ Hermitian, the covariant derivative $D_{\imath}=\partial_{\imath}-ig_{4}A_{\imath}$, and

$$
\mathbb{F}_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_{4}[A_{\imath},A_{\jmath}],
\qquad
[D_{\imath},D_{\jmath}]=-ig_{4}\mathbb{F}_{\imath\jmath},
\qquad
\mathbb{F}_{\imath\jmath}=\sum_{a}F_{a,\imath\jmath}t_{a},
$$

so that $F_{a,\imath\jmath}$ is real and $\mathbb{F}$ Hermitian. The coupling $g_{4}$ is one number for the whole group. The scalar is $Ξ$, a Hermitian $4\times4$ with $16$ real components, transforming as $Ξ\mapsto UΞU^{\dagger}$, and its covariant derivative is $D_{\imath}Ξ=\partial_{\imath}Ξ-ig_{4}[A_{\imath},Ξ]$.

**The two objects the article adds.** The **frame** is $U_{\mathrm{frm}}\in\mathrm{U}(4)$ in $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$ real, and the **frame velocity** is the covariant logarithmic derivative

$$
\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}=U_{\mathrm{frm}}^{\dagger}\partial_{\imath}U_{\mathrm{frm}}-ig_{4}U_{\mathrm{frm}}^{\dagger}A_{\imath}U_{\mathrm{frm}} .
$$

**The frame's subscript is the block's, and it is not decoration.** $U_{\mathrm{frm}}$ is the polar frame of the word — a decomposition, twelve physical parameters, and *not* a symmetry: it does not appear in $D_{\imath}$ except inside $\Omega$. The gauge transformation, which is local and does appear in $D_{\imath}$, is a different object and the block writes it $U_{\mathrm{gau}}(x)$; earlier drafts of this article called both $U$, and *What Is a Fluid Equation in the Biquaternion Universe* names the collision as the block's worst. **One letter for two objects is ambiguous at exactly the point where the physics differs.** The step this article does not take — differentiating the frame's momentum to obtain a force law — is taken in *The Primordial Force Law*, which uses the same subscript.

**The flow is internal — $\Omega_{\imath}$ is $\mathfrak{u}(4)$-valued, not a section of $T\mathbb{B}_{\Phi}$ — and therefore the fluid lives *on* the base, not *in* it.** That one line is the whole of what follows; the rest of this paragraph is its unpacking. The **base** is the material sector, the manifold of events $\tilde R_\Phi=ir'_{t}e_{t}+\vec r_{\Phi}\in\mathbb{B}_{\Phi}$; the **fibre** is $\mathrm{Herm}(4)$, where $\Xi$ takes its values; the four eigenvalue labels are scalar functions on the base, and the frame is a section of the frame bundle over it. **So this fluid is a fluid *on* the material sector and not *in* it** — unlike the Proca and Dirac fluids, whose velocity is the material sector's own vector and which therefore move *in* it. **The consequence is that it has no worldline and hence no material derivative $d/ds=v^{\imath}\partial_{\imath}$**, which is why its force slot is a momentum balance and not a force law: differentiating a trajectory needs a trajectory. *What Is a Fluid Equation in the Biquaternion Universe* states the distinction and the one-line test — is the velocity a section of the base's tangent bundle? — and this article is its largest instance; *The Primordial Force Law* takes the step this article stops short of and reports what the balance contains.

**$\Omega_{\imath}$ is $\mathfrak{u}(4)$-valued — sixteen real components per $\imath$ — and anti-Hermitian, but it is *covariant*, not invariant, under a relabelling of the frame.** Under $U_{\mathrm{frm}}\to U_{\mathrm{frm}}W$ with $W$ constant unitary, $\Omega_{\imath}\to W^{\dagger}\Omega_{\imath}W$; under a local diagonal stabiliser $W(x)$ of $P$ an inhomogeneous term appears, $\Omega_{\imath}\to W^{\dagger}\Omega_{\imath}W+W^{\dagger}D_{\imath}W$. **The invariant object is not $\Omega$ but the weighted off-diagonal sum $\sum_{k\ne l}|\Omega_{\imath,kl}|^{2}(\rho_{k}-\rho_{l})^{2}=\operatorname{tr}\bigl([\Omega_{\imath},P]^{\dagger}[\Omega_{\imath},P]\bigr)$**, which is basis-free and invariant because $\Omega$ and $P$ transform together. Written in the eigenvalue basis, only the twelve off-diagonal components are the flow's physical internal velocities; the four diagonal components include the trace/identity part and the diagonal gauge connection, and their invisibility to the Hermitian condensate is a consequence of the weight $(\rho_{k}-\rho_{l})^{2}$ vanishing at $k=l$ — **not of $\Omega$ itself being invariant** (proved in §*The Condensate in Its Eigenvalue Chart*).

**Terminology, fixed once here and used throughout.** The $\rho_{k}$ are the **eigenvalue labels** (equivalently, *signed density labels*), ordered $\rho_{1}\ge\dots\ge\rho_{4}$. The word **“density” is reserved for the branch on which $P$ is positive semidefinite**, which is *not* the traceless vacuum used below; everywhere else “density” is shorthand for an eigenvalue label and carries no positivity (see §*Densities, Signed Labels, and the Weight*).

## The Action in the Fluid Chart

**Seven terms, and only four of them carry fluid content.**

| piece | what it is | what it is in the fluid |
| --- | --- | --- |
| $-\tfrac14\sum_{a,\imath,\jmath}F_{a,\imath\jmath}F_{a,\imath\jmath}$ | the fifteen | the vorticity's own energy and transport |
| $\sum_{f}\bar\xi_{f}(-i\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}D_{\imath})\xi_{f}$ | the sixteen | the source that rides the flow |
| $\operatorname{tr}(D_{\imath}Ξ)^{\dagger}(D_{\imath}Ξ)$ | the condensate | the eigenvalue labels' gradients and the frame's velocity |
| $V(Ξ)$ | the condensate | the equation of state |
| $\mathcal{L}_{\mathrm{gf}}+\mathcal{L}_{\mathrm{gh}}$ | the representative | the gauge choice, no fluid content |
| $\mathcal{L}_{\mathrm{Yuk}}$ | source and condensate | the source's mixing, no fluid content at this order |

**Why this table is not a redescription.** Three of the four fluid objects come from one term each. The eigenvalue labels and the frame share a term but decouple in the chart (§*The Condensate in Its Eigenvalue Chart*), and the vorticity comes from a term of its own and from no derivative of the condensate. **So the action's term structure is already the fluid's object structure** — a statement about the action, not about the reading.

**What "one force" means in the chart.** In the action $g_{4}$ appears wherever a covariant derivative does — four terms and a commutator — and **in fluid language it appears twice, the identity of the two being the whole content of the phrase *one force***: through the commutator in $\mathbb{F}$, and through the $g_{4}$ of $\Omega_{\imath}$. **The count is the reading's, not a count in the display**; what matters is that the two are one parameter, which is why the Euler equation is nonlinear in the flow. At the eight rungs the coupling appeared once, in the matter bracket. **Its absence is exactly the abelian case**: $\mathbb{F}=\mathrm{d}A$, the vorticity is a curl, the equation is linear.

## The Rung's Mark: Two Objects Where the Eight Had One

**The eight rungs, in one sentence each.** The Schrödinger rung's velocity is the phase gradient and its vorticity vanishes identically. The Klein–Gordon rung's is a four-gradient and its vorticity the field strength on the central class. The Dirac rung's is a frame element and its vorticity is the frame's Maurer–Cartan form. The Proca rung's is a direction and its vorticity is the curl of the current. **In every case the vorticity is a function of the velocity**, so the fluid has one field and one dynamics.

**Here the two are independent.** The velocity $\Omega_{\imath}$ is built from $Ξ$'s frame; the vorticity $F_{a,\imath\jmath}$ is built from $A_{a,\imath}$; and the equation of motion is an equation for the vorticity, not for the velocity. **So the rung's mark is a change in which object the equation is about**, and that is sharper than any change of coefficients.

**The charged Proca rung is the closest call, and it fails on one word.** There the vorticity is the covariant curl of the current — not a derivative of the velocity, **but a derivative of the same field**, which has one equation, so the vorticity's dynamics is the current's. **Here the Euler equation's subject is the vorticity**, first order in $\mathbb{F}$ and not in $A$, and $A$ reaches the fluid only as its potential. **The test is not *is the vorticity a curl* but *is there an equation for the vorticity***, and only this rung passes it.

**Three statements follow, and each is a section below.**

*The vorticity is not created, it is counted.* No question of baroclinic generation arises, because the vorticity is initial data. What the equation says is how the vorticity is transported by the flow and sourced by the current. **In this second-order formulation the vorticity is not independent initial data**: the magnetic part $F_{ij}$ is determined by $A_{i}$, and the electric part $F_{i0}$ is the momentum conjugate to $A_{i}$; the “initial data” reading is exact only in a first-order (Palatini) formulation, where $\mathbb{F}$ is an independent variable.

*The velocity has no separate equation — it has the off-diagonal half of the eigenvalue-label equation.* This is the sharpest correction of this revision. Because $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ contains $\partial_{\imath}U_{\mathrm{frm}}$, the kinetic term $\operatorname{tr}(D_{\imath}Ξ)^{\dagger}(D_{\imath}Ξ)$ is a **gauged nonlinear sigma model for the frame**, and the frame's twelve physical (off-diagonal) modes carry **second-order** dynamics: they are the off-diagonal part of the scalar's equation of motion, **not** an algebraic constraint "that makes it a frame." The first version's "the frame obeys an algebraic equation" was wrong. What is true is narrower and still useful: the **diagonal** (eigenvalue-label) equations and the **off-diagonal** (frame) equations decouple in the chart, and the off-diagonal ones are sourced by the labels through the centrifugal weight $(\rho_{k}-\rho_{l})^{2}$. Where that weight vanishes — at $\rho_{k}=\rho_{l}$ — the corresponding frame direction loses its kinetic term and becomes non-dynamical (strongly coupled), which is the chart's degeneracy and the symmetry restoration seen as one point. **So a fluid whose velocity is a frame and whose vorticity a connection has a dynamical frame and a dynamical vorticity, coupled through $\Omega$'s dependence on $A$** — not a kinematic constraint plus a dynamical vorticity.

*The current is the only place the two meet on the Yang–Mills equation's right-hand side — but not the only place they meet.* The Euler equation's right-hand side is $j_{a}$, which is the fermion bilinear plus $2i\operatorname{tr}((D_{\jmath}Ξ)[t_{a},Ξ])$; the second term is linear in the frame's velocity, so the vorticity is sourced by the velocity's own rotation. **That is the fluid's statement of the Higgs mechanism's kinematics**: the condensate's frame current is what the vorticity responds to. **The qualifier matters**: $\Omega$ itself contains $A$ through $D_{\imath}$, so the scalar kinetic term already couples frame and connection; the current is the only *source term* on the Yang–Mills equation's right-hand side that carries the frame, not the only coupling in the system.

## The Euler Equation, and the Continuity That Is Covariant

**The equation, as the Lagrangian article writes it.**

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=+g_{4}\,j_{a,\jmath},
\qquad
j_{a,\jmath}=\sum_{f}\bar\xi_{f}\gamma_{\jmath}t_{a}\xi_{f}
+2i\operatorname{tr}\bigl((D_{\jmath}Ξ)[t_{a},Ξ]\bigr).
$$

**Why the sign is plus, and why the current carries no $\varepsilon$ of its own.** The weighted variation gives $\delta S/\delta A_{a,\nu}=\varepsilon_{\nu}\bigl(\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\nu}-g_{4}j_{a,\nu}\bigr)$, so stationarity is $+g_{4}j_{a,\nu}$: **the $\varepsilon_{\nu}$ cancels between the terms, and the matter piece's minus ends up on the left**. **The fermion term does the same**, contributing $-g_{4}\varepsilon_{\nu}\bar\xi\gamma_{\nu}t_{a}\xi$ — **which is why the current carries a lower index and no $\varepsilon$ of its own**; a display that keeps one inside the bilinear has cancelled one and left the other. **The cross-check is free Maxwell**: $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{\imath\nu}=j_{\nu}$ is exactly $\partial_{\imath}F^{\imath\nu}=j^{\nu}$; keeping a lower index on the left and a $\varepsilon_{\nu}$ on the right counts the metric twice.

**The spatial components are the Euler equation.** A vorticity whose covariant divergence is a current is carried by a flow and stressed by a source; the fifteen components are the fifteen internal directions, and the statement holds component by component.

**The covariant derivative in the equation is not a convenience.** Writing it out,

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}F_{a,\imath\jmath}
=-\sum_{\imath}\varepsilon_{\imath}g_{4}f_{abc}A_{b,\imath}F_{c,\imath\jmath}+g_{4}j_{a,\jmath},
$$

so the ordinary divergence of the vorticity is **not** the current: the commutator is an extra stress, and **the fluid statement is that the vorticity is transported by the flow, the transport term being the connection's action on it**. In an abelian fluid that term is absent; that is the difference between a vorticity that is a passive field and one that carries the charge it responds to.

**The continuity equation, and where it comes from.** Take the covariant divergence. The left side vanishes identically, since $\sum_{\jmath}\varepsilon_{\jmath}D_{\jmath}\sum_{\imath}\varepsilon_{\imath}D_{\imath}\mathbb{F}_{\imath\jmath}=\tfrac12\sum_{\imath\jmath}\varepsilon_{\imath}\varepsilon_{\jmath}[D_{\imath},D_{\jmath}]\mathbb{F}_{\imath\jmath}$ and $[D_{\imath},D_{\jmath}]\mathbb{F}_{\imath\jmath}=-ig_{4}[\mathbb{F}_{\imath\jmath},\mathbb{F}_{\imath\jmath}]=0$ **because a matrix commutes with itself**. **The reason is the commutator's and not the antisymmetry's**: two antisymmetric objects contracted with each other need not vanish — $\operatorname{tr}(\mathbb{F}\mathbb{F})$ is the counterexample — so "antisymmetric against antisymmetric" proves too much; in components the vanishing is $f_{abc}F_{b,\imath\jmath}F_{c,\imath\jmath}$ against the symmetry of $F_{b}F_{c}$. So

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0 .
$$

**This is the fluid's continuity equation, and it is covariant.** Three things about it are worth the ink.

*It is a consequence of the vorticity equation, not a separate variation — and it is on shell.* Continuity is not one of the fifteen equations; it is what they say when contracted with the gradient. What vanishes **identically, off shell**, is the covariant divergence of the *left* side, $D_{\jmath}D_{\imath}\mathbb{F}^{\imath\jmath}=\tfrac12[D_{\jmath},D_{\imath}]\mathbb{F}^{\imath\jmath}=0$; feeding the Yang–Mills equation into it gives $\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0$ **only on shell**. The first version called this an off-shell identity; it is not. **So this fluid has no separate continuity equation to solve** — the current's covariant conservation is a *consequence* of the vorticity's equation — and each label's own equation is the wave equation of §*The Equation of State*, not this line.

*It is covariant, so it is not a conservation law.* The ordinary divergence is not zero. The cleanest way to write it — the way that makes the "one object" thesis exact — keeps both forms side by side:

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}j_{a,\imath}
= i\,g_{4}\sum_{\imath}\varepsilon_{\imath}\,[A_{\imath},j_{\imath}]_{a}
= -g_{4}\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}.
$$

The middle expression is manifestly the adjoint commutator $\sum_{\imath}\varepsilon_{\imath}[A_{\imath},j_{\imath}]$ read in components, times $i g_{4}$; the right-hand expression is the same object in structure constants, where the $i$ has cancelled against the $i$ inside $[t_{b},t_{c}]=if_{bc}{}^{d}t_{d}$ (Appendix A, step by step). **The fluid exchanges charge with its own flow**, and the exchange term is not small: it is the same order as the current.

*The failure is the same term as the vorticity's extra stress.* Compare the displays in *structure-constant form*: the vorticity's ordinary divergence carries $-g_{4}f_{abc}A_{b}F_{c}$, the current's $-g_{4}f_{abc}A_{b}j_{c}$. **One object, two occurrences, one reason**: the connection is charged under itself. **The two coefficients are the same real number $-g_{4}$.** The first version printed $+ig_{4}$ for the current and spoke of a "factor $-i$"; that was an artefact of keeping the $i$ of the *commutator* form while writing the *structure-constant* form. Written consistently, the two transports are literally the same term, so the "one object" thesis is stronger than the draft claimed, not weaker. (An anti-Hermitian normalisation $j\to ij$ would restore a printed $i$ in the structure-constant display, but the overall phase of $j$ is a convention and does not touch the physics; Appendix A fixes the real, Hermitian convention used here.)

## The Fifteen Divergences Are One Object, and There Is No Charge

**The claim.** The fifteen failures are not fifteen independent facts. The right-hand side of the display above is $i\,g_{4}\sum_{\imath}\varepsilon_{\imath}[A_{\imath},j_{\imath}]_{a}=-g_{4}\sum_{b,c}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}$, the adjoint commutator read in components. **So there is one failure and fifteen components of it**, and the failure is the connection contracted with the current in the representation the current carries.

**The consequence, and it is a negative one.** A fluid conserves its densities component by component; this one does not. If a linear combination $\sum_{a}c_{a}j_{a,\imath}$ were ordinarily conserved, its divergence $-g_{4}\sum_{a,b,c}c_{a}f_{abc}\sum_{\imath}\varepsilon_{\imath}A_{b,\imath}j_{c,\imath}$ would vanish for every field, so the coefficients would satisfy $\sum_{a}c_{a}f_{abc}=0$ for every pair $(b,c)$. That condition says $[\sum_{a}c_{a}t_{a},t_{b}]=0$ for every $b$: the element $\sum_{a}c_{a}t_{a}$ would be central. **$\mathfrak{su}(4)$ is simple and has no central element, so $c=0$.** There is no ordinarily conserved combination of the fifteen, and the check is one line of structure constants rather than an enumeration. **The statement is on shell**, the divergence equalling that right-hand side only after the Euler equation is used: it is a statement about the algebra *together with* the fact that the current is built from charged fields. **A vanishing divergence would be an identity of the algebra alone**, and no combination has one.

**Why this is the fluid's version of a sentence the Lagrangian article already prints.** That article says the ordinary divergence is not zero and that **above $M_{\mathrm{VR}}$ there is a current and no charge**. A charge is a conserved density, a conserved density a closed combination of the fifteen, and none closes. **The fifteen transport one another and conserve nothing**, and the reason is the algebra's simplicity, not a property of the fields.

**What happens below $M_{\mathrm{VR}}$.** The residual algebra is nine-dimensional: its generators are the nine that commute with the vacuum $P_{0}$, and their action on the chart leaves the degenerate pairs alone. **The charge returns when the residual algebra does**, and its count is the count of generators the condensate does not move — nine, which the same table gives.

**The objection.** *A conservation law that fails is not a conservation law, so the fluid has no continuity equation at all.* It has one, and it is covariant: $\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0$ holds **on shell** — it is the covariant divergence of the Yang–Mills equation, not an off-shell identity (the off-shell identity is $D_{\jmath}D_{\imath}\mathbb{F}^{\imath\jmath}=0$). **What fails is the ordinary version — which is what a fluid's continuity equation usually is** — and no exchange-free component exists.

## Helmholtz Fails Covariantly Only

**The Bianchi identity is the fluid's statement that the vorticity is a curl.** $D_{\imath}\mathbb{F}_{\jmath\kappa}+D_{\jmath}\mathbb{F}_{\kappa\imath}+D_{\kappa}\mathbb{F}_{\imath\jmath}=0$ holds for every connection. Written with ordinary derivatives,

$$
\partial_{\imath}F_{a,\jmath\kappa}+\partial_{\jmath}F_{a,\kappa\imath}+\partial_{\kappa}F_{a,\imath\jmath}
=-g_{4}f_{abc}\bigl(A_{b,\imath}F_{c,\jmath\kappa}+A_{b,\jmath}F_{c,\kappa\imath}+A_{b,\kappa}F_{c,\imath\jmath}\bigr),
$$

so the ordinary version of the identity fails, and **it fails by the same term as before, with the same sign**: the connection contracted with the field, summed cyclically, times $-g_{4}$. **The coincidence is not one**: the Euler transport term is $-g_{4}f_{abc}A_{b,\imath}F_{c,\imath\jmath}$ and the right-hand side above is its cyclic image, so the two failures are one object and not two look-alikes. **A plus there would make them differ by a sign at the one place a reader can compute both sides.**

**Three readings of one line.** The abelian identity $\mathrm{d}F=0$ says the vorticity is the curl of a potential, hence that vortex lines cannot end, hence Helmholtz's first theorem. Covariantly the same holds: the vorticity is the covariant curl of the connection, and the covariant vortex lines do not end. **The ordinary statement is false**, and its failure is the commutator.

**What replaces Helmholtz's second theorem.** Circulation is materially conserved in an ideal fluid because the vorticity is frozen into the flow. Here it is frozen in *covariantly*, and the ordinary circulation changes by the connection's transport. **So the vortex lines are transported by the flow and simultaneously rotated by the connection**, the rotation being a gauge rotation.

**The sharp break with the eight.** At those rungs the vorticity was either identically zero (Schrödinger), an identity of the chart (charged Schrödinger), or a derived object whose transport was the velocity's transport (Dirac, Proca). **Here the vorticity has an equation of its own, first order in the vorticity, and it is the equation of motion.** Helmholtz's theorems become statements about that equation's structure constants rather than about the velocity's.

## The Gauss Law Is the Constraint, and the Fluid Is Not Incompressible

**The temporal component is the Gauss law, a first-class constraint.** $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath t}=+g_{4}j_{a,t}$ contains no second time derivative of $A_{a,t}$: it involves the canonical momenta $E_{a,i}=F_{a,it}$ and the charge density, but not $\ddot A_{a,t}$. **Gauge-invariantly it is a constraint** — fifteen of them, each first class and each generating a gauge transformation; each first-class constraint removes one canonical pair, i.e. two phase-space degrees of freedom, and the count of physical polarisations follows from that. **It does not "determine $A_{a,t}$":** $A_{a,t}$ is the Lagrange multiplier conjugate to the constraint, fixed only after a gauge condition is imposed.

**In the fluid chart this is the multiplier.** $A_{a,t}$ is the scalar potential — the Lagrange multiplier — and in a gauge that solves the constraint (temporal or Coulomb type) the Gauss law is elliptic: it gives $A_{a,t}$ from the charge distribution at once. **A fluid whose multiplier is fixed by an elliptic equation with the charge as its source is a fluid with an instantaneous pressure** — the structure of an incompressible fluid, with one difference that matters. **The "instantaneous pressure" is gauge-dependent**: it is the Coulomb-gauge reading of the constraint, not a gauge-invariant statement.

**The difference.** In an incompressible fluid the constraint is that the velocity's divergence vanishes and the pressure is the multiplier. Here the *electric* divergence equals the charge, so what is fixed is the field's longitudinal part. **The fluid is not incompressible; it is charge-constrained**: the divergence that is set is the field's, and it is set by the source, not to zero.

**Why this is the rung the Proca pair predicted.** At the vector rungs the free fluid was incompressible and the charged one not, because the Lorenz condition was the mass's gift: no mass, no condition. **The fifteen have no mass term** — the Lagrangian article lists that absence first, with its reason, that a mass term is not invariant — **so nothing sets a divergence to zero and the constraint that survives is the Gauss law**. The compressibility is the group's structure and not a choice, and the abelian limit does not restore it: the photon has no fluid, and the fifteen have an elliptic constraint instead.

## The Condensate in Its Eigenvalue Chart: Four Eigenvalue Labels and One Frame

**The decomposition.** $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ with $U_{\mathrm{frm}}\in\mathrm{U}(4)$ and $P=\mathrm{diag}(\rho_{1},\dots,\rho_{4})$ real. The stabiliser is the four diagonal phases, so the frame has $16-4=12$ physical parameters, and with the four eigenvalue labels the count is $16$ — the scalar's real components, exactly.

**The computation.** With $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ — anti-Hermitian in one line, $(U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}})^{\dagger}=(D_{\imath}U)^{\dagger}U=-U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$, because $\partial_{\imath}(U^{\dagger}U)=0$ and $A_{\imath}$ is Hermitian — and $[Ω,P]_{kl}=Ω_{kl}(\rho_{l}-\rho_{k})$,

$$
U_{\mathrm{frm}}^{\dagger}(D_{\imath}\Xi)U_{\mathrm{frm}}=\partial_{\imath}P+[Ω_{\imath},P],
$$

and the cross term between the two pieces vanishes because $[Ω,P]$ has zero diagonal. So

$$
\operatorname{tr}\bigl(D_{\imath}Ξ\bigr)^{\dagger}\bigl(D_{\imath}Ξ\bigr)
=\sum_{k}\bigl(\partial_{\imath}\rho_{k}\bigr)^{2}
+\sum_{k\ne l}\bigl|\Omega_{\imath,kl}\bigr|^{2}\bigl(\rho_{k}-\rho_{l}\bigr)^{2}.
$$

**Two statements, and the second is the article's.**

*The eigenvalue labels and the frame decouple.* The labels' gradients appear alone, with no cross terms and no connection. **A four-component fluid whose species share one frame has no relative kinetic energy except through the frame**, and that is exactly what the display says.

*The connection reaches the frame and never the labels.* Every appearance of $A$ is inside $\Omega$, and $\Omega$'s off-diagonal entries are weighted by $(\rho_{k}-\rho_{l})^{2}$. **So the force couples to the flow's internal rotation and to nothing else**, and the two consequences are the next two sections.

**The identity direction is invisible, and this is the Lagrangian article's sentence proved in one line.** Replace $A_{\imath}$ by $A_{\imath}+c_{\imath}\mathbb{1}$: the off-diagonal entries of $U_{\mathrm{frm}}^{\dagger}A_{\imath}U_{\mathrm{frm}}$ do not change, so those of $\Omega_{\imath}$ do not either; the diagonal shifts by $-ig_{4}c_{\imath}$ and enters only through $(\rho_{k}-\rho_{l})^{2}$ at $k=l$, which is zero. **So the display is unchanged** — a Hermitian matrix has no charge under the overall phase. The Lagrangian article's "the identity part of the vacuum is invisible to the force" is here a computation, and it is a structural zero rather than a small number.

**The centrifugal reading.** For one complex scalar the same computation gives $(\partial\varrho)^{2}+\varrho^{2}(\partial\theta-gA)^{2}$, and the $\varrho$-equation's $\varrho(\partial\theta-gA)^{2}$ term is the centrifugal force of the phase's rotation. **The display is the four-label version of that term**: the frame's rotation pushes the labels apart where the splitting is largest, and it does not act at all where they are equal.

## The Six Heavy Vectors Are Six Stratified Frame Directions

**The count, from the chart.** Each unordered pair $(k,l)$ carries one complex off-diagonal entry $U_{\mathrm{frm},kl}$, that is two real directions; twelve in all, and $4+12=16$.

### Densities, Signed Labels, and the Weight

**The splitting decides which pairs are heavy.** At $P_{0}=\mathrm{diag}(v,v,v,-3v)$ — the traceless direction VR's potential chooses, and therefore a below-VR evaluation — three pairs are split and three are degenerate. The weight $(\rho_{k}-\rho_{l})^{2}$ is nonzero on the split pairs $(k,4)$, $k=1,2,3$ — $3\times2=6$ real directions — and zero on the degenerate pairs $(1,2),(1,3),(2,3)$, another $6$. **The fourth eigenvalue is negative, so it is a signed label, not a density.** The branch on which all four eigenvalues are non-negative is *not* the traceless vacuum: a traceless diagonal matrix with non-negative entries has all entries zero. A four-density reading proper lives on a *different* vacuum, with a different degeneracy pattern and hence a different heavy/eaten partition.

**The eating *count* is sign-blind; the weights are not — and this correction matters.** Which weights *vanish* depends only on which eigenvalues *coincide*, so the count of six split and six degenerate directions is the same whether $\rho_{4}$ is read as $-3v$ or as $|{-3v}|=3v$. But the *numerical* weights are not sign-invariant:
$$
(\rho_{1}-\rho_{4})^{2}=(v-(-3v))^{2}=16v^{2}
\quad\text{but}\quad (v-3v)^{2}=4v^{2}.
$$
**The first version's claim that the Hessian and the weights are "the same on either branch" is wrong.** The physical mass is $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ with the *signed* eigenvalues — so $g_{4}^{2}\cdot16v^{2}$ on the signed branch, not $g_{4}^{2}\cdot4v^{2}$; the $4v^{2}$ is what one gets by taking absolute values without also changing $P$, which changes the physics. The fluid reading must therefore carry $|\rho_{k}|$ as the density together with a sign label that enters the weight, or give up calling all four eigenvalues "densities." **What survives automatically is only the *pattern* of vanishing** — hence the eating count — not the numbers. (§*Appendix B* reproduces the weights and the Hessian symbolically.)

**The identification.** The six split directions are the six that acquire a mass from the gauge-kinetic term: with $Ω=U_{\mathrm{frm}}^{\dagger}\partial U_{\mathrm{frm}}-ig_{4}U_{\mathrm{frm}}^{\dagger}AU_{\mathrm{frm}}$, the weight multiplies $g_{4}^{2}|(U^{\dagger}AU)_{kl}|^{2}$, so the off-diagonal connection components acquire the coefficient $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$. **The coefficient is schematic**: the weight times $g_{4}^{2}$ with $\operatorname{tr}(t_{a}t_{b})=\tfrac12\delta_{ab}$, the exact mass matrix being *The Restructuring of the Primordial Model*'s. **What the chart owns is the weight and its vanishing on the degenerate pairs**, not the number. **So the six heavy vectors and the six eaten directions are the same six, and the mass is the fluid's stratification stiffness.** The arithmetic — sixteen real scalars, six eaten, ten surviving — is in the chart: $4$ eigenvalue labels $+\ 6$ degenerate frame directions $=\ 10$. **The six are heavy below VR and massless above it**, and [The Mass Matrix of the Fifteen Connections](the-mass-matrix-of-the-fifteen-connections.html) in VR is where their masses are computed.

**Why this belongs in a fluid article.** Because it says what a heavy vector's mass is: **the frame's inertia against a density difference.** A rotation where the fluid is uniform costs nothing; one where it is stratified costs $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ per unit field. **That is the Higgs mechanism in fluid language**, exact at this level and gauge-invariant by construction, being written in the eigenvalues.

**The objection.** *This is the standard Higgs mechanism in a gauge-variant chart, so nothing is gained.* The mechanism is standard and the chart is gauge-invariant, which is the point: the display is invariant under $U_{\mathrm{frm}}\to U_{\mathrm{frm}}W$, $W$ a constant unitary, and the connection enters only through the covariant $\Omega$. **What the chart adds is where the mass sits**: not in a potential at a vacuum expectation value, but in the coefficient of a flow's rotation, weighted by an eigenvalue splitting.

## The Equation of State: Four Pressures and No Baroclinic Torque

**The potential in the chart.** Every invariant $\operatorname{tr}Ξ^{n}$ is $\sum_{k}\rho_{k}^{n}$, so

$$
V=\mu_{\Phi}^{2}\sum_{k}\rho_{k}^{2}+\mu_{2}^{2}\Bigl(\sum_{k}\rho_{k}\Bigr)^{2}
+\lambda_{1}\sum_{k}\rho_{k}^{4}+\lambda_{2}\Bigl(\sum_{k}\rho_{k}^{2}\Bigr)^{2}
+\lambda_{3}\Bigl(\sum_{k}\rho_{k}\Bigr)^{2}\sum_{k}\rho_{k}^{2}+\lambda_{4}\Bigl(\sum_{k}\rho_{k}\Bigr)^{4},
$$

a function of the four eigenvalues and of nothing else. **This is the primordial action's six-term truncation, not the most general renormalisable potential.** If $V$ is required to be the most general $Z_{2}$-even ($\Xi\to-\Xi$) quartic, the invariant $\operatorname{tr}\Xi\,\operatorname{tr}\Xi^{3}=u_{1}u_{3}$ is also allowed — total degree four, even under the $Z_{2}$ — and is absent above; the odd invariants $\operatorname{tr}\Xi$, $\operatorname{tr}\Xi^{3}$, $(\operatorname{tr}\Xi)^{3}$ are forbidden by the $Z_{2}$. **The six coefficients are the truncation's; the chart below uses only what they supply**, and "the group does not fix them" stands for whichever set is chosen.

**So the equation of state is barotropic in the only sense available at this rung: no velocity enters it.** The potential carries no derivative; the kinetic term is the only place one appears. **So the baroclinic torque vanishes**: the force $-\partial V/\partial\rho_{k}$ is a gradient in the eigenvalue coordinates, parallel to the label's gradient pair by pair.

**But the baroclinic question is moot here, and the article says why rather than claiming a triumph.** At the eight rungs the vorticity was derived and the question was whether a flow from rest could generate it; the answer was always no. **Here the vorticity is never generated: it is initial data, constrained only by the Gauss law** — with the qualification of §*The Rung's Mark* that, in second order, the electric part is momentum and the magnetic part is fixed by $A$, so “initial data” is a Palatini statement. The vanishing torque therefore says the *condensate* cannot rotate its own vorticity — a statement about the source, not about the vorticity's existence.

**What the four-label equation of state does say — in the six-term truncation.** The pressure is anisotropic by construction: one pressure per label, $\partial V/\partial\rho_{k}$, rather than one scalar. **A four-label fluid with four pressures has four sound speeds**, the eigenvalues of the Hessian $\partial^{2}V/\partial\rho_{k}\partial\rho_{l}$ along the physical directions. **Every Hessian and sound-speed statement below is that of the six-term $V$ displayed above**, not of the general $Z_{2}$-even quartic. The six coefficients are free and the group does not fix them. **The naive count is then wrong**: a general symmetric $4\times4$ Hessian has ten independent entries — four eigenvalues, six mixing angles — which six coefficients cannot fix. **At the vacuum it is far more restricted, exactly.** At $P_{0}=\mathrm{diag}(v,v,v,-3v)$ it is block-diagonal: a $2\times2$ block on the distinguished label and the sum of the equal three — the matrix's entries in that order — and a degenerate pair on the two directions that redistribute the equal three at fixed sum, with

$$
\begin{pmatrix}h_{44} & h_{4\Sigma}\\ h_{4\Sigma} & h_{\Sigma\Sigma}\end{pmatrix}
=\begin{pmatrix}2\bigl(54\lambda_{1}+60\lambda_{2}+12\lambda_{3}\bigr)v^{2}+2\mu_{2}^{2}+2\mu_{\Phi}^{2} & 2\sqrt{3}\,\bigl(\mu_{2}^{2}+12\lambda_{3}v^{2}-12\lambda_{2}v^{2}\bigr)\\ \cdot & 2\bigl(6\lambda_{1}+36\lambda_{2}+36\lambda_{3}\bigr)v^{2}+6\mu_{2}^{2}+2\mu_{\Phi}^{2}\end{pmatrix},
\qquad
\mu^{2}=2\bigl(6\lambda_{1}+24\lambda_{2}\bigr)v^{2}+2\mu_{\Phi}^{2}.
$$

**The basis is not orthonormal, and the $\sqrt3$ says so.** "$\Sigma$" is the unnormalised sum $e_{1}+e_{2}+e_{3}$, of norm $\sqrt3$; $h_{4\Sigma}$ and $h_{\Sigma\Sigma}$ are the matrix elements between $e_{4}$ and $\Sigma$, so the off-diagonal carries a factor $\sqrt3$ and the diagonal a factor $3$. **In particular $\mu_{2}^{2}$ *does* enter off-diagonally**: $\mu_{2}^{2}(\operatorname{tr}\Xi)^{2}$ contributes $2\mu_{2}^{2}$ to every entry of the raw $4\times4$ Hessian, because $\partial^{2}u_{1}^{2}/\partial\rho_{i}\partial\rho_{j}=2$ for all $i,j$; the $\sqrt3$ in $h_{4\Sigma}$ is the basis's, not a coefficient's. Appendix B reproduces the whole block and the degenerate eigenvalue $\mu^{2}$ symbolically, entry by entry, in this basis.

**So there are three distinct sound speeds, one of them doubly degenerate, and one mixing angle** — between the distinguished direction and the sum — and not four and two. **Two of the six coefficients never reach the Hessian there**: $\lambda_{4}$ enters only through $(\operatorname{tr}Ξ)^{4}$, whose second derivative carries $(\operatorname{tr}Ξ)^{2}$ and vanishes on the traceless vacuum, and $\mu_{2}^{2}$ and $\lambda_{3}$ only through the single combination $\mu_{2}^{2}+12\lambda_{3}v^{2}$ — each entry above carries it. **Four numbers, not six** — exactly what three speeds and one angle can hold.

**The eigenvalue label's equation.** Varying $\rho_{k}$ in the chart,

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\rho_{k}
=-\tfrac12\frac{\partial V}{\partial\rho_{k}}
+2\sum_{l\ne k}\bigl(\rho_{k}-\rho_{l}\bigr)\sum_{\imath}\varepsilon_{\imath}\bigl|\Omega_{\imath,kl}\bigr|^{2},
$$

with the $\tfrac12$ and the $2$ one statement and not two normalisations. **The variation gives** $-2\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\rho_{k}$ **for the inertia**, $4\sum_{\imath}\varepsilon_{\imath}|\Omega_{\imath,kl}|^{2}(\rho_{k}-\rho_{l})$ **for the centrifugal drive** — the double sum counts each pair twice — **and** $-\partial V/\partial\rho_{k}$ **for the pressure**; dividing by $2$ puts the d'Alembertian at unit coefficient. **What is convention-free is the ratio**: four to one in the variation, two to $\tfrac12$ here; a display with $1$ and $\tfrac12$ has divided one term and not the other. **The centrifugal term is the one-scalar case's $\varrho(\partial\theta-gA)^{2}$**, weighted by the splitting and diagonal in the labels.

**What is absent, and deliberately.** There is no Bohm term of the Madelung shape in the equation as written, because the display above is the equation for the density and not for its square root. **Dividing by $2\rho_{k}$ produces the square root's d'Alembertian and nothing further**: $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\sqrt{\rho_{k}}/\sqrt{\rho_{k}}=\tfrac12\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\rho_{k}/\rho_{k}-\tfrac14\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\rho_{k})^{2}/\rho_{k}^{2}$ is an identity, so the quantum stress is that one combination — **the Bohm term plus the gradient-squared residue the rewriting carries** — and not a second contribution. **It is diagonal in the eigenvalue-label basis**, a consequence of the chart and not an approximation.

## The Helicity Term

**The one dimension-four term the display does not write.** $\operatorname{tr}(\mathbb{F}\wedge\mathbb{F})$ is a total derivative, $\mathrm{d}\,\mathrm{CS}(A)$ with $\mathrm{CS}$ the Chern–Simons three-form, and its integral is quantised **under standard boundary conditions and normalisation**. It is admitted by the group and its coefficient $\theta_{4}$ is free.

**In the fluid chart it is the helicity.** In the abelian case $\int A\wedge\mathrm{d}A=\int\vec A\cdot\vec B$ is exactly the fluid's helicity, the linkage number of the vortex lines; non-abelianly the same construction carries the trace and the commutator inside $\mathbb{F}$. **So $\theta_{4}$ is the coefficient of the flow's helicity**, and the quantisation of its integral says helicity is a counting invariant of the vorticity, not a continuous charge.

**Two consequences, both of them the Lagrangian article's, restated.** A total derivative does not enter the local equations, so **the helicity term does not change the fluid's equations at all**: it labels the flow's topology and nothing in §*The Euler Equation* moves. Its redundancy above $M_{\mathrm{VR}}$, where a chiral rotation of the sixteen removes it, reads: the label can be shifted by relabelling the source's chirality, possible exactly when the source is massless.

**What is not claimed.** The identification of $\theta_{4}$ with a fluid helicity is an identification and not a derivation, and the article labels it. What is derived is the total-derivative property and the resulting absence from the equations.

## The Fermions Are the Source

**A scope statement, so that the reading is not overextended.** The sixteen Weyl fields enter the fluid only through $j_{a}$ and through the Yukawa matrix. **They are not a second fluid here.** The alternative chart — the sixteen as sixteen zitterbewegung flows, each with its own density and vorticity — is the spin-half article's, a different chart of the same action and not a correction to this one.

**What the source does to the fluid.** It carries the charge the vorticity responds to, is transported by the same $g_{4}$, and its ordinary divergence is not zero either, for the same commutator reason. **So the source rides the flow and exchanges with it**, and the Euler equation is not homogeneous. **At the eight rungs the source was the fluid**; here the fluid is the vacuum's condensate and the source is matter — the rung's largest change of vocabulary.

## What This Rung Adds to the Eight

| rung | what the field is | the velocity | the vorticity | continuity |
| --- | --- | --- | --- | --- |
| Schrödinger | a wavefunction | the phase gradient | zero, identically | the phase's equation |
| Klein–Gordon | a wavefunction | a four-gradient | the central class's field strength | the phase's equation |
| Dirac | a spinor | a frame element | the frame's Maurer–Cartan form | the phase's equation |
| Proca, free | the current | the field's direction | the curl of the current | the Lorenz condition, an identity |
| Proca, charged | the current, complex | the frame | the covariant curl | the covariant Lorenz condition |
| $\mathrm{SU}(4)$ | the vorticity's potential | the condensate's frame | the connection's curvature, dynamical | covariant, with the exchange as its failure |

**Three things the table makes visible.** The velocity's source moves from the field to the condensate. The vorticity moves from a derived quantity to a field with its own first-order equation. And continuity moves from a separate equation to an **on-shell** consequence of the vorticity's equation — one that is covariant, and whose ordinary version measures exchange.

**The one thing that does not change.** At every rung the fluid's equations are obtained by varying an action and reading which term supplies which object. **That is the identity the collection exists to establish**, and this rung is its last and largest instance: fifteen vorticity fields, four eigenvalue labels, one frame, one $g_{4}$.

## Objections

**"A fluid has one velocity; this has none."** The velocity is $\Omega_{\imath}$, the condensate's covariant frame derivative — a single $\mathfrak{u}(4)$-valued object, sixteen real components per $\imath$, of which the twelve off-diagonal are the physical flow and the four diagonal are the stabiliser directions. The fifteen connections are not fifteen velocities; they are one vorticity with fifteen internal components. **The mode count is the check, and it must be stated in the phase it is taken.** In the *symmetric* phase: fifteen massless gauge fields contribute $15\times2=30$ transverse polarisations, the condensate $16$ real scalars, the sixteen Weyl fields $32$ real (each two), giving $30+16+32=78$. In the *broken* phase the six eaten scalars become the longitudinal modes of six now-massive vectors: $9\times2+6\times3=36$ for the gauge sector, $10$ surviving scalars, $32$ for the source, giving $36+10+32=78$. **The total is the same because the six scalars are the six longitudinal modes**; the first version's "$30$ transverse polarizations for the fifteen" was the symmetric-phase count and must not be read as the broken-phase gauge count.

**"Calling $\mathbb{F}$ a vorticity is a metaphor, since there is no velocity whose curl it is."** It is not a metaphor at the level of the identities: $\mathbb{F}$ is antisymmetric, its covariant divergence is the source, and its covariant cyclic sum vanishes — the definition of a vorticity in the eight rungs' sense. **What is genuinely metaphorical is the material reading of the vortex lines**, as §*Helmholtz Fails Covariantly Only* says: the lines are transported by the flow but are not its own lines, because the velocity and the vorticity's potential are different objects.

**"The eigenvalue chart degenerates at level crossings, so it cannot be a chart of the physics."** It cannot be a global chart, and the degeneracy is physical: at $\rho_{k}=\rho_{l}$ the frame's identification of that pair fails and the connection's coupling to it vanishes. **The chart's singularity and the restoration of the symmetry are the same point**, which is why the chart is worth using: it shows the two as one.

**"None of this constrains $\mathrm{SU}(4)$, so it is decoration."** Correct, and it is the same status the Lagrangian article claims for its display: transcription and not derivation. **The fluid reading is a change of chart of a transcribed action**, and its content is the location of each object in a term, not a new equation.

## Open Questions

**The velocity potential's global existence.** Inverting $\mathbb{F}=\mathrm{d}A-ig_{4}[A,A]$ for $A$ requires the covariant Poincaré lemma, and it fails on a nontrivial bundle. **So the vorticity potential is a patch object**, and on the instanton the patches do not glue. Whether the reading survives as a patchwise flow, or the instanton is where it ends, is not settled.

**The four eigenvalue labels' flow at a crossing.** At $\rho_{k}=\rho_{l}$ the frame's two directions degenerate and the effective description has a residual $\mathrm{U}(2)$ on that pair. **Whether the fluid there is a four-fluid with a symmetry or a two-fluid with a doubled label** is not settled, and the answer decides what the restructuring looks like.

## Summary

The $\mathrm{SU}(4)$ action's fluid reading has four objects and one coupling. The four eigenvalue labels ($\rho_{k}$, the diagonal of $P$) come from the polar decomposition — signed labels that are callable densities only on a non-traceless branch; the velocity is the frame's covariant logarithmic derivative $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$, a $\mathfrak{u}(4)$-valued object with second-order frame dynamics; the equation of state is $V$ of the eigenvalues, barotropic with four pressures; and the vorticity is the connections' curvature, a variable whose equation is first order in it (second order in $A$) rather than a derived quantity with no equation of its own.

The kinetic term's chart is the article's one computation, and it carries three results: the eigenvalue labels and the frame decouple, the cross terms vanishing because $[Ω,P]$ has zero diagonal; the connection reaches the frame only, weighted by the eigenvalue splittings; and the identity direction is invisible to a Hermitian condensate — the Lagrangian article's "identity part of the vacuum" as a structural zero.

The conservation laws are all covariant and all fail ordinarily by one term, the connection contracted with the field it transports. Continuity fails by $f_{abc}A_{b}j_{c}$; Helmholtz fails by $f_{abc}A_{b}F_{c}$; and no combination of the fifteen is ordinarily conserved, because a closed combination would be a central element of a simple algebra.

The constraint is the Gauss law and not incompressibility: the fifteen have no mass term, so there is nothing to set a divergence to zero. The six heavy vectors are the six frame directions the vacuum's eigenvalue splitting singles out, with mass $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ up to the generators' normalisation: the Higgs mechanism read as the frame's inertia against a density difference. The helicity term is $\theta_{4}$, a total derivative that does not enter the equations, and the fermions are the source and not a second fluid.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Xi=U_{\mathrm{frm}}PU_{\mathrm{frm}}^{\dagger}$ | the scalar's polar decomposition; $U_{\mathrm{frm}}$ the frame, $P=\mathrm{diag}(\rho_{k})$ the eigenvalue matrix |
| $\rho_{k}$, $k=1,\dots,4$ | the four eigenvalues, ordered; **signed labels**, densities only on a non-traceless branch |
| $\Omega_{\imath}=U_{\mathrm{frm}}^{\dagger}D_{\imath}U_{\mathrm{frm}}$ | the frame velocity, covariant, anti-Hermitian; $\mathfrak{u}(4)$-valued, 16 real components (12 off-diagonal physical) |
| $A_{\imath}=\sum_{a}A_{a,\imath}t_{a}$ | the connection, Hermitian; the vorticity potential |
| $\mathbb{F}_{\imath\jmath}$ | the vorticity, all indices lower, $\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}-ig_{4}[A_{\imath},A_{\jmath}]$; raising costs one $\varepsilon$ per index |
| $g_{4}$ | the one coupling; in the fluid reading it enters $\mathbb{F}$ and $\Omega$ |
| $j_{a,\jmath}$ | the current: a fermion bilinear plus $2i\operatorname{tr}((D_{\jmath}Ξ)[t_{a},Ξ])$ |
| $\sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=+g_{4}j_{a,\jmath}$ | the Euler equation |
| $\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0$ | continuity, covariant, **on shell** (the covariant divergence of the Euler equation) |
| $-g_{4}f_{abc}A_{b,\imath}j_{c,\imath}=i\,g_{4}[A_{\imath},j_{\imath}]_{a}$ | the ordinary divergence; the exchange, with no combination cancelling |
| $(\rho_{k}-\rho_{l})^{2}$ | the weight of the frame's rotation, **signed** (not sign-invariant); zero on the degenerate pairs |
| $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$ | the six masses, the stratification stiffness |
| $V(\rho_{k})$ | the equation of state, four pressures; six truncation coefficients (a general $Z_{2}$ quartic adds $\operatorname{tr}\Xi\operatorname{tr}\Xi^{3}$) |
| $\theta_{4}$ | the coefficient of the helicity, $\operatorname{tr}(\mathbb{F}\wedge\mathbb{F})$ |

## Appendix A: Convention Check of the Two Transport Terms

**Purpose.** The referee, and any careful reader, is right to want the sign and the $i$ checked once, explicitly, against the stated conventions. This appendix does it in four steps and settles the factor that was said to separate the vorticity's transport from the current's.

**Conventions.** $[t_{a},t_{b}]=if_{abc}t_{c}$ with $f$ real and totally antisymmetric; $D_{\mu}=\partial_{\mu}-ig_{4}A_{\mu}$; $A_{\mu}$ Hermitian; the current $j_{a,\mu}$ real (checked at the end).

**Step 1 — the adjoint commutator.** With $[t_{b},t_{c}]=if_{bc}{}^{d}t_{d}$ and $f_{bc}{}^{a}=f_{bca}=f_{abc}$,
$$
[A_{\mu},j_{\mu}]_{a}=A^{b}_{\mu}j^{c}_{\mu}\,[t_{b},t_{c}]_{a}=i\,f_{abc}A^{b}_{\mu}j^{c}_{\mu}.
$$

**Step 2 — the covariant divergence.** Acting on the adjoint ($j=j_{a}t_{a}$),
$$
D_{\mu}j^{\mu}_{a}=\partial_{\mu}j^{\mu}_{a}-ig_{4}[A_{\mu},j^{\mu}]_{a}
=\partial_{\mu}j^{\mu}_{a}-ig_{4}\bigl(i f_{abc}A^{b}j^{c}\bigr)
=\partial_{\mu}j^{\mu}_{a}+g_{4}f_{abc}A^{b}j^{c}.
$$

**Step 3 — on shell.** $D_{\mu}j^{\mu}_{a}=0$ gives
$$
\partial_{\mu}j^{\mu}_{a}=-g_{4}f_{abc}A^{b}j^{c}=i\,g_{4}[A_{\mu},j^{\mu}]_{a}.
$$
**This is the whole of the apparent "$-i$."** Read as a commutator, the exchange carries $+ig_{4}$; read in structure constants it is real, $-g_{4}$; and they are the same term, the $i$ being the one inside $[t_{b},t_{c}]=if_{bc}{}^{d}t_{d}$, which multiplies the $-ig_{4}$ of $D$ to give $-i\cdot i=+1$. The first version's $+ig_{4}f_{abc}A_{b}j_{c}$ kept the commutator's $i$ while writing the structure-constant form — an artefact, now corrected.

**Step 4 — the Euler side, for comparison.** The same cancellation acts on the field strength, $D_{\mu}F_{a}=\partial_{\mu}F_{a}+g_{4}f_{abc}A^{b}F^{c}$, so $\varepsilon D F=g_{4}j$ rearranges to
$$
\partial_{\mu}F_{a,\mu\nu}=-g_{4}f_{abc}A_{b,\mu}F_{c,\mu\nu}+g_{4}j_{a,\nu}.
$$
Thus *both* transports are the same real structure-constant term $-g_{4}f_{abc}A^{b}(\cdot)^{c}$, which is exactly what "one object, two occurrences" should mean. The "factor $-i$" of the first version does not exist.

**Reality of $j$.** The fermion bilinear $\bar\xi\gamma_{\mu}t_{a}\xi$ is real. The condensate piece $2i\operatorname{tr}\bigl((D_{\mu}\Xi)[t_{a},\Xi]\bigr)$: $D_{\mu}\Xi$ is Hermitian, $[t_{a},\Xi]$ is anti-Hermitian, and the trace of Hermitian $\times$ anti-Hermitian is purely imaginary, so $2i\times$ imaginary is real. Hence $j_{a,\mu}$ is real and the structure-constant display carries no $i$. **If one instead normalises $j\to ij$ (anti-Hermitian), the printed $+ig_{4}$ returns; the overall phase of $j$ is a convention and the physics is untouched.** The convention used throughout is the real, Hermitian one.

## Appendix B: The Hessian and the Signed Weights, Verified Symbolically

**What was checked.** The block of §*The Equation of State* and the degenerate eigenvalue $\mu^{2}$ were reproduced with a computer-algebra system directly from
$$
V=\mu_{\Phi}^{2}u_{2}+\mu_{2}^{2}u_{1}^{2}+\lambda_{1}u_{4}+\lambda_{2}u_{2}^{2}+\lambda_{3}u_{1}^{2}u_{2}+\lambda_{4}u_{1}^{4},
\qquad u_{n}=\sum_{k}\rho_{k}^{n},
$$
by forming $H_{ij}=\partial^{2}V/\partial\rho_{i}\partial\rho_{j}$ and evaluating at $P_{0}=(v,v,v,-3v)$. In the basis $\{e_{4},\ \Sigma=e_{1}+e_{2}+e_{3},\ (1,1,-2,0),\ (1,-1,0,0)\}$ the result is exactly
$$
h_{44}=2\bigl(54\lambda_{1}+60\lambda_{2}+12\lambda_{3}\bigr)v^{2}+2\mu_{2}^{2}+2\mu_{\Phi}^{2},
$$
$$
h_{4\Sigma}=2\sqrt{3}\,\bigl(\mu_{2}^{2}+12\lambda_{3}v^{2}-12\lambda_{2}v^{2}\bigr),
\qquad
h_{\Sigma\Sigma}=2\bigl(6\lambda_{1}+36\lambda_{2}+36\lambda_{3}\bigr)v^{2}+6\mu_{2}^{2}+2\mu_{\Phi}^{2},
$$
and the last two directions give the doubly degenerate
$$
\mu^{2}=2\bigl(6\lambda_{1}+24\lambda_{2}\bigr)v^{2}+2\mu_{\Phi}^{2}.
$$
These agree with the text, entry by entry.

**The referee's concern, resolved.** The referee expected $h_{4\Sigma}$ *not* to carry $\mu_{2}^{2}$, on the ground that $\mu_{2}^{2}(\operatorname{tr}\Xi)^{2}$ "contributes only diagonally." It does not: $\partial^{2}u_{1}^{2}/\partial\rho_{i}\partial\rho_{j}=2$ for **every** $i,j$, so $\mu_{2}^{2}u_{1}^{2}$ adds $2\mu_{2}^{2}$ to all sixteen entries of the raw Hessian. The factors $\sqrt3$ (off-diagonal) and $3$ (diagonal) are the Gram matrix of the non-orthonormal basis, since $\Sigma$ has norm $\sqrt3$: $h_{4\Sigma}=\tfrac{1}{\sqrt3}\sum_{j\le3}H_{4j}$ and $h_{\Sigma\Sigma}=\tfrac{1}{3}\sum_{i,j\le3}H_{ij}$. **So the displayed block is correct as written**; the only thing it was missing was the statement of the basis, now added.

**Also verified.** $\lambda_{4}$ drops out at the traceless $P_{0}$ (its second derivative carries $(\operatorname{tr}\Xi)^{2}$, which the vacuum sends to zero), and $\mu_{2}^{2},\lambda_{3}$ enter the block only through $\mu_{2}^{2}+12\lambda_{3}v^{2}$ — both as the text states. The weights are *not* sign-invariant: $(v-(-3v))^{2}=16v^{2}$ while $(v-3v)^{2}=4v^{2}$, so the physical mass is $g_{4}^{2}\cdot16v^{2}$ on the signed branch, while the eating *pattern* (three split pairs, three degenerate) is unchanged.

## Appendix C: Response to the Referee

| point | verdict | where addressed |
| --- | --- | --- |
| 1. Negative eigenvalue; weights/Hessian not branch-invariant | **Adopted** | §*Densities, Signed Labels, and the Weight*; Appendix B |
| 2. Frame is dynamical; $\Omega$ has 16, not 12, components | **Adopted** | §*The Rung's Mark*; §*Conventions*; §*Objections* |
| 3. Covariant continuity is on shell | **Adopted** | §*The Euler Equation*; §*The Fifteen Divergences* |
| 4a. Potential incomplete ($\operatorname{tr}\Xi\operatorname{tr}\Xi^{3}$ allowed) | **Adopted** | §*The Equation of State* |
| 4b. Hessian off-diagonal should not carry $\mu_{2}^{2}$ | **Not borne out** | Appendix B (verified symbolically) |
| 5. Gauss law: constraint, not elliptic fixing of $A_{0}$ | **Adopted** | §*The Gauss Law* |
| 6. "Vorticity fundamental" misleading | **Adopted** | §*Introduction*; §*The Rung's Mark*; §*Summary* |
| 7. Mode count 30 vs 36 after breaking | **Adopted** | §*Objections* (both phases, total 78) |
| $-i$ factor and sign in $\partial\cdot j$ | **Checked, corrected** | Appendix A |
| "Euler equation" as rhetorical | **Kept, quoted** | §*Status of this revision* |
| "current is the only place the two meet" | **Qualified** | §*The Rung's Mark* |
| helicity "quantised" | **Qualified** (boundary conditions) | §*The Helicity Term* |
| "fluid equations" vs "fluid-like chart" | **Reframed** | §*Status of this revision* |
| **Second report** | | |
| 1. $\Omega$ is not invariant under constant relabelling; only the weighted sum is | **Adopted** | §*Conventions* |
| 2. "densities" terminology inconsistent | **Adopted** | §*Conventions*; section titles; Summary |
| 3. Hessian section should state the six-term truncation | **Adopted** | §*The Equation of State* |
| 4. "vorticity is initial data" needs a Palatini qualification | **Adopted** | §*The Rung's Mark*; §*The Equation of State* |
| 5. "current is the only place they meet" qualification | **Already qualified**, no action | §*The Rung's Mark* |

**On the reviewer's bottom line.** The referee's recommendation — reframe as an exact chart/transcription rather than a derivation of hydrodynamics — is accepted and is now the article's stated status. Points 1, 2, 3, 5, 6 and 7 were genuine overstatements and are corrected in place; point 4a is a real omission, now flagged; point 4b is the one item where the referee's reasoning does not hold, and Appendix B settles it symbolically. With these changes the article stands as what it always was at bottom — a fluid-like *chart* of a transcribed action, whose content is the location of each object in a term — and no longer claims a hydrodynamic limit it does not supply. The **second report's** four remaining items — $\Omega$'s covariance, the “densities” terminology, the six-term-truncation caveat and the Palatini qualification of “initial data” — are adopted in the table above; the single point still contested, the first report's 4b, remains settled in the article's favour by the symbolic check of Appendix B.

## Further Reading

- [The $\mathrm{SU}(4)$ Action of the Relativistic Quantum Case: Eleven PMEFT Rows at the Traceless Vacuum and Three Scalar Masses](the-su4-action-of-the-relativistic-quantum-case-eleven-pfeft-rows-at-the-traceless-vacuum-and-three-scalar-masses.html). Which Lagrangian this article reads, settled row by row against the PMEFT display: six entries identical, one tied, none dropped, and the three scalar masses the vacuum produces.
- [The Lagrangian and the Primordial Model: The $\mathrm{SU}(4)$ Action, One Coupling on Fifteen Generators](the-lagrangian-and-the-primordial-model.html). The action this article reads, its variation, the fifteen Gauss laws, and the ceiling that makes both transcriptions.
- [The Yang–Mills Equation in Biquaternionic Form](the-yang-mills-equation-in-biquaternionic-form.html). The covariant conservation, the failure of ordinary conservation, and the Bianchi identity at the $\mathrm{SU}(2)$ rung, where the same three statements appear with three generators.
- [The Force Content of the Primordial Model: One Connection, a Nine-Dimensional Kernel and Rank Five](the-force-content-of-the-primordial-model-one-connection-a-nine-dimensional-kernel-and-rank-five.html). What the fifteen directions are, and which of them the condensate can see.
- [The Scalar Content: One Matrix and Ten Survivors](the-scalar-content-one-matrix-and-ten-survivors.html). The census that this article's $4+6=10$ reproduces from the chart.
- [The Restructuring of the Primordial Model and the Mass of the Six Leptoquarks](the-restructuring-of-the-primordial-model-and-the-mass-of-the-six-leptoquarks.html). The six heavy vectors' masses, which §*The Six Heavy Vectors Are Six Stratified Frame Directions* writes as $g_{4}^{2}(\rho_{k}-\rho_{l})^{2}$.
- [The Primordial Potential: One Symmetric Minimum above $M_{\mathrm{VR}}$](the-primordial-potential-one-symmetric-minimum-above-m-c.html). The six coefficients, and the minimum whose eigenvalue pattern the chart uses.
- [The $\mathrm{SU}(4)$ Instanton: A Matrix Transcription Outside the Algebra](the-su4-instanton-a-matrix-transcription-outside-the-algebra.html). The topological density whose coefficient is $\theta_{4}$, and the bundle on which §*Open Questions* expects the vorticity potential to fail to glue.
- [The Charged Spin-One Fluid from the Polar Action](charged-spin-one-fluid-equations-from-the-polar-action.html). The nearest earlier rung: the ordinary divergence failing to vanish, and the compressibility as the distance between two divergences.
- [The Primordial Force Law: Differentiating the Guidance Equation, and the Two Wong Terms](the-primordial-force-law-and-the-two-wong-terms.html). This article's chart differentiated: the guidance equation for the frame, the momentum lemma, the curvature residue that needs three species, and where Wong's two equations actually sit.
- [The Two-Fluid Model in Biquaternionic Form](the-two-fluid-model-in-biquaternionic-form.html). The precedent for a multi-component fluid with relative velocities, which the twelve frame directions generalise.
- [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html). The collection's founding statement of what a fluid reading of a field equation is for.
- Jean-Marie Souriau, *Structure of Dynamical Systems* (Birkhäuser, 1997), for a flow's vorticity as an antisymmetric two-form and the covariant statement of Helmholtz's theorems.
- Vladimir I. Arnold and Boris A. Khesin, *Topological Methods in Hydrodynamics* (Springer, 1998), for helicity as a linkage invariant and the Chern–Simons form of a flow.
- Darryl D. Holm and Boris A. Kupershmidt, "Poisson structures and Clebsch representations on groups," in *Fluids and Plasmas: Geometry and Dynamics* (AMS, 1984), for the Clebsch potential of a non-abelian flow and the multimomentum mapping that the fifteen components realise.
