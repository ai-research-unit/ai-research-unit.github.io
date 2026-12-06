# __The Charged Spin-One Fluid: Three Currents and a Compressibility__

----> <a href="the-charged-spin-one-fluid_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The coupling changes the vector fluid more than it changes either of the other two, and the changes are countable. The free fluid's four parameters become eight, because the phase and the rotor return; the density stops being the field's norm; the current splits into three objects where the free article had one; the Lorenz condition stops being the continuity equation; and the fluid gains a compressibility, because the divergence the free article set to zero is now fixed by the field's own amplitude. Each of those is a statement about the same thing: the free vector fluid was the field itself, and the charged one is a field with a connection, which is two objects and not one.

The equation. The coupled Proca equation is

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^{2}\tilde A,
\qquad
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{iϙ}{h}\tilde A_\Phi,
$$

with the field strength built from the *covariant* gradients, $\tilde F=\frac12((\tilde\nabla_\Phi)^{\natural}_{\mathrm{gco}}\tilde A-\tilde\nabla_{\mathrm{gco},\Phi}\tilde A)_{V}$. The field strength therefore carries a term bilinear in the potential, $\frac{2\pi iϙ}{h}\mathrm{Vect}(\tilde A_\Phi^{\natural}\tilde A)$, and the equation is nonlinear in the field in a way the free one was not. The word is the four-factor decomposition

$$
\tilde A=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
\qquad \varrho>0,
$$

and the source article's ledger is that the eight real parameters are the eight real components of a complex four-vector.

Three things are established.

*First, the carrier doubles and the free branches are the real slice.* The free word was a scale, a direction and a discrete sign; the coupled word is a scale, a continuous phase, a boost and a rotor. The discrete sign of the free fluid is the real slice of the continuous phase, and the rotor is a parameter the free word had no room for.

*Second, the density decouples from the field's norm.* The free article could write $\varrho=\sqrt{-\sum_{\imath}\varepsilon_{\imath} A_{\imath} A_{\imath}}$ because the field was real; here the invariant $\tilde A\tilde A^{\natural}$ is the complex number $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, and the mass term's invariant $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ is $\varrho^{2}$ only where the rotor is trivial. The scale is a coordinate of the chart and not a property of the field, and the density the fluid carries is a choice of the chart's normalisation.

*Third, the constraint and the divergence are two different statements.* The scalar part of the coupled equation forces the covariant Lorenz condition, exactly and blindly to the frame; the *ordinary* divergence is then not zero, and its value is the field's own amplitude.

$$
\mathrm{Sc}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr)=0
\qquad\Longrightarrow\qquad
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)
=-\frac{2\pi iϙ}{h}\langle\tilde A\rangle_\natural
=-\frac{2\pi iϙ}{h}\,\varrho^{2}e^{2i\theta_{\mathrm{pha}}} .
$$

The free article's incompressibility is the $ϙ=0$ case, and it was the mass's gift. With the coupling the expansion is the amplitude.

What is not here. No new solution and no new particle. The article's subject is the fluid reading of the covariant Proca equation, and its work is to say what the coupling does to a fluid whose current *was* its field.

Position in the block. This article is the charged companion of [The Spin-One Fluid](../Relativistic%20Quantum%20Theory/the-spin-one-fluid.html). Its siblings are [The Charged Spin-Zero Fluid](../Standard Model Approximations/the-coupled-klein-gordon-equation-in-the-non-quantum-limit.html) and [The Charged Spin-Half Fluid](../../../articles_physics/the-classical-spin-half-fluid-continuity-the-lorentz-force-and-the-bmt-spin-transport.html), and §*The Three Charged Fluids* compares the three.

Conventions. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $^{\natural}$ is quaternion conjugation, $^{*}$ Hermitian conjugation, $\mathrm{Sc}$ the coefficient of $e_t$. The material sector is $\mathbb{B}_\Phi=\{i a'_t e_t+\vec A\}$ with $a'_t$ and $\vec A$ real, and the connection is $\tilde A_\Phi\in\mathbb{B}_\Phi$. The coupling is $ϙ$, $\nu_m=\frac{mc}{h}$, and $\langle\tilde A\rangle_\natural:=\tilde A\tilde A^{\natural}$ is the natural norm, a central complex number. The pairing is $\mathrm{Sc}(\cdot^{*}\cdot)$ throughout.

## The Word and the Two Restorations

The free word is the coupled word's real slice, and the slice's discreteness is the phase's collapse. The free article's decomposition is a scale, a direction and a sign, $A_{\imath}=\varepsilon\,\varrho\,u_{\imath}$ with $\varrho=\sqrt{-A^{2}}$ and $\varepsilon=\pm1$; the coupled one is

$$
\tilde A=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},
$$

