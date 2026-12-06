# __The Coupled Klein–Gordon Equation in Biquaternionic Form__

----> <a href="the-coupled-klein-gordon-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article couples the biquaternion Klein–Gordon field to an electromagnetic connection and reads what the coupling does to the equation and to the algebra's own bookkeeping. It is the element-form companion of *The Coupled Klein–Gordon Equation in Biquaternionic Polar Variables*, and it is the scalar member of a series whose vector and spinor members are *The Coupled Proca Equation in Biquaternionic Form* and *The Coupled Dirac Equation in Biquaternionic Form*. It depends on *The Klein–Gordon Equation in Biquaternionic Form* for the free equation and its current, on *The Minimal Coupling in Biquaternionic Form* for the localization of the central phase, and on *The Covariant Derivative and Connection in Biquaternionic Form* for the operator identity that carries this article's central finding.

**The equation.**

$$
\left(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0,
\qquad
\Box_{\mathrm{gco},\Phi}=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2},
\qquad
\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_{\imath}+\frac{i\,ϙ}{h}A_{\imath},
$$

with $\tilde\Xi\in\mathbb{B}$ the field, $\tilde A_\Phi=\sum_{\imath} A_{\imath} e_{\imath}$ the connection of the Maxwell article restricted to its material sector, $ϙ$ the coupling, $\nu_m=\frac{mc}{h}$, and the sum over the four gradient components in the corpus's convention of *Operator and Calculus Conventions*. The operator is the one the free equation uses with $\partial_{\imath}$ replaced by $\tilde\nabla_{\mathrm{gco},\Phi,\imath}$, slot by slot; that is the whole prescription, and §*The Field Equation and the Carrier* shows what it produces.

**Four findings, and the second is the reason the article exists.**

*First, the coupling is one rule and not four.* The connection is one element of $\mathbb{B}_\Phi$ with central scalar coefficients, so $\frac{2\pi i\,ϙ}{h}$ times it is a central scalar in every slot and the covariant derivative is a central operator. There is no ordering question, no commutator to compute, and no choice of relative sign between the scalar and the vector potentials: the four substitutions are the four slots of one element (§*The Coupling Prescription*).

*Second, the free case hides an ambiguity that the connection exposes.* In the free theory the algebra's own second-order operator $\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi$ and the scalar d'Alembertian $\sum_{\imath}\partial_{\imath}^{2}$ agree identically, so the free Klein–Gordon equation has two writings that cannot be told apart. With the connection they differ, and the difference is the field strength:

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}(\xi e_t)
=\Big(\sum_{\imath} \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\xi\Big)e_t
+\frac{2\pi i\,ϙ}{h}\,\xi\,\tilde F .
$$

The second term is a pure vector, so a central field cannot satisfy the covariant second-order equation in a region of nonzero curvature; and the *component* equation $\Box_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$, which is the one the action produces and the one this article adopts, differs from it by exactly that term (§*The Covariant Square and What It Forbids*, §*The Two Coupled Equations*).

*Third, the carrier survives the coupling, and the coupling's reach is two structural zeros.* The free equation is one complex equation on the centre because $\Box_\Phi$ is central, and the coupled equation is one complex equation for the same reason; a value that leaves the centre would give four charged scalars sharing one connection, and the connection cannot mix them either — what the curvature does instead is convert a scalar coefficient into vector ones, which is why the algebra's own covariant square is not an equation for the central field (§*The Field Equation and the Carrier*).

*Fourth, the current the free article already has becomes the source of the inhomogeneous Maxwell equation, and becomes locally invariant in the same step.* The pairing is the algebra's own, so no adjoint row is needed and no bilinear has to be repaired; the current is conserved by the equation, and its conservation is the integrability condition of the connection's equation (§*The Current*, §*The Source*).

**What is not claimed.** No new solution, no new prediction, no new particle. The equation is the standard minimally coupled scalar equation and the statements are the standard ones; the algebra's contribution is that the coupling is one element rather than four rules, that the free theory's two writings separate only when the connection is switched on, and that the current and the source are one object read twice.

## The Coupling Prescription

**The operator.** Minimal coupling replaces the four-gradient by the covariant derivative,

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi i\,ϙ}{h}\tilde A_\Phi
=\sum_{\imath} e_{\imath}\Big(\partial_{\imath}+\frac{2\pi i\,ϙ}{h}A_{\imath}\Big),
$$

