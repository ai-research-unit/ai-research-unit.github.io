# __The Lagrangian and the Pauli Equation__

----> <a href="../articles_physics_simplified/the-lagrangian-and-the-pauli-equation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction
The question. The Dirac action is the corpus's relativistic spin-$\tfrac12$ article. The Schrödinger action is its non-relativistic one. Between them sits the Pauli action, the non-relativistic theory of a spin-$\tfrac12$ particle with a magnetic moment, and the parent — *The Non-Relativistic Limit and the Pauli Equation* — states the equation. This article derives the action from the Dirac one and states what the derivation fixes.

The answer in three sentences. Expand the Dirac field about its rest phase, $\tilde\Xi=e^{-ik_m r'_t}\tilde\chi$, keep terms to first order in $1/m$ and eliminate the small component; what remains is the Schrödinger action with one addition, the term $(q/m)\vec S\cdot\vec B$ with $\vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$. The coefficient is not adjustable: it is the ratio of the spin current to the mass, both of which the Dirac kinetic term supplies. So the limit fixes $g=2$ exactly, and an action that treated $g$ as a free parameter would not be the limit of the Dirac action.

What this article is not. It is not a derivation of the anomalous moment, which needs the quantised theory; it is not a discussion of the fine structure, which is the next order; and it is not a replacement for the polar companion, which writes the same limit in the chart's variables. It is the element-form limit, with its error term stated.

## Conventions
The conventions are the Dirac and Schrödinger parents', and the limit is what makes them meet. The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; the field is one element $\tilde\Xi\in\mathbb{B}$; the covariant derivative is $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi iq\tilde A_\Phi$; $\nu_m=m$; the pairing is $\mathrm{Sc}(\cdot^{*}\cdot)$ and the measure $\mathrm{d}^{4}r$.

Two symbols are specific to the limit. The rest phase is $\exp(-ik_m r'_t)$, and the residual field $\tilde\chi$ is defined by $\tilde\Xi=e^{-ik_m r'_t}\tilde\chi$; it varies on the slow scale $r'_t$ and its time derivative is of order $1/m$ relative to the mass term. The spin direction is $\vec n_{\mathrm{rot}}$, the rotor's axis, and the spin vector is $\vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$. The magnetic field is the vector part of $\tilde F$, $\vec B=\mu\vec H$.
## The Action in Element Form
The result, then the two computations that give it.

$$
S_{\mathrm{Pauli}}=\int\mathrm{d}^{4}r\;\Bigl\{\mathrm{Sc}\bigl[\tilde\chi^{*}\bigl(i \frac{1}{2\pi}\,\partial_{r'_t}-qA_t\bigr)\tilde\chi\bigr]-\frac{1}{8\pi^{2}\nu_m}\mathrm{Sc}\bigl[(\tilde\nabla_{\mathrm{mech},\Phi}\tilde\chi)^{*}\tilde\nabla_{\mathrm{mech},\Phi}\tilde\chi\bigr]+\frac{q}{m}\,\vec S\cdot\vec B\Bigr\},
$$

with $\tilde\nabla_{\mathrm{mech},\Phi}=\tilde\nabla_\Phi-2\pi iq\vec A$ the mechanical gradient restricted to the spatial part, and $\vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$.

The first computation is the kinetic term. The cross term between the rest phase and the slow derivative is $-ik_m\mathrm{Sc}[\tilde\chi^{*}\partial_{r'_t}\tilde\chi]$, and the mass term contributes $+\nu_m^{2}\mathrm{Sc}[\tilde\chi^{*}\tilde\chi]$ up to the sign convention of the display. Together with the spatial gradient's $-\mathrm{Sc}[(\partial\tilde\chi)^{*}\partial\tilde\chi]$ and the factor $\frac{1}{4\pi^{2}}/2m$ obtained by dividing the sum by $2\nu_m$, this is the Schrödinger action of the corpus's parent.

The second computation is the moment. The spatial part of the covariant derivative does not commute with the fixed spin direction: it is a rotation of $\vec n_{\mathrm{rot}}$ as well as a translation of the field, and the commutator of two such derivatives is the field strength. Eliminating the small component at order $1/\nu_m$ therefore produces one term proportional to the spin and to $\vec B$, with the coefficient $\frac{1}{4\pi m}$ from the elimination and the factor $q$ from the two covariant derivatives. Multiplying by the density and reading off the coefficient of $\vec B$ gives $\vec\mu=\frac{q}{4\pi m}\vec n_{\mathrm{rot}}=2\frac{q}{2m}\vec S$: the moment with $g=2$.

Why no other term appears. The elimination is exact to the order kept, so any additional spin-field coupling would have to come from a term the Dirac action does not have. The Dirac action has one derivative and one mass, so it has one moment, and the limit inherits exactly one.

The pairing. Inherited, and the deletion is the check. The parent's Dirac pair is $\mathrm{Sc}(\cdot^{*}\cdot)$, and this article's action keeps the Hermitian time term and the Hermitian gradient term and adds the magnetic term $\tfrac{q}{m}\vec S\cdot\vec B$. All three are real: the first two because they are the parent's, the third because $\vec S$ and $\vec B$ are spatial vectors and their dot product is a real scalar.

The type of the coefficient. Two charges and a mass, all real. $q$, $m$, $\frac{1}{2\pi}$ are real numbers. The magnetic term's coefficient $q/m$ is real, and that is what makes the term's reality automatic rather than an accident of the truncation.

The selection rule. Declared. The fields are fixed external fields, not a potential free enough to have an inadmissible sector. What the article selects is the *term* — the magnetic one — and that selection is the truncation's, not the reality's.

**What reality does not buy. Reality does not give $g=2$.** The magnetic term is real for any coefficient; the value $g=2$ is the truncation's consequence and is the article's structural claim. A real action puts no constraint on the gyromagnetic ratio.

The expansion parameter is $1/m$, and the expansion is in the rest frame. Write $\tilde\Xi=e^{-ik_m r'_t}\tilde\chi$ and insert it into the Dirac action. The mass term cancels the rest phase's contribution exactly, and the derivative brings down $-ik_m$ plus $\partial_{r'_t}$, so each occurrence of $\partial_{r'_t}\tilde\Xi$ becomes $\bigl(-ik_m+\partial_{r'_t}\bigr)\tilde\chi$.

What is kept. Terms of order $\nu_m$ — the mass term and the cross term between $-ik_m$ and the slow derivative, which is the Schrödinger kinetic term after the cancellation. Terms of order one — the spatial gradients and the connection's spatial part. Terms of order $1/\nu_m$ — the second time derivative of $\tilde\chi$, which is the relativistic correction and is dropped.

What is dropped. Three things, and each is named because a limit that does not name its error is not a limit. The second time derivative of the residual field: order $1/m$. The negative-energy branch: it is not expanded, it is discarded, and its discarding is the content of "one particle". And the field's own back-reaction on the connection: the limit treats $\tilde A_\Phi$ as fixed, so it is a limit of the matter action at fixed field.

The bookkeeping, in one line. The two-component structure survives because the rest phase does not mix the chiral parts: the projection onto the large component is the projection onto the fixed spin direction, and the small component is eliminated by its own equation of motion rather than set to zero. That elimination is what produces the magnetic moment, and it is the computation of §*The Structural Consequence: $g=2$ Is Not a Parameter of the Limit*.

### The Limits and the Truncation’s Error

The error is of order $1/m$, and it is not uniform. The dropped second time derivative is $\frac{1}{8\pi^{2}m}\partial^{2}_{r'^{2}_{t}}\tilde\chi$ in energy units: small when the kinetic energy is small compared with $m$, and not small when it is not. So the limit is a low-energy limit, and its validity is a statement about the state and not about the equation.

The cost, in three items. The negative-energy branch is discarded, so the limit cannot describe pair creation. The field is fixed, so the limit cannot describe radiation. And the spin's dynamics is reduced to precession, so the limit cannot describe the spin current's transport. Each is a feature of the Dirac theory that the limit does not carry, and each is the subject of an article the corpus has.

What the limit reads, and what it does not. It reads the Dirac action's non-relativistic content as the Pauli action with $g=2$, and it reads the spin as the rotor's direction surviving the limit. It does not read the fine structure, the Darwin term or the spin-orbit coupling, which are the next order in the same expansion, and the corpus's parent article states them from the equation rather than from the action. That gap is real and it is the reason this article's displays stop at order $1/m$.

Why the truncation is stated rather than hidden. Because a reader can check the order: the dropped term is displayed above with its coefficient, and the claim that it is small is the claim that the state's energy is small. A limit whose error is not written is a claim, not a derivation.

## The Variation
Two variations, and neither is new. Varying $\tilde\chi^{*}$ gives the Pauli equation: the Schrödinger equation with the spin term added,

$$
i \frac{1}{2\pi}\,\partial_{r'_t}\tilde\chi=\Bigl[-\frac{1}{8\pi^{2}\nu_m}\bigl(\tilde\nabla_{\mathrm{mech},\Phi}\bigr)^{2}+qA_t-\frac{q}{m}\vec S\cdot\vec B\Bigr]\tilde\chi ,
$$

and varying $\tilde\chi$ gives its conjugate. The two are the parent's equations, with the last term the limit's addition.

The first-order structure is inherited. The action is first order in $\partial_{r'_t}\tilde\chi$, so the conjugate momentum is $\tilde\chi^{*}$ and no second time derivative appears. That is the same structure the Schrödinger article has, and the limit does not change it: the term that was dropped to obtain it is the one that would have made it second order.

The boundary term. The spatial integration by parts produces the usual surface term, killed by compact support, exactly as in the Schrödinger article. The spin term has no derivative and contributes none.

**What the variation does not give.** It does not give the connection's equation: the field is fixed in this limit, so the current computed below does not source anything here. The sourcing is the coupled article's subject and the field's own article's equation.

## The Constraints the Action Imposes: No Gauss Law, Because the Field Is Fixed

The connection does not vary in this limit, so no constraint arrives from it. That is the sharp difference from the electrodynamics article, where the variation of the same coupling produces the identity and the Gauss law. Here the field is a background: its equation is not taken, and the constraint content that would come from it is absent by construction.

The spinor's first-order form is a constraint pair. The density carries one time derivative, in $\mathrm{Sc}\bigl[\tilde\chi^{*}(i \frac{1}{2\pi}\partial_{r'_t}-qA_t)\tilde\chi\bigr]$, so the momentum conjugate to $\tilde\chi$ is its own adjoint multiplied by the coefficient, and the map from rate to momentum cannot be inverted. The bracket between the constraint and its partner does not vanish, so the canonical structure is a Dirac bracket, and the article notes it without building it.

What the action imposes is a coefficient and not a restriction. The $g=2$ strength is the ratio the spin term's coefficient bears to the kinetic one, read off the display. **A value is not a constraint**: it changes the equation and leaves the data free, and keeping the two apart is what makes the structural consequence's claim statable at all.

**What the section does not claim.** It does not build the bracket, and it does not assert that the spinor is unconstrained: the first-order pair is a constraint. It claims that no constraint comes from the field in this limit, and that the coefficient the limit fixes is not one.

## Foldy–Wouthuysen Is the Odd Part Divided by the Mass

**The transformation that decouples the small component is generated by the odd part of the energy.** Writing the Hamiltonian as the sum of an even part $E$ and an odd part $O$ — the grading the algebra already carries — the unitary $e^{\mathrm iS}$ that removes $O$ at first order has

$$
S=-\frac{\mathrm i\,O}{2m},
$$

so **the generator is the odd part divided by twice the mass**, and the Pauli equation is the first-order result of the decoupling. At each further order the same split is applied to the new odd part, which is why the expansion converges in powers of $1/m$ and not of a small velocity.

**The algebra's contribution is that even and odd are the two sectors of the graded structure.** The split is not an arrangement of Dirac matrices chosen for convenience; it is the parity decomposition the algebra possesses, and the generator is the odd part read through it. **The consequence for the limit is the one this article's structural claim needs**: the reduction is a sequence of exact similarity transformations truncated at a chosen order, not an approximation of a solution, and the error is the size of the first neglected odd term.

## The Structural Consequence: $g=2$ Is Not a Parameter of the Limit
**The claim.** The moment's coefficient is the ratio of the spin current to the mass current, and both come from the same Dirac kinetic term. So the limit cannot have a free $g$: it has $g=2$ or it is not the limit.

The hand check. The spin current of the Dirac companion is $\vec p_{\mathrm{spin}}=-\frac{1}{2\pi}\rho_{\mathrm{chg}}\beta\,\vec n_{\mathrm{rot}}$, whose non-relativistic value is $-\frac{1}{2\pi}\,\rho_{\mathrm{num}}\vec S/(\frac{1}{4\pi})\cdot\frac{1}{2}$ up to the chart's factors, and the mass current is $\rho_{\mathrm{num}}\vec v$. Their ratio is fixed by $\frac{1}{4\pi m}$ and by nothing else, because both are bilinears of the same field with the same normalisation. A factor $g$ would be an independent ratio, and no term in the Dirac action supplies one.

Why this matters. A non-relativistic action for a spinning particle is usually written with $g$ free, because a non-relativistic theory has no reason to fix it. Here the action is derived, and the derivation fixes it: the same elimination that produces the Schrödinger kinetic term produces the moment, and the two coefficients are tied. That tie is the article's structural result, and it is checkable by reading the two coefficients in the boxed display.

What it forbids. It forbids adding a term $\frac{g-2}{2}\frac{q}{m}\vec S\cdot\vec B$ to this action and calling the result a limit: the result would be a different theory, the one the corpus would need for an anomalous moment, and the corpus does not have the quantised theory that generates it.
## The Noether Currents
The current is the Schrödinger one, with the mechanical velocity. The global phase is a symmetry of the limit, and its current is

$$
\rho_{\mathrm{num}}=\mathrm{Sc}(\tilde\chi^{*}\tilde\chi),
\qquad
\vec j=\rho_{\mathrm{num}}\vec v,
\qquad
\vec v=\frac{\vec\nabla_\Phi S-q\vec A}{m},
$$

the parent's bilinear. The spin term contributes nothing to it: it is a function of $\vec B$ and of the spin direction, with no derivative of the field, so the phase rotation leaves it invariant and the Noether procedure does not see it.

The spin current. The spin is not transported as a separate current in this limit: the rotor's dynamics has been reduced to an algebraic dependence, and the spin precesses under the term $\frac{q}{m}\vec S\cdot\vec B$ without a conservation law of its own. That reduction is a property of the limit and not of the Dirac theory, where the spin current is a genuine current.

The stress. The energy density is the Schrödinger one plus the spin term's contribution, $-\frac{q}{m}\vec S\cdot\vec B$ with the sign of the display. Its positivity is not automatic: the spin term can be negative, and the bound is the parent's bound plus this term. That is the price of a limit: the relativistic energy was bounded below by the mass, and the non-relativistic one is bounded below by the mass only up to the magnetic term.

**The sign of the charge.** The charge's sign is $q$'s, as everywhere. The moment's sign is the product of $q$'s sign and the spin's orientation, and that product is the reason a spin-up electron and a spin-down electron have opposite magnetic moments.
## What the Principle Adds and What It Relabels
What it adds. A functional. The equation-level derivation expands the Dirac equation and reads $g=2$ off the result; the reader is asked to accept the coefficient because it came out of the algebra. The action route supplies something the equation route cannot: one object whose variation gives both the Schrödinger kinetic term and the magnetic term at once, so the coefficient is a property of a functional rather than of an expansion. That is the difference between deriving a number and displaying where it comes from.

What it relabels. The number is not new, and the article does not claim it is. The Dirac equation already fixes $g=2$, because the spin and the mass current descend from the same kinetic term; the action states that fact as one term instead of as a consequence of the algebra, and a statement of the same fact in a better place is a relabelling. The gain is in checkability: a reader can vary the displayed action and recover the coefficient, where in the equation route the coefficient is recovered by redoing the expansion.

**What it does not decide.** The rest frame. The expansion about $\tilde\Xi=e^{-ik_m r'_t}\tilde\chi$ is a choice of chart, and the action does not supply it; the limit exists only where that choice is made. The article therefore inherits a frame from its parent and cannot claim that the Pauli theory is frame-free. The same sentence applies to the phase: the elimination of the small component is a choice of representative in the limit and not a consequence of the action.

What it does not reach. The next order. Fine structure, the Darwin term and the spin-orbit coupling are all of order $1/m^{2}$, and an action written to order $1/m$ cannot produce them. That is a boundary of this article and not of the method: the same expansion carried one order further would give them, and the corpus's parent article states them from the equation instead.
## Summary
The Pauli action is the Dirac action in the rest frame, expanded to first order in $1/m$ with the small component eliminated. It is the Schrödinger action plus $\frac{q}{m}\vec S\cdot\vec B$, with $\vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$, and the coefficient is fixed at $g=2$ because the spin and mass currents come from the same kinetic term. The current is the Schrödinger one, the spin precesses without a current of its own, and the error is the dropped second time derivative, of order $1/m$.

$$
S_{\mathrm{Pauli}}=\int\mathrm{d}^{4}r\;\Bigl\{\mathrm{Sc}\bigl[\tilde\chi^{*}(i \frac{1}{2\pi}\partial_{r'_t}-qA_t)\tilde\chi\bigr]-\frac{1}{8\pi^{2}\nu_m}\mathrm{Sc}\bigl[(\tilde\nabla_{\mathrm{mech},\Phi}\tilde\chi)^{*}\tilde\nabla_{\mathrm{mech},\Phi}\tilde\chi\bigr]+\frac{q}{m}\vec S\cdot\vec B\Bigr\}.
$$
## Summary of Notation
| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_{\imath}^{2}=-e_t$ | Basis and its squares |
| $\tilde\Xi=e^{-ik_m r'_t}\tilde\chi$ | Rest-phase decomposition |
| $\tilde\chi$ | Residual (non-relativistic) field |
| $\nu_m=m$ | Mass wave number |
| $\tilde\nabla_{\mathrm{mech},\Phi}$ | Mechanical gradient, $\tilde\nabla_\Phi-2\pi iq\vec A$ |
| $\vec n_{\mathrm{rot}},\ \vec S=\frac{1}{4\pi}\vec n_{\mathrm{rot}}$ | Spin direction and spin vector |
| $\vec B=\mu\vec H$ | Magnetic induction |
| $g$ | Gyromagnetic ratio; the limit fixes $g=2$ |
| $\rho_{\mathrm{num}},\ \vec j$ | Density and current of the limit |
| $S,\ \mathcal{L}$ | Action and Lagrangian density |
## Further Reading
- *The Non-Relativistic Limit and the Pauli Equation*, the parent, for the equation and the fine-structure terms this action does not carry.
- *The Lagrangian and the Dirac Equation*, for the action this one limits.
- *The Lagrangian and the Schrödinger Equation*, for the action the limit lands on.
- *The Lagrangian and the Dirac Equation in the Non-Quantum Limit*, for the complementary limit, in which the spin is kept and the phase is removed.
- Paul Strange, *Relativistic Quantum Mechanics*, for the elimination of the small component and the $g=2$ result.
- James D. Bjorken and Sidney D. Drell, *Relativistic Quantum Mechanics*, for the Pauli equation's derivation and its error terms.
