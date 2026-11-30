# __The Lagrangian and the Spin-Half Fluid (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-spin-half-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the fluid's variables the spin-half kinetic term is one closed form, $\mathcal L_{\mathrm{kin}}=\frac{h}{2\pi}c\,\rho_{\mathrm{chg}}(\dot\theta_{\mathrm{pha}}-\beta\vec n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$, so the spin enters the action with weight $\beta=|\vec v|/c$ and a fluid at rest has no spin term at all — and the canonical table that follows is the article's centrepiece: the phase's momentum is $\frac{h}{2\pi}c\rho_{\mathrm{chg}}$, the spin's is $-\frac{h}{2\pi}c\rho_{\mathrm{chg}}\beta\vec n_{\mathrm{rot}}$, and the density's and the velocity's are zero identically.

**Symbols:** $\varrho$ the scale; $\theta_{\mathrm{pha}}$ the phase; $\theta_{\mathrm{rpd}}$ the rapidity; $\tilde u_{\mathrm r}$ the rotor; $\vec\omega_{\mathrm r}$ the rotor's body angular velocity; $\vec n_{\mathrm{rot}}$ the boost axis carried into the body frame; $\rho_{\mathrm{chg}}=\varrho^2\cosh\theta_{\mathrm{rpd}}$ the charge density; $\beta=\tanh\theta_{\mathrm{rpd}}$; $p_{\theta_{\mathrm{pha}}}$ and $\vec p_{\mathrm{spin}}$ the phase and spin momenta; $p_\varrho,p_{\theta_{\mathrm{rpd}}},p_{u_{\mathrm b}}$ the vanishing momenta; $\xi_{\mathrm{pot}}$ the constraints.

## The Load-Bearing Ideas

### 1. The kinetic term is a charge density times a bracket of two rates

