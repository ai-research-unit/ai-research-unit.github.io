# __The Lagrangian and the Schrödinger Equation__

----> <a href="../articles_physics_simplified/the-lagrangian-and-the-schrodinger-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

*The Schrödinger Equation in Biquaternionic Form* writes the equation as

$$
i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi ,
\qquad
\Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^2_{r_k},
$$

with $\Xi$ a complex number at each point and $V$ real. The present article asks one question about it: which action has this equation as its Euler–Lagrange equation, and what do the symmetries of that action give?

**The answer is short, and it is the standard answer.** One action has the equation as its Euler–Lagrange equation, and it is the first-order action of a complex field multiplied by $2\pi$ in its normalisation. Its two symmetries give two currents: the density and the energy. Each of the three items is a computation rather than an assertion, and none of them needs the algebra.

**Two boundaries are stated first, because both are ways of overclaiming.** This is the action of the scalar equation in its own variables. The *polar* variational principle, in which a modulus and a phase are the variables, is the companion article *The Lagrangian and the Schrödinger Equation in Polar Variables*, and it is a change of variables of this action rather than a second action.

**Nothing here is new in the physics.** The action is the standard first-order action of a complex field. It predicts nothing the parent does not predict and solves nothing the parent does not solve. What it supplies is one compact statement, one derivation of the two currents, and a variational reading of why $i$ stands on the derivative.

**The two settings are distinguished from the first line.** There is a constant setting, in which the operator is a real number and the equation is an ordinary differential equation in $r'_t$, and an operator setting, in which the operator is $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ and the equation is a field equation. The action below is written in both, but every result about a solution is a result of the constant setting, and no result is transferred from one setting to the other.

**The formalism is that of the corpus's own two articles.** The action principle is the one of *The Non-Quantum Limit of the Action Principle and the Lagrangian*, and the notation is the parent's.

## Conventions

**The conventions are restated here so that every sign below is checkable from this page alone.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ is the central scalar imaginary, $i^{2}=-e_t$; $\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ is the centre. The field is central, so it is written $\Xi=\Xi\,e_t$ with $\Xi$ a complex number, and the scalar part of a central element is the element itself over $e_t$: $\mathrm{Sc}(\Xi e_t)=\Xi$. The asterisk is Hermitian conjugation, which on a central element is complex conjugation, and $\mathrm{Sc}$ is the coefficient of $e_t$.

**$\hbar$ is fixed by the corpus setting and it is not free.** With $h=1$, $\hbar=1/(2\pi)$, so $i\hbar=i/(2\pi)$ and $\hbar^{2}/2m=1/(8\pi^{2}m)$. Every coefficient below is one of these two numbers, and the two are what a reader must check a sign against.

**The variable is $r'_t=t'$ throughout.** Where a formula is more familiar in $t'$, the substitution $\mathrm{d}r'_t=\mathrm{d}t'$ is exact and is not repeated.

## The Action

**The action is one real functional of the field and its conjugate.**

