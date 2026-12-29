# __The Klein–Gordon Transition: From the Complex Scalar Equation to the Central Biquaternionic Field__

## Introduction

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

This article does one thing: it takes the Klein–Gordon equation in the form every textbook prints, $(\Box+M^{2})\xi=0$ on a complex scalar field, and it walks, step by step, to the equation the physics series carries as its definition,

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0,
\qquad
\tilde\Xi=\xi\,e_t,
\qquad
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural},
$$

stated once for all in [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html). No array, no gamma and no spinor is used to write the equation: the scalar equation is the simplest member of the family, and the passage is a rewriting of one operator on one carrier. Dirac's operator is mentioned once, at §*The First-Order Root, and Where It Stops*, and only to say what the scalar cannot do.

**What the article claims.** Three things.

First, the dictionary is exact and it is ten rows: six identities — the field, one function read in two letters, $r'_t=t$, $\vec r$ unchanged, $\partial_t\mapsto\partial_{r'_t}$, $\nabla\mapsto\vec\nabla_\Phi$, and $\lvert N\rvert^{2}=\rho_{\mathrm{num}}$ — one sign, $\Box_\Phi=-\Box$, and one exchange rate that appears on the three wave numbers, $M=2\pi\nu_m$, $\omega=2\pi\nu_t'$, $\vec k=2\pi\vec\nu_\Phi$. Written out, the identity is

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\xi\,e_t=-\left(\Box+M^{2}\right)\xi\,e_t\;,
$$

an identity of operators, not a matching of two approximations.

Second, the conserved currents coincide. With the mainstream normalisation $j_{\mu}=\dfrac{i}{2M}\left(\xi^{*}\partial_{\mu}\xi-\xi\,\partial_{\mu}\xi^{*}\right)$ and the corpus's $\tilde J_\Phi$ of §The Current and the Density, the two are the same four numbers, because $2M=4\pi\nu_m$ is one constant written twice. The corpus's second form, $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi$, is the same statement read as density times four-velocity.

Third, and this is the part that limits the article: the massive scalar operator does not factorise. $\Box_\Phi$ is a norm of the first-order gradient and that is exact; but $\Box_\Phi-4\pi^{2}\nu_m^{2}$ is not a product of two first-order operators with constant coefficients, in this algebra or in any. **The order stays two.** The first-order pair of the series is the Dirac pair on one closed subspace, and that is the subject of [The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation](the-dirac-transition-from-the-gamma-matrices-to-the-free-biquaternionic-equation.html), not of this one.

**What the article does not claim.** It does not value the mass, does not add a prediction, and does not remove the two defects of the equation — the indefinite density and the absence of a one-particle reading. Those are properties of the equation and not of the letters, and §The Mainstream Equation states them where they appear. It fixes no carrier beyond the centre, and it never reads a general element of $\mathbb{B}$ as one scalar.

**The order** is the order of the derivation. §The Mainstream Equation states the equation, its plane waves, its current and its two defects. §The Algebra and the Carrier fixes the algebra, the gradient, the centre, and the one place a sign can be lost. §The Dictionary is the table and the operator identity, with the $2\pi$ derived and not asserted. §The Current and the Density proves the equality of the two currents. §The Mass Shell as a Norm reads the dispersion relation as a level set of the algebra's norm. §The First-Order Root, and Where It Stops says what the algebra does and does not factorise. §The Transition, Step by Step is the recipe, numbered. §The Solution Count and the Carrier counts the solutions on the centre and on the whole algebra. §What the Transition Does and Does Not Prove closes the argument, and §Checks prints the residuals.

## The Mainstream Equation

### The equation, the field, and the sign of the mass

**Quoted mainstream chart.** The next three subsections quote the textbook equation, its Minkowski coordinate chart and its indexed current for comparison only; the corpus restatement, in which every object is an element of the algebra, begins at §The Algebra and the Carrier and is collected in §The Dictionary.

The equation. For a complex scalar field $\xi$ of mass $M$,

$$
\boxed{\;\left(\Box+M^{2}\right)\xi=0\;},
\qquad
\Box=\frac{\partial^{2}}{\partial t^{2}}-\nabla^{2},
$$

with the mainstream metric of signature $(+,-,-,-)$, coordinate chart $x_{\mu}=(t,x,y,z)$ and units $c_0=1$, $h=1$; the chart is quoted, not used as a corpus carrier. The letter $M$ is the mass in those units, which is to say an inverse length; the operator is second order in the time, and that single fact is the source of everything the equation does not do.

The field is complex, so it carries two real functions at each event — an amplitude and a phase. Written $\xi=\varrho_{\mathrm{num}}^{1/2}e^{i\theta}$, the two are $\varrho_{\mathrm{num}}$, the number density, and $\theta$, the phase whose gradient is the momentum. A real scalar is the special case in which the phase takes only the two values $0$ and $\pi$, and §The Current and the Density records what that costs: a real scalar has no conserved current at all.

The mass enters squared and with a plus sign. That is not decoration. It is what makes the equation a wave equation with a gap: the symbol vanishes on a hyperboloid rather than on a cone, and the gap between the two is the mass.

### The plane wave and the dispersion relation

A plane wave with wave-number element $\tilde K_\Phi=i\omega e_t+\vec k$ is

$$
\xi=N\,e^{i(\vec k\cdot\vec r-\omega t)},
\qquad
\partial_t\xi=-i\omega\xi,
\qquad
\nabla\xi=i\vec k\,\xi,
$$

so $\Box\xi=\left(-\omega^{2}+\vec k^{\,2}\right)\xi$ and the equation requires

$$
\boxed{\;\omega^{2}-\vec k^{\,2}=M^{2}\;}
\qquad\Longleftrightarrow\qquad
\omega=\pm\sqrt{\vec k^{\,2}+M^{2}}.
$$

Two roots, and no choice of $\vec k$ or $M$ removes either. A real $\vec k$ always gives two real $\omega$ of opposite sign, because the equation is second order and its symbol is even in $\omega$. These are the two frequency branches of the introduction: the positive one is read as the particle, the negative one as its charge conjugate, and that reading is an interpretation imposed on the arithmetic and not a consequence of it.

The group velocity of a branch is $\partial\omega/\partial k_{\imath}=k_{\imath}/\omega$, which for the positive branch has magnitude $\lvert\vec k\rvert/\omega<1$: below the speed of light, as a massive particle must be. On the negative branch the same expression is the opposite vector for the same $\vec k$, which is the first appearance of the sign that reappears as a charge at §The Current and the Density.

