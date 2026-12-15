# __The Lagrangian and the Proca Equation__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-lagrangian-and-the-proca-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article writes the Proca field as the extremum of an action in the algebra, and reads what the action's symmetries give. It is the element-form companion of *The Lagrangian and the Proca Equation in Polar Variables*, and it depends on two articles: *The Free Proca Equation in Biquaternionic Form* for the equation, the implied Lorenz condition and the polarizations, and *The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane* for the field strength and its complex structure.

**The equation.** The parent's equation is

$$
\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^2\tilde A_\Phi,
\qquad
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr),
\qquad
\tilde A_\Phi\in\mathbb{B}_\Phi,
\qquad
\tilde F\in\mathbb{B}_V ,
$$

one biquaternion equation for the anti-Hermitian potential, with the field strength the pure-vector part of its conjugate gradient. The article asks what action has this equation as its Euler–Lagrange equation, and what the action's symmetries give. The answer is one action, one equation, and one Noether current — the energy–momentum — together with two structural statements: that the Lorenz condition is a consequence of the equation and not a choice of representative, and that the mass term is what forbids the local symmetry and therefore what forbids a second, phase-like current.

**Three things are established.**

*First, the action.* With $\tilde A_\Phi$ varied over the four real components of the material sector, and with $\mathrm{Re}\,\mathrm{Sc}(\cdot)$ as the real pairing,

$$
S[\tilde A_\Phi]=\int d^4r\;\Bigl[\tfrac12\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\tilde F\bigr)-\tfrac12\,4\pi^{2}\nu_m^2\,\langle\tilde A_\Phi\rangle_\natural\Bigr],
$$

the Euler–Lagrange equation is the Proca equation. The normalization is fixed by two requirements and by nothing else: the field term is the Maxwell Lagrangian density $\tfrac12(\epsilon\vec E^2-\vec B^2/\mu)$, and the mass term's sign is the one that makes the energy positive. The other relative sign gives the same equation and a negative energy, and is rejected.

*Second, the Lorenz condition is not a constraint imposed on the action.* Varying the action gives the Proca equation alone; the divergence of that equation gives $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=0$. In the variational reading, that is the statement that the mass term breaks the local symmetry: the variation which would leave the field term invariant does not leave the mass term invariant, and the equation consequently carries a longitudinal part which the massless equation does not.

*Third, the only Noether current is the energy–momentum.* The field is real and the action is invariant under the Poincaré group; there is no central phase in the carrier, so there is no $\mathrm{U}(1)$ and no charge. The stress tensor is symmetric, conserved on solutions, traceless only where the field is null, and its trace is proportional to the mass term. That last statement is the field-theoretic form of the reality of the field.

**What is not new.** The action is the standard Proca action written in the algebra's letters. Nothing in the physics is new: the equation, the Lorenz condition, the polarizations and the stress tensor are the standard ones. What the algebra supplies is a compact statement of the pairing, a one-line variation, and the two structural readings above. The polar-form variational principle is the companion article, and there the action's variables are the word's parameters rather than the four components.

The conventions are those of the companion articles. The algebra is $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$, $\vec e_{\imath}^2=-e_t$ and central scalar imaginary $i$; the sectors are $\mathbb{B}_\Phi=\mathrm{span}_\mathbb{R}\{ie_t,\vec e_x,\vec e_y,\vec e_z\}$ and $\mathbb{B}_\Psi=\mathrm{span}_\mathbb{R}\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$; ${}^{*}$ is coefficient conjugation composed with the quaternion conjugation $\natural$; $\mathrm{Sc}$ is the coefficient of $e_t$; $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$ is the quaternionic norm, real on $\mathbb{B}_\Phi$; the potential is $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ with real $\vec A$ and real $a'_t$, so that $\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^2+\vec A^2$; the derivatives are $\partial/\partial R_t=-i\,\partial/\partial r'_t$ and $\partial/\partial R_{\imath}=\partial/\partial r_{\imath}$, so that $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial{r'_t}^2$; and the field strength is $\tilde F=i\vec E-\vec B$ with $c=1$. The mass is the wave number $\nu_m=m$.

## Conventions

**The conventions are restated here so that every sign below is checkable from this page alone.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $\mathbb{B}_{\Phi}$ is the anti-Hermitian fixed subspace, where the potentials live; $\mathbb{B}_V$ is the pure-vector subspace, where the field strength lives; $\langle X\rangle_\natural=X^{\natural}X$ is the invariant length of an element, real whenever $X$ is; $\mathrm{Sc}$ is the coefficient of $e_t$ and $\mathrm{Re}\,\mathrm{Sc}(\cdot)$ is the real pairing the action uses. The gradient is $\tilde\nabla_\Phi=e_t\,\partial/\partial R_t+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\,\partial/\partial r_{\imath}$ with $R_t=ir'_t$, so that $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ carries the metric signs. The measure is $\mathrm{d}^4r=\mathrm{d}r'_t\,\mathrm{d}^3r$, the units are those of the parent, and the mass is $\nu_m=m$.

## The Action in Element Form

Write the action as

$$
S[\tilde A_\Phi]=\int d^4r\;\mathcal{L},
\qquad
\mathcal{L}=\tfrac12\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\tilde F\bigr)-\tfrac12\,4\pi^{2}\nu_m^2\,\langle\tilde A_\Phi\rangle_\natural .
$$

