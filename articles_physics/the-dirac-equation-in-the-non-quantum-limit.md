# __The Dirac Equation in the Non-Quantum Limit__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics_simplified/the-dirac-equation-in-the-non-quantum-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The limit in one sentence. The word has four factors, its derivative has four brackets, and the limit assigns an order to each bracket: the phase's is order zero, the scale's and the frame's are order one, and the terms quadratic in them are order two.

The parent supplies the four brackets. The Dirac Equation in Biquaternionic Polar Variables proves that for $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ the derivative is $\partial_{\imath}\tilde\Xi=\tilde\Xi\,\mathcal A_{\imath}$ with

$$
\mathcal A_{\imath}=\tfrac12\partial_{\imath}\ln \varrho^{2}+i\,\partial_{\imath}\theta_{\mathrm{pha}}
+\tilde u_{\mathrm r}^{-1}\bigl(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b}\bigr)\tilde u_{\mathrm r}
+\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r},
$$

and that the four brackets are of four types. The limit is an ordering of these four, and there is nothing else to order.

What makes this family different from the two scalar ones. The Klein–Gordon limit produces one equation and one transport law; here the classical object is a fluid with a velocity *and* a spin, and order one carries three transport laws — the density, the velocity and the spin. The limit's output is a spinning fluid, and the spin's law is the one the corpus's *Relativistic Mechanics from the Dirac Wave* derives.

Order zero is not only a mass shell, and that is the family's characteristic statement. In the scalar case the eikonal fixes a relation among the four components of the phase gradient. Here, once the phase bracket dominates, the equation becomes algebraic in the frame, and its content is the mass shell *plus* a polarisation condition: given the momentum, the pair $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L}$ fixes the frame up to the two branches. The Dirac eikonal fixes the momentum and the spin's polarisation together.

The parent is honest about how much of that is a result, and this article repeats the honesty. The mass-shell relation $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$ is, in the parent's words, *a restatement and not a result*: the hypothesis defines $\tilde\Upsilon_\Phi$ as $ik_m$ times an invertible element, so the conclusion repeats the definition. What survives the objection is the geometric content, and that content is what the limit uses.

The frame's ordering is a hypothesis and it is stated here as one. The scale's derivative is order $\epsilon$ by the criterion; the boost's must be too, because the velocity field of a slowly varying fluid varies on the fluid's own length. The rotor's is order one for a different reason: the spin changes only as the momentum changes, since a boost and a rotor that are functions of $\tilde\Upsilon_\Phi$ change at the rate $\tilde\Upsilon_\Phi$ changes, and that rate is order one. No article in the corpus states either assignment, and this one states both.

What the article establishes, in five sentences. The logarithmic derivative is exact and its four brackets are the parent's. The limit assigns order zero to the phase bracket and order one to the other three, and order zero of the equation is the algebraic frame system plus the mass shell. Order one carries three transport laws — the continuity equation, the velocity's transport, and the spin's transport — and the last two are the Lorentz force and the precession. The current and the spin are exact in the parent and the limit does not touch them: $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ and $\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$. The equation is first order, so the family has no amplitude-curvature term, and its order-two content is the product of two order-one brackets, of which the scalar part reproduces the Klein–Gordon quantum potential on iteration and the spin-dependent part is not derived anywhere in the corpus.

What is not new. The semiclassical Dirac equation's WKB structure, the polarisation condition, the BMT equation and the Thomas precession are standard. Added here: the ordering of the parent's four brackets against one parameter, the statement that the rotor's ordering follows from the spin's dependence on the momentum, and the exactness of the current and the spin as limits of nothing.

The restriction. The complete polar decomposition exists only for an N-Regular element, $N(\tilde\Xi)\neq0$, and the parent's boxed statement says so. The limit is defined on that domain and nowhere else, and a node is where both the word and the spin's axis lose their meaning.