whose phase is continuous and whose last factor is a rotor. Two parameters are restored and one is lost: the phase replaces the sign, the rotor is new, and the identification of the scale with the norm is what is lost.

The count is exact and it is the count of a complex four-vector. Eight real parameters for eight real components, which the source article verifies by exhibiting the inverse. The free word's four parameters were the count of a real four-vector, and the difference of four is the dimension of the space of phases times the space of rotors, less the constraint that keeps $\varrho$ positive.

**The phase is not a representative artefact here, and that is the structural difference from the two companion articles.** In the scalar and spin cases the connection is external and the phase's gradient is the momentum; here the field is the connection, and its phase is a physical parameter of the field. The mass term sees it: the invariant $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ is frame-dependent, and the parent's numbers are $\varrho^{2}$ whenever the rotor is trivial, whatever the rapidity, because a boost is a Lorentz transformation and the length is Lorentz invariant.

The parent's two limits are worth quoting because they are the article's evidence. With the rotor engaged and its axis collinear with the boost's, the ratio $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})/\varrho^{2}$ is independent of the rapidity and equal to $0.7648$ at rotor angle $0.7$; with the axes perpendicular the same angle gives $0.7648$, $0.7010$ and $0.4401$ at rapidities zero, one and two. So the mass term is the one object in the action that sees the frame's non-Lorentz part, and it sees it only through the angle between the rotor's axis and the boost's.

The natural norm is the other invariant and it is frame-blind. The computation is two lines and was checked to machine precision:

$$
\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}},
$$

because the central phase passes through $^{\natural}$ unchanged, and $\tilde U\tilde U^{\natural}=1$ and $\tilde u\tilde u^{\natural}=1$ for a Hermitian unit and a real unit. So the phase enters the natural norm squared and the frame does not enter it at all, which is exactly the opposite of the mass term's invariant.

Two invariants, two behaviours, and the fluid needs the first. The density of a fluid is one positive number at an event; the natural norm is complex and the mass term's invariant is frame-dependent. Neither is a density, and that is §*The Density Is Not the Invariant Length*.

## The Degenerate Set Shrinks

**The free fluid's domain excludes a hypersurface, and the charged fluid's excludes a surface of two dimensions fewer.** The free article's chart fails where the four-vector is null, $\langle\tilde A_\Phi\rangle_\natural=0$, which for a generic solution is a three-dimensional family of surfaces: the fluid reading is unavailable on a wall, and the density is not a non-negative function with nodal points but a positive function that fails to exist on that wall. The charged chart fails where the scale vanishes,

$$
\varrho=0,
$$

and nothing else. The phase, the rapidity, the axis and the rotor are angles and cannot degenerate; a nonzero complex four-vector always has a word.

For a *complex* four-vector, the condition for the complete polar decomposition to exist is that the vector be non-zero, and the zero set of a complex four-vector is a codimension-two set in spacetime. The lightlike condition of the real case is the extra requirement that the invariant length vanish, and a complex field's "length" $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ is not forced to vanish by the field's vanishing.

The consequence for the fluid reading is that the wall becomes an origin. The free article's most uncomfortable feature — a fluid whose density exists on both sides of a surface where the reading fails, with a discrete sign flipping at the crossing — is replaced by a fluid that exists wherever the field does not vanish and has no sign at all. The price is that the free article's clean statement "the density never vanishes, the chart fails first" is reversed: the density can vanish, and where it does the chart fails.

What the discrete sign becomes. The free article's $\varepsilon=\pm1$ is the sign of the component along the chosen branch; in the coupled word it is the real slice of $e^{i\theta_{\mathrm{pha}}}$, that is, the value of the phase at $\theta_{\mathrm{pha}}\in\{0,\pi\}$. So the free fluid's two branches are two points of one circle, and the free article's branch flip is the phase's passage through $\pi/2$.

A note on what the shrinking does not buy. It does not make the fluid globally a fluid: $\varrho=0$ is still a failure of the chart, and a solution with a zero is still not readable there. It makes the failure generic rather than structural, and for a fluid reading that is the right kind of failure: a density that vanishes at a point is an ordinary thing, a density that disappears on a wall is not.

