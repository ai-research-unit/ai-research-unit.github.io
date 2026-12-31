# __The Non-Uniqueness of the Spin-Half Fluid (simplified)__

----> <a href="../articles_physics/the-non-uniqueness-of-the-spin-half-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The polar word is a section of a map and not the map, and "the spin-half fluid" is three choices made on top of it — the density normalisation, the Gordon split of the current into transport and spin parts, and a subsidiary condition for the spin's transport — each independent, each constrained, and none of them fixed by the algebra: one field therefore admits one spin fluid per choice of the three, while the sign $\varepsilon$ that looks like a fourth choice is derived.

## The Load-Bearing Ideas

### 1. The map is injective on its ranges, and its fibres cost the fluid nothing

$$
(\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{rap}},\vec u_{\mathrm{b}},\theta_{\mathrm{rot}},\vec u_{\mathrm r})\longmapsto\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r},
$$

with $\varrho>0$, $-\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2}$, $\theta_{\mathrm{rap}}\ge0$ (unit axis $\vec u_{\mathrm{b}}$) and $\theta_{\mathrm{rot}}\in[0,2\pi]$ (unit axis $\vec u_{\mathrm r}$). The count is $1+1+3+3=8$ against eight real components, so the spaces have equal dimension — necessary for a bijection and not sufficient; what makes it one is the ranges together with the polar decomposition's uniqueness theorem, and the two degenerate loci are where the ranges have to work.

At $\theta_{\mathrm{rap}}=0$ the boost axis is free, since the boost is $\cosh0\,e_t+i\sinh0\,\vec u_{\mathrm{b}}=e_t$ for every $\vec u_{\mathrm{b}}$: a whole circle of parameter choices returns one element, and the velocity, $-1$ times the inverse square of that boost, is the same for all of them. At $\theta_{\mathrm{rot}}=0$ the rotor axis is free, since the rotor is $e_t$ and the spin direction is $\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}=\vec e_z$ for every axis — checked on two axes, $\vec u_{\mathrm r}=\vec e_x$ and $\vec u_{\mathrm r}=\vec e_y$, giving $(0,0,1)$ in both cases to every printed digit. So the word is a section of a bundle whose fibres are circles at two loci, and the fluid variables are constant on the fibres: the parameters that are free are exactly those no bilinear reads.

The ranges do real work. With $\varrho$ allowed negative, $(-\varrho)e^{i(\theta_{\mathrm{pha}}+\pi)}=\varrho e^{i\theta_{\mathrm{pha}}}$; checked numerically, the two parameter sets give elements differing by $3.55\times10^{-16}$ in every component — the floating-point zero. The range $\varrho>0$ removes exactly this identification, and $-\tfrac{\pi}{2}<\theta_{\mathrm{pha}}\le\tfrac{\pi}{2}$ removes the corresponding half-turn shift. A formulation allowing a signed amplitude would carry a discrete label, an element and its negative, and would have to say which it meant; the corpus's choice puts that label into the sign of the Hermitian norm instead.

### 2. First choice: the density

Three names for densities are in use, carrying two distinct numbers:

| density | value | what it is |
|---|---|---|
| marker density | $\rho_{\mathrm{num}}=\varrho^{2}$ | the scale squared; nothing conserves it on its own |
| charge density | $\gamma\rho_{\mathrm{num}}$ | the temporal slot of the current, $J_{0}$; conserved by the transport equation |
| Hermitian norm | $\gamma\rho_{\mathrm{num}}$ | the form $\langle\tilde\Xi\rangle_{*}$; a scalar under the algebra's conjugations, equal to the charge density |

The last two coincide as numbers on every element of the word ($\langle\tilde\Xi\rangle_{*}=\gamma\rho_{\mathrm{num}}$), so no computation distinguishes them; what differs is the object's type — a component of a four-vector against a form on the algebra. The choice that moves a number is the first: $\rho_{\mathrm{num}}$ against $\gamma\rho_{\mathrm{num}}$, the factor being the motion's time dilation. And it is forced by what one wants conserved, not by taste: for the scalar fluid the conserved density is $\gamma\rho_{\mathrm{num}}$ and not $\rho_{\mathrm{num}}$ — the transport equation is a continuity equation for the former and for nothing else, while the marker density obeys a different equation carrying the time dilation. So a fluid whose density is the marker density has no continuity equation; one whose density is the charge density has one. The same field supports two fluids that differ in what their density means — same velocities, same streamlines, different density that flows, and the difference is invisible in the word.

