# __The Proca Transition: From the Four-Vector Equation to the Biquaternionic Material-Sector Equation__

## Introduction

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The mass is carried by the mass wave number $\nu_m$; the angular mass is

$$
\mu=2\pi\nu_m,
$$

and the corpus's $4\pi^2\nu_m^2$ is $\mu^2$. The symbol $\mu$ is used throughout this article because the tensor equations are written with it and the biquaternion equations are written with $4\pi^2\nu_m^2$; they are one number.

This article does one thing: it takes the Proca equation in the form every textbook prints, a real four-vector $A_{\imath}$ and the antisymmetric field strength $F_{\imath\jmath}$, and it walks, step by step, to the equation the physics series carries as its definition,

$$
\boxed{\;\tilde\nabla_\Phi\tilde F=4\pi^2\nu_m^2\,\tilde A_\Phi,\qquad
\tilde F=\operatorname{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)\;}
$$

stated once for all in *The Free Proca Equation in Biquaternionic Form*. The passage is shorter than the Dirac passage because the Proca equation is already second order: there is no factorisation, no pair of first-order lines, and no plane to supply. What replaces those is the **material sector**, the four-real-dimensional anti-Hermitian half of the algebra, and the whole content of the transition is that the four real components of $A_{\imath}$ are exactly the four real coefficients of an element of that sector.

**What the article claims.** Three things, and the third is the one worth reading.

First, the **dictionary** is exact. The four real numbers $(A_t,A_x,A_y,A_z)$ are the four real coefficients of

$$
\tilde A_\Phi=iA_te_t+A_x\vec e_x+A_y\vec e_y+A_z\vec e_z\in\mathbb B_\Phi,
$$

the potential anti-Hermitian, $\tilde A_\Phi^{*}=-\tilde A_\Phi$. The six real numbers of $F_{\imath\jmath}$ are the real and imaginary parts of the three complex coefficients of the pure vector

$$
\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\operatorname{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)
=-\bigl(\vec E+i\vec B\bigr),
$$

with $\vec E$ and $\vec B$ the electric and magnetic amplitudes. The scalar part of the same expression is the divergence,

$$
\operatorname{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)=i\,\sum_{\jmath}\partial_{\jmath}A_{\jmath},
$$

so the Lorenz condition is the vanishing of a scalar in the algebra and not a separate postulate. Each identity is checked numerically in §*Checks*.

Second, the **equation** is the tensor equation. In the series convention, which is the metric $(-,+,+,+)$ and the wave operator $\Box_\Phi=\Delta-\partial_t^2$, the tensor Proca equation is

$$
\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath},
$$

and its four real components are exactly the four real components of the corpus equation. The two operators are related by the time-slot factor,

$$
\mathcal P_{\mathrm{corp}}=\operatorname{diag}(i,1,1,1)\,\mathcal P_{\mathrm{tens}},
$$

in the basis $(A_t,\vec A)$; the identity is verified to below $10^{-14}$ on five hundred random modes. The mass term is the only place the mass enters, and it enters as a central scalar multiplying the potential.

Third, the **closure of the carrier** is the material sector, and the sentence that names it is the one genuinely new input. The two objects are not the same object and the corpus keeps them apart. The spin-one **carrier** is the triple $\mathfrak k=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}$, of real dimension three, acted on by conjugation; it is what the spin fills, and $2s+1=\dim_{\mathbb R}\mathfrak k$. It is not stable under the group: a boost sends $\vec u\in\mathfrak k$ to $\cosh\xi\,\vec u-i\sinh\xi\,e_t$, which leaves the triple along the line $\mathbb R(ie_t)$. The smallest real subspace that contains $\mathfrak k$ and is stable under the whole group is therefore $\mathfrak k\oplus\mathbb R(ie_t)=\mathbb B_\Phi$, of real dimension four, and the corpus calls it the **closure** of the carrier. The potential does not live on the carrier; it lives on the closure, and the amplitude is the object that needs the fourth dimension. The statement 'the physical potential is anti-Hermitian' is a statement about the closure, and it is the only place where this article uses more than the component dictionary. The Proca operator commutes with the sector involution $*$, so it preserves both $\mathbb B_\Phi$ and its orthogonal complement $\mathbb B_\Psi$. On $\mathbb B_\Phi$ the equation has three real amplitudes per wavevector, exactly the four-vector's four components minus the one Lorenz constraint. On the whole algebra it has six, because the informational sector is a second copy. The physical theory restricts to $\mathbb B_\Phi$; the second copy is excluded by the carrier sentence, not by the equation. This is the Proca analogue of the Dirac carrier restriction, but it is cleaner: the Proca potential's four real components already are the four-vector, and the only extra sentence is "take the anti-Hermitian half".

**What the article does not claim.** It does not value the mass, does not add a prediction, and does not identify the biquaternion equation with Lanczos's or Gsponer–Hurni's two-sided forms. It does not derive spin $1$ from the algebra: the three states are read off the three vector units, and the identity $2s+1=\dim_{\mathbb R}\mathfrak k$ is stated in *Introduction to the Spin-One Anti-Hermitian Subspace*, not proved here. It fixes no representation of the arrays beyond the component display of the tensor equation, and it never mixes the display of $F_{\imath\jmath}$ with the algebra of the operator. It does not couple the field to a current; the minimal coupling is *The Minimal Coupling in Biquaternionic Form*.

The order is the order of the derivation. §*The Mainstream Equation* states the four-vector equation, the field strength, the Lorenz condition and the plane wave. §*The Biquaternionic Equation* fixes the algebra, the two sectors and the material potential. §*The Dictionary* maps the four potential components and the six field-strength components. §*The Equation, Component by Component* writes the corpus equation and the tensor equation in the same basis. §*Reduction to Klein–Gordon and the Three States* is the constraint and the count. §*The Transition, Step by Step* is the recipe, numbered. §*The Solution Count* is the counting that separates the physical sector from the informational copy. §*What the Transition Does and Does Not Prove* closes the argument, and §*Checks* prints the residuals.

## The Mainstream Equation

### The Setting

The equation is written on Minkowski space in the series convention. The series has **one** metric, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, and the minus is made once, on the time: $R_t=ir'_t$, so $\partial_t=-i\partial/\partial r'_t$ and the wave operator is

$$
\Box_\Phi=\sum_{\imath}\partial_{\imath}\partial_{\imath}=\Delta-\partial_t^{\,2}.
$$

A frame carries a coordinate, not a metric, and there is no second signature in this article: no index is raised, no index is lowered, and $\varepsilon_t=-1$ in the sums is the whole of the minus. The translation to the mostly-minus display of other texts is one overall sign of the wave operator, and it is collected in §*Sign, Phase, and the $2\pi$*.

Coordinates are $(t,x,y,z)$ with $R_t=ir'_t$ and $R_{\imath}=r_{\imath}$, and the wave four-vector of a plane wave is $K=(-\omega,\vec k)$ in the gradient's symbol, with $\vec k$ the angular wavevector. The phase is

$$
\theta=\omega t-\vec k\cdot\vec r,
$$

and a real field is written $A_{\imath}(x)=A_{\imath,0}\cos\theta$ when it is a plane wave, with $A_{\imath,0}$ real. The angular wave number is $\vec k=2\pi\vec\nu_\Phi$ and the angular frequency is $\omega=2\pi\nu_t'$; the corpus's letters $\vec\nu_\Phi$ and $\nu_t'$ are these divided by $2\pi$.

**The field.** The Proca field is a real four-vector,

$$
A_{\imath}=(A_t,\vec A)=(A_t,A_x,A_y,A_z),
$$

four real numbers with every index low. **No index is raised anywhere in this article**, at any point of any derivation: the series has one metric, the unit metric, and a metric that is the identity raises nothing, so a raised index would name the same index and is a defect wherever it stands. What a raising would have done is done by the weight, and a contraction names its summed index,

$$
\sum_{\imath}A_{\imath}A_{\imath}=-A_t^{\,2}+\vec A^{\,2},\qquad
\sum_{\imath}\partial_{\imath}A_{\imath}=\partial_tA_t+\nabla\cdot\vec A,
\qquad
\varepsilon_t=-1,\quad\varepsilon_x=\varepsilon_y=\varepsilon_z=+1 .
$$

The sum is always written, never left to a summation convention, and the weight $\varepsilon_{\imath}$ is carried inside it. There is no second potential and no gauge redundancy at this stage; the mass term will remove the redundancy that the massless theory has.

**The field strength.** The antisymmetric tensor is one object with six independent components,

