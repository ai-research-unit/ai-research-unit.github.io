# __The Classical Fluid's Thermodynamics: A Barotropic Fluid Is Isentropic, and the Heat It Cannot Convert__

----> <a href="../articles_physics_simplified/the-classical-fluid-thermodynamics-a-barotropic-fluid-is-isentropic-and-the-heat-it-cannot-convert_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The classical fluid band](the-equation-of-state-and-the-barotropic-condition.html) writes an equation of state as a stipulation and a dissipation as a Rayleigh function. Is the thermodynamic closure an extra equation or one of these, and what does the band compute and fail to convert?

**The answer.**

$$
\boxed{\;p=p(\rho)\ \Longrightarrow\ T\,\mathrm{d}\sigma=\mathrm{d}\varepsilon-\mu\,\mathrm{d}n=(\ \cdots)\mathrm{d}\rho\ \Longrightarrow\ \sigma=\sigma(\rho);\qquad T\dot\sigma=\digamma_{\mathrm{dis}},\ \ \digamma_{\mathrm{dis}}\ \text{known},\ T\ \text{not}.\;}
$$

Two statements, and the second is the band's limit. **Barotropy implies isentropy**: if the pressure is a function of the density alone, the Gibbs relation makes the entropy a function of the density alone, and continuity then conserves it along every flow. The dissipation is computable and the entropy production is not, because the conversion factor is a temperature the band does not have.

**The article's thesis.** This is the one band where the closure is **already in the fluid**, and the master section says so: for an ordinary fluid the thermodynamic closure *is* the equation of state, and the band writes it. What the band lacks is a state, and its absence has a precise cost: it can say how much mechanical energy is lost and not how much entropy is gained.

**The scope.** The non-relativistic, non-quantum fluid: Euler, continuity, vorticity, a barotropic equation of state, a viscous stress. No $h$, no $c$, no density operator.

**Position.** The band's thermal slot, and the one place in the block where the closure is an identification rather than an absence.

The received letters, recorded once. The literature writes the Rayleigh dissipation function Φ with a dis subscript; this article writes $\digamma_{\mathrm{dis}}$.

## Barotropy Implies Isentropy

The argument is three lines and it is the article's core.

$$
\mathrm{d}\varepsilon=T\,\mathrm{d}\sigma+\mu\,\mathrm{d}n,\qquad p=p(\rho),\qquad \varepsilon=\varepsilon(\rho),\qquad n=n(\rho)
$$

so every differential in the Gibbs relation is a multiple of $\mathrm{d}\rho$, and therefore

$$
\mathrm{d}\sigma=\frac{1}{T}\Bigl(\frac{\mathrm{d}\varepsilon}{\mathrm{d}\rho}-\mu\frac{\mathrm{d}n}{\mathrm{d}\rho}\Bigr)\mathrm{d}\rho\equiv \sigma'(\rho)\,\mathrm{d}\rho .
$$

Two consequences follow and both are exact for the band. **First**, the state space is one-dimensional: density determines pressure, energy and entropy. **Second**, the continuity equation $\partial_{t}\rho+\nabla\!\cdot\!(\rho\vec u)=0$ makes $\sigma$ conserved along every streamline, so the flow is isentropic without any assumption of adiabaticity.

The converse is the useful half. A non-barotropic equation of state — one with an independent thermal variable — is exactly what makes a flow non-isentropic, and the band's exclusion of such an equation is its exclusion of a temperature.

The incompressible limit is the degenerate case. $\rho$ constant makes $\sigma$ constant globally and the equation of state vacuous: an incompressible fluid has no thermodynamics at all, only a pressure determined by the constraint.

## The Dissipation That Cannot Be Converted

The Rayleigh function is computable and the entropy production is not.