## The Density Is Not the Invariant Length

**The free article's density was the field's own norm, and the charged field has no norm that could play the part.** The free article writes $\varrho=\sqrt{-\sum_{\imath}\varepsilon_{\imath} A_{\imath} A_{\imath}}$, positive by construction, and reads it as the fluid's density. In the coupled case there are three candidate objects and none of them is that:

| candidate | what it is | its behaviour |
| --- | --- | --- |
| $\varrho$ | the chart's scale | positive, arbitrary, fixed only by a normalisation convention |
| $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ | the natural norm | complex; frame-blind; independent of the rotor and the rapidity |
| $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ | the mass term's invariant | real; equals $\varrho^{2}$ only where the rotor is trivial; rapidity-independent when the axes are collinear |

The first is a coordinate, the second is complex, and the third is frame-dependent. A density must be one positive real number per event, and none of the three is.

What the free identification was really saying. The free article's sentence "the field is the current" is the conjunction of three facts that hold only for a real four-vector: the scale is the norm, the direction is the velocity, and the divergence of the field is the continuity equation. The free field had no phase to distinguish the first from the third, so the three objects collapsed into one and the reading was possible. With a complex field the three separate, and §*Three Currents* is the enumeration.

The scale is still what the fluid is normalised by, and the article says so without calling it a density. In the chart the word's first factor is $\varrho$ and every formula of the fluid layer is homogeneous in it: the velocity is independent of $\varrho$, the vorticity is independent of $\varrho$, and the stress is quadratic in it. So $\varrho$ is the fluid's amplitude and not its density, and the density the fluid actually carries is the charge density, which is a bilinear and not a norm.

The check that the identification must fail. On the free word the charge current vanishes identically, because the field is real and its conjugate is itself; on the coupled word it does not. A quantity that is zero on the free slice cannot become the density under a coupling that does not change the word's meaning, and the free article's "the field is the current" is therefore not a statement that survives as an approximation — it is a statement about the real slice.

What survives. The velocity's normalisation survives in a modified form: the free article's $\sum_{\imath}\varepsilon_{\imath} u_{\imath} u_{\imath}=-1$ becomes the statement that $\tilde A/\varrho$ is invertible *element* of the algebra, and its four-vector reading is the boost's. The free velocity's unit character is the boost's and not the field's, which the coupled word makes visible because the boost is a separate factor.

## Three Currents

**The coupled fluid carries three distinct currents where the free one carried a single object, and only one of them is conserved.** The three are the response, the direction and the charge.

The response is $m^{2}\tilde A$, and it is what the free article's current became. In the free case the equation $\sum_{\jmath}\partial_{\jmath} F_{\jmath\imath}=m^{2}A_{\imath}$ made $m^{2}A_{\imath}$ the source of the field strength's divergence, and the Lorenz condition made it conserved; the article therefore identified the field, the current and the response. With the coupling the equation sources $m^{2}\tilde A$ by the *covariant* divergence, $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^{2}\tilde A$, so the response is no longer conserved by the Lorenz condition alone: the connection's own term sits between them. The fluid's own field acts on its own current, and that is the self-interaction the free case could not have.

The direction is $\tilde A/\varrho$, and it is the generalisation of the free velocity. In the free case $A_{\imath}/\varrho=u_{\imath}$ was the unit flow and the current at once. Here $\tilde A/\varrho=e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ is a unit element whose boost is the flow, and it is conserved by nothing: its divergence is the divergence of the word, which is the constraint plus whatever the frame contributes.

The charge current is the bilinear, and it is the only one of the three the free case did not have. It is the current the phase symmetry of the complex field guarantees, and it vanishes identically on the real slice, which is why the free article never met it. The parent's ledger says the chart's expression for it is longer than the element form's without being more informative, and the article takes that as given: what matters for the fluid is that it exists and that it is the conserved one.

The three coincide only on the real slice, and that is the whole of the difference. With $\theta_{\mathrm{pha}}\in\{0,\pi\}$ and the rotor trivial, the response is proportional to the direction, the charge current vanishes, and the free article's identification is recovered. Off the slice the response and the direction differ by the phase and the rotor, and the conserved current is neither. So the coupling does not add a term to the free fluid's current; it separates one object into three.

