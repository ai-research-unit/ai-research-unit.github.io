# __The Lagrangian and the Dirac Equation in the Non-Quantum Limit__
**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.


----> <a href="../articles_physics_simplified/the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction
The parent's Dirac action is already first order in every velocity, so there is no kinetic term to delete: the non-quantum limit in this family is the statement that the three vanishing momenta are the order-zero constraints and that the flow they generate is order one.

The parent's action, and the fact that decides the whole article.

$$
S=\int\mathrm{d}t'\;\frac{1}{2\pi}\,\Bigl\{\varrho^{2}\Bigl(\cosh\theta_{\mathrm{rap}}\,\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rap}}\;\vec u_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r}\Bigr)-\varrho^{2}\,2\pi\nu_m\,\mathcal{V}\Bigr\},
$$

with $\mathcal{V}$ a function of the boost, of the rotor and of the fixed direction, and with no dependence on $\varrho$ or on $\theta_{\mathrm{pha}}$. **The scale enters as $\varrho^{2}$ in both terms and never with its own derivative.** There is no $(\partial \varrho)^{2}$ here.

In the Klein–Gordon and Proca families the limit is the deletion of one term — the scale's kinetic term — and the deletion changes one Euler–Lagrange equation and leaves the other. **In this family no such term exists**, so the limit cannot be a deletion, and the variational statement of it must be something else. What it is: the action's constraint structure.

Every velocity enters linearly, so $\mathcal{L}=A_x(q)\dot q_{x}-U(q)$ with the eight coordinates $q=(\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{rap}},\text{two angles of }\vec u_{\mathrm b},\text{three of }\tilde u_{\mathrm r})$. The eight momenta are the components of $A$, so three of them vanish identically and the Hessian vanishes identically: no velocity is recoverable from a momentum. The Euler–Lagrange equations are $\Omega_{xy}\dot q_{y}=\partial_x U$ with $\Omega=\mathrm{d}A$, a closed and degenerate two-form.

The vanishing momenta are the primary constraints, and their equations are the algebraic conditions — the mass shell and the polarisation of the frame. The flow $\Omega\dot q=\mathrm{d}U$ is first order in the coordinates and it transports the density, the velocity and the spin. The limit is therefore the split of one first-order system into constraints and flow, and the parameter $\epsilon$ is what separates them.

What the article does not claim. It does not claim that the action truncates, because it does not; and it does not claim that a quantum potential emerges from the action, because there is none to emerge: **the Dirac equation is first order, so the amplitude's curvature is not a term of this theory.** A variational treatment that promised a discarded term would be describing a different family.

The parent's action is a one-form plus a potential, with three vanishing momenta and a degenerate closed two-form. The limit reads the vanishing momenta as the order-zero constraints and the flow as the order-one transport, and the two together are the equation-route companion's algebraic frame plus its three transport laws. The mass term's fixed direction is not an extra assumption but a requirement: without it the mass bilinear vanishes on the value parts, and the direction that makes it non-zero is the frame's own third direction. The action contains no amplitude-curvature term, so the family has no quantum potential of the Klein–Gordon type, and the corpus's statements about one in this family are statements about the iterated equation. No multiplier is introduced by hand anywhere: the degenerate momenta are what a first-order Lagrangian gives, which is the parent's answer to the objection that constraint multipliers look ad hoc.

The first-order Lagrangian form of the Dirac equation, its primary constraints, and the fact that a mass bilinear needs a direction on the value parts are standard. Added here: the identification of the vanishing momenta with the order-zero conditions, the statement that the family has no deletion because it has no second derivative of the scale, and the reading of the mass term's fixed direction as the polarisation the limit inherits.

The word exists where $N(\tilde\Xi)\neq0$, and the action is written for the central class's complement — the eight parameters with the frame. The limit is defined on that domain.
## Conventions
The conventions are restated here so that every sign below is checkable from this page alone. Those of the variational polar parent: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_{t}=1$ and $\vec e_{\imath}^{2}=-e_{t}$; $\mathrm{Sc}$ the coefficient of $e_{t}$; the complete polar decomposition $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$; $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$; $\nu_m=m$; $\vec\omega_{\mathrm r}$ the rotor's body angular velocity; $\vec u_{\mathrm{rot}}$ its axis; $\mathcal V$ the mass function of the frame; $\varepsilon=1/(2\pi\nu_{\Phi}L)$.
## The Action in the Non-Quantum Limit: The One-Form