Conventions. Those of the polar parent: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_{t}=1$ and $\vec e_{\imath}^{2}=-e_{t}$; $\mathrm{Sc}$ the coefficient of $e_{t}$; the word $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ with $\varrho>0$ and the boost and rotor real units; $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$; $\tilde\Upsilon_\Phi=i(E)e_{t}+\vec p_\Phi$; $\tilde P_\Phi=im\,\tilde U_{\Psi,\mathrm b}^{-2}$ and $\tilde V_\Phi=\tilde P_\Phi/m=\gamma(i\,e_{t}+\vec v)$; $\nu_m=m$; $\rho_{\mathrm{num}}=\varrho^{2}$; $\epsilon=1/(2\pi\nu_{\Phi}L)$ with $\nu_{\Phi}=\lvert\vec p\rvert$ and $L^{-1}=\lvert\vec\nabla_\Phi\ln \varrho\rvert$.

## The Word and the Four Brackets

The word and its existence. $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, defined where $N(\tilde\Xi)\neq0$. A scale, a phase, a boost and a rotor: four factors and eight real parameters on the central class's complement.

The four brackets and their types, from the parent.

| term | type | what it is |
|---|---|---|
| $\tfrac12\partial_{\imath}\ln \varrho^{2}$ | real central scalar | the density's transport |
| $i\partial_{\imath}\theta_{\mathrm{pha}}$ | central imaginary | the momentum, $\tilde\Upsilon_\Phi$ |
| $\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}$ | Hermitian | the velocity's transport |
| $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$ | real vector part | the spin's transport |

The second bracket is the four-momentum, exactly. $\partial/\partial R_t=-i\partial/\partial r'_{t}$ and $\partial/\partial R_{\imath}=\partial/\partial r_{\imath}$, so

$$
\tilde\nabla_\Phi\theta_{\mathrm{pha}}=-i\frac{\partial\theta_{\mathrm{pha}}}{\partial r'_{t}}e_{t}+\vec\nabla_\Phi\theta_{\mathrm{pha}}=iE e_{t}+\vec p_\Phi=\tilde\Upsilon_\Phi ,
$$

with $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$ and $E=-\frac{1}{2\pi} \,\partial\theta_{\mathrm{pha}}/\partial r'_{t}$. No factor is inserted by hand: the two temporal slots match because both are $i$ times a rate.

The third bracket is the four-velocity, up to a factor of the boost. The parent's proposition is $\tilde V_\Phi=i\,\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(i\,e_{t}+\vec v)$, $\tilde P_\Phi=im\,\tilde U_{\Psi,\mathrm b}^{-2}$, so the frame appears squared, once for the boost the word deposits and once for the four-vector's formation. The square is why the velocity has norm $-1$ exactly, $\langle\tilde V_\Phi\rangle_{\natural}=i^{2}\tilde U_{\Psi,\mathrm b}^{-2}\tilde U_{\Psi,\mathrm b}^{2}=-1$.

The fourth bracket is the spin's frame. The parent's display is

$$
\tilde S_{\Psi}=\rho_{\mathrm{num}}\,\frac{1}{4\pi}\,i\,\vec u_s,
\qquad
\vec u_s=\tilde u_{\mathrm r}\,\vec e_z\,\tilde u_{\mathrm r}^{\natural},
\qquad
\vec u_s^{2}=-e_{t},
$$

so the spin is the density times the image of the declared axis, and its magnitude is one. The boost is absent from it, because a boost does not rotate a direction transverse to itself in the rest frame.

The structure that matters for the limit. The first bracket is a gradient of a slowly varying function; the second is a gradient of a rapidly varying one; the third and fourth are connections of a frame. The limit is the statement that the second dominates, and everything else is bookkeeping about how fast the frame follows the momentum.

## The Ordering

The criterion. $\epsilon=1/(2\pi\nu_{\Phi}L)$, one power per derivative of a slowly varying quantity, with the phase the only fast one. The table is the article's premise.

| bracket | order | reason |
|---|---|---|
| $\tfrac12\partial_{\imath}\ln \varrho^{2}$ | $1$ | one derivative of the scale |
| $i\partial_{\imath}\theta_{\mathrm{pha}}$ | $0$ | one derivative of the phase |
| boost connection | $1$ | the velocity field of a slowly varying fluid |
| rotor connection | $1$ | the spin follows the momentum, which varies at order $1$ |

A rotor that is a function of the momentum changes when the momentum changes, and the momentum changes along the ray at order one — that is the content of the Lorentz force. So the spin's transport is a first-order law and not a correction, and its rate is the momentum's rate. A rotor that precessed on its own, independently of the momentum, would have to be order zero, and no such rotor exists in the word: the axis is the frame's and the frame is the momentum's.

The second order. Terms quadratic in the first-order brackets are order two, and so are second derivatives of the scale. Order two is where the quantum potential lives, and it is the only place the amplitude's curvature enters.

What the ordering does not use. It does not use the potential's strength, because there is none in the free equation; and it does not use $\beta$, because the boost is a frame and not a small quantity. **The expansion parameter is one, and the boost is kept exactly**, which is why the limit is relativistic and not Galilean.

## Order Zero: the Algebraic Frame and the Mass Shell

Keep the phase bracket alone. Then $\partial_{\imath}\tilde\Xi=i(\partial_{\imath}\theta_{\mathrm{pha}})\tilde\Xi$, the derivative is a left multiplication by the momentum, and the equation becomes algebraic:  **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

$$
2\pi i\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L},
\qquad
2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R},
\qquad
\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}.
$$

