# __The Electroweak Fluid of the Scalar Doublet: One Modulus, Three Goldstone Directions and Four Vorticities (simplified)__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$; the rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, so $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$.


----> <a href="../articles_physics/the-electroweak-fluid-of-the-scalar-doublet-one-modulus-three-goldstone-directions-and-four-vorticities.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The doublet admits the exact polar decomposition $H=\rho U\chi_0$ with $\rho>0$ and $U\in\mathrm{SU}(2)$, so the counting is $4=1+3$ — one modulus and three directions — and because two of those directions are the $\mathrm{SU}(2)/\mathrm{U}(1)$ coset and the third is the phase, the electroweak fluid exists as a chart but is one-dimensional as a physical fluid: its velocity is a gauge direction, and the phase is eaten.

**Symbols:** $H$ the complex doublet of hypercharge $Y=\tfrac12$; $\rho$ the modulus; $\chi_0=(1,0)$; $U\in\mathrm{SU}(2)$ the orientation; $A_{a,\imath}$ ($a=1,2,3$) and $B_{\imath}$ the four connections; $\mathbb{F}_{a,\imath\jmath}$ and $B_{\imath\jmath}$ their field strengths; $g,g_Y$ the couplings; $V(\rho)=-\mu^2\rho^2+\lambda\rho^4$ the potential; $w$ the equation-of-state ratio; $M_{\mathrm{VR}}$ the scale below which the chart is drawn.

## The Load-Bearing Ideas

### 1. The word is one modulus and three directions, and the phase is one of them

A nonzero complex doublet has four real components splitting as $H=\rho U\chi_0$ with $\rho>0$ and $U\in\mathrm{SU}(2)$: the count is $1+3=4$, exactly the doublet's real dimension. There is no separate phase factor — the phase is one of the three directions of $U$, and the other two are the coset $\mathrm{SU}(2)/\mathrm{U}(1)$; a reader who writes $H=\rho e^{i\theta}\chi$ has chosen a gauge and counted the phase twice.

The potential depends on $H^{\dagger}H=\rho^2$ alone, so every direction of $U$ is flat at tree level and three are eaten by the gauge fields; the modulus is the only scalar that remains physical.

### 2. The covariant derivative splits the word

$D_{\imath} H=(\partial_{\imath}-igA_{a,\imath}\frac{\tau_a}{2}-ig_YYB_{\imath})H$. The bracket $H^{\dagger}D_{\imath} H$ has a real part, the density's transport, and an imaginary part, the phase's gradient; the orientation's connection is the Hermitian traceless part. The fluid's velocity is the phase's gradient over the modulus, and it is exactly the direction the gauge field eats.

### 3. The five fluid objects, one of them not independent

| object | in the doublet chart | count |
|---|---|---|
| density | $\rho^2=H^{\dagger}H$ | $1$ |
| flow | the phase gradient, a direction in $\mathfrak{su}(2)\oplus\mathfrak{u}(1)_Y$ | $1$, pure gauge |
| orientation | $U\in\mathrm{SU}(2)$ modulo the phase | $2$ |
| vorticity | $\mathbb{F}_{a,\imath\jmath}$ and $B_{\imath\jmath}$ | $4$ connections |
| equation of state | $V(\rho)=-\mu^2\rho^2+\lambda\rho^4$ | $1$ variable |

The density and the equation of state are physical; the vorticity is the gauge sector's; the flow and the orientation are the Goldstone directions and are pure gauge once the symmetry is broken. The equation of state is the single scalar's: $\varepsilon=\tfrac12\dot\rho^2+V(\rho)$, $p=\tfrac12\dot\rho^2-V(\rho)$ and $w=\frac{\frac12\dot\rho^2-V}{\frac12\dot\rho^2+V}\in[-1,+1]$ — the sector adds no second density, because the potential has one invariant.

### 4. The equations, and where the flow goes

The doublet's equation is $D_{\imath} D_{\imath} H+\frac{\partial V}{\partial H^{\dagger}}=0$. Split along $H$ and orthogonal to it: the along-$H$ equation is $\Box_\Phi\rho+\rho\mathcal{A}^2+\frac{\partial V}{\partial\rho}=0$, with $\mathcal{A}^2=\frac{g^2}{4}A_{a,\imath} A_{a,\imath}+\frac{g_Y^2}{4}B_{\imath} B_{\imath}$ — the Higgs equation with the gauge fields' contribution; the three orthogonal equations are the Goldstone equations, which in unitary gauge are the longitudinal modes.

The four Yang–Mills equations are the vorticity's: $\sum_{\imath}\varepsilon_{\imath} D_{\imath}\mathbb{F}_{a,\imath\jmath}=gj_{a,\jmath}$ and $\sum_{\imath}\varepsilon_{\imath}\partial_{\imath} B_{\imath\jmath}=g_Yj_{Y,\jmath}$, with the doublet's current $j_{a,\jmath}=i(H^{\dagger}\tau_{a}D_{\jmath} H-(D_{\jmath} H)^{\dagger}\tau_{a}H)/2$ and its hypercharge partner. The $B$ equation is abelian with vanishing ordinary divergence; the three $\mathrm{SU}(2)$ ones are non-abelian and their ordinary divergences fail to vanish. The Gauss law is the temporal constraint: no $\partial_t^2$ of $A_{a,0},B_0$ appears because the connections have no tree-level mass, so the potentials are fixed by the charges; after breaking, one combination is the photon's Gauss law and the other the weak bosons'. Continuity is the phase's equation: the phase direction's current is the hypercharge current, whose ordinary divergence vanishes because the abelian field strength's divergence is identically zero, and whose covariant divergence states the doublet's charge conservation.

