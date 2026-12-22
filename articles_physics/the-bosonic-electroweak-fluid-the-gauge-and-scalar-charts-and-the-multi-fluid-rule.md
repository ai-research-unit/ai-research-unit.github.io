# __The Bosonic Electroweak Fluid: The Gauge and Scalar Charts and the Multi-Fluid Rule__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak fluid description has two charts: the gauge chart of the four connections with their conserved currents and vorticities, and the scalar chart of the doublet's modulus and Goldstone directions. The multi-fluid rule assigns one fluid per independent carrier; here that means four gauge-carrier fluids and one scalar modulus fluid, with the three Goldstone directions not independent fluids because they are eaten.

**The answer.**

$$
\boxed{\;
\partial_{\imath} J_{a,\imath}+g\epsilon_{abc}W_{b,\imath} J_{c,\imath}=0,\quad
\partial_{\imath} J_{Y,\imath}=0,\quad
\partial_{\imath} J_{\mathrm{em},\imath}=0;\qquad
H=\rho\,U\chi_0,\quad
\rho^2=H^\dagger H;\qquad
\text{4 gauge fluids}+1\text{ scalar fluid}.\;}
$$

The gauge chart carries the four vorticities of $W_{\pm},Z,A$; the scalar chart carries the modulus density $\rho^2$; the phase directions are pure gauge and are absorbed by the massive vectors.

## The Gauge Chart

In the broken basis the four connections are $W_{\pm,\imath}$, $Z_{\imath}$ and $A_{\imath}$. Their field strengths are the four vorticities. The currents are those of the scalar doublet:

$$
J_{a,\imath}=i\Bigl[H^\dagger\frac{\tau_{a}}{2}D_{\imath} H-(D_{\imath} H)^\dagger\frac{\tau_{a}}{2}H\Bigr],
\qquad
J_{Y,\imath}=i\Bigl[H^\dagger YD_{\imath} H-(D_{\imath} H)^\dagger YH\Bigr],
$$

with $Y=1/2$ for the doublet. The Yang–Mills equations are

$$
D_{\imath} F_{a,\imath\jmath}=gJ_{a,\jmath},\qquad
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}J_{Y,\jmath},
$$

and their covariant divergences give the conserved currents. In the broken basis the neutral combination gives the electromagnetic current conservation $\partial_{\imath} J_{\mathrm{em},\imath}=0$ and the massive-vector currents are conserved covariantly.

The gauge chart has four fluid carriers, one for each connection, and four vorticities. There are no spin-half densities in the chart and no colour fluid.

## The Scalar Chart

The doublet has four real components. Write

$$
H=\rho\,U\chi_0,\qquad
\chi_0=\begin{pmatrix}0\\1\end{pmatrix},\qquad
U\in\mathrm{SU}(2),\qquad
\rho^2=H^\dagger H .
$$

The count is $1+3$: one modulus $\rho$ and three orientation directions in $U$. The potential depends only on $\rho^2$:

$$
V(\rho)=-\mu^2\rho^2+\lambda\rho^4 .
$$

The scalar chart's density is $\rho^2$; its equation of state is the single-real-scalar one,

$$
\varepsilon=\frac12\dot\rho^{\,2}+V(\rho),\qquad
p=\frac12\dot\rho^{\,2}-V(\rho),\qquad
w=\frac{\frac12\dot\rho^{\,2}-V}{\frac12\dot\rho^{\,2}+V}\in[-1,1].
$$

The three directions of $U$ are the Goldstones. In the broken phase they are absorbed by $W_{\pm}$ and $Z$, so the scalar flow is pure gauge and the physical scalar fluid has one density and no independent velocity. The modulus $\rho$ is the Higgs field; its fluctuation around the vacuum is the physical Higgs $h$ with mass $m_h$.

The scalar equation is

$$
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0,
$$

which splits into the modulus equation and three Goldstone equations. The modulus equation is the Higgs equation with the gauge-field contribution $\mathcal A^2\rho$; the Goldstone equations are the longitudinal-vector constraints in unitary gauge.

## The Multi-Fluid Rule

The rule is: one fluid per independent carrier, coupled through the common connection. In the bosonic category the independent carriers are the four gauge connections and the scalar modulus.

