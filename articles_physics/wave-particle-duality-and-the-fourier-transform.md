# __Wave–Particle Duality and the Fourier Transform__

----> <a href="../articles_physics_simplified/wave-particle-duality-and-the-fourier-transform_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

The paradox is a change of basis mistaken for a change of object. A quantum object is said to behave sometimes as a wave and sometimes as a particle. The two descriptions are Fourier transforms of each other, and a Fourier transform is unitary. Nothing is created and nothing is destroyed when a state is written one way or the other, so there is nothing for an object to switch between. There is one object and two bases.

This article is the general statement, and that is why it opens the free layer rather than sitting inside a quantum section. It contains no result about any particular particle. It states the property that the particle articles use, and it says where in the algebra the property comes from. It is filed above both quantum sections because its two cleanest instances sit on either side of the split: the Schrödinger equation is non-relativistic and the Klein–Gordon equation is not, and the transform treats them alike.

What is standard. The position–momentum Fourier pair, the de Broglie identification $p=\nu_{\Phi}$, the uncertainty relation as a bandwidth theorem, the plane wave and the delta function as the two extremes, and the diagonalisation of the derivative by the transform are textbook material and are flagged as such throughout. They are given in *Derivatives, Fields and Transforms*, which owns the transform and its symbol, and they are not re-derived here.

What is the algebra's. The textbook has two quadratic structures as well — the inner product on Hilbert space and the dispersion relation on momentum space. In the textbook the two live on different spaces and are related by Plancherel, which is the statement that the inner product of two states equals the inner product of their transforms; the textbook compares two spaces and never presents the inner product and the dispersion relation as two forms on one object. Here it does: both are defined on every element of $\mathbb{B}$, and both can be evaluated on the same element. That is what makes the comparison possible, and it is not idle: the first is positive definite on the state module while the second vanishes there identically, so the two arms cannot rest on one form. **That distinctness, on a single algebra, is the structural content the corpus adds**, and it is what makes the duality two readings of two forms rather than two readings of one.

The transform is the switch between them, and the switch is exact. The arithmetic below closes at $4.4\times10^{-17}$ and the operator identity at $1.0\times10^{-13}$.

Why the corpus needs the statement. Every article of the corpus writes its equations in wave numbers: $\tilde\Upsilon_{\Phi}$, $\nu_t^{\prime}$, $\nu_{\Phi}$, $\nu_m$. A reader is entitled to ask whether the wave-number form is a derivation or a transcription. The answer given here is that it is a transcription of a differential equation that the transform licenses, that the licence has an exact condition, and that the condition is the constancy of the coefficients. Centrality enters one step later, when the transformed equation is read as an equation between numbers.

## The General Property

Differentiation is infinitesimal translation, and the exponential basis is the basis in which translation is diagonal. A derivative does not belong to a function. It belongs to the pair of a function and a basis. Change to the basis whose elements are the characters of translation, and the derivative becomes the multiplication operator carried by the character's label. In one dimension,

$$
\partial_{x}\longmapsto 2\pi i\,\nu_{\Phi} ,
\qquad
\partial_{x}^{2}+a\,\partial_{x}+b\longmapsto -(2\pi\nu_{\Phi})^{2}+2\pi i\,a\,\nu_{\Phi}+b .
$$

A constant-coefficient linear equation is therefore two equations. It is a differential equation in the position basis and an algebraic equation in the wave-number basis. The two are the same equation, and the map between them is unitary, so norms, inner products and expectation values cross unchanged.

In this algebra the label is an element, not a number. On the material sector the gradient becomes multiplication by the wave-number element,

$$
\tilde\nabla_\Phi\longmapsto 2\pi i\,\tilde\Upsilon_{\Phi},
\qquad
\tilde\Upsilon_{\Phi}=i\,\nu_t^{\prime}e_{t}+\vec\nu_{\Phi},
\qquad
\tilde\Upsilon_{\Phi}^{\natural}=i\,\nu_t^{\prime}e_{t}-\vec\nu_{\Phi},
$$

and the d'Alembertian becomes a scalar because the product $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$ is the quaternion norm, which is central:

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi\longmapsto -4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural},
\qquad
\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_t^{\prime\,2}+\nu_{\Phi}^{2}.
$$

On a particle the norm is $-\nu_m^{2}$. *The Three Wavenumbers of a Particle* writes the same identity as $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_t^{\prime\,2}+\nu_{\Phi}^{2}=-\nu_m^{2}$, that is $\nu_t^{\prime\,2}=\nu_{\Phi}^{2}+\nu_m^{2}$, the mass shell read as a right triangle. Off shell the product is another number — at $\nu_{\Phi}=3$, $\nu_t^{\prime}=4$ it is $-7$ — so the article writes $-\nu_m^{2}$ exactly where the field is on shell and keeps the quadratic form elsewhere.

The identification is exact up to the constant and the sign of the transform convention, which is the hedge *Derivatives, Fields and Transforms* states for the symbol and does not attempt to remove: the same transform written with $2\pi$ and with the opposite exponent moves the constant and flips the sign, and none of the statements below depends on which is chosen.

The whole of the corpus's wave-number notation rests on that one centrality. $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$ is a number at each wave number, so a differential equation whose only non-constant object is $\Box_\Phi$ becomes an equation between numbers. Centrality, however, is not the boundary of the method; constancy is. A constant coefficient passes through the transform whether it is central or not, and the norm of the resulting multiplier is central even when the multiplier is not, so a constant non-central potential translates the shell instead of destroying the algebra. The boundary is stated in the section *Where the Transcription Stops*.

Two qualifications, both standard. A coefficient that varies in space has a convolution for an image, and that is the limit of the method rather than a defect of it. And the transform is not a dynamics: it carries an equation to an equivalent equation, and it says nothing about which of the two descriptions a laboratory realises.

## Two Forms, Two Descriptions