$$
F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath},
\qquad
\partial_{\imath}=\frac{\partial}{\partial R_{\imath}},\quad R_t=ir'_t,\quad R_{\imath}=r_{\imath},
$$

and it has no second spelling: no component of it is written twice, once up and once down. Its two vector parts are the electric and magnetic amplitudes, and on a plane wave they are

$$
E_{\imath}=\omega A_{\imath,0}-k_{\imath} A_{t,0},\qquad
B_{\imath}=\sum_{\jmath,\ell}\epsilon_{\imath\jmath\ell}\,k_{\jmath} A_{\ell,0}.
$$

These are the six real numbers the tensor carries, and the dictionary of §*The Dictionary* sends them to the three complex coefficients of $\tilde F$. The factor $i$ that the imaginary time slot carries does not appear in these two vectors: it sits in the dictionary, and §*The Dictionary* states it once.

**The equation.** For a field of angular mass $\mu$,

$$
\boxed{\;\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath}\;}
$$

with the sum named and the weight inside it. The equation is second order in the derivatives, it is linear, and it is the Euler–Lagrange equation of

$$
\mathcal L=-\tfrac14\sum_{\imath\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^{2}\sum_{\imath}A_{\imath}A_{\imath},
$$

with $\sum_{\imath\jmath}$ the weighted double sum. The mass term has the sign that makes the energy positive — the other relative sign gives the same equation and a negative energy — and it is the only term that is not invariant under $A_{\imath}\mapsto A_{\imath}+\partial_{\imath}\Gamma$. That is the whole difference between the Proca field and the Maxwell field.

### The Field Strength and the Equation

Written out, the field strength has six independent components, three electric and three magnetic. The electric components are

$$
F_{t\imath}=\partial_{t}A_{\imath}-\partial_{\imath}A_{t},
$$

and the magnetic components are the spatial ones,

$$
F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath},\qquad
\imath,\jmath\in\{x,y,z\}.
$$

The three electric components are the three numbers of $\vec E$ and the three magnetic ones are the three numbers of $\vec B$. The two readings of the same six numbers differ by the factor $i$ that the imaginary time slot carries, which is why the dictionary of §*The Dictionary* is written on the algebra's letters and not on the array. The pair $(\vec E,\vec B)$ is the same pair of real fields in any convention, and nothing in it depends on the mass. On a plane wave the components give

$$
E_{\imath}=\omega A_{\imath,0}-k_{\imath} A_{t,0},\qquad
B_{\imath}=\sum_{\jmath,\ell}\epsilon_{\imath\jmath\ell}k_{\jmath} A_{\ell,0},
$$

or, in vector notation,

$$
\vec E=\omega\vec A_0-\vec kA_{t,0},\qquad \vec B=\vec k\times\vec A_0.
$$

These are the two formulas the examples use. The electric field is minus the time derivative of the vector potential minus the gradient of the scalar potential; the magnetic field is the curl of the vector potential. Nothing in the pair depends on the mass, and that is why the dictionary can be stated before the equation is used.

**The equation in components.** The four components of $\sum_{\imath}\partial_{\imath} F_{\imath\jmath}=\mu^{2}A_{\jmath}$ are one scalar equation and one vector equation. The scalar one is the time component,

$$
\nabla\cdot\vec E+\mu^2A_t=0,
$$

and the vector one is

$$
\partial_t\vec E-\nabla\times\vec B=\mu^2\vec A.
$$

The signs are fixed by the rest-frame solution: at $\vec k=0$ and $\omega=\mu$, a constant vector $\vec A_0$ gives $\vec E=\mu\vec A_0$, $\vec B=0$, and the vector equation reads $\mu^2\vec A_0=\mu^2\vec A_0$. The scalar equation reads $0=0$. That is the check that the signs are the ones used below, and it fixes no convention that could have been chosen otherwise.

### The Equation in Terms of the Potential

The field strength is a definition and not an independent variable, $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$, valid for every potential. Substituting it into the equation gives an equation in the potential alone. The contraction is

$$
\sum_{\imath}\partial_{\imath}F_{\imath\jmath}
=\sum_{\imath}\partial_{\imath}\bigl(\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}\bigr)
=\Box_\Phi A_{\jmath}-\partial_{\jmath}\Bigl(\sum_{\imath}\partial_{\imath}A_{\imath}\Bigr),
\qquad
\Box_\Phi=\sum_{\imath}\partial_{\imath}\partial_{\imath}=\Delta-\partial_t^{\,2},
$$

so the Proca equation reads

$$
\boxed{\;(\Box_\Phi-\mu^{2})\,A_{\jmath}=\partial_{\jmath}\Bigl(\sum_{\imath}\partial_{\imath}A_{\imath}\Bigr)\;}
$$

This is the Klein–Gordon equation with one extra term, and the extra term is a gradient. Two things follow, and both are worth stating because they are what the $\tilde F$ notation hides.

**The gradient term is not decoration.** Dropping it gives $(\Box_\Phi-\mu^{2})A_{\jmath}=0$, which is four independent Klein–Gordon fields and therefore four propagating modes, the fourth with the wrong-sign norm. The mass term alone does not remove it: the term that removes it is the gradient, and the mechanism is the divergence. Take the weighted divergence of the boxed equation:

$$
\sum_{\jmath}\partial_{\jmath}(\Box_\Phi-\mu^{2})A_{\jmath}
=\sum_{\jmath}\partial_{\jmath}\partial_{\jmath}\Bigl(\sum_{\imath}\partial_{\imath}A_{\imath}\Bigr),
\qquad\text{that is,}\qquad
(\Box_\Phi-\mu^{2})d=\Box_\Phi d,
$$

with $d=\sum_{\imath}\partial_{\imath}A_{\imath}$. The wave operator cancels and $\mu^{2}d=0$ is left: the Lorenz condition, in one line, with no antisymmetry argument. Antisymmetry is what makes the same cancellation look like an identity in the $\tilde F$ writing; the potential's writing shows it as a cancellation between two second derivatives.

**The Lagrangian without the field strength.** The same substitution can be made in the action, and it is an algebraic identity rather than an equivalence up to a total derivative. Write $G=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$ and split it into its scalar part $S=\mathrm{Sc}(G)=i d$ and its pure part $\tilde F$. A central scalar multiplies a pure vector into a mixed element whose scalar part vanishes, so

$$
\langle G\rangle_\natural=\bigl\langle\tilde F+S\bigr\rangle_\natural=\bigl\langle\tilde F\bigr\rangle_\natural+S^{2}
=\bigl\langle\tilde F\bigr\rangle_\natural-d^{\,2},
$$

that is, $\langle\tilde F\rangle_\natural=\langle G\rangle_\natural+d^{\,2}$. The action of §*The Mainstream Equation* is therefore