What a reader should take from the count. A fluid whose current is its field needs no constitutive law for the current, because the field is already the unknown. A fluid whose current is a bilinear needs one, and the coupling does not supply it: the charge current is determined by the field, and the field is determined by the equation, so the fluid reading is closed in principle. What is lost is the free article's economy, not its consistency.

## The Lorenz Condition Is No Longer the Continuity Equation

The free article's identification was exact: the Lorenz condition and the divergence of the current were the same equation. With $A_{\imath}=ru_{\imath}$, the condition $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} A_{\imath}=0$ is $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}(\varrho u_{\imath})=0$, and the article's sentence is that the condition "is not an analogue of continuity; it is continuity". The coupled case separates them, and the separation is exact and computable.

The identity. The natural divergence of the covariant derivative differs from the ordinary one by the sum of the squares of the coefficients:

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}_{\mathrm{gco}}\tilde A\bigr)
=\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)
+\frac{2\pi iϙ}{h}\sum_{\imath} A_{\imath}^{2},
$$

and for a four-vector element the sum of the squares is the natural norm,

$$
\sum_{\imath} A_{\imath}^{2}=A_te_t\cdot A_te_t+\sum_{\imath\in\{x,y,z\}} A_{\imath}\vec e_{\imath}\cdot A_{\imath}\vec e_{\imath}
=A_t^{2}+\sum_{\imath\in\{x,y,z\}} A_{\imath}^{2}
=\tilde A\tilde A^{\natural},
$$

the cross terms cancelling and $\vec e_{\imath}^{2}=-e_t$ supplying the second sign. Both identities are exact for complex coefficients and were checked to machine precision, the second against $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ over random draws of the eight parameters.

The consequence on the constraint surface. The scalar part of the coupled equation is the covariant Lorenz condition, so the ordinary divergence is fixed:

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)
=-\frac{2\pi iϙ}{h}\,\tilde A\tilde A^{\natural}
=-\frac{2\pi iϙ}{h}\,\varrho^{2}e^{2i\theta_{\mathrm{pha}}} .
$$

The display is the article's headline. The ordinary divergence of the potential — which the free article set to zero and read as the continuity of the current — is now the field's own natural norm, times $\frac{2\pi iϙ}{h}$. **It is not a continuity equation and it is not zero: the fluid's expansion is its amplitude.**

Two real statements, and neither is the free one. Writing $\theta_{\mathrm{pha}}$ out,

$$
\mathrm{Re}\,\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)=+\frac{2\pi ϙ}{h}\varrho^{2}\sin 2\theta_{\mathrm{pha}},
\qquad
\mathrm{Im}\,\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)=-\frac{2\pi ϙ}{h}\varrho^{2}\cos 2\theta_{\mathrm{pha}},
$$

so the two real combinations of the divergence are a sine and a cosine of twice the phase, weighted by the scale squared. The free case is $\theta_{\mathrm{pha}}\in\{0,\pi\}$ and $ϙ=0$, where both vanish; either condition alone is enough, which is why the free identification looked robust and was not.

What the constraint still says, and what it no longer says. The covariant condition $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}_{\mathrm{gco}}\tilde A)=0$ survives, and it is the parent's statement that the constraint is blind to the frame: it is a relation among the scale and phase brackets, the connection's temporal slot and the modulus. What dies is the reading: the free article could say that the constraint removes one parameter and leaves three helicities, and that the removed parameter is the density's own flow; the coupled constraint removes a combination of the scale, the phase and the potential, and the count it leaves is the count of a complex four-vector's polar data.

The honest summary of the section. The free fluid was incompressible in the precise sense that the divergence of its velocity field vanished identically; the charged fluid is compressible, and its compressibility is its density. That is not a defect and it is not an artefact of the chart: it is the statement that a complex field's phase can do work the real field's sign could not.

## The Stress, and the Equation of State That Survives as a Formula

The free article's stress decomposes into a stiff perfect-fluid part and a field-strength part, and the coupling does not change the decomposition. The free stress is

$$
T_{\imath\jmath}=-\sum_\alpha\varepsilon_\alpha F_{\imath\alpha}F_{\jmath\alpha}+\tfrac14g_{\imath\jmath}\sum_{\alpha,\beta}F_{\alpha\beta}F_{\alpha\beta}
+m^{2}\bigl(A_{\imath} A_{\jmath}-\tfrac12 g_{\imath\jmath}A^{2}\bigr),
$$

