# __The Lagrangian and the Coupled Klein–Gordon Equation__

----> <a href="../articles_physics_simplified/the-lagrangian-and-the-coupled-klein-gordon-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This article writes the action of the coupled Klein–Gordon theory and reads what its variations deliver. It is the variational companion of *The Coupled Klein–Gordon Equation in Biquaternionic Form*, and it continues *The Lagrangian and the Klein–Gordon Equation*, whose free action, conjugation checks and pairing it inherits without change. The vector and spinor members of the series are the two coupled Proca articles and the two coupled Dirac articles.

**The action.**

$$
S\bigl[\tilde\Xi,\tilde\Xi^{*},\tilde A_\Phi\bigr]
=\int\mathrm{d}^{4}x\;\Bigl\{
\mathrm{Sc}\sum_{\imath}\Bigl[\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\Bigr]
-4\pi^{2}\nu_m^{2}\,\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde\Xi\bigr]
+\tfrac{\epsilon}{2}\,\mathrm{Re}\,\mathrm{Sc}\bigl[\tilde F\tilde F\bigr]
\Bigr\},
$$

with $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath}$, $\tilde F=c\,\mathrm{Vect}\big((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\big)$, and the sum over the four slots carrying the metric signs of the corpus's convention. The first two terms are the matter action; the third is the Maxwell article's field term. The coupling is not a separate term: it is inside the covariant derivative, and that placement is the article's first structural point.

**Four results.**

*First, one action has three variations and two equations.* Varying $\tilde\Xi^{*}$ gives the coupled Klein–Gordon equation; varying $\tilde A_\Phi$ gives the inhomogeneous Maxwell equation with the matter current as its source; the variation with respect to $\tilde\Xi$ gives the conjugate of the first. The two equations are one system because they are one action's, and the article states the identification of the source as a derivation rather than a definition.

*Second, the consistency of the two equations is the current's conservation, and it is automatic.* The Maxwell equation's scalar part must vanish, because the left side is the divergence of a pure vector; that vanishing is the continuity equation, and the matter equation supplies it. So the two variations cannot contradict each other, and the reason is the same one that makes the coupling possible at all.

*Third, the current lies entirely inside the algebra.* The free Klein–Gordon article's current is a bilinear of the field with its own Hermitian conjugate, and the coupling does not change its character: $\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi$ is one element times one element, and the current is its scalar part made real. There is no adjoint row, no $\gamma$-matrix insertion, and no bilinear that has to be repaired. This is the sharpest structural difference between the scalar case and the spinor case, where the Lagrangian article had to keep the naive bilinear and the polar article had to read it with a frame.

*Fourth, the field term is unproblematic, unlike the vector case.* The Maxwell term $\tfrac{\epsilon}{2}\mathrm{Re\,Sc}(\tilde F\tilde F)$ is invariant under the central phase because the *connection* is real: the field strength is a pure vector with real coefficients on the material sector, and the phase never reaches it. The coupled Proca article records the opposite situation, where the potential is complex and the field strength is half of a complex bivector, and where the invariant pairing's normalisation is open. Here nothing is open about the field term, and the reason is that the scalar's charge is carried by the field and not by the connection.

**What is not claimed.** No new solution, no new prediction. The action is the standard scalar-electrodynamics action; the algebra's contribution is that the coupling is one derivative, that the current and the source are one object, and that the two equations' consistency is one line.

## Conventions

**The conventions are the free companion's, restated here for the coupled article.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $\mathbb{B}_\Phi$ is the anti-Hermitian sector of the connection and $\mathbb{B}_\Psi$ the Hermitian sector of the potentials. The covariant derivative is $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath}$ with $A_{\imath}$ the real components of $\tilde A_\Phi$ and $ϙ$ the charge of the field, fixed once here and never re-chosen. The field strength is $\tilde F=c\,\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)$ — the vector part of the conjugate gradient times the speed, in every medium — and the pure-vector part of the conjugate gradient. The pairing is $\mathrm{Sc}(\cdot^{*}\cdot)$, the measure is $\mathrm{d}^4x=\mathrm{d}r'_t\,\mathrm{d}^3x$, the mass is $\nu_m=\frac{mc}{h}$, and the field term's normalisation $\epsilon$ is the Maxwell article's and is not fixed again.

## The Action in Element Form

**The matter term.** The free companion's action is the sum over the four slots of $\mathrm{Sc}\big[(\partial_{\imath}\tilde\Xi)^{*}\partial_{\imath}\tilde\Xi\big]$ with the metric signs of the display, minus the mass term. Covariantising the four slots gives

$$
S_{\mathrm{m}}=\int\mathrm{d}^{4}x\;\Bigl\{\sum_{\imath}\mathrm{Sc}\Bigl[\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\Bigr]-4\pi^{2}\nu_m^{2}\,\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde\Xi\bigr]\Bigr\},
$$

