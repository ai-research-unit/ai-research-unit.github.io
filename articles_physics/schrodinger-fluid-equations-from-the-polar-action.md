# __Schrödinger Fluid Equations from the Polar Action: Continuity and Guidance as Two Euler–Lagrange Equations__

----> <a href="../articles_physics_simplified/schrodinger-fluid-equations-from-the-polar-action_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**Two routes lead to the same pair of fluid equations, and the difference between them is what an equation can see and what a functional can.** On the equation route the field equation is written first,

$$
i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi,\qquad \Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^2_{r_k},
$$

the polar substitution is made in it, and the real and imaginary parts are separated by hand. On the action route no equation is written: the functional is written, it is varied in each of its two coordinates, and the equations that come out are the fluid's. **The two routes must agree, and they do, because both are Madelung's.**

**The agreement is not the point; the assignment is.** The equation route produces one complex equation and the reader must decide which combination is continuity and which is guidance. The action route produces one equation per coordinate, and the identification is the coordinate's name: the phase's equation is continuity and the scale's is guidance.

**What this article used to carry, and now records as retired.** In the element-valued writing the word had four factors, eight real parameters, a boost, a rotor and an internal frame; the fluid's phase momentum was the charge density and not the proper density; four of the eight momenta vanished; and the fluid carried no spin. **All of that was a property of the element-valued carrier and none of it survives the migration.** The word is two factors, there is no frame, the phase momentum is the density, and one momentum vanishes rather than four. The sections that follow state the scalar case and name the retirement where the difference is instructive.

**The content that survives intact is the functional reading.** The gradient energy is a functional of the density, the quantum potential is its functional derivative, the stress is that functional's stress, and the fluid is of Korteweg type. **These are statements about a scalar field's density and they were never statements about the frame**, which is why they are the load-bearing part of this article after the migration.

**The strongest objection, stated before it is answered.** Madelung wrote this variational principle in 1927. For the scalar case the objection holds completely: the pair below is standard, cited, and claims nothing new. What the article does claim is the bookkeeping: each fluid equation is one coordinate's Euler–Lagrange equation and not a combination of components, and the count of coordinates is the count of equations.

## Conventions

**The conventions are restated so that every sign below is checkable from this page alone.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ is the central scalar imaginary; $^{\star}$ is the complex conjugate on the centre; $\mathrm{Sc}$ is the coefficient of $e_t$. The pairing is $\mathrm{Sc}(\cdot^{\star}\cdot)$. The word is

$$
\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}},\qquad \varrho>0,\qquad \theta_{\mathrm{pha}}\in(-\pi,\pi],
$$

two real parameters, and it is a bijection onto the non-zero complex numbers. **There is no second factor because there is nothing for a second factor to turn.**

**The densities are one density.** With $\rho=\varrho^{2}$ the density, the action variable is $S=\theta_{\mathrm{pha}}/(2\pi)$, defined modulo $1$. **The proper density and the charge density coincide**, and the parent's $2\,\mathrm{Sc}(\Xi^{\star}\Xi)=2\varrho^{2}$ is twice the density, the factor being the corpus's normalization of the norm.

**The action and the potential.** Time is $t'$ and the spatial derivative is $\vec\nabla_\Phi$; the potential is $V(\vec r)$, real. The quantum potential is

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{4\pi^{2}}\frac{\Delta_\Phi\varrho}{2m\varrho}.
$$

**The operator setting is the only setting this article uses, and the constant setting is named where a closed form is quoted.** Fluid equations are partial differential equations in space and time, so they need the spatial gradients; the closed forms of the polar companion are quoted only as checks.

## The Action in the Word

**The action is the Lagrangian companion's, cited and not re-derived.**