| Fluid family | Count | Density / vorticity | Gauge couplings |
|---|---:|---|---|
| gauge carrier fluids | $4$ | $F_{a,\imath\jmath}$, $B_{\imath\jmath}$ | $\mathrm{SU}(2)_L$, $\mathrm{U}(1)_Y$ |
| scalar modulus fluid | $1$ | $\rho^2=H^\dagger H$ | $T_3$ and $Y$ via $D_{\imath} H$ |
| Goldstone directions | $3$ | absorbed | pure gauge |
| spin-half fluids | $0$ | none | none |
| colour fluids | $0$ | none | none |

The gauge fluids share the scalar current as their source; the scalar fluid moves in the common connection. The total energy-momentum tensor is the sum of the gauge and scalar contributions and is conserved. There is no separate fluid for the three Goldstones because their densities are not independent: they are the longitudinal polarisations of the massive vectors. There is no spin-half fluid and no colour fluid.

In the unbroken phase the same fluid chart has four scalar components and four massless gauge connections; after breaking, three scalars are eaten and three vectors become massive, leaving one scalar density and four gauge vorticities.

## Currents, Equations of Motion and Conservation

The gauge chart is built from the gauge-invariant currents of the scalar doublet. In the unbroken basis they are

$$
J_{a,\imath}=i\left[H^\dagger\frac{\tau_{a}}{2}D_{\imath} H-(D_{\imath} H)^\dagger\frac{\tau_{a}}{2}H\right],
\qquad
J_{Y,\imath}=i\left[H^\dagger Y D_{\imath} H-(D_{\imath} H)^\dagger Y H\right],
$$

with $Y=\tfrac12$ and $D_{\imath} H=(\partial_{\imath}+ig\tau_aW_{a,\imath}+ig_{\mathrm Y}YB_{\imath})H$. The scalar equation of motion is

$$
D_{\imath} D_{\imath} H+\mu^2H-2\lambda(H^\dagger H)H=0,
$$

and the Yang–Mills equations are

$$
D_{\imath} F_{a,\imath\jmath}=gJ_{a,\jmath},\qquad
\partial_{\imath} B_{\imath\jmath}=g_{\mathrm Y}J_{Y,\jmath} .
$$

Taking the covariant divergence of the non-abelian equation gives the covariant conservation law

$$
D_{\imath} J_{a,\imath}=0,
$$

which in components reads

$$
\partial_{\imath} J_{a,\imath}+g\epsilon_{abc}W_{b,\imath} J_{c,\imath}=0,
$$

and the abelian equation gives the ordinary conservation $\partial_{\imath} J_{Y,\imath}=0$. The electromagnetic current is the linear combination

$$
J_{\mathrm{em},\imath}=J_{3,\imath}+J_{Y,\imath},
$$

because the unbroken generator is $Q=T_3+Y$; its conservation is the residual $\mathrm{U}(1)_{\mathrm{em}}$ Ward identity. The corresponding electric charge is the integral of $J_{\mathrm{em},0}$. In the broken basis the four connections are $W_{\pm},Z,A$; the charged currents are the combinations $J_{1,\imath}\pm iJ_{2,\imath}$, the neutral currents are the orthogonal combinations of $J_{3,\imath}$ and $J_{Y,\imath}$, and the massive currents are conserved covariantly.

The fluid interpretation assigns to each independent connection a fluid with a vorticity given by the corresponding field strength and a density given by the energy component of the field. The four gauge-carrier fluids are coupled through the nonlinear Yang–Mills terms and through the common scalar source. In the broken phase the $W_{\pm}$, $Z$ and photon fluids are the gauge chart around the Higgs vacuum; the photon vorticity is gauge invariant and massless, while the massive vorticities decay below their mass thresholds.

## The Scalar Chart and the Equation of State

The polar decomposition of the doublet is

$$
H=\rho\,U\chi_0,\qquad \chi_0=\begin{pmatrix}0\\1\end{pmatrix},\qquad U\in\mathrm{SU}(2),\qquad \rho=\sqrt{H^\dagger H}\ge0.
$$

The four real components of $H$ split into one modulus $\rho$ and three orientation angles in $U$. In the broken phase $U$ is fixed to the identity by the gauge choice and the three orientations become the longitudinal polarisations of $W_{\pm},Z$; the modulus fluctuates around the vacuum value $v$ as the Higgs field $h=\rho-v$. The potential is the Mexican-hat form

