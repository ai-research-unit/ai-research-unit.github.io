# __The Electroweak Fluid of the Scalar Doublet: One Modulus, Three Goldstone Directions and Four Vorticities__

----> <a href="../articles_physics_simplified/the-electroweak-fluid-of-the-scalar-doublet-one-modulus-three-goldstone-directions-and-four-vorticities_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The electroweak sector's fluid slot](../physics.html) has a scalar doublet and four connections. What fluid chart does a doublet admit, which of its variables are physical, and what survives of the flow after the gauge is fixed?

**The answer.**

$$
\boxed{\;4=1+3:\quad \rho\ \text{(modulus)},\quad U\in\mathrm{SU}(2)\ \text{(three directions)},\quad A^{a}_{\imath}\ (a=1,2,3),\ B_{\imath};\qquad \text{the flow is the phase, and the phase is eaten.}\;}
$$

Two statements, and the second is the sector's mark. The doublet's polar decomposition is exact and gives a genuine fluid chart: a density $\rho^{2}$, a three-parameter orientation, and the four connections as the vorticity. But the phase and two of the orientation's directions are the Goldstones, so the flow is the would-be longitudinal vector and is removed by the gauge choice; in unitary gauge the doublet is one real field and the fluid has no independent velocity.

**The article's thesis.** The electroweak fluid exists as a chart and is **one-dimensional as a physical fluid**. Its density is the Higgs modulus, its equation of state is the single-scalar one, its vorticity is the four connections' curvature, and its velocity is a gauge direction. That is sharper than "the chart is missing": the chart is present, and what it says is that the sector's flow is not a physical degree of freedom.

**The scope.** Below $M_{\mathrm{VR}}$: the group $\mathrm{SU}(2)_{L}\times\mathrm{U}(1)_{Y}$, one complex doublet of hypercharge $\tfrac12$, four connections. **No fermion source is carried**; the current is the doublet's own.

**Position.** The electroweak sector's fluid slot, between [the sector's field equation](../physics.html) and [the sector's thermodynamics](the-electroweak-sector-thermodynamics-the-doublet-chart-the-two-charges-and-the-free-energy-the-sector-does-not-write.html).

The received letters, recorded once. The literature writes the doublet's modulus φ; this article writes $\xi_{\mathrm{scl}}$.

## The Doublet as a Word

A nonzero complex doublet has four real components, and they split as one modulus and three directions.

$$
H=\rho\,U\chi_{0},\qquad
\chi_{0}=\begin{pmatrix}1\\0\end{pmatrix},\qquad
\rho>0,\qquad
U\in\mathrm{SU}(2).
$$

The count is $1+3=4$, exactly the doublet's real dimension. There is no separate phase factor: the phase is one of the three directions of $U$, and the two remaining directions are the coset $\mathrm{SU}(2)/\mathrm{U}(1)$. A reader who writes $H=\rho e^{i\theta}\chi$ has chosen a gauge and counted the phase twice.

The three directions are the Goldstones. The potential depends on $H^{\dagger}H=\rho^{2}$ alone, so every direction of $U$ is flat at the tree level and three of them are eaten by the gauge fields. The modulus is the only scalar that remains physical.

The covariant derivative splits the word.

$$
D_{\imath}H=\Bigl(\partial_{\imath}-igA^{a}_{\imath}\frac{\tau_{a}}{2}-ig_{Y}YB_{\imath}\Bigr)H,
\qquad
Y=\tfrac12 .
$$

The bracket $H^{\dagger}D_{\imath}H$ has a real part, which is the density's transport, and an imaginary part, which is the phase's gradient. The orientation's connection is the Hermitian traceless part. The fluid's velocity is the phase's gradient over the modulus, and it is the direction the gauge field eats.

## The Fluid Objects

Five objects, and one of them is not independent.

| object | in the doublet chart | count |
|---|---|---|
| density | $\rho^{2}=H^{\dagger}H$ | $1$ |
| flow | the phase gradient, a direction in $\mathfrak{su}(2)\oplus\mathfrak{u}(1)_{Y}$ | $1$, pure gauge |
| orientation | $U\in\mathrm{SU}(2)$ modulo the phase | $2$ |
| vorticity | $\mathbb{F}^{a}_{\imath\jmath}$ and $B_{\imath\jmath}$ | $4$ connections |
| equation of state | $V(\rho)=-\mu^{2}\rho^{2}+\lambda\rho^{4}$ | $1$ variable |

The table is the article's first result. The density and the equation of state are physical; the vorticity is the gauge sector's; the flow and the orientation are the Goldstone directions and are pure gauge after the symmetry is broken.

The equation of state is the single scalar's.

$$
\varepsilon_{\mathrm{den}}=\tfrac12\dot\rho^{2}+V(\rho),\qquad
p=\tfrac12\dot\rho^{2}-V(\rho),\qquad
w=\frac{\tfrac12\dot\rho^{2}-V}{\tfrac12\dot\rho^{2}+V}\in[-1,+1].
$$

The interval is the scalar's, and it is the same interval the classical scalar band's thermodynamics states. The electroweak sector adds no second density, because the potential has one invariant.

## The Equations

The doublet's equation is the parent's, projected on the word.

$$
D_{\imath}D_{\imath}H+\frac{\partial V}{\partial H^{\dagger}}=0.
$$

Split along $H$ and orthogonal to it. The along-$H$ equation is the modulus equation,

$$
\Box_\Phi\rho+\rho\,\mathcal{A}^{2}+\frac{\partial V}{\partial\rho}=0,
$$

with $\mathcal{A}^{2}=\frac{g^{2}}{4}A^{a}_{\imath}A^{a}_{\imath}+\frac{g_{Y}^{2}}{4}B_{\imath}B_{\imath}$ the gauge fields' quadratic form; it is the Higgs equation with the gauge fields' contribution. The three orthogonal equations are the Goldstone equations; in unitary gauge they are the longitudinal components of $W^{\pm}$ and $Z$, not independent scalars.

The four Yang–Mills equations are the vorticity's.

$$
\sum_{\imath}\varepsilon_{\imath}D_{\imath}\mathbb{F}^{a}_{\imath\jmath}=g\,j^{a}_{\jmath},
\qquad
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}B_{\imath\jmath}=g_{Y}\,j_{Y,\jmath},
$$