$$
S=\int\mathrm{d}t'\;\Bigl\{\frac{1}{2\pi}\,\varrho^{2}\Bigl[\cosh\theta_{\mathrm{rap}}\,\mathrm{d}\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rap}}\;\vec u_{\mathrm{rot}}\cdot\bigl(\tilde u_{\mathrm r}^{-1}\mathrm{d}\tilde u_{\mathrm r}\bigr)\Bigr]-U\Bigr\},
\qquad
U=\frac{1}{2\pi}\,2\pi\nu_m\,\varrho^{2}\,\mathcal{V}.
$$

The bracket is a one-form and it is the phase's momentum plus the spin's. Its first term is the phase rate weighted by $\cosh\theta_{\mathrm{rap}}=\gamma$; its second is the rotor's body angular velocity weighted by $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$. The two weights are the boost's two hyperbolic functions, so the one-form is the four-velocity contracted with the two rates.

The element action carries $\frac{1}{4\pi}$ and the display carries $\frac{1}{2\pi}$; the factor cancels from every Euler–Lagrange equation and is chosen so that the phase momentum comes out $\frac{1}{2\pi}\rho_{\mathrm{num}}\gamma$, the temporal component of the current.

$p_x=A_x(q)$, so

$$
p_{\theta_{\mathrm{pha}}}=\frac{1}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rap}},
\qquad
p_{\tilde u_{\mathrm r}}=-\frac{1}{2\pi}\,\varrho^{2}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rot}},
\qquad
p_{\varrho}=p_{\theta_{\mathrm{rap}}}=p_{\vec u_{\mathrm b}}=0 .
$$

Three momenta vanish and the Hessian vanishes for all eight. The first statement is the constraint content; the second is why the equations are first order in the coordinates and not in their rates.

$\Omega_{xy}\dot q_{y}=\partial_x U$ with $\Omega=\mathrm{d}A$ closed because $\mathrm{d}^{2}=0$ and degenerate for the same reason the Hessian is. Eight first-order equations, and the parent prints three of them at once.

The parent pairs with $\mathrm{Sc}(\cdot^{*}\cdot)$, and the two chiral densities carry $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ so that their sum is real. The limit's action keeps the density and the phase gradients and drops the block that carries the spin's second derivatives. Each kept term is real, and the deletion removes real terms, so the pair is untouched.

$\nu_m$ is real; the momentum-space counterpart of the same statement is that the symbol is Hermitian. The limit does not change the symbol's type, only the terms in which it appears.

The selection rule. Declared. No free potential; the action's coefficients are the mass and the metric's weights, and neither admits an inadmissible sector.

What reality does not buy. The truncated action is real and incomplete. Its densities are real exactly as the full action's are; what the truncation costs is accuracy and not reality, and the order of the cost is stated in *The Limits and the Truncation’s Error*.

### The Limits and the Truncation’s Error

**There is no truncation error because there is no truncation.** The limit removed nothing, so the difference between the parent action and the limit's action is zero, and the difference between the parent's equations and the limit's is zero as well. The error of this family's non-quantum limit is identically zero, and the article says so in one sentence rather than in a section — except that the sentence needs a section, because a zero error is easy to misread as a strong result.

A zero error means the limit is exact, and an exact limit carries no information about the small parameter. The Dirac family's limit cannot be used to justify dropping anything, because nothing was dropped; every later approximation — the envelope, the slowly varying frame, the neglect of the back-reaction — is a different approximation with its own error, and the article's other sections are where those are priced.

In the scalar family the limit's error is the quantum potential, and a reader who comes to the Dirac family expecting the same will look for a term that is absent from the parent. The polar word has no scale-kinetic block, so there is nothing to delete and nothing to restore, and the article's coordinates section is where that is shown.

The exactness is bought by the limit being vacuous as an approximation. The article's claim is not that the Dirac family's non-quantum limit is better than the others; it is that the limit is a different kind of object, a reading of an exact structure rather than a truncation of an approximate one.

A limit that approximates nothing and deletes nothing cannot be used to argue that the theory is "almost classical" at large scales. The Dirac family's classical appearance is a property of its order count from the start, and the limit merely names it.

Nothing is deleted, so the limit is an assignment. The two statements it makes are:

| object | what it is | order |
|---|---|---|
| the vanishing momenta | three algebraic conditions on the eight coordinates | $0$ |
| the flow $\Omega\dot q=\mathrm{d}U$ | eight first-order transport equations | $1$ |
| products of two flow equations | quadratic in the connections | $2$ |

$p_r=0$ is the statement that the scale is not a dynamical variable, and its equation is the mass shell once $\mathcal V$ is evaluated on the constraint surface; $p_{\theta_{\mathrm{rap}}}=0$ and $p_{\vec u_{\mathrm b}}=0$ are the conditions that fix the boost's rapidity and axis, that is the polarisation of the frame by the momentum. The algebraic frame of the companion article is the vanishing of three momenta.

The flow is first order and it carries the density, the velocity and the spin, because the eight coordinates are the density, the phase, the rapidity, the boost's axis and the rotor's three angles. Three transport laws and one phase rate, which is what the companion's order one is.

The products of two flow equations are what the iteration produces, and they are the amplitude's curvature combined with the frame's. **A variational principle on a first-order action cannot produce a second-derivative term**, and that is the structural reason this family has no quantum potential of the Klein–Gordon type.

## The Variation: The Momenta and the Flow
The action is $\int\mathrm{d}t'\,\bigl\{A_x(q)\dot q_{x}-U(q)\bigr\}$ with $A$ the one-form of the previous section. Varying it gives

$$
\delta S=\int\mathrm{d}t'\;\Bigl[\bigl(A_x\dot q_{x}-U\bigr)_{,y}\delta q_{y}-\frac{\mathrm{d}}{\mathrm{d}t'}\bigl(A_y\delta q_{y}\bigr)\Bigr],
$$

and the second term is a total derivative, so it contributes a boundary term at the endpoints and nothing else. Setting the first bracket to zero and using $\Omega=\mathrm{d}A$ gives

$$
p_y=A_y(q),
\qquad
\Omega_{yx}\dot q_{x}=\partial_y U ,
$$

which are the momenta and the eight first-order equations of the previous section. The two displays of the parent's are read here as one variation, and the reading is exact.

The action is linear in every rate, so $\partial^{2}S/\partial\dot q_{x}\partial\dot q_{y}=0$ identically and the Legendre transform is not invertible. That is the same fact as the vanishing of the three momenta, and it is the reason the equation is first order rather than second.

The mass term is inside $U$, so its variation contributes to $\partial_yU$ and to nothing else: the mass fixes the direction and does not enter the one-form. That is the content of the following section, and the variation is what makes the separation visible.

## The Constraints the Action Imposes: One Constraint, Because One Rate Is Missing

The one-form $\frac{1}{2\pi}\,\varrho^{2}\bigl[\cosh\theta_{\mathrm{rap}}\,\mathrm{d}\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rot}}\cdot(\tilde u_{\mathrm r}^{-1}\mathrm{d}\tilde u_{\mathrm r})\bigr]$ is linear in the rates, and the eighth parameter appears only through $U$, which carries none. Its conjugate momentum therefore vanishes identically on the whole of the chart's phase space.

A momentum that vanishes everywhere is a primary constraint, and it is the whole constraint content here. The truncation creates it rather than inheriting it: the parent's first-order action carries rates for all eight and its constraints are the pair the first-order form imposes, and deleting the frame's gradient terms removes a velocity. **A removed velocity is a constraint**, not a lost equation.

The mass term breaks the local invariance of the field it multiplies, so the constraint does not generate a transformation; it pairs with the redundant direction the chart inherits, and the count of degrees falls by one pair.

What the section does not claim. It does not build the Dirac bracket and it does not assert a Gauss law: the connection is fixed in this limit, so no constraint arrives from its equation, and the variation section states the same fact from the other side.

## The Structural Consequence: The Mass Term and the Fixed Direction
With $\tilde\Xi_L=\tilde\Xi\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Xi_R=\tilde\Xi\tilde\Pi_{\mathrm{id},--}$,

$$
\mathrm{Sc}\bigl[\tilde\Xi_L^{*}\tilde\Xi_R\bigr]=\mathrm{Sc}\bigl[\tilde\Pi_{\mathrm{id},++}\tilde\Xi^{*}\tilde\Xi\tilde\Pi_{\mathrm{id},--}\bigr]=\mathrm{Sc}\bigl[\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}\tilde\Xi^{*}\tilde\Xi\bigr]=0 ,
$$