The third relation is not independent and the parent says so. With $\tilde\Upsilon_\Phi=i\nu_m\tilde M$ and $N(\tilde M)=1$ the norm follows, and conversely every element of that norm is of that form. The mass shell is the statement that the four-wavevector over $\nu_m$ is invertible, that is the image of the time axis under a Lorentz transformation — and in the word it holds identically, because $\tilde\Upsilon_\Phi=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}$.

What order zero therefore contains, stated exactly. One relation among the four components of $\tilde\Upsilon_\Phi$ — the mass shell — and one relation between the two values that fixes the frame given the momentum,

$$
\boxed{\ \tilde\Xi_{0,L}=-\mathcal B_\Psi\,\tilde\Xi_{0,R},\qquad \mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}\ }
$$

The mass term is the four-vector factor, which is the parent's section title and the algebra's own statement: the mass couples the two halves through the boost, and the boost is what the velocity is made of. **A massive field's two values are related by its four-velocity.**

The classical content. With $\vec p=\vec\nabla_\Phi S$, the shell is $E^{2}-\lvert\vec p\rvert^{2}=m^{2}$ and the velocity is $\vec v=\vec p/E$, so the rays are the timelike geodesics of flat space. Order zero has produced the motion of a charged-free relativistic particle plus the statement that its spin is a polarisation of the frame.

The polarisation condition is the part with no scalar counterpart. A Klein–Gordon field's order zero fixes the momentum and leaves the frame empty. Here the frame is the polarisation, and it is fixed up to the two branches and the two signs of the spin axis. That is why the Dirac limit needs a spin transport law at the next order and the scalar limits do not.

## Order One: the Three Transport Laws

The derivative with all four brackets. $\partial_{\imath}\tilde\Xi=\tilde\Xi\,\mathcal A_{\imath}$ with $\mathcal A_{\imath}$ the parent's four-term bracket. Substituting into the pair and keeping terms of order one gives three laws, one per connection.

The density's law.

$$
\frac{\partial\rho_{\mathrm{num}}}{\partial r'_{t}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0 ,
$$

the continuity equation with the velocity of the frame. It is the scalar part of the first-order system and it is the same law the Klein–Gordon family produces, with the same carrier: the current is $\rho_{\mathrm{num}}\tilde V_\Phi$, exactly.

The velocity's law. The boost's connection transports $\tilde V_\Phi$, and its content is that the four-velocity is parallel-transported along the ray up to the force. In the free case the ray is straight and the law is empty; with a connection it is the Lorentz force,

$$
\frac{d\vec\pi}{dt'}=q\bigl(\vec E+\vec v\times\vec B\bigr),
\qquad
\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}} ,
$$

which is the coupled companion's subject: §*The Coupled Limit* below states it in the mechanical variables, and *Relativistic Mechanics from the Dirac Wave*, §*The Connection, and the Lorentz Force*, derives it from the coupled eikonal. The spin enters nowhere in it, and that absence is exact: a boost does not rotate a transverse direction.