### 3. The velocity too is read from one of two factors

For the spinor case the velocity is $\tilde V_{\Phi}=i\tilde U_{\Psi,\mathrm{b}}^{-2}$, the boost's own four-velocity; for the scalar case the boost collapses to $e_t$ and the physical velocity is $\tilde P_{\Phi}/m=\tilde\nabla_{\Phi}S/m$. The two are the same four-vector on shell, and are defined on different data — the boost's from the frame, the phase gradient's from the action — with the field equation tying them; off shell they are independent, so a fluid built on one is not the same object as a fluid built on the other. The word carries both objects (the boost is a factor, the phase is a factor), and identifying one with "the velocity" is the reading's step, taken differently in the two cases.

### 4. Second choice: the Gordon split, defined up to a total divergence

$$
J_{\Phi,\imath}=\frac{\rho_{\mathrm{num}}}{m}P_{\Phi,\imath}+\frac{1}{2\pi\nu_{m}}\partial_{\jmath}\bigl(\bar{\tilde\Xi}\Sigma_{\imath\jmath}\tilde\Xi\bigr).
$$

The freedom is the freedom to move a curl from one term to the other: adding $\sum_{\jmath}\partial_{\jmath}A_{\imath\jmath}$ to the first term with $A$ antisymmetric and subtracting it from the second leaves the current unchanged, and different choices of $A$ give different convection momenta and different spin currents with the same $J_{\Phi}$. The complete polar decomposition makes one choice and calls it the frame: with $P_{\Phi}=m\tilde V_{\Phi}$ and density $\rho_{\mathrm{num}}$, the convection term is the word's current and the spin term is the remainder — a definite split, the corpus's, but not the only one. What the freedom cannot touch is the total angular momentum: the improvement moves the spin's contribution between the orbital and intrinsic parts and leaves the sum fixed (the Belinfante statement), which is why the corpus's separation by construction is a simplification rather than a loss.

### 5. Third choice: a subsidiary condition, because the equation does not transport the spin

The field equation does not fix the spin's transport; in the algebra that is the non-closure of the four brackets — four derivative terms of four types constrained jointly and none fixed. Every formulation closes the system by adding a condition. Takabayasi's closure is a condition on the curl of the momentum: his second subsidiary condition fixes $\partial_{\imath}\nu_{\jmath}-\partial_{\jmath}\nu_{\imath}$ in terms of velocity, spin and field strength, making the system self-contained and determining $\nu_{\imath}$ up to a gradient. Other closures are conditions on the spin's transport: a Frenkel-type condition fixes the spin's time component, a Weyssenhoff-type condition its relation to the velocity differently; each gives a different spin evolution and the same density and current evolution at the level of the conservation laws. Two fluids with different subsidiary conditions are two solutions of the same field in different variables — agreeing on $\rho_{\mathrm{num}}$ and $J_{\Phi}$, disagreeing on how the spin is transported — and it is the choice the corpus leaves most open: no article derives which condition the biquaternion Dirac equation prefers.

The spin itself has two candidate carriers: the rotor supplies the direction $\vec s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$; the axial bilinear supplies the same direction with a different normalisation; the tensor bilinear $\bar{\tilde\Xi}\Sigma_{\imath\jmath}\tilde\Xi$ supplies an antisymmetric pair. A direction and a pair are not the same data until the flow is chosen — the pair has six components, and contracted with the flow three, which are the direction — so the carriers agree once the flow is fixed, and the choice between them is a choice of which object the transport equation is written for. This is where the tensor formulations differ among themselves, and the corpus has not compared them term by term.

### 6. The discrete sign is not a fourth choice

$$
\varepsilon=\cosh\frac{\theta_{\mathrm{rap}}}{2}\cos\frac{\theta_{\mathrm{rot}}}{2}-i\,\kappa\sinh\frac{\theta_{\mathrm{rap}}}{2}\sin\frac{\theta_{\mathrm{rot}}}{2},\qquad\kappa=\vec u_{\mathrm{b}}\cdot\vec u_{\mathrm r},
$$

