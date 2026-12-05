# __The Tree-Level Thermodynamics Above $M_{\mathrm{VR}}$: A Gas That Is Exact and Four Corrections That Are Not Rows__

----> <a href="../articles_physics_simplified/the-tree-level-thermodynamics-above-m-c-a-gas-that-is-exact-and-four-corrections-that-are-not-rows_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The tree-level action](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html) deletes no row and adds no vertex. What is exact in its thermal state, what does the sixteen-mass spectrum do to the equation of state, and where does the $\alpha_{4}/\pi$ error enter a thermodynamic quantity?

**The answer.**

$$
\boxed{\;F(T)=T\sum_{i}\int\!\frac{\mathrm{d}^{3}p}{(2\pi)^{3}}\ln\!\bigl(1\mp e^{-\beta\omega_{i}}\bigr),\qquad \frac{F}{V}=-p,\qquad p=\sum_{i}p_{i}(T,m_{i}),\qquad m_{15}=\mu_{\Xi},\quad m_{\mathrm{tr}}=\sqrt{\mu_{\Xi}+4\mu_{s}}.\;}
$$

Three statements, and the first is the corner's whole thermal content. The free energy is a sum of free gases, one per tree mass, because no interaction correction to the occupation exists at this order — the first such correction is the $\alpha_{4}/\pi$ the corner quotes. The equation of state is the two-mass gas's: fifteen modes at $\mu_{\Xi}$ and one at $\sqrt{\mu_{\Xi}+4\mu_{s}}$. **The error is $\alpha_{4}/\pi$**, and it enters a thermodynamic quantity only through the four corrections the corner names and refuses.

**The article's thesis.** At tree level the closure is not approximate, it is **exact for the wrong theory**: the state is a gas of the tree spectrum, and every interaction effect — the running, the one-loop potential, the anomaly, the zero-point sum — is a non-row the corner declines. The thermodynamics is therefore the place where that refusal is most visible, because the zero-point sum is precisely the $T=0$ part of the free energy.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, sixteen tree masses, eight massless Weyl fields, sixty-two components. **The expansion parameter is $\alpha_{4}/\pi$**, $1.85\%$ at $M_X$ and $0.53\%$ at $M_{P}$.

**Position.** Third article above VR: [the action](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html) fixes the spectrum, [the field equations](the-tree-level-field-equations-above-m-c-one-sourced-system-and-four-families-that-are-exact.html) fix the equations, [the fluid](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html) reads the chart, and this one reads the state.

## The Free Energy of the Corner

One product, because a tree diagram is one line.

$$
\ln Z=-\sum_{i}\frac{V}{2}\int\!\frac{\mathrm{d}^{3}p}{(2\pi)^{3}}\,\beta\omega_{i}-V\sum_{i}\int\!\frac{\mathrm{d}^{3}p}{(2\pi)^{3}}\ln\!\bigl(1\mp e^{-\beta\omega_{i}}\bigr).
$$

The first term is the zero-point sum and the corner refuses it, which is [the action article](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html)'s "no vacuum energy" stated in the partition function. **The second term is the gas**, and it is the corner's whole state: no vertex corrects an occupation at this order.

The display's sign is the corpus's convention, and it is worth naming because a reader will trip on it. The boxed $F$ is a density, and it is negative: $F/V=-p$. That is not a slip in the logarithm. At vanishing chemical potential the Helmholtz free energy *is* the grand potential, and the corpus declares the identification in [the free-energy functional](the-free-energy-functional-at-finite-temperature.html): $\Omega_\beta=-p_{\mathrm{th}}V_0=\Gamma_\beta[\varrho_*]$. So $p=-\partial F/\partial V$ holds with $F=-pV$, the sign is the Legendre transform's, and $s=\partial p/\partial T$ below is $s=-\partial^{2}F/\partial T\partial V$ written on the positive object.

And the corner's free energy has no $T=0$ piece at all. That is not a shortcut but the model's statement: the phase's vacuum energy is not computed anywhere, and a thermal calculation that begins at $T^{4}$ is the honest one. A reader who supplies the zero-point sum by hand has added the term the ledger declines.

The pressure is a sum of one-dimensional integrals and the thermodynamics is otherwise standard. $s=\partial p/\partial T$, $\varepsilon_{\mathrm{den}}=T\partial p/\partial T-p$, and the trace