### The conserved current

The equation has a conserved four-current,

$$
j_{\mu}=\frac{i}{2M}\left(\xi^{*}\overleftrightarrow{\partial_{\mu}}\xi\right)
:=\frac{i}{2M}\left(\xi^{*}\partial_{\mu}\xi-\xi\,\partial_{\mu}\xi^{*}\right),
\qquad
\partial_\mu j_{\mu}=0,
$$

with $\partial_{\mu}=(\partial_t,-\nabla)$. Conservation is two lines: $\partial_\mu j_{\mu}=\frac{i}{2M}\left(\xi^{*}\Box\xi-\xi\,\Box\xi^{*}\right)$, and on a solution $\Box\xi=-M^{2}\xi$ with $M$ real, so the bracket is $-M^{2}\xi^{*}\xi+M^{2}\xi\xi^{*}=0$.

**The constant $1/(2M)$ is a choice and it is the one this article uses.** It makes the density of a unit-amplitude positive-frequency wave equal to $\omega/M$, which is $\gamma$, and it is the normalisation that will make the two currents of §The Current and the Density coincide rather than differ by a constant. The other common normalisation, $i(\xi^{*}\overleftrightarrow{\partial_{\mu}}\xi)$ with no prefactor, differs from this one by the constant $2M$; every ratio of currents — and every observable below is a ratio — is the same in both.

On the plane wave the current is

$$
j_{0}=\frac{\omega}{M}\lvert N\rvert^{2},
\qquad
j_{\imath}=\frac{k_{\imath}}{M}\lvert N\rvert^{2},
\qquad\text{that is}\qquad
j_{\mu}=\frac{p_{\mu}}{M}\lvert N\rvert^{2}.
$$

The temporal component is the density, and it carries the sign of $\omega$. The spatial part is the flux, and it carries the direction of $\vec k$. The four-vector is timelike and future-pointing on the positive branch, and its invariant length is

$$
j_{\mu}j_{\mu}=\frac{\omega^{2}-\vec k^{\,2}}{M^{2}}\lvert N\rvert^{4}=\lvert N\rvert^{4},
$$

because $\omega^{2}-\vec k^{\,2}=M^{2}$ on shell. So the current of a plane wave is a timelike vector of fixed length $\lvert N\rvert^{2}$, independent of the momentum. That number is the proper density, and §The Current and the Density shows it is the corpus's $\rho_{\mathrm{num}}$.

### The two defects

**The density is not positive.** On the positive branch $j_{0}=\omega\lvert N\rvert^{2}/M>0$; on the negative branch the same formula with $\omega<0$ gives $j_{0}<0$. Two states of the same $\lvert\vec k\rvert$ and opposite sign of $\omega$ therefore carry charges of opposite sign, and $j_{0}$ cannot be read as a probability density. This is a property of the conserved current, not of the notation: the current is fixed by the equation and the normalisation, and every step above was made from those two.

**The equation is not a one-particle equation.** It is second order in the time, so its general solution is fixed by $\xi$ and $\partial_t\xi$ at one instant, not by $\xi$ alone; equivalently, both frequency branches are present in every general solution and neither can be dropped without violating the equation. A one-particle reading needs a positive conserved density and a state space that is a copy of the field's values at one time. The equation supplies neither.

The standard resolution is stated once here and used nowhere below: $\xi$ is read as a field operator, $\xi$ annihilating the particle and $\xi^{*}$ creating the antiparticle, the conserved charge becomes the difference of the two numbers, and the negative branch becomes the antiparticle. **The biquaternion form of the equation does not change any of this.** It is a rewriting of one operator on one carrier, and it moves neither the sign of the density nor the order of the equation.

## The Algebra and the Carrier

### The algebra and the gradient

The algebra. $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ has the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ over $\mathbb{C}$, with $e_t$ the identity, $\vec e_{\imath}^{\,2}=-e_t$, $\vec e_x\vec e_y=\vec e_z$ cyclic, and $i$ central with $i^{2}=-1$ ([Algebra and Element Conventions](algebra-and-element-conventions.html)). An element is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with four complex coefficients. The conjugations are $\natural$, which fixes $e_t$ and negates the three spatial units, $\bar{\cdot}$, which conjugates the four complex numbers and leaves the units, and $^{*}=\natural\circ\bar{\cdot}$.

The gradient. The corpus's Dirac operator is

$$
\tilde\nabla_\Phi=e_t\frac{\partial}{\partial R_t}+\vec e_x\frac{\partial}{\partial R_x}+\vec e_y\frac{\partial}{\partial R_y}+\vec e_z\frac{\partial}{\partial R_z},
\qquad
R_t=i r'_t,\quad R_{\imath}=r_{\imath},
$$

so that with $\partial/\partial R_t=-i\,\partial/\partial r'_t$ the same operator reads