The algebra carries two quadratic structures, and they are distinct objects. That distinctness is what makes this a claim rather than a definition. The textbook has the transform and the dispersion relation. The algebra has, in addition, a definite form on the field itself, and it also has a form on the derivative whose level sets are the dispersion surfaces.

The distinctness runs both ways. The quaternion norm vanishes on the state module, so it cannot carry the particle arm. The Hermitian form cannot carry the wave arm: on the same wave-number element it reads $\nu_t^{\prime\,2}+\nu_{\Phi}^{2}$ while the norm reads $-\nu_t^{\prime\,2}+\nu_{\Phi}^{2}$, so its level sets are spheres and the norm's are hyperboloids, and only the second terminate on the mass shell. On the mode $\nu_{\Phi}=3$, $\nu_t^{\prime}=5$ the two numbers are $34$ and $-16$; the second is the level $-\nu_m^{2}$, and it fixes $\nu_m=4$ for that mode.

**The words particle and wave are names for the two arms, and nothing more.** The particle arm is a conserved count; the wave arm is a fixed level set. Neither name is a claim about what a particle or a wave is. The names are kept because they are the ones the reader already has, and the Limits section at the end states what each of them does not mean.

### The element form and the count

The element form here is the Hermitian form, and it must be. For a field $\tilde\Xi$ in the state module the density is

$$
\rho=2\,\mathrm{Sc}\!\left(\tilde\Xi^{\dagger}\tilde\Xi\right),
$$

and the current is the antisymmetric bilinear carrying one gradient,

$$
\vec J=\frac{1}{4\pi i\nu_m}\,2\,\mathrm{Sc}\!\left(\tilde\Xi^{\dagger}\vec\nabla_\Phi\tilde\Xi-\left(\vec\nabla_\Phi\tilde\Xi\right)^{\dagger}\tilde\Xi\right).
$$

The pair satisfies

$$
\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec J=0 ,
$$

with $r'_t=t$ a length, as the corpus's phase $\exp\!\bigl(i(2\pi\vec\nu_{\Phi}\cdot\vec r-\omega r'_t)\bigr)$ requires. With $\vec J$ carrying a velocity beside $\rho$, both terms come out as $\lvert\tilde\Xi\rvert^{2}$ per unit time. Articles that normalise $\vec J$ differently write the law without the factor in front of the derivative; the identity in the next section is the same either way, because it is the statement that the current is orthogonal to the four-wave-number and does not depend on how the current is normalised.

It cannot be the quaternion norm, because the quaternion norm vanishes on the state module. The state module lies on the zero-divisor cone, so $\langle\tilde\Xi\rangle_{\natural}=0$ for every state while $2\,\mathrm{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)>0$. Checked on the idempotent $\tilde\Pi_{\mathrm{id},+}$ and on $\tilde\Pi_{\mathrm{id},+}(1+a\tilde{\vec e}_x)$: the determinant, which is the quaternion norm, is $0$ in both cases, while the doubled scalar part is $1.000000$, $1.090000$ and $3.890000$ at $a=0,\ 0.3,\ 1.7$. **A count built on the quaternion norm would count nothing**, and that is the precise sense in which the two arms of the duality rest on two different forms.

The number of derivatives in the density is the order of the equation in time, minus one. The Schrödinger and Dirac densities carry none and their currents carry one. The Klein–Gordon density carries one,

$$
\rho=\frac{i}{4\pi\nu_m}\left(\tilde\Xi^{*}\partial_{r'_t}\tilde\Xi-\tilde\Xi\,\partial_{r'_t}\tilde\Xi^{*}\right),
$$

and it is not positive definite: the positive- and negative-frequency branches carry $\pm\frac{f_{\mathrm{frq}}}{m}\lvert N\rvert^{2}$.


That equation is the particle statement. It says that a number is conserved: whatever leaves one region enters the next, and none is created. The number is the count of the thing the field describes, and the count is what a detector registers. Nothing in the equation refers to a wavelength, a phase or an interference pattern. The density is Hermitian and lies in $\mathbb{B}_{\Psi}$; the current is a real spatial vector and lies in $\mathbb{B}_{\Phi}$.

For a first-order equation it is the norm-preservation theorem written locally. *Unitarity from Centrality* proves the global form: a dynamics generated by a Hermitian element preserves the Hermitian norm, and the unit of that flow is forced into the centre. The continuity equation is that fact differentiated at each point, and the divergence theorem connects the two. For a second-order equation the global statement is not norm preservation, because there is no positive norm to preserve.

### The gradient form and the level set

The gradient form assigns a number to the derivative, and it is the operator that acts on the field. The product with the conjugate is the d'Alembertian outright, not merely its scalar part, because the product of an element and its quaternion conjugate is central:

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Box_\Phi ,
$$

and its symbol is $-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$. The centrality is one line: an element and its quaternion conjugate have opposite vector parts, so their product is $(a+\vec v)(a-\vec v)=a^{2}+\lvert\vec v\rvert^{2}$, a complex scalar for every element of $\mathbb{B}$, not only for $\tilde\Upsilon_{\Phi}$. That is why $\Box_\Phi$ is a scalar operator and not merely a scalar part. A wave equation is the statement that this form takes a fixed value:

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde F=0
\quad\longleftrightarrow\quad
\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}
\quad\longleftrightarrow\quad
\nu_t^{\prime\,2}-\nu_{\Phi}^{2}=\nu_m^{2}.
$$

That equation is the wave statement. It fixes a surface in wave-number space and says the field lives on it. The surface is the mass shell, its zero level is the light cone, and a field on it is a superposition of the plane waves whose labels lie on it. Nothing in the equation counts anything.

The level set is a norm's level set only where the symbol is homogeneous of degree two. That holds for the second-order relativistic equations, whose symbol is $-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$, and it fails for the Schrödinger equation, whose symbol is affine. The wave arm therefore reads *a fixed level set of the symbol*; the identity of that level set with a norm is a property of the equation, not of the transform, and the next-but-one section states the exception rather than hiding it.

### The two side by side

| | element form | gradient form |
|---|---|---|
| object | $ \tilde\Xi^{\dagger}\tilde\Xi $ | $ \tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural} $ |
| what it is | the Hermitian form | the quaternion norm |
| on the state module | positive definite | identically zero |
| differential statement | $ \partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec J=0 $ | $ \left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde F=0 $ |
| transformed statement | $ \omega\,\tilde\rho-2\pi\vec\nu_{\Phi}\cdot\tilde{\vec J}=0 $ | $ \tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2} $ |
| what it names | a conserved count | a fixed surface |
| what it counts | particles | wave crests |
| its limit | a second-order equation has no such density | a level with no real preimage |