and the only difference from the free action is the substitution of the derivative. Nothing was added to the action and nothing was rearranged: the interaction is the difference between the covariant and the ordinary kinetic terms, and it is bilinear in the field and linear in the connection.

**The kinetic term is real and non-negative, term by term.** For any element $Y=\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi$,

$$
\mathrm{Sc}\bigl(Y^{*}Y\bigr)=\sum_{\imath}\lvert Y_{\imath}\rvert^{2}\ge0 ,
$$

exactly, because $Y^{*}Y=\mathrm{nat}(\bar Y)Y$ has scalar part $\sum_{\imath}\lvert Y_{\imath}\rvert^{2}$. So each slot's contribution is real and non-negative and the sum is real and non-negative; the action's reality needs no antisymmetrisation and no boundary term. This is where the second-order scalar case is simpler than the first-order cases: the Schrödinger and Dirac actions are first order and their reality is bought by antisymmetrising $\tilde\Xi^{*}\partial\tilde\Xi$.

**The mass term is real.** $\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)=\sum_{\imath}\lvert\Xi_{\imath}\rvert^{2}$, the same computation with no derivative, so the mass term is real and positive for a nonzero field. The free companion's remark that the mass term's sign is fixed by the dispersion relation applies unchanged.

**The field term.** $\tfrac{\epsilon}{2}\mathrm{Re\,Sc}(\tilde F\tilde F)$ is the Maxwell article's density; it is $\tfrac12(\epsilon\vec E^{2}-\vec B^{2}/\mu)$ and it is real. Its invariance under the central phase is trivial here: $\tilde F$ is built from the connection alone, the connection is real, and the phase is the field's. The article states this explicitly because the coupled Proca article's field term is not in this position, and the contrast is the difference between a charge carried by the field and a charge carried by the potential.

**The pairing.** The pairing is $\mathrm{Sc}(\cdot^{*}\cdot)$ throughout, the free companion's choice, and the reason is the free companion's: $\mathrm{Sc}(A^{\natural}A)=\sum_{\imath} a_{\imath}^{2}$ for complex coefficients is not real and does not give a real action, so the quaternionic pairing is unavailable. The polar companion uses the same pairing.

## The Variation

### In the Field

**The Euler–Lagrange equation.** Vary $\tilde\Xi$ and $\tilde\Xi^{*}$ independently, which is legitimate over the complex carrier and is the standard device for a complex field, and integrate by parts once per slot. The result is

$$
\Bigl(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\Bigr)\tilde\Xi=0,
\qquad
\Box_{\mathrm{gco},\Phi}=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2},
$$

which is the coupled equation of the element companion, with the overall sign fixed by the action's convention as in the free companion.

**Why the variation produces the squared operator.** The kinetic term is $\mathrm{Sc}\big[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\big]$, and varying $\tilde\Xi$ acts on the second factor: $\delta\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr)=\tilde\nabla_{\mathrm{gco},\Phi,\imath}\delta\tilde\Xi$, because the connection is held fixed and the variation commutes with a derivative whose coefficients are fixed functions. So

$$
\delta S_{\mathrm{m}}=2\,\mathrm{Re}\,\mathrm{Sc}\sum_{\imath}\Bigl[\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\delta\tilde\Xi\Bigr]+\text{(the conjugate variation)},
$$

and integrating by parts moves the derivative onto the first factor. The boundary term vanishes for a variation of compact support, and the operator that comes out squares one and the same covariant derivative, because the connection is central and the same in the two slots; the sign is the free companion's and no new sign has to be chosen.

