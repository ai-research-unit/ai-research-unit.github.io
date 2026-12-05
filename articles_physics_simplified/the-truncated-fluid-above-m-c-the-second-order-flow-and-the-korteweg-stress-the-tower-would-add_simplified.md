# __The Truncated Fluid Above $M_{\mathrm{VR}}$: The Second-Order Flow and the Korteweg Stress the Tower Would Add (simplified)__

----> <a href="../articles_physics/the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The truncated fluid is a second-order fluid in the strict sense — its equations carry two derivatives of the fields and no more, so no stress is built from gradients of the density — and the first excluded operator supplies exactly such a stress, the Korteweg term; and in this chart the fluid's gradient expansion and the operator's derivative count are the same expansion, because the chart $\Xi\mapsto(\rho_k,U_{\mathrm{frm}})$ is an exact algebraic reparametrisation, so a derivative of a field is a derivative of a fluid variable.

$$
\underbrace{\partial\!\cdot\!j=0,\qquad \sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_4j_{a,\jmath}}_{\text{two derivatives, no gradient stress}}\qquad\text{against}\qquad \underbrace{\sigma_{\imath\jmath}=\frac{\kappa}{\Lambda^2}\bigl(\partial_{\imath}\partial_{\jmath}\rho-\delta_{\imath\jmath}\partial^2\rho\bigr)}_{\text{the Korteweg stress the tower adds}}
$$

That coincidence is why the derivative cut can be read as a statement about the fluid at all: in an ordinary fluid the gradient expansion is over a mean free path and is unrelated to the Lagrangian's operator content — Navier–Stokes is first order in gradients while the underlying theory is renormalisable at any order in the same counting — but here the fluid variables are the fields. That holds for any exact chart, not this one; [Ostrogradsky](ostrogradsky-or-why-no-rung-goes-past-two-derivatives_simplified.html) states it once, and this article supplies the corner and the coefficient.

## The Load-Bearing Ideas

### 1. The truncated fluid, written out

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\rho_k=-\tfrac12\frac{\partial V}{\partial\rho_k}+2\sum_{l\ne k}\bigl(\rho_k-\rho_l\bigr)\sum_{\imath}\varepsilon_{\imath}\bigl|\Omega_{\imath,kl}\bigr|^2,\qquad \sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0,
$$

the first being the label's equation, second order in $\rho_k$ (the label densities), and the second the current's covariant conservation, first order in $j$ and therefore second order in the connection $\Omega$ — neither containing a third derivative, and neither containing a derivative of the pressure.

| term | fluid reading | derivative order |
|---|---|---|
| $\partial^2\rho_k$ | the density's inertia | $2$ |
| $-\tfrac12\partial V/\partial\rho_k$ | the label's pressure force | $0$ in derivatives |
| $2(\rho_k-\rho_l)\lVert\Omega_{kl}\rVert^2$ | the centrifugal drive of the frame's rotation | $0$ in derivatives |

The second row is the statement that the fluid is barotropic: the pressure force is a gradient in the label coordinates and carries no derivative at all; the third is the statement that the flow can stratify, since a rotating frame pushes labels apart where they differ. The pressure and sound speed are

$$
p_k=\frac{\partial V}{\partial\rho_k},\qquad c_s^2\Big|_k=\tfrac12\frac{\partial^2V}{\partial\rho_k^2},
$$

so the equation of state is a function of the labels alone — and a fluid whose pressure has no gradients in it has no surface tension, which is the truncated fluid's defining property.

### 2. The gradient stress the tower adds

$$
\frac{1}{\Lambda^2}\operatorname{tr}\bigl(D_{\imath}D_{\jmath}\Xi\bigr)^{\dagger}\bigl(D^{\imath}D^{\jmath}\Xi\bigr)\quad\longrightarrow\quad \sigma_{\imath\jmath}=\frac{\kappa}{\Lambda^2}\Bigl(\partial_{\imath}\partial_{\jmath}\rho-\delta_{\imath\jmath}\,\partial^2\rho\Bigr),
$$

which is the Korteweg form: a traceless-in-the-fluid-frame stress built from two gradients of the density, with a coefficient of dimension minus two — the stress a liquid carries at an interface, where the density varies rapidly, and the reason a liquid has a surface tension at all.

Three properties are worth stating. It is the first entry of the tower the fluid can feel, and the corner's four examples cannot be felt at all: the Pauli term and $\bar\xi\xi\operatorname{tr}\Xi^2$ touch the fermions, $(\bar\xi\xi)^2$ touches the potential's shape through the fermion determinant, and $\operatorname{tr}F^3$ touches the vorticity at third order — only a two-gradient operator changes the label's equation as a fluid equation, and the corner's list is illustrative, so the two-gradient scalar is the tower's entry the corner does not print. Its coefficient is $1/\Lambda^2$, so the stress is small where the density varies slowly: for a variation of scale $L$ the stress is $\kappa\rho/(\Lambda^2L^2)$ against a pressure $\sim\rho m^2$, a ratio $1/(\Lambda L)^2$ — the fluid's own version of the truncation's error. And it is not the fluid's gradient expansion of a kinetic theory: a Navier–Stokes stress is first order in the velocity's gradient and comes from a mean free path, while this one is second order in the density's gradient and comes from an operator's dimension.

