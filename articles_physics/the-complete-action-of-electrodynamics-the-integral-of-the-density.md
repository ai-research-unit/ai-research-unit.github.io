# __The Complete Action of Electrodynamics: The Integral of the Density__

----> <a href="../articles_physics_simplified/the-complete-action-of-electrodynamics-the-integral-of-the-density_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**The question.** The density slot writes $\mathcal L_{\mathrm{em}}$, an energy per volume at a point. What is added
when it is integrated over the four coordinates — and why is the integral, rather than the integrand, the object every
later slot operates on?

**The claim.** The action is the four-volume integral of the density,

$$
\boxed{\;
S=\int\mathrm d^{4}r\;\mathcal L_{\mathrm{em}}
=\int\mathrm d^{4}r_{\Phi}\;\mathcal L_{\mathrm{em}},
\qquad
\theta=2\pi S,
\qquad
[S]=\text{action},
\;}
$$

and the three statements the article defends are these. The integral is linear, so it changes no count: the rows,
the vertices and the parameters are counts of the integrand. The dimension is fixed twice over — by the density, an
energy per volume, and by the measure, four lengths, the conversion being one — and the product is an action. And the
integrand supports none of the operations the rest of the corpus performs: stationarity, the boundary, the phase, the
Legendre transform and the continuation all begin with the integral.

**What it does not do.** It does not vary the action, which is the field-equation slot's; it does not fix a gauge,
which the gauge slot's; and it does not choose the density, which the fields slot's. It writes the functional those
slots act on, and it computes its value on two configurations so that the functional is not an empty symbol.

**Standing.** The conventions are those of *Frame and Metric Conventions*: the metric is $\delta_{\imath\jmath}$ with
four $+1$, the weight is $\varepsilon=(1,-1,-1,-1)$, the temporal coordinate of the material frame is the length
$r'_{t}=t'$, and the charge is $e$ with $e^{2}=\alpha_u=1/861.023$ (unrationalized: Coulomb potential $e/r$, force $e_1e_2/r^{2}$).

## The Expression

The action is one integral, and four things stand in it.

| the piece | what it is | where it is fixed |
|---|---|---|
| $\mathcal L_{\mathrm{em}}$ | one real scalar density, an energy per volume | the fields slot; $\mathcal L_{\mathrm{em}}=-\tfrac14F^{2}+\bar{\tilde{Ξ}}(\mathbf{D}-m)\tilde{Ξ}+\cdots$ |
| $\mathrm d^{4}r_{\Phi}$ | the volume element, four lengths | this article, §*The Two Frames* |
| $1$ | the conversion of a temporal length into a time, which is one | this article, §*The Dimension* |
| $\Omega$ | the region, with boundary $\partial\Omega$ | this article, §*The Boundary* |

The older writing is the same number. With $\mathrm d^{4}x=\mathrm dt'\,\mathrm d^{3}r=(\mathrm dr'_{t})\mathrm d^{3}r =\mathrm d^{4}r_{\Phi}$,
the integral $\int\mathrm d^{4}x\,\mathcal L$ and $\int\mathrm d^{4}r_{\Phi}\mathcal L$
differ only in where the conversion sits. The corpus integrates in $\mathrm d^{4}r_{\Phi}$, because $r'_{t}$ is a
coefficient of the element and the element keeps four lengths — and because a measure of four lengths is what makes the
dimension check below a count of four factors of one kind.

**Linearity.** For any finite set of rows $\mathcal L=\sum_k\mathcal L^{(k)}$,

$$
S=\int_\Omega\mathrm d^{4}r_{\Phi}\sum_k\mathcal L^{(k)}
=\sum_k\int_\Omega\mathrm d^{4}r_{\Phi}\,\mathcal L^{(k)}
=\sum_k S^{(k)} .
$$

No coefficient is changed by the integration, no row added and none removed. A reader who counts on the action counts
the same rows as a reader who counts on the density; the only thing the integral does to a count is leave it alone.
That is why the model articles state their counts once, in the density, and quote them without re-derivation in the
action.

**The integrand is local and the integral is not.** $\mathcal L(r)$ depends on the fields and their first derivatives
at one point. $S$ depends on the configuration over the whole of $\Omega$, and two configurations agreeing at a point
and differing elsewhere have the same density there and different actions. The integral is the first object in the
chain that can see more than one point, and everything that needs more than one point — stationarity, the boundary,
the phase, the Legendre transform — begins with it.