**The two factors of a slot, and one exact bookkeeping point.** Write $c_{\imath}=\frac{2\pi iϙ}{h}A_{\imath}$. The kinetic term carries $c_{\imath}$ in both factors of a slot, and the variation pairs them as $(\partial_{\imath}-\bar c_{\imath})(\partial_{\imath}+c_{\imath})$. That product is the square $\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$ exactly when $\bar c_{\imath}=-c_{\imath}$, that is, when the slot's coefficient is purely imaginary. In the corpus's material convention $A_{\imath}$ is real, so the three spatial coefficients are purely imaginary and the three spatial slots pair into squares; and $A_t=i a'_t$ is imaginary, so the temporal coefficient is real and its slot pairs into $\partial_{R_t}^{2}-(\frac{2\pi ϙ a'_t}{h})^{2}$ rather than into $(\partial_{R_t}-\frac{2\pi ϙ a'_t}{h})^{2}$. For a constant potential the two differ by $-\frac{2\pi 2ϙ a'_t}{h}\partial_{R_t}+\frac{(2\pi)^{2} 2ϙ^{2}a_t'{}^{2}}{h^{2}}$: the first piece is the cross term through which the electric potential shifts the energy, the second the potential's square.

The article states the equation as $\Box_{\mathrm{gco},\Phi}\tilde\Xi=4\pi^{2}\nu_m^{2}\tilde\Xi$ and not as the adjoint-paired form, for three reasons: that is the equation the element companion states, it is the minimal-substitution form whose polar chart is the polar companion's pair, and it is the form whose mass shell carries the mechanical energy $E+ϙ c\,a'_t$. The variation reproduces it exactly for a magnetic connection and in the free limit, and for an electric one it reproduces it up to the cross term named above. The discrepancy is the single place where the corpus's convention for the temporal slot and the standard action's pairing part company, and it is recorded rather than absorbed: §*Open Questions* carries it.

**Why the variation does not produce the algebra's other equation.** The action's kinetic term is the sum over slots of the *squared moduli*, not the modulus of the algebra's gradient. The variation of $\mathrm{Sc}\big[(\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi\big]$ would produce $(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}\tilde\Xi$, and the two functionals differ by the cross terms the element companion displays and measures. So the action is the arbiter, and it selects the component equation. The element companion states the same conclusion from the side of the equations; here it is the variation that decides.

### The Prohibition: No Central Field Where the Field Strength Is Nonzero

**The two equations differ by one vector term, and that term is a prohibition.** For a central field $\tilde\Xi=\xi e_t$ the covariant square splits exactly,

$$
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}\tilde\nabla_{\mathrm{gco},\Phi}(\xi e_t)
=\Big(\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}\xi\Big)e_t
+\frac{2\pi i\,ϙ}{h}\,\xi\,\tilde F,
$$

with the second term a pure vector: the diagonal part of the composition is the scalar d'Alembertian because $e_{\imath}^{\natural}e_{\imath}=e_t$ in every slot, and the off-diagonal part is the curvature. Multiply by $\xi^{-1}$ and the first term is central while the second is not, so the covariant-square equation with a central field forces

$$
\tilde F=0\ \text{wherever }\tilde\Xi\ne0 ,
$$

**and no central field is a solution in a region of nonzero field strength.** The prohibition is insensitive to the *kind* of field strength: an electric potential with a spatial gradient obstructs through the temporal-spatial slot exactly as a magnetic field does through the spatial ones, so there is no arrangement of $\tilde A_\Phi$ that a potential could exploit.

**Two readings, two theories.** *Drop the vector part* and keep $\sum_{\imath}D_{\imath}^{2}\xi=4\pi^{2}\nu_m^{2}\xi$: that is the standard charged Klein–Gordon equation, consistent, and it is what the action above produces. *Keep it* and the equation is the biquaternionic one, which has no central solution in a background field — so its solutions are necessarily non-central, and the field must carry a frame.

**What the corpus takes, and what it costs.** It takes the scalar projection, and this section is the honest accounting: **the action's equation is the projection, and the projection is a restriction of the algebra's equation, not a rewriting of it.** The vector term is not an error to be dropped; it is the statement that a genuinely biquaternionic scalar in a background field cannot be a single real function, and that the corpus's charged scalar is the complex field $\xi$ and not the algebra's element. **The reader who wonders why the charged scalar fluid is complex rather than biquaternionic has the answer here**: in a nonzero field strength there is no central element to be the solution.

