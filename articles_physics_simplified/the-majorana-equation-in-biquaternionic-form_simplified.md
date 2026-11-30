# __The Majorana Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-majorana-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Majorana equation is one element equation with the derivative on the left and the mass on the right, $i\frac{\partial\tilde{\Xi}}{\partial r'_t}+\sum_\imath\vec e_\imath\frac{\partial\tilde{\Xi}}{\partial R_\imath}-2\pi\nu_m i\,\bar{\tilde{\Xi}}\,\vec e_z=0$, and the right-hand slot is forced: only the mass term that ends in a right multiplication has its solutions on the ordinary shell, and the conjugation it carries is a square root of minus one rather than a reality condition, so a Majorana field is a carrier of four real coefficients against the Dirac field's eight.

**Symbols:** $\tilde{\Xi}$ the field, an element of $\mathbb{B}$ with eight real coefficients; $\bar{\cdot}$ the coefficient conjugation (conjugates the four coefficients, fixes the units, an automorphism, antilinear over $\mathbb{C}$); $*$ the Hermitian conjugation (anti-automorphism); $\vec e_z$ the third spatial unit; $\nu_m$ the mass parameter; $r'_t$ the time-times-$c$ coordinate with $Q_t=iq'_t$; the letter of an element is the eigenvalue of $\tilde{\Xi}\mapsto-i\tilde{\Xi}\vec e_z$, with $\tilde{\Xi}_L$ the $-1$ part and $\tilde{\Xi}_R$ the $+1$ part.

## The Load-Bearing Ideas

### 1. The equation has three readings, and they are one equation

| the form | what acts | what it displays |
|---|---|---|
| the element form | the gradient from the left, the mass from the right through $\vec e_z$ with the coefficient conjugation | the equation as one product, and the slot of the mass |
| the letter form | the same equation read on its two letters | the pair, and the coupling of the two letters by the mass |
| the real form | the same equation on the fixed space of the coefficient bar | the count: four real coefficients, and no phase |

Three distinct actions sit in the element form and none is decoration: the derivative acts from the left on the element; the coefficient conjugation acts on the field and has no side; the right multiplication by $\vec e_z$ ends the mass term and carries it to the other letter — the conjugation is what makes the mass antilinear, the right multiplication is what makes it a coupling.

The letter form is that equation split: $(\tilde{\nabla}_\Phi)^{\natural}\tilde{\Xi}_L=-2\pi\nu_m i\,\overline{\tilde{\Xi}_R}\,\vec e_z$ and $(\tilde{\nabla}_\Phi)^{\natural}\tilde{\Xi}_R=-2\pi\nu_m i\,\overline{\tilde{\Xi}_L}\,\vec e_z$ — each an equation for one letter, each carrying the conjugate of the other, which is the precise sense in which the mass couples the letters and not a side of one of them.

### 2. The import of the placement: the letter cannot be moved from the left

Left multiplication keeps the letter, because $(a\tilde{\Xi})\vec e_z=a(\tilde{\Xi}\vec e_z)$ for every element $a$ — one line of associativity, checked on elements of each letter against a hundred random multipliers with residual $0$. So a mass term inside the left action, whether a scalar multiple $\nu_m\tilde{\Xi}$ or a conjugation $\nu_mJ(\tilde{\Xi})$, applies the same factor to the two letters and can couple nothing.

A right multiplication by an element takes the letter of its right factor, so a mass term that ends in a right multiplication acts on the two letters with two different factors — and the split above is that fact.

The decision is not one of taste; the nullity of the real linear system was computed on the eight-real-dimensional coefficient space:

| mass term | timelike, $\nu_t'^2-\lvert\vec\nu_\Phi\rvert^2=\nu_m^2$ | spacelike, $\lvert\vec\nu_\Phi\rvert^2-\nu_t'^2=\nu_m^2$ |
|---|---|---|
| $\nu_m i\,\bar{\tilde{\Xi}}\,\vec e_z$, the mass from the right | $8$ | $0$ |
| $\nu_m\,\bar{\tilde{\Xi}}$, a bare coefficient conjugation | $0$ | $8$ |
| $\nu_m\,\tilde{\Xi}^*$, the star | $0$ | $4$ |

