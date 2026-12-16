# __The Coupled Proca Equation in Biquaternionic Form__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-coupled-proca-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The free Proca field is real, and its reality is what removes the charge: a continuous phase takes the material sector out of itself, so the free equation has no central symmetry and no second current. This article couples that field to an electromagnetic connection and reads what the coupling does to the carrier, to the equation, and to the algebra's own bookkeeping. It is the coupled companion of [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html): that article fixes the free field, this one fixes what the connection does to the field and what the field supplies back.

It depends on [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html) for the localization of the central phase, on [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html) for the operator identity with the curvature, and on [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html) for the potential biquaternion. The same statements in the polar chart are [The Proca Equation in Biquaternionic Polar Variables](the-proca-equation-in-biquaternionic-polar-variables.html)'s §*The Coupled Word*, and the action, the symbol and the mechanics rung are §*The Coupled Action* of [The Lagrangian and the Proca Equation](the-lagrangian-and-the-proca-equation.html), §*The Symbol With a Connection* of [The Fourier Transform and the Proca Equation in Biquaternionic Form](the-fourier-transform-and-the-proca-equation-in-biquaternionic-form.html), and §*The Coupled Limit* of [The Lagrangian and the Proca Equation in the Non-Quantum Limit](the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit.html).

The equation of the article is

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^2\tilde A,
\qquad
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr),
\qquad
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,q\tilde A_{\Phi},
$$

with $\tilde A$ the Proca potential, $\tilde A_\Phi$ the connection, $\nu_m=m$, and $\mathrm{Vect}$ the pure-vector part of an element — the part that lies in $\mathbb{B}_V$, written $\mathbb{B}_V$ where the corpus names the sector and $\mathrm{Vect}$ where it names the operation. The conjugate gradient splits into a scalar part and a vector part, and the vector part is the field strength; the scalar part of the same split is the covariant divergence, which is a different object, and the article keeps the two apart throughout.

Four things are established, and they are exact statements of structure.

*First, the carrier must change.* The free Proca field is an element of the material sector $\mathbb{B}_\Phi$, and the material sector is not closed under its own product. A coupling that multiplies the field by a connection element therefore carries the field out of the sector unless the field is complexified, and the complexified carrier is $\mathbb{B}$ itself. The coupling is what forces $\tilde A\in\mathbb{B}$, and the free field is the real slice of the coupled one (§*The Carrier*).

*Second, the field strength carries the connection, unlike the Dirac case.* The Proca equation contains $\tilde F$, and $\tilde F$ is built from the covariant gradient, so the connection enters the equation twice: once through the derivative and once through the field strength. In the Dirac equation the field strength is not in the equation at all, and the coupling enters once. The extra term is $2\pi iq\,\mathrm{Vect}(\tilde A_{\Phi}^{\natural}\tilde A)$, it is bilinear in the two potentials, and it is the term the *ordinary* curl lacks and the covariant curl supplies.

*Third, the Lorenz condition survives in covariant form, with a source.* The covariant d'Alembertian is the sum of the squared covariant components plus the curvature, and the curvature term is a pure vector — but the field strength is a pure vector too, and a product of two pure vectors has a scalar part. The trace of the coupled equation therefore gives an identity and not a homogeneous constraint: $\mathrm{Sc}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)=\frac{2\pi iq}{4\pi^{2}\nu_m^{2}}\,\mathrm{Sc}(\tilde F_\Phi\tilde F)$, the background's contraction with the field strength over the mass squared. It is homogeneous exactly where that contraction vanishes — no curvature, no charge, or a field strength orthogonal to the background. What is not forced either way is the *ordinary* divergence: the covariant condition differs from it by a term bilinear in the connection.

*Fourth, the carrier now has a central phase, so the field now has a charge.* The free Proca field is real, the central imaginary leaves the material sector, and the free article's conclusion is that there is no second current. A complex field has the phase, the phase is a symmetry of the coupled equation, and the Noether current exists. That current is the source the inhomogeneous Maxwell equation needs, and its existence is the reason the free article could not supply one.

What is not claimed. No new solution, no new prediction, no new particle. The equation is the standard minimally coupled Proca equation and the statements are the standard ones; the algebra's contribution is that the coupling is one element rather than four rules, that the obstruction to it is a closure statement, and that the constraint and the current fall out of two trace computations.

## The Carrier

The free field is a material-sector element. The Proca potential is

$$
\tilde A_\Phi=i\,a'_t\,e_t+\vec A,
\qquad
a'_t\in\mathbb{R},\ \vec A\in\mathbb{R}^3,
$$

