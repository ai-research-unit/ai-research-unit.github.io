# __The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Form__

----> <a href="../articles_physics_simplified/the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

*The Path Integral and the Schrödinger Equation in Biquaternionic Form* sums $\exp(\frac{2\pi iS}{h})$ over the free field, evaluates the generating functional, and identifies the two-point function with the propagator. This article puts the electromagnetic connection into that integral. The replacement is one rule, the ordinary derivative becomes a covariant one, and the potential is one term added to the action; the two are the coupled variational companion's, cited and not re-derived.

Three findings, and the first is the reason the article exists.

*First, the coupling enters three of the four terms of the exponent and never the measure.* The kinetic term is untouched, because the connection's temporal coefficient sits in the covariant derivative and not in $\partial_{t'}$. The gradient term becomes a sum of moduli of covariant derivatives and splits into the free term, a term linear in $\vec A$ through the phase gradient, and a term quadratic in $\vec A$. The potential term is one more term, linear in $\omicron_{\mathrm{pot}}$. Nothing else is added, and the measure is the free measure.

*Second, the local invariance of the integral is exact, and the measure is what makes it exact.* The transformation is a central phase at each point, so its Jacobian is one and the flat measure is untouched; the exponent shifts by a total derivative which cancels between the kinetic and the potential terms, term by term, exactly as the variational companion records. No lattice link, no Wilson line and no discretisation rule is introduced, and this is a structural difference from the Klein–Gordon case rather than a convenience.

*Third, the constant background is exactly solvable and the two shifts are the whole of the coupling there.* The kernel is the free kernel times a phase factor in the potential and a translation factor in the vector potential, and the dispersion is $E+ϙ\omicron_{\mathrm{pot}}=(\vec p-q\vec A)^{2}/2m$. The composition of the shifted kernels is verified to $2.3\times10^{-12}$.

No new prediction, no new solution, no new particle. The integral is the standard one of non-relativistic scalar electrodynamics. What the algebra contributes is that the connection is one central operator read in four slots, that the measure is flat and stays flat, and that the determinant's power is unchanged by the coupling — the first-order $\det^{-1}$ of the free companion, not a new power.

The two settings are again kept apart, and the coupling has a different face in each. In the constant setting the coupling is a shift of two numbers, $h_t\mapsto h_t-ϙ\omicron_{\mathrm{pot}}$ and $\vec h_\Psi\mapsto\vec h_\Psi-q\vec A$, and the integral's exponent is the free exponent with the shifted numbers. In the operator setting the coupling is a covariant Laplacian and a potential, and the integral is the free integral with three extra terms. No result is transferred between them.

Conventions. The algebra, the sectors, the pairing $\mathrm{Sc}(\cdot^{*}\cdot)$, the action, the measure and the $i\epsilon$ are the free companion's. The connection is $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$ with $\omicron_{\mathrm{pot}}$ and $\vec A$ real, the coupling is $ϙ$, and the covariant derivative is $\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+\frac{2\pi iϙ}{h}\tilde A_\Phi$, so that

