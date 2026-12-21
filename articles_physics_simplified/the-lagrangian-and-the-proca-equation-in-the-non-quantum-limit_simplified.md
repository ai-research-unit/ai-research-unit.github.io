# __The Lagrangian and the Proca Equation in the Non-Quantum Limit (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** In the Proca action the amplitude's kinetic term and the mass term carry the same derivative count and are both of order $\nu_m^{2}$ for every solution, so deleting one is not an approximation but a change of theory: in this chart no non-quantum limit exists, and the obstruction is visible in two coefficients of one display.

**Symbols:** the Proca action $S=\int d^{4}\varrho\{\frac12\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\varrho)^{2}-\frac12 4\pi^{2}\nu_m^{2}\varrho^{2}+\text{(the frame's terms)}\}$, with $\varrho$ the real amplitude, $\varepsilon_{\imath}$ the metric signs of the material sector, $\nu_m=m$ the mass wave number, $\tilde A_\Phi=\varepsilon i\varrho\tilde U$ the timelike branch's word with $\tilde U$ the frame; $\Box_\Phi$ the d'Alembertian; $\mathrm{Sc}$ the scalar part, $\tilde\nabla_\Phi$ the gradient; $\vec E,\vec B$ the chart's fields, $\mathcal H$ the energy density; $\epsilon$ and $\delta$ the small parameters of the other families; $\omega$ the temporal frequency, $\vec\nu_\Phi$ the momentum wave number.

The boost factor is the rotor of the rapidity, $\tilde U_{\Psi,\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rap}}}{2}e_t+i\sinh\tfrac{\theta_{\mathrm{rap}}}{2}\vec u_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. Three blocks, no hierarchy

The amplitude's kinetic block $\frac12\sum_{\imath}\varepsilon_{\imath}(\partial_{\imath}\varrho)^{2}$ carries two derivatives on the amplitude and is of order $\nu_m^{2}$; the mass block $-\frac12\nu_m^{2}\varrho^{2}$ carries none and is of order $\nu_m^{2}$; the frame's terms carry two derivatives on the boost's connection and are of order $\nu_m^{2}$. All three carry $\nu_m^{2}$ and two derivatives, and that is the whole of the difficulty: there is no hierarchy among them. The frame's connection enters through the covariant derivative, so the action is the free scalar action of the amplitude plus a sigma-model term for the frame.

### 2. Why the two amplitude terms are the same size