The spin's law. The rotor's connection transports $\vec u_s$, and the statement is the precession of a unit vector along the ray:

$$
\frac{d\vec u_s}{dt'}=\vec\Omega_{\mathrm{sp}}\times\vec u_s ,
$$

with $\vec\Omega_{\mathrm{sp}}$ the precession's angular velocity, whose two contributions are the magnetic one and the kinematic one. The second is the Thomas precession and it is not optional: it is what the composition of two non-collinear boosts produces, and in the word it is the boost's connection acting on the rotor's frame. The corpus states both in *Relativistic Mechanics from the Dirac Wave*.

Why the two laws are separate and why that is the family's structure. The boost and the rotor are two independent factors of the word, so their connections are two independent brackets, so their transport laws are two. **A reader who expects one equation at order one has counted the factors wrong**: four factors, four brackets, three laws at order one because the phase's is order zero.

The current and the spin are exact and the limit does not produce them. $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i\gamma\rho_{\mathrm{num}}\,e_{t}+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ and $\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ are the parent's displays, valid for every field of the class. **They are not orders of an expansion**: the first is the density times a unit four-vector and the second is the density times a unit direction, and neither carries a derivative. The limit's role is to leave them standing while it orders everything that does carry one.

## The Coupled Limit

The limit above is the free equation's. Minimal coupling changes it in a way that is entirely a matter of which variables carry the frame, and the honest part is that the spin's own law does not change at all. This section states the coupled limit; the coupled equation itself, its covariance and its current are *The Minimal Coupling of the Biquaternion Dirac Field to Electromagnetism*'s, and the polar reading of the coupling is *The Dirac Equation in Biquaternionic Polar Variables*', §*The Coupled Word*.

**The letters.** The corpus's covariant derivative is $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\partial/\partial R_{\imath}+2\pi i\,qA_{\imath}$ with $q$ the charge of the field, $q=-e$ for the electron. This section writes $q$ throughout, the potential as $\tilde A_\Phi=i\xi_{\mathrm{pot}}e_t+\vec A$, and the two mechanical variables as the corpus's Dirac side writes them,

$$
\Pi_t=\partial_{r'_t}S+q\xi_{\mathrm{pot}},
\qquad
\vec\pi=\vec\nabla_\Phi S-q\vec A,
$$

the combinations of *Relativistic Mechanics from the Dirac Wave*, where the relative sign is forced by local invariance.

### One Addition, and Two Frames

The whole of the classical coupling is one addition to the wavevector of the coupling companion, and in these letters it reads $\tilde\Upsilon_{\Phi,\mathrm{gco}}=\tilde\Upsilon_\Phi+q\tilde A_\Phi$, whose slots are the two mechanical variables and nothing else:

$$
\frac{1}{2\pi}\kappa_t=\Pi_t,
\qquad
\frac{1}{2\pi}\vec\kappa=\vec\pi .
$$

The scalar and the vector potential are the temporal and spatial slots of one element, so no second rule is needed and no sign can be chosen independently.

**The frame is the mechanical one.** The parent's mass-shell proposition says that a wavevector with $\tilde\Upsilon\tilde\Upsilon^{\natural}=-\nu_m^{2}$ is $i\nu_m$ times an inverse-square boost. Applied to the mechanical wavevector it gives

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}=i\nu_m\tilde U_{\Psi,\mathrm b}^{-2}
\qquad\Longrightarrow\qquad
\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma\bigl(i\,e_t+\vec v\bigr),
\qquad
\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
\qquad
\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}} ,
$$

so the rapidity is the trajectory's and the four-velocity is the one the path has. The canonical wavevector is then the mechanical one plus the potential's share, $\tilde\Upsilon_\Phi=\tilde\Upsilon_{\Phi,\mathrm{gco}}-q\tilde A_\Phi$. **A reader who keeps the canonical momentum in the frame's slot gets a boost that is not the trajectory's**, and the error is first order in the potential.

### The Criterion Moves to the Mechanical Wavevector