The last line names the two limits. A second-order equation in time carries no positive conserved density of the single-element kind, which is the Klein–Gordon defect. A level $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$ with no real wave number is the evanescent region. Neither limit is a defect of the transform; both are properties of the forms.

Read together, the table is the duality. One form gives a number that is conserved in space and time. The other gives a number that is constant in wave-number space. The first is what a particle is, in this algebra: a conserved count. The second is what a wave is: a fixed surface of labels. The transform is the map between the statements, and it is exact because both are statements about numbers the transform preserves. The two numbers are not the same number, and that is why the map has content.

## The Switch

The transform carries one row of the table to the other in one step. Take the continuity equation and transform in space and time together. In the kernel of *Derivatives, Fields and Transforms*, the derivatives become $-i\omega$ and $+2\pi i\vec\nu_{\Phi}$, so

$$
\partial_{r'_t}\rho+\vec\nabla_\Phi\cdot\vec J=0
\quad\longmapsto\quad
-i\omega\,\tilde\rho+2\pi i\vec\nu_{\Phi}\cdot\tilde{\vec J}=0
\quad\Longleftrightarrow\quad
\omega\,\tilde\rho-2\pi\vec\nu_{\Phi}\cdot\tilde{\vec J}=0 .
$$

The sign is the corpus's phase, and it is worth naming because the other choice is common. A plane wave is written $\exp\!\bigl(i(2\pi\vec\nu_{\Phi}\cdot\vec r-\omega r'_t)\bigr)$ throughout the corpus, so the time derivative brings $-i\omega$ and each spatial derivative $+2\pi i\nu_{\Phi}$. A reader who uses $\exp(i\theta_{\mathrm{pwt}})$ time dependence gets $+i\omega$ and the opposite sign in every display below, with no change in content; *Derivatives, Fields and Transforms* states the same thing of the symbol, that its constant and its sign are fixed by the convention and that neither is claimed.

The angle is $\theta_{\mathrm{pwt}}$, a real frequency times a real interval, $\omega r'_t$, so the angle is real.

The image carries the frequency $\omega$, not $\nu_t^{\prime}$. The conjugate of $r'_t$ is $\nu_t^{\prime}=\omega/(2\pi)$, and the derivative with respect to $r'_t$ is what brings $\omega$; the intermediate display above keeps the factor of $2\pi$ visible. In element form the statement is that the current element $\tilde J_{\Phi}=i\tilde\rho\,e_t+\tilde{\vec J}$ and the wave-number element $2\pi\tilde\Upsilon_{\Phi}=2\pi i\nu_t'e_t+2\pi\vec\nu_{\Phi}$ have vanishing scalar pairing, with $\omega=2\pi\nu_t'$.

The derivative has become a dot product. The transformed continuity equation says that the current element $\tilde J_{\Phi}$ and the wave-number element $2\pi\tilde\Upsilon_{\Phi}$ have vanishing scalar pairing at each point of the wave-number plane separately. Written as a ratio it is $\omega\tilde\rho=2\pi\vec\nu_{\Phi}\cdot\tilde{\vec J}$, or $\tilde{\vec J}=\tilde\rho\,(\omega/(2\pi\lvert\vec\nu_{\Phi}\rvert^{2}))\vec\nu_{\Phi}$ on a single mode, which is the statement that the current follows the wave at the phase velocity. There is no derivative left and no integral left. Take the wave equation and transform it, and

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde F=0
\quad\longmapsto\quad
\left(-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}-4\pi^{2}\nu_m^{2}\right)\tilde F=0 .
$$

The operator has become a number. The bracket multiplies; it does not differentiate. On shell the bracket vanishes and the equation holds for every value of $\tilde F$, which is the algebraic form of the statement that the field is a superposition of on-shell plane waves.

Neither image is an equation for the state on its own. This is the objection to name, because a reader who knows that a density is bilinear will raise it. The transform of $\rho$ is not the product of the transforms of $\tilde\Xi$ and $\tilde\Xi^{\dagger}$; it is their convolution. So the algebraic continuity equation is linear in $\tilde\rho$ and $\tilde{\vec J}$ as fields in their own right, and quadratic in the modes of $\tilde\Xi$. The two statements are consistent and they are not the same statement. The algebra is exact where it is claimed, and the claim is narrow: it is an algebra for the current, not for the state.

Numerical check, on periodic data so that the spectral derivatives are exact. On a torus of side $2\pi$ with $N=64$ samples, lengths in units of $1/(2\pi\nu_m)$ and times in units of $1/(2\pi\nu_m)$, take the superposition of two modes of the free Schrödinger equation with $\nu_{\Phi}=1/\pi$ and $\nu_{\Phi}=3/\pi$, the modes of two and of six waves across the torus, and form $\rho$ and $\vec J$ from it. The continuity equation holds pointwise to $1.7\times10^{-13}$ relative, and its two-dimensional transform satisfies $|\omega\tilde\rho-2\pi\vec\nu_{\Phi}\cdot\tilde{\vec J}|=0$ to $4.4\times10^{-17}$ of $|\omega\tilde\rho|$ on every mode that carries weight, and on the two modes that carry it the ratio $\omega\tilde\rho/(2\pi\vec\nu_{\Phi}\cdot\tilde{\vec J})$ is $1.000000$. The transform variable is the frequency, and with the constants carried $\nu_t^{\prime}=\omega/(2\pi)$, so the comparison is the identification $\omega\leftrightarrow \nu_t^{\prime}$. The derivative and the dot product agree to machine precision, which is what the switch claims.