with the doublet's current $j^{a}_{\jmath}=i(H^{\dagger}\tau^{a}D_{\jmath}H-(D_{\jmath}H)^{\dagger}\tau^{a}H)/2$ and its hypercharge partner. The $B$ equation is abelian and its ordinary divergence vanishes; the three $\mathrm{SU}(2)$ equations are non-abelian and their ordinary divergences fail by the connection term, exactly as the strong sector's eight do.

The Gauss law is the constraint. The temporal components carry no $\partial_{t}^{2}$ of $A^{a}_{0},B_{0}$ because the four connections have no mass term at the tree level; they fix the potentials from the charges. After the breaking, one combination is the photon's Gauss law and the other three are the massive vectors' constraints.

Continuity is the phase's equation. The phase direction's current is the hypercharge current; its ordinary divergence vanishes because the abelian field strength's divergence is identically zero, and its covariant divergence is the statement that the doublet's charge is conserved. The non-abelian part of the current is covariantly conserved and not ordinarily. So the quantity the slot carries is a charge and not a number, and the ladder's degradation of continuity arrives here by a road of its own: not by changing the carrier but by eating the phase, so the flow that would have carried a density rate is spent on the longitudinal gauge field.

## The Gauge Dependence, and What Is Physical

The flow is not gauge invariant, and this is the sector's central structural fact.

$$
H\mapsto e^{i\alpha(x)}H
\quad\Longrightarrow\quad
\text{the phase}\ \mapsto\ \text{the phase}+\alpha(x).
$$

A velocity that shifts by a gradient is a pure gauge field's velocity, not a fluid's. The density $\rho^{2}$ is invariant; the orientation's two coset directions are the Goldstones; the phase is the third. After the gauge choice $H=(0,(v+h)/\sqrt{2})$, the flow vanishes and the orientation is fixed.

So the physical fluid is one density with no independent velocity. The vorticity is the four connections' curvature; the equation of state is the single scalar's; the pressure is $-V$ at the vacuum. The three Goldstones are the flow's would-be components, and the fluid's "Euler equation" is their equation.

This is the sector's mark and it is a negative one. The strong sector's fluid has a gauge-dependent flow too, but its density labels are gauge invariant and its three labels are physical. Here the flow and the two coset directions are the same Goldstone directions, and the counting is $1+3$ with three eaten.

## Their Solutions

Three configurations, and the first is the only exact vacuum.