**A density of any order goes in.** The corpus's densities carry first derivatives at every rung. A density carrying
second derivatives enters the same integral and differs only in the variation, where two integrations by parts replace
one; the order of the density is a property of the integrand and never of the integral.

## The Dimension

The measure is one factor per coordinate, each a length, $[\mathrm d^{4}r_{\Phi}]=L^{4}$; the temporal coordinate is
a length already, so no conversion stands between the measure and the density. The density is an energy per volume,

$$
[\mathcal L_{\mathrm{em}}]=\frac{ML^{2}T^{-2}}{L^{3}}=ML^{-1}T^{-2},
$$

and therefore

$$
[S]=ML^{-1}T^{-2}\cdot L^{4}=ML^{3}T^{-2}.
$$

The $L^{-1}$ of the density against the $L^{3}$ leaves $L^{2}$, the $T^{-2}$ stays, and the mass is untouched because
neither factor carries one. The grading is one factor of $L/T$, the speed, away from an action; that factor is one and
is not printed. The older writing printed it: it divided the temporal length by the vacuum speed — a conversion of dimension $TL^{-1}$ that the ratios no longer carry — which carried
$L^{4}$ to $L^{3}T$ and reached $ML^{2}T^{-1}$ directly. The two gradings are the same number, and each is one.

| quantity | the exponents |
|---|---|
| $\mathcal L_{\mathrm{em}}$ | $ML^{-1}T^{-2}$ |
| $\mathrm d^{4}r_{\Phi}$ | $L^{4}$ |
| $S$ | $ML^{3}T^{-2}$ |

**The number four appears twice and is a parameter neither time.** Once as the four coordinates of $\tilde R_{\Phi}$,
once in the length count of the density, where three inverse lengths are divided out. No row is multiplied by four,
and a reader who finds a four in a coefficient has found a group dimension or a count of fields and not the measure.

**The measure alone.** It is worth reading the object four lengths and a density make on their
own:

$$
\int_\Omega\mathrm d^{4}r_{\Phi}\,\mathcal L=S,
\qquad
\left[\int\mathrm d^{4}r_{\Phi}\,\mathcal L\right]=ML^{-1}T^{-2}\cdot L^{4}=ML^{3}T^{-2},
$$

an action times a velocity, and the velocity is the speed of light and nothing else. It is one, so this grading and
the action's $ML^{2}T^{-1}$ are the same number, and the four-volume integral and the action are the same number.

**The action is one constant** in these units: the action $S$ has the same dimensions as the quantum, so $[2\pi S]=1$.
The angle $\theta=2\pi S$ is dimensionless, and that is the only place the
quantum enters the classical action.

## The Value on Two Configurations

A functional that is never evaluated is a symbol. Two exact evaluations fix its meaning.

**A plane wave, anywhere.** For a free plane wave $\vec E=\vec E_0\cos(\vec k\cdot\vec r-\omega t)$,
$\vec B=\vec u_k\times\vec E$ with $|\vec E_0|=|\vec B_0|$, so

$$
F^{2}=2\bigl(|\vec B|^{2}-|\vec E|^{2}\bigr)=0
\quad\Longrightarrow\quad
\mathcal L_{\mathrm{em}}=-\tfrac14F^{2}=0
\quad\Longrightarrow\quad
S_{\text{wave}}=0\ \text{over every region}.
$$

The action of a free plane wave vanishes identically, and that is not a paradox: the action is the difference of the
kinetic and potential energies integrated, and for a wave the two densities are equal at every point. The energy is
not zero — it is $\int(|\vec E|^{2}+|\vec B|^{2})/2$ — and the action is. A reader who confuses the two will think the
result is wrong; the distinction between $\mathcal L$ and the Hamiltonian density is exactly the distinction this
article's next slot makes.

**A static Coulomb field.** For $\vec E=e\vec u_r/r^{2}$ and $\vec B=0$, the density is
$-\frac{1}{8\pi}|\vec E|^{2}$, and over a time $T$ and a ball of radius $r_0$,