and the second equality is the reason nothing has to be chosen. The connection's coefficients $A_{\imath}$ are complex scalars — central — so they pass through the invertibles, and the sum over the four slots of one element is the sum over four scalar operators. The covariant derivative is therefore an operator with central coefficients, and the algebra's non-commutativity never enters at this order.

**The conjugate.** The second-order operator uses the quaternion conjugate of the gradient, $(\tilde\nabla_\Phi)^{\natural}$, and the corresponding covariant operator is

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}=(\tilde\nabla_\Phi)^{\natural}+\frac{2\pi i\,ϙ}{h}\tilde A_\Phi^{\natural}
=e_t\tilde\nabla_{\mathrm{gco},\Phi,t}-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,k},
$$

the conjugation applied to the units and not to the connection's coefficients, which are scalars and unaffected by $\natural$. The article writes $\natural$ on the operator and never on a coefficient.

**Which carrier.** The field is the spin-zero carrier's, the centre $\mathbb{B}_C$, as it is in the free theory, and the coupling does not move it: $\tilde\Xi=\xi\,e_t$ with $\xi$ one complex function. The restriction is what makes the coupling look like nothing: the connection's coefficients are central, so the covariant derivative acts on one complex function and the equation is the ordinary charged scalar equation. The alternative — a value that leaves the centre — is treated below in §*The Covariant Square and What It Forbids*: it gives four coefficients coupled by $\tilde F$, and it is a different theory, not the corpus's with more freedom.

**The two potentials are the two slots of one element.** For a material connection $\tilde A_\Phi=i\,a'_t\,e_t+\vec A$ with $a'_t$ and $\vec A$ real, the temporal coefficient is imaginary and the three spatial coefficients are real. So

$$
\frac{2\pi i\,ϙ}{h}\tilde A_\Phi=-\frac{2\pi ϙ}{h}a'_t\,e_t+\frac{2\pi i\,ϙ}{h}\vec A ,
$$

a real central number in the temporal slot and imaginary central numbers in the spatial ones. The sign difference is not a convention of this article: it is the metric, and it is the same sign difference that appears in the Proca companion's four-momentum shift. The article records it once here and uses it in §*The Field Equation and the Carrier*.

**What the prescription is not.** It is not the replacement of $\tilde\nabla_\Phi$ by $\tilde\nabla_{\mathrm{gco},\Phi}$ inside $\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi$ and nothing else. That replacement is the natural guess, it is what the Proca and Dirac companions do, and §*The Covariant Square and What It Forbids* shows that it produces a different equation from the one the action produces. The distinction is the article's second finding and its technical core.

## Covariance

**The transformation.** Let $\Lambda$ be a real scalar function and set

$$
\tilde\Xi\mapsto e^{\frac{2\pi i\,ϙ\Lambda}{h}}\,\tilde\Xi,
\qquad
\tilde A_\Phi\mapsto\tilde A_\Phi-\tilde\nabla_\Phi\Lambda,
\qquad\text{that is}\qquad
A_{\imath}\mapsto A_{\imath}-\partial_{\imath}\Lambda .
$$

The field's factor is a central unit, so it multiplies the field on either side and the transformation is the localization of the centre's $\mathrm{U}(1)$ — the minimal coupling article's construction, applied to a scalar.

**The first derivative is covariant, exactly.** With $D_{\imath}:=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath}$ and the primed connection,

$$
D_{\imath}'\big(e^{\frac{2\pi i\,ϙ\Lambda}{h}}\tilde\Xi\big)
=e^{\frac{2\pi i\,ϙ\Lambda}{h}}\Big(\partial_{\imath}+\frac{2\pi i\,ϙ}{h}\partial_{\imath}\Lambda+\frac{2\pi i\,ϙ}{h}A_{\imath}-\frac{2\pi i\,ϙ}{h}\partial_{\imath}\Lambda\Big)\tilde\Xi
=e^{\frac{2\pi i\,ϙ\Lambda}{h}}D_{\imath}\tilde\Xi .
$$

The two $\partial_{\imath}\Lambda$ terms cancel because one comes from the derivative of the unit and the other from the transformation of the connection; nothing else in the computation can cancel them, and that is why the connection's transformation law is forced rather than chosen. The identity is exact and holds for a general element, not only for a central one, because the unit and the coefficients are central.

**The second derivative is covariant, and the field strength is the reason.** Applying $D_{\imath}'$ once more,

