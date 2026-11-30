# __The Spin-One Fluid's Thermodynamics: Stiffness as a Closed Form and the One Parameter a Thermal State Carries__

----> <a href="../articles_physics_simplified/the-spin-one-fluid-thermodynamics-stiffness-as-a-closed-form-and-the-one-parameter-a-thermal-state-carries_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The spin-one fluid](the-spin-one-fluid.html) has a stiff equation of state read off the Proca mass. **What does stiffness do to the closure, how many parameters does a thermal state then have, and what is left of the temperature when the state is a single mode?**

**The answer.**

$$
\boxed{\;\varepsilon=p=\tfrac12m^{2}r^{2},\quad \mu=m,\quad n\equiv\frac{\varepsilon}{\mu}=\tfrac12mr^{2},\quad \mathrm{d}\varepsilon=\mu\,\mathrm{d}n,\quad T\sigma=\tfrac12m^{2}r^{2}.\;}
$$

**Three statements and a conclusion.** **The equation of state is algebraic**, the only one in the block that is. **The chemical potential is the mass**, exactly and for every solution. **The entropy is constant along every solution**, so the closure's thermodynamic content collapses to a single relation and the temperature is left undetermined.

**The article's thesis.** This is the one band where the closure **fails by excess**: the state is too simple to need a thermodynamics. A single-mode Proca configuration has a stress that cannot see a temperature — the stress is $p=\varepsilon$ whatever $T$ is — so a thermal state exists (the band's solutions are a one-parameter family) and the thermal variable is a gauge choice.

**The scope.** The free Proca field in the polar word, mass $m$, four parameters, $4/4$ exact, both branches. **No coupling, no quantum, no gradient** — the band is defined by the mass term's algebraicity.

**Position.** First of the three spin-rung thermal articles. [The fluid](the-spin-one-fluid.html) writes the equations, [the Proca polar action](spin-one-fluid-equations-from-the-proca-polar-action.html) writes the variation, and this one reads the state.

## The Equation of State Is a Line

**Two displays, and both are exact.**

$$
p=\tfrac12m^{2}r^{2}=\varepsilon,\qquad c_{s}^{2}=\frac{\mathrm{d}p}{\mathrm{d}\varepsilon}=1 .
$$

**A barotropic fluid with $p=\varepsilon$ is the stiffest fluid special relativity allows**, and the sound speed is $c$ exactly. **The stiffness is not an assumption about the material; it is the mass term's algebraicity.** There is no kinetic term to soften it, because the band's configurations are the field's own polar decomposition and the mass is the only scale.

**The barotropic condition is the Gibbs relation's left side.**

$$
\frac{\mathrm{d}p}{\varepsilon+p}=\mathrm{d}\ln r,
$$

**which is [the fluid article](the-spin-one-fluid.html)'s own check**, and it integrates exactly: $p=\tfrac12m^{2}r^{2}$. **So consistency holds in one line**, which is what an algebraic equation of state buys.

## One Parameter, and the Temperature That Multiplies Nothing

**The count is the article's sharpest statement.**

$$
\mu=m,\qquad n\equiv\frac{\varepsilon}{\mu}=\tfrac12mr^{2},\qquad \mathrm{d}\varepsilon=m^{2}r\,\mathrm{d}r=\mu\,\mathrm{d}n,\qquad T\sigma=\varepsilon+p-\mu n=\tfrac12m^{2}r^{2} .
$$

**The chemical potential equals the mass and does not depend on the state.** That is not an accident of the parametrisation: **the only scale in the action is $m$**, and a state with one scale has one potential, which is that scale.

**The entropy is then fixed by the state, and the temperature is free.** $\mathrm{d}\varepsilon=\mu\,\mathrm{d}n$ holds identically, so $\sigma$ is constant along every solution; Euler's relation then gives $T\sigma=\tfrac12m^{2}r^{2}$, so **the stress fixes the product and neither factor, and a temperature that multiplies nothing in $\varepsilon$ or $p$ is a labelling choice.** The band's state is therefore a **degenerate thermal state**: one parameter, the amplitude, and a temperature that is a labelling choice.

**Determinacy fails here for the opposite reason to every other band.** In the mean field it fails because the state space is too large for the truncation; in the adiabatic corner it fails because the distribution is missing; **here it fails because the state has fewer data than a thermal state is built from.** A closure that is exact and vacuous is still exact, and saying which is the article's job.

## Their Solutions

**Three, and the second is the band's only structured state.**

**A single mode at rest.** $r$ constant in time: $\varepsilon=p=\tfrac12m^{2}r^{2}$, $\sigma$ constant, $T$ arbitrary. **The stress is a cosmological-constant-shaped one with $w=+1$**, which is the opposite sign to a vacuum's and the same magnitude relation: $p=+\varepsilon$ and not $-\varepsilon$.

**A rotating phase.** The polar word's $\theta$ runs, so $A_{\mu}=ru_{\mu}$ with $u$ the flow; **the stress is unchanged** because it depends on $r$ alone. **That is the band's statement that a Proca fluid's thermodynamics is blind to its motion**, and it is why the fluid article's vorticity has no thermal consequence.

**A superposition.** Two amplitudes at different $r$ are not a solution of the polar form, so **the band has no mixture and therefore no Gibbs mixing entropy**. The absence is structural, not approximate.

## Checks

1. $\varepsilon=p=\tfrac12m^{2}r^{2}$ and $c_{s}^{2}=1$.
2. $\mathrm{d}p/(\varepsilon+p)=\mathrm{d}\ln r$ integrates to $p=\tfrac12m^{2}r^{2}$.
3. $\mu=m$ because $m$ is the action's only scale, and $n\equiv\varepsilon/\mu=\tfrac12mr^{2}$ makes $\mathrm{d}\varepsilon=\mu\,\mathrm{d}n$ an identity.
4. $\mathrm{d}\varepsilon=m\,\mathrm{d}n$ with $n=\tfrac12mr^{2}$, so $\sigma$ is constant along a solution and $T\sigma=\tfrac12m^{2}r^{2}$.
5. The stress depends on $r$ alone, hence is independent of the phase's motion.
6. The polar form admits one amplitude, so no mixture and no mixing entropy.

## Summary

**The spin-one fluid's closure is exact, algebraic and nearly empty**: $p=\varepsilon$, $\mu=m$, $\mathrm{d}\sigma=0$. **One parameter, the amplitude, and a temperature that no observable can see.**

**That is the band's lesson about the closure's first test.** Determinacy can fail by too much state or by too little, and the stiff fluid is the second kind: a thermal description that is consistent, integrable and vacuous.

## Summary of Notation

| symbol | meaning |
|---|---|
| $r$ | the Proca amplitude, $r=\sqrt{-A^{2}}$ |
| $n\equiv\varepsilon/\mu=\tfrac12mr^{2}$ | the density conjugate to $\mu=m$, fixed by $\varepsilon=\mu n$ |
| $\mu=m$ | the chemical potential, the action's only scale |
| $c_{s}^{2}=1$ | the stiff sound speed |

## Further Reading

- [The Spin-One Fluid](the-spin-one-fluid.html). The equations and the twelve properties.
- [Spin-One Fluid Equations from the Proca Polar Action](spin-one-fluid-equations-from-the-proca-polar-action.html). The variation behind the stiffness.
- [The Spin-Zero Fluid's Thermodynamics](the-spin-zero-fluid-thermodynamics-a-pressure-that-is-not-a-function-of-the-density-and-the-quantum-stress.html). The neighbouring rung, where the closure fails the other way.
