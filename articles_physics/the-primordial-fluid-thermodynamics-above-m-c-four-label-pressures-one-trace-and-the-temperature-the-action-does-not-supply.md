# __The Thermodynamics of the Primordial Fluid Above $M_{\mathrm{VR}}$: Four Label Potentials, One Trace and the Temperature the Action Does Not Supply__

----> <a href="../articles_physics_simplified/the-primordial-fluid-thermodynamics-above-m-c-four-label-pressures-one-trace-and-the-temperature-the-action-does-not-supply_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The $\mathrm{SU}(4)$ fluid equations](su4-fluid-equations-from-the-primordial-action.html) give four label densities, fifteen vorticities and a covariant continuity. What closes that fluid into a substance, what is its equation of state, and where does its temperature come from?

**The answer.**

$$
\boxed{\;p=\tfrac12\sum_{k}\dot\Xi_{k}^{2}-V\ \text{(one pressure)},\qquad \pi_{k}=\frac{\partial V}{\partial\rho_{k}}\ \text{(four potentials)},\qquad \varepsilon_{\mathrm{den}}-3p=4V-\sum_{k}\dot\Xi_{k}^{2}.\;}
$$

Three statements of three different standing. The **pressure** is one object, the stress's spatial trace, and it is exact: $p=\tfrac12\sum_{k}\dot\Xi_{k}^{2}-V$, equal to $-V$ at rest and to $+\tfrac12\sum\dot\Xi_{k}^{2}-V$ at maximal roll. The **four label potentials** $\pi_{k}=\partial V/\partial\rho_{k}$ are exact too, and Euler's theorem for a potential homogeneous of degree two makes them sum to $2V$ rather than to the pressure. The **trace identity** is exact for the scalar sector and zero for the other two; and the **chemical potential**, the phase's frequency, is the one place the action supplies a thermal datum.

**The article's thesis.** The closure is exact and it is **not a thermodynamics**: with the four densities as data the pressure follows, but the temperature does not. A temperature is an occupation and the chart has amplitudes, so the thermal parameter enters from outside the phase — and the honest statement of the band is that it closes the mechanical half of the closure and names the half it cannot.

The received letters, recorded once. The literature writes the four mode amplitudes φ; this article writes $\Xi_{k}$, the components of the condensate $\Xi$ whose moduli are the densities $\rho_{k}$.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, four label densities, fifteen massless connections, eight massless Weyl fields, sixty-two real components. No coupling is set to zero and no limit is taken, which is why this rung is the block's own.

**Position.** The band's thermal instance, following its fluid slot. The rung and its three tests are stated once, in *From the Fluid Equations to the Thermodynamic Equations* under *Biquaternion Universe Generic Model*, and are used here rather than restated.

## The Closure, Written Once

The energy is the chart's; the pressure is the stress's spatial trace and the four potentials are the potential's derivatives.

$$
\varepsilon_{\mathrm{den}}=\tfrac12\sum_{k}\dot\Xi_{k}^{2}+V(\rho),\qquad
p=\tfrac12\sum_{k}\dot\Xi_{k}^{2}-V,\qquad
\mathrm{d}\varepsilon_{\mathrm{den}}=T\,\mathrm{d}\sigma+\sum_{k}\pi_{k}\,\mathrm{d}\rho_{k}.
$$

Euler's theorem is applied to the potential and not to the pressure. $V$ is homogeneous of degree two in the four densities, so $\sum_{k}\rho_{k}\partial V/\partial\rho_{k}=2V$ identically: the four potentials are exact, and they are not independent of $V$. **The pressure is a different object** — the stress's spatial trace, $p=\tfrac12\sum_{k}\dot\Xi_{k}^{2}-V$ — and a reader who takes $\partial V/\partial\rho_{k}$ for the pressure will get $w=+1$ where the field has $w=-1$.

Four potentials, not one, and that is the chart's content. The four densities are the eigenvalues of $\Xi$, so a generic configuration has four different $\pi_{k}$; the potential is a four-component object and becomes a function of one variable only where the labels are equal. That is the same degeneracy [the tree-level fluid](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html) counts as "four pressures that are two", read here as thermodynamics: the degenerate corner is where the chart's four labels collapse to one amplitude and one trace.

Gibbs–Duhem holds, and it is Euler's theorem differentiated.

$$
\sum_{k}\rho_{k}\,\mathrm{d}\pi_{k}=\mathrm{d}V=\sum_{k}\pi_{k}\,\mathrm{d}\rho_{k}.
$$

That is the consistency test and the band passes it structurally: the four $\pi_{k}$ are four partial derivatives of one function, so the Maxwell relations are that function's calculus, and a fitted potential fails them.

## The Temperature, and Why the Chart Does Not Carry It

A density is an amplitude; an occupation is a number. The chart's $\rho_{k}$ is $|\Xi_{k}|^{2}$ for a matrix eigenvalue, and the equilibrium occupation of a mode at temperature $T$ is $(e^{\beta\omega}-1)^{-1}$. The two are different functions of the same state, and no manipulation of $\rho_{k}$ produces the second.

So the thermal parameter is an input, and the corpus says which one. $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ is the rapidity of the thermal family, a datum of a state and not of an action; the phase supplies $\beta$ nowhere. The one exception is the chemical potential, and it is exact:

$$
\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{h}{2\pi}\omega_{\mu},
$$

the phase's frequency, which the eikonal corner computes and the action therefore determines. A charged band couples to this object and to nothing else thermal, which is why the corpus can say "three independent local data" and mean the density, the flow and this frequency.

The consequence is stated as a refusal. The band closes the equation of state and **cannot close the entropy**: $\sigma$ is a functional of the distribution, and the distribution is not in the chart. Determinacy of the closure therefore holds for a rigid flow and fails for the general one, at the same order the master section says the quantum part of the pressure fails.