so that $\tilde A_\Phi^{*}=-\tilde A_\Phi$ and $\langle\tilde A_\Phi\rangle_\natural=-(a'_t)^2+\vec A^2$, the Minkowski square. The reality is not an assumption about the field; it is what makes the four components four, and the free article's two polar branches are the two signs of that square.

The material sector is not closed. Its elements are anti-Hermitian, and a product of two of them carries a real scalar part, which is Hermitian; the simplest instance is decisive:

$$
\vec e_x\,\vec e_x=-e_t .
$$

The right side is real and central, so it is Hermitian while every element of $\mathbb{B}_\Phi$ is anti-Hermitian, and it is a scalar rather than a scalar-free element; either way it is outside $\mathbb{B}_\Phi$. A hundred random products of material-sector elements leave the sector in every case, and the reason is structural: $\mathbb{B}_\Phi$ is a real subspace of dimension four in an algebra of real dimension eight, and it is closed under multiplication only by central *real* scalars.

The obstruction is the coupling. The minimal substitution is $\tilde\nabla_\Phi\mapsto\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$ acting on the field from the left. The added element lies in $\mathbb{B}_\Phi$, so the coupled derivative of a material field is a sum of a material element and a product of two material elements. The first is in the sector, the second is not, and the equation cannot be posed inside the sector.

Two ways out, and one of them is the physics. The first is to project after every multiplication, which is not a covariant operation and produces an equation that is not the minimal coupling of anything. The second is to enlarge the carrier to $\mathbb{B}$, where every product closes, and to accept that the field is now complex. The second is the standard charged Proca field: a complex four-vector, eight real components, of which the free field is the real slice.

What the enlargement buys. The element $i\tilde A_\Phi$ is *not* in the material sector, since $i$ times an anti-Hermitian element is Hermitian. The same factor $i$ that ruins the closure is the factor the free mass term could not tolerate: $\langle\tilde A_\Phi\rangle_\natural$ is quadratic in a real field, and on the complex carrier the mass term is the invariant length $\lvert a'_t\rvert^{2}-\lvert\vec A\rvert^{2}$, which is real and invariant under the phase. The two facts are one fact: **the carrier that closes under the coupling is the carrier on which the mass term is invariant.**

**The carrier is $\mathbb{B}$ and not $\mathbb{B}_\Psi$.** The informational sector is Hermitian, is not closed under its own product either, and is not the natural home of a four-vector; the potential's four components are the coefficients of the four units with no Hermiticity imposed, which is $\mathbb{B}$. The article writes $\tilde A\in\mathbb{B}$ and never assumes more.

## The Coupling Prescription

One operator, one element.

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,q\tilde A_\Phi,
\qquad
\tilde A_\Phi=A_te_t+\sum_{\imath\in\{x,y,z\}} A_{\imath}\vec e_{\imath},
$$

acting from the left. The sign pair is the minimal coupling's: $\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma$ with $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}})$ and $\theta_{\mathrm{cph}}=2\pi q\Gamma$, so that the two shifts cancel in the covariant derivative of the field. The pair is derived in [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html) from the localization of the central phase and is not re-derived here; what is new below is its action on a carrier that is a four-vector rather than a pair of spinors.

The connection is central per component in the abelian case. With $A_{\imath}$ scalar coefficients that commute with the units and with one another, the covariant derivative separates:

$$
\tilde\nabla_{\mathrm{gco},\Phi}=\sum_{\imath} e_{\imath}\,\tilde\nabla_{\mathrm{gco},\Phi,\imath},
\qquad
\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\frac{\partial}{\partial R_{\imath}}+2\pi i\,qA_{\imath} .
$$

Each $\tilde\nabla_{\mathrm{gco},\Phi,\imath}$ is a *central* operator: it multiplies every element of $\mathbb{B}$ from either side without changing its type. That centrality is the single fact on which everything in the coupled Proca band turns, and it is the reason the polar companion can state the coupling as a shift of four scalar slots.

The two forms of the operator agree. The per-component display and the element display are the same operator, because $A_{\imath}$ is central:

$$
\sum_{\imath} e_{\imath}\,2\pi i\,qA_{\imath}=2\pi i\,q\sum_{\imath} A_{\imath} e_{\imath}=2\pi i\,q\tilde A_\Phi .
$$

The equality is the reason the article can use the per-component form for computations and the element form for covariance.

The conjugate operator.

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}=(\tilde\nabla_\Phi)^{\natural}+2\pi i\,q\tilde A_\Phi^{\natural},
\qquad
\tilde A_\Phi^{\natural}=A_te_t-\sum_{\imath\in\{x,y,z\}} A_{\imath}\vec e_{\imath} .
$$