$$
S[\Xi,\Xi^{\star}]=\int \mathrm{d}r'_t\;\mathrm{d}^{3}r\;\left[\frac{i}{4\pi}\left(\Xi^{\star}\,\partial_{r'_t}\Xi-(\partial_{r'_t}\Xi^{\star})\,\Xi\right)-\Xi^{\star}\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi\right],
$$

and after one integration by parts of the Laplacian it is

$$
S=\int \mathrm{d}r'_t\;\mathrm{d}^{3}r\;\left[\frac{i}{4\pi}\left(\Xi^{\star}\,\partial_{r'_t}\Xi-(\partial_{r'_t}\Xi^{\star})\,\Xi\right)-\frac{1}{8\pi^{2}m}\left\lvert\vec\nabla_\Phi\Xi\right\rvert^{2}-V\left\lvert\Xi\right\rvert^{2}\right].
$$

**The coupling in the action is the energy and not $2\pi$ times it.** The operator inside the parenthesis of the action, $-\frac{1}{8\pi^{2}m}\Delta_\Phi+V$, is $\hbar^{2}/2m$ times the Laplacian plus the potential: it is the energy. The operator inside the parenthesis of the equation, $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$, is $2\pi$ times it. The factor $2\pi$ appears between them and nowhere else, and a reader who puts the equation's operator into the action is off by $2\pi$ on every term.

**Four properties must be checked, and each is now a line rather than a page.** The kinetic density

$$
T=\frac{i}{4\pi}\left(\Xi^{\star}\,\partial\Xi-(\partial\Xi^{\star})\,\Xi\right)
$$

is real, because its conjugate is $\frac{-i}{4\pi}\left((\partial\Xi)^{\star}\Xi-\Xi^{\star}\partial\Xi\right)$ and the two terms are the same two numbers in the other order. The potential density $-(\frac{1}{8\pi^{2}m}\lvert\vec\nabla_\Phi\Xi\rvert^{2}+V\lvert\Xi\rvert^{2})$ is real because every factor in it is a modulus or a real coefficient. The sum of two real numbers is real, so the action is real. And the pairing on which the action is built is the ordinary one of a complex number with its conjugate, which is the form on which a real operator is self-adjoint.

**Nothing in the four checks needs the scalar part.** In the element-valued writing the four checks were four computations, because a product of elements is an element and only its scalar part is a number. On a central field the scalar part is the field, so the checks collapse: $\mathrm{Sc}(\Xi^{\star}\Xi)=\lvert\Xi\rvert^{2}$ and there is no residue to discard.

**The variation, and the one place the counting can go wrong.** Treat $\Xi$ and $\Xi^{\star}$ as independent, which is the standard device for a first-order action. Vary $\Xi^{\star}$ and hold $\Xi$ fixed. The kinetic term gives

$$
\frac{i}{4\pi}\int \mathrm{d}r'_t\;\left(\delta\Xi^{\star}\,\partial\Xi-(\partial\delta\Xi^{\star})\,\Xi\right)
=\frac{i}{2\pi}\int \mathrm{d}r'_t\;\delta\Xi^{\star}\,\partial\Xi-\left[\frac{i}{4\pi}\,\delta\Xi^{\star}\Xi\right]_{\mathrm{bdy}},
$$

where the integration by parts has doubled the first term and produced a boundary term that vanishes because $\delta\Xi^{\star}$ vanishes at both ends. The potential term gives $-\int\mathrm{d}r'_t\,\delta\Xi^{\star}\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi$. Collecting,

$$
\delta S=\int \mathrm{d}r'_t\;\delta\Xi^{\star}\left(\frac{i}{2\pi}\,\partial_{r'_t}\Xi-\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi\right),
$$

and the bracket vanishes. Multiplying by $2\pi$ and by $-i$,

$$
i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi ,
$$

which is the display of the introduction. **The chain is easy to check and easy to get wrong**: the coefficient $i/(4\pi)$ doubles to $i/(2\pi)$ under the integration by parts, and the factor $2\pi$ then turns the energy operator into the equation's operator. One multiplication by $2\pi$, one by $-i$, and nothing else.

**Why the variation of $\Xi$ is not needed.** Varying $\Xi$ and holding $\Xi^{\star}$ fixed gives the conjugate statement, whose vanishing is the conjugate of the equation. Since the action is real the two variations are conjugate and one of them carries the content. For a real trajectory, where $\delta\Xi^{\star}$ and $\delta\Xi$ are conjugate, the two halves combine into $\delta S=2\,\mathrm{Re}\int\mathrm{d}r'_t\,\delta\Xi^{\star}\,(\text{the bracket above})$, a form the polar companion uses because there the variables are real.

**Why the kinetic term is antisymmetrized.** The symmetric combination $\mathrm{Sc}(\Xi^{\star}\partial\Xi)=\Xi^{\star}\partial\Xi$ is complex. Its real part is a total derivative, $\mathrm{Re}(\Xi^{\star}\partial\Xi)=\tfrac12\partial\lvert\Xi\rvert^{2}$, and its imaginary part is the whole of the kinetic Lagrangian. The antisymmetrization keeps the imaginary part and discards the total derivative, which is the standard device in $\int\bigl[(i\frac{1}{4\pi})(\Xi^{\star}\dot\Xi-\dot\Xi^{\star}\Xi)-\Xi^{\star}\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+2\pi V\right)\Xi\bigr]$.

### The Two Settings

**The two settings are different equations, and the variational principle inherits the distinction.**