**The switch is not a physical process.** No measurement performs it, and no time evolution is involved. It is the statement that two descriptions of one state are related by a unitary map, and the physical content of the map is that neither description is privileged. That is the content of the word duality here, and it is why the word is defensible.

## Worked Case: The Schrödinger Equation

One substitution turns the quantum equation into the classical relation. In the corpus's form the equation is

$$
\frac{i}{2\pi}\,\partial_{r'_t}\tilde\Xi=\tilde H_{\Psi,\mathrm{ham}}\tilde\Xi ,
$$

which with $r'_t=t$ and $\frac{1}{2\pi}=m/(2\pi\nu_m)$ reads $\frac{i}{2\pi}\,\partial_{t}Ξ_{\mathrm{wfn}}=HΞ_{\mathrm{wfn}}$. For the scalar case with a constant potential,

$$
\frac{i}{2\pi}\,\partial_{t}Ξ_{\mathrm{wfn}}=-\frac{1}{8\pi^{2}\nu_m}\vec\nabla_\Phi^{2}Ξ_{\mathrm{wfn}}+VΞ_{\mathrm{wfn}}
\quad\longmapsto\quad
 f_{\mathrm{frq}}=\frac{\nu_{\Phi}^{2}}{2m}+V .
$$

Divide by $\frac{1}{2\pi}$ and the quantum has disappeared from the equation. What is left is

$$
E=\frac{p^{2}}{2m}+V ,
$$

the classical energy–momentum relation, with $E=f_{\mathrm{frq}}$ and $p=\nu_{\Phi}$. One point of bookkeeping, because the corpus counts energy from a different zero: $\omega$ here is the non-relativistic frequency, measured from the rest energy. Written against $\nu_t^{\prime}=E$, which includes the rest energy, the same symbol reads

$$
\nu_t^{\prime}-\nu_m-\frac{\nu_{\Phi}^{2}}{2\nu_m}=0
\quad\longleftrightarrow\quad
E-m=\frac{p^{2}}{2m}+V ,
$$

the corpus's ladder obtaining it by dividing the rest clock out, $e^{i\theta_{\mathrm{pha}}}=e^{-i\theta_{\mathrm{rst}}}\chi$, with $\theta_{\mathrm{pha}}=\xi_{\mathrm{pot}}$ the phase of the polar form, real because it is an argument. The two displays say the same thing, and a reader who drops $\nu_m$ is off by the rest energy.

The angle is $\theta_{\mathrm{rst}}=2\pi\nu_m r'_t$: the mass wave number and the real interval give a real angle.

**This is the one place in the corpus where the wave arm is not a level set of a norm.** The symbol above is affine: one term linear in $\nu_t^{\prime}$ beside a term quadratic in $\nu_{\Phi}$. Every quaternion norm is homogeneous of degree two in all four slots, so no element of $\mathbb{B}$ has that symbol as its norm, and the Schrödinger operator cannot be written as $\tilde\Upsilon\tilde\Upsilon^{\natural}$ for any single $\tilde\Upsilon$. The exact root of the relativistic condition is $\nu_t^{\prime}=\sqrt{\nu_{\Phi}^{2}+\nu_m^{2}}$, and the parabola touches the hyperbola to second order with the quartic error $-\nu_{\Phi}^{4}/(8\nu_m^{3})$: at $\nu_{\Phi}/\nu_m=0.01$ the exact difference is $-1.2499\times10^{-9}\nu_m$ against $-1.2500\times10^{-9}\nu_m$ from the leading term, a relative agreement of $5\times10^{-5}$. The surface is therefore strictly timelike and touches the light cone nowhere. The particle arm survives untouched; the wave arm becomes a level set of an affine symbol, and reading that level set as a mass shell is an approximation whose first correction is quartic.

The statement is exact and it is also a warning. The relation $E=p^{2}/(2m)+V$ is true of a classical particle, of a plane wave, and of every mode of the quantum field. What distinguishes the quantum case is not the relation but what the relation constrains: a single point in one case, a field carrying a superposition in the other. The relation is the alphabet, not the sentence.

Three checks, on periodic data with $N=64$ samples and the modes $2\pi\nu_{\Phi}=2$ and $2\pi\nu_{\Phi}=6$. The equation $i\partial_{t}Ξ_{\mathrm{wfn}}+\tfrac{1}{2}\partial_{x}^{2}Ξ_{\mathrm{wfn}}=0$ holds to $4.1\times10^{-14}$ relative, which is the substitution $i\omega\mapsto-\tfrac{1}{2}(2\pi\nu_{\Phi})^{2}=-2\pi^{2}\nu_{\Phi}^{2}$ verified as an operator identity on the modes. A Gaussian packet of width $2$ and mean wave number $2\pi\nu_{\Phi,0}=1$, propagated by the exact free kernel, tracks $\langle x\rangle-\langle x\rangle_{0}=2\pi\nu_{\Phi,0}t$ to $6.3\times10^{-12}$ after one width of travel and to $2.7\times10^{-11}$ after four, which is the group velocity $\partial\omega/\partial(2\pi\nu_{\Phi})=2\pi\nu_{\Phi,0}/m$ read off the centroid. The residual of the equation itself is at the same level, $10^{-16}$.

One check with the mass kept, on a torus where the three numbers are commensurate. Take $2\pi\nu_m=4$. The mode $2\pi\nu_{\Phi}=3$, $2\pi\nu_t^{\prime}=5$ is on shell, and the symbol of $\Box_\Phi-4\pi^{2}\nu_m^{2}$ vanishes on it exactly: $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-16/(4\pi^{2})=-\nu_m^{2}$, so $-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}-4\pi^{2}\nu_m^{2}=0$. The mode $2\pi\nu_{\Phi}=3$, $2\pi\nu_t^{\prime}=4$ is off shell and the same symbol is $-9$, which is exactly the eigenvalue of $\Box_\Phi-4\pi^{2}\nu_m^{2}$ on it, while the mode's own norm is $-7/(4\pi^{2})$. The same holds at $2\pi\nu_{\Phi}=6$, $2\pi\nu_t^{\prime}=10$, $2\pi\nu_m=8$, where $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-64/(4\pi^{2})$ and $-\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}-\nu_m^{2}=0$. The level set is not an approximation: on commensurate modes the arithmetic is exact, and the integers are $3,4,5$.