Substituting the complete polar decomposition into $\frac{hc}{4\pi}\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\nabla_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\nabla_\Phi\tilde\Xi_R]$ and keeping the temporal slots gives $\mathcal L_{\mathrm{kin}}=\frac{h}{2\pi}c\,\varrho^2(\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\vec n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$; factoring out $\varrho^2\cosh\theta_{\mathrm{rpd}}=\rho_{\mathrm{chg}}$ and using $\sinh\theta_{\mathrm{rpd}}/\cosh\theta_{\mathrm{rpd}}=\beta$ gives the fluid form.

The bracket is a difference of two rates: the phase's, which every fluid of the block carries, and the spin's, the rotor's angular velocity resolved along the boost axis as seen from the body frame. At rest the bracket collapses to the phase's rate and the spin leaves the kinetic term — not an approximation and not a choice of representative, since $\sinh\theta_{\mathrm{rpd}}=0$ at $\theta_{\mathrm{rpd}}=0$, so the second term vanishes identically for every rotor angle and every rotor rate.

The sign of the second term is the frame's: it is negative, so the spin's contribution opposes the phase's — the same relationship the polar companion records when it notes that the Schrödinger and Dirac kinetic terms have the same shape and opposite signs.

### 2. The canonical table

| momentum | value | fluid reading |
|---|---|---|
| $p_{\theta_{\mathrm{pha}}}$ | $\frac{h}{2\pi}c\varrho^2\cosh\theta_{\mathrm{rpd}}=\frac{h}{2\pi}c\rho_{\mathrm{chg}}$ | the charge density; the phase is canonical in every frame |
| $\vec p_{\mathrm{spin}}$ | $-\frac{h}{2\pi}c\varrho^2\sinh\theta_{\mathrm{rpd}}\vec n_{\mathrm{rot}}=-\frac{h}{2\pi}c\rho_{\mathrm{chg}}\beta\vec n_{\mathrm{rot}}$ | the charge density times $\beta$, along the boost axis in the body frame |
| $p_{\theta_{\mathrm{rpd}}}$ | $0$ | the rapidity is not canonical |
| $p_{u_{\mathrm b}}$ | $0$ | the velocity's direction is not canonical |
| $p_\varrho$ | $0$ | the density is not canonical |

Each row is an identity rather than a sample. The middle row is the one the block's articles could not state: $\vec p_{\mathrm{spin}}$ is a closed form and not a projector — a vector of magnitude $\frac{h}{2\pi}c\rho_{\mathrm{chg}}\beta$ along $\vec n_{\mathrm{rot}}$ — so the canonical spin is locked to the flow's axis and magnitude. The lock the block states is a lock of magnitudes and does not identify the two directions; the spin-velocity-locking companion constrains the rapidity against the spin angle separately.

The four zeros are the scalar rung's statement extended: there the density and the velocity are not canonical and nothing else is, while here the phase and the spin are canonical and the other two are not. The qualification belongs to the table: at $\theta_{\mathrm{rpd}}=0$ the spin's momentum vanishes with the other two and the table has one non-zero row — the phase and the spin are not unconditional.

### 3. The variation, and where the non-closure lives

The action is first order in two of the five coordinates: the kinetic term carries $\dot\theta_{\mathrm{pha}}$ and the rotor's body angular velocity and no other rate, so the two canonical coordinates give the fluid's equations and the other three give constraints. There is no boundary term: a first-order action has nothing to integrate by parts, and the only surface contribution would come from spatial gradient terms, which vanish for a variation of compact support.

What the variation cannot give is the pressure, because the action has no term in $\rho_{\mathrm{num}}$ alone apart from the mass term; a fluid with an equation of state needs one, and that absence is the article's declaration rather than a defect of the calculation.

The four vanishing momenta are four primary constraints and they are second class — the polar companion's computation, whose content the fluid chart states: $\xi_{\mathrm{pot},1}=p_r$, $\xi_{\mathrm{pot},2}=p_{\theta_{\mathrm{rpd}}}$, $\xi_{\mathrm{pot},3,4}=p_{u_{\mathrm b}}$ vanish on every configuration. The block's non-closure is a property of that bracket and not of the equations: the fluid's four brackets do not close, because the algebra of the flow's derivatives produces terms the brackets do not contain. What the article does not claim is that the bracket closes; the polar companion lists closure as an open question and states it as finite and explicit — the one-form is known, the constraints are known, and what remains is the bracket.

The counting is where the two rungs differ: at the first-order rung there are no constraints and the Dirac bracket is the Poisson bracket; at the scalar relativistic rung there are none either; here there are four, and they are the price of writing the velocity as a coordinate.

### 4. The mass is the one term the fluid's data do not determine

The element-form mass bilinear vanishes on the frame's parts, because the two chiral parts sit in complementary right ideals, $\Pi_+\Pi_-=0$, and $\mathrm{Sc}$ is cyclic; it returns only when it carries a declared unit direction. So the spin-half fluid's action is not a functional of the density, the frame and the spin alone: it is a functional of those and of one declared direction, and the direction is not one of the triple's data.

The comparison with Takabayasi is why this matters: his mass term needs no declaration because his seventh quantity is an internal angle and the mass is a function of it. What follows is a statement of scope and not a resolution: the action is the corpus's, with the declaration, and every canonical statement here is independent of it — the kinetic term and the table do not contain the mass term at all.

### 5. The currents, and what the particle setting cannot see

Translation invariance gives the stress, the phase's shift gives the current, and the frame's rotation gives the spin current; in the particle setting the first two are the block's and the third is the fluid's own object.

What the particle setting cannot see is the vorticity, and the reason is structural: the block's central result is that the spin-half fluid's vorticity is the antisymmetrised gradient of the frame, a spatial derivative, and the closed form above has no spatial derivative anywhere — the only derivative in it is the temporal one. So the operator setting's action must contain the frame's spatial gradients, and its structure is fixed by what the block already knows; this article does not compute those terms.

In the fluid reading the spin has a current whose divergence is a torque, and the torque makes the frame's equation a balance law rather than a transport: the polarisation rotates because a torque acts on it, built from the density's gradient and the velocity's gradient. The fluid reading also supplies the trace: the stress's trace is the pressure, and this is where pressure and energy density are related, which the element reading's stress does not say.

What the fluid reading does not add: no new solution and no new equation — every fluid equation is the element equation with one term renamed — and the article is explicit that naming is the whole of its contribution. Where the reading stops: at the node, where the velocity is undefined and the torque with it, the spin fluid sharing the scalar fluid's exception.

The honest boundary: the article states the closed form of the particle setting, the canonical table, the location of the non-closure, and the structure the operator setting must have — not the full field-theoretic Lagrangian. And it adds no thermodynamics.

## Five-Sentence Summary

1. The kinetic term is a charge density times the difference of the phase's rate and the spin's rate weighted by $\beta=|\vec v|/c$, so a rest frame has no spin dynamics.
2. The canonical table gives $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\rho_{\mathrm{chg}}$ and $\vec p_{\mathrm{spin}}=-\frac{h}{2\pi}c\rho_{\mathrm{chg}}\beta\vec n_{\mathrm{rot}}$, with $p_\varrho$, $p_{\theta_{\mathrm{rpd}}}$ and $p_{u_{\mathrm b}}$ vanishing identically.
3. Four second-class primary constraints follow, the bracket of the block does not close, and the article narrows that open question rather than answering it.
4. The mass term is not determined by the fluid's data and needs a declared direction, so the action is not a functional of the triple alone.
5. The particle setting cannot see the vorticity, because the closed form has no spatial derivative, so the operator setting must carry the frame's gradients.

## One-Sentence Version

The spin-half fluid's action is the charge density times a bracket of the phase's rate and the spin's rate of weight $\beta$, which makes the phase and the spin the only canonical variables, leaves four second-class constraints and an open bracket, and leaves the mass needing a declared direction the fluid's data do not supply.

## What This Simplification Omits

- The conventions section, the position-in-the-block remarks, the detailed comparison with Takabayasi, the two sections on what the principle adds and relabels beyond the summary given, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the substitution and the fluid form of the kinetic term; the bracket reading; the rest-frame vanishing; the sign; the five-row canonical table with every value; the closed-form spin momentum and its lock; the four zeros; the rest-frame qualification; the first-order variation and the absent boundary term; the missing pressure; the four constraints and the non-closure with its explicit open status; the rung counting; the mass vanishing with $\Pi_+\Pi_-=0$ and the declared direction; the Takabayasi comparison; the independence of the canonical statements from the mass; the three currents; the vorticity absence and its structural reason; the torque and trace gains; the no-new-equation and node limits; and the honest boundary including the absence of thermodynamics.