and the free article's two results are that the mass term is a perfect fluid with

$$
\epsilon_{\mathrm{mass}}=p_{\mathrm{mass}}=\tfrac12 m^{2}\varrho^{2},
\qquad c_s=c,
$$

and that the field-strength part has no scalar part, is transverse-anisotropic and is invisible to the word. The coupled stress has the same shape with $A$ complex and $F$ the covariant field strength, and the qualitative behaviour of both parts is unchanged: the mass term is the stiff part and the field-strength part is the part the word cannot see.

The plane wave is where the free article measured the split, and its numbers are the ones that carry over. On a mode with the wave number along one axis and a transverse potential, its stress came out $T_{00}=0.0777$, $T_{11}=0.1014$, $T_{33}=-0.1153$, so $T_{11}/T_{00}=1.30$ where the mass term alone would give $1$. The anisotropy is the field-strength part's, and the coupling's extra bilinear term in $F$ only adds to it, since that term is built from the same $F$ and enters the stress quadratically.

**The equation of state survives as a formula and dies as a constitutive law.** The formula $\epsilon=m^{2}\varrho^{2}/2=p$ holds on the sector where the field strength vanishes, where the mass term is the whole stress; off that sector the ratio is not $1$ and is not a function of any single density, which is the free article's point and the criterion by which it denies the block an equation of state. What the coupling changes is not the formula but its reference: the free article's $\varrho$ was $\sqrt{-A^{2}}$, a property of the field; the coupled article's $\varrho$ is the chart's scale, and the mass term's own invariant is $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$, which equals $\varrho^{2}$ only where the rotor is trivial. So the equation of state names its variables in a coordinate and not in an invariant, and even on the stiff sector it is a formula and not a law.

The three fluids' rows in the block's table become a comparison of what each one's stress can say. The scalar fluid's stress has the quantum potential and no equation of state. The spin-half fluid's stress has the antisymmetric part and no equation of state. The vector fluid's stress is stiff on the sector where the field strength vanishes, and the free article says so. The charged version of the vector fluid keeps that sector, keeps the stiffness on it, and loses the identification of the sector's density — which is the smallest possible change, and the article reports it as such.

What the coupling does add is the self-interaction term in the field strength. The covariant field strength carries $\frac{2\pi iϙ}{h}\mathrm{Vect}(\tilde A_\Phi^{\natural}\tilde A)$, so the field-strength part of the stress is no longer purely the gradient of the potential's own tensor: it contains a term quadratic in the potential and independent of its derivatives. That term is present even where the derivatives vanish, and it is the chart's version of the statement that a charged vector field's stress sees its own charge density. No number is quoted for it here because the parent does not compute it and this article does not either.

## The Massless Limit

The free article's massless limit removes the fluid, and the reason is that the Lorenz condition was the mass's gift. With $A_{\imath}=ru_{\imath}$ the free condition is continuity, and continuity came from taking the divergence of $\sum_{\jmath}\partial_{\jmath} F_{\jmath\imath}=m^{2}A_{\imath}$: at $m=0$ there is nothing on the right and the Lorenz condition is a choice of representative rather than a constraint. So the free fluid's incompressibility evaporates at $m=0$ and the fluid reading goes with it.

The coupled case has the same limit and a different residue. For $m>0$ the scalar part of the equation forces the covariant Lorenz condition and the ordinary divergence is the amplitude of §*The Lorenz Condition Is No Longer the Continuity Equation*. At $m=0$ the equation is $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=0$, whose divergence gives no constraint on the potential; the covariant Lorenz condition becomes one choice of representative among many. The compressibility statement therefore degrades in the same way as the free one: it is a statement about a representative, and a representative is not a fluid property.

The residue that survives is the charge current. The Noether current of the phase symmetry is conserved for every $m$, including zero, and it does not vanish on the complex field. So the massless charged vector fluid keeps a conserved current, a density and a flow, and loses its constraint: it is a fluid in the sense of having a current and a stress, and not in the sense of having an incompressibility.

The article states the algebraic limit and claims nothing about the photon. At $m=0$ the field is a connection, the phase is a parameter and the "density" $\varrho$ is a representative-dependent normalisation; the fluid reading of a connection is a different subject, and the block does not have it. **The honest statement is that the limit is continuous in the equations and discontinuous in the reading**, and the discontinuity is located at the constraint.