Only the first row has its solutions on the ordinary shell. The table does not say that an antilinear term is unphysical — the first row is antilinear and timelike — it says the antilinearity must come with the right multiplication, because that is what makes the term a coupling between the letters.

### 3. The conjugation of the mass is a square root of minus one, not a reality condition

The mass pairs $\tilde{\Xi}$ with $\bar{\tilde{\Xi}}\vec e_z$, so it carries the map $\mathcal{C}(\tilde{\Xi})=\bar{\tilde{\Xi}}\vec e_z$; applied twice this returns minus the field, $\mathcal{C}(\mathcal{C}(\tilde{\Xi}))=-\tilde{\Xi}$, because the bar is an involution and the two right multiplications by $\vec e_z$ multiply to $-1$. No non-zero element therefore equals its own conjugate under it.

The involutions the algebra does supply: the bar and the star, each with a fixed space of four real dimensions; and the unit-conjugated forms $\tilde{\Xi}\mapsto a\bar{\tilde{\Xi}}b$ with $a,b\in\{e_t,\vec e_x,\vec e_y,\vec e_z\}$, which exchange the two letters — of the sixteen such forms, ten are involutions, each with a four-real fixed space, and the mass map is one of the six that are not.

The count: an antilinear involution on an eight-real-dimensional algebra has eigenspaces of four real dimensions each, structurally, because it is antilinear and multiplication by the central $i$ carries one eigenspace to the other — so the Dirac field has $8$ real coefficients and the Majorana field $4$, singled out by an antilinear structure and not by a linear constraint bolted on.

Why the condition is not propagated here: a reality condition is usable only if the equation carries the fixed space into itself, which needs a conjugation commuting with the equation — and none of the sixteen unit-conjugated forms does; the commutator was computed for each at a representative momentum.

### 4. The fixed space is neutral, with no phase and no vector current

On the fixed space of the coefficient bar the field is coefficient-real, the conjugation does nothing, and the equation is real: real coefficients, real derivatives, real mass.

The phase is not available: $\mathcal{C}(e^{i\theta_{\mathrm{cen}}}\tilde{\Xi})=e^{-i\theta_{\mathrm{cen}}}\mathcal{C}(\tilde{\Xi})$, so $e^{i\theta_{\mathrm{cen}}}\tilde{\Xi}$ lies in the fixed space only when $\theta_{\mathrm{cen}}$ is a multiple of $\pi$; a field that equals its conjugate carries no continuous phase, and a continuous phase is what a conserved charge is.

One field and not two: the two eigenspaces of a conjugation are of the same size and are exchanged by $i$, so the fixed space is not one member of a pair. And no vector current: a Dirac field carries $i[\tilde{\Xi}^*(\tilde{\nabla}_\Phi\tilde{\Xi})-(\tilde{\nabla}_\Phi\tilde{\Xi}^*)\tilde{\Xi}]$, and a field equal to its conjugate has no independent second factor to put there, so the bilinear collapses.

### 5. Solutions: a single plane wave is never one

The ansatz is $\tilde{\Xi}=\tilde{\Xi}_0\exp(i\theta_{\mathrm{cen}})$ with $\theta_{\mathrm{cen}}=\mathrm{Sc}(\tilde{P}_\Phi\tilde{Q}^{\natural})$ and $\tilde{P}_\Phi=2\pi i\nu_t'e_t+2\pi\vec\nu_\Phi$; on it the equation produces a second exponential, so the solution is $\tilde{\Xi}=\tilde{\Xi}_0\exp(i\theta_{\mathrm{cen}})+\tilde{\Xi}_1\exp(-i\theta_{\mathrm{cen}})$.

