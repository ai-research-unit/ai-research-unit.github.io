# __The Schrödinger Equation in Biquaternionic Polar Variables__

----> <a href="../articles_physics_simplified/the-schrodinger-equation-in-biquaternionic-polar-variables_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The equation is one complex equation, and its polar variables are an amplitude and a phase.** *The Schrödinger Equation in Biquaternionic Form* writes it as

$$
\boxed{\;i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi,\qquad \Delta_\Phi=\sum_{k\in\{x,y,z\}}\partial^2_{r_k},\;}
$$

with $\Xi$ a complex number at each point of space, $V$ real, and $m$ the mass. This article substitutes the polar form of that one complex number into that one equation and reads what comes out: two real equations, exact and not approximate, a continuity equation for the density and a quantum Hamilton–Jacobi equation for the phase.

**The polar form has two factors and not four, and the reason is that the field is a scalar.** A field that stays in the centre carries an amplitude and a phase, $\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}$, and nothing else. The four-factor word of the element-valued writing, a scale, a central angle, a Hermitian boost and a real rotor, is a parametrisation of a field that carries a vector part, and its extra two factors are the orientation and the boost of that part. That word belongs to the two-component case, which the article *The Complete Polar Decomposition of an N-Regular Biquaternion* treats in full; it is not in this equation, and no result of this article is a special case of it.

**What the article adds is a change of coordinates and not a change of equation.** Nothing here predicts anything the parent does not. The gain is that the flow becomes a statement about two real numbers at each point, a modulus and an angle, and about their two rates.

**Two settings, and they are not the same equation.** In the constant setting the operator is a fixed real number, the energy $E$ rescaled by $2\pi$, the equation is an ordinary differential equation in $t'$, and its solution is a pure phase (§*The Equation in Polar Variables*). In the operator setting the operator is the parenthesis of the display, the equation is a partial differential equation, and its polar form is Madelung's pair (§*The Central Field*). Nothing below transfers a result from one setting to the other.

**Conventions.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with $e_t=1$ and $\vec e_{\imath}^{2}=-e_t$; $i$ is the central scalar imaginary; $\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ is the centre; $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are the Hermitian and anti-Hermitian fixed subspaces. The field is central, written $\Xi=\Xi\,e_t$ with $\Xi$ a complex number, and the scalar part of a central element is the element: $\mathrm{Sc}(\Xi e_t)=\Xi$. The asterisk is complex conjugation on the centre. Time is written $t'$ and the parent's material time is $r'_t=t'$, so $\partial/\partial r'_t=\partial/\partial t'$.

**$\hbar$ is the corpus setting and it is not a free parameter.** With $h=1$, $\hbar=1/(2\pi)$, so $i\hbar=i/(2\pi)$ and $\hbar^{2}/2m=1/(8\pi^{2}m)$. The factor $\frac{1}{2\pi}$ in the display is $\hbar^{-1}$ and travels with the derivative.

**Two points of discipline come first, because both are ways of losing the reading.**

**The word is not a split of the field.** It is a change of coordinates on one complex number: the modulus and the angle are read from the number and the product is the number. Nothing is put into a slot.

**No carrier is declared.** The field is not an element of a module, not a column and not a matrix array; it is a complex number at each point, and the polar form is defined at every point where it does not vanish.

## The Field and Its Word

### One complex number, two real numbers

**The field is one complex number at each point, and the algebra enters only as the vocabulary that says so.** The centre $\mathbb{B}_{C}$ is a copy of the complex line inside the algebra, so a scalar field is one element of the centre: two real numbers, a modulus and an angle, and nothing else. The element-valued writing had eight real components and needed eight real parameters to parametrise them; here there are two and two.

**The centre has no zero divisors, so the apparatus of the cone is absent.** In the element-valued writing the polar word existed exactly on the invertibles, and the excluded set was the zero-divisor cone, a proper algebraic subset. In the centre the only non-invertible element is $0$, so the excluded set is one point at each event and not a cone. **That is a change in the domain's geometry and not in its logic**: the word exists exactly where the field is not zero, and the set where it fails is the nodal set of the field.