Why the limit is worth a section at all. Because the free article's most quoted sentence is that the photon has no fluid, and the coupled case shows where that sentence comes from: not from the vector character, and not from the spin, but from the fact that the constraint which makes the current conserved is the same equation that makes the flow incompressible. Decouple the two — which is what a charge does — and the massless limit keeps half the fluid.

## The Properties, Listed

Twelve statements, each one line, and each with its reason. This is what the charged spin-one fluid is.

1. The word has eight parameters. A scale, a continuous phase, a boost and a rotor; the free word's four parameters are the real slice $\theta_{\mathrm{pha}}\in\{0,\pi\}$ with the rotor trivial.
2. The phase is physical and the rotor is new. The free case's discrete sign is the phase's collapse to two points, and the rotor is a factor the free decomposition had no room for.
3. Three currents, and only one is conserved. The response $m^{2}\tilde A$, the direction $\tilde A/\varrho$, and the charge bilinear; the third is conserved and vanishes on the real slice.
4. The density is not the field's norm. $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ is complex, and the mass term's invariant $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ is $\varrho^{2}$ only where the rotor is trivial.
5. The scale is the amplitude and not the density. The velocity and the vorticity are independent of $\varrho$ and the stress is quadratic in it, and $\varrho$ is fixed by a normalisation convention only.
6. The domain is $\varrho=0$ and nothing else. The free fluid's lightlike wall is gone, and the failure of the chart is a codimension-two set rather than a hypersurface.
7. The covariant Lorenz condition is forced and blind to the frame. The scalar part of the equation is the condition, and it is a relation among the scale and phase brackets, the connection's temporal slot and the modulus.
8. The ordinary divergence is the amplitude. $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$, with real part $\frac{2\pi ϙ}{h}\varrho^{2}\sin2\theta_{\mathrm{pha}}$ and imaginary part $-\frac{2\pi ϙ}{h}\varrho^{2}\cos2\theta_{\mathrm{pha}}$.
9. The charged vector fluid is compressible. The free article's incompressibility is the $ϙ=0$ case, and it was the mass's gift through the Lorenz condition.
10. The stiff equation of state survives as a formula. $\epsilon=p=\frac12m^{2}\varrho^{2}$ on the sector where the field strength vanishes, and it dies as a constitutive law because $\varrho$ is a coordinate and not an invariant.
11. The field's own stress is in the fluid's stress. The field strength is dynamical and its part of the stress is present, which is the opposite of the two companion articles, where the connection's stress is external.
12. The massless limit keeps the current and loses the constraint, because at $m=0$ the covariant Lorenz condition is a choice of representative and the compressibility becomes unobservable.

## The Three Charged Fluids

The three relativistic charged articles can be put side by side, and the table is the shortest statement of what the charge does to each. The table is the same in all three; what changes from one to the next is which column is the article's own. The block has a fourth charged fluid at the rung below, [The Charged Schrödinger Fluid](../../../articles_physics/charged-schrodinger-fluid-equations-from-the-polar-action.html), and it differs from the charged scalar column in two rows only: its velocity is a three-vector and not a four-vector, so the unit row does not apply to it, and its vorticity is a three-vector curl, so its rank is $2$ wherever the field is present and never $4$.

| | charged scalar | charged spin | charged vector |
| --- | --- | --- | --- |
| the carrier | a complex function: two parameters | a word of four factors: eight parameters | the same word: eight parameters |
| the density | $\rho_{\mathrm{num}}=\lvert\Xi\rvert^{2}$ | $\rho_{\mathrm{num}}$, read from the word | the scale, which is not a norm |
| the velocity | $\tilde P_{\mathrm{mech}}/m$ | the frame, $ic\tilde U_{\Psi,\mathrm b}^{-2}$ | the field's direction, $\tilde A/\varrho$ |
| is it an invertible element? | only where the quantum potential vanishes | always, $\langle\tilde V_\Phi\rangle_\natural=-c^{2}$ | its boost is; the element is not a four-vector |
| the vorticity | the field strength, $ϙF/m$ | the frame's gradient, and not $ϙF/m$ | not established; the free case's is $F$ minus a radial term |
| the vorticity's rank | $0$, $2$ or $4$ | $2$ for the proper part | the free case's is $2$ |
| the loop invariant | $h n/m+ϙ\digamma_{\mathrm{flx}}/m$ | a Lorentz transformation times a phase | for $ϙ=0$ an integer; for $ϙ\ne0$, not known |
| the force | the Lorentz force, plus a quantum potential | the Lorentz force, and no torque | the covariant divergence, self-acting |
| the stress | the quantum potential is in it; no EOS | the antisymmetric part is in it; no EOS | its own field strength is in it; stiff on $F=0$ |
| the degenerate set | $\varrho=0$, codimension two | $\varrho=0$, codimension two | $\varrho=0$; the free case's lightlike wall is gone |
| what the charge does | turns the vorticity into the field strength | pushes and does not torque | doubles the carrier and opens the constraint |