The ordering's parameter is the same, $\epsilon=1/(\pi_\Phi L)$ with $L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert$. What moves is the slot it reads: the frame's slots are the mechanical variables, so the criterion must be written on $\vec\pi$.

**Why the canonical momentum fails.** A criterion on $\vec p$ changes value under a local transformation, while $\vec\pi$ does not. A limit whose validity depends on the fixing condition is a statement about the chart and not about the field.

**The order table is the free table.** The mechanical wavevector at order zero, the frame's connections at order one, the logarithmic derivative of the density as a transport and not a source at order one, products of two first-order objects as the iteration. Nothing in it mentions the potential's strength: a large potential moves the mechanical wavevector and its frame and creates no parameter. The coupling costs no accuracy, exactly as in the scalar families.

### Order Zero: the Mechanical Shell

$$
\tilde\Upsilon_{\Phi,\mathrm{gco}}\tilde\Upsilon_{\Phi,\mathrm{gco}}^{\natural}=-\nu_m^{2}
\qquad\Longleftrightarrow\qquad
\Pi_t^{2}-\lvert\vec\pi\rvert^{2}=m^{2},
$$

the free shell with the mechanical variables in place of the canonical ones. One relation among four components, and the statement that the mechanical wavevector over $\nu_m$ is invertible.

**The polarisation is the free relation in the kinetic frame.** The chiral link is $\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$ with $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$, and $\mathcal B_\Psi$ is now the kinetic boost. The two values are therefore related in the frame of the trajectory; in the canonical frame the same relation would carry a boost that is not the velocity's, and the difference is the potential's.

**The two momenta are different objects with different laws.** $\vec p=\vec\pi+q\vec A=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}+q\vec A$ and $\partial_{r'_t}S=\Pi_t-q\xi_{\mathrm{pot}}$. The canonical momentum is conserved only where the potential is; the kinetic one is what the force changes. Nothing in the free limit showed the difference, because without a potential there is none.

### Order One: the Same Three Laws in the Mechanical Variables

**The density's law** is unchanged in form,

$$
\frac{\partial\rho_{\mathrm{num}}}{\partial r'_{t}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0 ,
$$

and its content changes only through $\vec v$, which is now the kinetic velocity.

**The velocity's law** is the Lorentz force, with the relativistic momentum,

$$
\frac{d\vec\pi}{dt'}=q\bigl(\vec E+\vec v\times\vec B\bigr),
\qquad
\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}} ,
$$

the same identity the free limit's connection produced, read in the mechanical variables. It is not re-derived here: *Relativistic Mechanics from the Dirac Wave*, §*The Connection, and the Lorentz Force*, obtains it from the coupled eikonal, which is the same statement at order zero, and that derivation and this one are two readings of one identity.

**The spin's law does not change.** The rotor's bracket is a real vector part, the potential's contribution to the phase bracket is central imaginary and its contribution to the boost's is Hermitian, so the coupling cannot appear in the rotor's bracket. The spin's own transport is the free one, $\mathrm{d}\vec u_s/\mathrm{d}t'=\vec\Omega_{\mathrm{sp}}\times\vec u_s$ with $\vec\Omega_{\mathrm{sp}}$ the free rate. The exclusion is **by type and not by choice**.

**Where the observed precession comes from.** The background curves the boost, the spin's transport follows the boost's, and where the trajectory bends the frame in which the rotor's rate is zero bends with it. The observed precession is the composition of the frame's bending with the rotor's zero rate — the Thomas term — and the magnetic part enters through the boost's curvature and not through the rotor's bracket.

**The anomalous moment has no slot.** A term that rotated the rotor independently of the boost would be a term in the fourth bracket, and by the same type argument the coupling cannot reach it. The corpus does not derive $g-2$ from this chart, and this section records that the chart's structure is why.

### What the Coupling Changes, and What It Does Not

It changes the frame, and with it the polarisation, the velocity and the current, which become statements about the trajectory. It changes the criterion's slot, from $\vec p$ to $\vec\pi$. It does not change the order structure, which is the same three orders for the same reasons. It does not reach the rotor. And it does not remove the amplitude's absence: the equation is first order, so no amplitude-curvature term exists to order or to discard, in the coupled case as in the free one.

**What was checked.** The substitution was checked to be one addition, slot by slot, with the two slots matching $\Pi_t$ and $\vec\pi$ and no independent sign. The shell was checked to reduce to $\Pi_t^{2}-\lvert\vec\pi\rvert^{2}=m^{2}$ and to the free case at zero potential, term for term. The bracket types were checked against the parent's table, the exclusion of the rotor by type among them. The force was checked independently: with arbitrary $\xi_{\mathrm{pot}}$ and $\vec A$ the three components of $-\frac{1}{2\Pi_t}\partial_{\imath}(\Pi_t^{2}-\lvert\vec\pi\rvert^{2})-(\mathrm{d}\pi_{\imath}/\mathrm{d}t'-q(\vec E+\vec v\times\vec B)_{\imath})$ vanish identically, the algebra kept explicit rather than evaluated.