**The count.** The equation is four complex equations for four complex coefficients, which is eight real equations for eight real functions. The action is real, so the variations with respect to $\tilde\Xi$ and with respect to $\tilde\Xi^{*}$ are not independent constraints: the pair gives the four complex equations and their four conjugates, and the conjugate set is the same set. The count is the free companion's, unchanged by the coupling.

### In the Connection

**The source.** Varying $A_{\imath}$ acts only inside the covariant derivatives, through $\delta\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr)=\frac{2\pi iϙ}{h}\,\delta A_{\imath}\,\tilde\Xi$, and the connection's coefficient is central, so the variation does not have to choose a side. Hence

$$
\frac{\delta S_{\mathrm{m}}}{\delta A_{\imath}}
=-\frac{2\pi ϙ}{h}\,J_{\imath} ,
\qquad
J_{\imath}=2\,\mathrm{Re}\,\mathrm{Sc}\Bigl[i\,\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\Bigr],
$$

with the sign from the two appearances of $A_{\imath}$ in the squared covariant derivative and the factor from $\partial/\partial A_{\imath}$ of a square. The object $J_{\imath}$ is real by construction, because it is twice the real part of a complex number, and it is the same current the element companion defines up to the constant $1/(2\nu_m)$: the companion's normalisation is chosen to match the free article's density and is a convention, the object is not.

**The connection's equation.** Adding the field term and varying it in the standard way — $\delta\tilde F=c\,\mathrm{Vect}\big((\tilde\nabla_\Phi)^{\natural}\delta\tilde A_\Phi\big)$ and one integration by parts — gives

$$
\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_{\mathrm{(src)},\Phi},
\qquad
\tilde J_{\mathrm{(src)},\Phi}\ \propto\ \frac{2\pi ϙ}{h}J ,
$$

which is the Maxwell article's inhomogeneous equation with the matter current as its source. The proportionality is the field term's normalisation, which the Maxwell article fixes once; the sign is fixed by the relative sign of the two terms in the total action and is the sign that makes the source the current rather than minus the current. The article states the structure and the sign and does not re-derive the constant.

**The consistency, and why it is automatic.** The left side of the connection's equation is the divergence of a pure vector in the sense of the covariant-derivative article, and $\Box_\Phi$ is a scalar operator, so the scalar part of $\tilde\nabla_\Phi\tilde F$ vanishes identically. Therefore the source must satisfy

$$
\mathrm{Sc}\Bigl(\bigl(\tilde\nabla_\Phi\bigr)^{\natural}\tilde J_{\mathrm{(src)},\Phi}\Bigr)=0 ,
$$

which is the free article's covariant form of the continuity equation. The matter equation supplies it: the identity

