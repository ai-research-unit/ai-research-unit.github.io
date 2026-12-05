# __The Truncated Fluid Above $M_{\mathrm{VR}}$: The Second-Order Flow and the Korteweg Stress the Tower Would Add__

----> <a href="../articles_physics_simplified/the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The truncated field equations](the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add.html) are two second-order systems and one first-order pair. What is that truncation in the fluid's variables, and what does the first excluded operator add to the flow?

**The answer.**

$$
\boxed{\;\underbrace{\partial\!\cdot\!j=0,\qquad \sum_{\imath}\varepsilon_{\imath}D_{\imath}F_{a,\imath\jmath}=g_{4}j_{a,\jmath}}_{\text{two derivatives, no gradient stress}}\qquad\text{against}\qquad \underbrace{\sigma_{\imath\jmath}=\frac{\kappa}{\Lambda^{2}}\bigl(\partial_{\imath}\partial_{\jmath}\rho-\delta_{\imath\jmath}\partial^{2}\rho\bigr)}_{\text{the Korteweg stress the tower adds}}\;}
$$

The truncated fluid is a second-order fluid in the strict sense: its equations carry two derivatives of the fields and no more, so no stress is built from gradients of the density. The first excluded operator supplies exactly such a stress, and it is the fluid's Korteweg term — the stress a real liquid has at a vapour interface, here derived rather than postulated.

The article's structural claim, stated first because everything else depends on it. In this chart the fluid's gradient expansion and the operator's derivative count are **the same expansion**. The chart $\Xi\mapsto(\rho_{k},U_{\mathrm{frm}})$ is an exact algebraic reparametrisation, so a derivative of a field is a derivative of a fluid variable; a fluid term with two gradients of the density is therefore a field operator with two more derivatives, and the truncation is a truncation of the fluid's gradient expansion in the ordinary hydrodynamic sense.

Why that is unusual and worth a sentence. In an ordinary fluid the gradient expansion is a derivative expansion over a mean free path, and it is unrelated to the Lagrangian's operator content: Navier–Stokes is first order in gradients and the underlying theory is renormalisable at any order in the same counting. Here the two coincide because the fluid variables are the fields, and that coincidence is why the derivative cut can be read as a statement about the fluid at all. The coincidence is a property of an exact chart and holds for any rung; [Ostrogradsky](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html) §*The Cut in the Fluid Variables* states it once and for all, and what this article supplies is the corner where it lands and the stress's coefficient.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen real scalars, fifteen massless connections. The truncation's error is $(E/\Lambda)$ at dimension five and $(E/\Lambda)^{2}$ at dimension six; both are [the truncated action](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html)'s and neither is re-derived.

**Position.** Third article of this series: [the action](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html) grades the rows, [the equations](the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add.html) count the orders, and this one reads both in flow variables.

## The Truncated Fluid, Written Out

The two equations, in the chart's variables.

$$
\sum_{\imath}\varepsilon_{\imath}\partial_{\imath}\partial_{\imath}\rho_{k}
=-\tfrac12\frac{\partial V}{\partial\rho_{k}}
+2\sum_{l\ne k}\bigl(\rho_{k}-\rho_{l}\bigr)\sum_{\imath}\varepsilon_{\imath}\bigl|\Omega_{\imath,kl}\bigr|^{2},
\qquad
\sum_{\imath}\varepsilon_{\imath}D_{\imath}j_{a,\imath}=0 .
$$

The first is the label's equation, second order in $\rho_{k}$; the second is the current's covariant conservation, first order in $j$ and therefore second order in the connection. Neither contains a third derivative, and neither contains a derivative of the pressure.

The three terms of the label's equation are the fluid's three objects, and the correspondence is exact.

| term | fluid reading | derivative order |
|---|---|---|
| $\partial^{2}\rho_{k}$ | the density's inertia | $2$ |
| $-\tfrac12\partial V/\partial\rho_{k}$ | the label's pressure force | $0$ in derivatives |
| $2(\rho_{k}-\rho_{l})|\Omega_{kl}|^{2}$ | the centrifugal drive of the frame's rotation | $0$ in derivatives |

The second row is the statement that the fluid is barotropic: the pressure force is a gradient in the label coordinates and carries no derivative at all. The third row is the statement that the flow can stratify: a rotating frame pushes labels apart where they differ.

The pressure itself, and its one derivative-free definition.