$$
\mathcal L=\tfrac12\operatorname{Re}\bigl\langle(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr\rangle_\natural
+\tfrac12\Bigl(\sum_{\imath}\partial_{\imath}A_{\imath}\Bigr)^{2}
-\tfrac12\mu^{2}\langle\tilde A_\Phi\rangle_\natural,
$$

a functional of the four components of $\tilde A_\Phi$ and of their first derivatives, with no field strength in it. The sign of the middle term is the one that makes the two expressions equal, and it is the sign that a reader who calls it a gauge-fixing term gets wrong: it is not a choice of gauge, it is what remains of $\tilde F^{2}$ when the scalar part is put back. Both identities were checked on random modes: $\langle\tilde F\rangle_\natural=\langle G\rangle_\natural+d^{2}$ and the equality of the two Lagrangians hold to $7.1\times10^{-15}$ and $3.6\times10^{-15}$ respectively.

**What is lost by not writing $\tilde F$.** Nothing in the equation and nothing in the action: the two writings are the same four real equations. What is lost is the reading. The six real numbers of $F_{\imath\jmath}$ are the pair $(\vec E,\vec B)$ in which the three states are visible, and the antisymmetry is what makes the divergence an identity rather than a cancellation. The field strength is the object that carries the spin; the potential is the object that carries the dynamics. The transition below is the statement that on the material sector they are one element and one projection of its conjugate gradient.

### The Lorenz Condition and the Count

The mass term does two things at once, and the first is the constraint. Contract the equation with the weighted derivative $\sum_{\jmath}\partial_{\jmath}$:

$$
\sum_{\imath,\jmath}\partial_{\jmath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}\sum_{\jmath}\partial_{\jmath}A_{\jmath}.
$$

The left side vanishes identically, because $F_{\imath\jmath}$ is antisymmetric in its two slots and the double derivative is symmetric. Therefore

$$
\mu^{2}\sum_{\jmath}\partial_{\jmath}A_{\jmath}=0.
$$

For $\mu\ne0$ this is the **Lorenz condition**,

$$
\boxed{\;\sum_{\jmath}\partial_{\jmath}A_{\jmath}=\partial_tA_t+\nabla\cdot\vec A=0\;}
$$

It is not an extra postulate and it is not a choice of gauge: it is a consequence of the equation and the mass. For $\mu=0$ the same contraction gives $0=0$, and the condition becomes a choice; that is the Maxwell boundary treated in *The Massless Boundary of a Proca Mode*.

**The count.** With the Lorenz condition, the field strength contracts to the wave operator. The identity is the one of §*The Equation in Terms of the Potential*,

$$
\sum_{\imath}\partial_{\imath}F_{\imath\jmath}
=\Box_\Phi A_{\jmath}-\partial_{\jmath}\Bigl(\sum_{\imath}\partial_{\imath}A_{\imath}\Bigr)
=\Box_\Phi A_{\jmath},
$$

so the equation becomes four copies of the Klein–Gordon equation,

$$
(\Box_\Phi-\mu^2)A_{\jmath}=0.
$$

The original field had four real components. The Lorenz condition removes one, and the remaining three are the three polarisations of a massive vector: two transverse to the wavevector and one longitudinal along it. The count is

$$
4-1=3.
$$

This is the number the corpus equation must reproduce on its material sector, and §*The Solution Count* shows that it does, with no factor of two and no minimal ideal.

### The Plane Wave and the Three States

Write the real four-vector as a plane wave,

$$
A_{\imath}(x)=A_{\imath,0}\cos\theta,\qquad \theta=\omega t-\vec k\cdot\vec r.
$$

The field strength is

$$
\vec E=\bigl(\omega\vec A_0-\vec kA_{t,0}\bigr)\sin\theta,\qquad
\vec B=\bigl(\vec k\times\vec A_0\bigr)\sin\theta,
$$

and the Lorenz condition is

$$
\omega A_{t,0}=\vec k\cdot\vec A_0.
$$

The equation is satisfied if and only if the dispersion relation holds,

$$
\omega^2=\vec k^{\,2}+\mu^2.
$$

The three independent amplitudes are the three components of $\vec A_0$ after the time component is fixed by the Lorenz condition. It is convenient to choose an orthonormal pair $\vec\epsilon_\pm$ transverse to $\vec k$ and the unit vector $\hat k$ along $\vec k$. Then

$$
\vec A_0=A_+\vec\epsilon_+ + A_-\vec\epsilon_-+A_L\hat k,
\qquad
A_{t,0}=\frac{|\vec k|}{\omega}A_L,
$$

and the fields separate into the two transverse modes and the longitudinal one:

$$
\vec E_\pm=\omega A_\pm\vec\epsilon_\pm\sin\theta,\qquad
\vec B_\pm=\pm|\vec k|A_\pm\vec\epsilon_\mp\sin\theta,
$$

$$
\vec E_L=\frac{\mu^2}{\omega}A_L\hat k\sin\theta,\qquad
\vec B_L=0.
$$

The longitudinal electric field is the mass in motion: it is proportional to $\mu^2$, it vanishes at $\mu=0$, and it is the one state that has no magnetic partner. The transverse fields satisfy $|\vec E_\pm|=(\omega/|\vec k|)|\vec B_\pm|$, and at $\mu=0$ the ratio is one, the null field of Maxwell theory. The invariant

$$
I_1=\vec E^{\,2}-\vec B^{\,2}
$$

is $\mu^2A_\pm^2\sin^2\theta$ for a transverse mode and $(\mu^4/\omega^2)A_L^2\sin^2\theta$ for the longitudinal one; the second invariant $\vec E\cdot\vec B$ vanishes for all three. These are the numbers the biquaternion calculation must reproduce, and the worked cases *The Three States of a Massive Vector at Rest* and *A Massive Vector Plane Wave* reproduce them.


## The Biquaternionic Equation

### The Algebra and the Two Sectors

The algebra is $\mathbb B$, the complexified quaternions. The units are $e_t,\vec e_x,\vec e_y,\vec e_z$, with $e_t$ the identity,

$$
\vec e_x^2=\vec e_y^2=\vec e_z^2=-e_t,\qquad
\vec e_x\vec e_y=\vec e_z,\quad
\vec e_y\vec e_z=\vec e_x,\quad
\vec e_z\vec e_x=\vec e_y,
$$

and the reverse products the negatives. The central imaginary is $i$, with $i^2=-1$ and $i$ commuting with every unit. An element is

$$
\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,
\qquad Q_{\imath}\in\mathbb C,
$$

with $\imath\in\{x,y,z\}$, so $\mathbb B$ is a complex vector space of dimension four and a real vector space of dimension eight.

**The three conjugations.** They are used constantly and they are not the same operation.

- The **natural** conjugation $\natural$ is the $\mathbb C$-linear anti-automorphism that fixes $e_t$ and negates the three vector units,
$$
\natural(e_t)=e_t,\qquad \natural(\vec e_{\imath})=-\vec e_{\imath}.
$$
It is the quaternion conjugation of the algebra, extended to complex coefficients without touching them.
- The **coefficient** conjugation, written with a bar, conjugates the four complex coefficients and leaves the units alone.
- The **Hermitian** conjugation is their composition,
$$
X^{*}=\natural(\bar X).
$$
It is the anti-automorphism that the real form uses, and it is the one that defines the sectors.

**The two sectors.** The algebra splits into the fixed and the anti-fixed spaces of $*$:

$$
\mathbb B_\Phi=\{\,X\in\mathbb B:X^{*}=-X\,\},\qquad
\mathbb B_\Psi=\{\,X\in\mathbb B:X^{*}=+X\,\}.
$$

Both are real vector spaces of dimension four, and $\mathbb B=\mathbb B_\Phi\oplus\mathbb B_\Psi$ as a real vector space. The first is the **material sector**, the closure of the spin-one carrier and the space the Proca potential lives on; the second is the **informational sector**, and it is the second copy that §*The Solution Count* counts and excludes. The names are the corpus's; the mathematics of the split is *The Spin-One Anti-Hermitian Subspace*.

**The material element.** A general element of $\mathbb B_\Phi$ is written

$$
\tilde A_\Phi=i a_t e_t+\vec A,
\qquad a_t\in\mathbb R,\quad \vec A=A_x\vec e_x+A_y\vec e_y+A_z\vec e_z,\quad A_{\imath}\in\mathbb R.
$$

The time coefficient is imaginary and the three space coefficients are real; that is what $X^*=-X$ forces: the bar conjugates the coefficients, and $\natural$ fixes $e_t$ and negates the vector units, so a real time coefficient would double back to itself and survive the star, while an imaginary one and the three real spatial coefficients change sign. The four real numbers $(a_t,A_x,A_y,A_z)$ are the four components of the four-vector. The corpus's norm on the sector is

$$
N(\tilde A_\Phi)=|\vec A|^2-a_t^2,
$$

with signs $(3,1)$: positive on the spatial triple, negative on the time line. This is the norm the corpus uses to select the closure, and on the material sector the spectrum of an element is imaginary, which is the spectral statement of the same sign.

### The Material Potential

The identification is one line:

$$
\boxed{\;A_{\imath}=(A_t,\vec A)\ \longleftrightarrow\ \tilde A_\Phi=iA_te_t+\vec A\;}
$$

The time component of the four-vector is the coefficient of the imaginary identity, and the three space components are the coefficients of the three vector units. The map is a real-linear isomorphism $\mathbb R^4\to\mathbb B_\Phi$; it is onto because every anti-Hermitian element has that form, and it is one-to-one because the four units are a real basis. There is no factor of $2$, no $1/\sqrt2$, and no choice of frame.

The inverse map reads the four real numbers back:

$$
A_t=-i\,\operatorname{Sc}(\tilde A_\Phi),\qquad
A_{\imath}=-\operatorname{Sc}\!\bigl(\tilde A_\Phi\,\natural(\vec e_{\imath})\bigr),
$$

or, in the coefficient display, $A_t=a_t$ and $A_{\imath}=A_{\imath}$. The time component is recovered from the imaginary part of the scalar coefficient, not from the real part; that is the only place the $i$ of the time slot shows up in the inverse map.

**Why the time slot is imaginary.** The factor $i$ is not a convention of the article. The Hermitian conjugation $*$ is the operation that the real form uses, and the anti-Hermitian condition forces the time coefficient to be purely imaginary and the space coefficients to be real. If the time coefficient were real, the element would be in $\mathbb B_\Psi$, the informational sector, and its norm would have the opposite sign. The corpus's spin-one article states the same fact from the group side: the boost sends a real vector out of the triple and into the line $\mathbb R(ie_t)$, and the closure of the triple is precisely the material sector with that line added. The four components of the field are the three-vector plus the one real number the closure supplies.

### The Field Strength as a Pure Vector

The gradient is

$$
\tilde\nabla_\Phi=e_t\frac{\partial}{\partial R_t}
+\vec e_x\frac{\partial}{\partial R_x}
+\vec e_y\frac{\partial}{\partial R_y}
+\vec e_z\frac{\partial}{\partial R_z},
$$

where $R_t=i r_t'$ is the corpus's imaginary time coordinate and $R_{\imath}=r_{\imath}$ are the space coordinates. The natural conjugate is

$$
(\tilde\nabla_\Phi)^{\natural}
=e_t\frac{\partial}{\partial R_t}
-\vec e_x\frac{\partial}{\partial R_x}
-\vec e_y\frac{\partial}{\partial R_y}
-\vec e_z\frac{\partial}{\partial R_z}.
$$

The wave operator is their product,

$$
\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}
=\Delta_\Phi-\frac{\partial^2}{\partial r_t'^2},
$$

which is the series convention's $\Delta-\partial_t^2$; on a plane wave $e^{-i\theta}$ it is $\omega^2-\vec k^{\,2}$, the Fourier image of $k_L^2$. The sign is the one the corpus uses and the one the tensor equations of §*The Mainstream Equation* use.

**The definition.** The field strength is the pure-vector part of the conjugate gradient acting on the potential:

$$
\boxed{\;\tilde F=\operatorname{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)
=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi
-\operatorname{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)\;}
$$

The subtraction of the scalar part is the projection onto the pure part. It is not optional: the conjugate gradient of a material potential has a scalar part, and that scalar part is the divergence. The pure part is the six-component field strength, and the scalar part is the constraint. The two are separated by the same operation that separates the scalar and vector parts of any element of $\mathbb B$.

**Why a pure vector carries six numbers.** A pure vector has three complex coefficients, so six real numbers. The antisymmetric $F_{\imath\jmath}$ also has six independent components. The identification is component by component and is stated in §*The Dictionary*; the structural reason is that the Hodge dual is a complex structure on the pure part, $\star^2=-1$, so the six real components split into two three-dimensional halves that the dual exchanges. The split is *The Third Polarization and the Self-Dual Split of the Massive Field Strength*; this article only uses the component dictionary.

### The Gradient and the Mass Term

The corpus equation is

$$
\boxed{\;\tilde\nabla_\Phi\tilde F=4\pi^2\nu_m^2\,\tilde A_\Phi\;}
$$

with $\tilde F$ as above. The left side is a composition of three operations: the conjugate gradient, the projection onto the pure part, and the gradient. The right side is the mass term, a central scalar multiplying the potential. The mass is the only dimensionful letter in the equation, and it enters in exactly one place.

**The operator.** Write

$$
\mathcal P(\tilde A)=\tilde\nabla_\Phi\operatorname{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A\right)-\mu^2\tilde A,
\qquad \mu^2=4\pi^2\nu_m^2.
$$

The equation is $\mathcal P(\tilde A_\Phi)=0$. The operator is real-linear and second order. It is not a single left multiplication, and this is the structural difference from the Dirac free pair: the Dirac pair is two first-order left multiplications, one by the gradient and one by its conjugate; the Proca operator is the gradient of the pure part of the conjugate gradient, and the projection in the middle is what makes it a second-order operator with a constraint. The projection is also what makes the operator preserve the sectors: $\natural$ and the coefficient conjugation commute with the projection, and the mass is central. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

**The sector statement.** The operator commutes with $*$,

$$
\mathcal P(X^{*})=\mathcal P(X)^{*},
$$

because every coefficient in $\mathcal P$ is real and the two conjugations reverse the order of the product. Therefore $\mathcal P$ maps $\mathbb B_\Phi$ to itself and $\mathbb B_\Psi$ to itself. The physical potential is in $\mathbb B_\Phi$; the restriction is the carrier sentence of §*The Transition*, and it is the only place where the transition uses more than the component dictionary. The identity is checked in §*Checks*.

## The Dictionary

### The Four Potential Components

The potential dictionary is the one line of §*The Material Potential*. It is repeated here with the signs of the series convention explicit:

$$
A_t=a_t,\qquad A_x=A_x,\qquad A_y=A_y,\qquad A_z=A_z,
\qquad \tilde A_\Phi=i a_t e_t+A_x\vec e_x+A_y\vec e_y+A_z\vec e_z.
$$

The map is an isomorphism of real vector spaces. It does not use the mass, the equation, or the frame; it is the statement that the four real components of the four-vector and the four real coefficients of the material element are the same four numbers.

**The inverse.** The scalar coefficient is $i a_t$, so

$$
a_t=\operatorname{Im}(Q_t),\qquad A_{\imath}=Q_{\imath},
$$

where $Q_t,Q_{\imath}$ are the four coefficients of $\tilde A_\Phi$. The three space coefficients are real; the time coefficient is purely imaginary. A general element of $\mathbb B$ has four complex coefficients and does not have this form; the material condition is four real equations, and it cuts the real dimension from eight to four.

### The Six Field-Strength Components

On a plane wave the conjugate gradient acts by left multiplication by

$$
K^{\natural}=-\omega e_t-i\vec k,
\qquad \vec k=2\pi\vec\nu_\Phi,
$$

and the potential amplitude is $\tilde A_0=iA_te_t+\vec A_0$. The product is

$$
K^{\natural}\tilde A_0
=-\bigl(\omega\vec A_0-\vec kA_t\bigr)
-i\bigl(\vec k\times\vec A_0\bigr)
+\text{(scalar part)}.
$$

The scalar part is computed in §*The Scalar Part and the Lorenz Condition*; the pure part is

$$
\tilde F_0=-\bigl(\vec E+i\vec B\bigr),
\qquad
\vec E=\omega\vec A_0-\vec kA_t,\qquad
\vec B=\vec k\times\vec A_0.
$$

This is the dictionary. The three complex coefficients of $\tilde F_0$ are the three components of $-\vec E-i\vec B$; their real parts are $-\vec E$ and their imaginary parts are $-\vec B$. The six real numbers of the tensor are therefore the real and imaginary parts of the three complex coefficients, and the signs are the series convention's.

**The component table.** The six numbers of $F_{\imath\jmath}$ and the pair $(\vec E,\vec B)$ are the same six numbers read with the weight of the time slot and with the factor $i$ that the slot carries. Rather than a formula with signs that would have to be got right per convention, the table gives the dictionary entry by entry,

| algebra | tensor | value on the mode |
|---|---|---|
| $\operatorname{Re}\tilde F_x$ | $-F_{tx}$ | $-E_x$ |
| $\operatorname{Im}\tilde F_x$ | $-F_{yz}$ | $-B_x$ |
| $\operatorname{Re}\tilde F_y$ | $-F_{ty}$ | $-E_y$ |
| $\operatorname{Im}\tilde F_y$ | $-F_{zx}$ | $-B_y$ |
| $\operatorname{Re}\tilde F_z$ | $-F_{tz}$ | $-E_z$ |
| $\operatorname{Im}\tilde F_z$ | $-F_{xy}$ | $-B_z$ |

The table is the whole of the six-component dictionary. The pairing of the imaginary part of $\tilde F_x$ with $F_{yz}$ is the statement that the Hodge dual pairs the $x$ direction with the $yz$ plane; the sign is the one that makes $\star\tilde F=-i\tilde F$.

**The Hodge dual.** On the pure part, left multiplication by $-i$ is the Hodge dual:

$$
\star\tilde F=-i\tilde F.
$$

In components, if $\tilde F=-(\vec E+i\vec B)$, then

$$
-i\tilde F=i\vec E-\vec B
=-\bigl(\vec B-i\vec E\bigr),
$$

so the dual exchanges $\vec E$ and $\vec B$ with the signs $(\vec E,\vec B)\mapsto(\vec B,-\vec E)$. The dual is a complex structure on the six-real-dimensional pure part, $\star^2=-1$, and its two eigenspaces, with eigenvalues $\pm i$, are the self-dual and anti-self-dual halves; in the $\vec E,\vec B$ display they are the two combinations $\vec N=\vec E+i\vec B$ and $\vec N^{*}=\vec E-i\vec B$. The massive field strength is a general pure vector and has both halves. This is the algebraic form of the split used in *The Third Polarization and the Self-Dual Split of the Massive Field Strength*.

### The Scalar Part and the Lorenz Condition

The scalar part of the same product is the divergence. With $K^{\natural}=-\omega e_t-i\vec k$ and $\tilde A_0=iA_te_t+\vec A_0$,

$$
\operatorname{Sc}\!\left(K^{\natural}\tilde A_0\right)
=(-\omega)(iA_t)-(-i\vec k)\cdot\vec A_0
=i\bigl(\vec k\cdot\vec A_0-\omega A_t\bigr).
$$

The tensor divergence on the mode is

$$
\sum_{\jmath}\partial_{\jmath}A_{\jmath}=-\omega A_t+\vec k\cdot\vec A_0
=\vec k\cdot\vec A_0-\omega A_t,
$$

so

$$
\boxed{\;\operatorname{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)
=i\,\sum_{\jmath}\partial_{\jmath}A_{\jmath}\;}
$$

The factor $i$ is the $i$ of the time slot. The Lorenz condition is the vanishing of the scalar part,

$$
\operatorname{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right)=0
\quad\Longleftrightarrow\quad
\sum_{\jmath}\partial_{\jmath}A_{\jmath}=0.
$$

This is the precise sense in which the constraint is an algebraic statement in the corpus: it is the scalar part of the conjugate gradient, and the field strength is what remains when that scalar part is removed. The projection $\operatorname{Vect}$ and the constraint are two halves of one operation.

### Sign, Phase, and the $2\pi$

Three conventions are worth stating once, because the corpus's displays and the tensor displays differ by them and the difference is not physics.

**The overall sign of $\tilde F$.** The corpus writes the field strength as $i\vec{\mathcal E}-\vec{\mathcal B}$ in several places, while this article writes $-\vec E-i\vec B$. The two displays agree if the corpus's letters are read as the complex amplitudes

$$
\vec{\mathcal E}=i\vec E,\qquad \vec{\mathcal B}=i\vec B,
$$

so that $i\vec{\mathcal E}-\vec{\mathcal B}=i(i\vec E)-i\vec B=-\vec E-i\vec B$. The letters $\vec{\mathcal E},\vec{\mathcal B}$ are complex amplitudes; the six real numbers are their real and imaginary parts, and those are the same six numbers in either display.

The difference is in the letters and not in the element, but it is worth saying what it costs to read the display literally. With $\vec E,\vec B$ real, the element $i\vec E-\vec B$ is exactly $-i$ times the field strength the projection produces, and it satisfies $\tilde\nabla_\Phi(i\vec E-\vec B)=-i\mu^2\tilde A_\Phi$: the mass term on the right is rotated by $-i$, and $-i\tilde A_\Phi$ lies in the informational sector when $\tilde A_\Phi$ lies in the material one. The literal reading therefore cannot be the field strength on $\mathbb B_\Phi$. The element that satisfies the equation with real $\vec E,\vec B$ is $-\vec E-i\vec B$, and that is the one the projection gives; the phase in the corpus's display is the phase of its complex amplitudes, not an extra sign of the field.

**The phase.** This article uses $e^{-i\theta}$ with $\theta=\omega t-\vec k\cdot\vec r$. On that mode the gradient's symbol is $K=-\omega e_t+i\vec k$ and the conjugate's is $K^{\natural}=-\omega e_t-i\vec k$. The corpus's $\tilde\Upsilon_\Phi=i(\omega/2\pi)e_t+\vec\nu_\Phi$ gives the same $K=2\pi i\tilde\Upsilon_\Phi$; the $2\pi$ is the corpus's normalization of the wave four-vector. With the other phase, $e^{+i\theta}$, the two symbols are interchanged and the signs of $\vec E$ and $\vec B$ are the other way; the invariants are unchanged.

**The $2\pi$.** The corpus's letters are wave numbers and frequencies, not angular ones. The dictionary is

$$
\vec k=2\pi\vec\nu_\Phi,\qquad \omega=2\pi\nu_t',\qquad \mu=2\pi\nu_m.
$$

The dispersion relation is $\omega^2=\vec k^{\,2}+\mu^2$, which is $4\pi^2(\vec\nu_\Phi^{\,2}+\nu_m^2)$ in the corpus's letters. The mass term in the equation is $4\pi^2\nu_m^2\tilde A_\Phi=\mu^2\tilde A_\Phi$. There is no other $2\pi$ in the transition; the factor appears once in the wave vector and once in the mass, and the ratio $\mu^2/\omega=2\pi\nu_m^2/\nu_t'$ carries one power of $2\pi$.

## The Equation, Component by Component

### The Corpus Equation

The corpus equation is

$$
\tilde\nabla_\Phi\tilde F=\mu^2\tilde A_\Phi,
\qquad
\tilde F=\operatorname{Vect}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\right).
$$

