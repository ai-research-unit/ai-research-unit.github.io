# __The Adiabatic Thermodynamics Above $M_{\mathrm{VR}}$: A Phase That Supplies the Chemical Potential and a Transport That Is Not Entropy__

----> <a href="../articles_physics_simplified/the-adiabatic-thermodynamics-above-m-c-a-phase-that-supplies-the-chemical-potential-and-a-transport-that-is-not-entropy_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The word *adiabatic* names two different things in this corpus: **slow variation of a phase**, in this category, and **entropy conservation**, in the thermodynamic band. Where do they coincide, which half of the closure does the eikonal corner supply, and which half does it only appear to supply?

**The answer.**

$$
\boxed{\;\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_{\imath}\ \text{(supplied)},\qquad \partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=0\ \text{is the number current, not }\nabla\!\cdot\!s\ \text{(not supplied)}.\;}
$$

Two statements, and the second corrects a natural mistake. The **chemical potential is exact and computed**: the phase's frequency is a thermodynamic datum, and this is the one corner where it is on shell. The transport equation is not the entropy current, and a reader who identifies the two has read a conservation law as a closure.

**The article's thesis.** The corner supplies one of the closure's three independent data — the frequency — and cannot supply the other two, because a phase carries one frequency and no occupation. What the corner does add is a controlled statement about accuracy: the thermal error and the eikonal error are the same order, so a distribution of the width the corner can resolve smears the phase by exactly the corner's own parameter.

**The scope.** Above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, one fast phase, one slow amplitude, $h$ restored. **"Adiabatic" here never means isentropic**, and the corpus's scope line says so.

**Position.** Fourth article above VR: [the action](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html) writes the corner, [the field equations](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html) derive its pair, [the fluid](the-adiabatic-fluid-above-m-c-potential-flow-one-vorticity-and-the-sound-speed-of-the-quartic.html) reads it as flow, and this one reads the state.

## Where the Two Words Meet

One regime, and it is an inequality on the expansion rate.

**Thermodynamic adiabaticity is $T\,\mathrm{d}\sigma=0$.** Mechanical adiabaticity here is $\varepsilon_{\mathrm{ad}}=\lvert\partial S\rvert^{-1}\lvert\partial A/A\rvert\ll1$, the ratio of the amplitude's variation to the phase's. The two coincide when the flow's expansion rate is slow against the relaxation rate, which is a small Knudsen number:

$$
\mathrm{Kn}=\frac{\tau_{\mathrm{rel}}\,\partial\!\cdot\!u}{1}\ll1 .
$$

Above $M_{\mathrm{VR}}$ that regime exists for a stated reason: the equation of state is $w=\tfrac13$, so the bulk viscosity vanishes and only the shear scale survives, and a shear relaxation time is the shortest one the phase has. So the corner's slowness and the fluid's isentropy are two conditions that can hold together — and neither implies the other.

The corner does not know the Knudsen number. Its parameter is $\varepsilon_{\mathrm{ad}}$, and $\mathrm{Kn}$ contains $\tau_{\mathrm{rel}}$, which is a one-loop transport coefficient the loop cut refuses. That gap is the article's honest boundary: the two adiabaticities can be *stated* to be compatible and not *shown* to be simultaneously satisfied without the loop.

## The Chemical Potential, and the Half It Does Not Supply

The frequency is exact, and it is the closure's third datum.