$$
p_{k}=\frac{\partial V}{\partial\rho_{k}},
\qquad
c_{s}^{2}\Big|_{k}=\tfrac12\frac{\partial^{2}V}{\partial\rho_{k}^{2}},
$$

so the equation of state is a function of the labels alone and the sound speed is its derivative. A fluid whose pressure has no gradients in it has no surface tension, and that is the truncated fluid's defining property.

## The Gradient Stress the Tower Adds

The tower's first scalar entry with two gradients of the density, in flow variables, is a stress.

$$
\frac{1}{\Lambda^{2}}\operatorname{tr}\bigl(D_{\imath}D_{\jmath}\Xi\bigr)^{\dagger}\bigl(D^{\imath}D^{\jmath}\Xi\bigr)
\quad\longrightarrow\quad
\sigma_{\imath\jmath}=\frac{\kappa}{\Lambda^{2}}\Bigl(\partial_{\imath}\partial_{\jmath}\rho-\delta_{\imath\jmath}\,\partial^{2}\rho\Bigr),
$$

which is the Korteweg form: a traceless-in-the-fluid-frame stress built from two gradients of the density, with a coefficient of dimension minus two. It is the stress a liquid carries at an interface, where the density varies rapidly, and it is the reason a liquid has a surface tension at all.

Three properties of that identification, and each is worth stating.

It is the first entry of the tower the fluid can feel, and the corner's four examples cannot be felt at all. The Pauli term and $\bar\xi\xi\operatorname{tr}\Xi^{2}$ touch the fermions, $(\bar\xi\xi)^{2}$ touches the potential's shape through the fermion determinant, and $\operatorname{tr}F^{3}$ touches the vorticity at third order; only a two-gradient operator changes the label's equation as a fluid equation — and [the corner](../articles_internal/archives/Approximations/the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html)'s list is illustrative, so the two-gradient scalar is the tower's entry the corner does not print.

Its coefficient is $1/\Lambda^{2}$, so the stress is small where the density varies slowly. For a variation of scale $L$ the stress is $\kappa\rho/(\Lambda^{2}L^{2})$ against a pressure $\sim\rho m^{2}$, **so the ratio is $1/(\Lambda L)^{2}$** — the fluid's own version of the truncation's error.

It is not the fluid's gradient expansion of a kinetic theory. A Navier–Stokes stress is first order in the velocity's gradient and comes from a mean free path; this one is second order in the density's gradient and comes from an operator's dimension. The two are the same expansion here only because the chart's variables are the fields, and a reader who imports the kinetic-theory intuition will get the order wrong.

What the tower would do to the two equations, term by term.

| operator | in flow variables | the equation it changes | order added |
|---|---|---|---|
| two-gradient scalar | Korteweg stress | the label's, by a third derivative of $\rho$ | $+2$ |
| two-gradient gauge | a gradient stress on the vorticity | the Euler equation | $+2$ |
| $\operatorname{tr}F^{3}$ | a cubic vorticity term | the Euler equation, to third order | $+3$ |
| four-fermion | a contact pressure | the equation of state | $0$ |

The first two rows are the ones that matter for a fluid, and both are second-order stresses of the Korteweg type. **The third is the ghost**, and it appears here as a third-order term in the vorticity's equation — the fluid's face of the same disease.

## Why the Truncation Is What Makes the Fluid Well Posed

The stability statement, in fluid language.

A Korteweg stress makes the label's equation fourth order, since the stress carries two derivatives and enters the equation's divergence. A fourth-order equation needs four data per label and has a mode with negative energy, which in fluid language is a growing short-wavelength mode: **a gradient instability.**

That instability has a name in hydrodynamics and it is not a pathology of this model. A fluid with a Korteweg stress is unstable at wavelengths shorter than $1/\Lambda$ unless the coefficient's sign is chosen and a stabilising term of the same order is added. The truncation removes the whole question by removing the term, and that is the fluid's version of [the field equations article's](the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add.html) Ostrogradsky statement.

The two statements are one statement and the corpus should say it once. A fourth-order equation is the ghost; a growing short-wavelength mode is the ghost's dispersion; a Korteweg stress with the wrong sign is the ghost's coefficient. Three descriptions of one absence, and the cut is what makes all three absent.

**The objection.** *A fluid without surface tension is a fluid without interfaces, so the truncation has deleted a physical effect.* It has deleted an effect whose size is $1/(\Lambda L)^{2}$, and at the phase's scales that is smaller than the truncation's own error. A reader who wants interfaces must go below $M_{\mathrm{VR}}$, where the condensate's stratification supplies a length scale — and there [the parent's](su4-fluid-equations-from-the-primordial-action.html) four pressures and three sound speeds are the interface's thermodynamics.