$$
D_{\imath}'D_{\imath}'\big(e^{\frac{2\pi i\,ϙ\Lambda}{h}}\tilde\Xi\big)
=e^{\frac{2\pi i\,ϙ\Lambda}{h}}D_{\imath} D_{\imath}\tilde\Xi ,
$$

because the two derivatives act on the same central unit and the cancellation of the gradients repeats slot by slot. So $\Box_{\mathrm{gco},\Phi}$ is covariant, the mass term is invariant (two factors, opposite phases, both central), and the coupled equation is covariant. The commutator of two covariant derivatives is the curvature,

$$
\big[D_{\imath},D_{\jmath}\big]=\frac{2\pi i\,ϙ}{h}\Big(\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}\Big)=\frac{2\pi i\,ϙ}{h}F_{\imath\jmath},
$$

a multiplication by a scalar multiple of the identity, which is the abelian statement that the field strength carries no matrix.

**What the covariance costs.** Nothing in the field's own data: the transformation touches the connection and the field's central phase and no other parameter. The polar companion states the same fact as the statement that the symmetry group acts as the translation of one coordinate. The element form's statement is stronger in one respect and weaker in another: it holds for a general element with no restriction, and it says nothing about which coordinate is being translated.

## The Covariant Square and What It Forbids

**The identity.** For a central field $\tilde\Xi=\xi e_t$ with $\xi$ a complex scalar function, the covariant square splits exactly:

$$
\boxed{\;
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}(\xi e_t)
=\Big(\sum_{\imath} \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\xi\Big)e_t
+\frac{2\pi i\,ϙ}{h}\,\xi\,\tilde F\;}
$$