This article's column is the third, and it is the column in which the charge does most. The carrier doubles, the density decouples from the norm, the current splits in three, and the constraint stops being a continuity equation. The reason is that this is the only one of the three whose fluid was identical with its field: the scalar fluid's velocity was a momentum and the spin-half fluid's a frame, so both were already separate from the unknown they were read from; the vector fluid's velocity was the field itself, and a field with a connection is not itself.

The row that separates this column from the other two is the compressibility. The scalar fluid is compressible by the quantum potential, the spin-half fluid is compressible by its frame's expansion, and the vector fluid is compressible by its amplitude. Three compressibilities and three different objects, and only the third is fixed by an equation rather than by an identity: the scalar's is a derived quantity, the spin's is free data, and the vector's is the modulus.

The row that makes this column the richest is the stress. The companion articles can say that the connection's stress is external and sits on the other side of the equation; here the field's stress is the fluid's own, and the self-interaction term in the field strength is the reason. A fluid whose stress includes its own field is a medium in the strongest sense the block has, and it is the vector case's privilege.

## What the Charge Does to the Correspondence

The correspondence still has three steps, and here the charge changes the second and the third. The word is exact; the reverse map is defined on a class; membership of that class is the extra structure. The Proca case's special feature is that the forward arrow is no longer one-way in the field: the field is the connection and the word is the field, so the arrow's two roles are the same object read twice.

**The forward arrow is exact and it is now a bijection on a bigger set.** Every nowhere-zero complex four-vector has a word, so the $N$-regular set of the free case is replaced by the punctured space, and the bijection is on the punctured space modulo nothing. That is the strongest forward statement in the block, and it is bought by the doubling of the carrier.

The reverse arrow takes the word's eight parameters and one equation. Given the word, the field is $\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ and it solves the coupled equation iff the two polar equations of the parent hold; the constraint is one of them. The extra structure that makes the fluid a medium is now the connection's self-action — the field is both the medium's state and the force on it.

| | the word's data | what the reverse map needs beyond it | the medium it makes |
| --- | --- | --- | --- |
| charged scalar | $\varrho$, $\theta_{\mathrm{pha}}$ | the energy equation, which is the Hamiltonian | a charged Madelung fluid |
| charged spin | eight parameters | the connection, and a closure of the frame's transport | a charged Cosserat medium |
| charged vector | the same eight | the connection, which is the field itself | a self-acting compressible medium |

The free correspondence's third column named what exceeds a dust; the charged correspondence's third column names what exceeds it now. For the vector fluid the added datum is a field that is the medium, and the table's third row is this article's.

What the correspondence supports and what it does not. It supports the claim that the covariant Proca equation is the equation of motion of a charged compressible medium whose stress includes its own field, and it supports the twelve properties of §*The Properties, Listed* item by item. It does not support an equation of state (the free article denies one and the coupling does not supply it), and it does not support a fluid reading of the massless limit.

## What Is Established and What Is Interpretation

Established. The word's eight parameters and the real slice. The two invariants: $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ exactly, checked to machine precision, and the parent's numbers for $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$. The three-current split, with the charge current vanishing on the real slice. The identity $\sum_{\imath} A_{\imath}^{2}=\tilde A\tilde A^{\natural}$, checked symbolically in all sixteen products and against random draws of the eight parameters. The divergence statement $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}\tilde A\tilde A^{\natural}$ on the constraint surface, with its two real parts. The failure of the free incompressibility, which is that statement with $ϙ\ne0$. The survival of the stiff formula on the $F=0$ sector and its failure as a law. The massless limit's structure.

Interpretation. That $\varrho$ is an amplitude rather than a density is a reading of the homogeneity of the fluid formulas, and it is a reading and not a theorem. That the three currents "separate one object into three" is a way of describing the real slice's collapse, and the collapse itself is the fact. That the self-interaction term is what makes the vector fluid the block's richest medium is an assessment and not a result.