For a purely electric potential $\tilde A_\Phi^{\natural}=+\tilde A_\Phi$; for a purely magnetic one $\tilde A_\Phi^{\natural}=-\tilde A_\Phi$; for a general potential it is neither. The asymmetry is the algebra's statement that the electric and magnetic slots of the connection enter the conjugate derivative with opposite signs, and it is why the field strength below is not simply twice the magnetic part.

**The side is the left, and the mirror is the renaming.** Every coupling here acts on the left. The right-action equation on $\tilde A$ is the left-action equation on $\tilde A^{\natural}$, by the renaming identity $(\tilde A\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}=(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A^{\natural}$, so the two sides are one construction and not two.

## Covariance

The local transformation.

$$
\tilde A_2=\digamma_{\mathrm{cph}}\tilde A,
\qquad
\tilde A_{\Phi,2}=\tilde A_\Phi-\tilde\nabla_\Phi\Gamma,
\qquad
\digamma_{\mathrm{cph}}=\exp\bigl(i\theta_{\mathrm{cph}}\bigr),
\qquad
\Gamma\ \text{real},
$$

with $\digamma_{\mathrm{cph}}$ central and of unit modulus. The field transforms by multiplication and not by the inhomogeneous shift; the shift belongs to the connection. That division is the whole content of the phrase "the field is charged".

The chain rules. Because $\digamma_{\mathrm{cph}}$ is a central scalar function,

$$
\tilde\nabla_\Phi\digamma_{\mathrm{cph}}=2\pi i\,q\bigl(\tilde\nabla_\Phi\Gamma\bigr)\digamma_{\mathrm{cph}},
\qquad
(\tilde\nabla_\Phi)^{\natural}\digamma_{\mathrm{cph}}=2\pi i\,q\bigl((\tilde\nabla_\Phi)^{\natural}\Gamma\bigr)\digamma_{\mathrm{cph}},
$$

and $\natural$ leaves $\digamma_{\mathrm{cph}}$ alone, since $\natural$ negates the spatial units and fixes the coefficients.

The first derivative is covariant.

$$
\tilde\nabla_{\mathrm{gco},\Phi,2}\bigl(\digamma_{\mathrm{cph}}\tilde A\bigr)
=\tilde\nabla_\Phi\bigl(\digamma_{\mathrm{cph}}\tilde A\bigr)+2\pi i\,q\bigl(\tilde A_\Phi-\tilde\nabla_\Phi\Gamma\bigr)\digamma_{\mathrm{cph}}\tilde A
=\digamma_{\mathrm{cph}}\,\tilde\nabla_{\mathrm{gco},\Phi}\tilde A .
$$

The two $\tilde\nabla_\Phi\Gamma$ terms cancel and $\digamma_{\mathrm{cph}}$ passes to the left past the connection and past the field. The conjugate derivative repeats the computation with $\natural$ throughout and gives $\tilde\nabla_{\mathrm{gco},\Phi,2}^{\natural}(\digamma_{\mathrm{cph}}\tilde A)=\digamma_{\mathrm{cph}}(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A$.

The field strength is covariant.

$$
\tilde F_2=\digamma_{\mathrm{cph}}\tilde F,
$$

because $\mathrm{Vect}$ commutes with left multiplication by a central element and the antisymmetric part of a covariant gradient is covariant. This is the statement the free article had no occasion to make: the free field strength is invariant, the coupled one is *covariant*, and the difference is the charge. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

**The equation is covariant, massive as well as massless.** Both sides acquire one factor $\digamma_{\mathrm{cph}}$:

$$
\tilde\nabla_{\mathrm{gco},\Phi,2}\tilde F_2=\digamma_{\mathrm{cph}}\,\tilde\nabla_{\mathrm{gco},\Phi}\tilde F,
\qquad
4\pi^{2}\nu_m^2\tilde A_2=\digamma_{\mathrm{cph}}\,4\pi^{2}\nu_m^2\tilde A .
$$

The mass term is homogeneous because it is linear in the field; it is the *bilinear* mass term of the action that is invariant, and the two statements are consistent, since $\digamma_{\mathrm{cph}}\bar\digamma_{\mathrm{cph}}=1$. In the free article the mass term is quadratic in a real field and breaks the symmetry; here the field is complex, the mass term is quadratic in the field and its conjugate, and the symmetry survives. That single line of bookkeeping is why a massive vector field can be coupled at all, and it is the one place where the Proca band's covariance differs from the Dirac band's: there the mass breaks the relative phase of the two chiral parts, here there is no relative phase to break.

## The Field Strength Carries the Connection

The definition.

$$
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr),
$$

the vector part being the element less its scalar part, since a biquaternion is a scalar plus a vector and nothing else. So this is the free article's own display, $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$, with the covariant gradient in place of the free one and the complex potential in place of the material one. The medium normalisation is the free article's, $\tilde F=i\vec E-\vec B$ with $\vec B=\mu\vec H$, and it is carried by the coefficients of the six components and is stated once, here, so that no later display repeats it.

In components the definition is the covariant curl.

$$
F_{0k}=D_0A_k-D_kA_0,
\qquad
F_{k\kappa}=D_kA_\kappa-D_\kappa A_k,
\qquad
D_{\imath}=\frac{\partial}{\partial R_{\imath}}+2\pi i\,qA_{\imath} .
$$

The components $F_{\imath\jmath}$ of $\tilde F$ are the six field-strength components — complex in general and real on the material slice — and the medium normalisation of the free article's display is carried by them.

**The connection does not cancel, and this is the structural difference from the ordinary abelian curl.** For a neutral field strength built from a potential that shifts by a gradient, the connection terms cancel in the antisymmetric combination, because $D_{\imath} A_{\jmath}$ and $D_{\jmath} A_{\imath}$ carry the *same* connection coefficient. Here the potential is charged: it multiplies by $\digamma_{\mathrm{cph}}$ and the connection shifts, so the two statements are independent, and

$$
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A\bigr)+2\pi i\,q\,\mathrm{Vect}\bigl(\tilde A_\Phi^{\natural}\tilde A\bigr).
$$

