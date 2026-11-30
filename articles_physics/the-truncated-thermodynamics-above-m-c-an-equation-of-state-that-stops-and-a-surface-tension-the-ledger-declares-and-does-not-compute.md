# __The Truncated Thermodynamics Above $M_{\mathrm{VR}}$: An Equation of State That Stops and a Surface Tension the Ledger Declares and Does Not Compute__

----> <a href="../articles_physics_simplified/the-truncated-thermodynamics-above-m-c-an-equation-of-state-that-stops-and-a-surface-tension-the-ledger-declares-and-does-not-compute_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The derivative cut](the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html) keeps every operator of dimension four or below and refuses the rest. **What is that cut in the thermodynamic variables, what does the first excluded operator do to the equation of state, and which thermal coefficient does the ledger therefore not supply?**

**The answer.**

$$
\boxed{\;p(\rho)=p_{4}(\rho)\ \text{a polynomial, stopping at }\rho^{4};\qquad \Delta p=\sigma_{\mathrm{srf}}\,\mathcal{K},\quad \sigma_{\mathrm{srf}}=\int\!\mathrm{d}n\,\kappa\bigl(\partial_{n}\rho\bigr)^{2};\qquad \kappa\ \text{declared, not computed}.\;}
$$

**Two statements, one structural and one a refusal.** The **bulk equation of state is a polynomial that stops**, because a truncated Lagrangian in the fields is a truncated potential in the densities and the density is a function of the fields. **The interface term is the first operator above the cut**, and it is a total derivative in the bulk and a surface tension at a wall, so the cut's own exclusion produces a capillary coefficient the ledger never fixes.

**The article's thesis.** This is the one corner where the closure's third test, integrability, is automatic and where the fluid's gradient expansion and the operator's derivative count are the same expansion. **The price is that the equation of state's accuracy is the cut's accuracy**, and the cut's scale $\Lambda$ is not a parameter of the phase — so the thermal error bar is the truncation's unnamed scale wearing a temperature.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, truncation at dimension four, four scalar couplings, one gauge coupling. **The neglected terms are $(E/\Lambda)$ at dimension five and $(E/\Lambda)^{2}$ at dimension six**, and $\Lambda$ is only bounded below.

**Position.** Fifth article above VR: [the truncated action](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html) writes the ledger, [the field equations](the-truncated-field-equations-above-m-c-two-second-order-systems-one-first-order-pair-and-the-ghost-the-tower-would-add.html) count the orders, [the fluid](the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add.html) reads the flow, and this one reads the state.

## A Polynomial Equation of State

**Why it stops, in one sentence and in one display.**

$$
V(\rho)=\mu_{\Xi}\sum_{k}\rho_{k}^{2}+\mu_{s}\Bigl(\sum_{k}\rho_{k}\Bigr)^{2}+\lambda_{1}\sum_{k}\rho_{k}^{4}+\dots+\lambda_{4}\Bigl(\sum_{k}\rho_{k}\Bigr)^{4},
\qquad
p=\sum_{k}\rho_{k}\frac{\partial V}{\partial\rho_{k}}-V .
$$

**Every term of the cut is a monomial of degree at most four in the fields**, and the label densities are quadratic in the fields, so the pressure is a polynomial of degree at most four in $\rho$ with **no term beyond it**. **The equation of state is therefore finite, closed and exact for the truncated theory**, which is a stronger statement than any fitted equation of state can make.

**The sound speed follows by two derivatives and is a polynomial too.**

$$
c_{s}^{2}=\frac{\partial p}{\partial\varepsilon}=\frac{p'(\rho)}{\varepsilon'(\rho)},\qquad \varepsilon=V\ \text{(cold)},
$$

**so the whole thermodynamic response of the corner is a finite algebraic object.** Nothing in it is an integral, a fit or a table.

**Integrability is the test this corner passes best.** A fitted equation of state violates "one potential per proper volume" generically; **here the potential is the Lagrangian's own $V$**, so the Euler, Gibbs–Duhem and Maxwell relations are one polynomial's calculus.

## The Capillary Term the Cut Excludes

**The first operator above dimension four is a two-gradient scalar, and its pressure is a divergence.**

$$
\mathcal{L}_{5}=\frac{\kappa}{\Lambda^{2}}\bigl(\partial_{\imath}\rho\bigr)\bigl(\partial^{\imath}\rho\bigr)
\ \Longrightarrow\
p_{5}=\frac{\kappa}{\Lambda^{2}}\Bigl(\bigl(\partial\rho\bigr)^{2}-2\rho\,\partial^{2}\rho\Bigr),
$$