## The Two Expansions, Kept Apart

The article's closing distinction, because it is the one most easily lost.

| expansion | parameter | what it counts | where it is used |
|---|---|---|---|
| the operator truncation | $E/\Lambda$ | derivatives of the fields, hence of the chart's variables | this category |
| the fluid's gradient expansion | $\ell/L$ | derivatives of the fluid variables over a mean free path | nowhere above $M_{\mathrm{VR}}$ |
| the adiabatic corner | $\partial^{2}A/(\partial S)^{2}$ | the amplitude's variation against the phase's | the adiabatic corner of this corpus |

All three count derivatives and only the first two can coincide. The truncation and the chart's gradient expansion coincide because the chart is exact; the corner's does not, because the corner's expansion is over the amplitude's variation and not over the operator content.

So a statement like "the fluid is second order" has three possible meanings, and this article's is the first: two derivatives of the fields, no Korteweg stress, no ghost. The other two are different claims and are true in different places.

## Checks

1. The label's equation is second order in $\rho_{k}$, and the pressure term carries no derivative.
2. The Korteweg stress $\kappa(\partial_{\imath}\partial_{\jmath}\rho-\delta_{\imath\jmath}\partial^{2}\rho)$ carries two derivatives and has a coefficient of dimension minus two.
3. The stress-to-pressure ratio is $1/(\Lambda L)^{2}$ for a variation of scale $L$.
4. A fourth-order label equation needs four initial data per label; the truncated one needs two.
5. The corner's four illustrative entries give a third-order vorticity term and a contact pressure; the Korteweg stresses are the tower's scalar and gauge two-gradient entries, which the corner's list does not print.
6. $\operatorname{tr}F^{3}$ is third order and appears as a cubic term in the vorticity's equation.
7. The chart is an exact reparametrisation, so a derivative count in the fields is a derivative count in $(\rho_{k},U_{\mathrm{frm}})$.
8. The truncated fluid has no surface tension because its pressure depends on the labels alone.

## Summary

The truncated fluid carries two derivatives of the fields and no gradient stress, so it is a second-order fluid in the strict sense: its pressure depends on the labels alone and it has no surface tension.

The first excluded operator adds a Korteweg stress, a two-gradient stress with coefficient $1/\Lambda^{2}$; in fluid language that stress makes the label's equation fourth order and produces a short-wavelength instability of exactly the Ostrogradsky kind.

So the truncation is what makes the fluid well posed, and the three descriptions — fourth-order equation, growing mode, Korteweg stress — are one absence seen three ways. The two gradient expansions coincide here because the chart is exact, and they should still be named separately, since the adiabatic corner's does not.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\rho_{k}$, $p_{k}$ | the label densities and the label pressures $\partial V/\partial\rho_{k}$ |
| Korteweg stress | a stress built from two gradients of the density, $\kappa(\partial_{\imath}\partial_{\jmath}\rho-\delta_{\imath\jmath}\partial^{2}\rho)$ |
| $\kappa/\Lambda^{2}$ | its coefficient, of dimension minus two |
| second-order fluid | here: equations with two derivatives of the fields and no gradient stress |
| $\ell/L$ | the kinetic-theory gradient parameter, which is not the truncation's |

## Further Reading

- [The Truncated Field Equations Above $M_{\mathrm{VR}}$](the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add.html). The orders this article reads in flow variables.
- [The Truncated Action Above $M_{\mathrm{VR}}$](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html). The ceiling and the three kinds of absence.
- [The $\mathrm{SU}(4)$ Fluid Equations](su4-fluid-equations-from-the-primordial-action.html). The exact chart this article truncates.
- [Ostrogradsky, or Why No Rung Goes Past Two Derivatives](ostrogradsky-or-why-no-rung-goes-past-two-derivatives.html). The theorem in field variables.
- [Causal Dissipative Fluid Physics](causal-dissipative-fluid-physics-in-biquaternionic-form.html). Where a gradient stress is the physics rather than an error.