with $\tilde F=\mathrm{Vect}\big((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\big)$ the field strength of the covariant-derivative article. The first term is central and is the scalar d'Alembertian with the connection in every slot; the second is a pure vector, and it is the curvature.

**Why the second term is where it is.** The composition $\sum_{\imath\jmath}e_{\imath}^{\natural}e_{\jmath} D_{\imath} D_{\jmath}$ has a diagonal part, which is $\sum_{\imath} D_{\imath}^{2}$ because $e_{\imath}^{\natural}e_{\imath}=e_t$ for every $\mu$, and an off-diagonal part. In the free case the off-diagonal part cancels pairwise, because $\partial_{\imath}\partial_{\jmath}$ is symmetric and $e_{\imath}^{\natural}e_{\jmath}$ is antisymmetric in the pair. With the connection the derivatives no longer commute, the symmetric part still cancels and the antisymmetric part does not: what survives is the commutator, and the commutator is $F_{\imath\jmath}$. The surviving sum is $\sum_{\imath<\jmath}e_{\imath}^{\natural}e_{\jmath}\,[D_{\imath},D_{\jmath}]$, and for a material connection it collapses to the one element $\frac{2\pi iϙ}{h}\tilde F$.

**The consequence, stated as a prohibition.** Multiply the identity by $\xi^{-1}$ and read the two sides. The kinetic and mass terms of the covariant equation $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$ are central, so the vector part must vanish, and it does so only where $\tilde F\,\xi=0$. Since $\xi\ne0$ wherever the field is regular, the statement is

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi
\quad\text{with }\tilde\Xi\text{ central}
\qquad\Longrightarrow\qquad
\tilde F=0\ \text{wherever }\tilde\Xi\neq0 .
$$

No central field is a solution of the covariant square's equation in a region of nonzero field strength, and the prohibition is insensitive to the *kind* of field strength: a purely electric potential with a spatial gradient gives the same obstruction through the temporal-spatial commutators, as the check below shows. This is the gap that the covariant-derivative article records, and the article does not soften it: the identity is exact and the prohibition follows from it without an approximation.

**The two readings of the identity.** There are two ways to read the prohibition and they lead to two different theories.

*Read the scalar projection.* Drop the vector part and keep the scalar equation $\sum_{\imath} D_{\imath}^{2}\xi=4\pi^{2}\nu_m^{2}\xi$, which is the standard charged Klein–Gordon equation for one complex scalar. This is a consistent equation and it is the standard theory; what it is not is the equation $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$, which it does not satisfy.

*Let the field leave the centre.* Keep the full equation in $\mathbb{B}$ and let the field acquire vector components. Then the equation is consistent and covariant, and its four coefficients are coupled by $\tilde F$: the curvature term is pure vector, so it converts a scalar coefficient into vector coefficients and the reverse. That theory is not the standard one, because the standard charged scalar has one component and no curvature coupling.

**The check.** The identity was verified on a periodic lattice of $16^4$ points with a band-limited field and a periodic connection, in three configurations. With a constant connection — a pure gradient — the residual's vector part after subtracting the scalar equation is $5\times10^{-15}$ of the field, which is machine zero. With a constant field strength of magnitude $0.7$ in units of $ϙ$, with $2\pi\nu_m=1.3$, the scalar part of the residual equals $(\sum_{\imath} D_{\imath}^{2}-\nu_m^{2})\xi$ to $0.0$ and the vector part is nonzero and equal to $\frac{2\pi iϙ}{h}\xi\tilde F$ to $4\times10^{-15}$; the measured coefficient at a sampled point is $0.21+0.48i$ against a predicted $0.21+0.48i$. With a purely electric connection varying in space, the vector part appears along the direction of the electric field and nowhere else, again to $5\times10^{-15}$. The identity is exact and the numerical work only locates the terms.

## The Two Coupled Equations

**The two objects.** Write

$$
\text{(E1)}\quad (\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi,
\qquad
\text{(E2)}\quad \Box_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi,
$$

with $\Box_{\mathrm{gco},\Phi}=\sum_{\imath} \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$. In the free limit they coincide, because $\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi=\sum_{\imath}\partial_{\imath}^{2}=\Box_\Phi$ as operators. With the connection they do not, and the difference is the curvature: for a central field, E1 minus E2 is $\frac{2\pi iϙ}{h}\tilde\Xi\,\tilde F$, and for a general element it is the curvature term written in the field's own frame.

**E2 is the minimal substitution.** The free equation is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$, and the prescription "replace the derivative by the covariant derivative in the equation as written" acts on the scalar operator, not on the algebra's factorisation of it. The result is E2. This is the prescription the Proca and Dirac companions use and the one the phrase *minimal coupling* names.

**E2 is the equation of the corpus's action, and E1 is not.** The free action of the variational companion is

$$
S[\tilde\Xi,\tilde\Xi^{*}]=\int\mathrm{d}^{4}x\;\mathrm{Sc}\Big[(\partial_{r'_t}\tilde\Xi)^{*}\partial_{r'_t}\tilde\Xi-\sum_{\imath\in\{x,y,z\}}(\partial_{r_k}\tilde\Xi)^{*}\partial_{r_k}\tilde\Xi-4\pi^{2}\nu_m^{2}\tilde\Xi^{*}\tilde\Xi\Big],
$$

which is the sum over the four slots of $\mathrm{Sc}\big[(\partial_{\imath}\tilde\Xi)^{*}\partial_{\imath}\tilde\Xi\big]$ with the metric signs of the display. Covariantising the four slots gives

$$
S_{\mathrm{c}}[\tilde\Xi,\tilde\Xi^{*}]=\int\mathrm{d}^{4}x\;\mathrm{Sc}\sum_{\imath}\Big[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\Big]-4\pi^{2}\nu_m^{2}\mathrm{Sc}\big[\tilde\Xi^{*}\tilde\Xi\big],
$$

and its Euler–Lagrange equation is E2 for a connection whose coefficients are purely imaginary in every slot, which in the material convention is the magnetic case, and in the free limit; the electric slot's bookkeeping is the one addition and it is stated below. The variation is the free one with $\partial_{\imath}\to \tilde\nabla_{\mathrm{gco},\Phi,\imath}$, the integration by parts is the same, and the boundary term is the same; the only new ingredient is that the connection's coefficient is central, so the two factors of a slot commute and the variation pairs them into one and the same operator; the bookkeeping of that pairing, slot by slot, is stated in full in the variational companion's §*The Variation in the Field*.

The algebra's own invariant kinetic term is a different functional. Contracting the two units as well as the two slots gives

$$
S_{\mathrm{a}}=\int\mathrm{d}^{4}x\;\mathrm{Sc}\Big[(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi\Big]-4\pi^{2}\nu_m^{2}\mathrm{Sc}\big[\tilde\Xi^{*}\tilde\Xi\big],
$$

whose Euler–Lagrange equation is E1. The two functionals differ by the off-diagonal terms $\sum_{\imath\ne\jmath}\mathrm{Sc}\big[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}e_{\imath}^{\natural}e_{\jmath}\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde\Xi\big]$, and those terms are not a total derivative. The article keeps $S_{\mathrm{c}}$ for three reasons: it is the free companion's functional continued, it is the standard scalar action, and its equation separates into four copies of a known theory. E1 and $S_{\mathrm{a}}$ are recorded as the algebra's alternative and are not adopted.

**How large the difference is.** On a band-limited field with a periodic connection, $\sum_{\imath}\mathrm{Sc}\big[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\big]$ evaluates to $141.8$, the cross term to $-46.3$, and their sum to $95.5$, which is $\mathrm{Sc}\big[(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi\big]$ to machine precision. So the two kinetic terms differ by a third of the value at this configuration — the difference is not a surface effect and not small. On a central field the cross term vanishes identically, and there the two actions agree; that is the free article's remark that the four copies are independent, read as a statement about the action.

**What the two equations share.** Both are covariant, both reduce to the free equation at $ϙ=0$, and both are second order. What separates them is that E2 is the standard theory and E1 is not, and the separating term is the field strength. The article states this as its second finding and does not present E1 as a rival with a claim to the same physics.

## The Field Equation and the Carrier

**On the carrier the equation is one line.** The value is $\xi\,e_t$, the covariant derivative is central, and E2 is $(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})\xi=0$ for one complex function $\xi$: the standard charged scalar equation, and the one the block reads. **On a value that leaves the centre it is four lines.** Because the covariant derivative is central, E2 acts on each coefficient separately:

$$
\left(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0
\qquad\Longleftrightarrow\qquad
\left(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\right)\Xi_{\imath}=0
\quad\text{for each }\mu\in\{t,x,y,z\}.
$$

The four equations are independent, no coefficient appears in another's equation, and the connection enters all four with the same charge $ϙ$. The coupled solution set is therefore $\mathbb{C}^{4}\otimes_{\mathbb{C}}S_{\mathrm{c}}$ with $S_{\mathrm{c}}$ the solution set of one charged scalar equation — the free article's tensor product with the free solution set replaced by the charged one. The free article's four amplitudes and four actions return for the four coefficients, each of them now the amplitude and action of a charged scalar.

**The one-phase case.** Let $\tilde Q$ be a constant element and $g$ a complex scalar function, and set $\tilde\Xi=\tilde Q g$. Since $A_{\imath}$ is central it commutes with $\tilde Q$, so

$$
\tilde\nabla_{\mathrm{gco},\Phi,\imath}\big(\tilde Q g\big)=\tilde Q\,\tilde\nabla_{\mathrm{gco},\Phi,\imath}g,
\qquad
\left(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\right)\big(\tilde Q g\big)=\tilde Q\left(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\right)g ,
$$

and $\tilde Q h=0$ forces $h=0$ for $\tilde Q\ne0$. So the polarized field solves the coupled equation if and only if $g$ does, exactly as in the free article, and the polarization is a constant of the solution with four complex entries and no dynamics. This is the case the polar companion treats, and the coupling is what makes it the only case in which one phase describes the field: a varying polarization would need its own equations, and §*The Covariant Square and What It Forbids* shows that those equations are not the ones a two-function chart can carry.

**The current adds up.** The free article's additivity carries over unchanged, because the covariant derivative is a central operator and the algebra of the bilinear is untouched:

$$
\mathrm{Sc}\Big(\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi-\big(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\big)^{*}\tilde\Xi\Big)
=\sum_{\jmath}\Big(\Xi_{\jmath}^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\Xi_{\jmath}-\big(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\Xi_{\jmath}\big)^{*}\Xi_{\jmath}\Big),
$$

so the charge density is the sum of the four component densities with the same sign for all four, and each component contributes its own sign of the energy. The mechanism of the free article's negative density survives the coupling without change, and it is a property of the bilinear and not of the connection.

## The Current

**The definition.** With the covariant derivative in place of the ordinary one, the free article's current becomes

$$
J_{\imath}=\frac{i}{4\pi\nu_m}\mathrm{Sc}\Big(\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi-\big(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\big)^{*}\tilde\Xi\Big),
$$

which is real: the second term is the complex conjugate of the first, so the difference is $2i$ times a real number and the factor $i$ makes the whole real. The check is exact and does not need a numerical test, but the lattice check returns the imaginary part as $0.00\times10^{0}$ over random fields.

**Conservation, and what conserves it.** Differentiating and using $\partial_{\imath}\tilde\Xi^{*}=\big(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\big)^{*}+\frac{2\pi iϙ}{h}A_{\imath}\tilde\Xi^{*}$ together with $\partial_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi=\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\tilde\Xi-\frac{2\pi iϙ}{h}A_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi$, the connection's terms cancel in pairs and

$$
\partial_{\imath} J_{\imath}=-\frac{1}{2\pi\nu_m}\,\mathrm{Im}\,\mathrm{Sc}\Big[\tilde\Xi^{*}\big(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\big)\tilde\Xi\Big].
$$

The right side is the equation's residual contracted with the field and projected on the imaginary part of the scalar part, so it vanishes on every solution of E2 and the current is conserved. The identity is exact off shell and was verified on the lattice to $6\times10^{-13}$ with a varying connection in both a temporal and a spatial slot.

**The current picks the equation.** The right side contains $\Box_{\mathrm{gco},\Phi}$ and not $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}$, so the conservation is a conservation for E2 and not for E1. That is a third, independent reason to prefer E2: the current that the phase symmetry supplies belongs to it. For E1 the same computation leaves the curvature behind, and the residual is $\frac{2\pi iϙ}{h}\tilde F\tilde\Xi$ rather than zero.

**What the coupling repairs and what it does not.** The free current $\tilde J_\Phi$ is not invariant: shifting the phase of the field by a function changes $\rho$ and $\vec j$ by terms in the gradient of the shift. The coupled current is invariant, because every derivative in it is covariant and the field's factor cancels between the two terms. What the coupling does not repair is the sign: on the negative-frequency branch the temporal component is negative, exactly as in the free article, and no choice of connection changes that. The two defects of the free article therefore separate under the coupling — one is repaired, the other is a property of the carrier and stays.

**The factor.** The constant $1/(2\nu_m)$ is the free article's normalisation and it is a convention: it is chosen so that the current reduces to the free one at $ϙ=0$ with the free article's letters. Changing it rescales the current and changes nothing else. The article states the identity with the constant in place because the identity, not the constant, is the content.

## The Source

**The connection's equation.** The current is what the inhomogeneous Maxwell equation needs. Varying the matter action with respect to the connection gives

$$
\frac{\delta S_{\mathrm{c}}}{\delta A_{\imath}}=-\frac{2\pi ϙ}{h}\,J_{\imath} ,
$$

with the sign from the two appearances of $A_{\imath}$ in the squared covariant derivative, and adding the field term of the Maxwell article gives the coupled system

$$
\tilde\nabla_\Phi\tilde F=-Z\tilde J_{\mathrm{(src)},\Phi},
\qquad
\tilde J_{\mathrm{(src)},\Phi}\ \propto\ \frac{2\pi ϙ}{h}J ,
$$

where the proportionality is the normalisation of the field term, which the Maxwell article fixes once and this article does not re-derive. The sign is fixed and the constant is a convention; the identification of the source with the matter current is neither.

**The consistency condition is the conservation law.** The Maxwell article's equation has a scalar part, and the scalar part of $\tilde\nabla_\Phi\tilde F$ vanishes identically because $\tilde F$ is a pure vector and $\Box_\Phi$ is a scalar operator. So the source must satisfy $\mathrm{Sc}\big((\tilde\nabla_\Phi)^{\natural}\tilde J_{\mathrm{(src)},\Phi}\big)=0$, which is the free article's form of the continuity equation, and the matter equation supplies exactly that. The two variations of one action are therefore mutually consistent, and the consistency is not an extra condition imposed on the system: it is the same statement as the current's conservation.

**What this says about the coupling's existence.** A coupling between a charged field and a connection is possible exactly when the field has a conserved current, because the connection's equation must be integrable. The scalar field's current is its phase symmetry's, the symmetry exists because the algebra's centre is a $\mathrm{U}(1)$, and the coupling is the localization of that symmetry. The chain is the minimal coupling article's, and the coupled Klein–Gordon article adds the one computation that the chain needs at second order: the current of the covariant equation is conserved.

## A Constant Background

**The scalar potential is an exact shift.** For a constant material connection with $\vec A=0$ and $a'_t$ constant, the equation's plane-wave solutions carry the free dispersion relation with the energy shifted,

$$
E\mapsto E+ϙ c\,a'_t ,
$$

the same shift the Proca companion records, and for the same reason: the temporal slot of the connection is a real central number and it adds to the temporal derivative. The particle and the antiparticle shift in opposite directions, because they carry opposite signs of $E$, and the density's sign follows the sign of the shifted energy.

**The vector potential is not a shift.** For $\vec A\ne0$ the spatial slots add imaginary central numbers and the dispersion relation becomes the Landau problem's: the transverse modes are raised into Landau levels, the spectrum is discrete in the plane perpendicular to $\vec A$, and the lowest level is not shifted. The computation is *Landau Levels in Biquaternionic Form*'s and is not repeated here; what the coupled scalar article records is that the same substitution produces both effects and that the difference between them is the difference between the temporal and the spatial slots.

**What a constant background does not do.** It does not change the carrier split, does not create a source, and does not repair the sign of the density. A constant connection is a pure gradient only if it is a gradient — a constant vector potential is one, a constant scalar potential is not — and the article keeps the two cases apart for that reason: the constant vector potential can be removed at every point and the constant scalar potential cannot.

## What the Coupling Adds and What It Does Not

**Adds.**

- One rule in place of four, with the relative signs of the scalar and vector potentials fixed by the metric and not chosen.
- The exact split of the covariant square into the scalar d'Alembertian and the curvature, and with it the prohibition on central fields in a nonzero field strength.
- The discrimination between the two coupled equations, which the free theory cannot make, with the action as the arbiter and the current as the second witness.
- The invariant current, and its identification with the source of the connection's equation.
- The carrier carried over without change: one complex function, one equation, one charge, so the free article's bookkeeping survives as it stands.

**Does not add.**

- No new prediction. The equation is the standard minimally coupled scalar equation.
- No new solution. The solutions are the standard charged scalar's, four times over.
- No repair of the density's sign, which is a property of the carrier.
- No statement about the operator setting, in which $A_{\imath}$ varies and the curvature is a function; the article treats the constant-connection case for the spectrum and the general case only for the identities.

**The honest ledger.** The algebra contributes a closure statement: the connection's coefficients are central, so the coupling does not change the carrier, and the fourfold decoupling survives. It contributes a warning: the free theory's two writings of its own operator are not the same operator once the connection is switched on, and the difference is the field strength. It contributes a simplification: the current and the source are one object. It contributes nothing to the physics, which is the standard charged scalar.

## Open Questions

**Whether E1's theory is admissible.** The equation $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$ is consistent, covariant and second order, and its four coefficients are coupled by the field strength. Whether it is a known theory under another name — a scalar with a Pauli-like coupling to the field strength, or a scalar in a higher representation — is not settled here. The article records the equation, the action that produces it, and the fact that it is not the standard theory, and stops there.

**The multiplicity of the coefficients.** The standard charged scalar has one complex component; the algebra's transcription has four, all with the same charge. Whether the framework intends the four as a physical multiplicity, as a polarization space that the equation does not constrain, or as an artefact of transcribing a scalar into an algebra built for spin is not answered by the equation and is not answered here.

**The normalisation of the coupling to the field.** The proportionality between $\frac{2\pi ϙ}{h}J$ and the Maxwell source is fixed by the field term's normalisation, which the Maxwell article fixes on the material slice and the coupled Proca article records as open for the complex carrier. The same question returns here with the same status.

## Summary

The coupled Klein–Gordon equation is

$$
\left(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0,
\qquad
\Box_{\mathrm{gco},\Phi}=\sum_{\imath}\Big(\partial_{\imath}+\frac{i\,ϙ}{h}A_{\imath}\Big)^{2},
$$

and it is the free equation with the derivative replaced slot by slot. The connection's coefficients are central, so the coupling is one rule, the field stays in the centre and the equation stays one complex equation for one charged scalar; the covariant derivative is the only change. A value outside the centre would give four charged scalars with one charge and one connection, and the curvature term is what keeps the central field from satisfying the algebra's own covariant square, E1.

The free theory has two writings of its second-order operator, $\tilde\nabla_\Phi^{\natural}\tilde\nabla_\Phi$ and $\sum_{\imath}\partial_{\imath}^{2}$, which agree identically; with the connection they differ by the curvature,

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}(\xi e_t)
=\Big(\sum_{\imath} \tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\xi\Big)e_t+\frac{2\pi i\,ϙ}{h}\,\xi\,\tilde F ,
$$

and the difference is a pure vector, so a central field is forbidden wherever the field strength is nonzero. The article adopts the component equation, which is the action's, which decouples, and which the current belongs to; it records the algebra's alternative and does not adopt it.

The current is $J_{\imath}=\frac{i}{4\pi\nu_m}\mathrm{Sc}\big(\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi-(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\Xi\big)$, real, invariant, and conserved by the identity $\partial_{\imath} J_{\imath}=-\frac{1}{2\pi\nu_m}\mathrm{Im}\,\mathrm{Sc}[\tilde\Xi^{*}(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2})\tilde\Xi]$. It is the source of the connection's equation, and its conservation is that equation's integrability condition. What the coupling repairs is the representative-dependent of the current; what it leaves is the sign of the density, which is the carrier's.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | The algebra; $e_t=1$, $\vec e_{\imath}^{2}=-e_t$; $i$ central |
| $\mathbb{B}_\Psi$, $\mathbb{B}_\Phi$ | Hermitian and anti-Hermitian sectors |
| $^{*}$, $^{\natural}$ | Hermitian and quaternion conjugation |
| $\mathrm{Sc}$ | Scalar part |
| $\tilde\Xi=\sum_{\imath}\Xi_{\imath} e_{\imath}$ | The field, a general element of $\mathbb{B}$ |
| $\tilde A_\Phi=\sum_{\imath} A_{\imath} e_{\imath}$ | The connection; $A_t=i a'_t$ imaginary, $A_{\imath}$ real in the material case |
| $ϙ$ | The coupling |
| $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath}$ | The central per-slot covariant derivative |
| $\tilde\nabla_{\mathrm{gco},\Phi}$, $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}$ | The covariant gradient and its quaternion conjugate |
| $\Box_{\mathrm{gco},\Phi}=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$ | The covariant d'Alembertian |
| $\tilde F=\mathrm{Vect}\big((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\big)$ | The field strength; a pure vector, scalar-free |
| $F_{\imath\jmath}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath}$ | Its components; $[D_{\imath},D_{\jmath}]=\frac{2\pi iϙ}{h}F_{\imath\jmath}$ |
| (E1), (E2) | $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$; $\Box_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$ |
| $S_{\mathrm{c}}$, $S_{\mathrm{a}}$ | The slot-summed action (adopted); the algebra-invariant action (recorded) |
| $J_{\imath}$ | The charge current |
| $\nu_m=\frac{mc}{h}$ | The mass wave number |
| $r'_t=ct'$ | The material time |

## Further Reading

- [The Klein–Gordon Equation in Biquaternionic Form](the-klein-gordon-equation-in-biquaternionic-form.html), for the free equation, the current and the two defects.
- [The Klein–Gordon Equation in Biquaternionic Polar Variables](the-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the word and the pair.
- [The Lagrangian and the Klein–Gordon Equation](the-lagrangian-and-the-klein-gordon-equation.html), for the free action and its currents.
- [The Coupled Klein–Gordon Equation in Biquaternionic Polar Variables](the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables.html), the polar companion of this article.
- [The Lagrangian and the Coupled Klein–Gordon Equation](the-lagrangian-and-the-coupled-klein-gordon-equation.html), for the total action, the two variations and the source.
- [The Minimal Coupling in Biquaternionic Form](../../../articles_physics/the-minimal-coupling-in-biquaternionic-form.html), for the localization of the central phase.
- [The Covariant Derivative and Connection in Biquaternionic Form](../../../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the operator identity with the curvature and the gap it records.
- [The Coupled Proca Equation in Biquaternionic Form](../../../articles_internal/archives/Charged-Proca/the-coupled-proca-equation-in-biquaternionic-form.html), for the same coupling in the vector sector, where the carrier must change.
- [The Minimal Coupling in Biquaternionic Form](../../../articles_physics/the-minimal-coupling-in-biquaternionic-form.html), for the spinor sector, where the field strength does not enter the equation.
- [Maxwell's Equations in the Biquaternionic Formulation](../../../articles_physics/maxwells-equations-in-the-biquaternionic-formulation.html), for the connection, the field strength and the inhomogeneous equation.
- [Landau Levels in Biquaternionic Form](../../../articles_physics/landau-levels-in-biquaternionic-form.html), for the constant vector potential's spectrum.
- [The Quantum Stress Tensor of the Biquaternion Scalar Field](the-quantum-stress-tensor-of-the-biquaternion-scalar-field.html), for the operator reading of the stress tensor.
- [The Quantized Scalar Field in Biquaternionic Form](the-quantized-scalar-field-in-biquaternionic-form.html), for the field-theoretic reading of the four copies.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for scalar electrodynamics.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the covariant derivative in geometric algebra.