The last check is the classical relation in motion. The centroid moves at the group velocity because the dispersion relation is quadratic, and a quadratic dispersion relation is the statement $E=p^{2}/(2m)$ differentiated. A reader who wants the classical equation back does not need to take a limit; the derivation is one differentiation of the algebraic relation the transform already produced.

The relativistic case is the same move with a different symbol, and it is the cleanest instance of the gradient arm. Take the Klein–Gordon equation $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0$. The gradient's form is $-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$ and the fixed level is $-\nu_m^{2}$, so the transform gives one equation between numbers,

$$
\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}
\quad\Longleftrightarrow\quad
\nu_t^{\prime\,2}-\nu_{\Phi}^{2}=\nu_m^{2},
$$

and that is the whole of the dispersion theory of the free field. Nothing is expanded, nothing is truncated, and no limit is taken: the hyperbola is the level set, exactly, at every value of the wave number.

Putting $E$, $\vec p$ and $m$ back gives the mass shell, and the only work is clearing $\frac{1}{4\pi^{2}}$. With $\nu_t^{\prime}=E$ and $\vec\nu_{\Phi}=\vec p$ the display becomes

$$
E^{2}-\lvert\vec p\rvert^{2}=m^{2}.
$$

The same triangle is obtained from the other side, and the two derivations share no step. *The Three Wavenumbers of a Particle* divides the four-momentum by $h$, $\tilde\Upsilon_{\Phi}=\tilde P_{\Phi}$, and reads the three numbers off the quotient: the coordinates are $E$ and $\vec p$, and the third is the value the element's norm must take, $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_m^{2}$. That is the particle arm computing the norm, and it lands on the same hyperbola the wave arm fixes. The two derivations meet because they are the two arms of one identity, and the meeting is what this article is about.

The three numbers are the same kind of number, which is the point of writing them as one element. $\nu_t^{\prime}$, $\lvert\vec\nu_{\Phi}\rvert$ and $\nu_m$ are all inverse lengths, all coordinates or coefficients of one element of $\mathbb{B}$, and the mass shell is the statement that the first two form a right triangle with the third. Restoring the energy and momentum rescales the time coordinate — $\nu_t^{\prime}$ is $E$ and $\lvert\vec\nu_{\Phi}\rvert$ is $\lvert\vec p\rvert$ — and leaves the form $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_t^{\prime\,2}+\nu_{\Phi}^{2}$ exactly as it was. A reader who expects the structure to change with the units will look for it in the wrong place.

## Where the Transcription Stops

**The algebra is algebraic exactly when the coefficients are constant, and centrality is a separate question.** The kernel is a scalar, so a constant left multiplier passes through the transform whether it is central or not. Centrality buys not the algebra but the *scalarity* of the algebra: a central symbol is a number at each wave number and may be divided by, while a non-central one leaves an equation in the algebra, solved by inverting the element, whose solvability is a determinant condition. The norm of a non-central multiplier is central all the same, so a constant non-central potential translates the shell instead of complicating it:

$$
s(\tilde\Upsilon_{\Phi}+\kappa\tilde A_{\Phi})=s(\tilde\Upsilon_{\Phi})+2\kappa\,\mathrm{Sc}\bigl(\tilde\Upsilon_{\Phi}\tilde A_{\Phi}^{\natural}\bigr)+\kappa^{2}s(\tilde A_{\Phi}),
$$

verified to $5.6\times10^{-17}$, with the same hyperboloid translated to centre $-\kappa\tilde A_{\Phi}$.

| coefficient | image of the operator | what the equation becomes |
|---|---|---|
| constant and central | a number | a scalar algebraic equation |
| constant and non-central | an element whose norm is a number | an algebraic equation; the shell is translated, not destroyed |
| polynomial in position, degree $n$ | an $n$-th order derivative in the wave number | a differential equation in $\nu_{\Phi}$, closed by a finite recursion |
| varying in space, not polynomial | a convolution | no multiplier, so no algebraic form |
| periodic in space | a finite matrix | an algebraic eigenvalue problem |

The boundary has rungs, and its rung is the degree. "Varying in space" is not one case but a ladder, because a polynomial coefficient of degree $n$ multiplies the transformed equation by a polynomial in $\nu_{\Phi}$ of degree $n$, and multiplication by a power of the wave number is a derivative: the image of the operator is a differential operator in $\nu_{\Phi}$ of order $n$, and a finite-order equation in the wave number is closed by a finite recursion. Degree zero is the free equation and the whole of this article. Degree one is the Dirac oscillator, whose operator in the wave number is $\partial_{\jmath_{\Phi}}$, which generates translations of the transform: a constant potential translates the symbol and a linear potential translates the state, and the two facts are one derivative apart, which is why a linear potential shifts every level by the same amount and none of the spacings. Degree two is the harmonic oscillator, whose second-order equation in the wave number closes a three-term recursion and whose solutions are the Hermite functions.

