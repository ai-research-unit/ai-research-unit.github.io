# __The Spin-Zero Fluid's Thermodynamics: A Pressure That Is Not a Function of the Density and the Trace One Field Fills (simplified)__

----> <a href="../articles_physics/the-spin-zero-fluid-thermodynamics-a-pressure-that-is-not-a-function-of-the-density-and-the-quantum-stress.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The scalar's pressure is its energy density minus twice the potential, so its equation-of-state parameter sweeps the interval $[-1,+1]$ as the roll varies, no function $p(\varepsilon)$ exists, and the quantum potential adds a third, directional argument that the standard repair absorbs by making the equation of state a functional of the density.

**Symbols:** $\xi_{\mathrm{scl}}$ the real scalar (written $\varphi$ in the literature); $\dot\xi_{\mathrm{scl}}$ its time derivative; $V$ the potential; $\varepsilon$ the energy density; $p$ the pressure; $w=p/\varepsilon$ the equation-of-state parameter; $\partial\xi_{\mathrm{scl}}$ the spatial gradient; $\rho$ the density; $Q_{\mathrm{qnt}}=-\frac{h^2}{8\pi^2m}\frac{\nabla^2\sqrt{\rho}}{\sqrt{\rho}}$ the quantum potential; $T^i{}_i$ the stress trace.

## The Load-Bearing Ideas

### 1. The interval, and why it is an interval

One display is the article: $\varepsilon=\frac12\dot\xi_{\mathrm{scl}}^2+V$, $p=\frac12\dot\xi_{\mathrm{scl}}^2-V$, $w=\frac{p}{\varepsilon}=\frac{\frac12\dot\xi_{\mathrm{scl}}^2-V}{\frac12\dot\xi_{\mathrm{scl}}^2+V}$. At rest, $\dot\xi_{\mathrm{scl}}=0$, $w=-1$ — the potential-dominated end, which is why a static scalar mimics a cosmological constant and why the corpus warns that a scalar's $w=-1$ is not evidence of a vacuum. At maximal roll, $\dot\xi_{\mathrm{scl}}^2\gg V$, $w\to+1$ — the stiff end, the same value the Proca fluid has exactly. Between them every value occurs, once per ratio, so the equation-of-state parameter is not a property of the field but of its trajectory, and that is the sharpest statement in the article.

### 2. The pressure at fixed energy density is not unique

With $\varepsilon$ given, $\dot\xi_{\mathrm{scl}}^2=2(\varepsilon-V)$ and, more exactly, $p=\varepsilon-2V(\xi_{\mathrm{scl}})$ — and $V$ is not a function of $\varepsilon$. So at fixed $\varepsilon$ the pressure takes every value the potential takes on the shell of that energy, and integrability is the test that fails: a single number cannot be the equation of state, and a closure that has one density and no second variable cannot reproduce the interval.

### 3. The gradient term and the quantum stress

The spatial gradient is the third argument, and it is where the quantum potential lives: $p=\frac12\dot\xi_{\mathrm{scl}}^2-\frac16(\partial\xi_{\mathrm{scl}})^2-V$ with $Q_{\mathrm{qnt}}=-\frac{h^2}{8\pi^2m}\frac{\nabla^2\sqrt{\rho}}{\sqrt{\rho}}$, computed from $T^i{}_i/3$. So a state whose density varies has a pressure that varies with direction; the stress is not isotropic, and an anisotropic stress has no scalar equation of state at all — it has three principal pressures, of which the closure's $p$ is the average. Folding $Q_{\mathrm{qnt}}$ into the potential is the standard repair and is what makes the closure work in the quantum fluid articles: $V\to V+Q_{\mathrm{qnt}}$ makes the pressure a function of the density again, at a stated price. The price stated exactly: the repaired $p$ depends on $\nabla^2\sqrt{\rho}/\sqrt{\rho}$, so it is a functional and not a function, and integrability in the strict sense is recovered only for a state whose density is linear in the coordinates.

### 4. Three solutions, and the ends of the interval

A field at rest, $\dot\xi_{\mathrm{scl}}=0$: $p=-V$, $\varepsilon=V$, $w=-1$ — a vacuum-like equation of state from a non-vacuum configuration, the identity the corpus's $w=-1$ warnings rely on. A fast roll, $\dot\xi_{\mathrm{scl}}^2\gg V$: $p\approx\varepsilon$, $w\approx+1$, the stiff end and the Proca value. A nodal configuration, $\rho\to0$ somewhere: $Q_{\mathrm{qnt}}$ diverges there, the pressure's anisotropy diverges with it, and the closure stops — not numerically but structurally, because the density is not a good variable where it vanishes.

### 5. The quantum counterpart: the trace is a variance

For the quantised free scalar $\varepsilon-3p=m^2\langle\xi^2\rangle$: **the trace is the field's variance times $m^2$**, vanishing at $m=0$. A bath, a coherent state and a squeezed vacuum all have non-zero variance, but **the coherent and squeezed states have zero entropy** — trace $m^2\xi_0^2/2$ and $m^2\sinh^2r$ at exactly $s=0$. So **a non-zero trace does not require a hot state, and reading $\varepsilon-3p$ as a temperature is valid only for a bath**. The classical pressure defect and the quantum variance agree wherever the state is thermal, which is why the classical reading survives.

### 6. What the trace fills

The trace identity $4V-\dot\xi_{\mathrm{scl}}^2$ is filled by this one field: the scalar is the field whose equation of state sweeps an interval, where the spin-one fluid pins $w=+1$ exactly. The scope is the free scalar in the polar word, mass $m$, four parameters, no coupling, no quantisation; the quantised band is one category down.

## Five-Sentence Summary

1. The energy density and the pressure are $\frac12\dot\xi_{\mathrm{scl}}^2\pm V$, so $w$ runs from $-1$ at rest to $+1$ at maximal roll.
2. Since $p=\varepsilon-2V(\xi_{\mathrm{scl}})$ and $V$ is not a function of $\varepsilon$, no equation of state $p(\varepsilon)$ exists.
3. The spatial gradient adds a third argument, so a varying density gives an anisotropic stress with three principal pressures and no scalar equation of state.
4. Folding the quantum potential into the potential restores a density-dependent pressure, but as a functional rather than a function.
5. The three solutions are the two ends of the interval and a nodal configuration where the closure stops structurally.

## One-Sentence Version

The scalar's pressure is its energy density minus twice the potential, so its equation-of-state parameter sweeps $[-1,+1]$ with the roll and no function $p(\varepsilon)$ exists.

## What This Simplification Omits

- The open questions, the notation table, the further reading, and the comparison with the spin-one and spin-half thermal articles.

Kept: the claim; the symbol list; the central display with both ends, the interval and the trajectory reading; the non-uniqueness of $p$ at fixed $\varepsilon$ with the integrability failure; the gradient term from $T^i{}_i/3$, the anisotropy and three principal pressures, the repair and its exact price; the three solutions including the nodal case and its structural stop; the $4V-\dot\xi_{\mathrm{scl}}^2$ trace identity with the spin-one contrast; and the scope.