*The vacuum.* $H=(0,v/\sqrt{2})$, constant, $A^{a}_{\imath}=B_{\imath}=0$. The modulus is at the minimum, $\partial V/\partial\rho=0$, the flow vanishes, and $p=-V(v)$. The fluid is at rest and its pressure is the vacuum energy, which is the sector's cosmological term.

*The homogeneous modulus.* $H=(0,\xi_{\mathrm{scl}}(t)/\sqrt{2})$, $A=B=0$. The modulus equation is the scalar's, $\ddot\xi_{\mathrm{scl}}+3H\dot\xi_{\mathrm{scl}}+V'(\xi_{\mathrm{scl}})=0$ in a cosmological background or $\ddot\xi_{\mathrm{scl}}+V'(\xi_{\mathrm{scl}})=0$ in flat space; **the equation of state sweeps $w\in[-1,+1]$**. This is the sector's rolling condensate, and it is the only solution with a non-trivial density.

*The abelian limit's vortex.* In the $g\to0$ limit the sector reduces to $\mathrm{U}(1)_{Y}$ with a charged scalar; the Nielsen–Olesen vortex $H=\rho(r)e^{in\theta}$, $B_{\theta}=n/(g_{Y}r)$ is a static solution with quantised vorticity $n$. The solution is standard and it is the abelian limit's, not the full electroweak sector's; the full sector's $Z$ vortex is not stable, and the corpus does not claim one.

No generic non-abelian solution is known. The four Yang–Mills equations coupled to one modulus are not integrable in closed form, and the three Goldstone equations are the constraints that remove the flow.

## Checks

1. A nonzero complex doublet has $4$ real components $=1$ modulus $+3$ directions; the phase is one of the three.
2. The potential depends on $H^{\dagger}H$ alone, so the equation of state is the single scalar's with $w\in[-1,+1]$.
3. The phase equation is the hypercharge continuity; the $\mathrm{SU}(2)$ part is covariantly and not ordinarily conserved.
4. In unitary gauge the flow vanishes; the physical fluid is one density.
5. The abelian limit's vortex has quantised vorticity $n$; the full sector's $Z$ vortex is not claimed.
6. The four connections give four vorticities; the Gauss law is the temporal constraint.

## Open Questions

**A gauge-invariant flow.** The density is invariant and the flow is not. Whether a gauge-invariant velocity can be defined — by a Wilson line, or in a fixed gauge — is not attempted.

**The finite-temperature potential.** The chart is exact and the pressure is the vacuum potential's derivative. The free energy at $T\neq0$, which is what the thermal slot needs, is not written.

## Summary

The electroweak doublet admits an exact fluid chart: one modulus, three orientation directions and four vorticities. The equation of state is the single scalar's, the vorticity is the four connections' curvature, and the continuity is the hypercharge current's.

The chart's flow is the Goldstone direction. After gauge fixing the flow vanishes and the physical fluid is one density with no independent velocity. That is the sector's fluid statement: a one-dimensional fluid whose vorticity is the gauge sector and whose velocity is eaten.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H$ | the complex doublet, hypercharge $\tfrac12$ |
| $\rho$ | the modulus, $H^{\dagger}H=\rho^{2}$ |
| $U$ | the $\mathrm{SU}(2)$ orientation of the doublet |
| $A^{a}_{\imath},B_{\imath}$ | the three $\mathrm{SU}(2)$ connections and the hypercharge connection |
| $\mathbb{F}^{a}_{\imath\jmath}$ | the $\mathrm{SU}(2)$ curvature |
| $V(\rho)$ | $-\mu^{2}\rho^{2}+\lambda\rho^{4}$ |
| $w$ | $p/\varepsilon_{\mathrm{den}}$ |

## Further Reading

- [Electroweak Symmetry Breaking: the Doublet, the Potential and the Vector-Boson Masses](electroweak-symmetry-breaking-the-doublet-the-potential-and-the-vector-boson-masses.html). The doublet, the potential and the masses this chart reads.
- [The Symmetry Group SU(2)\_L × U(1)\_Y of the Electroweak Force](the-symmetry-group-su2l-times-u1y-of-the-electroweak-force.html). The group and the hypercharge.
- [The Unitary-Gauge Image](the-unitary-gauge-image-the-lineage-of-every-piece-and-where-the-three-goldstones-went.html). Where the three Goldstones go.
- [The Electroweak Sector's Thermodynamics](the-electroweak-sector-thermodynamics-the-doublet-chart-the-two-charges-and-the-free-energy-the-sector-does-not-write.html). The thermal slot that follows this chart.