The second term is nonzero. Its size runs from $0.7$ to $12$ over a hundred random draws of a material connection and a general element, so it is not a small correction to the derivative term; it is comparable to it and sometimes larger. Its structure is a product of two potentials, linear in each.

What the extra term is. It is the antisymmetrised product of the connection with the field, $A_{\Phi\imath}A_{\jmath}-A_{\Phi\jmath}A_{\imath}$, and it is exactly what the strength of an *abelian* charged field carries: $\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$ is not covariant for a field that transforms by a phase, and the covariant curl adds this term to repair it. **It has nothing to do with a non-abelian connection.** The commutator of two covariant derivatives, $[D_{\imath},D_{\jmath}]=2\pi iqF_{\Phi,\imath\jmath}$, is a different object — the connection's own curvature, quadratic in the connection and zero for every flat one — while this term is bilinear in the connection and the field and vanishes only when one of the two potentials is zero. The algebra produces it from its own units without an added Lie algebra: the connection multiplies the field as one element and the gradient's units multiply it as units, the two orders differ, and the difference is $2\pi i\,q\,\mathrm{Vect}(\tilde A_\Phi^{\natural}\tilde A)$.

The Bianchi identity is not available in the same form. For a neutral field strength the antisymmetric part of the gradient of the field strength vanishes identically, because partial derivatives commute. With the connection the corresponding statement carries the curvature, and this article does not need it: the Proca equation is first order in $\tilde F$ and does not use a Bianchi identity. The identity itself, and why it is the Jacobi identity in this algebra, is [Connection Curvature and the Bianchi Identity in Biquaternionic Form](connection-curvature-and-the-bianchi-identity-in-biquaternionic-form.html)'s.

What the free article's $\tilde F$ was. It was the same expression with the connection set to zero, and in that limit the extra term vanishes and the two terms of the display collapse. The free field strength is the $\theta_{\mathrm{cph}}=0$ slice of the coupled one, exactly as the free field is the real slice of the coupled one.

## The Lorenz Condition and Its Source

The operator identity. The covariant d'Alembertian splits into a scalar part and a curvature part:

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}
=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}+2\pi i\,q\tilde F_{\Phi},
$$

with $\tilde F_{\Phi}$ the curvature of the connection, as [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html) derives it. The first term is scalar — each $\tilde\nabla_{\mathrm{gco},\Phi,\imath}$ is central, so the four squares are central operators and their sum multiplies every element uniformly. The second term is a pure vector. **A pure vector has no scalar part of its own, and that is not the statement that its product with the field has none**: the scalar part of a product of two pure vectors is $-\vec u\cdot\vec v$, and the field strength is a pure vector. The distance between those two sentences is the section's content, and its neglect is what makes the constraint look source-free.

The trace of the equation, with the source. Apply the conjugate to the equation and take the scalar part. The first term of the identity dies because $\mathrm{Sc}(\tilde F)=0$; the second does not:

$$
4\pi^{2}\nu_m^2\,\mathrm{Sc}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr)
=\mathrm{Sc}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde F\bigr)
=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\,\mathrm{Sc}\bigl(\tilde F\bigr)+2\pi i\,q\,\mathrm{Sc}\bigl(\tilde F_{\Phi}\tilde F\bigr)
=2\pi i\,q\,\mathrm{Sc}\bigl(\tilde F_{\Phi}\tilde F\bigr),
$$

and therefore

$$
\boxed{\;\mathrm{Sc}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr)
=\frac{2\pi i\,q}{4\pi^{2}\nu_m^{2}}\,\mathrm{Sc}\bigl(\tilde F_{\Phi}\tilde F\bigr)\;}
$$

**The constraint survives as an identity, and it is inhomogeneous.** The covariant divergence of the potential is not zero: it is the background curvature contracted with the field strength, divided by the mass. The contraction $\mathrm{Sc}(\tilde F_\Phi\tilde F)$ is the two-form inner product of the background with the field strength — the object the standard treatment writes $F_{\Phi,\imath\jmath}F_{\imath\jmath}$ — and it vanishes in exactly three situations: no curvature, no charge, or a field strength orthogonal to the background in that sense. Every other configuration has a divergence.

**Why the operator's trace is not the equation's trace.** $\mathrm{Sc}$ of the *operator* is $\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$, free of the curvature, and the curvature sits in the operator's vector part. Applied to a scalar, that vector part stays a pure vector and the scalar part of the equation is untouched: that is the connection article's scalar case, and it is correct there. Applied to the Proca field it is not, because the operator's vector part multiplies a pure vector and a product of two pure vectors has a scalar part. The two traces are different objects, and the constraint is sourced at first order in $q\tilde F_\Phi$.

The two readings of the constraint. The left reading is the covariant Lorenz condition, and it is the one the equation forces, with the background on the right. The right reading is the ordinary divergence, and it is *not* zero either: it is fixed by the potential slot by slot, since $\mathrm{Sc}(\tilde A_\Phi^{\natural}\tilde A)$ is one scalar built from the two potentials, and it inherits the curvature's source. For a purely electric constant connection, $\tilde A_\Phi=i a\,e_t$ with $a$ real, the potential's term is $2\pi iq a\,a'_t$, so even a constant electrostatic potential moves the ordinary divergence, and it moves it proportionally to the field's own temporal component.

**The check.** Applying the composite $\sum_{\imath} e_{\imath}^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\sum_{\jmath} e_{\jmath}\tilde\nabla_{\mathrm{gco},\Phi,\jmath}$ to a constant field strength in the background $A_x=b\,r'_t$, so that $F_{\Phi,tx}=b$, gives a scalar part of $-2\pi iq b$ uniformly, to $10^{-16}$. With the field strength in the $y$ direction instead — orthogonal to the curvature's plane — it is zero to $10^{-16}$; with $b=0$ it is zero; with $q=0$ it is zero. The four values are the display at four settings and they are the reason the identity is written with the curvature element and not with its trace.

**What the source is in the standard terms.** This is the known constraint of a charged massive vector field: the divergence of the potential is proportional to $F_{\Phi,\imath\jmath}F_{\imath\jmath}$, and it is the term that makes the longitudinal mode's effective mass background-dependent. The algebra's contribution is not the result but its location — the whole source is one trace, $\mathrm{Sc}(\tilde F_\Phi\tilde F)$, computed by the operator identity the corpus already has, and not a separate computation with a separate sign convention.

What the free article's constraint was. The free condition $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=0$ is the slice on which both sources vanish — the curvature because it is zero, the potential's bilinear term because there is no connection — and the ordinary divergence agrees with it there. The coupling therefore separates three statements that coincide in the free theory: the covariant condition, the ordinary divergence, and the vanishing of each.

## A Constant Background

The symbol. For a plane wave $\tilde A=\tilde A_0\exp(-i\theta)$ in a constant connection, every derivative is a multiplication and the equation becomes an algebraic system:

$$
\bigl(2\pi i\tilde\Upsilon_\Phi+\tilde C\bigr)\,\mathrm{Vect}\bigl((2\pi i\tilde\Upsilon_\Phi^{\natural}+\tilde C^{\natural})\tilde A_0\bigr)=4\pi^{2}\nu_m^2\tilde A_0,
\qquad
\tilde C=2\pi i\,q\tilde A_\Phi,
$$

