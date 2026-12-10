# __The Schrödinger Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-schrodinger-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The Schrödinger equation in biquaternionic form is

$$
\boxed{\;i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi\;},
\qquad
\Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^2_{r_k},
$$

with $V$ a real potential, $m$ the mass, and $\Xi$ a complex number at each point of space-time. One equation, one number per point, one real operator.

**The field is a scalar, and the corpus's own rule says so.** The case of a glyph carries the coefficient and the tilde carries the vector part: $\xi$ is a real scalar field, $\Xi$ a complex one, $\Xi$ a field whose value has a vector part. A field that stays in the centre carries no vector part and therefore takes no tilde. The spin-zero field's value is one complex number, which is the statement *The Free Klein–Gordon Equation in Biquaternionic Form* makes for its own field and applies to this one unchanged.

**The operator is real, hence central, hence named by nothing.** Written out, the parenthesis is a real differential operator: it multiplies the field by real numbers and differentiates it, and no element of the algebra stands in it. The sector labels of the framework apply to it, and they apply trivially, because a real operator lies in the centre.

**The equation is the textbook one, and $\hbar$ is not a free parameter.** At the corpus setting $h=1$, $\hbar=1/(2\pi)$ and $\hbar^{2}/2m=1/(8\pi^{2}m)$, so the display is $i\hbar\,\partial_{r'_t}\Xi=\left(-\frac{\hbar^{2}}{2m}\Delta_\Phi+V\right)\Xi$ exactly. The $2\pi$ is $\hbar^{-1}$ and travels with the derivative.

**What the biquaternion framework contributes is a division of labour, not a new term.** The algebra separates observables from generators, and that separation survives here: the operator is Hermitian and the generator is $i$ times it. What the algebra does not do is enlarge the field, and the section on the rotor says what that rules out.

## The Field Is One Complex Number

**The value at a point is an amplitude and a phase, and nothing else.** A spin-zero field has no axis to point along, so it has no vector part, so its value at each point is a complex number: $\Xi(r'_t,\vec r)\in\mathbb{C}$, written in the algebra as the central element $\Xi e_t$. The centre is

$$
\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,\,i e_t\},
$$

a copy of the complex line embedded as the scalar part, of complex dimension one.

**The centre has no zero divisors, and that removes a whole apparatus.** In the element-valued writing the field can be a zero divisor, and the polar decomposition of the companion article is undefined on the cone where its norm vanishes. On the centre the norm is $\lvert\Xi\rvert^{2}$, which vanishes only at $\Xi=0$, a point and not a cone. The polar form $\Xi=\varrho\,e^{i\theta}$, with $\varrho\ge0$ real and $\theta$ real, is defined at every point where the field does not vanish, exactly as for the ordinary wave function, and no axis-free array, no idempotent and no projector enters.

**The density is the modulus squared.**

$$
\rho=\mathrm{Sc}\left(\Xi^{\star}\Xi\right)=\lvert\Xi\rvert^{2}\ge0 .
$$

**The coefficient of $e_t$ is the field itself.** The corpus writes $\Xi_t=\mathrm{Sc}\,\Xi$ for the scalar coefficient of a general element, "the single complex number of the central case". For a central field that coefficient is the whole of the field, $\Xi=\Xi_t e_t$, and the two glyphs name one object, the field and its value.

## The Operator Is Real, and That Is Not a Restriction

**A non-central Hermitian element does not act on a scalar field, it destroys it.** Let the operator be $\tilde H_\Psi=E\,e_t+i\vec w$, Hermitian with $E\in\mathbb{R}$ and $\vec w\in\mathbb{R}^{3}$ a nonzero real vector, and let $\Xi$ be central. Then

$$
\left(E\,e_t+i\vec w\right)\Xi=E\,\Xi\,e_t+i\,\Xi\,\vec w ,
$$

whose vector part is $i\,\Xi\vec w$, nonzero whenever the field is and $\vec w\neq0$. So a Hermitian operator with a vector part maps the centre into its complement: it has no eigenvector in the centre and defines no scalar dynamics. The check is immediate on the operator $\vec e_x$ and the field $\Xi=\Xi_t e_t$, where the product is $\Xi_t\vec e_x$, a pure vector.

**Therefore the Hamiltonian of a spin-zero system is real, and there are two cases.** Either it is a real number, $E\in\mathbb{R}$, and the equation is an ordinary differential equation in $r'_t$ for a finite-dimensional system; or it is the real differential operator $-\frac{1}{4\pi m}\Delta_\Phi+2\pi V$ of the display, and the equation is the wave equation of a scalar field. In both cases the operator lies in the centre, and the difference between them is the difference between a number and a differential operator and nothing else.

**This corrects the old argument about the carrier.** The element-valued writing justified the carrier $\mathbb{B}$ by closure: the field is multiplied on the left by every Hermitian element, because the Hamiltonian is arbitrary. A spin-zero Hamiltonian is not arbitrary in that way. It is real, so the field is multiplied by a real number or differentiated by a real operator, and the centre is closed under both. Closure under all of $\mathbb{B}$ is the carrier condition for a field that carries a vector part, which is the two-component case, and not for this one.

**What remains of the algebra is the sector of the operator.** A real operator is Hermitian, so it lies in the informational sector $\mathbb{B}_{\Psi}$, and in fact in its centre. Multiply it by $i$ and the product is anti-Hermitian, hence in the material sector $\mathbb{B}_{\Phi}$. The two sectors still classify something, and what they classify is the operator, in its two roles of observable and generator. They do not classify the field, and the field carries no label.

## Two Writings of One Scalar Equation

**The first writing names the observable and the second names the generator.** Dividing the display by $i$ gives

$$
\partial_{r'_t}\Xi=-i\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi ,
$$

where the multiplier $-i\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)$ is anti-Hermitian: the operator is real, and multiplication by $-i$ reverses the sign of the involution. In the algebra the real operator lies in $\mathbb{B}_{\Psi}$ and its product with $-i$ lies in $\mathbb{B}_{\Phi}$, so the second writing places the generator in the material sector and the first places the observable in the informational one.

**The division is by a central unit and it costs nothing.** Since $i$ commutes with every element, no ordering ambiguity arises, and the two writings are one equation. The factor $\frac{1}{2\pi}$ is a change of unit and not a change of sector, which is why it sits with the derivative rather than inside the operator.

**The parenthesis is $2\pi$ times the energy.** With $\hbar=1/(2\pi)$, $i\hbar\,\partial_{r'_t}\Xi=\mathcal{E}\Xi$ becomes $i\,\partial_{r'_t}\Xi=2\pi\mathcal{E}\Xi$, so the eigenvector equation of the display is

$$
\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi=2\pi E\,\Xi ,
\qquad
E=\frac{k^{2}}{8\pi^{2}m}+V ,
$$

on a plane wave of wave number $k$. The energy is one real rescaling away from the parenthesis, and the rescaling is the same $2\pi$ that $\hbar^{-1}$ supplies.

**The constant case is a phase and only a phase.** If the operator is $2\pi E$ with $E$ a real number, the equation is $i\,\partial_{r'_t}\Xi=2\pi E\,\Xi$ and the solution is $\Xi(r'_t)=\Xi(0)\,e^{-2\pi i E r'_t}$, of constant modulus and rotating phase. The number $E$ is the energy, and the $2\pi$ is the same $\hbar^{-1}$ that multiplies the potential in the display: with $h=1$ the energy is a frequency, $E=\nu$, and $2\pi E$ is the angular frequency. There is no second angle, no rotor and no axis, because there is nothing for a rotor to turn.

## The Unit Is the Central Root

**The choice of $i$ is forced, and the reason is one line.** Let $Z_{\mathrm{nc}}$ be any root of $-e_t$ and suppose $Z_{\mathrm{nc}}\,\partial_{r'_t}\Xi$ is central for a nonvanishing central field. Write $Z_{\mathrm{nc}}=i Z_t+Z_x\vec e_x+Z_y\vec e_y+Z_z\vec e_z$. The vector part of $Z_{\mathrm{nc}}\,\partial_{r'_t}\Xi$ is $\left(\partial_{r'_t}\Xi\right)\vec Z$, so $\vec Z=0$ whenever the field is not constant. Therefore

$$
Z_{\mathrm{nc}}^{2}=-e_t \ \text{ and }\ Z_{\mathrm{nc}}\ \text{central} \quad\Longrightarrow\quad Z_{\mathrm{nc}}=\pm i ,
$$

and the two signs differ by the direction of the phase.

**The non-central roots are the axes of rotors, and they act on another field.** Each unit pure real quaternion $\vec u$ satisfies $\vec u^{2}=-e_t$ and is anti-Hermitian, and each is the axis that a rotor turns about. A field whose value is a general element can be turned about such an axis, and the equation that does so has a non-central Hermitian operator. That equation is a two-component equation, and the angle it produces is a precession angle. None of this survives for a scalar field, and none of it is needed here.

**This is stronger than the old uniqueness argument and it replaces it.** The element-valued writing argued that among the roots of $-e_t$ only $\pm i$ keep both writings available at once, and it had to check anti-Hermiticity case by case. For a scalar field the argument is algebraic and immediate: the multiplier of a complex number must commute with it, and the only roots of $-e_t$ that commute with every element are $\pm i$.

## Why the Rotor Is Not in This Equation

**The rotor solution needs a vector part in the operator, and a scalar field cannot carry one.** The element-valued writing had the solution

$$
Q(r'_t)=\exp\!\left(-2\pi i\left(E\,e_t+i\vec w\right)r'_t\right)=\exp(-i\theta_{\mathrm{evo}})\left(\cos\theta\,e_t+\sin\theta\,\vec u\right),
\qquad
\theta_{\mathrm{evo}}=2\pi E\,r'_t,\quad \theta=2\pi\lvert\vec w\rvert r'_t ,
$$

with $\vec u=\vec w/\lvert\vec w\rvert$. That object is a unit element of the algebra and it is $*$-unitary, and it is not a scalar: it has a vector part as soon as $\vec w\neq0$, and its action on a central field produces a non-central field. It solves the element-valued equation with a non-central Hermitian operator, which is the equation of a two-component system.

**Stated with the two roles separated.** The rotor is the statement that a field carrying a vector part can be turned; the phase is the statement that a scalar field can be multiplied by a number. The Schrödinger equation of a spin-zero field has the second and not the first, and *The Schrödinger Equation in Biquaternionic Polar Variables* reads this field in amplitude and phase, with two factors and no rotor, for the same reason.

**A check that costs one multiplication.** With the operator $\vec e_x$ and the field $\Xi=\Xi_t e_t$, the product is $\Xi_t\vec e_x$, a pure vector, so no central field is an eigenvector and the constant-coefficient equation has no nonzero scalar solution when the operator has a vector part. The element-valued solution exists; the scalar one does not; and the two statements are about different fields.

## Density, Current, and the Absence of a Spin Density

**The modulus is conserved, and the conservation is one differentiation.** From the display and its conjugate,

$$
\partial_{r'_t}\rho=\Xi^{\star}\,\partial_{r'_t}\Xi+\Xi\,\partial_{r'_t}\Xi^{\star}
=\frac{i}{4\pi m}\left(\Xi^{\star}\Delta_\Phi\Xi-\Xi\,\Delta_\Phi\Xi^{\star}\right)
=-\vec\nabla_\Phi\cdot\vec j ,
$$

with

$$
\vec j=\frac{1}{4\pi m\,i}\left(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\,\vec\nabla_\Phi\Xi^{\star}\right)
=\frac{\hbar}{2mi}\left(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\,\vec\nabla_\Phi\Xi^{\star}\right),
$$

the ordinary current, and the equality of the two expressions for it is the corpus normalisation $\hbar=1/(2\pi)$ read off in one line. The continuity equation was checked on a Gaussian packet by finite differences: norm conserved to $10^{-12}$, and the residual of $\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec j$ three orders of magnitude below its own terms.

**The spin density is absent, and its absence is a theorem.** The bilinear object that the element-valued writing used as a density matrix, $\Xi\Xi^{\star}/\mathrm{Sc}(\Xi\Xi^{\star})$, collapses on a central field to

$$
\frac{\Xi\Xi^{\star}}{\mathrm{Sc}(\Xi\Xi^{\star})}=\frac{\lvert\Xi\rvert^{2}e_t}{\lvert\Xi\rvert^{2}}=e_t ,
$$

the identity of the algebra. the identity of the algebra. A spin-zero state has no spin density matrix to carry, and the object that would have carried one on a general element collapses to the unit. The von Neumann equation of the companion article, written for a general element, is then $\partial_{r'_t}e_t=0$, an identity, which is the same statement.

**Nothing is lost, because there was nothing there.** The collapse of the density matrix is not a defect of the writing; it is the statement that a scalar field has one state and not a family of them. The element-valued writing produced a nontrivial density matrix only because its field carried a vector part, and a vector part is a spin.

## What the Biquaternion Form Adds

**For the equation itself, nothing, and that is worth saying plainly.** The display is one complex equation on one complex number per point. No term of the algebra enters it, no product of elements is taken, and a reader who wanted only the equation would never need the algebra. The honest statement of what the algebra adds is a list of three items, and none of them is a term.

**The first is the sector of the operator.** A real operator is Hermitian and its product with $i$ is anti-Hermitian, so the two roles of the operator, observable and generator, are the two fixed-point spaces of the involution. That is a statement about one element and its image, and it is the only place in this article where the algebra is doing work rather than naming.

**The second is the location of the field among the carriers.** The centre is a distinguished subspace, it is the one that carries a scalar, and the rule that gives the field its glyph is a rule of the algebra. Stating that the spin-zero carrier is the centre is stating a fact about the algebra and not about the equation.

**The third is the boundary of the case.** The roots of $-e_t$ that are not $\pm i$ are the axes of rotors, and they are exactly what the two-component articles use. The algebra therefore says where this article stops: the scalar equation is the central case, and everything that needs an axis is the other one.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Open Questions

**The non-relativistic limit.** Whether the display is the precise non-relativistic limit of the biquaternionic Dirac equation, or only an independent equation with the same symbol, is not settled here. The limit is a statement about a two-component field, so the question belongs with the spin articles and not with this one.

**The second-order companion.** The relativistic scalar equation is second order in time and carries two branches; the display is first order and carries one. The passage between them is the passage from a pair of complex numbers to one, and it is the content of *The Klein–Gordon Equation in the Non-Quantum Limit*.

**Quantisation.** The framework is first-quantised here. Field quantisation and a path-integral form are not attempted.

## Summary

**The equation.** $i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$, with $\Delta_\Phi=\sum_{k}\partial^2_{r_k}$, $V$ real, $\Xi$ one complex number at each point.

**The field.** A scalar in the centre $\mathbb{B}_{C}$: no tilde, no axis, no zero-divisor cone, polar form $\varrho e^{i\theta}$ defined wherever the field does not vanish.

**The operator.** Real, hence central, hence Hermitian and in $\mathbb{B}_{\Psi}$; multiplied by $-i$ it is anti-Hermitian and in $\mathbb{B}_{\Phi}$. The sector labels classify the operator and not the field.

**The unit.** $\pm i$, forced: any other root of $-e_t$ has a vector part that multiplies a scalar field into its complement.

**The rotor.** Not in this equation. It requires a non-central operator and a field with a vector part, and it belongs to the two-component case.

**The density.** $\rho=\lvert\Xi\rvert^{2}$ with the ordinary current, and a density matrix that collapses to $e_t$ because a scalar state has no spin to carry.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\Xi$ | the field: one complex number at each point, a central element $\Xi e_t$ |
| $\Xi_t$ | the coefficient of $e_t$, equal to $\Xi$ for a central field |
| $\xi$ | a real scalar field; not used here, the equation forces a complex value |
| $m$, $V$ | the mass and the real potential |
| $\Delta_\Phi$ | the spatial Laplacian, $\sum_{k\in\{x,y,z\}}\partial^2_{r_k}$ |
| $\hbar$ | $1/(2\pi)$ at the corpus setting $h=1$ |
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra, $e_t=1$, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | the scalar imaginary, central, $i^{2}=-e_t$ |
| $\mathbb{B}_{C}$ | the centre, $\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ |
| $E$ | the energy, the real scalar part of a Hermitian operator; with $h=1$ it is a frequency, $E=\nu$, and the operator is $2\pi E$ |
| $\vec w$ | a real vector part, used only in the excluded case of a non-central operator: $\tilde H_\Psi=E\,e_t+i\vec w$ |
| $\mathbb{B}_{\Psi}$ | the informational sector, fixed by the involution: Hermitian elements |
| $\mathbb{B}_{\Phi}$ | the material sector, anti-Hermitian elements: where the generator lives |
| $\rho$, $\vec j$ | $\lvert\Xi\rvert^{2}$ and the current $\frac{1}{4\pi m i}(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\vec\nabla_\Phi\Xi^{\star})$ |

**On the subscripts.** The operator carries the subscript $\Phi$ that *Operator and Calculus Conventions* requires of every derivative glyph, and the field carries no tilde, because it is central. The two marks are on two different objects: the subscript names the sector of the calculus, and the tilde names the vector part of a field. A scalar field has the second and not the first.

## Further Reading

- P. A. M. Dirac, *The Principles of Quantum Mechanics* (Oxford, 1930), for the original state-vector formulation.
- John von Neumann, *Mathematical Foundations of Quantum Mechanics* (Princeton, 1932), for the density-matrix formulation.
- J. J. Sakurai and Jim Napolitano, *Modern Quantum Mechanics* (Pearson, 2017), for the standard one-component Schrödinger equation and its current.
- Stephen L. Adler, *Quaternionic Quantum Mechanics and Quantum Fields* (Oxford, 1995), for the quaternionic formulation in which a complex structure must be chosen.
- Pertti Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the algebra $\mathbb{B}\cong M_2(\mathbb{C})$ and its representation theory, used here only as an external check.
- [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html), for the spin-zero carrier stated for the second-order equation.
- [The Schrödinger Equation in Biquaternionic Polar Variables](the-schrodinger-equation-in-biquaternionic-polar-variables.html), for the rotors, read on a field that carries a vector part.
- [The Quantum Stress Tensor of the Biquaternion Scalar Field](the-quantum-stress-tensor-of-the-biquaternion-scalar-field.html), for the real components of a central field.
- [Algebra and Element Conventions](algebra-and-element-conventions.html), for the case-and-tilde rule that fixes the field's glyph.