On a plane wave every derivative is a left multiplication by the symbol, so the equation becomes an algebraic equation on the four coefficients:

$$
K\tilde F_0=\mu^2\tilde A_0,
\qquad
K=-\omega e_t+i\vec k,
\qquad
\tilde F_0=K^{\natural}\tilde A_0-\operatorname{Sc}(K^{\natural}\tilde A_0).
$$

The scalar part is removed before the second multiplication; that is the projection. The equation is four complex equations on four complex coefficients, but the material condition reduces it to four real equations on the four real components. The next two subsections write those four equations.

### The Tensor Equation in the Series Convention

The tensor equation is

$$
\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath}.
$$

On the plane wave it is the pair

$$
\vec k\cdot\vec E=\mu^2A_t,
\qquad
\omega\vec E+\vec k\times\vec B=\mu^2\vec A,
$$

with $\vec E=\omega\vec A-\vec kA_t$ and $\vec B=\vec k\times\vec A$. The first is the time component and the second is the spatial one; the sign of the $\vec k\times\vec B$ term is the series convention's, and it is the sign that makes the rest-frame solution work. In position space the pair is

$$
\nabla\cdot\vec E+\mu^2A_t=0,
\qquad
\partial_t\vec E-\nabla\times\vec B=\mu^2\vec A.
$$