$$
V(\rho)=-\mu^2\rho^2+\lambda\rho^4
=\frac{\lambda}{4}(\rho^2-v^2)^2-\frac{\lambda v^4}{4},
\qquad v^2=\frac{\mu^2}{\lambda}.
$$

The energy density and pressure of a homogeneous scalar modulus with time-dependent $\rho$ are

$$
\varepsilon=\frac12\dot\rho^{\,2}+V(\rho),\qquad
p=\frac12\dot\rho^{\,2}-V(\rho),
$$

so the equation-of-state parameter is

$$
w=\frac{p}{\varepsilon}
=\frac{\frac12\dot\rho^{\,2}-V}{\frac12\dot\rho^{\,2}+V}\in[-1,1].
$$

The energy-momentum tensor $T_{\imath\jmath}=\partial_{\imath}\rho\,\partial_{\jmath}\rho-\delta_{\imath\jmath}\mathcal L$ is conserved when the scalar equation is satisfied in the absence of gauge fields. With gauge fields the covariant conservation of the total energy-momentum tensor combines the scalar and gauge contributions; the explicit scalar stress tensor contains the gauge-invariant kinetic term $(D_{\imath} H)^\dagger D_{\jmath} H$ and the potential.

The scalar equation splits into the modulus equation and the Goldstone equations. Writing $D_{\imath} H=(\partial_{\imath}\rho+i\rho\mathcal A_{\imath})U\chi_0+\rho U\partial_{\imath}\chi_0$ in a gauge where the Goldstones are eliminated, the modulus equation is

$$
\partial_{\imath}\partial_{\imath}\rho+\mathcal A_{\imath}\mathcal A_{\imath}\rho+\mu^2\rho-2\lambda\rho^3=0,
$$

where $\mathcal A_{\imath}$ contains the massive vector fields. The term $\mathcal A^2\rho$ is the gauge-field contribution that gives the Higgs a mass and produces the $hVV$ and irrelevant $h^2VV$ interactions. The three Goldstone equations are the constraints that become the longitudinal components of the massive vectors in unitary gauge. In the linear broken basis the same content is written with $h=\rho-v$, the three Goldstones $G_{\pm},G_{0}$, and the massive vector fields.

## The Multi-Fluid Rule and the Independent Carriers

The multi-fluid rule is the statement that the number of independent fluids equals the number of independent gauge-invariant carriers. In the bosonic electroweak model the carriers are the four gauge connections and the scalar modulus. The scalar modulus is one fluid with density $\rho^2$ and a single velocity; the three Goldstone orientations are not independent fluids because they are pure gauge and are absorbed by the three massive vectors. The gauge connections give four fluids, one for each connection in the unbroken basis; in the broken basis they are the $W_{+}$, $W_{-}$, $Z$ and photon fluids.

The energy-momentum tensor is the sum of the gauge and scalar contributions and is covariantly conserved:

$$
\nabla_{\imath} T_{\imath\jmath}=0,\qquad
T_{\imath\jmath}=T_{\mathrm{gauge},\imath\jmath}+T_{\mathrm{scalar},\imath\jmath}.
$$

The gauge part contains the field-strength squares; the scalar part contains the covariant kinetic term and the potential. The total energy density and pressure of a homogeneous configuration are the sums over the fluids. Because the gauge couplings appear in the covariant derivative of the scalar, the scalar fluid exchanges energy and momentum with the gauge fluids through the interaction terms; the total is conserved. The electromagnetic current is conserved separately after symmetry breaking, so the photon fluid has an independent conserved charge.

The counting table is:

| Fluid family | Count | Density or vorticity | Source or coupling |
|---|---:|---|---|
| $\mathrm{SU}(2)_L$ gauge fluids | $3$ | $F_{a,\imath\jmath}$ | $g$, scalar current $J_{a,\imath}$ |
| $\mathrm{U}(1)_Y$ gauge fluid | $1$ | $B_{\imath\jmath}$ | $g_{\mathrm Y}$, scalar current $J_{Y,\imath}$ |
| scalar modulus fluid | $1$ | $\rho^2=H^\dagger H$ | $D_{\imath} H$, potential $V(\rho)$ |
| Goldstone orientations | $3$ | absorbed | pure gauge |
| spin-half fluids | $0$ | none | none |
| colour fluids | $0$ | none | none |