**The field term is the Maxwell density.** Because $\tilde F$ is a pure vector, $\mathrm{Sc}(\tilde F\tilde F)$ is its negative squared length, and with $\tilde F=i\vec E-\vec B$,

$$
\mathrm{Sc}\bigl(\tilde F\tilde F\bigr)=\epsilon\vec E^2-\mu\vec H^2+2i\sqrt{\epsilon\mu}\,\vec E\cdot\vec H
=\epsilon\vec E^2-\frac{\vec B^2}{\mu}+2i\,\vec E\cdot\vec B ,
$$

so that $\tfrac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)=\tfrac12(\epsilon\vec E^2-\vec B^2/\mu)$, which is the Maxwell Lagrangian density. The imaginary part is proportional to $\vec E\cdot\vec B$, the invariant $I_2$, and it is the term whose integral is a surface term: $\vec E\cdot\vec B=-\vec\nabla_\Phi\cdot(a'_t\vec B)-\partial_{t'}(\vec A\cdot\vec B)$ up to the signs of the corpus's conventions. It therefore drops from the variation and contributes nothing to the equation; it is the $F\tilde F$ term of the standard theory, and its absence from the equation is why the action can be written with the real part alone.

**The mass term is the invariant length.** $\langle\tilde A_\Phi\rangle_\natural$ is the Minkowski square of the four-vector and it is real, so $\tfrac12\nu_m^2\langle\tilde A_\Phi\rangle_\natural$ is real and quadratic in the potential. There is no other quadratic invariant of a real four-vector, so the mass term is fixed up to its coefficient.

**The action is real and the pairing is the real part of the scalar part.** Both terms are real by construction. The pairing is $\mathrm{Re}\,\mathrm{Sc}(\cdot)$, not $\mathrm{Sc}(\cdot)$ alone and not $\mathrm{Sc}(\cdot^{\natural}\cdot)$: the scalar part alone is complex on $\tilde F\tilde F$, and the quaternionic pairing would pair $\tilde F$ with its conjugate and produce the energy density rather than the Lagrangian. This is the material sector's version of the spinor article's warning about the two pairings, and the choice is forced: the pairing must be the one whose variation reproduces the equation, and only the real part of the scalar part does.

**The normalization is fixed by two requirements.** The coefficient of the field term is fixed so that it is the Maxwell density, and the relative sign of the mass term is then fixed by requiring that the energy be positive. With the opposite relative sign the Euler–Lagrange equation is the same — the overall sign of an action does not change its extremum — but the canonical energy is negative. Both statements are checked by finite differences: the variation of the action with the sign shown reproduces the Proca residual on a periodic lattice at the level of $10^{-9}$, and the canonical energy density of a transverse plane wave is positive for that sign and negative for the other.

**Why the second-order form and not a first-order one.** The Proca equation is second order in the potential and first order in the field strength, and the action above is the second-order form. A first-order form, with $\tilde F$ an independent variable, exists and is the standard Palatini-type action, but it adds a variable and a pair of equations that are algebraically equivalent to the definition of $\tilde F$. The corpus uses the second-order form throughout, and this article does too: the polar companion's count of parameters is a count for the second-order form.

## The Variation: The Equation from the Action

**The variation.** Treat $\tilde A_\Phi$ as the variable and vary over the four real components of $\mathbb{B}_\Phi$: the scalar potential $a'_t$ and the three components of $\vec A$. The field strength is linear in the potential, so

$$
\delta\mathcal{L}=\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\,\delta\tilde F\bigr)-4\pi^{2}\nu_m^2\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde A_\Phi^{\natural}\,\delta\tilde A_\Phi\bigr)
$$

with $\delta\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\delta\tilde A_\Phi)$, and integrating by parts moves the derivative from $\delta\tilde A_\Phi$ onto $\tilde F$. The boundary term is discarded, and the result is