Off the ladder nothing closes, and the corpus's choice of method follows from the rung it is standing on. A coefficient that is not a polynomial has an image of infinite order: $1/r$ transforms to a multiple of $1/(2\pi\nu_{\Phi})^{2}$, which is multiplication by $(-\Delta_\Phi)^{-1}$, so no recursion terminates — which is why the Coulomb problem of the series goes to the Duru–Kleinert transformation and not to the transform. The same order governs regularity from the other end. Multiplying a transform by $(i\nu_{\Phi})^{m}$ lowers the order of its decay by $m$ and can never raise it, so a polynomial symbol makes a field rougher by exactly its degree and never smoother, and a shock needs the convolution that no polynomial supplies.

The fourth row is the boundary of the method, and it is a boundary rather than a defect. A field strength is a derivative of a potential, so it is the varying case, and the transform has no multiplier to offer for it. That is why the transform cannot produce a Lorentz force, and why the corpus sends uniform data to the transform and varying data to the eikonal. The first two rows are its ordinary case: the mass is central, the potential in the examples is constant, and the field strength, where it appears in an equation rather than as a source, is a constant element.

The fifth row is the useful one. A coefficient periodic with period $q$ cells does not produce a convolution of unbounded support; it produces a $q\times q$ matrix, because the periodicity folds the wave number onto a finite set of representatives. That is why lattice problems stay solvable in wave-number space and why the reciprocal lattice is finite at each flux. It is the place where a varying coefficient still gives a finite algebraic problem rather than a convolution, and it is the reason the corpus can treat a lattice at all.

## When the Wave Dies

If the gradient description is switched off, the element description is left intact, and that is a derivation of particle conservation from the other side. *The Non-Quantum Limit of the Biquaternion Model* writes the state as an amplitude and a phase, $\tilde\Xi=A\exp\left(2\pi\nu_miS/m\right)\xi$, and substitutes. Two real equations follow and the article states their status plainly: neither is an approximation. The first is the Hamilton–Jacobi equation once its quantum term is dropped. The second is the continuity equation, and the article says of it that it was never approximated.

That asymmetry is the point of this article. The wave equation degrades: dropping the quantum potential $Q$ turns a second-order equation into a first-order one, and the parameter that measures the degradation is $\epsilon=1/(2\pi\nu_{\Phi}L)$. The conservation law does not degrade at all. It was not an approximation of the wave description; it was the element description, and the element description does not depend on the phase.

So the non-quantum limit obtains particle conservation a second time, by a different route. One route is the flow of the exact continuity equation, which the limit does not touch. The other is the ray picture, in which trajectories are the characteristics of that flow. The article records that a trajectory is a single characteristic of the flow rather than the flow itself, which is the same statement: the count survives the limit and the phase does not.

The numbers are the article's own. For the electron at $\beta=0.01$ the mass wave number is $\nu_m=1.670\times10^{-23}$ and the momentum wave number is $\nu_{\Phi}=1.670\times10^{-25}$, so at $L=2.468\times10^{25}$ the parameter is $\epsilon=3.86\times10^{-2}$. The Gaussian ratio agrees with a fourth-order difference of the quantum term at one hundred values to $1.4\times10^{-6}$, so the term that is dropped is measured rather than asserted.

One caution, because the two words are not synonyms, and the corpus is careful about it. The non-quantum article states the two removals as one: the limit takes a wave to its rays *and the second partition with it*, so the removal belongs to the propagation rather than to the description. *The Quantum–Classical Divide in the Biquaternion Framework* supplies the count that the removal matches — two projective measurements for the quantum case, one measurement plus one $*$-unitary filtering for the classical one — and it says nothing about wavelengths. This article does not derive either statement from the other, and it does not need to, because the two are separate. One distinction is worth making explicit here: the identity is exact on both sides of the limit, and the physical realisation is not. The transform relation between the two forms holds whatever the state, before and after the limit, because it is an algebraic identity and no limit touches it. What the limit changes is which arm a state occupies: a ray sits on the particle arm with no wave arm in reach. So the exactness claimed throughout this article is the exactness of the identity, and it should not be read as the claim that a classical ray still carries both arms.

## Where the Duality Lands

Each article of the corpus occupies one side of the table, or the switch between the sides. That is the reason the general statement is filed before them and above both quantum sections: every one of them is a particular instance of it, on one side of the non-relativistic/relativistic split or the other.

| article | which arm |
|---|---|
| *Derivatives, Fields and Transforms* | the switch itself: the kernel, the symbol, the root |
| *The Three Wavenumbers of a Particle* | the label: the four-momentum divided by $h$ |
| *The Schrödinger Equation in Biquaternionic Form* | the element arm: the state and its norm |
| *The Free Particle and Wave Packets in Biquaternionic Form* | both arms at once, on one packet |
| *The Biquaternion d'Alembertian and Its Green's Functions* | the gradient arm: the operator and its inverse |
| *Maxwell's Equations in the Biquaternionic Formulation* | the gradient arm, first order: the symbol is the element $i\tilde\Upsilon_{\Phi}$ itself, so the equation is inverted off the cone and constrains its source on it |
| *Unitarity from Centrality* | the element arm, globally: norm preservation |
| *Noether's Theorem in Biquaternionic Form* | the element arm, from symmetry: the current |
| *Hamiltonian Field Theory in Biquaternionic Form* | the element arm, for energy: the continuity equation |
| *One-Dimensional Scattering in Biquaternionic Form* | both arms: flux against the level set |
| *The Non-Quantum Limit of the Biquaternion Model* | the switch-off: the gradient arm withdrawn |

The Maxwell row deserves the extra clause, because "a determinant rather than a level" is compressed. Transforming $\tilde\nabla_\Phi\tilde F=-Z\,\tilde J_{\Phi}$ gives $i\tilde\Upsilon_{\Phi}\,\mathcal{F}[\tilde F]=-Z\,\mathcal{F}[\tilde J_{\Phi}]$, an equation in the algebra with the symbol as the coefficient. The transform of a field is written $\mathcal{F}[\tilde F]$, as *Biquaternion Continuous Harmonic Analysis* writes it, and never as a mark on the field: a caret carries a power, a conjugation, a transposition and a construction. There is no number to set a level on: the symbol is an element, and the equation is solved by inverting it, $\mathcal{F}[\tilde F]=-Z\,(i\tilde\Upsilon_{\Phi})^{-1}\mathcal{F}[\tilde J_{\Phi}]$. Whether that inverse exists is a determinant question. Off the cone $\tilde\Upsilon_{\Phi}$ is invertible and the solution is unique. On the cone it is a zero divisor and the map loses rank, from three complex dimensions to two, checked on the $3/3$ and $4/4$ pairs.