$$
S=-\frac{T}{8\pi}\int_{r<r_0}\mathrm d^{3}r\,|\vec E|^{2}
=-\frac{T}{8\pi}\cdot\frac{4\pi e^{2}}{r_0}
=-\frac{e^{2}T}{2r_0},
$$

with the energy $E_{\text{field}}=-S/T=e^{2}/(2r_0)$, divergent as $r_0\to0$ and finite for a smeared
source. The sign is the one a static field must have: the Lagrangian is negative because a static configuration sits
at the bottom of the potential and its action is minus the energy times the time. The divergence is the classical
self-energy, and the article records it as a number and not as a defect — the quantum treatment of it is the
regulator slot's.

**Why these two and not more.** They are the two configurations whose integrals can be done in closed form and whose
answers differ in sign. A third, the field of a uniformly moving charge, is the force slot's; a fourth, the field in a
medium, is the effective theory's. Two are enough to show that the functional is not identically zero and not
identically positive.

## The Boundary

The variation of the action is a bulk term plus a surface term:

$$
\delta S=\int_\Omega\mathrm d^{4}r\;(\text{the field equations})\,\delta\xi
+\oint_{\partial\Omega}\mathrm d\Sigma_{\imath}\,(\text{the boundary current})\,\delta\xi .
$$

The surface term is removed by the boundary condition that the variation vanishes there. The condition is the
definition of the variational problem and not an extra physical assumption: a functional whose boundary data float has
no stationary points to speak of.

**The total derivatives.** The $\theta$ term is a surface term at every order — it is the integral of a divergence,
$F\tilde F=\partial_{\imath} K_{\imath}$, and its variation vanishes identically. That is why it does not enter the
equation of motion and why its coefficient is unobservable in perturbation theory.

**The boundary's physical reading.** The boundary term is the energy flow through the surface, and the condition that
it vanish is the statement that the region is isolated. When the region is not isolated the term is kept, and it is
what a heat bath or a radiating system adds to the account.

**Where the frame's version sits.** With a curved frame the measure acquires $\sqrt{|g|}$ and the boundary term
acquires the metric's normal derivative; the construction is *The Action from the Density on a Frame*, and this
article is its flat case. The difference is one factor in the measure and one term in the boundary, and neither
changes the four statements above.

## The Variation, Done Once

The stationarity condition is quoted in a later section; here it is derived, because the derivation is where the
boundary term comes from and where the sign conventions are fixed.

**The Maxwell part.** Vary $A_{\jmath}\mapsto A_{\jmath}+\delta A_{\jmath}$:

$$
\delta S_{M}=-\tfrac12\int\mathrm d^{4}r\,F_{\imath\jmath}\,\delta F_{\imath\jmath}
=-\int\mathrm d^{4}r\,F_{\imath\jmath}\,\partial_{\imath}\delta A_{\jmath}
=\int\mathrm d^{4}r\,\bigl(\partial_{\imath} F_{\imath\jmath}\bigr)\delta A_{\jmath}
-\oint\mathrm d\Sigma_{\imath}\,F_{\imath\jmath}\,\delta A_{\jmath} ,
$$

the second equality because $F$ is antisymmetric, so the factor $\tfrac12$ cancels against the two orderings, and the
third because one integration by parts moves the derivative onto $F$ and produces the surface term. Setting
$\delta S=0$ for variations vanishing on $\partial\Omega$ gives

$$
\partial_{\imath} F_{\imath\jmath}=0 .
$$

**The matter part, and the source.** The fermion's variation contributes the Dirac equation and, through the
derivative's dependence on $A_{\jmath}$, the current:

$$
\delta S_{\text{int}}=-\int\mathrm d^{4}r\,J_{\jmath}\,\delta A_{\jmath} ,
\qquad
J_{\jmath}=2\pi e\sum_f\left(i\bar{\tilde{Ξ}}_f\,\vec e_{\jmath}\,Q_f\,\tilde{Ξ}_f\,\vec e_{\mathrm{spt}(\jmath)}\right) ,
$$

so the total variation gives $\partial_{\imath} F_{\imath\jmath}=J_{\jmath}$. The sign of the right-hand side is fixed by
the sign inside the covariant derivative, and the two signs are one sign: changing
$D_{\imath}=\partial_{\imath}+\kappa A_{\imath}$ to $\partial_{\imath}-\kappa A_{\imath}$ flips both the vertex and
the current and leaves Maxwell's equation
unchanged.