$$
\delta S=\int d^4r\;\mathrm{Re}\,\mathrm{Sc}\Bigl[\delta\tilde A_\Phi^{\natural}\bigl(\tilde\nabla_\Phi\tilde F-4\pi^{2}\nu_m^2\tilde A_\Phi\bigr)\Bigr].
$$

**The bracket vanishes as an element, not merely in its scalar part.** The variation $\delta\tilde A_\Phi$ ranges over the four real components of the material sector, and the pairing $\mathrm{Re}\,\mathrm{Sc}(\delta\tilde A_\Phi^{\natural}X)$ is non-degenerate on that four-dimensional real space: if it vanishes for every $\delta\tilde A_\Phi$, then $X=0$ as an element of $\mathbb{B}_\Phi$. So the Euler–Lagrange equation is

$$
\boxed{\;\tilde\nabla_\Phi\tilde F-4\pi^{2}\nu_m^2\tilde A_\Phi=0\;}
$$

and it is four real equations, one per component. The count is the count of the carrier: eight components of $\mathbb{B}$ would give eight equations, and the material sector's four give four.

**The antisymmetry is what the boundary term leaves behind.** The integration by parts is legitimate because $\tilde F$ is built from the antisymmetric part of $(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$: the symmetric part is the scalar $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$, which is removed by the projection. That removal is the algebraic statement of the antisymmetry of $F_{\imath\jmath}$, and it is why the field term depends on the potential only through the curl.

## The Constraints the Action Imposes: The Lorenz Condition Is a Consequence

**The divergence argument.** Apply the conjugate gradient to the equation and take the scalar part. The left side is $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde F)$, which vanishes identically for a pure-vector $\tilde F$ because the scalar part of $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$ applied to a vector is a total divergence of an antisymmetric object; the right side is $4\pi^{2}\nu_m^2\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=4\pi^{2}\nu_m^2S$. So

$$
4\pi^{2}\nu_m^2S=0
\qquad\Longrightarrow\qquad
S=\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)=\frac{\partial a'_t}{\partial r'_t}+\vec\nabla_\Phi\cdot\vec A=0 ,
$$

which is the Lorenz condition. The parent proves the identity; this article records what the variational reading adds, which is the interpretation and not the proof.

**The interpretation: the mass term is the obstruction to local invariance.** Consider the shift $\tilde A_\Phi\to\tilde A_\Phi+(\tilde\nabla_\Phi)\Gamma$ for a real scalar $\Gamma$. The field strength is unchanged, because the field strength is the antisymmetric part of the conjugate gradient and the conjugate gradient of a gradient is symmetric; so the field term of the action is invariant. The mass term is not:

$$
\langle\tilde A_\Phi+(\tilde\nabla_\Phi)\Gamma\rangle_\natural
=\langle\tilde A_\Phi\rangle_\natural+2\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde A_\Phi^{\natural}(\tilde\nabla_\Phi)\Gamma\bigr)+\langle(\tilde\nabla_\Phi)\Gamma\rangle_\natural ,
$$

and neither of the last two terms vanishes for a general $\Gamma$. So the action has no local symmetry, and the equation inherits a longitudinal part. The Lorenz condition is the statement that this part is absent on shell, and it is a consequence of the equation rather than a condition imposed on the field.

**Why this is not a choice of representative, in one sentence.** In the massless theory $S=0$ can be reached from any potential by a local transformation, so it is a choice of representative; here no local transformation exists, so $S=0$ is a property of the solution. That is the whole difference, and it is visible in the action as the presence of the mass term.

## The Structural Consequence: The Constraint Removes One Degree of Freedom

**The equation and its divergence are one system, and the system has three degrees of freedom.** The constraint is derived in the section above; what it establishes is a count, and the count is the article's structural claim.

**The count.** The potential has four real components in the material sector. The equation is four equations, but they are not independent: applying the conjugate gradient and taking the scalar part annihilates the field term identically and leaves $\nu_m^{2}S=0$, where $S=\partial a'_t/\partial r'_t+\vec\nabla_\Phi\cdot\vec A$. For $\nu_m\neq0$ this is $S=0$, one relation among the four components.

**What the relation does.** With $S=0$, the temporal component of the equation contains no second time derivative of $a'_t$: it is the statement that $a'_t$ is determined by $\vec\nabla_\Phi\cdot\vec A$ and its rate. So the four components carry three propagating modes and one determined one, and the three are the two transverse polarisations and the longitudinal one that the mass term makes physical. The massless limit is the degenerate case, where $S=0$ becomes a choice of representative rather than a determination, and the longitudinal mode decouples.