The constraint the corpus prints is the cokernel of that map, and it is also the transformed continuity equation. Because the field is a pure vector, the symbol carries three complex dimensions into four, so off the cone it has a cokernel of exactly one complex dimension. The functional that spans it is $\mathcal{F}[\tilde J_{\Phi}]\mapsto i\,\mathrm{Sc}(\tilde\Upsilon_{\Phi}^{\natural}\mathcal{F}[\tilde J_{\Phi}])$, which is the symbol of $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi})$ — the corpus's integrability condition, term for term, and it annihilates the image to $10^{-15}$ while the unconjugated functional does not. Evaluated on $\tilde J_{\Phi}=i\rho\,e_{t}+\vec J$ it reads $\vec\nu_{\Phi}\cdot\mathcal{F}[\vec J]=\nu_t^{\prime}\,\mathcal{F}[\rho]$, which with $\nu_t^{\prime}=\omega/(2\pi)$ is $\omega\,\mathcal{F}[\rho]=2\pi\vec\nu_{\Phi}\cdot\mathcal{F}[\vec J]$: the transformed continuity equation of this article, to the identity. Charge conservation is not a second law standing beside the field equation. It is the compatibility of the field equation, and the transform shows the two statements are the same one. On the cone the rank drops and the cokernel becomes two-dimensional; that is the wave-number form of the statement that a front carries an extra condition. This is the precise sense in which a first-order equation constrains its source where a second-order one fixes a level set.

The pattern is not a coincidence of organisation. In each row the object on the left of the transform is a differential statement and the object on the right is a number or a matrix. The table is the corpus's list of contents read as a table of forms.

## Limits

The unitarity is asserted on a domain the corpus has not closed. *Derivatives, Fields and Transforms* states the transform pair as invertible on functions of non-vanishing norm, sufficient on $\mathbb{B}_{H}$, exact on $\mathbb{B}_{\Phi}$ away from the cone, and open for a function that takes zero-divisor values on a set of positive measure. The state module is that open case: every state of the corpus is a zero divisor. So the unitarity used here is exact wherever the two descriptions are related by a transform pair, and on the states themselves it is a stated hypothesis and not a theorem. No display below leans on the difference, because each is an identity between numbers on the modes that carry weight, and a mode is a character, whose own transform is a delta.

The transform is a change of basis and nothing more. It does not select a description, predict a measurement, or supply a dynamics. Every claim in this article is an identity, and an identity cannot be wrong about nature; it can only be irrelevant to a question. The question it answers is which of two descriptions a given equation is written in.

Constant coefficients are required for the algebraic interpretation. The rows of the table in *Where the Transcription Stops* that are not algebraic are not failures of the transform, they are the transform's honest output. A reader who applies the algebraic interpretation to a varying coefficient will get a convolution and should expect one.

The element arm is bilinear, so it does not diagonalise. The transform of a density is a convolution, and no amount of algebra removes that. The conservation law is algebraic in the density and the current as separate fields, which is weaker than being algebraic in the state.

The count is a count of charge, not of probability, in the second-order case. The Klein–Gordon density is indefinite, so the word particle in this article means a conserved quantum number. Where the count is a probability, it is because the equation is first order in time and the Hermitian form is definite on the state module; the corpus's Klein–Gordon article states the distinction and the resolution, which is field quantisation and not a change of algebra.

The word particle means a conserved count, not a trajectory. A trajectory needs the ray limit and the ray limit needs $\epsilon$ small, which is a condition on the state and not on the algebra. The word is used in the counting sense throughout, and *When the Wave Dies* is where the two senses meet.

The indefiniteness is posited, not derived. The form $\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}=-\nu_t^{\prime\,2}+\nu_{\Phi}^{2}$ has the Minkowski sign because the material sector is defined that way. The duality does not depend on the sign; the identification of the zero level with the light cone does.

No claim of novelty in physics. The Fourier pair, the bandwidth theorem, the diagonalisation of the derivative and the mass shell are standard. The organisation into two forms and the interpretation of the two as the two arms of one duality are the corpus's, and they are an interpretation of identities, not a new identity.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

The duality is a change of basis. A Fourier transform is unitary, so the wave description and the particle description carry the same content, and there is nothing for an object to switch between.

The algebra supplies the two descriptions as two quadratic structures, and they are different structures. The Hermitian form on the state gives a density whose local conservation is the continuity equation: that is the particle arm, a conserved count. The quaternion norm of the gradient gives the d'Alembertian, whose fixed level is the wave equation: that is the wave arm, a fixed surface in wave-number space. The first is definite on the state module and the second vanishes there, so the two arms cannot rest on one form.

The density carries as many derivatives as the equation has time derivatives, minus one. None for Schrödinger and Dirac, one for Klein–Gordon, and the Klein–Gordon one is indefinite, which is why a second-order equation has no positive single-element count.

The transform is the switch between them. It turns the divergence into the dot product $\omega\tilde\rho-2\pi\vec\nu_{\Phi}\cdot\tilde{\vec J}=0$, verified to $4.4\times10^{-17}$, and it turns the operator into the number $-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}-4\pi^{2}\nu_m^{2}$, verified to $1.0\times10^{-13}$ on the massless cone and exactly on the commensurate modes $3,4,5$.