The two displays are the same pair, read on the mode and in position space.

**The expansion.** Substitute the fields:

$$
\vec k\cdot\bigl(\omega\vec A-\vec kA_t\bigr)=\mu^2A_t
\quad\Longrightarrow\quad
\omega\vec k\cdot\vec A=(\vec k^{\,2}+\mu^2)A_t,
$$

and

$$
\omega\bigl(\omega\vec A-\vec kA_t\bigr)+\vec k\times(\vec k\times\vec A)=\mu^2\vec A
\quad\Longrightarrow\quad
(\omega^2-\vec k^{\,2}-\mu^2)\vec A-\omega A_t\vec k+\vec k(\vec k\cdot\vec A)=0.
$$

These are the two equations the corpus equation must reproduce.

### The Residual Identity

The corpus operator on the mode is

$$
\mathcal P_{\mathrm{corp}}(\tilde A_0)
=K\bigl(K^{\natural}\tilde A_0-\operatorname{Sc}(K^{\natural}\tilde A_0)\bigr)-\mu^2\tilde A_0.
$$

The tensor operator on the same four real numbers is

$$
\mathcal P_{\mathrm{tens}}(A_t,\vec A)
=\begin{pmatrix}
\vec k\cdot\vec E-\mu^2A_t\\[2pt]
\omega\vec E+\vec k\times\vec B-\mu^2\vec A
\end{pmatrix}.
$$

A direct expansion, or a numerical evaluation on random modes, gives

$$
\boxed{\;\mathcal P_{\mathrm{corp}}
=\operatorname{diag}(i,1,1,1)\,\mathcal P_{\mathrm{tens}}\;}
$$

in the basis $(A_t,A_x,A_y,A_z)$. The time component of the corpus residual is $i$ times the time component of the tensor residual; the three space components are equal. The factor $i$ is the time slot's, and it is the only difference. The identity is checked to below $10^{-14}$ on five hundred random modes in §*Checks*.