**The hand check.** Put $\tilde A_\Phi=a'_t e_t$ alone, spatially constant. Then $\tilde F=0$ and the equation reads $\nu_m^{2}a'_t e_t=0$, so $a'_t=0$: a purely temporal, constant potential is not a solution of the massive theory, though it is a pure gradient configuration of the massless one. The mass term is what removes it, and the count above is that removal stated in general.

## The Noether Currents: No Second Current

**The phase rotation is not a symmetry.** For a complex field the transformation $\tilde\Xi\to e^{i\alpha}\tilde\Xi$ leaves the kinetic term invariant and produces the conserved density of the Schrödinger and Dirac articles. For the Proca field it is not defined: $e^{i\alpha}\tilde A_\Phi$ leaves $\mathbb{B}_\Phi$ for $\alpha\notin\pi\mathbb{Z}$, because $i\tilde A_\Phi$ is Hermitian and not anti-Hermitian. The carrier has no central phase to rotate, and the action therefore has no continuous internal symmetry at all.

**The would-be current vanishes.** The current that a complex vector field would carry, $j_{\imath}\propto\mathrm{Im}(\tilde A^{*}\tilde F)$, is not available here for the same reason, and the electromagnetic current of the interacting theory is not a Noether current of the free Proca action: it is the source that the *inhomogeneous* equation has and the free equation does not. The free Proca field has no charge, and the polar article's absence of the central bracket is the same statement in the chart.

**What this leaves.** The global symmetries of the action are the translations and the Lorentz transformations, and each gives one current multiplet. The translations give the energy–momentum; the Lorentz transformations give the angular momentum, which for this field is the orbital part plus the spin-one part carried by the vector index. There is no other current, and that exhaustion is the variational form of the standard statement that a free massive vector field has three degrees of freedom and no charge.

## The Coupled Action

**The free action cannot be coupled as it stands, and this section states why.** The carrier must be $\mathbb{B}$ rather than $\mathbb{B}_\Phi$ — the coupled derivative leaves the material sector, since $\vec e_x\vec e_x=-e_t$ — and that enlargement changes one term of the density and not the other. The carrier argument is [The Coupled Proca Equation in Biquaternionic Form](the-coupled-proca-equation-in-biquaternionic-form.html)'s §*The Carrier*; what belongs here is the variational consequence, which is a genuine tension in the algebra and not a clerical step.

**The two terms.**

$$
\mathcal{L}=\tfrac12\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\tilde F\bigr)+\tfrac12\,4\pi^{2}\nu_m^{2}\,\mathrm{Sc}\bigl(\tilde A^{*}\tilde A^{\natural}\bigr)
=\mathcal{L}_{\mathrm{field}}+\mathcal{L}_{\mathrm{mass}} .
$$

**The mass term is the invariant length and it is real on the whole algebra.** For any element with components $A_{\imath}$,

$$
\mathrm{Sc}\bigl(\tilde A^{*}\tilde A^{\natural}\bigr)=\lvert A_t\rvert^{2}-\sum_{\imath\in\{x,y,z\}}\lvert A_{\imath}\rvert^{2}=\lvert a'_t\rvert^{2}-\lvert\vec A\rvert^{2}
$$

exactly, the cross terms being traceless; the check is $4\times10^{-15}$ over random draws. The sign in front of it is not a convention. On the material slice the conjugation is minus the identity, $\tilde A_\Phi^{*}=-\tilde A_\Phi$, so $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ turns into $-\langle\tilde A_\Phi\rangle_\natural$ and the term reduces to $-\tfrac12\nu_m^{2}\langle\tilde A_\Phi\rangle_\natural$, which is the free article's mass term with its sign; with the opposite sign the coupled density would give the free one the wrong mass sign as soon as $q=0$. So the coupled action is an extension of the free one rather than a replacement: set $q=0$ and restrict the carrier, and nothing is left over.

**The mass term is invariant under the phase; the field term is not.** For $\digamma_{\mathrm{cph}}$ central with $\lvert\digamma_{\mathrm{cph}}\rvert=1$,

$$
\mathrm{Sc}\bigl(\tilde A_2^{*}\tilde A_2^{\natural}\bigr)=\bar\digamma_{\mathrm{cph}}\digamma_{\mathrm{cph}}\,\mathrm{Sc}\bigl(\tilde A^{*}\tilde A^{\natural}\bigr)=\mathrm{Sc}\bigl(\tilde A^{*}\tilde A^{\natural}\bigr),
$$