**The constant setting.** The coupling is a real number $E$, fixed, and it is the energy. The equation is $i\,\partial_{r'_t}\Xi=2\pi E\,\Xi$, so the operator is $2\pi E$ and the $2\pi$ is $\hbar^{-1}$; it is an ordinary differential equation in $r'_t$, the action is an integral over that one variable, and its Euler–Lagrange equation is the equation. The solution is the pure phase $\Xi(r'_t)=\Xi(0)\,e^{-2\pi iE r'_t}$, and along it the two currents of the next section are conserved. Everything in this article about solutions is about this setting.

**The operator setting.** The operator is $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ with $V$ real and $m$ the mass. The equation is the ordinary Schrödinger equation, a partial differential equation. The action is the same expression with the operator in the coupling and an integral over $r'_t$ and the three space coordinates, and its Euler–Lagrange equation is the same equation, now a field equation. Its solution is not a pure phase, and the closed form of the constant setting does not apply.

**No transfer.** A statement about the constant setting is not a statement about the operator setting. The conserved energy of the next section is a number in the first and a density in the second. The pure phase of the first has no counterpart in the second. The working out of the operator setting belongs to *The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case* and to the companion article's Madelung section.

## The Variation: One Functional, Not Two

**The two writings of the parent are not two actions.** There is one real functional, and the two writings are two readings of it.

**Reality forces the $i$ onto the derivative.** The kinetic density without the $i$,

$$
\frac{1}{4\pi}\left(\Xi^{\star}\,\partial\Xi-(\partial\Xi^{\star})\,\Xi\right)
=\frac{i}{2\pi}\,\mathrm{Im}\left(\Xi^{\star}\,\partial\Xi\right),
$$

is purely imaginary, so a real action needs the factor $i$ on the derivative. With the $i$ fixed there, the coupling must be a real operator, and a real operator is self-adjoint. **The variational principle therefore selects the observable writing as the one whose coupling is real, and it explains why: a real functional cannot carry an imaginary coupling.**

**The generator writing is the same functional.** Since $-i$ is central and squares to $-e_t$, the identity

$$
-\Xi^{\star}\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi
=-i\,\Xi^{\star}\left(-i\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\right)\Xi
$$

holds because $-i$ is central and the parenthesis is real, and the right-hand side is the same real term. Its variation gives

$$
\frac{i}{2\pi}\,\partial_{r'_t}\Xi-\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi=0
\qquad\Longleftrightarrow\qquad
\partial_{r'_t}\Xi=-2\pi i\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi ,
$$

and after multiplying the parenthesis by $2\pi$ the multiplier is $-i\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)$, which is the second writing. **So the second writing is available from the same action, and the only thing that changed is which factor of the coupling carries the $i$.**

**What would break it.** If $i$ were replaced by a root of $-e_t$ that is not central, the product $Z_{\mathrm{nc}}\,\partial_{r'_t}\Xi$ would not be central even for a central field, and the equation would no longer be an equation for a scalar. The kinetic term would vanish outright in the simplest case: for a central field $\Xi^{\star}\partial\Xi-(\partial\Xi^{\star})\Xi$ is a purely imaginary number times $e_t$, and a root with zero scalar part multiplies it to zero, so the action would lose its dynamics entirely.

## The Root Is Central Because the Field Is a Scalar

**The root is not selected by the action; it is selected before the action is written.** Left multiplication by an element $Z_{\mathrm{nc}}$ preserves the centre exactly when $Z_{\mathrm{nc}}$ is central. The proof is one line: for central $\Xi$, the product $Z_{\mathrm{nc}}\,\Xi$ has vector part $\Xi\,\vec Z$, which vanishes for every $\Xi$ exactly when $\vec Z=0$. So an equation of the form $\partial_{r'_t}\Xi=Z_{\mathrm{nc}}\,\Xi$ with a central field forces $Z_{\mathrm{nc}}$ to be central, whatever else is required of it.

**Among the central roots of $-e_t$ there are two.** The centre is $\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$, a copy of $\mathbb{C}$, so its roots of $-e_t$ are the roots of $-1$ in $\mathbb{C}$, which are $\pm i$. The two differ by the direction of the phase, and neither is preferred by the equation.

**The ladder of requirements still exists, and the scalar field sits above it.** For a field that carries a vector part the requirements are four and they are ordered: reality of the action needs only an anti-Hermitian root, the second writing needs $Z_{\mathrm{nc}}$ times the operator anti-Hermitian for the given operator, unitarity needs the same for every operator, and the phase symmetry needs $Z_{\mathrm{nc}}$ central. A non-central anti-Hermitian root buys the first and none of the others, and the counterexample with $\vec e_z$ and a Hermitian operator with vector part $\vec e_x$ separates the first row from the rest. **For a scalar field the fourth row is not a requirement but a premise**, because the field is central before the action is written, and the first three follow from it with no case analysis.

| requirement | what it needs of the root | what fails without it | status here |
|---|---|---|---|
| reality of the action | the root anti-Hermitian | the density is not real | satisfied by $\pm i$ |
| second writing | $Z_{\mathrm{nc}}$ times the operator anti-Hermitian | the generator writing need not exist | satisfied by $\pm i$ |
| unitarity of the flow | the same, for every operator | the norm is not preserved | satisfied by $\pm i$ |
| the field is a scalar | the root central | the product leaves the centre | a premise, not a requirement |

**The factorization is the honest statement of the article's result.** A non-central root would buy a real action and nothing else, and for a scalar field it would not even buy that, because the kinetic term collapses. That is why the action is written with $i$ and not with a general root, and the reason is a property of the algebra rather than a convention.

## The Constraint the First Order Imposes

**The density carries one time derivative, so the momentum is the field's own conjugate.** With $L=\frac{i}{4\pi}(\Xi^{\star}\partial_{r'_t}\Xi-(\partial_{r'_t}\Xi^{\star})\Xi)-\cdots$, differentiating with respect to the rate gives

$$
\pi=\frac{\partial L}{\partial(\partial_{r'_t}\Xi)}=\frac{i}{4\pi}\,\Xi^{\star},
$$

which is $i\hbar\,\Xi^{\star}/2$ at $\hbar=1/(2\pi)$: the standard conjugate momentum of a first-order action, and the factor $\tfrac12$ is the antisymmetrisation.

**The map cannot be inverted for a rate.** $\pi$ names $\Xi^{\star}$ and not $\partial_{r'_t}\Xi$, so the action imposes a primary constraint, and the bracket between the constraint and its partner does not vanish: the pair is second class. The consequence is stated and not used: the canonical structure of this action is the Dirac one, and its working out is not attempted here.

**What the constraint is a condition on is the display and not the data.** Reality forces the $i$ onto the derivative, and the self-adjointness of the coupling follows from that placement rather than from a restriction on the states. A reader who takes unitarity as a condition on admissible configurations has the implication backwards: the coefficients are constrained and the solution space is not.

**The section does not claim that the first-order pair is the whole of the canonical structure.** The claim is narrower: one primary constraint per real component, second class, arising from the first order and from no local symmetry.

## The Noether Currents

**Two symmetries of the action give two currents.** Each is computed, and the conservation is checked on solutions.

### The phase rotation

**Let $\Xi\mapsto e^{i2\pi\alpha_u}\Xi$ with $2\pi\alpha_u$ a real number.** Since $i$ is central the factor passes through the derivative, the kinetic density is unchanged, and the potential density is unchanged. The Lagrangian is invariant.

**The Noether charge is read off the derivative's coefficient.** With $\partial L/\partial(\partial\Xi)=\tfrac{i}{4\pi}\Xi^{\star}$ and $L$'s dependence on $\partial\Xi^{\star}$ equal to $-\tfrac{i}{4\pi}\Xi$, the charge for the variation $(\delta\Xi,\delta\Xi^{\star})=(i2\pi\alpha_u\Xi,-i2\pi\alpha_u\Xi^{\star})$ is

$$
Q=\frac{i}{4\pi}\Xi^{\star}(i2\pi\alpha_u\Xi)-\frac{i}{4\pi}\Xi(-i2\pi\alpha_u\Xi^{\star})
=-\alpha_u\left|\Xi\right|^{2},
$$

where the two terms are equal because $i^{2}=-e_t$ and the products commute. The sign is the orientation given to $2\pi\alpha_u$, and with the parameter and the constants absorbed into the normalisation the conserved quantity is

$$
N=\left|\Xi\right|^{2}=\mathrm{Sc}\left(\Xi^{\star}\Xi\right),
$$

and it is the density of the parent.

**Its conservation is one line from the equation and its conjugate.** The equation gives $\partial\Xi=-2\pi i\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$, and its conjugate gives $\partial\Xi^{\star}=2\pi i\,\Xi^{\star}\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)$, the operator being real and self-adjoint. Hence, for the constant setting,

$$
\partial N=\Xi^{\star}\,\partial\Xi+(\partial\Xi^{\star})\,\Xi
=-2\pi i\,\Xi^{\star}E\,\Xi+2\pi i\,\Xi^{\star}E\,\Xi=0 .
$$

**The factor of two is a count and it is now gone.** The element-valued writing had $\rho=2\,\mathrm{Sc}(\Xi^{\star}\Xi)=2\sum_{\imath}\lvert\Xi_{\imath}\rvert^{2}$, because it was summing the squares of eight real components. On one complex number the count is one, so $\rho=\lvert\Xi\rvert^{2}=N$: the charge and the density are the same object, and there is no normalisation to state twice. In the polar parametrisation $\Xi=\varrho e^{i\theta}$ this is $N=\varrho^{2}$, and the phase rotation leaves $\varrho$ alone, as it must.

### Time translation

**Let $r'_t\mapsto r'_t+\varepsilon$ and let the operator be constant**, which is the setting of the parent's constant case. The Lagrangian has no explicit dependence on $r'_t$, so the canonical energy is conserved, and it is

$$
\mathcal{E}=\frac{i}{4\pi}\Xi^{\star}\partial\Xi-\frac{i}{4\pi}(\partial\Xi^{\star})\Xi-\left(\frac{i}{4\pi}\left(\Xi^{\star}\partial\Xi-(\partial\Xi^{\star})\Xi\right)-\Xi^{\star}E\,\Xi\right)
=E\left|\Xi\right|^{2},
$$

the two kinetic pieces cancelling and the potential term surviving with its sign flipped. **There is no outer scalar part and no residue:** the four terms are numbers, and the cancellation is the cancellation of two equal numbers.

**Conservation is one line, and it is the same line as before.** With $\partial\Xi=-2\pi iE\,\Xi$,

$$
\partial\mathcal{E}=2\pi i\,\Xi^{\star}E^{2}\Xi-2\pi i\,\Xi^{\star}E^{2}\Xi=0 .
$$

**The conservation is a statement about the constant setting only.** It is the variational shadow of the constancy of the operator; in the operator setting the same computation gives the continuity equation of the local energy density, $\partial_{r'_t}\left(\Xi^{\star}\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi\right)+\vec\nabla_\Phi\cdot\vec j_{E}=0$, instead of one conserved number.

### The stress tensor, and the operator setting

**In the operator setting the action has a spatial density as well**, and the translations and rotations of space give the stress tensor as their Noether current. That computation belongs to *Stress–Energy, Conservation Laws and the Field Action in Biquaternionic Form*, and it is named here only to place it: it is the same construction applied to the spatial argument of the field, and its energy component reduces to $\Xi^{\star}(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V)\Xi$ above. Nothing of it is used or derived in this article.

### What is not here

**There is no spin current, and here the reason is stronger than in the older writing.** The Schrödinger equation of a scalar field has no spin because its field has no vector part to carry one: the bilinear that a spin density would be is $\Xi\Xi^{\star}=\lvert\Xi\rvert^{2}e_t$, a multiple of the identity, so no direction can be read from it. The rotor of the two-component articles is a different field's degree of freedom, and a "spin current" written here would transfer a geometry across cases. The Dirac spin current belongs to the polar article on the Dirac equation.

## What the Principle Adds and What It Relabels

**Adds.** A compact statement of the equation, one action and one variation. The two currents in one derivation. The variational reading of why $i$ stands on the derivative rather than in the coupling. And the variational status of the two settings, which the action makes explicit rather than implicit.

**Relabels.** No new prediction; the equation is the parent's. No new solution; the solution is the parent's pure phase. No new principle; the action is the standard first-order action of a complex field with a real self-adjoint symbol, and its reality and its Noether currents are the standard ones.

**The distinction that matters.** The variational principle is integral in form and local in content. It is a functional on the whole trajectory, and its Euler–Lagrange equation is a local differential equation; it is therefore not opposed to the local equation but equivalent to it, and it is richer in what it delivers, because a symmetry of the functional delivers a current that the equation alone does not name.

**One claim of the parent is sharpened.** The parent says the second writing is available because $i$ is central. The action says why the centrality is not a convenience: the kinetic term is purely imaginary, so a real functional needs $i$ on the derivative, and the coupling must then be real; the generator writing is the same real term with the $i$ moved in front. A root that is not central would make the kinetic term vanish, so the action does not merely prefer the central root, it cannot be written with another.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Open Questions

**The non-relativistic limit.** Whether the display is the precise non-relativistic limit of the biquaternionic Klein–Gordon equation, or only an independent equation with the same symbol, is not settled here. The passage is from a second-order equation with two branches to a first-order equation with one, and it is the subject of *The Klein–Gordon Equation in the Non-Quantum Limit*.

**The operator setting's canonical structure.** The stress tensor, the Dirac bracket of the constraint pair, and the energy continuity equation of the operator setting are named here and computed elsewhere. Nothing in this article depends on them.

**Quantisation.** The action is first-quantised. The functional integral, the generating functional and the perturbative expansion are the subject of their own articles and are not attempted here.

## Summary

**The action.** One real functional has the parent's equation as its Euler–Lagrange equation,

$$
S=\int \mathrm{d}r'_t\;\mathrm{d}^{3}r\;\left[\frac{i}{4\pi}\left(\Xi^{\star}\partial_{r'_t}\Xi-(\partial_{r'_t}\Xi^{\star})\Xi\right)-\Xi^{\star}\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi\right],
$$

with $\Xi$ a complex number and $V$ real. It is real because each term is real: the kinetic term is a difference of two conjugates and the coupling is a real self-adjoint operator.

**The variation.** $\delta S=\int\delta\Xi^{\star}\left(\frac{i}{2\pi}\partial\Xi-\left(-\frac{1}{8\pi^{2}m}\Delta_\Phi+V\right)\Xi\right)$, and its vanishing, multiplied by $2\pi$ and by $-i$, is $i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$. The $2\pi$ between the coupling and the equation is the whole of the arithmetic.

**The two writings.** One functional. Reality puts $i$ on the derivative and forces a real coupling; the generator writing is the same term with $i$ moved in front, and the centrality of $i$ is what makes the two readings coincide.

**The two currents.** The phase rotation gives $N=\lvert\Xi\rvert^{2}$, the parent's density. Time translation, in the constant setting, gives $\mathcal{E}=E\lvert\Xi\rvert^{2}$, the parent's energy. Each conservation is one line from the equation and its conjugate.

**The ledger.** The article adds a compact statement, one derivation of the two currents, and a variational reading of why $i$ stands on the derivative. It adds no prediction and no solution. The polar variational principle is the companion article, and it is a change of variables of this action.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | Central scalar imaginary, $i^{2}=-e_t$ |
| $\mathbb{B}_{C}$ | Centre, $\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ |
| $\Xi$ | The field: one complex number at each point, a central element |
| $m$, $V$ | Mass and real potential |
| $\Delta_\Phi$ | Spatial Laplacian, $\sum_{k}\partial^2_{r_k}$ |
| $\hbar$ | $1/(2\pi)$ at the corpus setting $h=1$ |
| $r'_t=t'$ | Material time; the variable of the constant setting |
| $E$ | the energy in the constant setting: a fixed real number; the operator is $2\pi E$ |
| $-\frac{1}{8\pi^{2}m}\Delta_\Phi+V$ | The energy operator; the coupling in the action |
| $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ | The equation's operator; $2\pi$ times the energy operator |
| $S$ | The action; $L$ its Lagrangian density |
| $\partial_{r'_t}$ | Derivative with respect to the material time |
| $\pi=\frac{i}{4\pi}\Xi^{\star}$ | Conjugate momentum; the primary constraint |
| $N=\lvert\Xi\rvert^{2}$ | Phase Noether charge, equal to the density $\rho$ |
| $\mathcal{E}=E\lvert\Xi\rvert^{2}$ | the energy in the constant setting; the time-translation charge |

## Further Reading

- [The Schrödinger Equation in Biquaternionic Form](the-schrodinger-equation-in-biquaternionic-form.html), for the equation, the scalar field, and the centrality of $i$.
- [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the modulus and phase variables and Madelung's pair.
- [Stress–Energy, Conservation Laws and the Field Action in Biquaternionic Form](stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.html), for the stress tensor named in the section on the Noether currents.
- [Noether's Theorem in Biquaternionic Form](noethers-theorem-in-biquaternionic-form.html), for the general statement of the construction used twice here.
- [The Non-Quantum Limit of the Action Principle and the Lagrangian](the-non-quantum-limit-of-the-action-principle-and-the-lagrangian.html), for the action and the Legendre transform in the non-quantum setting.
- [The Hydrogen Atom in Biquaternionic Form: The Non-Relativistic Case](the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case.html), for the operator setting.
- [The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html), for the second-order companion named in the open questions.
- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the standard action and the standard variation.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the first-order Schrödinger action and its antisymmetrisation.
- E. Noether, "Invariante Variationsprobleme," *Nachrichten der Gesellschaft der Wissenschaften zu Göttingen* (1918) 235–257, for the construction that produces the two currents.
- Takehiko Takabayasi, "Relativistic hydrodynamics of the Dirac matter," *Progress of Theoretical Physics Supplement* 4 (1957) 1–80, for the tensor formulation of the polar variational principle, which the companion article contrasts with the biquaternionic one.