For a real plane wave $\varrho=\lvert\vec A_0\rvert\lvert\cos(\omega t')\rvert$ obeying the Proca dispersion $\omega^{2}-\lvert2\pi\vec\nu_\Phi\rvert^{2}=4\pi^{2}\nu_m^{2}$, the kinetic density is $\frac12\omega^{2}\lvert\vec A_0\rvert^{2}\sin^{2}(\omega t')$ and the mass density $\frac12\nu_m^{2}\lvert\vec A_0\rvert^{2}\cos^{2}(\omega t')$, so their ratio is $\omega^{2}\tan^{2}/\nu_m^{2}$ — of order one at every time and unbounded at the zeros of the cosine. The variational reason: the amplitude sector is $(\Box_\Phi-4\pi^{2}\nu_m^{2})\varrho$ and both terms come from the same operator, and a term that is half of an operator cannot be dropped from the operator's own equation. So an approximation whose discarded term equals the retained term is not an approximation.

### 3. What is deleted, and why the deletion is still a deletion

The limit deletes the amplitude's kinetic term, a two-derivative block, leaving $-\frac12\nu_m^{2}\varrho^{2}$ plus the frame's terms — an algebraic amplitude and a dynamical frame. The deletion is the natural one by the counting rule: the parameter counts spatial derivatives of the scale, so a block with two scale derivatives is order two and a block without them order zero. But in the scalar family the deleted block is small against the mass term and the limit is an approximation with a stated error, whereas here the two amplitude blocks are comparable for every solution. The deletion touches neither the frame's terms, nor the mass term, nor the constraint, since none of them carries a scale derivative.

### 4. The comparison across families

| Family | Deleted term | Size ratio to the kept terms | Controlled |
| --- | --- | --- | --- |
| Klein–Gordon | $(\partial\varrho)^{2}$ | $\epsilon^{2}$ or $\delta^{2}$ | yes |
| Dirac | the frame's gradients | $\epsilon^{2}$ | yes |
| free Proca | $(\partial\varrho)^{2}$ | of order one | no |

The third row is the article's result; the second row's entry is why the Dirac family could be treated at all, since there the deleted terms are gradients of a frame that follows the momentum.

### 5. The variations, and the constraint that survives

Two variations of one display plus a third for the constraint: varying the amplitude gives an equation with a boundary term that vanishes on a region with fixed amplitude on the boundary and is killed by fall-off at infinity, varying the frame's angles returns the parent's second boxed equation — the chart's genuine dynamical content — and the constraint is the scalar part of the connection's variation, $\mathrm{Sc}(\tilde\nabla_\Phi^{\natural}\tilde A_\Phi)=0$, one real equation among four. The Lorenz condition is therefore one of the Euler–Lagrange equations and not a fixing, and in the massless limit the same variation gives an identity rather than a constraint. The truncation moves the transports and leaves the constraint: the phase's transport and the frame's transport lose the deleted block's contribution and remain equations of motion, while the amplitude's equation loses nothing that mattered, since the mass term is the only other place the amplitude appears and it determines $\varrho$ algebraically. The constraint is second class: the mass term breaks the local invariance of the field it multiplies, so the constraint generates no transformation and pairs with the inherited fixing condition.

### 6. Four equations from one system, and the parity that makes a second particle

Lanczos's first-order system $\tilde\nabla_\Phi\tilde Q_1=m\tilde Q_2$, $\tilde\nabla_\Phi\tilde Q_2=m\tilde Q_1$ sits beneath the whole classical layer; Dirac (superposition), Proca (second equation plus its order reverse), Maxwell (Proca at $m=0$) and Klein–Gordon (scalars only) are its descendants. That is Gürsey's theorem: all scalar, vector, pseudoscalar and pseudovector equations are degenerate cases of one system.

The split is a split, not an addition:

$$
\tfrac12\Bigl(\tilde\nabla_\Phi\tilde F+\tilde F^{\sim}\tilde\nabla_\Phi\Bigr)=4\pi^{2}\nu_m^{2}\tilde A_\Phi,
\qquad
\tfrac12\Bigl(\tilde\nabla_\Phi\tilde F-\tilde F^{\sim}\tilde\nabla_\Phi\Bigr)=0 .
$$

The even half is Proca, the odd half is the vanishing of the odd source, and the mass term is even — so the two are halves of one equation. It assumes the potential is **ordinal invariant**, $\tilde A_\Phi=+\tilde A_\Phi^{\sim}$, the assumption made silently when Maxwell's equation is first written.

**And the other parity is a second particle.** A reversal-**odd** potential, $\tilde A_\Phi=-\tilde A_\Phi^{\sim}$, gives a massive **pseudovector** differing from Proca only in the sign of the mass term.

What it buys: Proca and Maxwell share their left-hand side because they are one descendant massive and massless; the odd source's vanishing is not an independent law; the classical layer is a family, not a list. What it does not do: fix the mass, or decide which branch a given particle takes.

### 7. No charge, and a stress

The Proca potential is real on the material sector, so a central phase rotation is not a symmetry and there is no conserved charge; translation invariance gives the energy–momentum, whose temporal component in the chart is $\mathcal H=\frac12(\epsilon\vec E^{2}+\vec B^{2}/\mu+4\pi^{2}\nu_m^{2}\lvert\vec A\rvert^{2})$. The energy is what the frame's transport conserves and the only conserved quantity the free Proca action has. What the absence says about the limit: a non-quantum limit is usually read as a particle limit with a density and a flux, this family has neither, so the limit's language does not transfer — what survives is a field's stress.

### 8. What is ruled out, and what stands

Ruled out: an eikonal expansion, a ray equation, and any statement of a truncation error as a power of a small parameter, since no such parameter exists in the sector; and with no small parameter there is no term that plays the role of a quantum potential, so the corpus's language about one does not transfer. Left standing: the parent equation, which is the field's exact classical limit, and the chart's frame sector, the boost's transport and the constraint, which is what the chart is good for. Added by the variational route: the obstruction as a comparison of coefficients, since no order-counting argument is as convincing as two blocks with the same count; the constraint's origin as a variation; and the frame's dynamics as the surviving content. Not added: no controlled limit, no ray, no estimate. The restriction: the word is defined for $\varrho>0$ on one branch, the boundary being the lightlike set where the norm vanishes.

## What the Article Does Not Claim

It does not claim that the Proca field has no classical limit: the parent equation is that limit and it is exact. It does not claim that the chart is useless: the frame's sector is what the chart is for. It does not re-derive the Lorenz condition in this chart's variables; it claims that the limit's constraint structure is the parent's. It offers no error estimate, and that omission is the result: an error estimate would be an estimate of a quantity of order one. No solution of the two boxed equations was integrated, and no quantum potential is claimed to exist here.

## Five-Sentence Summary

1. The Proca action's amplitude sector splits into a two-derivative kinetic term and a mass term, both of order $\nu_m^{2}$, with the frame's terms of the same order.
2. For a plane wave the two amplitude densities are comparable at every time, since they are the two halves of one operator.
3. Deleting the kinetic term is therefore not an approximation but a change of theory, unlike the Klein–Gordon and Dirac families.
4. The variations still deliver the Lorenz constraint, the frame's transport and no charge, with the stress as the only conserved quantity.
5. So no eikonal, ray or error estimate exists here, while the parent equation and the frame's dynamics stand.

## One-Sentence Version

In the free Proca action the amplitude's kinetic and mass terms have the same derivative count and the same size, so the non-quantum limit is a change of theory rather than an approximation, and only the constraint and the frame's transport survive it.

## What This Simplification Omits

- The conventions section restating signs; the notation table and further reading; the detailed inspection notes of the verification section.

Kept: the claim; the symbol list; the three-block counting; the plane-wave ratio; the deletion and its justification; the three-family comparison table; the variations, the boundary term, the constraint's status; the Noether discussion; the ruled-out and left-standing lists; the $\varrho>0$ restriction; every qualitative qualification about what is and is not claimed.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the non-quantum limit's frame, and the projection read is the classical value.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