Not claimed. It is not claimed that the charged spin-one fluid has an equation of state, that its density is any of the three candidates, that the massless limit has a fluid reading, or that the charge current's chart expression is simpler than the element form's — the parent says it is not, and this article takes that as given.

## Summary

The coupled Proca equation is $\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^{2}\tilde A$ with $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$ and $\tilde F$ built from covariant gradients, and the word is $\tilde A=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$.

The carrier doubles: eight parameters for eight real components, the free word is the real slice, and the rotor is a factor the free word lacked. The domain shrinks to $\varrho=0$: the free fluid's lightlike wall is gone, and the chart fails only where the field vanishes.

The density is not the field's norm. $\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ is complex and the mass term's invariant is $\varrho^{2}$ only where the rotor is trivial; the scale is an amplitude.

There are three currents and only one is conserved: the response $m^{2}\tilde A$, the direction $\tilde A/\varrho$, and the charge bilinear, which vanishes on the real slice.

The covariant Lorenz condition is forced by the scalar part and is blind to the frame; the ordinary divergence is the amplitude, $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)=-\frac{2\pi iϙ}{h}\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. The free article's incompressibility was the mass's gift and is the $ϙ=0$ case.

The stiff equation of state survives as a formula on the sector where the field strength vanishes and dies as a constitutive law, because its variable is a coordinate. The field's own stress is in the fluid's stress, and the massless limit keeps the current and loses the constraint.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\tilde A=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | The word |
| $\varrho>0$ | The scale; the amplitude, not the density |
| $\theta_{\mathrm{pha}}$ | The phase; the free case's discrete sign is its real slice |
| $\tilde U_{\Psi,\mathrm b},\ \tilde u_{\mathrm r}$ | The boost and the rotor |
| $\langle\tilde A\rangle_\natural=\tilde A\tilde A^{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ | The natural norm |
| $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})$ | The mass term's invariant; $\varrho^{2}$ only where the rotor is trivial |
| $\tilde F$ | The covariant field strength, with a term bilinear in the potential |
| $\tilde A_\Phi=i a'_t e_t+\vec A$ | The connection; the field itself |
| $m^{2}\tilde A$ | The response; the free article's current |
| $\tilde A/\varrho$ | The direction; the free article's velocity |
| $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A)$ | The ordinary divergence; the amplitude on the constraint surface |
| $ϙ$ | The coupling |
| $\nu_m=\frac{mc}{h}$ | The mass wave number |

## Further Reading

- [The Spin-One Fluid](../Relativistic%20Quantum%20Theory/the-spin-one-fluid.html), the free companion, whose twelve properties these twelve answer.
- [The Coupled Proca Equation in Biquaternionic Polar Variables](the-coupled-proca-equation-in-biquaternionic-polar-variables.html), for the word, the covariant logarithmic derivative, the constraint and the mass term's frame dependence.
- [The Proca Equation in Biquaternionic Polar Variables](../Relativistic%20Quantum%20Theory/the-proca-equation-in-biquaternionic-polar-variables.html), for the free decomposition and the two branches.
- [The Charged Spin-Zero Fluid](../Standard Model Approximations/the-coupled-klein-gordon-equation-in-the-non-quantum-limit.html) and [The Charged Spin-Half Fluid](../../../articles_physics/the-classical-spin-half-fluid-continuity-the-lorentz-force-and-the-bmt-spin-transport.html), the two companions.
- [The Equation of State and the Barotropic Condition](../../../articles_physics/the-equation-of-state-and-the-barotropic-condition.html), for the criterion by which the block denies an equation of state.
- [The Clebsch Potentials and the Rank of the Vorticity](../../../articles_physics/the-clebsch-potentials-and-the-rank-of-the-vorticity.html), for the rank hierarchy.
- [The Covariant Derivative and Connection in Biquaternionic Form](../../../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the central connection and the curvature.
- [The Third Polarization and the Self-Dual Split of the Massive Field Strength](../Relativistic%20Quantum%20Theory/the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html), for the free counting of the constraint's one parameter.
- Walter Greiner and Joachim Reinhardt, *Field Quantization* (Springer, 1996), for the complex Proca field's stress and conserved current.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge University Press, 2003), for the four-vector and rotor reading of the algebra.