**The sign check.** With the density $-\tfrac14F^{2}$ and the source term $-\kappa\bar{\tilde{Ξ}}\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath} A_{\imath}\tilde{Ξ}$, the variation
gives $\partial F=+J$, which is the inhomogeneous Maxwell equation in the corpus's weight convention. A reader who
gets $\partial F=-J$ has used the opposite sign in the covariant derivative and must flip the vertex with it.

## The Action on a Periodic Box

A second exact evaluation, this one for a field expanded in modes, because it shows how the action becomes a sum and
where the conversion sits in a discrete setting.

**The modes.** On a box of side $L$ with periodic boundary conditions, $\vec A=\sum_{\vec k,\lambda} \sqrt{\tfrac{1}{2\omega_{\vec k}L^{3}}}\,\vec\epsilon_{\vec k\lambda}\, \bigl(a_{\vec k\lambda}e^{i(\vec k\cdot\vec r-\omega t)}+a^{\dagger}_{\vec k\lambda}e^{-i(\vec k\cdot\vec r-\omega t)}\bigr)$,
with $\omega_{\vec k}=\lvert\vec k\rvert$ and two transverse polarisations $\lambda=1,2$.

**The action.** Substituting and integrating, the cross terms vanish by orthogonality and

$$
S=\int\mathrm d^{4}r_{\Phi}\;\mathcal L_{\mathrm{em}}
=\int\mathrm dt\sum_{\vec k,\lambda}\frac{1}{2\pi}\,
\frac{i}{2}\bigl(a^{\dagger}_{\vec k\lambda}\dot a_{\vec k\lambda}-\dot a^{\dagger}_{\vec k\lambda}a_{\vec k\lambda}\bigr)
+\text{(a constant)},
$$

so each mode contributes the action of a harmonic oscillator with the factor $1/(2\pi)$ in front. The
constant is the zero-point term, and it is dropped by normal ordering rather than by the integral.

**What the sum shows.** The action is additive over modes as well as over regions, and the additivity is the same
statement twice: the integral is linear, so a sum of configurations gives a sum of actions. The mode expansion's
$1/(2\pi)$ is not a new constant; it is the $2\pi$ of the phase, read as $\theta_{\text{mode}}=2\pi S_{\text{mode}}$.
A reader who asks where the quantum enters a classical action has found the answer: it enters the weight
$\exp(2\pi iS)$ and nowhere in $S$ itself.

**The boundary in the box.** Periodic boundary conditions make the surface term vanish identically, because the
variations at the two ends of the box agree. The box is therefore the cleanest setting for the variational principle,
and the infinite-volume limit is taken after the variation rather than before it.

## Why the Action

**Variation.** The field equations are the stationarity conditions of the functional, and a functional is what has
stationarity conditions. Setting $\delta S=0$ for every $\delta\xi$ vanishing on $\partial\Omega$ gives
$\partial_{\imath} F_{\imath\jmath}=J_{\jmath}$ and $(-\sum_{\imath}iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}} D_{\imath}-m)\tilde{Ξ}=0$.

**The path integral.** The quantum weight is $\exp(i\theta)=\exp(2\pi iS)$, so the action is the exponent's
argument. The generating functional is an integral over configurations weighted by it, and no weight can be written
without the integral.

**The Legendre transform.** The effective action is the Legendre transform of the connected functional, and the
transform's variable is the action's field. The chain slot's rungs are functionals of the action.

**The continuation.** The Euclidean continuation is $S\mapsto iS_{E}$, and the thermal trace is the Euclidean integral
with the period $1/(kT)$. The thermodynamics slot's trace is the continued action's, and the continuation is a
statement about the integral and not about the density.

**The point.** Every operation the corpus performs is an operation on the functional. The density is the integrand,
and the integrand alone supports none of them.

## The Two Frames

In the $\mathbb{B}$ frame the measure is $\mathrm d^{4}r$ with the complex coordinate; in the $\mathbb{B}_{\Phi}$
frame it is $\mathrm d^{4}r_{\Phi}=\mathrm dr'_{t}\,\mathrm d^{3}r$ with the material time, and the conversion converts the
time to a length.