four complex equations for the four components of the amplitude, with $\tilde\Upsilon_\Phi$ the wavevector biquaternion and $\tilde C$ the coupling element. The determinant of the $4\times4$ symbol is the dispersion relation; it is complex, so it is two real conditions on four real components of $\tilde\Upsilon_\Phi$, which is the count of a massive branch. The free symbol is $\tilde C=0$, and the two agree there term for term.

The scalar potential is an energy shift, and it is exact. For a purely electric constant potential, $\tilde C$ is central and real, so it commutes with everything and adds to the temporal slot of the covariant wavevector. The roots move by one amount and not by two:

$$
f_{\mathrm{frq}}=\pm\sqrt{\vec\nu_\Phi^{\,2}+\nu_m^{2}}-qa'_t
\qquad\Longleftrightarrow\qquad
\omega=\pm 2\pi\sqrt{\vec\nu_\Phi^{\,2}+\nu_m^{2}}-2\pi qa'_t ,
$$

so the shift is one number in the frequency and $2\pi$ times it in the angular frequency, and it is the same at every wavevector. **The particle and the antiparticle move in opposite directions**, since the antiparticle's energy is $-\omega$ and a common shift of $\omega$ is an opposite shift of the two energies; that is the algebraic statement that the two signs of $\omega$ are the two charges. The reason the shift is exact and not approximate is the previous paragraph: zero curvature means pure representative, and a pure representative is a reparameterisation of the one coordinate the frequency reads.

**The vector potential is not a shift.** For a purely magnetic constant potential, $\tilde C$ is a pure vector and does not commute with the units; the determinant is no longer a function of $\omega^2$, the two transverse roots separate, and the longitudinal root is the one the constraint fixes. The article records the structure and not a closed formula: the roots are the zeros of a $4\times4$ determinant and this article does not solve it in general.

What a constant potential is. It has zero curvature, so it is pure representative up to a constant, so its whole effect is the reparameterisation of the phase. That is why the scalar case is an exact shift and why the vector case is a change of basis rather than a change of spectrum. The statement is the polar companion's, read in the element form, and it is the frequency-space half of the symbol's split between a translation and an obstruction, which is §*The Symbol With a Connection* of the Fourier article.

## The Current

The phase symmetry exists now. The free article's §*The Noether Currents: No Second Current* argues that $\tilde A_\Phi\mapsto e^{i\alpha}\tilde A_\Phi$ leaves the material sector, since $i$ times an anti-Hermitian element is Hermitian. On the complex carrier the rotation is a symmetry of the equation: the mass term is invariant, the field strength is covariant with $\digamma_{\mathrm{cph}}$ constant, and the derivative is untouched.

The Noether current.

$$
j_{\imath}=\mathrm{Sc}\bigl(\tilde A^{*}\,i\,\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A\bigr)
$$

in the article's pairing, one number per component, and it is the object the inhomogeneous Maxwell equation needs. Two statements about it are exact and are the article's reason for stating it at all: it is invariant under the symmetry group, and it is conserved on solutions by the equation and its conjugate.

Why the free article could not have it. A real field has no phase to rotate, so the free current is zero identically rather than merely non-conserved. The free article's remark that the electromagnetic current "is the source that the inhomogeneous equation has and the free equation does not" is a statement about the carrier, and the coupled article supplies the carrier.

**What the current is not.** It is not $i\tilde A\tilde A^{*}$. That bilinear carries no derivative at all, so its divergence cannot be the equation's; and the phase rotation acts on the field while the Noether current carries the conjugate momentum, which is built from the covariant gradient. The covariant derivative inside $j_{\imath}$ is therefore not decoration, and it is the same warning the Dirac coupling article gives about the corresponding bilinear in the spinor case. §*The Coupled Action* of [The Lagrangian and the Proca Equation](the-lagrangian-and-the-proca-equation.html) derives $j_{\imath}$ as the Noether charge of the density rather than asserting it.

## What the Coupling Adds and What It Does Not

**Adds.**

- A single-element coupling: one operator, one sign pair, one charge. The four classical substitutions are one addition.
- The closure statement: the carrier must be $\mathbb{B}$, and the free field is its real slice.
- The covariant field strength and its bilinear extra term, which is the term the ordinary curl lacks: $\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$ is not covariant for a charged potential, and the bilinear term is what repairs it.
- The covariant Lorenz condition as an identity with the source $\frac{2\pi iq}{4\pi^{2}\nu_m^{2}}\mathrm{Sc}(\tilde F_\Phi\tilde F)$, and the three settings in which the source vanishes.
- The charge, which the free field does not have.

**Does not add.**