using $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++}$, the cyclicity of $\mathrm{Sc}$, and $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$. No assumption enters, so the vanishing needs no sample.

Right multiplication by $i\vec v$ with $\vec v$ a fixed unit spatial direction reverses the value, since $\vec v\vec e_z=-\vec e_z\vec v$ for $\vec v\perp\vec e_z$. So $\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_R\,i\vec v]\neq0$ for $\vec v\perp\vec e_z$ and zero for $\vec v\parallel\vec e_z$: **only the directions that reverse the value give a mass, and they are the ones transverse to the frame's third direction.**

The direction is the spin axis's own frame direction, so the mass term and the spin's axis are one object in this action. The polarisation the companion's order zero fixes is not an extra assumption: it is what the mass term requires, and the limit inherits it unchanged.

The parent says that reading the pair's letters as values gives no non-zero solution, and that the value-consistent display carries the direction $i\vec v$. The action says the same from the other side: a mass term that couples the two value parts vanishes identically unless the direction is there. Two statements, one fact.
## The Noether Currents: The Density, the Spin and the Energy
The phase rotation is a symmetry, and its conserved quantity is the momentum that the one-form carries, $p_{\theta_{\mathrm{pha}}}=\frac{1}{2\pi}\,\varrho^{2}\cosh\theta_{\mathrm{rap}}$. Division by $\frac{1}{2\pi}$ gives the density $\rho_{\mathrm{num}}$, positive, and the current is $\rho_{\mathrm{num}}$ times the transport velocity.

The rotor's momentum is $-\frac{1}{2\pi}\,\varrho^{2}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rot}}$, a vector along the boost axis weighted by the rapidity. Its conservation is the statement that the spin direction is transported without precession in the free theory, and the mass term is what couples the spin direction to the momentum, so the free conservation is exact and the coupled one is not.

The Legendre transform of a first-order action is $E=U$, because $p\dot q=A\dot q$ cancels the kinetic term. So the energy of a configuration is the mass term evaluated on it, $U=\frac{1}{2\pi}\,2\pi\nu_m\varrho^{2}\mathcal V$, and the equation of motion is the statement that the flow is tangent to the level surfaces of $U$ in the symplectic form $\Omega$. The energy carries the mass and the density does not, which is the limit's version of the split the element article makes.

## The Coupled One-Form

The action above is the free field's. Minimal coupling changes it by one substitution and by nothing else, and the substitution is a shift of the one-form by a central element:

$$
\mathrm{d}\theta_{\mathrm{pha}}\ \longmapsto\ \mathrm{d}\theta_{\mathrm{pha}}-2\pi\,q\tilde A_\Phi ,
\qquad
\tilde A_\Phi=\tilde A_{\imath}\,\mathrm{d}R_{\imath},
$$

with $q$ the coupling in the operator's sign — the kinetic momentum is $\vec\pi+q\vec A$ — the opposite letter to *Relativistic Mechanics from the Dirac Wave*'s $\vec p-q\vec A$. The rotor's term is untouched, because the rotor's bracket is a real vector part and the connection is central; the potential $U$ is untouched, because the mass function knows nothing of the connection. **One shift, one place, and the rest of the display stands.**

### What the Shift Leaves Alone

**The momenta, and therefore the constraints.** The one-form's component multiplying $\mathrm{d}\theta_{\mathrm{pha}}$ is unchanged, so $p_{\theta_{\mathrm{pha}}}=\frac{1}{2\pi}\varrho^{2}\cosh\theta_{\mathrm{rap}}$ stands, and the three vanishing momenta $p_\varrho$, $p_{\theta_{\mathrm{rap}}}$, $p_{\vec u_{\mathrm b}}$ vanish as before. A shift of a one-form by another one-form does not change the rank of the Hessian, so the coupling creates no constraint and removes none: the constraint count of the free limit is the constraint count of the coupled one. That is a statement of type — a central element cannot reach the three momenta it does not multiply — and it is the variational face of the bracket table.

**The currents.** The phase rotation remains a symmetry, and its conserved quantity remains the density. The spin's momentum remains $-\frac{1}{2\pi}\varrho^{2}\sinh\theta_{\mathrm{rap}}\vec u_{\mathrm{rot}}$. The charge is the density and carries no mass, the energy carries the mass, and the coupling does not disturb the split: it enters the phase's differential, which is where both currents are read, and it enters them through the covariant derivative and not as a new term.