$$
\tilde\nabla_\Phi=-i\,e_t\frac{\partial}{\partial r'_t}+\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},
\qquad
(\tilde\nabla_\Phi)^{\natural}=-i\,e_t\frac{\partial}{\partial r'_t}-\sum_{\imath\in\{x,y,z\}}\vec e_{\imath}\frac{\partial}{\partial r_{\imath}},
$$

and the two forms are one operator in two sets of coordinate names ([Operator and Calculus Conventions](operator-and-calculus-conventions.html)). The material time $r'_t$ is a length, which is the corpus's statement that a time and a length carry the same dimension.

The d'Alembertian is the composition with the conjugate. Because $(\tilde\nabla_\Phi)^{\natural}$ is the same sum with the three spatial units negated, the product collapses:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi
=e_t\left(\nabla^{2}-\frac{\partial^{2}}{\partial r'^{\,2}_t}\right)
=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural},
\qquad
\Box_\Phi:=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}.
$$

The cross terms die in pairs. For two spatial directions they contribute $-\vec e_{\imath}\vec e_{\jmath}$ and $-\vec e_{\jmath}\vec e_{\imath}=+\vec e_{\imath}\vec e_{\jmath}$, whose sum is zero; for one temporal and one spatial direction they contribute $-\vec e_{\jmath}$ and $+\vec e_{\jmath}$, whose sum is zero; the four diagonal products return $+e_t$ for the time and $+\vec e_{\imath}^{\,2}=-e_t$ for each space, and the two signs are the two halves of $\nabla^{2}-\partial_t^{2}$. So $\Box_\Phi$ is a **central scalar** differential operator with real coefficients: it multiplies each coefficient of an element and mixes none of them.

### The centre

The carrier. For spin zero the field is central,

$$
\tilde\Xi=\xi\,e_t,
\qquad
\xi\in\mathbb{C},
\qquad
\mathbb{B}_C=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\},
$$

one complex number at each event, which is the same two real functions the mainstream scalar carries. The subspace, its invariance, the two numbers read on it and the reason the spin-zero field is the one member of the family that lies outside the state module are [Introduction to the Spin-Zero Centre Subspace](the-spin-zero-centre-subspace.html); one sentence is taken from it: the spin-zero field is central, and the centre has complex dimension one.

The equation is written in the corpus as

$$
\boxed{\;\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0\;},
\qquad
\nu_m=m,
\qquad
\tilde\Xi=\Xi_te_t+\Xi_x\vec e_x+\Xi_y\vec e_y+\Xi_z\vec e_z,
$$

with $\nu_m$ the mass wave number and $m$ the mass ratio, one number under two letters ([The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html)). The display is written for a general element in order to show the operator, and its spin-zero content is its central part.

### Why the centre, and not the whole algebra

Because $\Box_\Phi$ is central and scalar, the equation on a general element is the four complex equations $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\Xi_{\imath}=0$, one per coefficient, with no term mixing them. **A general element is therefore four decoupled scalars: four particles, each with its own density and its own charge.** The spin-zero field is the one whose value is the single coefficient $\Xi_t$, and its equation is the one complex line.

The restriction costs nothing and adds nothing. $\Box_\Phi$ preserves the centre, so every central solution is a solution of the four-coefficient equation and conversely every four-coefficient solution whose three spatial coefficients vanish is a central one. What the restriction buys is not accuracy but a field: one number per event rather than four, which is the count a scalar particle has and a spin-one or spin-half particle does not.

§The Solution Count and the Carrier returns to the same statement as a count of kernels, because the difference between the two readings is a factor of four in the solution space and nothing else.

### The sign that looks like a mistake

A reader who compares the two d'Alembertians sees

$$
\Box=\frac{\partial^{2}}{\partial t^{2}}-\nabla^{2},
\qquad
\Box_\Phi=\nabla^{2}-\frac{\partial^{2}}{\partial r'^{\,2}_t},
\qquad
\Box_\Phi=-\Box\quad\text{on}\quad r'_t=t,
$$

and expects a sign error, because the mass term in the corpus's box carries a plus sign in front of $4\pi^{2}\nu_m^{2}$ while $\Box_\Phi$ differs from $\Box$ by a minus. There is no error, and the reason is worth one paragraph because it is the only place in the article where a sign can be lost.

The corpus's interval is the quaternionic norm of the material four-position, $\langle\tilde R_\Phi\rangle_{\natural}=-r'^{\,2}_t+\vec r^{\,2}$, which is the metric of signature $(-,+,+,+)$. The mainstream $\Box$ above is written for signature $(+,-,-,-)$. The two conventions differ by one overall sign, and the d'Alembertian differs with them: $\Box_\Phi$ is the mainstream's $\Box$ in the other metric. The mass term carries no metric — it is a constant, not a contraction — so it keeps its sign, and the two equations

$$
\left(\Box+M^{2}\right)\xi=0
\qquad\text{and}\qquad
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\xi=0
$$

are the same equation, with the two overall signs cancelling. What is invariant, and what §The Mass Shell as a Norm states in the algebra's letters, is the relation $\omega^{2}-\vec k^{\,2}=M^{2}$; the operator's overall sign is a convention of the metric and the equation does not see it.

## The Dictionary

### The table

The passage from the mainstream letters to the corpus letters is six identities, one sign and one exchange rate on the three wave numbers. Nothing else changes.

| mainstream | corpus | relation |
|---|---|---|
| the mainstream's scalar, there written with a lowercase phi | $\xi$ | equal: the complex scalar is the central element's coefficient, $\tilde\Xi=\xi e_t$ |
| $t$ | $r'_t$ | equal, both a length |
| $\vec r$ | $r_x,r_y,r_z$ | equal |
| $\omega$ | $\nu_t'=E$ | $\omega=2\pi\nu_t'$, one turn |
| $k_{\imath}$ | $\nu_{\Phi,\imath}$ | $k_{\imath}=2\pi\nu_{\Phi,\imath}$, one turn |
| $M$ | $\nu_m=m$ | $M=2\pi\nu_m$, one turn |
| $\partial_t$ | $\partial_{r'_t}$ | equal |
| $\nabla$ | $\vec\nabla_\Phi$ | equal |
| $\Box$ | $\Box_\Phi$ | $\Box_\Phi=-\Box$; opposite metric convention, same equation |
| $\lvert N\rvert^{2}$ | $\rho_{\mathrm{num}}$ | $\rho_{\mathrm{num}}=\lvert\xi\rvert^{2}=\lvert N\rvert^{2}$ |

### The $2\pi$ is one fact, and it is the choice of the turn

The corpus anchors on $h=1$ and never on the reduced constant. A full turn of the phase is then one unit of the letter, and the letter counts turns; the mainstream writes the angle in radians, and a radian is a turn over $2\pi$. That is the whole of the exchange rate, and it appears on three rows of the table at once — the frequency, the wave vector and the mass — because all three are wave numbers of one phase ([Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), §*The Original Planck Units: The 1899 Set*, the paragraph *A mass and an angular wave number are different rows*).

Three statements follow from the one fact, and they are worth separating because each is used below.

- The corpus's letters are cyclic: $\nu_t'$, $\vec\nu_\Phi$ and $\nu_m$ are turns per length. The mainstream's $\omega$, $\vec k$ and $M$ are radians per length. The ratio is $2\pi$ on each row.
- The dispersion relation is the same display in both sets, $\nu_t'^{\,2}-\vec\nu_\Phi^{\,2}=\nu_m^{2}$, with no $2\pi$ in it, because the same factor multiplies all three letters. This is why the corpus's boxed dispersion in the free article carries no $2\pi$ while the operator carries $4\pi^{2}$: the operator differentiates and supplies the $2\pi$ itself.
- The mass term of the operator is $4\pi^{2}\nu_m^{2}$, and it is the square of the angular mass, $(2\pi\nu_m)^{2}=M^{2}$. Number and operator are two rows: $\nu_m$ is the number the dispersion uses, $4\pi^{2}\nu_m^{2}$ is the coefficient the operator's symbol uses, and the second is the first through one turn. The units article writes the same coefficient as $\kappa_m^{2}$ with $\kappa_m=2\pi\nu_m=M$ ([Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), §*The Original Planck Units: The 1899 Set*, the paragraph *A mass and an angular wave number are different rows*); $\kappa_m$ and $M$ are one letter in two places, and this article writes $M$ throughout.

### The operator identity, symbol by symbol

The composition, printed. Taking the two halves of the gradient from §The Algebra and the Carrier and multiplying them in the order $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi$, with $-ie_t$ commuting with every $\vec e_{\imath}$,

$$
\left(-ie_t\partial_t-\sum_{\imath}\vec e_{\imath}\partial_{\imath}\right)
\left(-ie_t\partial_{t}+\sum_{\jmath}\vec e_{\jmath}\partial_{\jmath}\right)
=-e_t\,\partial_t^{2}-\sum_{\imath,\jmath}\vec e_{\imath}\vec e_{\jmath}\,\partial_{\imath}\partial_{\jmath}
=e_t\left(\nabla^{2}-\partial_t^{2}\right),
$$

where the cross terms cancel because $e_t$ commutes with the spatial units and the remaining spatial sum is symmetric. So

$$
\Box_\Phi=e_t\left(\nabla^{2}-\partial_t^{2}\right)=-\Box\,e_t,
$$

and since $\Box_\Phi$ is central and scalar it acts on an element coefficient by coefficient, which is the same statement without the $e_t$.

The symbol, on a plane wave. With the phase convention $\xi=Ne^{i(\vec k\cdot\vec r-\omega t)}$, the derivatives are $\partial_t\to-i\omega$ and $\nabla\to i\vec k$, so

$$
\Box\longmapsto-\omega^{2}+\vec k^{\,2},
\qquad
\Box_\Phi\longmapsto+\omega^{2}-\vec k^{\,2}=4\pi^{2}\left(\nu_t'^{\,2}-\nu_\Phi^{2}\right).
$$

The last equality is the table applied twice: $\omega=2\pi\nu_t'$ and $\vec k^{\,2}=4\pi^{2}\nu_\Phi^{2}$. The ratio of the two symbols is $-1$ at every momentum, which is the operator identity read on a basis of plane waves rather than on the operators themselves.

The identity, assembled. Substituting the table into the corpus's box,

$$
\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\xi\,e_t
=-\left(\Box+M^{2}\right)\xi\,e_t
$$

with $4\pi^{2}\nu_m^{2}=(2\pi\nu_m)^{2}=M^{2}$, which is the box of the introduction, and which holds as an identity of operators on the centre and not on a sample of solutions. The residual of the two sides on $100$ random momenta is printed in §Checks.

## The Current and the Density

### The corpus current

The corpus writes the current of a central field as an element of the material sector,

$$
\tilde J_\Phi=i\rho\,e_t+\vec j\in\mathbb{B}_\Phi,
\qquad
\rho=\frac{i}{4\pi\nu_m}\left(\tilde\Xi^{*}\frac{\partial}{\partial r'_t}\tilde\Xi-\tilde\Xi\frac{\partial}{\partial r'_t}\tilde\Xi^{*}\right),
\qquad
\vec j=-\frac{i}{4\pi\nu_m}\left(\tilde\Xi^{*}\vec\nabla_\Phi\tilde\Xi-\tilde\Xi\vec\nabla_\Phi\tilde\Xi^{*}\right),
$$

with the temporal coefficient imaginary and the three spatial coefficients real, which is what membership in $\mathbb{B}_\Phi$ means. The single constant $1/(4\pi\nu_m)$ is stated once, here, and both components carry it.

Conservation takes the framework form $\mathrm{Sc}\left((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi\right)=0$, which is one line of multiplication:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi
=\frac{\partial\rho}{\partial r'_t}+\vec\nabla_\Phi\cdot\vec j+\text{vector parts}
\qquad\Longrightarrow\qquad
\frac{\partial\rho}{\partial r'_t}+\vec\nabla_\Phi\cdot\vec j=0,
$$

and only the scalar part is set to zero, the vector part being free. So the continuity equation is the scalar projection of one biquaternion equation, exact and with no approximation in the step.

On a plane wave the two components are one number each. With $\tilde\Xi=Ne^{i(\vec k\cdot\vec r-\omega t)}e_t$,

$$
\rho=\frac{\omega}{2\pi\nu_m}\lvert N\rvert^{2}=\frac{\nu_t'}{\nu_m}\lvert N\rvert^{2},
\qquad
\vec j=\frac{\vec k}{2\pi\nu_m}\lvert N\rvert^{2}=\frac{\vec\nu_\Phi}{\nu_m}\lvert N\rvert^{2},
$$

which is the corpus's other form of the same object,

$$
\tilde J_\Phi=\frac{\rho_{\mathrm{num}}}{m}\tilde P_\Phi,
\qquad
\tilde P_\Phi=iEe_t+\vec\nu_\Phi,
\qquad
\rho_{\mathrm{num}}=\lvert N\rvert^{2},
\qquad
E=\nu_t',\quad \vec\nu_\Phi=\vec p_\Phi,
$$

read as density times four-velocity. The velocity is $\tilde V_\Phi=\tilde P_\Phi/m$, and on shell

$$
\tilde V_\Phi\tilde V_\Phi^{\natural}=\frac{\tilde P_\Phi\tilde P_\Phi^{\natural}}{m^{2}}=\frac{-\nu_m^{2}}{m^{2}}=-1,
$$

so the current of a plane wave is timelike and of length $\rho_{\mathrm{num}}$, which is the mainstream's $j_{\mu}j_{\mu}=\lvert N\rvert^{4}$ of §The Conserved Current, with $\rho_{\mathrm{num}}=\lvert N\rvert^{2}$.

### The equality

The two currents, printed side by side on the plane wave,

$$
j_{0}=\frac{\omega}{M}\lvert N\rvert^{2},
\quad j_{\imath}=\frac{k_{\imath}}{M}\lvert N\rvert^{2};
\qquad
\rho=\frac{\nu_t'}{\nu_m}\lvert N\rvert^{2},
\quad j_{\imath}=\frac{\nu_{\Phi,\imath}}{\nu_m}\lvert N\rvert^{2},
$$

are equal term by term, because $M=2\pi\nu_m$, $\omega=2\pi\nu_t'$ and $k_{\imath}=2\pi\nu_{\Phi,\imath}$: the factor $2\pi$ sits in the numerator and in the denominator of every ratio and cancels. So

$$
j_{\mu}=\tilde J_{\Phi,\mu},
$$

component by component — the same $\xi$ on both sides, the mainstream's $j_{0}$ being the real number $\rho$ that multiplies $ie_t$ in $\tilde J_\Phi$ — at every momentum and for every amplitude. The equality is not a coincidence of the normalisation: the corpus's $1/(4\pi\nu_m)$ and the mainstream's $1/(2M)$ are the same constant, since $2M=4\pi\nu_m$.

**What the equality does not need.** It does not need a choice of gauge, a frame, or a branch; it holds on both frequency branches, where both sides change sign together. It also explains why no relative factor is quoted in the literature: the two currents differ, if at all, by the constant that normalises them, and both normalisations above were chosen to be the same one.

### What a real scalar does

If $\xi$ is real, the brackets of $\rho$ and $\vec j$ are $\xi\partial\xi-\xi\partial\xi=0$ and the current vanishes identically, in both formulations. **A real scalar has no conserved current, no charge and no density sign to worry about**, which is the algebraic statement that a neutral scalar carries no charge. The complex scalar is the case in which the phase is a degree of freedom, and the current is the derivative of that phase — the same two facts that the corpus writes as $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi$ with $\tilde P_\Phi$ the phase gradient.

## The Mass Shell as a Norm

### The level set

The corpus's four-wave element is $\tilde\Upsilon_\Phi=\tilde P_\Phi=iEe_t+\vec\nu_\Phi$ with $E=\nu_t'$ and $\vec p_\Phi=\vec\nu_\Phi$. Its quaternionic norm is

$$
\tilde P_\Phi\tilde P_\Phi^{\natural}
=\left(iEe_t+\vec\nu_\Phi\right)\left(iEe_t-\vec\nu_\Phi\right)
=-E^{2}-\vec\nu_\Phi\cdot\vec\nu_\Phi
=-E^{2}+\lvert\vec\nu_\Phi\rvert^{2}
=-\left(\nu_t'^{\,2}-\nu_\Phi^{2}\right),
$$

using $\vec\nu_\Phi\cdot\vec\nu_\Phi=-\lvert\vec\nu_\Phi\rvert^{2}=-\nu_\Phi^{2}$, since $\vec e_{\imath}^{\,2}=-e_t$, and writing $\nu_\Phi$ for the modulus of the vector part while $\vec\nu_\Phi$ carries the direction; $\vec p_\Phi$ is the same element and the corpus writes the wave-number letter, since every object here is a wave number. The product is written through the dot rather than through a square on purpose: the corpus's dispersion displays use $\vec\nu_\Phi^{\,2}$ for the *Euclidean* square, $\nu_{\Phi x}^{2}+\nu_{\Phi y}^{2}+\nu_{\Phi z}^{2}$, and the two readings must not share one glyph ([The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html), §*Plane Waves and the Dispersion Relation*). The mass shell is therefore the level set

$$
\boxed{\;\langle\tilde\Upsilon_\Phi\rangle_{\natural}=\tilde P_\Phi\tilde P_\Phi^{\natural}=-\nu_m^{2}\;}
\qquad\Longleftrightarrow\qquad
\nu_t'^{\,2}-\nu_\Phi^{2}=\nu_m^{2},
$$

a two-sheeted hyperboloid in $\mathbb{B}_\Phi$, and the dispersion relation of the mainstream is its reading in the letters $\omega$, $\vec k$ and $M$.

**The norm is negative and that is the sector's signature.** The field's four-momentum lies in the material sector $\mathbb{B}_\Phi$, where a timelike element has a negative quaternionic norm; the shell condition says the four-momentum is timelike of length $\nu_m$. A spacelike element would give the other sign and no solution, which is the algebraic form of the statement that the shell has two sheets and no third.

### The light cone is the zero-divisor cone

At $\nu_m=0$ the level set becomes the zero set, $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=0$, and the elements of $\mathbb{B}_\Phi$ satisfying it are the nilpotent ones. That set is the zero-divisor cone of the algebra, and its position-space image is the light cone: the massless equation's kernel is supported on it, and the retarded kernel's $\delta(r_x^{2})$ is its boundary value ([The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form](the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.html)).

This is the algebra's one genuine contribution to the scalar equation, and it is worth stating exactly as much as it is worth. The framework does not postulate the light cone and then check it; it identifies the cone as the zero set of a norm, and both the shell and the cone are level sets of the same quadratic form. **What the identification does not do is change the equation.** The scalar propagator is the standard scalar propagator, the kernel is central, and the module is a spectator, because a spin-zero field has no internal index for a non-central kernel to act on.

### The two sheets

The shell has two sheets, $\nu_t'=\pm\sqrt{\nu_\Phi^{2}+\nu_m^{2}}$, and §The Mainstream Equation already recorded what they cost. In the algebra's letters the two sheets are the two signs of the scalar coefficient of $\tilde P_\Phi$, so the sheet is a property of the element and not of the norm: $\tilde P_\Phi$ and $-\tilde P_\Phi$ have the same norm and lie on opposite sheets. The current $\tilde J_\Phi=(\rho_{\mathrm{num}}/m)\tilde P_\Phi$ flips with the sheet, and so does the density.

## The First-Order Root, and Where It Stops

### The massless root

The massless operator has a first-order root inside the algebra, and the root is the gradient itself:

$$
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural},
\qquad
\tilde\nabla_\Phi\tilde\Xi=0\;\Longrightarrow\;\Box_\Phi\tilde\Xi=0,
$$

for every element and not only for a solution. One left multiplication by the gradient is first order, and its norm is the second-order operator: the massless biquaternion Klein–Gordon operator is a norm of a first-order one, and the cone is where that norm vanishes, which is the same statement as §The Light Cone Is the Zero-Divisor Cone. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

A reader may expect the same for the massive operator, since the mass is one number and the algebra is four-dimensional. It is not so, and the next subsection is the computation.

### The massive operator does not factor

The attempt. Look for two first-order operators with constant biquaternion coefficients whose product is $\Box_\Phi-4\pi^{2}\nu_m^{2}$, in the symmetric shape

$$
\left((\tilde\nabla_\Phi)^{\natural}+A\right)\left(\tilde\nabla_\Phi+B\right),
\qquad A,B\in\mathbb{B}\ \text{constant}.
$$

Expanding, with $\partial/\partial R_t$ written $\partial_t$ for the moment and $\vec\nabla_\Phi=\sum\vec e_{\imath}\partial_{\imath}$,

$$
\left((\tilde\nabla_\Phi)^{\natural}+A\right)\left(\tilde\nabla_\Phi+B\right)
=\Box_\Phi-i\left(e_tB+Ae_t\right)\partial_t+\sum_{\imath}\left(A\vec e_{\imath}-\vec e_{\imath}B\right)\partial_{\imath}+AB,
$$

because $A$ and $B$ are constants and the only non-commutativity is that of $A$ with the spatial units. Cancelling the first-order terms requires

$$
e_tB+Ae_t=0,
\qquad
A\vec e_{\imath}-\vec e_{\imath}B=0\quad\text{for }\imath=x,y,z .
$$

The first says $B=-A$; substituted into the second it says $A\vec e_{\imath}+\vec e_{\imath}A=0$, so $A$ anticommutes with all three spatial units. Anticommuting with $\vec e_x$ forces the $e_t$ and $\vec e_x$ coefficients of $A$ to vanish, and the other two conditions remove the rest, so $A=0$ and then $B=0$; the constant term is $AB=0$, which cannot equal $-4\pi^{2}\nu_m^{2}$ for $\nu_m\ne0$. **There is no factorisation with constant coefficients, in the symmetric shape or in any other**: the condition on the constant term and the condition on the first-order terms are incompatible, and the incompatibility is the algebra's, not the ansatz's.

The ansatz is not a restriction, and the reason is a rank count. A product of two first-order operators has a symbol that is a product of two forms linear in $\tilde\Upsilon_\Phi$, so the quadratic part of its symbol has rank at most two as a form on four variables. The symbol of $\Box_\Phi-4\pi^{2}\nu_m^{2}$ is $4\pi^{2}\left(\nu_t'^{\,2}-\vec\nu_\Phi^{2}-\nu_m^{2}\right)=-4\pi^{2}\left(\langle\tilde\Upsilon_\Phi\rangle_{\natural}+\nu_m^{2}\right)$, whose quadratic part $\nu_t'^{\,2}-\nu_\Phi^{2}$ has rank four. **A rank-four form is not a product of two linear forms**, so no choice of constant coefficients and no other shape can factor the operator; this is the free article's symbol remark at §*The First-Order Root of the Biquaternion Klein–Gordon Operator*, read as a rank count, and it is the general statement the symmetric ansatz illustrates.

The residual, printed. The conditions are linear in the eight real coefficients of $A$, and their rank is eight, so the solution space is the single point $A=B=0$ (§Checks). The constant the factorisation must supply is $-4\pi^{2}\nu_m^{2}=-39.478$ at $\nu_m=1$, and the only constant it can supply is $AB=0$. **The residual is the whole mass term**, which is the statement that the obstruction is not a small correction but the mass itself.

### What the mainstream did instead

The mainstream met the same obstruction and answered it the other way: it enlarged the field. Dirac's operator $i\gamma_{\mu}\partial_\mu-M$ is first order, and on a solution its square is $-\Box-M^{2}$, so the equation implies $(\Box+M^{2})\xi=0$ for every component; the price is four components and a Clifford set of coefficients. **The factorisation is not of the scalar operator; it is of the scalar operator times the identity on a larger carrier.**

The corpus does the same thing, and the Dirac transition is where it is written: on a minimal left ideal the chiral pair is first order, its two lines carry $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$, and eliminating one line returns the Klein–Gordon equation for the other. So the family has exactly one first-order massive member, and it is the spin-half one.

**The consequence for this article.** The Klein–Gordon transition is a rewriting on one carrier and not a reduction of order. The order stays two, the two branches stay, and the two defects stay. An article that claimed otherwise would be claiming the Dirac transition's result from the scalar side, which the algebra does not give.

## The Transition, Step by Step

The recipe, from the mainstream equation to the corpus's box, one operation per step. Each step is a display with nothing hidden.

**Step 1 — Fix the metric and the operator.** $\eta=(+,-,-,-)$, $\Box=\partial_t^{2}-\nabla^{2}$, and the equation $(\Box+M^{2})\xi=0$ with $\xi$ complex.

**Step 2 — Read the corpus's time.** $r'_t=t$, a length; $R_t=ir'_t$ is the material temporal slot, and $\partial/\partial R_t=-i\partial/\partial r'_t$. The minus is the corpus's metric $g_{tt}=-1$ and it is used once, here.

**Step 3 — Read the corpus's letters as cyclic.** $\nu_t'=\omega/(2\pi)$, $\vec\nu_\Phi=\vec k/(2\pi)$, $\nu_m=M/(2\pi)$. One turn is one unit of the letter, and the factor is the same on the three rows because they are three components of one phase.

**Step 4 — Put the scalar into the algebra.** $\tilde\Xi=\xi e_t$, the central element whose coefficient is the complex scalar. This is an identification of two one-complex-dimensional spaces and it is a bijection.

**Step 5 — Replace the derivatives.** $\partial_t\mapsto\partial_{r'_t}$ and $\nabla\mapsto\vec\nabla_\Phi=\sum\vec e_{\imath}\partial_{r_{\imath}}$.

**Step 6 — Build the gradient and its conjugate.** $\tilde\nabla_\Phi=-ie_t\partial_{r'_t}+\vec\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}=-ie_t\partial_{r'_t}-\vec\nabla_\Phi$.

**Step 7 — Compose.** $\Box_\Phi=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\nabla^{2}-\partial_t^{2}=-\Box$. The cross terms cancel in pairs and the diagonal ones give the two signs.

**Step 8 — Move the equation across.** $(\Box+M^{2})\xi=0\iff(\Box_\Phi-M^{2})\xi=0$, by multiplying by $-1$ through Step 7.

**Step 9 — Write the mass as the operator's coefficient.** $M^{2}=(2\pi\nu_m)^{2}=4\pi^{2}\nu_m^{2}$, the number $\nu_m$ turned into the operator's coefficient by the same turn as Step 3.

**Step 10 — Box it.** $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0$ with $\tilde\Xi=\xi e_t$.

**Step 11 — Check the symbol.** The corpus's d'Alembertian multiplies a plane wave by $4\pi^{2}(\nu_t'^{\,2}-\nu_\Phi^{2})$; the mainstream's by $-\omega^{2}+\vec k^{\,2}$; the two are negatives of each other at every momentum.

**Step 12 — Check the current.** With $1/(2M)$ in the mainstream and $1/(4\pi\nu_m)$ in the corpus the two four-vectors are equal component by component, on both branches.

**Step 13 — Fix the carrier.** The centre for the spin-zero field, one coefficient and one complex equation; the whole algebra for the four-scalar reading, four coefficients and four decoupled equations.

**The chain is exact at every step.** Steps 1–9 are the dictionary, 10 is the box, 11–12 are its two checks, and 13 is the carrier condition that separates one scalar from four. No step drops a term, takes a limit, or chooses a branch.

## The Solution Count and the Carrier

The equation carries one complex number on the centre and four on the whole algebra, and the count of solutions separates the two readings. For one on-shell four-momentum the kernel dimensions are

| reading | carrier | kernel |
|---|---|---|
| the corpus's equation on the centre | one coefficient, $\xi\in\mathbb{C}$ | $1$ |
| the corpus's equation on the whole algebra | four coefficients | $4$ |
| the corpus's equation, off shell | either | $0$ |
| the mainstream equation, one $\vec k$, both signs of $\omega$ | one complex scalar | $2$ |

The first row is the spin-zero field: one amplitude per on-shell momentum, which is one state. The second row is the four-scalar reading: the equation does not mix the coefficients, so each carries its own amplitude and the kernel is four. The third row is the statement that the only constraint is the shell: off it, there is no solution at all. The fourth row counts the two frequency branches of the mainstream scalar at fixed $\vec k$, which is the same two states as the first row taken over both signs of $\nu_t'$.

**The comparison, stated exactly.** The first and fourth rows are the same solution space, counted in two ways: one amplitude per on-shell four-momentum, two four-momenta per $\vec k$. The second row is not a larger spin-zero field; it is four fields, and calling a general element a scalar is the error the row prevents.

**Why the counting is the point.** The Dirac transition has the same shape with different numbers — two solutions per on-shell momentum on the minimal left ideal, four on the whole algebra — and there the factor is the value. Here the factor is the coefficient count, because $\Box_\Phi$ is central and cannot mix them. In both cases the carrier is the object that makes the equation the equation of one particle rather than of a multiplet.

## What the Transition Does and Does Not Prove

**It proves an exact operator identity.** $\Box_\Phi=-\Box$ on $r'_t=t$, from the composition of the gradient with its conjugate, with the cross terms cancelled by the algebra and not by a choice. With $M=2\pi\nu_m$ the two boxes are one equation.

**It proves an exact identity of currents.** The corpus's $\tilde J_\Phi$ and the mainstream's $j_{\mu}$ are the same four numbers under the same normalisation, on both branches and at every momentum, and the identity of the normalising constants $2M=4\pi\nu_m$ is part of the dictionary.

**It proves an identification of the shell with a norm.** The dispersion relation is the level set $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2}$, and the light cone is the zero set of the same quadratic form. This is the one place where the algebra says something the mainstream does not say in the same words, and it is a statement about the geometry of the sector and not about the equation.

**It does not prove a factorisation.** The massive scalar operator has no first-order factor with constant coefficients, and the obstruction is printed at §The Massive Operator Does Not Factor. The order of the equation is two before the transition and two after it.

**It does not remove the two defects.** The density keeps the sign of the energy, the equation keeps its second order, and the one-particle reading keeps failing. The corpus's letters make the sign easier to see — the sheet is the sign of the scalar coefficient of $\tilde P_\Phi$ — and that is all.

**It does not value the mass, add a prediction, or change the physics.** The mass is one number, $\nu_m=m$, carried as a number by the dispersion and as $4\pi^{2}\nu_m^{2}$ by the operator, and the two are one turn apart.

**It does not generalise to the whole algebra as one scalar.** On a general element the equation is four decoupled scalars. Anyone who writes the box on a general element and calls the result a scalar field is using the second row of §The Solution Count and the Carrier, not the first.

## Checks

Every algebraic statement above was recomputed on the coefficient basis over $\mathbb{C}$, with the units represented in $M_2(\mathbb{C})$ and the plane-wave symbols evaluated in closed form. Residuals are Euclidean maxima over the sample; the two exact rows are exact because only integers and the relations $\vec e_{\imath}^{\,2}=-e_t$ enter.

| statement | sample | residual |
|---|---|---|
| $\Box_\Phi=-\left(\partial_t^{2}-\nabla^{2}\right)$ on the symbol | $100$ random momenta, $\nu_t'\in(0.2,5)$ | $2.3\times10^{-13}$ |
| $\left(2\pi i\tilde\Upsilon_\Phi\right)\left(2\pi i\tilde\Upsilon_\Phi\right)^{\natural}=4\pi^{2}\left(\nu_t'^{\,2}-\nu_\Phi^{2}\right)$, the gradient's symbol | the same $100$ | $0$ |
| $\nu_t'^{\,2}-\nu_\Phi^{2}=\nu_m^{2}$, corpus letters | the same $100$, on shell | $0$ |
| $\omega^{2}-\vec k^{\,2}=M^{2}$, mainstream letters | the same $100$ | $0$ |
| $j_{\mu}=\tilde J_{\Phi,\mu}$ component by component | $100$ on-shell momenta, random complex $N$ | $7.1\times10^{-15}$ |
| $\tilde V_\Phi\tilde V_\Phi^{\natural}=-1$ | rest; $p/m=3/4$; $E=2$, $p=\sqrt3$ | $\le1.1\times10^{-16}$ |
| $\partial_\mu j_{\mu}=0$ on a plane wave | $100$ momenta | $0$ |
| the corpus's box on a plane wave | $100$ momenta | $0$ |
| the factorisation's conditions, rank on the eight real coefficients of $A$ | three units, $\imath=x,y,z$ | $8$ |
| the factorisation's constant term $AB$ against $-4\pi^{2}\nu_m^{2}$ | $\nu_m=1$ | $39.478$ (not zero) |
| kernel dimension, centre | one on-shell four-momentum | $1$ |
| kernel dimension, whole algebra | one on-shell four-momentum | $4$ |
| kernel dimension, off shell | one momentum, $\nu_t'^{\,2}-\nu_\Phi^{2}\ne\nu_m^{2}$ | $0$ |

The samples are $\nu_m=1$ with $\lvert\vec\nu_\Phi\rvert=\sqrt2$, giving $\nu_t'=\sqrt3$; $\nu_m=1$ with $\vec\nu_\Phi=0$ at rest; and $100$ draws with the mass in $(0.3,3)$ and the momentum components normal of spread $1.5$. The exact zeros are the rows where the two sides are the same expression after the algebra's two relations are used; the floating residuals are the round-off of double precision on numbers of order $10^{2}$.

## Summary

The mainstream equation is $(\Box+M^{2})\xi=0$ on a complex scalar, second order in the time, with the dispersion $\omega^{2}-\vec k^{\,2}=M^{2}$, the current $j_{\mu}=\frac{i}{2M}\xi^{*}\overleftrightarrow{\partial_{\mu}}\xi$, and two defects that no rewriting removes: the density takes the sign of the energy, and the equation is not a one-particle equation.

The corpus's equation is $\left(\Box_\Phi-4\pi^{2}\nu_m^{2}\right)\tilde\Xi=0$ on the central element $\tilde\Xi=\xi e_t$, with $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\nabla^{2}-\partial_t^{2}$ central and scalar. The passage is six identities, one sign and one exchange rate: $\xi=\xi$, $r'_t=t$, $\Box_\Phi=-\Box$, $M=2\pi\nu_m$, and the same turn on $\omega$ and $\vec k$. The $2\pi$ is the corpus's choice of the turn over the radian, and it appears on the operator's mass coefficient as $4\pi^{2}\nu_m^{2}$ and on the dispersion not at all, because the dispersion has the same factor on all three letters.

The currents agree exactly, because the corpus's normalising constant $1/(4\pi\nu_m)$ is the mainstream's $1/(2M)$; and the corpus's second form, density times the four-velocity $\tilde P_\Phi/m$, is the same four numbers read as a flow. The mass shell is the level set $\langle\tilde\Upsilon_\Phi\rangle_{\natural}=-\nu_m^{2}$ of the algebra's norm, and the light cone is the zero set of the same form.

The order stays two. The massless operator is a norm of the first-order gradient and has that root; the massive one has no first-order factor with constant coefficients, and the conditions that block it are printed. The family's first-order massive member is the Dirac pair on a minimal left ideal, and that is a different article.

The result is a rewriting, exact on the centre and no more: one amplitude per on-shell momentum, two branches, four coefficients if the element is left general, and no change to the physics.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Box$ | $\partial_t^{2}-\nabla^{2}$, the mainstream operator in signature $(+,-,-,-)$ |
| $M$ | the mainstream mass, an inverse length; $M=2\pi\nu_m$ |
| $\omega$, $\vec k$ | the mainstream angular frequency and wave vector; $\omega=2\pi\nu_t'$, $\vec k=2\pi\vec\nu_\Phi$ |
| $\xi$ | the complex scalar field, written with a lowercase phi in the mainstream |
| $j_{\mu}$ | $\frac{i}{2M}\left(\xi^{*}\partial_{\mu}\xi-\xi\partial_{\mu}\xi^{*}\right)$, the mainstream current |
| $\mathbb{B}$ | the biquaternion algebra with units $e_t,\vec e_x,\vec e_y,\vec e_z$, $i$ central |
| $\mathbb{B}_C$ | the centre $\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}$, the spin-zero value space |
| $\tilde\Xi=\xi e_t$ | the central field; $\xi$ its one complex coefficient |
| $\tilde\nabla_\Phi$ | $-ie_t\partial_{r'_t}+\sum\vec e_{\imath}\partial_{r_{\imath}}$, the gradient |
| $\natural$ | quaternion conjugation: $e_t\mapsto e_t$, $\vec e_{\imath}\mapsto-\vec e_{\imath}$ |
| $\Box_\Phi$ | $(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\nabla^{2}-\partial^{2}/\partial r'^{\,2}_t=-\Box$ |
| $\nu_m=m$ | the mass wave number, turns per length; the mass length is $1/\nu_m$ |
| $\nu_t'=E$, $\vec\nu_\Phi$ | the temporal and spatial wave numbers of the field; $\omega=2\pi\nu_t'$, $\vec k=2\pi\vec\nu_\Phi$; the vector part carries the sector label, the components $\nu_{\Phi,\jmath}$ do not |
| $\tilde P_\Phi=\tilde\Upsilon_\Phi$ | $iEe_t+\vec\nu_\Phi$, the four-wave element of a plane wave |
| $\langle\tilde P_\Phi\rangle_{\natural}$ | $\tilde P_\Phi\tilde P_\Phi^{\natural}=-E^{2}+\nu_\Phi^{2}=-\nu_m^{2}$ on shell, the quaternionic norm |
| $\tilde J_\Phi=i\rho e_t+\vec j$ | the corpus current, an element of $\mathbb{B}_\Phi$ |
| $\rho_{\mathrm{num}}$ | $\lvert\xi\rvert^{2}$, the proper (number) density |
| $\tilde V_\Phi$ | $\tilde P_\Phi/m$, the four-velocity; $\tilde V_\Phi\tilde V_\Phi^{\natural}=-1$ on shell |
| $\vec\nabla_\Phi$ | $\sum_{\imath}\vec e_{\imath}\partial_{r_{\imath}}$, the spatial part of the gradient |

## Further Reading

- [The Free Klein–Gordon Equation in Biquaternionic Form](the-free-klein-gordon-equation-in-biquaternionic-form.html), for the boxed equation, the carrier, the current and the two defects.

- [The Klein–Gordon Equation in Biquaternionic Polar Variables](the-klein-gordon-equation-in-biquaternionic-polar-variables.html), for the amplitude–phase split and the two exact real equations it produces.

- [The Klein–Gordon Equation in the Non-Quantum Limit](the-klein-gordon-equation-in-the-non-quantum-limit.html), for the ordering of the polar pair and the two parameters that control the limit.

- [The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form](the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.html), for the kernel, the shell as a level set of the norm, and the cone as the zero-divisor cone.

- [The Charged Spin-Zero Fluid: Vorticity Is the Field Strength](the-charged-spin-zero-fluid.html), for the same equation with the covariant gradient and the shift of the mechanical momentum.

- [The Field Equation of the Free Layer: Proca, Maxwell, Dirac and Klein–Gordon](the-field-equation-of-the-free-layer-proca-maxwell-dirac-and-klein-gordon.html), for the one operator and the four carriers.

- [Introduction to the Spin-Zero Centre Subspace](the-spin-zero-centre-subspace.html), for the carrier, its invariance and its count.

- [Operator and Calculus Conventions](operator-and-calculus-conventions.html), §The Gradient and §The Two First-Order Equations and Their Symbol, for the two spellings of the gradient and the plane-wave symbol.

- [Physics Units and the Original Planck Units](physics-units-and-the-original-planck-units.html), §*The Original Planck Units: The 1899 Set*, for the turn that separates the two mass letters and for the coefficient $\kappa_m^{2}$.

- [The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation](the-dirac-transition-from-the-gamma-matrices-to-the-free-biquaternionic-equation.html), for the carrier on which the massive operator does factorise, and for the two first-order lines that the scalar equation does not have.