**What changes.** The measure, the conversion, and the signs of the interval's terms. **What does not.** The action's
value, the equations of motion and the physical predictions. A frame is a coordinate, not a theory.

**The check.** The dimension is the same in both frames, and the conversion is what makes it so. A display that changes
the dimension between frames has mixed the coordinates.

## What the Action Does Not Fix

**The coefficients.** They are the density's, and the density slot states them. The action integrates them.

**The gauge.** The action is gauge invariant, so a fixing term must be added before a propagator exists. The term is
$s$-exact and does not change the cohomology, which is why no observable depends on it.

**The vacuum.** The action's minimum is a classical configuration, and the quantum vacuum is the promoted state. The
two are different objects with the same name, and the article keeps them apart.

**The sign of the whole.** The action's overall sign is a convention fixed by the requirement that the energy be
positive: with $\mathcal L=-\tfrac14F^{2}$ the energy is $+\tfrac12(|\vec E|^{2}+|\vec B|^{2})$. Flipping the sign of
the action flips the sign of the energy and changes nothing else, which is why the convention is stated once and never
argued.

## Checks

1. The integral. Four-volume; $\mathrm d^{4}r$ or $\mathrm d^{4}r_{\Phi}$.
2. The frame factor. The temporal coordinate is a length in the material frame, so the measure is $L^{4}$ and no
   conversion stands beside it.
3. The dimension. $[S]=ML^{3}T^{-2}=1$; $\theta$ dimensionless.
4. The measure alone. The integral of four lengths and a density is $ML^{3}T^{-2}$, an action times a speed of one.
5. Linearity. $S=\sum_kS^{(k)}$; no count changed.
6. The plane wave. $F^{2}=0$ pointwise, $S=0$ over every region.
7. The Coulomb field. $S=-e^{2}T/(2r_0)$; energy $+e^{2}/(2r_0)$.
8. The boundary. The surface term removed by the vanishing variation.
9. The total derivative. $\theta$ term; no equation of motion.
10. The variation. Stationarity gives Maxwell and Dirac.
11. The weight. $\exp(2\pi iS)$.
12. The continuation. $S\mapsto iS_{E}$; period $1/(kT)$.
13. The frames. One action, two coordinates; the value unchanged.
14. The sign. $\mathcal L=-\tfrac14F^{2}$ gives positive energy.

## Summary

The action is the four-volume integral of the density, with the conversion in the material frame and the angle $2\pi S$
dimensionless. Its boundary is where the total derivatives live, and the $\theta$ term is one of them. On a plane
wave it vanishes pointwise; on a Coulomb field it is minus the energy times the time.

The action is the object varied, exponentiated, Legendre-transformed and continued. The density is its integrand, and
the integrand alone supports none of the operations. The frames change the measure and the signs, not the action, and
the overall sign is fixed by the positivity of the energy.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S$ | the action, $ML^{3}T^{-2}$ |
| $\mathcal L_{\mathrm{em}}$ | the density, $ML^{-1}T^{-2}$ |
| $\mathrm d^{4}r_{\Phi}$ | the material-frame measure, $\mathrm dr'_{t}\,\mathrm d^{3}r$ |
| $\theta$ | $2\pi S$ |
| $S_{E}$ | the Euclidean action |
| $\Omega$, $\partial\Omega$ | the region and its boundary |

## Further Reading

- [The Density and the Action of Electrodynamics](the-density-and-the-action-of-electrodynamics.html). The integrand this action integrates.
- [The Action from the Density on a Frame](the-action-from-the-density-on-a-frame-the-measure-the-boundary-and-the-dimension.html). The general construction.
- [The Complete Action of a Model](the-complete-action-of-a-model-the-integral-of-any-density.html). The general statement.
- [The Hamiltonian and the Constraints](the-hamiltonian-and-the-constraints-of-electrodynamics-gauss-law-as-a-first-class-constraint.html). The action read as a constrained system.
- [The Lagrangian of a Model](the-lagrangian-of-a-model-four-declarations-fix-one-density.html). The four declarations.
- [Frame and Metric Conventions](frame-and-metric-conventions.html). The two frames.
- [The Path Integral](the-connection-path-integral-in-biquaternionic-form.html). The exponentiated action.
- [The Partition Function](the-partition-function-in-biquaternionic-form.html). The continued action's trace.