**The exactness.** The substitution is a reparameterisation of the angle, so it is exact in the same sense the free limit is exact: nothing is truncated, the covariance is inherited, and the truncation error is still identically zero. This is worth stating because the corpus's other families price the coupling, and here there is nothing to price.

### What the Shift Creates: The Curvature in the Symplectic Form

The one-form's exterior derivative is the two-form, and the shift changes it:

$$
\Omega=\mathrm{d}A\ \longmapsto\ \mathrm{d}A-2\pi\,q\,\mathrm{d}\tilde A_\Phi=\Omega-2\pi\,q\,\tilde F ,
$$

with $\tilde F$ the field strength of *Maxwell's Equations in the Biquaternionic Formulation*. **The coupling therefore enters the equations as a curvature and not as a potential**: the flow equation $\Omega_{yx}\dot q_{x}=\partial_yU$ becomes

$$
\Omega_{yx}\dot q_{x}-2\pi\,q\,\tilde F_{yx}\dot q_{x}=\partial_{y}U ,
$$

and the added term is the contraction of the flow with the field strength.

Two readings of one object follow, and the second is the section's one new statement. On the equation side the same contraction is the Lorentz force of §*The Coupled Limit* of *The Dirac Equation in the Non-Quantum Limit*, $q(\vec E+\vec v\times\vec B)$, obtained there from the gradient of the mechanical shell. On the variational side it is the curvature of the one-form, contracted with the flow — the same object, obtained from the action. **The two routes agree, and the agreement is that a gauge potential can only act through its curvature once the flow is written.** The potential's value is a reparameterisation of the angle and its gradient is the force; that sentence is the whole of the coupling, and the action states it as one shift and one exact two-form.