$$
\partial_{\imath} J_{\imath}=-2\,\mathrm{Im}\,\mathrm{Sc}\Bigl[\tilde\Xi^{*}\bigl(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi\Bigr]
$$

holds for the current as defined in this section, the companion's $J$ being this one divided by $2\nu_m$ and therefore carrying the same constant after the rescaling; the divergence vanishes on every solution, and the vanishing is the same statement as the scalar part of the connection's equation being zero. So the two variations of one action are mutually consistent, and the consistency is not a condition imposed on the system: it is the current's conservation, which is the matter equation read once more.

**What this establishes.** A coupling between a field and a connection exists exactly when the field has a conserved current, because the connection's equation must be integrable. For the scalar, the current is the phase symmetry's, the symmetry exists because the centre of the algebra is a $\mathrm{U}(1)$, and the coupling is the localization of that symmetry. The chain is the minimal coupling article's, and the coupled Klein–Gordon Lagrangian article supplies the one computation the chain needs at second order.

## The Constraints the Action Imposes: Local Invariance of the Total Action

**The matter term is invariant, exactly.** Under $\tilde\Xi\mapsto e^{\frac{2\pi iϙ\Lambda}{h}}\tilde\Xi$ and $A_{\imath}\mapsto A_{\imath}-\partial_{\imath}\Lambda$ the covariant derivative is covariant — the computation is the element companion's and it is exact for a general element — so each slot's squared modulus is invariant and the mass term is invariant. The invariance is not up to a divergence; it is an identity.

**The field term is invariant, exactly.** $\tilde F$ is unchanged because the local transformation of the connection is a gradient and the field strength is the antisymmetrised gradient; the Maxwell article's argument applies verbatim.

**The interaction is not a separate term, and this is what the placement buys.** In the standard presentation the coupling is written as a term $\sum_{\imath}\varepsilon_{\imath} A_{\imath} J_{\imath}$ added to the free action, and its local invariance has to be checked by integrating by parts and using the current's conservation. Here the coupling is inside the derivative, so the invariance is automatic and the current's conservation appears instead as the *consistency* of the connection's equation. The two presentations are the same theory, and the difference is which statement is a computation: the derivative placement makes the invariance manifest and the conservation derived, the term placement makes the conservation manifest and the invariance derived.

**What the invariance forces.** Nothing beyond the transformation laws, and that is the content of the second Noether theorem in this setting: the local symmetry is a symmetry of the action for every function $\Lambda$, so the variation of the action with respect to $\Lambda$ vanishes identically, and the identity that results is the current's conservation read off shell. The article does not need the theorem's general form; it needs the one line, and the one line is the previous section's consistency argument.

## The Structural Consequence: The Two Equations Cannot Contradict

**One action, three variations, two equations, and no possible inconsistency.** The computations are in the two sections above; what they establish together is the article's structural claim.

**The claim.** The connection's equation has a left side whose scalar part vanishes identically, because that side is the divergence of a pure vector and $\Box_\Phi$ is scalar. Its right side is proportional to the matter current. So the scalar part of the connection's equation is exactly the continuity equation for that current, and the matter equation is what makes it true. The two equations therefore cannot contradict each other: any field that solves the matter equation and the connection's equation automatically satisfies the one relation that the connection's equation cannot impose.

**The hand check.** Take the connection's equation, apply $(\tilde\nabla_\Phi)^{\natural}$ and take $\mathrm{Sc}$. The left side gives zero, term by term, because $\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde F\bigr)=0$ for a pure-vector $\tilde F$. The right side gives $(\frac{2\pi \varrho}{h})\,\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}J\bigr)$. So the identity is

$$
\mathrm{Sc}\Bigl(\bigl(\tilde\nabla_\Phi\bigr)^{\natural}J\Bigr)=0,
$$

which is $\partial_t\rho_{\mathrm{ch}}+\vec\nabla_\Phi\cdot\vec J=0$ written in the algebra.

**Why this is a structural fact and not a coincidence.** It is the same identity that makes the coupling possible. A coupling that entered anywhere but inside the covariant derivative would break it, and the action would be inconsistent at the first variation. The placement of the coupling and the consistency of the two equations are one fact, seen from the action and from the equations.

## The Noether Currents

**The phase symmetry: the charge.** The transformation $\tilde\Xi\mapsto e^{i\alpha}\tilde\Xi$, $\tilde\Xi^{*}\mapsto e^{-i\alpha}\tilde\Xi^{*}$ with $\alpha$ a constant real number leaves the Lagrangian invariant identically, because the central $i$ commutes with everything. The Noether current is

$$
J_{\mathrm{N},\imath}=2\,\mathrm{Re}\,\mathrm{Sc}\Bigl[i\,\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\Bigr],
$$

which is the object of the previous section, and its conservation is the identity displayed there. The article records the coincidence as its third structural point: the current that the phase symmetry supplies and the current that the connection's equation needs are the same current, and they are the same because both are the derivative of the action with respect to the same object.

**The charge is invariant.** Every derivative in $J_{\mathrm{N},\imath}$ is covariant and the field's phase factor cancels between the two terms, so the current is unchanged by a local transformation. The free current is not — a shift of the phase by a function changes $\rho$ and $\vec j$ by gradient terms — and the coupling repairs it. What the coupling does not repair is the sign: on the negative-frequency branch the temporal component is negative, exactly as in the free article, because the sign is the sign of the energy and the connection does not enter the branch structure.

**The energy–momentum.** Under a translation $x_{\imath}\mapsto x_{\imath}+\epsilon_{\imath}$ with the connection held fixed, the matter action is invariant only when the connection is constant, because a varying connection is a set of functions and the Lagrangian depends on them. For a constant connection the Noether current is

$$
T_{\imath\jmath}=\mathrm{Sc}\Bigl[\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde\Xi
+\bigl(\tilde\nabla_{\mathrm{gco},\Phi,\jmath}\tilde\Xi\bigr)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\Bigr]-\delta_{\imath\jmath}\mathcal L ,
$$

which is real and symmetric in the index pair by construction: the two terms are each other's complex conjugates, and there is no antisymmetric piece to remove. This is a genuine difference from the free Proca case, where the symmetrisation had to be imposed.

**The matter tensor alone is not conserved when the connection varies.** For a varying connection the Lagrangian depends on the coordinates through $A_{\imath}$, so the translation is not a symmetry of the matter action, and the failure of conservation is the Lorentz force density,

$$
\partial_{\imath} T_{\imath\jmath}=F_{\jmath\imath}J_{\imath} ,
$$

up to the current's normalisation, with $F_{\jmath\imath}=\partial_{\jmath} A_{\imath}-\partial_{\imath} A_{\jmath}$: the rate at which the field does work on the matter. The total tensor, matter plus field, is conserved, and that is the statement that the coupled system has no external source. The article states the matter identity and the total conservation and does not compute the field's tensor, which is the Maxwell article's.

**What the stress tensor does not need.** No improvement term for symmetry, because the tensor is already symmetric; no improvement term for the trace, because the trace of the matter tensor is the mass term and the mass term is what the trace is expected to be; and no representative repair, because the tensor is built from covariant derivatives. The free companion's stress discussion carries over with the substitution of the derivative and one new identity, the Lorentz force.

## What the Principle Adds and What It Relabels: And What It Does Not

**Adds.**

- One action, three variations, two equations: the matter equation, the connection's equation and their consistency.
- The identification of the current as both the phase symmetry's charge and the connection's source, in one computation.
- The reality of the kinetic term as a one-line statement, $\mathrm{Sc}(Y^{*}Y)=\sum\lvert Y_{\imath}\rvert^{2}$, with no antisymmetrisation to arrange.
- The action's arbitration between the two coupled equations: the component equation is the one the variation produces.
- The Lorentz force as the divergence of the matter tensor, which is the exact statement of what the coupling costs in energy–momentum.

**Does not add.**

- No new prediction. The action is the standard scalar-electrodynamics action.
- No new solution. The solutions are the standard charged scalar's.
- No repair of the density's sign, and no statement that the coupling changes the branch structure.
- No statement about the operator setting's renormalisation, which is the quantised scalar article's subject.

**The honest ledger.** The action is the standard one, written in the algebra, and the couplings are the standard ones. What the algebra contributes is the placement — one derivative, one element, no separate term — and the consequences of the placement: the invariance is manifest, the conservation is the consistency, the current is the source, and nothing in the current needs an adjoint.

## Open Questions

**The temporal slot's pairing.** §*The Variation: In the Field* records that the action's pairing of the two factors in the temporal slot is $\partial_{R_t}^{2}-(\frac{2\pi ϙa'_t}{h})^{2}$ while the article's equation carries $(\partial_{R_t}-\frac{2\pi ϙa'_t}{h})^{2}$, the two differing by the cross term through which the electric potential shifts the energy. The difference is a property of the corpus's convention $A_t=i a'_t$: the temporal coefficient of the covariant derivative is real, while the standard scalar action's minimal coupling pairs an imaginary one. Whether the convention should be read as the four-potential's time component being imaginary throughout — in which case the temporal slot's cross term belongs to the energy and not to the derivative — or whether the action for an electric connection should be written with the adjoint pairing in that slot, is not settled. The magnetic case, the free limit, and the polar pair are unaffected; what is at stake is one bookkeeping choice, stated rather than absorbed.

## Summary

The action of the coupled scalar theory is

$$
S=\int\mathrm{d}^{4}x\;\Bigl\{\mathrm{Sc}\sum_{\imath}\bigl[(\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi)^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr]-4\pi^{2}\nu_m^{2}\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde\Xi\bigr]+\tfrac12\mathrm{Re\,Sc}\bigl[\tilde F\tilde F\bigr]\Bigr\},
$$

with the coupling inside the derivative and not as a separate term. Varying the field gives $\bigl(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi=0$ — exactly for a magnetic connection and in the free limit, and up to the temporal slot's cross term for an electric one, the bookkeeping of §*The Variation: In the Field* and one of the article's open questions — varying the connection gives $\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_{\mathrm{(src)},\Phi}$ with the matter current as the source; and the two are consistent because the matter current is conserved,

$$
\partial_{\imath} J_{\imath}=-2\,\mathrm{Im}\,\mathrm{Sc}\Bigl[\tilde\Xi^{*}\bigl(\Box_{\mathrm{gco},\Phi}-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi\Bigr]=0
\quad\text{on solutions},
$$

with $J_{\imath}=2\mathrm{Re\,Sc}\bigl[i\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr]$. The same object is the phase symmetry's Noether charge, the connection's source and the current whose conservation makes the connection's equation integrable. The current is invariant and lies entirely inside the algebra, with no adjoint row and no bilinear to repair; the density's sign is not repaired and is the carrier's. The energy–momentum tensor is real and symmetric with no improvement term, and its divergence for a varying connection is the Lorentz force density.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\mathbb{B}$, $\mathbb{B}_\Psi$, $\mathbb{B}_\Phi$ | The algebra and its two sectors |
| $\mathrm{Sc}$ | Scalar part |
| $^{*}$, $^{\natural}$ | Hermitian and quaternion conjugation |
| $\tilde\Xi$ | The field, a general element of $\mathbb{B}$ |
| $\tilde A_\Phi=i a'_t e_t+\vec A$ | The connection, real on the material sector |
| $ϙ$ | The coupling |
| $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath}$ | The covariant derivative, central per slot |
| $\Box_{\mathrm{gco},\Phi}=\sum_{\imath}\tilde\nabla_{\mathrm{gco},\Phi,\imath}^{2}$ | The covariant d'Alembertian |
| $\tilde F=c\,\mathrm{Vect}\big((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\big)$ | The field strength |
| $S_{\mathrm{m}}$, $\mathcal L$ | The matter action; its density |
| $J_{\imath}=2\mathrm{Re\,Sc}\bigl[i\tilde\Xi^{*}\tilde\nabla_{\mathrm{gco},\Phi,\imath}\tilde\Xi\bigr]$ | The charge current; the Noether charge; the source |
| $\tilde J_{\mathrm{(src)},\Phi}$ | The source of the connection's equation |
| $T_{\imath\jmath}$ | The matter stress tensor; $\partial_{\imath} T_{\imath\jmath}=F_{\jmath\imath}J_{\imath}$ |
| $\nu_m=\frac{mc}{h}$ | The mass wave number |

## Further Reading

- [The Coupled Klein–Gordon Equation in Biquaternionic Form](the-coupled-klein-gordon-equation-in-biquaternionic-form.html), for the equation, the two writings and the current.
- [The Coupled Klein–Gordon Equation in Biquaternionic Polar Variables](the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the same theory in the chart.
- [The Lagrangian and the Coupled Klein–Gordon Equation in Polar Variables](the-lagrangian-and-the-coupled-klein-gordon-equation-in-polar-variables.html), for the action in the chart.
- [The Lagrangian and the Klein–Gordon Equation](the-lagrangian-and-the-klein-gordon-equation.html), for the free action and the conjugation checks.
- [The Minimal Coupling in Biquaternionic Form](the-minimal-coupling-in-biquaternionic-form.html), for the localization of the central phase.
- [The Covariant Derivative and Connection in Biquaternionic Form](the-covariant-derivative-and-connection-in-biquaternionic-form.html), for the operator, the curvature and the second Noether theorem.
- [Maxwell's Equations in the Biquaternionic Formulation](maxwells-equations-in-the-biquaternionic-formulation.html), for the field term and the inhomogeneous equation.
- [The Lagrangian and the Coupled Proca Equation](../articles_internal/archives/Charged-Proca/the-lagrangian-and-the-coupled-proca-equation.html), for the contrast where the potential is complex and the field term's normalisation is open.
- [The Lagrangian and the Coupled Dirac Equation](the-lagrangian-and-the-coupled-dirac-equation.html), for the contrast where the current needs an adjoint row.
- [The Quantum Stress Tensor of the Biquaternion Scalar Field](the-quantum-stress-tensor-of-the-biquaternion-scalar-field.html), for the operator reading of $T_{\imath\jmath}$.
- [The Quantized Scalar Field in Biquaternionic Form](the-quantized-scalar-field-in-biquaternionic-form.html), for the field-theoretic reading of the four copies.
- Michael E. Peskin and Daniel V. Schroeder, *An Introduction to Quantum Field Theory* (Addison-Wesley, 1995), for scalar electrodynamics and its Ward identity.
- Emmy Noether, "Invariante Variationsprobleme", *Nachrichten der Königlichen Gesellschaft der Wissenschaften zu Göttingen* (1918), for the two theorems.