**What the identity means.** The two equations $\mathcal P_{\mathrm{corp}}=0$ and $\mathcal P_{\mathrm{tens}}=0$ have exactly the same real solutions. The diagonal factor is invertible, so nothing is lost or added by passing from one to the other. The identity is stronger than "the same dispersion relation" and stronger than "the same three polarisations": it is an equality of the four residuals, component by component, on every mode and off shell. The only thing it does not do is identify the displays before the dictionary is applied; that is what §*The Dictionary* does.

### The Constraint Is Implied

The constraint is not put in by hand. Apply the conjugate gradient to the corpus equation and take the scalar part:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde F
=\mu^2(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi.
$$

The left side is $\Box_\Phi\tilde F$. The wave operator is a central scalar, and $\tilde F$ is a pure vector, so $\Box_\Phi\tilde F$ is a pure vector and its scalar part vanishes. The right side has scalar part $\mu^2S$, where $S$ is the scalar part of the conjugate gradient. Therefore

$$
0=\mu^2S.
$$

For $\mu\ne0$ this is $S=0$, which is the Lorenz condition of §*The Scalar Part and the Lorenz Condition*. The argument uses only three facts: the wave operator is central, the field strength is pure, and the mass is nonzero. It does not use the plane-wave ansatz, and it does not use the component expansion.

**The massless boundary.** At $\mu=0$ the same computation gives $0=0$; the constraint is not implied, and the scalar part is free. That is the algebraic statement of the Maxwell boundary: the longitudinal mode becomes a gauge orbit, and the count drops from three to two. *The Massless Boundary of a Proca Mode* works the boundary with the same numbers as *A Massive Vector Plane Wave*.

## Reduction to Klein–Gordon and the Three States

### The Reduction

With the Lorenz condition $S=0$, the field strength is the full conjugate gradient,

$$
\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi,
$$

and the corpus equation becomes

$$
\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi
=\mu^2\tilde A_\Phi,
\qquad\text{that is,}\qquad
\Box_\Phi\tilde A_\Phi=\mu^2\tilde A_\Phi.
$$

This is four copies of the Klein–Gordon equation, one for each real coefficient of $\tilde A_\Phi$. The equivalence is exact and runs both ways:

$$
\Bigl(\tilde\nabla_\Phi\tilde F=\mu^2\tilde A_\Phi,\ \tilde F=\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)\Bigr)
\quad\Longleftrightarrow\quad
\Bigl(\Box_\Phi\tilde A_\Phi=\mu^2\tilde A_\Phi,\ S=0\Bigr).
$$

The forward implication is the constraint argument of §*The Constraint Is Implied* followed by the substitution of $S=0$. The backward implication is the observation that if $\tilde A_\Phi$ satisfies Klein–Gordon and $S=0$, then $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$ and the equation follows. The reduction is the same one the tensor equation makes, and it is the reason the corpus can state the free Proca equation as a single Klein–Gordon equation with a constraint.

**The four real equations.** In components, with $\tilde A_\Phi=iA_te_t+\vec A$, the reduction is

$$
(\Box_\Phi-\mu^2)A_t=0,\qquad
(\Box_\Phi-\mu^2)\vec A=0,
$$

four real Klein–Gordon equations, together with the one real constraint $\sum_{\jmath}\partial_{\jmath}A_{\jmath}=0$. The count is $4-1=3$.

### The Plane-Wave Symbol

On a plane wave the corpus operator is a $4\times4$ complex matrix acting on the coefficient column $(A_t,A_x,A_y,A_z)$. Its determinant and eigenvalues are the exact analogue of the tensor symbol's, and they are worth writing because they show the rank drop in one line.

Let

$$
k_L^2=\omega^2-\vec k^{\,2}
$$

be the Lorentzian square of the wave four-vector. A direct computation gives

$$
\det\mathcal P=-\mu^2\bigl(k_L^2-\mu^2\bigr)^3,
\qquad
\operatorname{spec}\mathcal P=\bigl\{\,k_L^2-\mu^2,\ k_L^2-\mu^2,\ k_L^2-\mu^2,\ -\mu^2\,\bigr\}.
$$

The threefold eigenvalue is the one that vanishes on the mass shell; the single eigenvalue is the mass. On shell, $k_L^2=\mu^2$, and the spectrum is

$$
\{0,0,0,-\mu^2\}.
$$

The determinant vanishes, the rank is one, and the kernel is three-dimensional. Off shell the determinant is nonzero, the rank is four, and the kernel is empty. The numbers for two representative points are in §*Checks*.

**The tensor symbol.** The tensor operator has the same determinant and the same eigenvalue set $\{k_L^2-\mu^2,k_L^2-\mu^2,k_L^2-\mu^2,-\mu^2\}$. The rank and the kernel dimension are the same at every point. The identity $\mathcal P_{\mathrm{corp}}=\operatorname{diag}(i,1,1,1)\mathcal P_{\mathrm{tens}}$ relates the two matrices, and their characteristic polynomials coincide.

### The Three Amplitudes

On shell, choose the orthonormal pair $\vec\epsilon_\pm$ transverse to $\vec k$ and the unit vector $\hat k$ along $\vec k$. The kernel is spanned by

$$
\tilde A_+=\vec\epsilon_+,\qquad
\tilde A_-=\vec\epsilon_-,\qquad
\tilde A_L=i\frac{|\vec k|}{\omega}e_t+\hat k,
$$

where the longitudinal element has the imaginary time coefficient required by the Lorenz condition. The three are real-linear independent, and every on-shell material solution is a real linear combination of them. The corresponding field strengths are

$$
\tilde F_\pm=-\omega\vec\epsilon_\pm-i|\vec k|\,\hat k\times\vec\epsilon_\pm,
\qquad
\tilde F_L=-\frac{\mu^2}{\omega}\hat k.
$$

The first two are the transverse modes; the third is the longitudinal one. The longitudinal field strength is pure electric and proportional to $\mu^2/\omega$; at $\mu=0$ it vanishes, and the element $\tilde A_L$ becomes a pure gauge orbit. The three amplitudes are the three states of the massive vector, and they are the same three states the tensor calculation finds in §*The Plane Wave and the Three States*.

**The invariants.** The two invariants of the field strength are

$$
I_1=\vec E^{\,2}-\vec B^{\,2},\qquad I_2=\vec E\cdot\vec B.
$$

For the transverse modes $I_1=\mu^2A_\pm^2\sin^2\theta$ and $I_2=0$; for the longitudinal mode $I_1=(\mu^4/\omega^2)A_L^2\sin^2\theta$ and $I_2=0$. These are the tensor invariants of §*The Plane Wave and the Three States*, computed from the algebra's field strength. the worked cases *The Three States of a Massive Vector at Rest* and *A Massive Vector Plane Wave* print the numbers.

### The Massless Boundary

At $\mu=0$ the spectrum is

$$
\{k_L^2,k_L^2,k_L^2,0\}.
$$

Off the null shell $k_L^2\ne0$, the rank is three and the kernel is one-dimensional; on the null shell $k_L^2=0$, the rank is one and the kernel is three-dimensional. The kernel at the null shell contains the gauge direction: the shift

$$
\tilde A_\Phi\longmapsto\tilde A_\Phi+\lambda\,\tilde\nabla_\Phi\Gamma
$$

leaves $\tilde F$ unchanged when $\mu=0$, and the longitudinal element $\tilde A_L$ is one such shift. The physical count is therefore two, not three. This is the algebraic form of the Maxwell boundary, and *The Massless Boundary of a Proca Mode* works it with the same wavevector as *A Massive Vector Plane Wave*.

## The Transition, Step by Step

The recipe is numbered. Every step is a computation or a definition; no step uses the equation before it is stated.