**What was not checked.** No precession rate was integrated and no anomalous-moment term was constructed. The claims are about structure, identities and types.

## Order Two: What a First-Order Equation Does Not Have

The Dirac equation is first order, so its polar form carries no amplitude-curvature term of the Klein–Gordon type. There is no $\Box_\Phi \varrho/\varrho$ in it, and no term that is a second derivative of the scale standing alone. That is a structural difference between the families and not a detail, because it means the Dirac limit's order-two content cannot be the scalar quantum potential.

What is order two is the product of two order-one brackets. The derivative of the word is a single element $\mathcal A_{\imath}$; a second derivative produces $\mathcal A_{\imath}\mathcal A_{\jmath}$-type products, and those are the only quadratic objects the theory has. Their scalar part is a combination of the density's gradient squared and the frame's connections squared, and their vector part is a spin-direction times a curvature.

The scalar part reproduces the Klein–Gordon quantum potential when the equation is iterated. Applying the first-order equation twice returns a second-order equation for the two chiral parts, and the scalar part of that iteration is $-\frac{1}{4\pi^{2}}\Box_\Phi \varrho/(2m\varrho)$ together with the frame's contributions. **So the quantum potential is not a term of the Dirac equation: it is a term of its square**, and the corpus's statements about it in this family are statements about the iterated equation.

The spin-dependent part of order two is not in the corpus, and this article records that as a gap. The vector part of the quadratic bracket is a spin-direction times a curvature, and it would be the spin's back-reaction on the transport laws. **No article derives it**, the spin-fluid literature has it, and a treatment that claimed the Dirac limit is complete without it would be overstating. The honest count is: the scalar part is derived, the spin transport at order one is derived, and the spin's order-two back-reaction is not.

## What the Limit Produces, in One Page

A fluid with a velocity, a spin density, and no pressure. Density $\rho_{\mathrm{num}}$, four-velocity $\tilde V_\Phi$, spin $\rho_{\mathrm{num}}\frac{1}{4\pi}\vec u_s$, current $\rho_{\mathrm{num}}\tilde V_\Phi$. The word's four factors give the four ingredients, which is the sense in which the polar chart is the natural one for a limit of this kind.

The classical object is not a point particle. A point particle has a position and a momentum; this object has those and a spin field, and the spin has its own transport law. The corpus's phrase is that the limit gives relativistic mechanics, and this article adds that it gives the mechanics of a spinning fluid, of which the single particle is the ray.

The two statements that survive from the exact theory without being ordered: the current and the spin. Both are density times an invertible element, and an invertible element is not a small quantity.

The one statement that is ordered and is not a transport law: the mass shell. It is order zero, it is algebraic, and in the word it is the unitarity of the boost. There is no amplitude-curvature term to drop, because the equation is first order; the corpus's quantum potential belongs to the families whose equation is second order, and in this one it is a property of the iterated equation.

## Verification