**The energy moves, and it moves canonically.** The temporal slot of the potential is imaginary, $A_t=i\,a_t$, and the temporal velocity is imaginary too, $R_t=i r'_t$, so their product is real and the shift of the one-form contributes a real term to the Legendre energy: $E=U$ becomes $E=U+\varrho^{2}\cosh\theta_{\mathrm{rap}}\,qa_t$ — the canonical energy, written $q\xi_{\mathrm{pot}}$ in the letters of *Relativistic Mechanics from the Dirac Wave*, in which the potential's temporal slot stands beside the mass. The energy the flow conserves is the mechanical one, $\Pi_t=\partial_{t'}S+q\xi_{\mathrm{pot}}$, and the difference is the same $qa_t$ that separates the two momenta. The charge has no mass, the energy has the mass and the potential's share, and the share is canonical.

### What the Coupling Still Cannot Do

It cannot make the anomalous moment appear. The rotor's bracket is a real vector part and the connection is central, so the coupled action has no slot for a term that rotates the spin independently of the boost; the shift adds nothing to the rotor term, and no reparameterisation of the angle can create one. It cannot change the polarisation law: the mass term's requirement that the direction be transverse to the frame's third axis is untouched by a shift of the phase's differential. And it does not resolve the constraint algebra: the primary constraint the free limit leaves open is left as it is by the coupled one, for the same reason — the coupling adds a curvature to the flow and no term to the vanishing momenta.

## What the Principle Adds and What It Relabels: By the Variational Route

*The order-zero conditions are momenta and not assumptions.* The mass shell and the polarisation are the vanishing of $p_r$, $p_{\theta_{\mathrm{rap}}}$ and $p_{\vec u_{\mathrm b}}$. A reader who wants to know why the frame is algebraic at leading order finds the answer in the Lagrangian's linearity, not in an argument about the field's slow variation.

*No multiplier is introduced by hand.* A first-order Lagrangian's degenerate momenta *are* the constraints, and the parent's section on Takabayasi's multipliers records this: the multipliers the spin-fluid literature introduces are the components of the one-form here, and nothing has to be added.

*The mass term's direction is the polarisation.* The one object that a naive reading would take as a free choice — the spin's axis — is fixed by the requirement that the mass bilinear not vanish.

*No discarded term and therefore no accuracy estimate.* There is nothing to size, so the variational route cannot say how good the limit is. The equation route's statement that the corrections are order $\epsilon$ has no variational counterpart here, and that is not a defect of the treatment: for a first-order equation there is no amplitude-curvature term whose size could be the measure.

*No quantum potential.* The corpus's other families discard one and could in principle recover it as a term of the action. Here it is absent by construction, and the statements the corpus makes about it in this family are statements about the iterated equation.

*The orbit of the parametrisation.* The first-order Lagrangian is degenerate, so the velocities are not determined by the momenta and the parametrisation has a freedom. Whether that freedom is the same as the symmetry group, and what it does to the limit's statements, is not settled in the corpus.
## Summary
The parent's Dirac action is a one-form plus a potential: every velocity enters linearly, three momenta vanish, and the Euler–Lagrange equations are $\Omega\dot q=\mathrm{d}U$ with a closed and degenerate two-form. The scale enters as $\varrho^{2}$ in both terms and never with its own derivative, so there is no kinetic term to delete.

The limit is therefore a reading and not a truncation: the vanishing momenta are the order-zero constraints — the mass shell and the polarisation of the frame — and the flow is the order-one transport of the density, the velocity and the spin. The algebraic frame of the equation-route companion is the vanishing of three momenta, and its three transport laws are the flow.

The mass term needs a fixed transverse direction, and the direction it needs is the frame's own third: the polarisation and the mass are one object, and the limit inherits both.

The price is exact: with no discarded term there is no accuracy estimate, and with a first-order action there is no quantum potential. The corpus's statements about the latter in this family are about the iterated equation, and the article says so instead of importing them.
## Summary of Notation
| Symbol | Meaning |
|---|---|
| $\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ | The polar word; defined where $N(\tilde\Xi)\neq0$ |
| $\varrho>0$, $\rho_{\mathrm{num}}=\varrho^{2}$ | The scale; the density |
| $\theta_{\mathrm{rap}}$, $\tilde u_{\mathrm b}$ | The boost's rapidity and axis |
| $\vec\omega_{\mathrm r}$, $\vec u_{\mathrm{rot}}$ | The rotor's body angular velocity and axis |
| $A_x(q)$ | The one-form whose components are the eight momenta |
| $U=\frac{1}{2\pi}k_m \varrho^{2}\mathcal V$ | The mass potential |
| $\mathcal V$ | The mass function of the frame, independent of $\varrho$ and $\theta_{\mathrm{pha}}$ |
| $i\vec v$ | The fixed direction, transverse to $\vec e_z$, that the mass term requires |
| $\Omega=\mathrm{d}A$ | The closed, degenerate two-form |
| $\epsilon=1/(2\pi\nu_{\Phi}L)$ | The parameter of the ordering |
## Further Reading
- [The Dirac Equation in the Non-Quantum Limit](the-dirac-equation-in-the-non-quantum-limit.html), the companion: the four brackets, the algebraic frame and the three transport laws.
- [Relativistic Mechanics from the Dirac Wave](relativistic-mechanics-from-the-dirac-wave.html), for the velocity's transport and the precession read from the wave.
- [The Non-Quantum Limit of the Biquaternion Model](the-non-quantum-limit-of-the-biquaternion-model.html), for the parameter and the difference between the limit and the approximation.
## Verification
Every occurrence of a velocity in the Lagrangian is linear: $\dot\theta_{\mathrm{pha}}$ enters once with the coefficient $\frac{1}{2\pi} \varrho^{2}\cosh\theta_{\mathrm{rap}}$, and $\vec\omega_{\mathrm r}$ enters once through $\vec u_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r}$ with the coefficient $-\frac{1}{2\pi} \varrho^{2}\sinh\theta_{\mathrm{rap}}$. **No velocity is squared and none appears twice**, so the Hessian vanishes and the momenta are the one-form's components.

The Lagrangian contains no $\dot \varrho$, no $\dot\theta_{\mathrm{rap}}$ and no rate of the boost's axis, so the three conjugate momenta vanish identically. The check is an inspection and it is exact.

The trace computation uses only $\tilde\Pi_{\mathrm{id},++}^{*}=\tilde\Pi_{\mathrm{id},++}$, cyclicity, and $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$, so it holds for every element and not only for the word.

For $\vec v\perp\vec e_z$ the value reverses and the bilinear is non-zero; for $\vec v\parallel\vec e_z$ it does not and the bilinear vanishes. Both cases were checked on the frame's own units.

No solution of the eight first-order equations was integrated, and the constraint analysis was not carried past the primary constraints. The claims are about structure and identities, and both were verified.