Matching the exponentials gives $(\nu_t'e_t+i\vec\nu_\Phi)\tilde{\Xi}_0=\nu_m i\,\overline{\tilde{\Xi}_1}\,\vec e_z$ and $-(\nu_t'e_t+i\vec\nu_\Phi)\tilde{\Xi}_1=\nu_m i\,\overline{\tilde{\Xi}_0}\,\vec e_z$: sixteen real equations in the sixteen real parameters of the two amplitudes, the second line being the first with the sign reversed — one equation, not two.

On the shell the nullity is eight and the projection onto the first amplitude has rank eight: the amplitude $\tilde{\Xi}_0$ is free and the conjugate amplitude determined by it, four real coefficients each. Squaring the equation gives $\Box_\Phi\tilde{\Xi}=4\pi^2\nu_m^2\tilde{\Xi}$, so the solutions sit on the ordinary mass shell and the mass enters as the parameter of the dispersion and not as a constraint. The pair is not a second equation: counting the two lines as two fields counts the field and its conjugate twice.

### 6. The ledger

Supplied: the equation as one element equation with the mass's slot, decided by the nullity table; the coupling of the two letters by the mass with one field; the count of four real coefficients against eight; the neutrality and the absence of a vector current; the two-frequency structure and the mass shell. Transcribed from the companions: the propagation of the reality condition. Not supplied: the two-component form with the symplectic coefficient, which needs the companion articles' operator. Outside the algebra: the neutrino mass, the phases, and whether a given fermion is Majorana — the algebra cannot decide it. Open: whether a conjugation built from a general element commutes with the equation and preserves a four-real fixed space; the element-level expression of the companions' operator; the sign of the mass on the two eigenspaces under $i$; and the ELKO reading, with which the count of four is compatible without selecting it.

## Five-Sentence Summary

1. The Majorana equation is one element equation with the derivative from the left and the mass from the right through $\vec e_z$ and the coefficient conjugation, and its three literature forms are three readings of that one equation.
2. The mass cannot sit on the left, because left multiplication keeps the letter, so a left mass applies one factor to both letters and couples nothing — and the nullity table settles it: $8$ timelike for the right-multiplied term, $0$ for the bare conjugation, $0$ for the star.
3. The conjugation the mass carries squares to minus one, so it is not a reality condition, and the involutions the algebra does supply give fixed spaces of four real dimensions — ten of the sixteen unit-conjugated forms, none of them commuting with the equation.
4. A Majorana field is therefore the fixed space of such a conjugation: four real coefficients against eight, no continuous phase and no vector current.
5. A single plane wave is never a solution, the two-frequency pair gives sixteen real equations of nullity eight, and squaring gives $\Box_\Phi\tilde{\Xi}=4\pi^2\nu_m^2\tilde{\Xi}$, so the mass is the dispersion's parameter; the neutrino questions remain outside the algebra.

## One-Sentence Version

In the algebra the Majorana equation places its mass in the right slot because only a right multiplication can couple the two letters, its conjugation is a square root of minus one rather than a reality condition, and the field is a four-coefficient fixed space of one of the algebra's antilinear involutions — neutral, phaseless, and on the ordinary shell.

## What This Simplification Omits

- The introduction's category bullets, the frame-and-notation section in full, the rotor reading of the charge-conjugation map, the discussion of why the letters are not a grading, the legacy Pauli–gamma section, the summary, the notation table and the further reading.

Kept: the claim with the equation; the symbol list; the three-form table with all three rows; the three actions in the element form; both letter equations; the associativity line with the hundred-multiplier check; the two candidate left mass terms; the nullity table with all six numbers; the "does not say antilinear is unphysical" qualification; the $\mathcal{C}$ map, $\mathcal{C}^2=-1$, the involutions with four-real fixed spaces, the sixteen/ten/six count; the eight-versus-four box; the commuting obstruction; the phase argument; the two-eigenspaces remark; the vanishing vector current; the ansatz, the two-exponential solution, the sixteen-equation system with nullity and rank eight, the squared equation $4\pi^2\nu_m^2$ and the pair caveat; and the full ledger including the open questions.