$$
\digamma_{\mathrm{dis}}=2\mu_{\mathrm{vis}}\sigma_{\mathrm{sh},ij}\sigma_{\mathrm{sh},ij}+\zeta_{\mathrm{blk}}\,\theta^{2},\qquad T\dot\sigma=\digamma_{\mathrm{dis}} ,
$$

with $\sigma_{\mathrm{sh},ij}=S_{ij}-\tfrac13\theta\delta_{ij}$ the traceless strain rate, the corpus's convention for the bulk coefficient. The left side is known and the right side's conversion factor is not. The band's [viscosity article](viscosity-and-the-rayleigh-dissipation-function.html) computes $\digamma_{\mathrm{dis}}$ from the strain and the two coefficients; what it cannot do is say how much entropy that is, because $T$ is a state variable the band does not carry.

The consequence is stated as a sign and not a value. Heating is always positive, so $\dot\sigma\ge0$ follows from $\digamma_{\mathrm{dis}}\ge0$ **for any positive $T$** — the second law is a statement the band can make. The magnitude is a conversion and the band cannot make it.

That is a cleaner statement than "the thermodynamics is missing". The mechanics of dissipation is complete; the thermal bookkeeping needs one number per state.

## Their Solutions

Three, and the third is the conversion's absence.

**An incompressible flow.** $\rho$ constant: $\sigma$ constant, no equation of state, pressure from the constraint. **The thermodynamics is trivial and exact.**

**A barotropic flow.** $p\propto\rho^{\gamma}$: $\sigma=\sigma(\rho)$, isentropic, with the sound speed $c_{s}^{2}=\mathrm{d}p/\mathrm{d}\rho$ a function of the density. **The band's exact case**, and the one [the equation-of-state article](the-equation-of-state-and-the-barotropic-condition.html) writes.

**A dissipative flow.** $\digamma_{\mathrm{dis}}>0$: entropy is produced, the sign is known and the amount is $T$-dependent. **The band's one open thermal number.**

## Checks

1. $p=p(\rho)$, $\varepsilon=\varepsilon(\rho)$ and $n=n(\rho)$ make every term in the Gibbs relation a multiple of $\mathrm{d}\rho$.
2. $\sigma=\sigma(\rho)$ and continuity make $\sigma$ conserved along a streamline.
3. An incompressible fluid has constant $\sigma$ and no equation of state.
4. $T\dot\sigma=\digamma_{\mathrm{dis}}$ with $\digamma_{\mathrm{dis}}=2\mu\sigma_{\mathrm{sh},ij}\sigma_{\mathrm{sh},ij}+\zeta_{\mathrm{blk}}\theta^{2}$.
5. $\digamma_{\mathrm{dis}}\ge0$ gives $\dot\sigma\ge0$ for any $T>0$, so the second law is a sign statement.
6. $c_{s}^{2}=\mathrm{d}p/\mathrm{d}\rho$ for a barotropic fluid.

## Summary

For this band the thermodynamic closure is one of the fluid's own equations, and barotropy makes it exact: one state variable, isentropic flow, a sound speed that is a derivative.

The one thing the band cannot do is convert mechanical dissipation into entropy, because the conversion is a temperature and the band has a density and an action instead of a state.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\sigma(\rho)$ | the entropy of a barotropic fluid, a function of the density |
| $\digamma_{\mathrm{dis}}$ | the Rayleigh dissipation function |
| $T\dot\sigma=\digamma_{\mathrm{dis}}$ | the conversion the band cannot complete |

## Further Reading

- [The Equation of State and the Barotropic Condition](the-equation-of-state-and-the-barotropic-condition.html). The stipulation this closure identifies with.
- [Viscosity and the Rayleigh Dissipation Function](viscosity-and-the-rayleigh-dissipation-function.html). The computable half of the dissipation.
- [The Euler and Continuity Equations in Biquaternionic Form](the-euler-and-continuity-equations-in-biquaternionic-form.html). The flow whose isentropy follows.
- [Superfluids and BECs](superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.html). The quantum case, where the closure is a state.