$$
\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_{\imath},\qquad \omega_{\imath}=\partial_{t'}S .
$$

For a single mode the identification is complete: a state with one frequency has one chemical potential and no entropy, and it is the $n\to0$ limit of a Bose gas. So the corner supplies the $T\to0$, $n\to0$ edge of the closure exactly, and supplies nothing at finite occupation.

What it cannot supply is the distribution. The transport equation

$$
\partial\!\cdot\!\bigl(A^{2}\partial S\bigr)=0
$$

conserves the amplitude-squared current, and that current is a number current: it counts what flows, not how it is distributed. The entropy current is $\sigma u_{\imath}$ with $\sigma$ a functional of the occupation, and no manipulation of $A$ and $S$ produces it. The two agree only in the degenerate limit, where both reduce to the same single mode.

This is why the corner is not a thermodynamics. The master section's first test, determinacy, asks whether the local data fix the state; here they do not, by one whole function.

## Their Solutions

Three cases, and the third is the corner's error statement.

A plane wave in vacuum. $S=k\!\cdot\!x$, $A$ constant: $\mu=\frac{1}{2\pi}\omega$, $\sigma=0$, $\varepsilon_{\mathrm{ad}}=0$. The closure's every relation holds trivially and none of them is tested.

**A slowly varying amplitude.** $A=A(x)$ with $\varepsilon_{\mathrm{ad}}\ll1$: the phase is unchanged to first order and the current is conserved to $O(\varepsilon_{\mathrm{ad}}^{2})$. The state is still a single mode, so the entropy is still zero and the "thermodynamics" is the degenerate one.

**A narrow distribution.** If the state is a spread of modes of width $\Delta\omega/\omega\sim\varepsilon_{\mathrm{ad}}$ — which is the widest the corner can resolve — then the phase is smeared by $\varepsilon_{\mathrm{ad}}$ and the thermal correction and the eikonal error are the same order. That is the corner's one quantitative thermal statement, and it is a statement about the approximation rather than about the world.

## Checks

1. $\mu_{\mathrm{chm}}=-\partial_{t'}S$ is a frequency in units of $\frac{1}{2\pi}$, so no amplitude enters it.
2. $\partial\!\cdot\!(A^{2}\partial S)=0$ follows from the imaginary part of the substituted equation and carries $A^{2}$ only.
3. For a plane wave, $\partial S$ is constant, the transport is trivial and $\sigma=0$.
4. The eikonal error is $\partial^{2}A/A$ against $(\partial S)^{2}$, i.e. $O(\varepsilon_{\mathrm{ad}}^{2})$ in the phase.
5. A distribution of width $\varepsilon_{\mathrm{ad}}\omega$ smears the phase by $O(\varepsilon_{\mathrm{ad}})$, the corner's own order.
6. Bulk viscosity vanishes at $w=\tfrac13$, so only the shear scale sets $\tau_{\mathrm{rel}}$.

## Summary

The corner supplies the chemical potential exactly and the entropy not at all. Its frequency is a legitimate thermal datum — the third of the closure's three — and its transport equation is a number current wearing a conservation law's name.

The two senses of "adiabatic" coincide in one regime, small Knudsen number, and the corner can neither name that number nor verify it, because the relaxation time is a loop quantity. That is the corner's thermal boundary, stated rather than crossed.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S$, $A$ | the fast phase and the slow amplitude |
| $\varepsilon_{\mathrm{ad}}$ | the corner's parameter, $\lvert\partial A/A\rvert/\lvert\partial S\rvert$ |
| $\mathrm{Kn}=\tau_{\mathrm{rel}}\partial\!\cdot\!u$ | the Knudsen number at which the two adiabaticities agree |
| $\mu_{\mathrm{chm}}=\frac{1}{2\pi}\omega_{\imath}$ | the chemical potential the phase supplies |

## Further Reading

- [The Adiabatic Action Above $M_{\mathrm{VR}}$](the-adiabatic-action-above-m-c-the-eikonal-functional-the-amplitude-transport-and-the-potential-that-enters-the-phase.html). The corner's two equations.
- [The Adiabatic Field Equations Above $M_{\mathrm{VR}}$](the-adiabatic-field-equations-above-m-c-hamilton-jacobi-the-transport-equation-and-the-commuting-wave-that-is-exact.html). Hamilton–Jacobi and the transport, derived.
- [The Chemical Potential Is the Phase's Frequency](the-chemical-potential-is-the-phases-frequency.html). The identification, stated for the general theory.
- [The Primordial Fluid's Thermodynamics](the-primordial-fluid-thermodynamics-above-m-c-four-label-pressures-one-trace-and-the-temperature-the-action-does-not-supply.html). The closure this corner half satisfies.