$$
S[\Xi,\Xi^{\star}]=\int\mathrm{d}t'\,\mathrm{d}^{3}x\;\Bigl[\frac{i}{4\pi}\bigl(\Xi^{\star}\partial_{t'}\Xi-(\partial_{t'}\Xi^{\star})\Xi\bigr)-\frac{1}{8\pi^{2}m}\sum_{k\in\{x,y,z\}}(\partial_{k}\Xi)^{\star}(\partial_{k}\Xi)-V\,\Xi^{\star}\Xi\Bigr].
$$

**The substitution is two lines.** With $\Xi=\varrho e^{i\theta}$ and $\theta=2\pi S$,

$$
\Xi^{\star}\partial_{t'}\Xi=\varrho\,\partial_{t'}\varrho+i\varrho^{2}\partial_{t'}\theta,
\qquad
(\partial_{k}\Xi)^{\star}(\partial_{k}\Xi)=(\partial_{k}\varrho)^{2}+\varrho^{2}(\partial_{k}\theta)^{2},
$$

so the antisymmetrised kinetic term is $\frac{i}{4\pi}(\varrho\dot\varrho-i\varrho^{2}\dot\theta-\varrho\dot\varrho-i\varrho^{2}\dot\theta)=\frac{1}{2\pi}\varrho^{2}\dot\theta$, and the action is Madelung's,

$$
\boxed{\;\mathcal L_{\mathrm{fl}}=-\rho\Bigl(\partial_{t'}S+\frac{(\vec\nabla_\Phi S)^{2}}{2m}+V\Bigr)-\frac{1}{8\pi^{2}m}(\vec\nabla_\Phi\varrho)^{2},\qquad \rho=\varrho^{2}.\;}
$$

**The cross term of the element-valued writing has no counterpart, and the reason is the absence of a vector part.** There the boost's rapidity multiplied the phase's rate and the rotor's angular velocity entered beside it; here the phase's rate is multiplied by $\varrho^{2}$ and nothing else, and the two gradients are the scale's and the phase's own. **A fluid of this kind has no internal degree of freedom to transport, and the action says so before any equation is varied.**

**The kinetic term's sign is checked and it is the one the parent fixes.** The phase's contribution is $-\rho\partial_{t'}S$ and the continuity equation below is $\partial_{t'}\rho+\vec\nabla_\Phi\cdot(\rho\vec v)=0$ with $\vec v=\vec\nabla_\Phi S/m$, which is the sign the parent's $2\pi$ convention gives. A reader who drops the $2\pi$ in $S=\theta/(2\pi)$ gets the same pair with $\theta$ in place of $S$ and the velocity doubled, which is the check.

## The Fluid-Variable Lagrangian, and What Its Gradient Term Is

**The boxed display is the whole of the fluid's action, and it is worth reading as a functional rather than as a formula.** Three statements follow from it, and each is a claim about the type of object the fluid is.

**The four terms, and the one that carries the quantum effect.** The terms are the phase's rate, the flow's kinetic energy, the external potential, and the density's gradient energy. **The coefficient of the last is fixed by the mass and by nothing else** : $\frac{1}{4\pi^{2}}/8m$ per unit of $(\vec\nabla_\Phi\rho)^{2}/\rho$, so the gradient term has no free coupling to adjust, which is why it is a property of the chart and not a term one might switch off. **Two absences matter as much as the four presences**: there is no term in $\dot\varrho$, so the density carries no kinetic energy of its own, and none in $\vec\nabla_\Phi\theta$ outside the square, so the flow's energy is fixed by the phase's gradient and not by a separate current.

**The quantum potential is the functional derivative of the gradient energy.** Write that term as the functional it is, using $\sum_k(\partial_k\varrho)^{2}=\tfrac14\sum_k(\partial_k\rho)^{2}/\rho$,

$$
\mathcal E_{\mathrm{gr}}[\rho]=+\frac{1}{32\pi^{2}m}\int\frac{\sum_k(\partial_k\rho)^{2}}{\rho},
\qquad
\frac{\delta\mathcal E_{\mathrm{gr}}}{\delta\rho}=\digamma_{\mathrm{qnt}},
$$

with $\digamma_{\mathrm{qnt}}=-\frac{\Delta_\Phi\varrho}{8\pi^{2}m\varrho}$ and the sign fixed by the minus the term carries in $\mathcal L_{\mathrm{fl}}$. *Proof.* Varying the integrand and integrating by parts once leaves $\int\delta\rho\bigl[-2\Delta_\Phi\rho/\rho+(\vec\nabla_\Phi\rho)^{2}/\rho^{2}\bigr]$, and with $\varrho^{2}=\rho$ that bracket is $-4\Delta_\Phi\varrho/\varrho$, so the variation is $-\frac{4}{32\pi^{2}m}\frac{\Delta_\Phi\varrho}{\varrho}=\digamma_{\mathrm{qnt}}$.

**Three readings follow, and none of them is a restatement.**

*The quantum potential is a chemical potential.* It is the change in the fluid's gradient energy when one particle is added at fixed volume: a property of the medium, computed from the medium, vanishing where the density is uniform. **A potential is given from outside and felt by a test particle; this is neither**, and calling it one is what makes it look mysterious.

*The quantum stress is that functional's stress, read as a pressure.* The identity $\sum_j\partial_j\sigma_{\mathrm{qnt},jk}=-\rho\,\partial_k \digamma_{\mathrm{qnt}}$ is, in this language, the statement that a functional of the density has a stress and that the force is its divergence: **a gradient energy exerts a pressure on itself.**

*The fluid is of Korteweg type and not of Euler type.* A Korteweg fluid's stress depends on the gradients of the density; an Euler fluid's does not. **The fourth term is exactly what makes the stress gradient-dependent**, so the fluid's type is fixed by the presence of that term and by nothing else.

**And the current a quantum potential cannot enter.** The mass current is $\partial\mathcal L_{\mathrm{fl}}/\partial(\vec\nabla_\Phi S)=-\rho\vec\nabla_\Phi S/m$, so **no term built from $\varrho$ alone can appear in it, however large**: the split is what differentiating with respect to one variable means, not a feature a different Lagrangian might avoid. It would take a term mixing $\vec\nabla_\Phi S$ with $\varrho$, and the box has none: the gradient term is free of $\vec\nabla_\Phi S$ and the bracket is free of $\varrho$ at fixed density. **Translation invariance sees both terms, so the quantum potential is a stress and not a flow.**

## The Osmotic Velocity, and the Quantum Potential in Its Square and Divergence

**A third velocity is read off the same scale, and the quantum potential is written in its square and its divergence.** With $\rho=\varrho^{2}$ the density and $\digamma_{\mathrm{osm}}=1/(4\pi m)$ — the set anchors on $h=1$, so the reduced action is $1/(2\pi)$ and $\digamma_{\mathrm{osm}}$ is that reduced action over twice the mass — the **osmotic velocity** is

$$
\vec v_{\mathrm{osm}}=\digamma_{\mathrm{osm}}\frac{\vec\nabla_\Phi\rho}{\rho}=\frac{1}{4\pi m}\vec\nabla_\Phi\ln\rho=\frac{1}{2\pi m}\frac{\vec\nabla_\Phi\varrho}{\varrho},
$$

the logarithmic gradient of the density: a velocity read from the amplitude alone.

**The identity.**

$$
\boxed{\;\digamma_{\mathrm{qnt}}=-\frac{m}{2}\Bigl(\lvert\vec v_{\mathrm{osm}}\rvert^{2}+2\digamma_{\mathrm{osm}}\,\vec\nabla_\Phi\cdot\vec v_{\mathrm{osm}}\Bigr).\;}
$$

*Proof.* With $\vec v_{\mathrm{osm}}=2\digamma_{\mathrm{osm}}\vec\nabla_\Phi\varrho/\varrho$, the square is $4\digamma_{\mathrm{osm}}^{2}(\vec\nabla_\Phi\varrho)^{2}/\varrho^{2}$ and the divergence is $2\digamma_{\mathrm{osm}}\bigl[\Delta_\Phi\varrho/\varrho-(\vec\nabla_\Phi\varrho)^{2}/\varrho^{2}\bigr]$, so the bracket is $4\digamma_{\mathrm{osm}}^{2}\Delta_\Phi\varrho/\varrho$; the factor $2m\digamma_{\mathrm{osm}}^{2}=1/(8\pi^{2}m)$ returns the quantum potential of the previous section.

**Checked numerically.** On $\rho=e^{-x^{2}}$ with $m=1$ in one space dimension:

| $x$ | $\digamma_{\mathrm{qnt}}$ | $-\frac{m}{2}\bigl(\lvert\vec v_{\mathrm{osm}}\rvert^{2}+2\digamma_{\mathrm{osm}}\,\partial_x v_{\mathrm{osm}}\bigr)$ |
| --- | --- | --- |
| $0.3$ | $1.152\,528\times10^{-2}$ | $1.152\,528\times10^{-2}$ |
| $0.7$ | $6.459\,225\times10^{-3}$ | $6.459\,225\times10^{-3}$ |
| $1.2$ | $-5.572\,665\times10^{-3}$ | $-5.572\,665\times10^{-3}$ |

The residuals are $0$, $2.6\times10^{-18}$ and $1.7\times10^{-18}$.

**What the identity is.** A rewriting of the same functional: the quantum potential of the previous section, in the square of a logarithmic gradient and its divergence. **No new field, no new equation, no ensemble and no free coefficient**: the diffusivity is fixed by the reduced action and the mass exactly as the gradient term's coefficient is, and the sign is the minus that term carries in $\mathcal L_{\mathrm{fl}}$. The two velocities are the pair's two velocities and do not replace one another: $\vec v_{\mathrm{osm}}$ is the amplitude's and is a gradient, $\vec v$ is the phase's and is a gradient, and $\digamma_{\mathrm{qnt}}$ is read from the first while the flow is read from the second.

**What it is not: a stochastic dynamics.** The name and the object are Nelson's: in stochastic mechanics the osmotic velocity is the half-difference of the forward and the backward drift of a diffusion with coefficient $\digamma_{\mathrm{osm}}=1/(4\pi m)$, and the quantum potential is the same combination of the square of that velocity and its divergence. The corpus's fluid has one deterministic flow $\vec v=\vec\nabla_\Phi S/m$, no Brownian process, no second drift, no ensemble of trajectories and no configuration space; **the osmotic velocity here is a third velocity read from the amplitude and not a stochastic drift.** A stochastic reading would have to import a Wiener process, an initial distribution over beables and the $3N$ coordinates to distribute them on, and none of the three is in $\mathbb{B}$ ([The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*).

**Where it leaves the reading.** With the identity stated, the fluid's quantum potential has a second unary name: the square-and-divergence combination of the osmotic velocity. Whether a dynamics built on a diffusion could be attached to it is a question about a reading of the corpus and not about this article.

## One Functional in Two Charts

**The descriptions of this layer are one functional written in two coordinate systems.** The element chart writes it in the field; the polar chart writes it in the scale and the phase, and the fluid chart is the polar chart in the letters a medium is described by, with $\rho=\varrho^{2}$ and $\vec v=\vec\nabla_\Phi S/m$. **Nothing is added or dropped in passing between them**, and the substitution above is the whole of the passage.

**Each chart is kept for what it alone shows.** The field chart makes the algebra's structure visible and makes the equation one line. The polar and fluid charts make the interpretation available, because density and velocity are what a medium is described by. **A claim that survives both is a claim about the object; a claim that survives one is a claim about a coordinate choice.**

**The chart fails where the phase is undefined.** At $\varrho=0$ the phase is undefined, so the velocity is undefined at a node. In the field chart that is a singularity of a change of variables; here it is a place where the phase's gradient does not exist. **The action does not fail there**, because it is a functional of a field that is perfectly regular at a node. So the two languages agree about where the description stops and disagree about nothing else.

## The Variation: The Phase Equation Is Continuity

**Varying $\theta_{\mathrm{pha}}$ is the cleanest of the two**, because the phase appears in the action only through its rate and its gradient. The action depends on $\partial_{t'}\theta_{\mathrm{pha}}$ and $\vec\nabla_\Phi\theta_{\mathrm{pha}}$ and on nothing else of the phase, so its Euler–Lagrange equation is a conservation law in the strict sense,

$$
\partial_{t'}\frac{\partial\mathcal L}{\partial(\partial_{t'}\theta_{\mathrm{pha}})}
+\sum_{k}\partial_{k}\frac{\partial\mathcal L}{\partial(\partial_{k}\theta_{\mathrm{pha}})}=0 .
$$

**The coefficient of the phase's rate is the density**, $-1/(2\pi)$ times $\rho$, and the coefficient of its gradient is the current. Written in $S=\theta/(2\pi)$ the equation is

$$
\partial_{t'}\rho+\vec\nabla_\Phi\cdot\bigl(\rho\vec v\bigr)=0,
\qquad
\vec v=\frac{\vec\nabla_\Phi S}{m},
$$

which is the continuity equation of [The Schrödinger Fluid](schrodinger-fluid-equations-from-the-polar-action.html) with the velocity as the phase gradient over the mass.

**Three statements about this equation, and each is a warrant.**

*It is one coordinate's equation and not a combination.* The equation route obtains continuity by multiplying the wave equation by $\Xi^{\star}$ and subtracting its conjugate, which is a construction on the equation. Here nothing is constructed: $\theta_{\mathrm{pha}}$ is a coordinate and its Euler–Lagrange equation is the conservation of its momentum. The two are the same equation, and the second says why it is a conservation law: because the action cannot see the phase itself, only its derivatives.

*It closes on its own.* The phase equation contains $\rho$ and $\vec v$ and no other object, so density and velocity are a closed pair. **That closure is what makes the fluid reading legitimate**, and it is a statement about the action's two coordinates and not about a truncation.

*The conserved object is the density.* In the element-valued writing the conserved object was the charge density $\varrho^{2}\cosh\theta_{\mathrm{rap}}$, which differed from $\varrho^{2}$ by the flow's Lorentz factor. **With a scalar field the two coincide**, the factor is $1$, and a reader who carried the old identification across would be multiplying by a $\gamma$ that no longer exists.

## The Variation: The Scale Equation Is the Guidance

**Varying $\varrho$ gives the second member of the pair.** The scale appears in the phase's coefficient and in the gradient energy, and its Euler–Lagrange equation is

$$
\partial_{t'}S+\frac{(\vec\nabla_\Phi S)^{2}}{2m}+V+\digamma_{\mathrm{qnt}}=0,
\qquad
\digamma_{\mathrm{qnt}}=-\frac{\Delta_\Phi\varrho}{8\pi^{2}m\varrho},
$$

which is the quantum Hamilton–Jacobi equation. **The derivation is one line and it is where the quantum potential comes from**: the gradient energy is quadratic in $\vec\nabla_\Phi\varrho$, so its variation produces a divergence, and the divergence divided by $\varrho$ is the quantum potential.

**The objection, and the answer.** A reader will object that a guidance equation obtained by varying a density is a density equation and not a guidance equation, because it contains no trajectory. The answer is that the guidance equation is the statement that the flow is the phase gradient, and that statement is the coefficient of the phase's rate once the scale's equation is used. The two equations are one Hamilton–Jacobi pair: the second fixes the velocity, the first transports the density along it.

**What the element-valued writing changed, and what it did not.** There the quantum potential kept the Laplacian, the frame entered only through the potential, and the pair closed only because the potential did not depend on the frame's gradients. **Here the potential is a function of position alone and the pair closes exactly**, which is a strict simplification and the reason this companion can be read as a two-field theory rather than as one with an appendix.

## The Constraint: One Vanishing Momentum

**The action is first order in the time derivative, and the Hessian is degenerate in one direction.** The word supplies two coordinates and only the phase's rate appears in the action: $p_{\varrho}=\partial\mathcal L/\partial\dot\varrho=0$ identically, while $p_{\theta_{\mathrm{pha}}}=-\rho/(2\pi)$. **One primary constraint, second class with the guidance equation that determines the scale.**

**Why this is a statement about the chart and not about the field.** A first-order action has one rate per coordinate at most, and the scale has none. The constraint is the price of writing the density as a coordinate when the action transports only the phase. The equation route meets the same fact as the statement that the wave equation is first order; the action route meets it as a degenerate Hessian.

**What the element-valued writing had, and what the count becomes.** There four of eight momenta vanished and the constraints were the frame's. **Here the count is one**, and the reduction is a measure of how much of that structure belonged to the carrier: four constraints needed a boost, a rotor and a boost axis to exist, and a scalar field has none of the three.

**What the fluid does with the constraint.** Nothing the pair does not already do: the scale's equation is its own determination, and a fluid reading that needed a Dirac bracket would be a reading of the constraint surface rather than of the field.

## The Viscosity Bar, and Why the Companion's Argument Does Not Transfer

**The spin-zero fluid bars a viscous term by an argument this rung does not have, and the difference is worth stating explicitly, because the argument is easy to carry one rung too far.**

**At the second-order rung the bar is structural**: the wave operator is second order and even in $\partial_{r'_t}$ with a real coefficient, so the equation is invariant under $r'_t\to-r'_t$ and under complex conjugation separately, while a viscous term is first order in time, odd under the reversal and of fixed sign. No such term can appear.

**Here the first-order term is the leading term.** The equation is first order in time by construction, and that is what makes the Hessian degenerate. Taken literally, the parity argument has nothing to say on this rung: it forbids the very term the equation is built from. **A reader who concludes "first order in time, therefore perhaps viscous" has drawn the wrong conclusion from a correct observation**, and a reader who concludes "the algebra bars viscosity at every rung" has transferred an argument that does not apply.

**What survives is reversibility, as an anti-linear involution.** The equation is invariant under $r'_t\to-r'_t$ together with $i\to-i$, that is under

$$
\mathcal{T}:\ \Xi(r'_t)\longmapsto \Xi^{\star}(-r'_t),
$$

with no separate invariance under either factor. The involution is **anti-linear**: it reverses time only by reversing the complex structure at the same time. A dissipative term is not invariant under $\mathcal{T}$, so the fluid is **inviscid**, but the bar is now a bar in the complex structure rather than in the order of the operator. **The check is one line**: the free equation's two terms have opposite parity under $\mathcal{T}$, and a term $\nu\Delta_\Phi\Xi$ with real $\nu$ has no parity to give.

**Why the correction matters.** The corpus elsewhere states the spin-zero bar as a property of the framework, and on this rung that sentence, read as a theorem about the algebra, would be false. **The correct statement is local to the rung**: the fluid is inviscid because its only reversible structure is anti-linear, not because a parity argument applies.

## What the First-Order Equation No Longer Has

**Three quantities disappear in passing from the second-order rung to this one, and each disappearance is a visible feature of the fluid rather than a loss to be repaired.**

| what the second-order equation supplies | what it does there | what its absence means here |
|---|---|---|
| the normalization that bounds the flow at $\lvert\vec v\rvert<1$ | puts a Lorentz factor into the inertia and the density | no factor and no bound: the density is the proper density, and the acceleration law carries the mass alone |
| the sign of the temporal slot of the current | two sheets, future- and past-directed, hence the antiparticle | one sheet; the density is a norm and cannot change sign |
| a dispersion constraint on the four-momentum | the mass shell | none: the Hamilton–Jacobi equation fixes the phase's rate and constrains nothing, and the mass enters only through the kinetic term |

**The reading, and the mistake it prevents.** Each row is a property of the **order of the equation** and not of the correspondence. The correspondence is the same at both rungs, a bijective word and a Korteweg stress that makes the fluid a classical medium, so a reader who takes the relativistic fluid's two sheets or its mass shell as features of the fluid-wave map will look for them here and conclude the map has failed. **It has not: those three were what the second derivative was doing.**

**The limits are deletions and not changes of kind.** The pressureless Euler equation is this fluid's $\vec\nabla_\Phi\rho\to0$ limit, the quantum stress carrying the factor $1/(4\pi^{2})$. Each step deletes one structure and none changes the kind of object being described.

## The Noether Currents: Density, Energy and No Spin

**Translation invariance** gives the stress, and its time–time component is the energy density. The canonical tensor is the fluid's, with the dust term $\rho m$ and the gradient energy contributing $-\frac{1}{8\pi^{2}m}\lvert\vec\nabla_\Phi\ln\varrho\rvert^{2}$ up to an improvement. **The improvement matters and the corpus's *Quantum Stress Tensor of the Biquaternion Scalar Field* owns it.**

**Phase invariance** gives the current, and the current is the one continuity conserves: the charge is the phase's conjugate momentum, $-\rho/(2\pi)$.

**There is no spin current, and here the reason is not a vanishing momentum but an absent coordinate.** In the element-valued writing the rotor was a coordinate whose momentum vanished, so no transport law and no conserved spin arose. **With a scalar field there is no rotor at all**: the word has two factors, and a fluid with no internal orientation has no spin dynamics by construction. **Recording both reasons matters, because the first was a statement about the action's degeneracy and the second is a statement about the field's carrier.**

## What the Alternative Route Adds and What It Relabels

**Adds.** The identification of each fluid equation with a coordinate rather than with a combination of components: continuity is the phase's equation and guidance is the scale's, and no recombination is possible. The statement that the pair closes on its own. And the location of the quantum potential: it is the scale's gradient energy, and nothing else reaches it.

**Does not add.** No new equation and no new solution. For the scalar case the pair is Madelung's and the article claims nothing there. **The element-valued article's frame equations, its four constraints and its charge-versus-proper density are retired with the carrier they belonged to.**

**Relabels.** The claim that the polar decomposition is a lens. Under the equation route the lens is a way of reading one equation; under the action route it is a set of coordinates whose equations are the fluid's. **The two statements are the same statement**, and the second makes the fluid's count visible before any equation is solved.

## Open Questions

**1. The reverse map and the other articles.** The word is bijective onto the non-zero complex numbers, so the reverse map is total on the field it is used for. Whether a corpus statement that took the Regular class as its domain survives that simplification is a question about the other articles and not about this one.

**2. The stress's improvement term.** The quantum stress is defined up to an improvement, and whether the fluid reading fixes the improvement by requiring the stress to be the variation of the gradient energy is open.

**3. The nodal set.** The action is regular at a node and the chart is not. Whether a fluid statement can be made node by node, and not only where the phase is defined, is open, and it is the same question as in the polar companion.

**4. The osmotic form and a stochastic reading.** The identity above is stated and is not a dynamics. Whether a diffusion on a configuration space can be built on it, and whether an imported stochastic dynamics would touch the corpus's frequency gap, is a question about a reading and not a statement of this article; the corpus's Born weight remains a pairing and not a frequency theorem.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The fluid pair and its flow line as beable are that reading; the continuity equation carries the density along the flow and the frequency statement is the empirical bridge the pair does not use. See [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Summary

**The result.** The polar action of the scalar Schrödinger field, varied in its two coordinates, gives the fluid pair as the coordinates' Euler–Lagrange equations: the phase's equation is continuity for the density, and the scale's equation is the guidance equation with Madelung's quantum potential.

**The functional reading.** The gradient energy is a functional of the density whose functional derivative is the quantum potential; its stress is the quantum stress; and the fluid is of Korteweg type with no adjustable coupling.

**The osmotic form.** The same quantum potential is $\digamma_{\mathrm{qnt}}=-\frac{m}{2}\bigl(\lvert\vec v_{\mathrm{osm}}\rvert^{2}+2\digamma_{\mathrm{osm}}\vec\nabla_\Phi\cdot\vec v_{\mathrm{osm}}\bigr)$ with $\vec v_{\mathrm{osm}}=\digamma_{\mathrm{osm}}\vec\nabla_\Phi\ln\rho$ and $\digamma_{\mathrm{osm}}=1/(4\pi m)$: an identity in the amplitude's logarithmic gradient and its divergence, not a stochastic dynamics.

**The retirement.** The eight-parameter word, the internal frame, the Lorentz factor in the density, the four vanishing momenta and the absent spin current were properties of the element-valued carrier. **One momentum vanishes here, the charge density is the density, and there is no rotor to carry a spin.**

**The route adds no equation and no solution.** It adds the assignment of each fluid equation to one coordinate and the exact statement of the two coordinates the fluid uses.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Xi=\varrho e^{i\theta_{\mathrm{pha}}}$ | the field; two real parameters |
| $\varrho>0$ | the scale |
| $\theta_{\mathrm{pha}}$ | the phase; $S=\theta_{\mathrm{pha}}/(2\pi)$ |
| $\rho=\varrho^{2}$ | the density; also the charge density |
| $\vec v=\vec\nabla_\Phi S/m$ | the flow's velocity |
| $\mathcal L_{\mathrm{fl}}$ | the fluid Lagrangian |
| $\digamma_{\mathrm{qnt}}=-\Delta_\Phi\varrho/(8\pi^{2}m\varrho)$ | the quantum potential |
| $\mathcal E_{\mathrm{gr}}[\rho]$ | the gradient-energy functional; $\delta\mathcal E_{\mathrm{gr}}/\delta\rho=\digamma_{\mathrm{qnt}}$ |
| $\digamma_{\mathrm{osm}}=1/(4\pi m)$ | the diffusivity of the osmotic form; the reduced action $1/(2\pi)$ over twice the mass |
| $\vec v_{\mathrm{osm}}=\digamma_{\mathrm{osm}}\vec\nabla_\Phi\ln\rho$ | the osmotic velocity, a third velocity read from the amplitude |
| $p_{\varrho}=0$ | the one primary constraint |
| $\mathcal{T}:\Xi\mapsto\Xi^{\star}(-r'_t)$ | the anti-linear time reversal that bars viscosity |

## Further Reading

- [The Schrödinger Fluid](schrodinger-fluid-equations-from-the-polar-action.html), for the equation-route derivation of the same pair.
- [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the polar chart whose two coordinates are varied here.
- [The Lagrangian and the Schrödinger Equation](the-lagrangian-and-the-schrodinger-equation.html), for the action that is substituted above.
- Erwin Madelung, "Quantentheorie in hydrodynamischer Form," *Zeitschrift für Physik* **40** (1927) 322–326, for the continuity equation and the Hamilton–Jacobi equation of a scalar wave and for their variational principle.
- Takehiko Takabayasi, "On the formulation of quantum mechanics associated with classical pictures," *Progress of Theoretical Physics* **8** (1952) 143–182, for the fluid reading of the pair.
- David Bohm, "A suggested interpretation of the quantum theory in terms of hidden variables," *Physical Review* **85** (1952) 166–193, for the quantum potential and the guidance equation.
- Peter R. Holland, *The Quantum Theory of Motion* (Cambridge University Press, 1993), for the variational derivation of the Madelung pair and its limits.
- Edward Nelson, "Derivation of the Schrödinger equation from Newtonian mechanics," *Physical Review* **150** (1966) 1079–1085, and *Quantum Fluctuations* (Princeton University Press, 1985), for the osmotic velocity and the diffusion whose drifts have it as half-difference.
- Detlef Dürr, Sheldon Goldstein and Nino Zanghì, "Quantum equilibrium and the origin of absolute uncertainty," *Journal of Statistical Physics* **67** (1992) 843–907, for equivariance and the typicality premise of the quantum-equilibrium reading.
