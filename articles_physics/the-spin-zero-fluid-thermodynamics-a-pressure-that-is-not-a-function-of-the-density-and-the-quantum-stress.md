# __The Spin-Zero Fluid's Thermodynamics: A Pressure That Is Not a Function of the Density and the Trace One Field Fills__

----> <a href="../articles_physics_simplified/the-spin-zero-fluid-thermodynamics-a-pressure-that-is-not-a-function-of-the-density-and-the-quantum-stress_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The spin-zero fluid](the-spin-zero-fluid.html) has an anisotropic quantum stress. What does that do to the equation of state, why is $p$ not a function of $\varepsilon$ here when it is one one rung up, and which of the closure's tests is therefore the one that fails?

**The answer.**

$$
\boxed{\;p=\tfrac12\dot\xi_{\mathrm{scl}}^{2}-\tfrac16(\partial\xi_{\mathrm{scl}})^{2}-V,\qquad p=\varepsilon-2V(\xi_{\mathrm{scl}}),\qquad w\in[-1,+1]\ \text{as the roll varies}.\;}
$$

Two statements and a corollary. The pressure is $\varepsilon$ minus twice the potential, so at fixed $\varepsilon$ it takes every value the potential takes on the shell of that energy. So integrability is the test that fails, and it fails for a reason no fit can repair: the same energy density corresponds to many pressures.

**The article's thesis.** The scalar is the one field whose equation of state **sweeps an interval**: at rest $w=-1$, at maximal roll $w=+1$. A single number cannot be the equation of state, and a closure that has one density and no second variable has a one-parameter family of pressures at each density.

**The scope.** The free scalar in the polar word, mass $m$, four parameters, no coupling, no quantisation; the quantised band is one category down.

**Position.** Third of the three spin-rung thermal articles, and the counterpart of the stiff one: [the spin-one fluid](the-spin-one-fluid-thermodynamics-stiffness-as-a-closed-form-and-the-one-parameter-a-thermal-state-carries.html) pins $w=+1$ and this one finds the whole interval.

The received letters, recorded once. The literature writes the real scalar φ; this article writes $\xi_{\mathrm{scl}}$.

## The Interval, and Why It Is an Interval

One display, and it is the article.

$$
\varepsilon=\tfrac12\dot\xi_{\mathrm{scl}}^{2}+V,\qquad p=\tfrac12\dot\xi_{\mathrm{scl}}^{2}-V,\qquad
w=\frac{p}{\varepsilon}=\frac{\tfrac12\dot\xi_{\mathrm{scl}}^{2}-V}{\tfrac12\dot\xi_{\mathrm{scl}}^{2}+V}.
$$

**At rest $\dot\xi_{\mathrm{scl}}=0$:** $w=-1$, the potential-dominated end, which is why a static scalar mimics a cosmological constant and why the corpus warns that a scalar's $w=-1$ is not evidence of a vacuum.

At maximal roll $\dot\xi_{\mathrm{scl}}^{2}\gg V$: $w\to+1$, the stiff end, the same value the Proca fluid has exactly.

Between them every value occurs, once per ratio. The scalar's equation-of-state parameter is therefore not a property of the field but of its trajectory, and that is the sharpest statement in the article.

The pressure at fixed energy density is not unique. With $\varepsilon$ given, $\dot\xi_{\mathrm{scl}}^{2}=2(\varepsilon-V)$ and $p=2\varepsilon-\ldots$; more exactly $p=\varepsilon-2V(\xi_{\mathrm{scl}})$, and $V$ is not a function of $\varepsilon$. Two configurations at the same $\varepsilon$ and different $\xi_{\mathrm{scl}}$ have different $p$ — so no $p(\varepsilon)$ exists.

## The Gradient Term and the Quantum Stress

The spatial gradient is the third argument, and it is the one the quantum potential lives in.

$$
p=\tfrac12\dot\xi_{\mathrm{scl}}^{2}-\tfrac16(\partial\xi_{\mathrm{scl}})^{2}-V
\qquad\text{with}\qquad
Q_{\mathrm{qnt}}=-\frac{h^{2}}{8\pi^{2}m}\frac{\nabla^{2}\sqrt{\rho}}{\sqrt{\rho}},
$$

so a state whose density varies has a pressure that varies with direction. The stress is not isotropic, and an anisotropic stress has no scalar equation of state at all — it has three principal pressures, of which the closure's $p$ is the average.

Folding $Q_{\mathrm{qnt}}$ into the potential is the standard repair, and it is what makes the scalar fluid's closure work in the quantum fluid articles: $V\to V+Q_{\mathrm{qnt}}$ makes the pressure a function of the density again, at the price of a non-local equation of state.