### 5. The flow is not gauge invariant, and that is the sector's mark

$H\mapsto e^{i\alpha(x)}H$ shifts the phase by $\alpha(x)$: a velocity that shifts by a gradient is a pure gauge field's velocity, not a fluid's. The density is invariant, the two coset directions are Goldstones, the phase is the third; after the gauge choice $H=(0,(v+h)/\sqrt2)$ the flow vanishes and the orientation is fixed. So the physical fluid is one density with no independent velocity, with the four connections' curvature as vorticity and $p=-V$ at the vacuum.

This is a negative mark: the strong sector's fluid also has a gauge-dependent flow, but its density labels are gauge invariant and its three labels are physical; here the flow and the two coset directions are the same Goldstone directions, and the same $1+3$ count serves both as the chart and as the list of what is eaten. What continuity carries is therefore a charge and not a number, and the phase is eaten rather than varied, so the flow that would have carried a density rate is spent on the longitudinal gauge field.

### 6. Three configurations, and what is not claimed

The vacuum $H=(0,v/\sqrt2)$, constant, $A_{a,\imath}=B_{\imath}=0$, with $\partial V/\partial\rho=0$ and $p=-V(v)$: the fluid at rest, its pressure the vacuum energy, which is the sector's cosmological term. The homogeneous modulus $H=(0,\xi_{\mathrm{scl}}(t)/\sqrt2)$, $A=B=0$, obeying $\ddot\xi_{\mathrm{scl}}+3H\dot\xi_{\mathrm{scl}}+V'(\xi_{\mathrm{scl}})=0$ in a cosmological background or $\ddot\xi_{\mathrm{scl}}+V'(\xi_{\mathrm{scl}})=0$ in flat space. The abelian limit's vortex: for $g\to0$ the sector reduces to $\mathrm{U}(1)_Y$ with a charged scalar, and the Nielsen–Olesen solution $H=\rho(r)e^{in\theta}$, $B_\theta=n/(g_Yr)$ is static with quantised vorticity $n$ — a standard solution of the abelian limit, not a non-abelian one.

No generic non-abelian solution is known: the four Yang–Mills equations coupled to one modulus are not integrable in closed form, and the three Goldstone equations are the constraints that remove the flow. The full sector's $Z$ vortex is not claimed, and no gauge-invariant velocity is constructed — whether one exists, by a Wilson line or in a fixed gauge, is not attempted, and the finite-temperature free energy is not written.

## Five-Sentence Summary

1. The doublet's polar decomposition is exact and gives $4=1+3$: one modulus $\rho$, three directions in $U\in\mathrm{SU}(2)$, with the phase one of the three so that no separate phase factor exists.
2. The five fluid objects are the density $\rho^2$, the flow as a pure-gauge phase gradient, two coset orientation directions, four connection vorticities and the single-scalar equation of state with $w\in[-1,+1]$.
3. The equations are the modulus equation with the gauge quadratic form $\mathcal{A}^2$, three Goldstone equations, four Yang–Mills equations with the doublet's current, the Gauss constraint, and the phase equation as hypercharge continuity.
4. The flow shifts by a gradient under a gauge transformation, so after unitary gauge the physical fluid is one density with no independent velocity, and this $1+3$ coincidence is the sector's negative mark.
5. The exact vacuum, the homogeneous modulus and the abelian Nielsen–Olesen vortex with quantised $n$ are the solutions, while no generic non-abelian solution and no gauge-invariant velocity are claimed.

## One-Sentence Version

The doublet admits an exact $4=1+3$ polar chart — modulus, coset, phase — but because the phase and the two coset directions are precisely the Goldstones, the electroweak fluid is one-dimensional: a density, a single-scalar equation of state, four connection vorticities and a velocity that is pure gauge.

## What This Simplification Omits

- The introduction's placement of the article in the electroweak sector, the note on the corpus's symbol $\xi_{\mathrm{scl}}$ against the literature's $\phi$, the discussion of the phase count and the received convention, the checks list, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the polar decomposition with the phase-count warning; the flatness of $U$ and the eaten directions; the covariant derivative and the real/imaginary split of the bracket; the five-object table; the equation of state and its interval; the modulus equation with $\mathcal{A}^2$ and the orthogonal Goldstone equations; both Yang–Mills equations with the current; the divergence remarks; the Gauss law; the phase continuity; the gauge-shift argument and the unitary-gauge reduction; the strong-sector contrast; all three solutions including $p=-V(v)$ and the quantised vortex; and the non-claim about non-abelian solutions, the $Z$ vortex and a gauge-invariant velocity.