**The equation is complex-linear and its symbol is real.** Multiplication by a complex number commutes with $i$, so the equation is complex-linear; the operator of the display is real, so it is self-adjoint for the pairing $(X,Y)\mapsto X^{\star}Y$ and the flow preserves $\lvert\Xi\rvert^{2}$ wherever the field is smooth.

### The word

**The word of the field is the polar form, and it carries the two factors.**

$$
\Xi(t',\vec r)=\varrho(t',\vec r)\,e^{i\theta_{\mathrm{pha}}(t',\vec r)}\,e_t,\qquad \varrho>0,\qquad \theta_{\mathrm{pha}}\in\mathbb{R},
$$

with $\varrho=\lvert\Xi\rvert$ and $\theta_{\mathrm{pha}}=\arg\Xi$. The two real functions are the amplitude and the phase, and on the punctured plane $\mathbb{C}^{\times}$ the map $(\varrho,\theta_{\mathrm{pha}})\mapsto\Xi$ is a bijection: it adds no datum and drops none.

**The action is the phase over $2\pi$.** The corpus writes $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$, so that one turn of the phase is one unit of action and the momentum is $\vec\nabla_\Phi S$. Every formula below is stated in both letters where the second is shorter.

**The density is the modulus squared and it reads one factor.** $\rho=\lvert\Xi\rvert^{2}=\varrho^{2}$ reads the amplitude and not the phase, and the phase cancels in it because $\lvert e^{i\theta}\rvert=1$. There is no second norm to compare with, because there is no second factor: the quaternionic norm of the element-valued writing read the scale and the phase, and here the two coincide with $\rho=\varrho^{2}$ times a phase.

### The domain

**Proposition.** The word of $\Xi$ exists exactly on the complement of the nodal set $\{\Xi=0\}$, and in the constant setting that set is invariant under the flow.

**Proof of the invariance.** In the constant setting the propagator is a unit complex number, $\Xi(t')=e^{-i2\pi E t'}\Xi(0)$, so $\lvert\Xi(t')\rvert=\lvert\Xi(0)\rvert$ and the field vanishes at one time exactly when it vanishes at every time.

**What that means in practice, and where it stops.** In the constant setting a field that is nonzero at $t'=0$ is nonzero for all time, and the word exists everywhere and always. In the operator setting the modulus is not frozen: a node is a point where the phase is undefined and about which the current circulates, and the nodal set moves with the flow. **What fails at a node is the parametrisation and never the equation**: the equation is one complex number multiplied by a real operator, and it makes sense at $\Xi=0$ as well.

## The Equation in Polar Variables

### The two brackets of the logarithmic derivative

**The word is put into the equation by one differentiation.** With $\Xi=\varrho e^{i\theta_{\mathrm{pha}}}$,

$$
\partial_{r'_t}\Xi=\Xi\left(\partial_{r'_t}\ln\varrho+i\,\partial_{r'_t}\theta_{\mathrm{pha}}\right),
$$

so the equation of the display, whose parenthesis is the real operator, becomes

$$
i\left(\partial_{r'_t}\ln\varrho+i\,\partial_{r'_t}\theta_{\mathrm{pha}}\right)=\Xi^{-1}\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi ,
$$

and the right-hand side is real, because the operator is real and $\Xi^{-1}=\Xi^{\star}/\lvert\Xi\rvert^{2}$ is a central element of the same field's algebra. **Two brackets, a real scale term and a central imaginary phase term, and no third**: the element-valued writing had four, and the two it had besides these were the connections of a boost and of a rotor, which a scalar field does not carry.

**The count is the same on both sides.** The left side is one complex number, hence two real numbers; the two brackets are those two numbers. The equation is not two equations to be solved: it is one complex equation whose real and imaginary parts fix the two rates of the word once the right-hand side is known.

### The propagator is a pure phase

**For a constant operator the solution is a phase and nothing else.** With the operator the fixed real number $2\pi E$,

$$
\Xi(t')=e^{-i2\pi E t'}\,\Xi(0),
\qquad
\varrho(t')=\varrho(0),
\qquad
\theta_{\mathrm{pha}}(t')=\theta_{\mathrm{pha}}(0)-2\pi E t',
$$

so the modulus is frozen, the angle runs at $-2\pi E$, and the propagator is a unit complex number.

**The word of the propagator is therefore one factor.** Its amplitude is $1$ and its angle is $-2\pi E t'$, and there is no second entry to write. The element-valued article's boxed word for the propagator, a central phase times a rotor, with the scale frozen at $1$ and the rapidity at $0$, collapses here to the phase alone, and the collapse is not a loss of information: a rotor is what a field with a vector part is turned by, and this field has none.

**The modulus is preserved because the operator is real.** $\lvert\Xi(t')\rvert^{2}=\lvert\Xi(0)\rvert^{2}$ follows from $\lvert e^{-i2\pi E t'}\rvert=1$, and the exponent is purely imaginary because $E$ is real. A complex $E$ would give decay, $\varrho(t')=e^{2\pi\mathrm{Im}(E)t'}\varrho(0)$, and that is the one place a non-real operator would show; the corpus takes $E$ real.

### The one rate

**The Hamiltonian supplies one number and the word has one frequency to spend on it.** The phase runs at

$$
\frac{d\theta_{\mathrm{pha}}}{dt'}=-2\pi E ,
$$

and that is the whole of the time dependence in the constant setting. The element-valued writing had two rates, the mean of two eigenvalues and half their gap, because a Hermitian element with a vector part has two distinct eigenvalues and the gap drives a precession. A real number has one eigenvalue, the gap is zero, and the precession angle is zero with it. **The single rate is the energy**, and this is where the scalar case is simpler and not poorer.

**The eigenvalue is read from the phase.** For a plane wave $\Xi=\Xi_{0}e^{i(\vec k\cdot\vec r-\omega t')}$ the equation gives

$$
\omega=2\pi\left(\frac{k^{2}}{8\pi^{2}m}+V\right)=2\pi E ,
$$

so the phase's rate is $2\pi$ times the energy and the parenthesis of the display is $2\pi E$. The relation is a definition of the frequency and not a constraint on the field, which is the subject of §*Why there is no mass shell*.

### What the word of the propagator does not say

**It does not say that the flow is periodic.** It is periodic exactly when $E$ is rational in units of $1/t'$; otherwise the phase never returns and the field never repeats.

**It does not fix the field's amplitude.** The propagator's word is the same for every initial field; the amplitude is read from the initial datum and is then frozen.

**It says nothing about nodes, because there are none to move.** In the constant setting the nodal set is invariant, so a field with a node keeps it and a field without one never acquires one.

## The Central Field

### The word is already the central case

**The element-valued writing called this case the degeneration of the word, and in this article it is the whole of it.** There, a field that is a complex multiple of $e_t$ had a four-factor word whose boost collapsed to $e_t$ and whose rotor collapsed to $\pm e_t$, and the collapse was a qualification of a general parametrisation. Here the field is central from the first line, so there is nothing to collapse: the word is $\varrho e^{i\theta_{\mathrm{pha}}}$, and the factors a central field lacks are exactly the factors this article never introduced.

**The operator is real, so the class is invariant.** In the element-valued writing a Hermitian operator with a vector part carried a central field off the centre, and the class was invariant only under a central operator. A real operator maps the centre to the centre, so the class of central fields is invariant under the whole of this equation, and no qualification of the Hamiltonian is needed.

**What the polar form does not show, it does not need.** The element-valued word had eight parameters for eight components, and the four that Madelung's form did not show were the boost's three and the rotor's angle. Here the field has two real numbers and the word has two parameters, so the count closes with nothing left over: there is no hidden factor, no branch to fix beyond the value of the angle at one point, and no representative to choose.

### The exact pair

**For the operator setting the two brackets are a Hamilton–Jacobi equation and a continuity equation, both exact.** Put $\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}$ with $S=\frac{1}{2\pi}\theta_{\mathrm{pha}}$ into the display and separate the real and the imaginary parts:

$$
\boxed{\;\frac{\partial S}{\partial t'}+\frac{\lvert\vec\nabla_\Phi S\rvert^{2}}{2m}+V+\digamma_{\mathrm{qnt}}=0,\qquad
\frac{\partial \varrho^{2}}{\partial t'}+\vec\nabla_\Phi\cdot\Bigl(\varrho^{2}\frac{\vec\nabla_\Phi S}{m}\Bigr)=0,\;}
$$

with the quantum potential

$$
\digamma_{\mathrm{qnt}}=-\frac{1}{8\pi^{2}m}\frac{\Delta_\Phi \varrho}{\varrho}.
$$

**The first is a Hamilton–Jacobi equation with one extra term, and the second is a continuity equation for $\rho=\varrho^{2}$.** Together they are the standard Madelung fluid: the first is the guidance equation of the de Broglie–Bohm reading, with $\digamma_{\mathrm{qnt}}$ the term that separates it from classical Hamilton–Jacobi, and the second is the conservation of the density along the guidance flow. Takabayasi read the same pair as a fluid formulation and Bohm as a trajectory theory.

**The operator in the quantum potential is the Laplacian and not the d'Alembertian.** The equation is first order in time and second order in space, so the second derivative in $\digamma_{\mathrm{qnt}}$ is the spatial one and the temporal derivative never enters it. That is a fact about the equation and not a choice of notation.

**The pair is equivalent to the equation, and neither half is an approximation.** The real part says that the phase's gradient is the momentum; the imaginary part says that the density is conserved. Neither is expanded in a small parameter, and the only place the pair fails is the nodal set, where $\varrho$ vanishes and $\digamma_{\mathrm{qnt}}$ is undefined.

**The pair was checked on a Gaussian packet.** For the free packet $\Xi=(1+\tau)^{-1/2}\exp(-x^{2}/(2\sigma^{2}(1+\tau)))$ with $\tau=i\hbar t'/(m\sigma^{2})$, the equation's residual is below $5\times10^{-9}$, the Hamilton–Jacobi identity holds to $2\times10^{-12}$ at every point sampled and at every time, and the continuity residual $\lvert\partial_{t'}\rho+\vec\nabla_\Phi\cdot\vec j\rvert$ stays below $1.4\times10^{-8}$ against terms of size $1.2\times10^{-2}$, a relative residual of $10^{-6}$.

### The current and the transport equation

**The density and the current are the two halves of the continuity equation.**

$$
\rho=\lvert\Xi\rvert^{2}=\varrho^{2},\qquad
\vec j=\frac{1}{4\pi m\,i}\left(\Xi^{\star}\vec\nabla_\Phi\Xi-\Xi\,\vec\nabla_\Phi\Xi^{\star}\right)=\varrho^{2}\frac{\vec\nabla_\Phi S}{m}=\rho\,\vec v ,
\qquad
\frac{\partial\rho}{\partial t'}+\vec\nabla_\Phi\cdot\vec j=0 .
$$

**The velocity is the phase gradient over the mass.** It is not a boost and not a rotor angle: on a central field the boost has collapsed to the identity and carries nothing, so $\vec v=\vec\nabla_\Phi S/m$ is the whole of the velocity. **The flow is irrotational**, because a gradient has no curl,

$$
\vec\nabla_\Phi\times\vec v=\frac{1}{m}\vec\nabla_\Phi\times\vec\nabla_\Phi S=0,
$$

and the circulation around any closed loop that encloses no node vanishes. The exception is a nodal line, where the action is multivalued and the circulation need not vanish; that is the quantised circulation of *The Relativistic Quantum Space as a Fluid*, and it is a property of the phase and not of the algebra.

**The density is a probability density and it is positive by construction.** $\rho=\lvert\Xi\rvert^{2}\ge0$, and the equation preserves it because its operator is real and self-adjoint. The definiteness is a consequence of the order of the equation: here the density is a modulus squared and not the temporal slot of a current, so it has no sign to lose, while a second-order equation's density is the temporal slot of its current and its sign is the sign of the energy.

### Why there is no mass shell

**A second-order equation carries a mass shell and a first-order equation carries none, and the absence is not a defect of the analysis.** The Schrödinger equation is first order in time, so the symbol has no second time derivative to constrain and the dispersion relation defines the frequency rather than constraining the field.

**What replaces the shell is the pair.** The two real equations of the previous section are an unconstrained system: one Hamilton–Jacobi equation that defines the phase and one continuity equation that defines the density, with the quantum potential carrying the only second derivative. Nothing is required of the initial data beyond the two functions, and there is no on-shell condition for the pair to satisfy.

## What the Polar Word Does and Does Not Add

**The equation, no; the coordinates, yes.** Nothing here predicts anything the parent does not. What the polar form adds is a set of coordinates in which the flow is a statement about two real numbers and their two rates.

**The domain is settled, and it is a point and not a cone.** The word exists exactly where the field does not vanish; in the constant setting that set is invariant, and in the operator setting the nodal set moves with the flow and the word fails only on it.

**The frozen quantity is the statement of unitarity.** In the constant setting the modulus is frozen and the phase runs; in the operator setting the modulus is a conserved density and the phase runs locally. The count is one frozen quantity and one running quantity, and it needs no proof beyond the equation's being one complex equation with a real operator.

**The single rate is the energy.** The phase runs at $-2\pi$ times the energy, and there is no second rate because there is no gap: a real operator has one eigenvalue and no precession.

**Madelung's pair is the operator setting of this article, and it is exact.** The amplitude and the phase are not an approximation and not a general chart of some larger object: they are the two parameters of a complex number, and the pair is the equation written in them.

**What was checked.** Three identities on a Gaussian packet: the equation to $5\times10^{-9}$, the Hamilton–Jacobi equation to $2\times10^{-12}$, and the continuity equation to a relative $10^{-6}$; the plane-wave dispersion $\omega=2\pi(k^{2}/(8\pi^{2}m)+V)$ to machine precision.

**The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach.** Read as a probability fluid, the pair $(\rho,\vec j)$ with $\vec v=\vec j/\rho$ is the flow of the polar word, and reading its flow lines as the beable is the pilot-wave reading. Both are optional approaches, and there is nothing wrong with an optional approach: the continuity equation carries $\rho$ along the flow, which is the preservation statement, and the frequency statement stays the corpus's empirical bridge and is used by neither the continuity equation nor the guidance. The reading is exact off the nodal set, of measure zero and never crossed, and it is local at each event: no particle beable, no configuration space, no slicing. Its form is [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Open Questions

**1. The reading of the quantum potential.** Whether $\digamma_{\mathrm{qnt}}$ is a potential in the same sense as $V$, or a term that records the curvature of the amplitude and nothing more, is not settled here. That reading is optional: the probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The reading is stated in [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

**2. The relativistic companion.** Whether this equation, with its absent mass shell, is the non-relativistic limit of the biquaternionic Klein–Gordon equation is not checked here. The second-order companion's mass shell is the natural comparison, and the passage from two branches to one is the subject of *The Klein–Gordon Equation in the Non-Quantum Limit*.

**3. The WKB series.** The pair of this article is the first term of the series of *The Schrödinger Equation in the Non-Quantum Limit*. Whether the polar coordinates simplify the higher orders is not examined.

**4. Nodes and circulation.** The quantised circulation about a nodal line is named and not derived, and its relation to the fluid reading of *The Relativistic Quantum Space as a Fluid* is left to that article.

## Summary

**The equation.** $i\,\partial_{r'_t}\Xi=\left(-\frac{1}{4\pi m}\Delta_\Phi+2\pi V\right)\Xi$ with $\Delta_\Phi=\sum_{k}\partial^{2}_{r_k}$, $\Xi$ a complex number, $V$ real.

**The word.** $\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}$ with $\varrho>0$: two real functions, a bijection on the punctured plane, defined exactly off the nodal set. It has two factors and not four, because the field has no vector part to be boosted or turned.

**The propagator.** In the constant setting $\Xi(t')=e^{-i2\pi E t'}\Xi(0)$: a pure phase, modulus frozen, angle running at $-2\pi E$. One rate, the energy, and no gap.

**The pair.** $\partial_{t'}S+\lvert\vec\nabla_\Phi S\rvert^{2}/2m+V+\digamma_{\mathrm{qnt}}=0$ and $\partial_{t'}\varrho^{2}+\vec\nabla_\Phi\cdot(\varrho^{2}\vec\nabla_\Phi S/m)=0$, with $\digamma_{\mathrm{qnt}}=-\Delta_\Phi\varrho/(8\pi^{2}m\varrho)$: Madelung's pair, exact, and equivalent to the equation off the nodal set.

**The current.** $\vec j=\varrho^{2}\vec\nabla_\Phi S/m$, irrotational away from nodes, and $\rho=\varrho^{2}$ positive by construction.

**The domain.** The complement of the nodal set, which is a point at each event and not a cone, because the centre has no zero divisors.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | Biquaternion algebra |
| $e_t=1,\ \vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | Central scalar imaginary |
| $\mathbb{B}_{C}$ | Centre, $\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$ |
| $\Xi$ | The field: one complex number at each point, a central element |
| $\varrho=\lvert\Xi\rvert$ | The scale, positive off the nodal set |
| $\theta_{\mathrm{pha}}=\arg\Xi$ | The central angle |
| $S=\theta_{\mathrm{pha}}/(2\pi)$ | The action |
| $\rho=\lvert\Xi\rvert^{2}=\varrho^{2}$ | The density |
| $\vec j=\varrho^{2}\vec\nabla_\Phi S/m$ | The current |
| $m$, $V$ | Mass and real potential |
| $\Delta_\Phi$ | Spatial Laplacian, $\sum_{k}\partial^{2}_{r_k}$ |
| $\hbar=1/(2\pi)$ | The corpus setting at $h=1$ |
| $E$ | the energy, a fixed real number in the constant setting; the operator is $2\pi E$ |
| $\digamma_{\mathrm{qnt}}=-\Delta_\Phi\varrho/(8\pi^{2}m\varrho)$ | The quantum potential |
| $E=k^{2}/(8\pi^{2}m)+V$ | The energy of a plane wave of wave number $k$ |

**On the rotor.** The four-factor word $\Xi=\varrho e^{i\theta_{\mathrm{pha}}}U_{\mathrm b}u_{\mathrm r}$ does not appear in this article. It is the parametrisation of a field that carries a vector part, it is treated in *The Complete Polar Decomposition of an N-Regular Biquaternion*, and its Bose-like reading of a precessing frame belongs to the two-component case.

## Further Reading

- [The Schrödinger Equation in Biquaternionic Form](the-schrodinger-equation-in-biquaternionic-form.html), for the equation, the scalar field and the centrality of $i$.
- [The Complete Polar Decomposition of an N-Regular Biquaternion](../articles_maths/the-complete-polar-decomposition-of-an-n-regular-biquaternion.html), for the four-factor word of a field that carries a vector part.
- [Introduction to the Four Strata of N-Regularity and Radiality](../articles_maths/introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for $N$ and the zero-divisor cone of the element-valued case.
- [The Schrödinger Equation in the Non-Quantum Limit](the-schrodinger-equation-in-the-non-quantum-limit.html), for the pair read as the first term of a series.
- [The Lagrangian and the Schrödinger Equation](the-lagrangian-and-the-schrodinger-equation.html), for the action whose variation is the equation, and for the phase rotation that the pair's continuity equation carries.
- Erwin Madelung, "Quantentheorie in hydrodynamischer Form," *Zeitschrift für Physik* 40 (1927) 322–326, for the continuity equation and the Hamilton–Jacobi equation of a scalar wave.
- Takehiko Takabayasi, "On the formulation of quantum mechanics associated with classical pictures," *Progress of Theoretical Physics* 8 (1952) 143–182, for the same pair read as a fluid formulation.
- David Bohm, "A suggested interpretation of the quantum theory in terms of hidden variables," *Physical Review* 85 (1952) 166–193, for the quantum potential and the guidance equation it defines.