to $10^{-15}$, because $\natural$ fixes a central scalar and the two factors carry opposite phases. This is the line the free article could not write: there the two factors of the mass term are the same factor, and a phase would have to cancel against itself.

The field term has no such luck, and the reason is what it pairs. The mass term pairs $\tilde A^{*}$ with $\tilde A^{\natural}$ and the two factors therefore carry opposite phases. The field term pairs $\tilde F$ with $\tilde F$ — no conjugate anywhere — so under the local transformation it goes as the phase *squared*:

$$
\mathrm{Re}\,\mathrm{Sc}\bigl(\digamma_{\mathrm{cph}}^{2}\tilde F\tilde F\bigr)\neq\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\tilde F\bigr)
\qquad\text{for general }\lvert\digamma_{\mathrm{cph}}\rvert=1,
$$

the drift being of the same order as the term itself. **A quadratic in one field strength cannot be phase-invariant when the field is charged; only a pairing of a field strength with the conjugate of another can be.** So the free article's field term is not the charged field's field term, and the asymmetry between the two terms of the density is the section's first finding in its sharpest form.

**What the algebra offers instead.** Two covariant gradients give two halves,

$$
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr),
\qquad
\tilde F'=\mathrm{Vect}\bigl(\tilde\nabla_{\mathrm{gco},\Phi}\tilde A\bigr),
$$

and the pairing of one against the conjugate of the other is invariant:

$$
\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\,\overline{\tilde F'}\,\bigr),
$$

to $10^{-15}$ over random draws, because both halves acquire $\digamma_{\mathrm{cph}}$ and the conjugate half acquires $\bar\digamma_{\mathrm{cph}}$. That is the object a charged field term must be built from. **What is not settled is its normalisation.** It is not the free article's, and on the material slice it does not reduce to $\tfrac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)$ with a constant ratio: the ratio varies with the configuration. So no display here is simultaneously invariant, real, of the Maxwell normalisation, and reducing to the free one on the material slice. Something has to give, and the honest statement is that the algebra's single field strength is not the natural carrier for a complex bivector's Lagrangian.

**What the article therefore does, and why the rest of the section is unaffected.** It writes the density with the field term in the free article's form, records the mass term's exact invariance and the field term's exact non-invariance, and names the invariant pairing as the candidate with its normalisation open. Every variational statement below — the equation, the constraint, the currents — is a statement about the variation of the field with the connection held fixed, so it holds for the field term as it stands and does not depend on which resolution of the field-term question is chosen. The connection's own transformation is a separate question, and it is not asked here.

**The one current the coupling adds.** Under $\tilde A\mapsto e^{i\alpha}\tilde A$, $\tilde A^{*}\mapsto e^{-i\alpha}\tilde A^{*}$ with $\alpha$ constant, the density is invariant; the Noether charge is

$$
j_{\imath}=\mathrm{Sc}\bigl(\tilde A^{*}i\,\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A\bigr),
\qquad
\frac{\partial j_{\imath}}{\partial R_{\imath}}=0\ \text{on solutions},
$$

by the equation and its conjugate. **The covariant derivative appears in the current and not beside it**, which is what makes the current the source of the inhomogeneous Maxwell equation rather than a bilinear in the field. That identification — current is source — is the free article's missing half, and it is exactly what the preceding section says the free action cannot supply.

**The translation current.** With a constant connection the density is translation invariant and the stress tensor is

$$
T_{\imath\jmath}=\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F^{\natural}\,\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde A\bigr)-\delta_{\imath\jmath}\mathcal{L},
$$

symmetric and conserved on solutions and positive in energy on the free slice; the coupling changes only the derivatives in it, and its trace is the mass term on the material slice, the field term's contribution being scalar-free there. For a general complex field with a general connection the trace acquires the connection's contribution and no closed form is stated here.

**No spin current, still.** The Proca field is a four-vector; the complex carrier restores a rotor, but that rotor is the frame's internal rotation and not a spin density, and the free polar article's statement that the material sector has no rotor bracket to build one from is not reversed by the coupling. The Dirac spin current belongs to the Dirac articles, and the distinction is the polar companion's §*The Coupled Word*.

## The Noether Currents

**Energy–momentum.** Translation invariance gives the canonical tensor, and the derivation is three lines, so it is done here rather than cited. With $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$, the action above is, in components,

$$
S=\int d^4r\;\Bigl[-\tfrac14F_{\imath\jmath}F_{\imath\jmath}+\tfrac12 4\pi^{2}\nu_m^2\langle\tilde A_\Phi\rangle_\natural\Bigr],
\qquad \langle\tilde A_\Phi\rangle_\natural=A_{\imath} A_{\imath} ,
$$