| operator | in flow variables | the equation it changes | order added |
|---|---|---|---|
| two-gradient scalar | Korteweg stress | the label's, by a third derivative of $\rho$ | $+2$ |
| two-gradient gauge | a gradient stress on the vorticity | the Euler equation | $+2$ |
| $\operatorname{tr}F^3$ | a cubic vorticity term | the Euler equation, to third order | $+3$ |
| four-fermion | a contact pressure | the equation of state | $0$ |

The first two rows are the ones that matter for a fluid, both second-order stresses of the Korteweg type; the third is the ghost, appearing here as a third-order term in the vorticity's equation — the fluid's face of the same disease.

### 3. Why the truncation is what makes the fluid well posed

A Korteweg stress makes the label's equation fourth order, since the stress carries two derivatives and enters the equation's divergence; a fourth-order equation needs four data per label and has a mode with negative energy, which in fluid language is a growing short-wavelength mode: a gradient instability. That instability has a name in hydrodynamics and is not a pathology of this model: a fluid with a Korteweg stress is unstable at wavelengths shorter than $1/\Lambda$ unless the coefficient's sign is chosen and a stabilising term of the same order is added — and the truncation removes the whole question by removing the term, which is the fluid's version of the field equations' Ostrogradsky statement.

The two statements are one statement: a fourth-order equation is the ghost, a growing short-wavelength mode is the ghost's dispersion, a Korteweg stress with the wrong sign is the ghost's coefficient — three descriptions of one absence, and the cut is what makes all three absent. The objection that a fluid without surface tension is a fluid without interfaces is answered by the deleted effect's size being $1/(\Lambda L)^2$, smaller than the truncation's own error at the phase's scales; a reader who wants interfaces must go below $M_{\mathrm{VR}}$, where the condensate's stratification supplies a length scale and the parent's four pressures and three sound speeds are the interface's thermodynamics.

### 4. The two expansions, kept apart

| expansion | parameter | what it counts | where it is used |
|---|---|---|---|
| the operator truncation | $E/\Lambda$ | derivatives of the fields, hence of the chart's variables | this category |
| the fluid's gradient expansion | $\ell/L$ | derivatives of the fluid variables over a mean free path | nowhere above $M_{\mathrm{VR}}$ |
| the adiabatic corner | $\partial^2A/(\partial S)^2$ | the amplitude's variation against the phase's | the adiabatic corner of this corpus |

All three count derivatives and only the first two can coincide — the truncation and the chart's gradient expansion coincide because the chart is exact, while the corner's does not, because its expansion is over the amplitude's variation and not over the operator content. So a statement like "the fluid is second order" has three possible meanings, and this article's is the first: two derivatives of the fields, no Korteweg stress, no ghost.

## Five-Sentence Summary

1. The label equation and the covariant conservation law carry two derivatives each, with the pressure force and the centrifugal drive carrying none, so the fluid is barotropic and has no surface tension.
2. The first excluded two-gradient scalar becomes a Korteweg stress of size $1/(\Lambda L)^2$ relative to the pressure, the only tower entry a fluid can feel.
3. Other tower entries touch the fermions, the potential's shape or the vorticity at third order, the last being the ghost's fluid face.
4. A Korteweg stress would make the label equation fourth order and give a growing short-wavelength mode, so the truncation is what makes the flow well posed, the same absence as Ostrogradsky's ghost.
5. The operator truncation, the fluid's gradient expansion and the adiabatic corner all count derivatives, and only the first two coincide here.

## One-Sentence Version

The truncated flow is second order with a gradient-free pressure, and the tower's first felt operator would add a Korteweg stress that the ceiling removes along with the fourth-order instability it brings.

## What This Simplification Omits

- The checks list, the summary, the notation table and further reading; the position paragraph; the intro's restatement of the chart-exactness point in a second form.

Kept: the boxed contrast; the chart-exactness argument and the Navier–Stokes comparison; both truncated equations; the three-term table; $p_k$ and the half-Hessian speed; the Korteweg display; the interface reading; all three properties with the $1/(\Lambda L)^2$ ratio; the four-row tower table with $+2$, $+2$, $+3$, $0$; the fourth-order and gradient-instability chain; the three-descriptions-of-one-absence remark; the $1/(\Lambda L)^2$ objection answer and the below-$M_{\mathrm{VR}}$ alternative; and the three-expansion table with the three meanings of "second order".