## Their Solutions

Four configurations: three exact, and the fourth conditional on a distribution.

**The vacuum.** $\rho_{k}=0$ for all $k$ gives $V=0$, $p=0$, $\varepsilon_{\mathrm{den}}=0$. The temperature is undefined rather than zero, because there are no occupations to distribute; a vacuum has a stress and no state, and that is the sentence [the primordial vacuum](the-primordial-vacuum-zero-classical-trace-zero-stress-and-a-purely-quantum-source.html) writes about the trace.

**A potential-dominated configuration.** For $V=\tfrac12\mu_{\Xi}^{2}\sum_{k}\rho_{k}^{2}$ a static field has

$$
p=-V=-\varepsilon_{\mathrm{den}},\qquad w=-1,\qquad \sum_{k}\rho_{k}\pi_{k}=2V,
$$

so $w=-1$: a static configuration sitting in its potential has the equation of state of a cosmological constant, while its four potentials sum to twice the potential and the pressure does not appear in the sum. **That is not a curiosity**: it is why a scalar's $w=-1$ is not evidence of a vacuum, and the radiation-like $w=\tfrac13$ appears only when a bath equipartitions the modes.

**A rolling configuration.** $\tfrac12\sum_{k}\dot\Xi_{k}^{2}\gg V$ gives $w\to+1$ with $c_{s}^{2}=\mathrm{d}p/\mathrm{d}\varepsilon_{\mathrm{den}}=1$ at fixed $V$ — the stiff end of the same interval, and the same stiff limit [the spin-zero fluid](../articles_internal/archives/Relativistic%20Quantum%20Theory/the-spin-zero-fluid-thermodynamics-a-pressure-that-is-not-a-function-of-the-density-and-the-quantum-stress.html) states one rung down as $w\in[-1,+1]$.

**A bath of quanta.** With the occupations supplied from outside, $p=\varepsilon_{\mathrm{den}}/3$ and $\varepsilon_{\mathrm{den}}=\frac{\pi^{2}}{30}g_{*}T^{4}$ with $g_{*}=60$ — fifteen vectors at two polarisations, sixteen scalars, eight Weyl fields at the fermionic weight, against $62$ counted components. The difference of four is $32/8$ and is the only place the chart's count and the thermal weight disagree.

## Checks

1. $p=\tfrac12\sum\dot\Xi^{2}-V$ is $-V$ at rest and $+\tfrac12\sum\dot\Xi^{2}-V$ at maximal roll, so $w$ sweeps $[-1,+1]$.
2. At $\rho_{k}=0$: $p=0$, $\varepsilon_{\mathrm{den}}=0$, and $T$ is undefined rather than zero.
3. $\sum_{k}\rho_{k}\pi_{k}=2V$ for $V$ homogeneous of degree two, so the four potentials sum to the potential and not to the pressure.
4. $\varepsilon_{\mathrm{den}}-3p=(\tfrac12\dot\Xi^{2}+V)-3(\tfrac12\dot\Xi^{2}-V)=4V-\sum\dot\Xi^{2}$.
5. $g_{*}=30+16+\tfrac78\cdot16=60$ against $62$ components; $62-60=2$.
6. $\mu_{\mathrm{chm}}=-\partial_{t'}S$ is a frequency and carries the phase's units; no amplitude appears in it.
7. $\sum_{k}\rho_{k}\mathrm{d}\pi_{k}=\mathrm{d}V$ identically, because the four $\pi_{k}$ are partial derivatives of one $V$.

## Summary

The band's closure is exact and incomplete, and the split is sharp. The pressure is one object fixed by the roll, $p=\tfrac12\sum\dot\Xi_{k}^{2}-V$, and it sweeps $w\in[-1,+1]$; the four label potentials are the derivatives of one $V$, and Euler's theorem sums them to $2V$; the trace is the scalar sector's alone; Gibbs–Duhem holds because the potentials are derivatives of one function. What does not follow is the temperature: a density is an amplitude, an occupation is a number, and only the chemical potential — the phase's frequency — crosses from the action to the thermal state.

Every thermodynamic statement about the primordial phase therefore has the same shape: exact in the cold variables, conditional on a distribution in the thermal ones.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\rho_{k}$, $\pi_{k}$ | the four label densities and the four label potentials $\partial V/\partial\rho_{k}$ |
| $p$, $\varepsilon_{\mathrm{den}}$ | the pressure $\tfrac12\sum\dot\Xi_{k}^{2}-V$ and the energy density |
| $\pi_{k}$, $\mu_{\mathrm{chm}}$ | the four label potentials $\partial V/\partial\rho_{k}$; the chemical potential $-\partial_{t'}S$ |
| $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ | the thermal rapidity, a state's datum and not the action's |
| $g_{*}=60$ | the thermal weight against $62$ components |

## Further Reading

- [The $\mathrm{SU}(4)$ Fluid Equations from the Primordial Action](su4-fluid-equations-from-the-primordial-action.html). The label chart this closure differentiates.
- [The Tree-Level Fluid Above $M_{\mathrm{VR}}$](the-tree-level-fluid-above-m-c-vorticity-without-velocity-two-pressures-and-the-exchange-that-stays.html). The same equation of state at the loop cut.
- [The Mean-Field Fluid Above $M_{\mathrm{VR}}$](the-mean-field-fluid-above-m-c-a-gas-of-quanta-two-invariants-and-the-trace-only-the-scalars-fill.html). The gas of quanta, with the trace identity written out.
- [From the Fluid Equations to the Thermodynamic Equations](../physics.html). The rung and its three tests, stated once.