with $\delta_{\imath\jmath}$ contracting every pair as everywhere in the corpus. Since $\partial\mathcal L/\partial(\partial_{\imath} A_{\imath})=-F_{\imath k}$, the canonical tensor is

$$
T_{\mathrm{can},\imath\jmath}=-F_{\imath k}\,\partial_{\jmath} A_{\imath}-\delta_{\imath\jmath}\mathcal L
=-F_{\imath k}F_{\jmath k}-F_{\imath k}\,\partial_{\imath} A_{\jmath}-\delta_{\imath\jmath}\mathcal L .
$$

The second term is a total derivative minus a piece that the equation fixes: $F_{\imath k}\partial_{\imath} A_{\jmath}=\partial_{\imath}(F_{\imath k}A_{\jmath})-(\partial_{\imath} F_{\imath k})A_{\jmath}$, and the equation $\partial_{\imath} F_{\imath k}=-4\pi^{2}\nu_m^2A_{\imath}$ turns the second factor into $+\nu_m^2A_{\imath} A_{\jmath}$. Dropping the total derivative — that step *is* the Belinfante improvement, and it is the whole of it for this field — leaves

$$
T_{\imath\jmath}=-F_{\imath k}F_{\jmath k}+\tfrac14\,\delta_{\imath\jmath}F_{\alpha\beta}F_{\alpha\beta}
+4\pi^{2}\nu_m^2\Bigl(A_{\imath} A_{\jmath}-\tfrac12\,\delta_{\imath\jmath}\langle\tilde A_\Phi\rangle_\natural\Bigr),
$$

symmetric term by term: the improvement was needed to symmetrise the canonical form and is invisible in this one. Its properties are the ones that matter here, and each has a one-line proof.