The total of independent physical fluids is $3+1+1=5$, corresponding to the four gauge connections plus the one scalar modulus. The three Goldstones are counted in the scalar field content but not as independent fluids; after symmetry breaking they become the longitudinal components of the three massive vectors, which are already contained in the gauge fluids. The counting is consistent with the twelve physical states: the gauge fluids carry the eight polarisations of four massless vectors in the symmetric phase or the eleven polarisations of three massive vectors plus the photon in the broken phase, and the scalar modulus carries the Higgs degree of freedom.

## The Two Charts Are Gauge Equivalent

The gauge chart and the scalar chart are two descriptions of the same gauge-invariant system. A local $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ transformation changes the orientation $U$ and the connections $W_{a,\imath},B_{\imath}$ together, leaving the curvature components and the modulus $\rho$ invariant. The physical observables are the gauge-invariant combinations: the curvatures, the modulus, and the covariant derivatives contracted into scalars. The Goldstone orientations are not observable separately; they are the longitudinal polarisations of the massive vectors in the broken phase. The fluid description therefore has no gauge-dependent entropy or density; the physical fluid variables are the gauge-invariant ones.

In the unbroken phase the two charts describe four massless gauge fluids and four real scalar components. After breaking, the three scalar orientations are eaten and the three combinations of gauge fields become massive; the four gauge fluids split into three massive fluids and one massless photon fluid, while the scalar chart reduces to the modulus fluid around the vacuum. The total number of physical degrees of freedom is twelve in both phases, and the fluid count is five independent carriers in both descriptions. There is no spin-half fluid, no colour fluid and no separate fluid for the ghosts or Goldstones.

## Checks on the Fluid Description

First, the gauge chart has four connections, four vorticities and conserved currents; the non-abelian current is conserved covariantly and the electromagnetic current is conserved ordinarily. Second, the scalar chart has $H=\rho U\chi_0$, one modulus and three gauge directions, with the potential depending only on $\rho^2$. Third, the scalar equation of state satisfies $w\in[-1,1]$ and the density is $\rho^2$. Fourth, the multi-fluid rule gives four gauge-carrier fluids plus one scalar modulus fluid; the three Goldstones are eaten and are not independent fluids. Fifth, there is no spin-half fluid and no colour fluid. Sixth, the total energy-momentum tensor is conserved. These checks show that the two charts and the five-fluid count are the exact gauge-invariant content of the bosonic electroweak model and contain no spin-half or colour carrier.

## Checks

1. Gauge chart: four connections, four vorticities, currents conserved covariantly; electromagnetic current conserved.
2. Scalar chart: $H=\rho U\chi_0$, one modulus plus three directions; potential depends only on $\rho^2$.
3. Scalar equation of state $w\in[-1,1]$; density $\rho^2$.
4. Multi-fluid rule: four gauge-carrier fluids plus one scalar modulus fluid; three Goldstones eaten.
5. No spin-half fluid and no colour fluid.
6. Total energy-momentum conserved.

## Summary

The bosonic electroweak fluid has a gauge chart of four connections and four vorticities and a scalar chart of one modulus plus three Goldstone directions. The physical scalar fluid is one density with no independent velocity, because the Goldstones are eaten.

The multi-fluid rule gives four gauge-carrier fluids plus one scalar modulus fluid, coupled through the common connection. There are no spin-half or colour fluids.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $J_{a,\imath},J_{Y,\imath}$ | $\mathrm{SU}(2)_L$ and hypercharge currents |
| $H=\rho U\chi_0$ | Polar decomposition of the doublet |
| $\rho^2$ | Scalar density |
| $w$ | Equation-of-state parameter |
| $U\in\mathrm{SU}(2)$ | Goldstone orientation |

## Further Reading

- [The Electroweak Fluid: The Four-Carrier Chart, the Doublet Chart and the Multi-Fluid Rule](the-electroweak-fluid-the-four-carrier-chart-the-doublet-chart-and-the-multi-fluid-rule.html). The parent fluid with spin-half species.
- [The Electroweak Fluid of the Scalar Doublet](the-electroweak-fluid-of-the-scalar-doublet-one-modulus-three-goldstone-directions-and-four-vorticities.html). The scalar chart in detail.
- [The Bosonic Electroweak Thermodynamics](the-bosonic-electroweak-thermodynamics-the-gauge-higgs-plasma-and-the-electroweak-phase-transition.html). The thermal continuation.