is a function of four parameters: complex off the orthogonal locus, vanishing at a rotor angle of a half turn with orthogonal axes, and $\pm1$ exactly on the degenerate stratum. The branch label has moved. In the standard spinor treatment the sign of the energy is a label carried outside the spinor and chosen by the representation; here the amplitude is positive and the phase's range is a half turn, so the sign has no separate slot — it appears as the sign of the scalar part relative to the modulus, which is $\varepsilon$. Consequence: the word cannot be continued through $\varepsilon=0$ by a relabelling, since a signed amplitude would pass through zero and change sign while this one has $\varrho>0$ and a modulus that never vanishes on the N-Regular set, so $\varepsilon$ has no zero to cross; it changes only where it is complex, and there it is not a sign. So the count is three choices and not four.

### 7. What the algebra fixes and what the reading chooses

The algebra fixes the values at a point: the element, hence the current, spin direction, density and phase up to the fibres. The reading chooses the normalisation, the split and the closure, each constrained — the normalisation must conserve something, the split must reproduce the current, the closure must be compatible with the field equation — so the freedom is a freedom of parametrisation inside a constraint, not a licence.

The closure is the choice of a section, and the need for one is general for a fluid with an orientation: a medium whose velocity is a frame and whose orientation is independent has more kinematic freedom than equations, so a transport law must be supplied — the continuum-mechanical statement being that a Cosserat medium needs a constitutive law for its couple stress. The non-uniqueness is therefore not a defect of the word but the price of the general case, and the scalar fluid escapes it only because it has four parameters and four equations.

The obvious objection — that this makes the fluid arbitrary — fails on what the choices can move: two fluids differing in all three have the same streamlines, the same total angular momentum and the same conserved charges, and differ only in what they say about internal motion, so a choice changing no observable is a choice of coordinates on the same state. The second objection — that the corpus should have chosen once and for all — is a fair request this article does not satisfy; what it does is state where the choice is made, so a later article can make it explicitly rather than by silence.

### 8. The action in fluid variables, and the rate it cannot reach

Varied in fluid variables the action returns the same equations. The connection is one additive term in the phase's gradient, and being **central it pairs no parameters**, so **the rate list is the free one** — one changed object, from the fluid side as from the field side.

## What the Article Does Not Claim

- It does not claim any of the three choices is better: the corpus has not compared them on a solution.
- It does not claim the fibre structure exhausts the word's non-uniqueness: only the two degenerate loci are exhibited.
- It does not claim Takabayasi's and Halbwachs–Hillion's readings are equivalent: they have not been compared term by term.
- It does not claim a subsidiary condition is derived from the biquaternion Dirac equation: no article does that.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The three choices are the spin-half fluid's, not the probability pair's, of which there is one. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. The word is a section of an injective map from eight parameters to one element, with circle fibres at vanishing rapidity and vanishing rotor angle on which the fluid variables are constant, and ranges that remove the identification $(\varrho,\theta_{\mathrm{pha}})\sim(-\varrho,\theta_{\mathrm{pha}}+\pi)$.
2. The density may be the marker density $\rho_{\mathrm{num}}$ or the charge density $\gamma\rho_{\mathrm{num}}$, and only the latter has a continuity equation.
3. The Gordon split of the current is defined up to a total divergence, and the polar decomposition's choice of frame is one split among many, leaving the total angular momentum untouched.
4. The spin's transport needs a subsidiary condition that the field equation does not supply, so each closure gives a different spin fluid with the same density and current.
5. The sign $\varepsilon$ is a function of four parameters, not a branch label, so the freedom amounts to three choices, each constrained and each changing no observable.

## One-Sentence Version

In biquaternion form one Dirac field supports several spin-half fluids, because the polar word fixes the values at a point but leaves free the density normalisation, the Gordon split of the current and the subsidiary condition closing the spin's transport — three constrained choices, not four, since the sign $\varepsilon$ is derived from the ranges.

## What This Simplification Omits

- The introduction's framing, the section on what each choice does not fix and the objections' full development, and the summary, notation and further reading.

Kept: the map with its ranges and the dimension argument; both fibre loci with the numerical spin check; the removal of the signed-amplitude identification with $3.55\times10^{-16}$; the density table and the forced-choice argument; the two velocity readings with the on-shell/off-shell distinction; the Gordon display, the total-divergence freedom and the Belinfante statement; the subsidiary conditions with Takabayasi, Frenkel and Weyssenhoff, and the two spin carriers; the $\varepsilon$ display with its complex locus and the moved label; the fixed-versus-chosen ledger with the Cosserat comparison and the two objections.