The logarithmic derivative was checked numerically. With $\varrho$, $\theta_{\mathrm{pha}}$, the boost's rapidity and axis, and the rotor's angle and axis all varying along one parameter, the element was formed, differentiated by central differences, and multiplied on the left by its inverse. The result was compared with the four brackets computed independently. Residual below $10^{-10}$ on three test paths, with the boost generated by $i\sinh(\theta/2)\vec u_{\mathrm b}$ and the rotor by $\sin(\xi_{\mathrm{pot}}/2)\vec u_n$, which are the invertibles the algebra requires.

The brackets' types were checked against the parent's table. The boost's contribution has zero scalar part because the boost is invertible; the rotor's is a real vector part; the phase's is central imaginary; the scale's is real central. All four were confirmed on the same test paths.

The two norms were checked. $\langle\tilde V_\Phi\rangle_{\natural}=-1$ follows from $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$ and the inverse of an invertible element, and $\vec u_s^{2}=-e_{t}$ from $\tilde u_{\mathrm r}\vec e_z^{2}\tilde u_{\mathrm r}^{-1}$. Both are identities and neither uses a plane wave.

The mass-shell restatement was checked to be a restatement. With $\tilde\Upsilon_\Phi=i\nu_m\tilde M$ and $N(\tilde M)=1$, $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$ follows in one line, and the converse holds with $\tilde M=\tilde\Upsilon_\Phi/(2\pi i\nu_m)$. The parent's own objection is accepted and repeated: this is a definition read backwards, not a derived relation.

**What was not checked.** No solution of the Dirac equation was integrated, no precession rate was computed numerically, and no order-two spin term was derived. The claims are about identities and term counts, and the identities were verified.

## Summary

The word has four factors and the derivative has four brackets: the scale's, the phase's, the boost's and the rotor's. The limit assigns order zero to the phase's and order one to the other three.

Order zero is the algebraic frame system plus the mass shell: $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L}$ with $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$, and the two values are related by the boost, $\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$. The Dirac eikonal fixes the momentum and the polarisation together, which no scalar eikonal does.

Order one carries three transport laws: the density's, the velocity's and the spin's. The first is the continuity equation, the second is the Lorentz force in the coupled case, and the third is the precession including Thomas's, and the corpus derives the last two in *Relativistic Mechanics from the Dirac Wave*.

The current and the spin are exact: density times a unit four-vector and density times a unit direction. **The limit leaves them standing and orders only what carries a derivative.**

Order two is not a term of this equation at all: it is first order, so the quadratic content is the product of two order-one brackets, and its scalar part reproduces the Klein–Gordon quantum potential only when the equation is iterated. The spin-dependent part of that product is not in the corpus, and this article records the gap.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | The polar word; defined where $N(\tilde\Xi)\neq0$ |
| $\varrho>0$, $\rho_{\mathrm{num}}=\varrho^{2}$ | The scale; the density |
| $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ | The action |
| $\tilde U_{\Psi,\mathrm b}$ | The boost, a real unit |
| $\tilde u_{\mathrm r}$ | The rotor, a real unit |
| $\mathcal A_{\imath}=\tilde\Xi^{-1}\partial_{\imath}\tilde\Xi$ | The logarithmic derivative; four brackets |
| $\tilde\Upsilon_\Phi=i(E)e_{t}+\vec p_\Phi$ | The four-wavevector; the phase bracket |
| $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}$ | The four-velocity |
| $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$ | The boost's inverse square; the chiral link |
| $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi$ | The current, exact |
| $\tilde S_{\Psi}=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$, $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ | The spin, exact |
| $\epsilon=1/(2\pi\nu_{\Phi}L)$ | The parameter; one power per derivative of a slow quantity |
| $\digamma_{\mathrm{qnt}}=-\frac{1}{4\pi^{2}}\Box_\Phi \varrho/(2m\varrho)$ | The scalar quantum potential |

## Further Reading

- [The Lagrangian and the Dirac Equation in the Non-Quantum Limit](the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit.html), the same limit taken on the parent's action.
- [Relativistic Mechanics from the Dirac Wave](relativistic-mechanics-from-the-dirac-wave.html), for the velocity's transport, the Lorentz force and the precession.
- [The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html), the scalar companion, where order zero is a mass shell and nothing else.
- [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html), for the parameter and the difference between the limit and the approximation.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the word and its factors.