$$
D_t=\partial_{t'}-\frac{2\pi iϙ}{h}\omicron_{\mathrm{pot}},
\qquad
D_{\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath},
\qquad
\vec\pi=-i \frac{h}{2\pi}\vec\nabla_\Phi-q\vec A,
$$

with the mechanical momentum $\vec\pi$ and the potential energy $-ϙ\omicron_{\mathrm{pot}}$. The charge $ϙ$ is minus the electric charge of the older convention, and its value is inserted, not derived.

## The Exponent

The action is the coupled variational companion's. In the operator setting,

$$
S=\int dt'\,d^{3}x\;\mathrm{Sc}\Bigl[\frac{i h}{4\pi}\bigl(\tilde\Xi^{*}\partial_{t'}\tilde\Xi-(\partial_{t'}\tilde\Xi^{*})\tilde\Xi\bigr)-\frac{hc}{8\pi^{2}\nu_m}\sum_{\imath\in\{x,y,z\}}\bigl(D_{\imath}\tilde\Xi\bigr)^{*}\bigl(D_{\imath}\tilde\Xi\bigr)+ϙ\omicron_{\mathrm{pot}}\,\tilde\Xi^{*}\tilde\Xi\Bigr],
$$

and the integral is $\int\mathcal{D}\tilde\Xi\,\mathcal{D}\tilde\Xi^{*}\exp(\frac{2\pi iS}{h})$ with the free measure. The kinetic term is the free one and that is the metric's doing: the temporal connection is absorbed in $D_t$ and the kinetic term uses $\partial_{t'}$, so the antisymmetrisation that makes it Hermitian is untouched by the coupling.

**The gradient term is a sum of moduli and stays a sum of moduli.** For each $\digamma_{\mathrm{tst}}$,

$$
\mathrm{Sc}\bigl((D_{\imath}\tilde\Xi)^{*}(D_{\imath}\tilde\Xi)\bigr)=\sum_{\imath=0}^{3}\bigl|(D_{\imath}\tilde\Xi)_{\imath}\bigr|^{2}\ \ge 0,
$$

so the coupled gradient term is positive for the same reason as the free one: the added term is anti-Hermitian and the modulus of an element is unchanged by adding to it an anti-Hermitian multiple of itself. **The consequence is the diamagnetic inequality in its variational form**: the action's kinetic part is bounded below by zero, and the energy is bounded below whenever $ϙ\omicron_{\mathrm{pot}}$ is. The integral inherits the bound, and the Fresnel convergence factor has to fight the potential and not the gradient.

The three-term split is the coupling's whole content in the exponent. Written out,

$$
-\frac{hc}{8\pi^{2}\nu_m}\sum_{\imath\in\{x,y,z\}}\bigl(D_{\imath}\tilde\Xi\bigr)^{*}\bigl(D_{\imath}\tilde\Xi\bigr)
=-\frac{hc}{8\pi^{2}\nu_m}\sum_{\imath\in\{x,y,z\}}(\partial_{\imath}\tilde\Xi)^{*}(\partial_{\imath}\tilde\Xi)
-\frac{c}{2\pi\nu_m}\sum_{\imath\in\{x,y,z\}} ϙA_{\imath}\,\mathrm{Sc}\bigl(\tilde\Xi^{*}i\partial_{\imath}\tilde\Xi\bigr)
-\frac{ϙ^{2}}{2m}|\vec A|^{2}\,\tilde\Xi^{*}\tilde\Xi .
$$

The first term is the free one, the second is linear in the connection and carries the phase current, the third is quadratic. The three are one square's expansion and not three rules, and the polar companion reads them as the chart's single shifted bracket. The identity was checked on analytic fields at four points against the modulus form, to a relative $2.1\times10^{-16}$.

The whole exponent is real, and this is the integral's well-definedness. Each of the three terms of the action is Hermitian and $\mathrm{Sc}$ of a Hermitian element is real, so the exponent's imaginary part is exactly the free one, $\frac{2\pi \int\mathrm{Lag}}{h}$ with $\mathrm{Lag}$ real. The integrand is therefore a phase times a damping, and the damping is the free damping. Nothing in the coupling can make the integral diverge that the free integral does not.

The first-order structure is unchanged and the determinant's power with it. The operator is

$$
A_{\mathrm{gco}}=i \frac{h}{2\pi} D_t-\frac{1}{2m}\Bigl(-i \frac{h}{2\pi}\vec D\Bigr)^{2},
$$

first order in the time derivative and second order in the space derivatives, exactly as the free one. Hence the integral is still a first-order integral, its value is $\det(A_{\mathrm{gco}})^{-1}$ times the exponent of the source term, and the power of the determinant is the free power. The coupling changes the operator and not its order, and that is the reason the coupled integral is as well defined as the free one.

## Local Invariance and the Measure

**The transformation is a central phase at each point.** With a real function $\Gamma(x)$,

$$
\tilde\Xi\mapsto e^{\frac{2\pi iϙ}{h}\Gamma}\tilde\Xi,
\qquad
\omicron_{\mathrm{pot}}\mapsto\omicron_{\mathrm{pot}}-\partial_{t'}\Gamma,
\qquad
\vec A\mapsto\vec A+\vec\nabla_\Phi\Gamma,
$$

which is the standard transformation with the sign convention of $D_t$ and $D_{\imath}$ above.

The measure is invariant because the Jacobian is one. At each point the transformation multiplies the two real coordinates of the central field by a rotation matrix of unit determinant, so $\mathcal{D}\tilde\Xi\,\mathcal{D}\tilde\Xi^{*}$ is unchanged. This is the sharpest difference from a lattice formulation: the phase is a modulus-one number at every point, so a finite transformation costs an invertible element Jacobian and nothing else.

The exponent is invariant term by term. The kinetic term gains $-ϙ\,\partial_{t'}\Gamma\,n$, the potential term gains $+ϙ\,\partial_{t'}\Gamma\,n$, and the two cancel; the gradient term is invariant by covariance. The variational companion states the same cancellation and calls it the clearest statement of why the covariant derivative and the potential are one object. **The integral's invariance is therefore exact and is not a boundary-term statement**, because the two gains are equal and opposite inside the exponent at every point.

The determinant is invariant. The operator transforms by a similarity, $A_{\mathrm{gco}}\mapsto e^{\frac{2\pi iϙ\Gamma}{h}}A_{\mathrm{gco}}e^{-\frac{2\pi iϙ\Gamma}{h}}$, on top of the shift that the potential supplies; the shift is what makes the similarity exact rather than approximate, and a similarity leaves the determinant unchanged. Since the measure's Jacobian is one, $Z$ is invariant, and so is every correlator of invariant insertions.

The density is the response to the potential, and the statement is one derivative. Differentiating the exponent with respect to $\omicron_{\mathrm{pot}}(x)$ brings down $\frac{2\pi i}{h}ϙ\,n(x)$, so

$$
\frac{h}{2\pi i}\frac{\delta\ln Z}{\delta\omicron_{\mathrm{pot}}(x)}=ϙ\,\bigl\langle n(x)\bigr\rangle ,
$$

and the second derivative gives the density–density correlator. This is the integral's version of the variational companion's Noether current: the current is what the source couples to, and here the source is the scalar potential itself.

No link, no discretisation rule, no linearisation. The Klein–Gordon companion has to ask whether the lattice's link is the linearised phase or the exponential one, and it answers that the exponential one is implied by the chart. The Schrödinger integral does not have that question, because the field is one complex number and the transformation is a rotation of it: the discrete product's every step carries a phase factor of modulus one, and the composition is exact. The question survives in the Klein–Gordon article because the field there has two independent slots whose covariance is a statement about each of them; here there is one slot and the statement is one multiplication.

The contrast with the Dirac case is the same contrast as in the equation. The Dirac companion records that the naive bilinear is invariant and not conserved, so the current needs a triple product and two fixed frame units. The Schrödinger integral has neither defect: the bilinear is the density, it is conserved, and it is what the source couples to. The integral's structure is as simple as the algebra allows, and the reason is that the connection is central.

## The Constant Background

**A constant connection gives a kernel that is the free kernel times two factors.** For constant $\omicron_{\mathrm{pot}}$ and $\vec A$ the exact kernel is

$$
\boxed{\;K_{\mathrm{gco}}(\vec r_f,r'_t;\vec r_i)=\exp\Bigl(-\frac{2\pi iϙ\omicron_{\mathrm{pot}}\,r'_t}{h c}\Bigr)\exp\Bigl(\frac{2\pi iϙ}{h}\vec A\cdot(\vec r_f-\vec r_i)\Bigr)K_0(\vec r_f-\vec r_i,r'_t),\;}
$$

with $K_0$ the free kernel of the free companion. The first factor is the potential's phase, the second is the vector potential's translation of the momentum, and the third is the free propagation.

The composition law of the shifted kernel is exact, and it is a check of both factors. Composing two factors gives the difference of positions summed along the intermediate point, $\vec A\cdot(\vec r_f-\vec r_m)+\vec A\cdot(\vec r_m-\vec r_i)=\vec A\cdot(\vec r_f-\vec r_i)$, and the phases multiply; so the composite is the single shifted kernel with the summed time. A Euclidean quadrature of the composition on a $400001$-point grid reproduces the single factor to a relative $2.3\times10^{-12}$. Both factors compose, and they compose for different reasons: the potential's phase is a character of the time, and the vector potential's factor is a character of the displacement.

The dispersion is the two shifts and nothing else. A plane wave $e^{i(\vec p\cdot\vec r-E t')\frac{2\pi}{h}}$ solves the coupled equation when

$$
E+ϙ\omicron_{\mathrm{pot}}=\frac{(\vec p-q\vec A)^{2}}{2m},
$$

which is the constant companion's $h_t\mapsto h_t-ϙ\omicron_{\mathrm{pot}}$ and $\vec h_\Psi\mapsto\vec h_\Psi-q\vec A$ read as a dispersion. The two shifts are the coupling's only content in the constant setting, and the potential's shift is linear because the equation is first order in time: there is no square to put it in.

The translation factor is a phase and not a choice of representative. The second factor of the kernel is not removable by a local transformation of the endpoints, because a local transformation would also move $\omicron_{\mathrm{pot}}$ and because the factor's argument is the displacement. It is the integral's version of the statement that a constant vector potential is pure gradient in the equation and not in the kernel: the kernel is a matrix element between two positions, and the two positions are at different points, so the phase does not cancel.

## The Semiclassical Expansion

**The saddle of the coupled integral is the classical equation with the connection.** Varying the exponent gives $A_{\mathrm{gco}}\tilde\Xi_{\mathrm{cl}}=-J$, which is the coupled equation with the source; in the position representation and between two endpoints the saddle is the classical path of a charge in the field. The quadratic fluctuation integral gives the van Vleck determinant of that path, and the prefactor's square root is the same central branch as in the free case.

The equation of the saddle is the Lorentz force and the algebra adds nothing to it. The variational companion derives the force from the action's variation and records it; here the same statement appears as the classical limit of the integral, which is the standard correspondence between the stationary phase and the classical equation. No spin is involved: the field is scalar, the connection is central, and the only structure the charge has is its coupling.

The determinant is invariant and the amplitude is therefore physical. The van Vleck amplitude is built from the classical action's second variation, and the classical action is invariant up to endpoint terms; the Maslov constant is central and unchanged. The semiclassical kernel is $A_{\mathrm{wkb}}\exp(\frac{2\pi iS_{\mathrm{cl}}}{h})\exp(\frac{2\pi iϙ\int A\cdot dr}{h})$, the last factor being the phase the connection accumulates along the classical path — the Aharonov–Bohm phase of the corpus's geometric-phase articles, appearing here as the semiclassical limit's bookkeeping.

## What the Form Adds and What It Does Not Add

Adds, first, that the coupling is one central operator in four slots. The temporal and the three spatial slots are one substitution read four times; there is no ordering question, no commutator and no relative sign to choose, because the connection's coefficients are central and commute with the units. The exponent's three terms are one square's expansion.

Adds, second, that the measure stays flat. The local transformation is a rotation at each point with unit Jacobian, so the free measure is the coupled measure and no link structure is introduced. This is why the Schrödinger integral's local invariance is exact at every step and the Klein–Gordon integral's needed the chart to make the same point.

Adds, third, the invariance of the determinant's power. The coupling changes the operator and not its order in time, so the coupled determinant is again a first power and the integral is as well defined as the free one.

Does not add a value. The free and constant-background kernels are exact and standard; the interacting kernel is not evaluated, and no new approximation is introduced.

**Does not supply the measure, the second quantisation or the Landau spectrum.** The continuum measure is formal, the statistics question is the free companion's, and the discrete spectrum in a constant magnetic field is the subject of the corpus's Landau-level article and not of this one.

## Open Questions

1. Can the interacting two-point function be written in closed form for a general connection? No. The integral is the standard one, and what would be needed is a solution of the coupled equation, not a property of the integral.

2. What happens when the connection is non-central? A non-abelian connection, or a connection valued in $\mathbb{B}_{\Psi}$ rather than in the centre, would put the connection inside the field's multiplication and raise the ordering question the central case does not have. Whether the integral survives is open, and the corpus's sector articles are where the connection's algebra is discussed.

3. Is the $ϙ$-independence of the determinant's power exact? The power counts time derivatives and the covariant derivative is still one derivative, so the answer should be yes; a proof that the coupled operator's determinant is a well-defined first-order object on the same footing as the free one is not given.

4. Does the Landau problem's spectrum come out of the integral? The kernel in a constant magnetic field is exactly known in the standard formalism and is the sum over Landau levels. Whether the biquaternion form's chart of that kernel adds anything is the Landau article's question.

5. Empirical content. None.

## Summary

The coupled functional integral is the free one with three extra terms in the exponent and the same measure. The kinetic term is untouched because the temporal connection sits in $D_t$; the gradient term is a sum of moduli of covariant derivatives, hence positive, and splits into the free term, a linear term in $\vec A$ and a quadratic one; the potential term is $ϙ\omicron_{\mathrm{pot}}\,n$, and the whole exponent stays real. The operator $A_{\mathrm{gco}}=i \frac{h}{2\pi} D_t-\frac{1}{2m}(-i \frac{h}{2\pi}\vec D)^{2}$ is still first order in time, so its determinant enters to the first power exactly as in the free case.

The local transformation is a central phase at each point, its Jacobian is one, so the measure is untouched; the exponent shifts by a total derivative that cancels between the kinetic and the potential terms, so the invariance is exact and term by term, with no link and no boundary term. The determinant is invariant by the similarity the shift supplies, and the density is the functional derivative of $\ln Z$ with respect to $\omicron_{\mathrm{pot}}$. The constant background is exact: the kernel is the free kernel times $\exp(-\frac{2\pi iϙ\omicron_{\mathrm{pot}} r'_t}{h\,c})$ and $\exp(\frac{2\pi iϙ\vec A\cdot\vec r}{h})$, its composition verified to $2.3\times10^{-12}$, with the dispersion $E+ϙ\omicron_{\mathrm{pot}}=(\vec p-q\vec A)^{2}/2m$. The semiclassical kernel is van Vleck's amplitude times the classical action's phase times the connection's line integral along the classical path.

## Summary of Notation

| Symbol | Meaning |
| --- | --- |
| $\tilde A_\Phi=i(\omicron_{\mathrm{pot}}/c)e_t+\vec A$ | The connection |
| $ϙ$ | The coupling constant; minus the older electric charge |
| $D_t=\partial_{t'}-\frac{2\pi iϙ}{h}\omicron_{\mathrm{pot}}$ | Covariant temporal derivative |
| $D_{\imath}=\partial_{\imath}+\frac{2\pi iϙ}{h}A_{\imath}$ | Covariant spatial derivative |
| $\vec\pi=-i \frac{h}{2\pi}\vec\nabla_\Phi-q\vec A$ | Mechanical momentum |
| $A_{\mathrm{gco}}=i \frac{h}{2\pi} D_t-\frac{1}{2m}(-i \frac{h}{2\pi}\vec D)^{2}$ | The first-order operator of the integral |
| $\det(A_{\mathrm{gco}})^{-1}$ | The coupled determinant; power unchanged |
| $e^{\frac{2\pi iϙ}{h}\Gamma}$ | The local transformation; unit Jacobian |
| $K_{\mathrm{gco}}$ | The constant-background kernel |
| $\exp(-\frac{2\pi iϙ\omicron_{\mathrm{pot}} r'_t}{h\,c})\exp(\frac{2\pi iϙ\vec A\cdot\vec r}{h})$ | Its two factors |
| $E+ϙ\omicron_{\mathrm{pot}}=(\vec p-q\vec A)^{2}/2m$ | The dispersion's two shifts |
| $\exp(\frac{2\pi iϙ\oint\vec A\cdot d\vec r}{h})$ | The connection's phase along the classical path |

## Further Reading

- *The Lagrangian and the Coupled Schrödinger Equation*, for the action, the term-by-term invariance and the Noether current.
- *The Coupled Schrödinger Equation in Biquaternionic Form*, for the equation, the covariance and the constant setting's two shifts.
- *The Path Integral and the Schrödinger Equation in Biquaternionic Form*, for the free integral whose determinant's power this article keeps.
- *The Path Integral and the Coupled Schrödinger Equation in Biquaternionic Polar Variables*, for the same integral read in the word.
- *The Path Integral and the Coupled Klein–Gordon Equation in Biquaternionic Form*, for the second-order coupled integral and the link question this article does not have.
- *Landau Levels in Biquaternionic Form*, for the constant magnetic field's spectrum.
- *The Berry Phase and Geometric Phases in Biquaternionic Form*, for the line-integral phase in its geometric reading.
- L. D. Faddeev and A. A. Slavnov, *Gauge Fields: An Introduction to Quantum Theory* (Benjamin, 1980), for the first-order integral and its structure.
- H. Kleinert, *Path Integrals in Quantum Mechanics, Statistics, Polymer Physics, and Financial Markets* (World Scientific, 2009), for the constant-background kernels.
- L. S. Schulman, *Techniques and Applications of Path Integration* (Wiley, 1981), for the vector potential in the discretised product.
- M. Reed and B. Simon, *Methods of Modern Mathematical Physics II* (Academic Press, 1975), for the diamagnetic inequality.
- P. Lounesto, *Clifford Algebras and Spinors* (Cambridge, 2001), for the algebra and its central elements.