That price is stated exactly: the repaired $p$ depends on $\nabla^{2}\sqrt{\rho}/\sqrt{\rho}$, so it is a functional and not a function, and integrability in the strict sense is recovered only for a state whose density is linear in the coordinates.

## The Quantum Counterpart: the Trace Is a Variance

**The classical band's trace is a pressure defect; the quantised band's trace is a variance, and the identity that says so is one line.** For the free scalar of mass $m$,

$$
\varepsilon-3p=m^{2}\bigl\langle\xi_{\mathrm{scl}}^{2}\bigr\rangle ,
$$

the field's variance times the mass squared. At $T\gg m$ the variance is $\propto T^{2}$, so the trace is $O(m^{2}T^{2})$ and vanishes at $m=0$: the mass is what breaks the conformal trace, and the breaking is measured by a spread in the field and not by a temperature.

**And the variance is not a thermometer, which is the point the classical article cannot make.** A thermal bath, a coherent state and a squeezed vacuum all have non-zero variance and therefore non-zero trace — but the coherent state and the squeezed vacuum have **zero entropy**. A cold coherent state of amplitude $\xi_{\mathrm{scl},0}$ has trace $m^{2}\xi_{\mathrm{scl},0}^{2}/2$ independent of any temperature; a squeezed vacuum has trace $m^{2}\sinh^{2}r$ at exactly zero entropy. **So a non-zero trace does not require a state to be hot, and reading $\varepsilon-3p$ as a temperature is valid only for a bath.**

**What that fixes about this article's reading.** The trace here was called a pressure defect, which is a statement about a fluid; the quantum statement is that the defect measures *coherence* — how spread the field is — and the two agree wherever the state is thermal. **The band's lesson is therefore negative and exact: the trace cannot stand in for the entropy**, and the corpus's habit of treating a trace as a thermometer is a habit about baths, not a theorem about traces.

## Their Solutions

Three, and the first two are the interval's ends.

**A field at rest.** $\dot\xi_{\mathrm{scl}}=0$: $p=-V$, $\varepsilon=V$, $w=-1$. A vacuum-like equation of state from a non-vacuum configuration, which is the identity the corpus's $w=-1$ warnings rely on.

**A fast roll.** $\dot\xi_{\mathrm{scl}}^{2}\gg V$: $p\approx\varepsilon$, $w\approx+1$, the stiff end and the Proca value.

**A nodal configuration.** $\rho\to0$ somewhere: $Q_{\mathrm{qnt}}$ diverges there, the pressure's anisotropy diverges with it, and the closure stops — not numerically but structurally, because the density is not a good variable where it vanishes.

## Checks

1. $\varepsilon=\tfrac12\dot\xi_{\mathrm{scl}}^{2}+V$ and $p=\tfrac12\dot\xi_{\mathrm{scl}}^{2}-V$, so $p=\varepsilon-2V$.
2. $w=-1$ at rest and $w\to+1$ at maximal roll, so the interval is $[-1,1]$.
3. At fixed $\varepsilon$, $p$ varies with $V(\xi_{\mathrm{scl}})$, so no $p(\varepsilon)$ exists.
4. $p=\tfrac12\dot\xi_{\mathrm{scl}}^{2}-\tfrac16(\partial\xi_{\mathrm{scl}})^{2}-V$ from $T^{i}{}_{i}/3$.
5. $Q_{\mathrm{qnt}}$ enters through the density's second derivative, so the repaired equation of state is a functional.
6. The trace identity $4V-\dot\xi_{\mathrm{scl}}^{2}$ is filled by this one field.

## Summary

The scalar's pressure is $\varepsilon$ minus twice the potential, so its equation-of-state parameter sweeps $[-1,+1]$ with the roll. No function $p(\varepsilon)$ exists, and integrability is the closure's failing test.

The quantum potential adds a third, directional argument, which the standard repair absorbs by making the equation of state a functional of the density.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\xi_{\mathrm{scl}}$, $\rho$ | the scalar and its number density |
| $Q_{\mathrm{qnt}}$ | the quantum potential, $-\frac{h^{2}}{8\pi^{2}m}\nabla^{2}\sqrt{\rho}/\sqrt{\rho}$ |
| $w\in[-1,1]$ | the equation-of-state parameter's range over the roll |

## Further Reading

- [The Spin-Zero Fluid](the-spin-zero-fluid.html). The scalar fluid, its anisotropic stress and its missing algebraic equation of state.
- [The Spin-One Fluid's Thermodynamics](the-spin-one-fluid-thermodynamics-stiffness-as-a-closed-form-and-the-one-parameter-a-thermal-state-carries.html). The rung where $w=+1$ exactly.
- [The Spin-Half Fluid's Thermodynamics](the-spin-half-fluid-thermodynamics-a-spin-potential-named-and-an-antisymmetric-stress-that-carries-no-charge.html). The rung where a potential is missing.