1. **Fix the convention.** Use the series metric $(-,+,+,+)$, the phase $\theta=\omega t-\vec k\cdot\vec r$, the wave operator $\Box_\Phi=\Delta-\partial_t^2$, and the angular mass $\mu=2\pi\nu_m$. The tensor equation is $\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath}$.
2. **Write the four-vector.** $A_{\imath}=(A_t,\vec A)$ with four real components. The field strength is $F_{\imath\jmath}=\partial_{\imath}A_{\jmath}-\partial_{\jmath}A_{\imath}$, and its two vector parts are $\vec E=\omega\vec A_0-\vec kA_{t,0}$ and $\vec B=\vec k\times\vec A_0$.
3. **Write the material element.** $\tilde A_\Phi=iA_te_t+A_x\vec e_x+A_y\vec e_y+A_z\vec e_z$. Check $\tilde A_\Phi^{*}=-\tilde A_\Phi$; the four real components are the four coefficients.
4. **Write the gradient.** $\tilde\nabla_\Phi=e_t\partial_{R_t}+\vec e_x\partial_{R_x}+\vec e_y\partial_{R_y}+\vec e_z\partial_{R_z}$, with $R_t=ir_t'$ and $R_{\imath}=r_{\imath}$. Its natural conjugate negates the three vector units.
5. **Compute the field strength.** $\tilde F=\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$. The pure part is the six-component field strength; the scalar part is the divergence.
6. **Read the amplitude.** On a plane wave, $K^{\natural}=-\omega e_t-i\vec k$ and
$$
\tilde F_0=-\bigl(\vec E+i\vec B\bigr),\qquad
\vec E=\omega\vec A_0-\vec kA_t,\qquad
\vec B=\vec k\times\vec A_0.
$$
7. **Read the six components.** $\operatorname{Re}\tilde F_i=-E_i$ and $\operatorname{Im}\tilde F_i=-B_i$, with the pairing of the table in §*The Six Field-Strength Components*. The signs are the series convention's.
8. **Read the scalar.** $S=\operatorname{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)=i(\vec k\cdot\vec A_0-\omega A_t)=i\sum_{\jmath}\partial_{\jmath}A_{\jmath}$. The Lorenz condition is $S=0$.
9. **Write the corpus equation.** $\tilde\nabla_\Phi\tilde F=\mu^2\tilde A_\Phi$, with $\mu^2=4\pi^2\nu_m^2$.
10. **Write it on the mode.** $K\tilde F_0=\mu^2\tilde A_0$. Expand into the time equation $(\vec k^{\,2}+\mu^2)A_t=\omega\vec k\cdot\vec A_0$ and the vector equation $(\omega^2-\vec k^{\,2}-\mu^2)\vec A_0-\omega A_t\vec k+\vec k(\vec k\cdot\vec A_0)=0$.
11. **Compare with the tensor equations.** The same two equations follow from $\sum_{\imath}\partial_{\imath}F_{\imath\jmath}=\mu^{2}A_{\jmath}$; the residual identity is $\mathcal P_{\mathrm{corp}}=\operatorname{diag}(i,1,1,1)\mathcal P_{\mathrm{tens}}$.
12. **Derive the constraint.** Apply $(\tilde\nabla_\Phi)^{\natural}$ to the corpus equation, take the scalar part, and use that $\Box_\Phi$ is central and $\tilde F$ is pure. The result is $\mu^2S=0$, hence $S=0$ for $\mu\ne0$.
13. **Reduce to Klein–Gordon.** With $S=0$, $\tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi$ and the equation is $\Box_\Phi\tilde A_\Phi=\mu^2\tilde A_\Phi$. Each of the four real coefficients satisfies Klein–Gordon.
14. **Count.** Four real components minus one Lorenz constraint equals three. On shell the symbol has rank one and kernel three; the three amplitudes are the two transverse modes and the longitudinal mode. At $\mu=0$ the longitudinal mode is a gauge orbit and the count is two.

That is the whole transition. Steps 1–4 are the dictionary, steps 5–8 are the field strength and the constraint, steps 9–11 are the equation, and steps 12–14 are the reduction and the count.

## The Solution Count

The count is the part of the transition that is easiest to state loosely, so it is stated here in one table with the space named in every row. The column is headed *carrier* for the tensor rows, where the space the components live in is the carrier, and *closure* for the corpus rows, where the carrier is the triple $\mathfrak k$ and the space the amplitude lives in is its closure. The count is the number of **real** amplitudes per wavevector for a real field; the complex symbol's kernel dimension is three on shell, which is the same three directions with complex amplitudes.

| reading | space | real amplitudes per wavevector | status |
|---|---|---|---|
| tensor four-vector, no constraint, off shell | $\mathbb R^4$ | $4$ | amplitudes, not yet solutions |
| tensor Proca, on shell, with Lorenz | $\mathbb R^4$ with $\sum_{\jmath}\partial_{\jmath}A_{\jmath}=0$ | $3$ | physical |
| corpus material sector, on shell | $\mathbb B_\Phi$, real dimension $4$ | $3$ | physical |
| corpus informational sector, on shell | $\mathbb B_\Psi$, real dimension $4$ | $3$ | second copy, excluded |
| corpus whole algebra, on shell | $\mathbb B$, real dimension $8$ | $6$ | two copies |
| tensor Maxwell, on shell, modulo gauge | $\mathbb R^4$ modulo $\partial_{\imath}\Gamma$ | $2$ | physical |
| corpus material sector, $\mu=0$, modulo gauge | $\mathbb B_\Phi$ modulo $\tilde\nabla_\Phi\Gamma$ | $2$ | physical |

**Why the material row and the tensor row agree.** The material sector is a real form of the same four complex coefficients; its real dimension is four, the Lorenz condition is one real equation, and the on-shell kernel is three real dimensional. There is no factor of two because the complex symbol's kernel, restricted to the real form, has real dimension three; the complex dimension three counts the same three directions with complex amplitudes. The tensor row is the same count in the component display.

**Why the whole-algebra row is six.** The operator commutes with $*$ and preserves both sectors. The informational sector is a second copy of the same four-real-dimensional problem, so the kernel doubles from three to six. The second copy is not a second physical vector field: the norm on $\mathbb B_\Psi$ has the opposite sign to the norm on $\mathbb B_\Phi$, so the sign of its kinetic term is the one the corpus's carrier statement excludes. The physical theory restricts to $\mathbb B_\Phi$, and the restriction is the only extra input in the transition.

**The Dirac comparison.** In the Dirac transition the doubling was on the same carrier: the free pair on the whole algebra had twice the gamma equation's solutions, and the physical carrier's closure was a minimal left ideal. Here the doubling is not on the same carrier; it is an extra sector, and the material sector itself has exactly the four-vector's count. That is why the Proca transition is shorter and why its carrier sentence is one sentence rather than a section on ideals. The price is that the equation alone does not select the material sector; the carrier sentence does.

**Off shell and on shell.** Off shell the symbol is invertible: determinant $-\mu^2(k_L^2-\mu^2)^3\ne0$, rank four, kernel zero. There is no propagating solution off shell, in either formalism. On shell the rank drops to one and the kernel is three. At $\mu=0$ the determinant vanishes everywhere; off the null shell the rank is three and the kernel is one, and on the null shell the rank is one and the kernel is three, with one of the three a gauge orbit. The ranks are in §*Checks*.

## What the Transition Does and Does Not Prove

**What it proves.** The four real components of the Proca four-vector are the four real coefficients of the material element, and the six real components of the field strength are the real and imaginary parts of the three complex coefficients of the pure vector $\tilde F$. The corpus equation and the tensor equation have the same four residuals, component by component, up to the time-slot factor $i$. The Lorenz condition is the scalar part of the conjugate gradient, and the mass term forces it. The reduction to Klein–Gordon is exact, and the on-shell count is three on the material sector, matching $4-1$. Each statement is checked numerically in §*Checks*.

**What it does not prove.** It does not derive the mass. The mass is a parameter $\mu=2\pi\nu_m$, and the equation is linear in it; no value is selected. It does not derive the spin. The three states are the three vector units, and the identity $2s+1=3$ is the dimension of the triple, not a consequence of the equation. It does not quantize the field, does not couple it to a current, and does not identify it with a composite or a condensate. It does not prove that the material sector is the only possible closure; it states that it is the carrier the corpus uses, and it shows what the alternative costs (the informational copy).

**What it changes in the display.** The tensor display is a four-vector and an antisymmetric array; the corpus display is one element of a four-real-dimensional sector and one pure vector. The transition is not a term-by-term substitution on the array. It is a dictionary of the potential, a projection of the conjugate gradient, and a second-order equation. The mass term is the same central scalar in both displays, and the constraint is the same divergence. The two displays are two ways of reading one set of four real equations, and the residual identity is the precise statement of that.

**The one sign that is easy to get wrong.** The series convention's electric field is $E_i=\omega A_{\imath,0}-k_iA_{t,0}$, and the field strength is $\tilde F_i=-E_i-iB_i$. The sign of the electric part is the one that makes the rest-frame solution work; the sign of the magnetic part is the one that makes the Hodge dual $-i$. An article that flips either sign still gets the dispersion relation and the count right, because both are quadratic, but it gets the field-strength dictionary wrong. The checks in §*Checks* are there to catch exactly that.

## Checks