**and the second term is a total derivative in a homogeneous state.** So the excluded operator changes the pressure **at a boundary** and not in the bulk — which is exactly [the truncated fluid](the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add.html)'s Korteweg stress read as a thermodynamic statement.

**The surface tension is its integral across the interface.**

$$
\sigma_{\mathrm{srf}}=\frac{\kappa}{\Lambda^{2}}\int\!\mathrm{d}n\,\bigl(\partial_{n}\rho\bigr)^{2},
$$

**which is finite, positive for $\kappa>0$, and proportional to the one coefficient the ledger declares without computing.** **So the corner can say "there is a surface tension" and cannot say "it is this large"** — and that is a stronger statement than the fluid article can make, because the fluid article has the stress and not the coefficient.

**The bulk equation of state is untouched by the capillary term**, which is the reason a gas of this phase can be described by $p(\rho)$ alone at leading order and needs a second coefficient only at a wall.

## Their Solutions

**Three states, and the third is where $\Lambda$ enters.**

**A homogeneous state.** $p=p_{4}(\rho)$, $c_{s}^{2}=p_{4}'/\varepsilon'$, both polynomials. **Exact for the truncated theory**, with no $\Lambda$ in the answer at all.

**An interface.** $\Delta p=\sigma_{\mathrm{srf}}\mathcal{K}$ with $\sigma_{\mathrm{srf}}\propto\kappa/\Lambda^{2}$, so **the pressure jump carries the truncated scale explicitly** — the one place a thermodynamic observable is proportional to $1/\Lambda^{2}$.

**A state at the cut's own energy.** Here the expansion parameter is $(E/\Lambda)^{2}$, and **$\Lambda$ is not named by the phase**, so the corner can compute the answer and cannot state the error. **A thermal quantity inherits the truncation's ignorance exactly**: the same unnamed scale appears in the equation of state's correction and in the entropy's.

## Checks

1. A monomial of degree $\le4$ in the fields is a monomial of degree $\le4$ in the label densities, so $p_{4}$ stops at $\rho^{4}$.
2. $\sum_{k}\rho_{k}\partial V/\partial\rho_{k}-V$ is the Euler relation and is exact for a homogeneous $V$.
3. $(\partial\rho)^{2}-2\rho\partial^{2}\rho$ integrates to a boundary term plus $-(\partial\rho)^{2}$, so the bulk pressure is unchanged.
4. $\sigma_{\mathrm{srf}}\propto\kappa/\Lambda^{2}$ and is positive for $\kappa>0$.
5. $c_{s}^{2}=p'/\varepsilon'$ is a ratio of polynomials, hence algebraic.
6. The neglected terms are $(E/\Lambda)$ at dimension five and $(E/\Lambda)^{2}$ at dimension six.

## Summary

**The truncated theory's equation of state is a polynomial that stops**, which makes integrability automatic and the sound speed algebraic. **The first excluded operator is a capillary term**: a total derivative in the bulk and a surface tension at a wall, proportional to $\kappa/\Lambda^{2}$.

**The cut therefore buys a closed equation of state at the price of an uncomputed capillary coefficient and an unnamed scale.** In thermodynamic variables that price is exact: the bulk is finite and exact, the interface is proportional to $1/\Lambda^{2}$, and the error bar is the truncation's.

## Summary of Notation

| symbol | meaning |
|---|---|
| $p_{4}(\rho)$ | the bulk pressure, a polynomial of degree four in the labels |
| $\kappa$ | the dimension-six coefficient the ledger declares and does not compute |
| $\sigma_{\mathrm{srf}}$ | the surface tension, $\propto\kappa/\Lambda^{2}$ |
| $\Lambda$ | the cut's scale, bounded below and not named by the phase |

## Further Reading

- [The Truncated Action Above $M_{\mathrm{VR}}$](the-truncated-action-above-m-c-eleven-rows-as-a-ceiling-four-operators-above-it-and-three-kinds-of-absence.html). The ledger this equation of state differentiates.
- [The Truncated Fluid Above $M_{\mathrm{VR}}$](the-truncated-fluid-above-m-c-the-second-order-flow-and-the-korteweg-stress-the-tower-would-add.html). The same term as a stress.
- [The Derivative Cut Above $M_{\mathrm{VR}}$](the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html). The scale the phase does not name.