The Schrödinger case is the elementary instance, and the one exception. One substitution gives $E=p^{2}/(2m)+V$ from $\frac{i}{2\pi}\partial_{t}Ξ_{\mathrm{wfn}}=HΞ_{\mathrm{wfn}}$, with the operator identity closing at $4.1\times10^{-14}$ and the group velocity read off a packet centroid to $6.3\times10^{-12}$. Its symbol is affine rather than quadratic, so here the wave arm is a level set of an affine function and reading it as a mass shell costs a quartic correction.

The transcription is algebraic exactly when the coefficients are constant. Constancy, not centrality, is the boundary: a constant non-central potential passes through and merely translates the shell, a varying coefficient gives a convolution and no multiplier, and a periodic one gives a finite matrix.

The checks, in one place. Each residual below verifies one claim, and the claim it verifies is named. The article does not repeat a check that adds nothing to a named claim; the elementary cases are given because they are the ones a reader can redo by hand.

| what is checked | how | residual |
|---|---|---|
| the density is not the quaternion norm | determinant against trace on the state module | $0$ against $1.000000$ to $3.890000$ |
| the continuity equation, pointwise | two Schrödinger modes, $N=64$ | $1.7\times10^{-13}$ |
| its transform, the dot product | the same data, in $\nu_{\Phi}$ | $4.4\times10^{-17}$ |
| $\Box_\Phi\mapsto-4\pi^{2}\tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural}$ | massless cone, random modes | $1.0\times10^{-13}$ |
| the level set itself | $3,4,5$ with $2\pi\nu_m=4$ | exact |
| a constant non-central potential | translated shell | $5.6\times10^{-17}$ |
| the Schrödinger operator identity | $\nu_{\Phi}=2,6$, periodic | $4.1\times10^{-14}$ |
| the group velocity | packet centroid, one width of travel | $6.3\times10^{-12}$ |
| the affine correction | $\nu_{\Phi}/\nu_m=0.01$ | $-1.2499\times10^{-9}\nu_m$ against $-1.2500\times10^{-9}\nu_m$ |

**Withdrawing the wave arm leaves the particle arm exact.** The non-quantum limit drops the quantum potential and keeps the continuity equation unapproximated, which is why that limit obtains particle conservation a second time, by a different route.

## Summary of Notation

| symbol | meaning |
|---|---|
| $ \tilde\Xi $ | a field, an element of $\mathbb{B}$ or of a sector |
| $ \tilde\Xi^{\dagger} $ | the adjoint on the state module, used to build the density |
| $ \tilde\Xi^{*} $ | the algebra's Hermitian conjugation, used in the current and in the Klein–Gordon density |
| $ \tilde\Xi^{\natural} $ | the quaternion conjugate, used to build the norm |
| $ \mathbb{B} $ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $ \tilde\nabla_\Phi $ | the gradient, the time derivative plus the three spatial ones |
| $ (\tilde\nabla_\Phi)^{\natural} $ | its conjugate, whose product with it is $\Box_\Phi$ |
| $ \Box_\Phi $ | the d'Alembertian in the material coordinates |
| $ \tilde\Upsilon_{\Phi} $ | the wave-number element $i \nu_t^{\prime}e_{t}+\vec\nu_{\Phi}$ |
| $ \nu_t^{\prime} $ | energy wave number, $E=\omega/(2\pi)$ |
| $ \omega $ | angular frequency, the transform variable conjugate to $t$ |
| $ \vec\nu_{\Phi} $ | momentum wave number, $\vec p$ |
| $ \nu_{\Phi} $ | its modulus |
| $ \nu_m $ | mass wave number, $\nu_m$ |
| $ \tilde\Upsilon_{\Phi}\tilde\Upsilon_{\Phi}^{\natural} $ | the quaternion norm of the wave number, $ -\nu_t^{\prime\,2}+\nu_{\Phi}^{2} $, and $ -\nu_m^{2} $ on shell; the symbol of the d'Alembertian |
| $ \rho $ | density of the element form |
| $ \vec J $ | current of the element form, one gradient, in $\mathbb{B}_{\Phi}$ |
| $ \epsilon $ | $ 1/(2\pi\nu_{\Phi}L) $, the non-quantum parameter |
| $ L $ | the length over which the amplitude varies |

## Further Reading

- [The Derivative, the Field and the Transform](../articles_physics/the-derivative-the-field-and-the-transform.html), for the kernel, the root, the transform pair, the symbol and the vanishing-norm obstruction used in the section on the switch.
- [The Three Wavenumbers of a Particle](../articles_physics/the-three-wavenumbers-of-a-particle.html), for the division of the four-momentum by $h$ that gives the label of the transform.
- [The Schrödinger Equation in Biquaternionic Form](../articles_physics/the-schrodinger-equation-in-biquaternionic-form.html), for the element arm in its own right.
- [The Free Particle and Wave Packets in Biquaternionic Form](../articles_physics/the-free-particle-and-wave-packets-in-biquaternionic-form.html), for both arms on one packet, the case the third check of this article samples.
- [The Biquaternion d'Alembertian and Its Green's Functions](../articles_physics/the-biquaternion-dalembertian-and-its-greens-functions.html), for the gradient arm and its inverse.
- [Relations between the N Norm and Spectral Regularity and Degeneracy: The Group of Invertibles, the Cone and the Orders](../articles_physics/relations-between-the-n-norm-and-spectral-regularity-and-degeneracy-the-group-of-invertibles.html), for the global form of the element arm and the centrality of the unit.
- [Noether's Theorem in Biquaternionic Form](../articles_physics/noethers-theorem-in-biquaternionic-form.html), for the current whose divergence is the conservation law.
- [The Non-Quantum Limit of the Biquaternion Model](../articles_physics/the-non-quantum-limit-of-the-biquaternion-model.html), for the withdrawal of the wave arm and the exact survival of the continuity equation.
- [The Quantum–Classical Divide in the Biquaternion Framework](../articles_physics/the-quantum-classical-divide-in-the-biquaternion-framework.html), for the count that separates the two words and why wave phenomena are not it.