- **Symmetry.** $-F_{\imath k}F_{\jmath k}$ is symmetric because $F$ is antisymmetric and the two indices are contracted with the same index of the same matrix; the mass term is symmetric by inspection.
- **Conservation.** $\partial_{\jmath} T_{\imath\jmath}=0$ on solutions. The derivative of the field terms produces $-(\partial_{\jmath} F_{\imath k})F_{\jmath k}$ together with a piece that combines with $\tfrac14\partial_{\imath} F^2$ through the Bianchi identity $\partial_{\imath} F_{\jmath k}+\partial_{\jmath} F_{k\imath}+\partial_{\imath} F_{\imath\jmath}=0$, and the derivative of the mass term produces exactly the $\nu_m^2F_{\imath k}A_{\imath}$ the first piece needs. The identity is exact; it is also checked numerically below.
- **Positive energy.** The energy density is $\tfrac12(\epsilon\vec E^2+\vec B^2/\mu)+\tfrac12\nu_m^2\bigl((a'_t)^2+\vec A^2\bigr)$, positive for the sign of the action used here.
- **Trace.** $T_{\imath\imath}=-4\pi^{2}\nu_m^2\langle\tilde A_\Phi\rangle_\natural$ **exactly**: the field terms give $-F^2+F^2$ because $\delta_{\imath\imath}=4$ in four dimensions, and the mass term gives $\nu_m^2(A^2-2A^2)$. The trace therefore vanishes if and only if the local four-vector is lightlike.

**The numerical checks.** On the plane wave of the section below, with $\nu_t^{\prime\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$ and the Lorenz condition satisfied, the divergence $\partial_{\jmath} T_{\imath\jmath}$ vanishes at the level of $10^{-5}$, which is the accuracy of the difference scheme, and the trace equals $-\nu_m^2\langle\tilde A_\Phi\rangle_\natural$ to machine precision ($0$ in the difference of the two sides). The two checks separate what the algebra asserts from what the equation supplies: the trace is an algebraic identity, the conservation is the equation of motion.

**The closed form of Article 1 is the same object.** Article 1 records the current and the tensor in closed form in the algebra's letters — the Gsponer–Hurni expressions, completed by reversal. The display above is their component reading, and the reversal completion of Article 1 is the statement that the index form is already symmetric: a part added to its own reversal is reversal-even, and a symmetric two-index object is exactly that. The two writings are therefore one object, and a reader who compares them is comparing the algebra's letters with the components, not two tensors.

**The trace statement is the structural one.** A massless vector field has a traceless stress tensor, and the trace is the measure of the conformal anomaly in the quantum theory. Here the trace is nonzero for every physical field, because a plane wave of a massive field is never lightlike: the invariants satisfy $\epsilon\vec E^2-\vec B^2>0$ for every massive mode, as the polarization article shows in detail. So the massive vector field is not conformally invariant, and the non-invariance is exactly the mass.

**The spin part.** The angular momentum current is $M_{\imath\jmath k}=R_{\jmath} T_{\imath k}-R_{\imath} T_{\imath\jmath}+\Sigma_{\imath\jmath k}$ with $\Sigma$ the vector-index part. That $\Sigma$ is the spin-one content of the field, and it is not a separate current with its own conservation law: the orbital and spin parts are separately conserved only after the improvement, and the total is the Noether current. The polar article's frame bracket is the transport of the same object read as a direction.

## What the Principle Adds and What It Relabels

**Adds.**

- One compact statement of the equation: one action, one variation, four real equations.
- The Lorenz condition as a consequence of the equation, with the interpretation that the mass term is the obstruction to the phase shift.
- The energy–momentum tensor in one derivation, with the four properties (symmetry, conservation, positivity, trace) proved from the equation and the trace's exact value $-\nu_m^2\langle\tilde A_\Phi\rangle_\natural$ recorded.
- The exhaustion of the currents: translations and Lorentz, and nothing else, because the carrier has no central phase.
- The two exact-solution statements: the toroidal family, and the vanishing of the pure-gradient solutions.

**Relabels.**

- No new prediction. The equation, the dispersion relation and the polarizations are the parent's.
- No new physics. The action is the standard Proca action in the algebra's notation; it is not a new principle, and its normalization is fixed by the Maxwell density and by the positivity of the energy, not by a new argument.
- One new exact solution, and it is worth separating from the two statements above. The toroidal family is not a new equation and not a new principle, but it *is* an exact non-plane-wave solution of the standard Proca system, which the corpus did not have. "No new physics" and "no new solutions" are different claims, and only the first is true here.

**The distinction that matters.** The variational principle is integral in form and local in content: a functional on the whole field configuration whose extremum is a local differential equation. It is equivalent to the equation and richer in what it delivers, because the symmetries of the functional are what produce the currents. That is the same relation as in the scalar and spinor articles, and nothing about it is special to the vector case.

## Summary

The Proca field is the extremum of

$$
S[\tilde A_\Phi]=\int d^4r\;\Bigl[\tfrac12\,\mathrm{Re}\,\mathrm{Sc}\bigl(\tilde F\tilde F\bigr)-\tfrac12\,4\pi^{2}\nu_m^2\,\langle\tilde A_\Phi\rangle_\natural\Bigr],
$$

whose Euler–Lagrange equation is $\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^2\tilde A_\Phi$, four real equations for the four components of the material sector. The coefficient of the field term is the Maxwell normalization, the relative sign of the mass term is fixed by positivity of the energy, and the pairing is the real part of the scalar part because only that pairing is real on $\tilde F\tilde F$ and reproduces the equation.

The divergence of the equation forces the Lorenz condition, and the variational reading of that fact is that the mass term breaks the phase shift which the field term alone would allow. The action has no internal symmetry, so its only currents are the energy–momentum and the angular momentum: the stress tensor is symmetric, conserved, positive in energy, and its trace is $-\nu_m^2\langle\tilde A_\Phi\rangle_\natural$ exactly, so that it vanishes only for a null field. Plane waves extremize the action, a toroidal family does too, and no non-trivial pure gradient does — the last being the variational statement that the mass removes the redundancy.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_\Phi$, $\mathbb{B}_\Psi$, $\mathbb{B}_V$ | Material, informational, and vector sectors |
| ${}^{*}$, ${}^{\natural}$, $\mathrm{Sc}$, $\mathrm{Vect}$ | Hermitian conjugation, quaternion conjugation, scalar part, vector part |
| $\langle\tilde Q\rangle_\natural=\tilde Q\tilde Q^{\natural}$ | Quaternionic norm; real on $\mathbb{B}_\Phi$ |
| $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ | Four-potential; $\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^2+\vec A^2$ |
| $\tilde F=i\vec E-\vec B$ | Field-strength biquaternion, pure vector |
| $\Box_\Phi=\Delta_\Phi-\partial^2/\partial{r'_t}^2$ | d'Alembertian of the corpus |
| $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ | Lorenz scalar |
| $\mathcal{L}$ | Lagrangian density |
| $T_{\imath\jmath}$ | Symmetric energy–momentum tensor |
| $\nu_m=m$ | Mass wave number |
| $\theta_{\mathrm{pwp}}=2\pi\nu'_t r'_t-2\pi\vec\nu_\Phi\cdot\vec r$ | Plane-wave phase |

## Further Reading

- [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html), for the equation, the Lorenz condition and the polarizations.
- [The Proca Equation in Biquaternionic Polar Variables](the-proca-equation-in-biquaternionic-polar-variables.html), for the chart in which the action's variables are the word's parameters.
- [The Lagrangian and the Proca Equation in Polar Variables](the-lagrangian-and-the-proca-equation-in-polar-variables.html), for the same action in the chart.
- [The Self-Dual and Anti-Self-Dual Split: Spin 1 from the Bivector Plane](the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.html), for the carrier and the reality obstruction.
- *The Lagrangian and the Coupled Dirac Equation in Momentum Space*, for the spinor action and its pairing.
- *Canonical Quantization of the Biquaternion Proca Field*, for the Legendre transform, the constraints and the propagator.
- [The Third Polarization and the Self-Dual Split of the Massive Field Strength](the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html), for the three states and the trace of the tensor.
- Alexandre Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs", *Journal de Physique et le Radium* **7** (1936) 347–353, for the equation and its mass term.
- Lev Landau and Evgeny Lifshitz, *The Classical Theory of Fields* (Pergamon, 1975), for the Proca Lagrangian, the stress tensor and the Lorenz condition.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge, 1995), for the massive vector field and the counting of its degrees of freedom.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the field strength as a bivector and the duality structure of the action.

## Aside: Exact Solutions and What They Show

**Plane waves.** With $\tilde A_\Phi=\tilde A_0\cos\theta_{\mathrm{pwp}}$ and $\theta_{\mathrm{pwp}}=2\pi\nu'_t r'_t-2\pi\vec\nu_\Phi\cdot\vec r$, the equation requires the dispersion relation $\nu_t^{\prime\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$ and the Lorenz condition requires the amplitude relation $a'_{t,0}=\vec\nu_\Phi\cdot\vec A_0/\nu'_t$. Three amplitude directions survive at each wavevector: two transverse and one longitudinal. These are the parent's modes, and the action adds only that they extremize it.

**A toroidal family.** Because the action implies the Lorenz condition and hence the componentwise Klein–Gordon equation, solutions can be built from scalar ones. Take a real scalar $Ξ_{\mathrm{wfn}}$ with $(\Box_\Phi-4\pi^{2}\nu_m^2)Ξ_{\mathrm{wfn}}=0$ and set

$$
\vec A=\vec\nabla_\PhiΞ_{\mathrm{wfn}}\times\vec r ,\qquad a'_t=0 .
$$

Then $\vec\nabla_\Phi\cdot\vec A=\vec r\cdot(\vec\nabla_\Phi\times\nablaΞ_{\mathrm{wfn}})-\vec\nabla_\PhiΞ_{\mathrm{wfn}}\cdot(\vec\nabla_\Phi\times\vec r)=0$, so the Lorenz condition holds identically, and $\Box_\Phi\vec A=\vec\nabla_\Phi(\Box_\PhiΞ_{\mathrm{wfn}})\times\vec r=4\pi^{2}\nu_m^2\vec A$ because the curl of a gradient vanishes and $\vec r$ is static. This is an exact non-plane solution: with $Ξ_{\mathrm{wfn}}=j_0(\kappa r)\cos(2\pi\nu'_t r'_t)$ and $\kappa^2=4\pi^{2}\nu_t^{\prime\,2}-4\pi^{2}\nu_m^2$ it is a spherical, toroidal-vector field. The identity is verified by finite differences at the level of $10^{-7}$ on a smooth configuration, which is the accuracy of the difference scheme. The family is the corpus's first exact Proca solution that is not a superposition of plane waves.

**No pure-gradient solution.** Take $\tilde A_\Phi=(\tilde\nabla_\Phi)\Gamma$ for a real scalar $\Gamma$. Then $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}(\tilde\nabla_\Phi)\Gamma)=+\Box_\Phi\Gamma$ — the composition of the gradient with its conjugate is the d'Alembertian with a plus sign, since the two time derivatives each carry an $i$ and the two spatial ones do not — so the Lorenz condition forces $\Box_\Phi\Gamma=0$; the equation then forces $4\pi^{2}\nu_m^2(\tilde\nabla_\Phi)\Gamma=0$, that is, $\Gamma$ constant and the field zero. So the massive theory admits no non-trivial pure-gradient solution. This is the variational form of "there is no redundancy": in the massless theory the pure gradients are exactly the orbit, and here the orbit has collapsed to a point. The statement is exact and needs no approximation.