$$
\varepsilon_{\mathrm{den}}-3p=\sum_{i}\frac{m_{i}^{2}}{2\pi^{2}}\int\!\mathrm{d}p\,\frac{p^{2}}{\omega_{i}}f_{i}\ \longrightarrow\ \text{the mass terms' contribution alone},\qquad f_{i}=\bigl(e^{\beta\omega_{i}}\mp1\bigr)^{-1},
$$

which is the same sentence as the fluid slot's: the trace is filled by masses, and the tree spectrum gives fifteen equal masses and one different.

## The Two-Mass Gas

The spectrum's $15+1$ split is the equation of state's only structure.

At $T\gg M_X$ every mode is relativistic and

$$
p=\frac{\varepsilon_{\mathrm{den}}}{3},\qquad \varepsilon_{\mathrm{den}}=\frac{\pi^{2}}{30}g_{*}T^{4},\qquad g_{*}=30+16+\tfrac78\cdot16=60 .
$$

At $T\sim M_X$ the split matters: fifteen modes at $\mu_{\Xi}$ and one at $\sqrt{\mu_{\Xi}+4\mu_{s}}$ decouple at different temperatures, so the equation of state has a **two-step crossover** and not one. That is the thermodynamic shadow of the mass matrix's block structure, and it is the only place the corner's spectrum is visible in a thermal quantity.

At $T\lesssim M_{\mathrm{VR}}$ the band stops: below $M_{\mathrm{VR}}$ the group breaks and the spectrum is not this one. The corner's equation of state therefore lives on a bounded interval of $T$, and its two ends are the relativistic line and the crossover.

## Four Corrections That Are Not Rows

Each is named with its size, and none is a line of the Lagrangian.

| correction | what it changes | size |
|---|---|---|
| the running of $\alpha_{4}$ | the vertex, hence the $\alpha_{4}/\pi$ error itself | $b_{0}=\tfrac{34}{3}$ |
| the one-loop potential | $V$, hence every $\pi_{k}$ | $O(\alpha_{4})$ |
| the trace anomaly | the trace, which is otherwise the masses' | $O(\alpha_{4})$ |
| the zero-point sum | the $T=0$ free energy | refused, not small |

The first three shift terms the closure already has: a running coupling shifts a coefficient, a one-loop potential shifts $V$ and therefore the pressure, and an anomaly adds to a trace that the masses already fill. The fourth adds a term the closure does not have, which is why the corner's refusal of vacuum energy is the one that changes the shape of $F$ and not only its value.

The error's entry point is therefore precise. A thermodynamic quantity computed here is exact for the tree gas and corrected at order $\alpha_{4}/\pi$ by the first three rows; the fourth is not a correction but an absent term, and no power of $\alpha_{4}$ recovers it.

## Checks

1. At the corner's order no vertex corrects an occupation, so $\ln Z$ is a product of free gases.
2. $g_{*}=30+16+\tfrac78\cdot16=60$, and $62-60=2$.
3. $\varepsilon_{\mathrm{den}}=T\partial p/\partial T-p$ with $p\propto T^{4}$ returns $\varepsilon_{\mathrm{den}}=3p$.
4. The trace vanishes for massless modes and is positive for massive ones, fifteen at $\mu_{\Xi}$ and one at $\sqrt{\mu_{\Xi}+4\mu_{s}}$.
5. $\alpha_{4}/\pi=0.058/\pi=1.85\%$ at $M_X$ and $0.53\%$ at $M_{P}$.
6. The zero-point sum is the $T=0$ part of $\ln Z$ and the corner refuses it, so $F$ begins at $T^{4}$.

## Summary

The tree-level thermal state is a gas of the tree spectrum, exact at the corner's order, because no interaction correction to an occupation exists there. Its equation of state is the two-mass gas's — relativistic at high $T$, a two-step crossover at $T\sim M_X$ — and its trace is filled by the masses alone.

Three of the four corrections the corner declines would shift terms the closure already carries; the fourth, the zero-point sum, would add a term it does not have. That asymmetry is the corner's thermodynamic signature: the tree gas is exact, and its vacuum is not computed.

## Summary of Notation

| symbol | meaning |
|---|---|
| $m_{15}=\mu_{\Xi}$, $m_{\mathrm{tr}}=\sqrt{\mu_{\Xi}+4\mu_{s}}$ | the tree spectrum's two masses |
| $g_{*}=60$ | the thermal weight against $62$ components |
| $\alpha_{4}/\pi$ | the corner's error, $1.85\%$ at $M_X$ |
| zero-point sum | the $T=0$ term of $\ln Z$, refused by the ledger |

## Further Reading

- [The Tree-Level Action Above $M_{\mathrm{VR}}$](the-tree-level-action-above-m-c-eleven-rows-at-loop-order-zero-and-the-sixteen-tree-masses.html). The spectrum whose gas this is.
- [The Tree-Level Fluid Above $M_{\mathrm{VR}}$](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html). The same corner in flow variables.
- [The Mean-Field Fluid Above $M_{\mathrm{VR}}$](the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.html). The gas written out, with the trace identity.
- [The Derivative Cut Above $M_{\mathrm{VR}}$](../articles_internal/archives/Approximations/the-derivative-cut-above-m-c-eleven-rows-as-the-dimension-four-truncation-and-a-scale-the-phase-does-not-name.html). The other corner that declines an operator rather than a loop.