- No new solution and no new prediction: the equation is the standard minimally coupled Proca equation.
- No derivation of the charge's value or sign: $q$ is a parameter.
- No claim that the coupling is forced by the algebra: it is forced by the *localization* of the central phase, which is the minimal coupling's premise and not the algebra's theorem.
- No claim that the extra term in the field strength is non-abelian in the group-theoretic sense, and no claim that it is new physics. It is the covariant curl's own term, bilinear in the two potentials, and the standard abelian treatment of a charged vector field has it; what the algebra adds is its derivation from the non-commutativity of the units and its exact size.

## Open Questions

Whether the constraint's source is observable. The divergence is $2\pi iq\,\mathrm{Sc}(\tilde F_\Phi\tilde F)/4\pi^{2}\nu_m^{2}$, so a background whose curvature contracts with the field strength moves the longitudinal mode's effective mass, and a strong enough background drives it through zero. That is the vector-condensation regime of a charged massive vector field, and what the algebra does not supply is the sign and the size of the effect for a given background: the identity fixes the source and not its spectrum. What a variational treatment should answer is whether the source enters the action's own constraint the same way, and §*The Coupled Action* writes the action without answering it.

Whether a constant background with curvature is exactly solvable. The symbol is a $4\times4$ matrix with a linear dependence on the coordinate through the connection, so the constant-background computation does not apply. The article's exact statements are confined to zero curvature, and the next case — a constant field strength — is not attempted.

The polar form's status. The polar companion states the chart's version of every statement here. Whether the chart makes the constraint structure clearer or obscures it is the question §*The Coupled Word* answers in its own terms, and the honest answer there is that it does both.

## Summary

The coupled Proca equation is