All numbers were recomputed in the coefficient basis over $\mathbb C$, with the biquaternion product as the quaternion product of four complex coefficients and the natural conjugation as the negation of the three vector coefficients. The tensor residuals were computed from the series-convention component equations of §*The Equation, Component by Component*. The random modes use $\omega\in(0.2,3.5)$, $\vec k$ with components of order one, $\mu\in(0,2.5)$, and real $(A_t,\vec A)$.

| check | sample | residual |
|---|---|---|
| $\tilde F=-(\vec E+i\vec B)$ | $500$ random modes | $0$ |
| $S=i(\vec k\cdot\vec A-\omega A_t)$ | $500$ random modes | $0$ |
| $\mathcal P_{\mathrm{corp}}=\operatorname{diag}(i,1,1,1)\mathcal P_{\mathrm{tens}}$ | $500$ random modes | $<10^{-14}$ |
| $\mathcal P(X^{*})=\mathcal P(X)^{*}$ | $200$ random elements | $<2\times10^{-14}$ |
| Proca residual, transverse mode | $A_+=1$, $\mu=1.2$, $|\vec k|=1.6$, $\omega=2$ | $4.4\times10^{-16}$ |
| Proca residual, longitudinal mode | $A_L=1$, same point | $5.0\times10^{-16}$ |
| Klein–Gordon reduction | both modes, same point | $5.7\times10^{-16}$ |
| gauge shift, $\mu=0$ | $\lambda=0.37$ | $0$ in $\tilde F$ and $S$ |
| gauge shift, $\mu=1.2$ | $\lambda=0.37$ | $0$ in $\tilde F$, $0.5328$ in $S$ |

**The symbol table.** The $4\times4$ symbol of the corpus operator at four representative points:

| point | $k_L^2$ | eigenvalues | determinant | rank | kernel |
|---|---|---|---|---|---|
| $\vec k=(0.3,0.2,0.1)$, $\omega=1$, $\mu=0.7$ | $0.86$ | $\{-0.49,\,0.37,\,0.37,\,0.37\}$ | $-0.02481997$ | $4$ | $0$ |
| same, on shell $\omega=\sqrt{0.63}$ | $0.49$ | $\{-0.49,\,0,\,0,\,0\}$ | $0$ | $1$ | $3$ |
| $\vec k=(0,0,1.6)$, $\omega=1$, $\mu=1.2$ | $-1.56$ | $\{-3,\,-3,\,-3,\,-1.44\}$ | $38.88$ | $4$ | $0$ |
| same, on shell $\omega=2$ | $1.44$ | $\{-1.44,\,0,\,0,\,0\}$ | $0$ | $1$ | $3$ |
| $\vec k=(0,0,1.6)$, $\omega=2$, $\mu=0$ | $1.44$ | $\{0,\,1.44,\,1.44,\,1.44\}$ | $0$ | $3$ | $1$ |
| $\vec k=(0,0,1.6)$, $\omega=1.6$, $\mu=0$ | $0$ | $\{0,\,0,\,0,\,0\}$ | $0$ | $1$ | $3$ |

The determinant column is the formula $-\mu^2(k_L^2-\mu^2)^3$; the eigenvalue column is $\{k_L^2-\mu^2,k_L^2-\mu^2,k_L^2-\mu^2,-\mu^2\}$. The rank and kernel columns are the numerical rank over $\mathbb C$ at tolerance $10^{-9}$. The on-shell rows are the three-state rows; the massless rows are the Maxwell boundary.

**The tensor comparison.** At the same points the tensor symbol has the same determinant, the same rank, and the same eigenvalue set $\{k_L^2-\mu^2,k_L^2-\mu^2,k_L^2-\mu^2,-\mu^2\}$. The residual identity relates the two matrices, and their characteristic polynomials coincide; the comparison was run at every point in the table and at two hundred random points.

## Summary

The Proca transition is one dictionary and one projection. The dictionary sends the four real components of $A_{\imath}$ to the four real coefficients of the anti-Hermitian element $\tilde A_\Phi=iA_te_t+\vec A$, and it sends the six real components of $F_{\imath\jmath}$ to the real and imaginary parts of the pure vector $\tilde F=-(\vec E+i\vec B)$. The projection is $\operatorname{Vect}$, which removes the scalar part of the conjugate gradient; the removed scalar is $i\partial_\mu A_{\imath}$, so the Lorenz condition is the vanishing of a scalar in the algebra. The equation $\tilde\nabla_\Phi\tilde F=\mu^2\tilde A_\Phi$ has the same four residuals as the tensor Proca equation, up to the time-slot factor, and the reduction to Klein–Gordon is exact. The on-shell count is three on the material sector, matching the four-vector's $4-1$; the informational sector is a second copy and is excluded by the carrier statement. The transition is exact on $\mathbb B_\Phi$ and conditional only on the sentence that the physical potential is the anti-Hermitian one.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B$ | the biquaternion algebra, complex dimension $4$, real dimension $8$ |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the units; $e_t$ the identity, $\vec e_{\imath}^{2}=-e_t$ |
| $i$ | the central imaginary, $i^2=-1$ |
| $\natural$ | natural conjugation: $e_t\mapsto e_t$, $\vec e_{\imath}\mapsto-\vec e_{\imath}$ |
| ${}^{*}$ | Hermitian conjugation, $*=\natural\circ\text{bar}$ |
| $\mathbb B_\Phi$ | material sector, $\{X:X^{*}=-X\}$, real dimension $4$ |
| $\mathbb B_\Psi$ | informational sector, $\{X:X^{*}=+X\}$, real dimension $4$ |
| $\tilde A_\Phi$ | the potential, $iA_te_t+\vec A$ |
| $\tilde F$ | the field strength, $\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ |
| $\tilde\nabla_\Phi$ | the gradient $e_t\partial_{R_t}+\vec e_{\imath}\partial_{R_{\imath}}$ |
| $\Box_\Phi$ | $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta-\partial_t^2$ |
| $\mu$ | angular mass, $2\pi\nu_m$ |
| $\nu_m$ | mass wave number |
| $\vec k$ | angular wave vector, $2\pi\vec\nu_\Phi$ |
| $\omega$ | angular frequency, $2\pi\nu_t'$ |
| $k_L^2$ | $\omega^2-\vec k^{\,2}$ |
| $\vec E,\vec B$ | electric and magnetic amplitudes, the two vector parts of $F_{\imath\jmath}$ |
| $I_1,I_2$ | $\vec E^{\,2}-\vec B^{\,2}$ and $\vec E\cdot\vec B$ |
| $\mathcal P$ | the Proca operator $\tilde\nabla_\Phi\operatorname{Vect}((\tilde\nabla_\Phi)^{\natural}\cdot)-\mu^2$ |

## Further Reading

- [The Free Proca Equation in Biquaternionic Form](the-free-proca-equation-in-biquaternionic-form.html), for the equation, the two masses and the constraint.
- [The Path Integral and the Proca Equation in Biquaternionic Form](the-path-integral-and-the-proca-equation-in-biquaternionic-form.html), for the second-order structure and the propagator.
- [The Lagrangian and the Proca Equation in Polar Variables](the-lagrangian-and-the-proca-equation-in-polar-variables.html), for the polar form of the same equation.
- [Degenerate Solutions of the Biquaternionic Proca Equation](degenerate-solutions-of-the-biquaternionic-proca-equation.html), for the degenerate locus and the massless boundary.
- [Introduction to the Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html), for the material sector, the norm and the three states.
- [Spin 1: The Vector Carrier, Its Action and Its Three States](spin-1-the-vector-carrier-its-action-and-its-three-states.html), for the carrier and the action.
- [The Third Polarization and the Self-Dual Split of the Massive Field Strength](the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.html), for the longitudinal state and the $\pm i$ split.
- [The Fourier Transform and the Proca Equation in Biquaternionic Form](the-fourier-transform-and-the-proca-equation-in-biquaternionic-form.html), for the Fourier symbol and its eigenvalues.
- [Worked Case: The Three States of a Massive Vector at Rest](worked-case-the-three-states-of-a-massive-vector-at-rest.html), for the rest-frame triplet.
- [Worked Case: A Massive Vector Plane Wave](worked-case-a-massive-vector-plane-wave-three-polarizations-from-two-equations.html), for the three polarisations with exact numbers.
- [Worked Case: The Massless Boundary of a Proca Mode](worked-case-the-massless-boundary-of-a-proca-mode.html), for the disappearance of the longitudinal state.
- [The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation](the-dirac-transition-from-the-gamma-matrices-to-the-free-biquaternionic-equation.html), for the fermionic counterpart of this passage.