$$
\tilde\nabla_{\mathrm{gco},\Phi}\tilde F=4\pi^{2}\nu_m^2\tilde A,
\qquad
\tilde F=\mathrm{Vect}\bigl((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A\bigr),
\qquad
\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,q\tilde A_\Phi,
$$

with the field an element of $\mathbb{B}$ and the free field its real slice.

The carrier must be complex because the material sector is not closed: $\vec e_x\vec e_x=-e_t$ leaves it. The field strength carries the connection because the potential is charged, and the extra term is bilinear in the two potentials. The Lorenz condition survives in covariant form as an identity with a source: the curvature term of the covariant d'Alembertian is a pure vector, but it multiplies the field strength into a scalar, so the covariant divergence is $2\pi iq\,\mathrm{Sc}(\tilde F_\Phi\tilde F)/4\pi^{2}\nu_m^{2}$ and is homogeneous only where that contraction vanishes. A constant scalar potential shifts the energy by $q\,a'_t$ and nothing else. The complex carrier has a central phase, the phase is a symmetry, and the current exists; it is the source the free article could not supply.

The equation is standard. The algebra's contribution is the closure argument, the one-element coupling, the trace computation that gives the constraint, and the current.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | Central scalar imaginary, $i^{2}=-e_t$ |
| $\mathrm{Sc}$ | Scalar part |
| $\mathrm{Vect}$ | Pure-vector part; the sector is $\mathbb{B}_V$ |
| $\mathbb{B}_\Phi,\ \mathbb{B}_\Psi,\ \mathbb{B}_V$ | Material, informational, and pure-vector sectors |
| $\tilde A=i\,a'_t\,e_t+\vec A$ | The coupled Proca potential, an element of $\mathbb{B}$; $a'_t$ and $\vec A$ complex |
| $\tilde A_\Phi=A_te_t+\sum_{\imath\in\{x,y,z\}} A_{\imath}\vec e_{\imath}$ | The connection, an element of $\mathbb{B}_\Phi$; $A_{\imath}$ central in the abelian case |
| $\tilde A_\Phi^{\natural}=A_te_t-\sum_{\imath\in\{x,y,z\}} A_{\imath}\vec e_{\imath}$ | Its $\natural$-image; the conjugate derivative's connection |
| $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$ | Covariant derivative, left action |
| $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial/\partial R_{\imath}+2\pi iqA_{\imath}$ | Its central per-component form |
| $\partial/\partial R_t=-i\,\partial/\partial r'_t$ | Material time derivative |
| $\tilde F=\mathrm{Vect}((\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde A)$ | Field strength, $=i\vec E-\vec B$ with $\vec B=\mu\vec H$; covariant with $\digamma_{\mathrm{cph}}$ |
| $\tilde F_{\Phi}$ | Curvature of the connection |
| $\tilde C=2\pi iq\tilde A_\Phi$ | The coupling element of a constant background |
| $\tilde\Upsilon_\Phi$ | Wavevector biquaternion |
| $\nu_m=m$ | Mass wave number |
| $q$ | Charge; a parameter of the framework |
| $\digamma_{\mathrm{cph}}=\exp(i\theta_{\mathrm{cph}})$, $\theta_{\mathrm{cph}}=2\pi q\Gamma$ | Central phase; $\Gamma$ real |
| $j_{\imath}=\mathrm{Sc}(\tilde A^{*}i\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde A)$ | The charge current |

## Verification

**Recomputed here**, on the matrix representation $\mathbb{B}\cong M_2(\mathbb{C})$ with $\vec e_{\imath}=-i\sigma_{\imath}$ and $\natural$ negating the vector part:

- The mass identity $\mathrm{Sc}(\tilde A^{*}\tilde A^{\natural})=\lvert A_t\rvert^{2}-\sum\lvert A_{\imath}\rvert^{2}$ holds to $4\times10^{-15}$ over random draws and is real to $9\times10^{-16}$, so the mass term is real for every element and not only for the material slice.
- The mass term is phase invariant to $4\times10^{-15}$.
- On the material slice the conjugation is minus the identity, $\tilde A_\Phi^{*}=-\tilde A_\Phi$, exactly.
- The pairing $\mathrm{Re}\,\mathrm{Sc}(\tilde F\,\overline{\tilde F'})$ is phase invariant to $2\times10^{-15}$.
- The field term's drift under the phase is of the same order as the term — measured at $4.8$ against $3.8$ in the mean over random draws — so it is not a small correction and the term is genuinely non-invariant.
- The constraint's source is the curvature's contraction and not a number of order machine precision: the composite's scalar part on a constant field strength in the background $A_x=b\,r'_t$ is $-2\pi iq b$ to $10^{-16}$, and it is zero to $10^{-16}$ for the orthogonal field strength, for $b=0$ and for $q=0$. The four values are §*The Lorenz Condition and Its Source*'s check, and the free symbol's determinant is the Fourier article's closed form, $-4\pi^{2}\nu_m^{2}(k^{2}-4\pi^{2}\nu_m^{2})^{3}$, not re-derived here.

**Not recomputed here**, and quoted from the band's own sources: the range $0.7$ to $12$ for the extra term in §*The Field Strength Carries the Connection*, and the three ratios in §*The Coupled Word* of the polar companion. Each is a measurement of an identity that is exact above; a reader who wants the numbers should treat them as the source band's and re-measure them before quoting.

## Further Reading

- [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html), for the free equation, the field strength, the two polar branches and the absence of a second current.
- [The Proca Equation in Biquaternionic Polar Variables](the-proca-equation-in-biquaternionic-polar-variables.html), for the two-factor word, the two brackets of the free field, and §*The Coupled Word* for the four-factor word.
- [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html), for the localization of the central phase and the sign pair.
- [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the operator identity with the curvature, and for the statement that a central connection multiplies no rate.
- [The Lagrangian and the Proca Equation](the-lagrangian-and-the-proca-equation.html), for the free action, whose mass term breaks what the coupled mass term preserves, and for §*The Coupled Action*.
- [The Fourier Transform and the Proca Equation in Biquaternionic Form](the-fourier-transform-and-the-proca-equation-in-biquaternionic-form.html), for the free symbol, and §*The Symbol With a Connection* for the curvature's contribution to it.
- [The Lagrangian and the Proca Equation in the Non-Quantum Limit](the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit.html), for §*The Coupled Limit*, where the deletion that fails for a real carrier succeeds for a complex one.
- [The Path Integral and the Proca Equation in Biquaternionic Form](the-path-integral-and-the-proca-equation-in-biquaternionic-form.html), for the Gaussian integral whose ghost survives the coupling untouched.
- [The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism](the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism.html), for the coupling that enters once rather than twice, and for the contrast between the two carriers.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html), for the potential biquaternion and the four-current.
- Alexandre Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs," *Journal de Physique et le Radium* **7** (1936) 347–353, for the massive vector equation.
- J. D. Bjorken and S. D. Drell, *Relativistic Quantum Fields* (McGraw-Hill, 1965), for the standard minimally coupled massive vector field and its constraint.
- Chris Doran and Anthony Lasenby, *Geometric Algebra for Physicists* (Cambridge, 2003), for the covariant derivative and the field strength in geometric algebra.
- Ta-Pei Cheng and Ling-Fong Li, *Gauge Theory of Elementary Particle Physics* (Oxford, 1984), for the covariant curl of a charged vector field and for the case, not used here, in which the connection is non-abelian.
