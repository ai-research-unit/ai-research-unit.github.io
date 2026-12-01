# __The Thermodynamics of the Primordial Fluid Above $M_{\mathrm{VR}}$: Four Label Potentials, One Trace and the Temperature the Action Does Not Supply (simplified)__

----> <a href="../articles_physics/the-primordial-fluid-thermodynamics-above-m-c-four-label-pressures-one-trace-and-the-temperature-the-action-does-not-supply.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The closure of the primordial fluid is exact and it is not a thermodynamics: with the four densities as data the pressure follows,

$$
p=\tfrac12\sum_k\dot\Xi_k^2-V\ \text{(one pressure)},\qquad \pi_k=\frac{\partial V}{\partial\rho_k}\ \text{(four potentials)},\qquad \varepsilon-3p=4V-\sum_k\dot\Xi_k^2,
$$

but the temperature does not, because a temperature is an occupation and the chart has amplitudes — so the thermal parameter enters from outside the phase.

## The Load-Bearing Ideas

### 1. The closure, and Euler's theorem applied to the potential and not the pressure

$$
\varepsilon=\tfrac12\sum_k\dot\Xi_k^2+V(\rho),\qquad p=\tfrac12\sum_k\dot\Xi_k^2-V,\qquad \mathrm{d}\varepsilon=T\,\mathrm{d}\sigma+\sum_k\pi_k\,\mathrm{d}\rho_k,
$$

with $\varepsilon$ the energy density, $p$ the pressure, $V$ the potential, $\rho_k$ the four densities and $\sigma$ the entropy density. $V$ is homogeneous of degree two in the four densities, so $\sum_k\rho_k\partial V/\partial\rho_k=2V$ identically: the four potentials are exact and are not independent of $V$. The pressure is a different object — the stress's spatial trace — and a reader who takes $\partial V/\partial\rho_k$ for the pressure will get $w=+1$ where the field has $w=-1$.

Four potentials and not one, which is the chart's content: the densities are the eigenvalues of $\Xi$, so a generic configuration has four different $\pi_k$, and the potential is a four-component object that becomes a function of one variable only where the labels are equal — the degenerate corner where four labels collapse to one amplitude and one trace. Gibbs–Duhem holds, and it is Euler's theorem differentiated:

$$
\sum_k\rho_k\,\mathrm{d}\pi_k=\mathrm{d}V=\sum_k\pi_k\,\mathrm{d}\rho_k .
$$

That is the consistency test and the band passes it structurally: the four $\pi_k$ are four partial derivatives of one function, so the Maxwell relations are that function's calculus, and a fitted potential fails them.

### 2. The temperature, and why the chart does not carry it

The chart's $\rho_k$ is $\lvert\Xi_k\rvert^2$ for a matrix eigenvalue, and the equilibrium occupation of a mode at temperature $T$ is $(e^{\beta\omega}-1)^{-1}$ — two different functions of the same state, and no manipulation of $\rho_k$ produces the second. So the thermal parameter is an input: $\Theta=\beta\lvert\vec h_{\Psi}\rvert$ is the rapidity of the thermal family, a datum of a state and not of an action, and the phase supplies $\beta$ nowhere. The one exception is the chemical potential, and it is exact:

$$
\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{h}{2\pi}\omega_{\mu},
$$

the phase's frequency, which the eikonal corner computes and the action therefore determines; a charged band couples to this object and to nothing else thermal, which is why the corpus can say "three independent local data" and mean the density, the flow and this frequency.

The consequence is a refusal: the band closes the equation of state and cannot close the entropy, since $\sigma$ is a functional of the distribution and the distribution is not in the chart — determinacy of the closure holds for a rigid flow and fails for the general one, at the same order at which the quantum part of the pressure fails.

### 3. Four configurations: three exact and the fourth conditional

| configuration | what is fixed | result |
|---|---|---|
| the vacuum, $\rho_k=0$ for all $k$ | $V=0$ | $p=0$, $\varepsilon=0$; $T$ undefined rather than zero, because there are no occupations to distribute — a vacuum has a stress and no state |
| potential-dominated, $V=\tfrac12\mu_{\Xi}^2\sum_k\rho_k^2$ | a static field | $p=-V=-\varepsilon$, $w=-1$, and $\sum_k\rho_k\pi_k=2V$ — the equation of state of a cosmological constant |
| rolling, $\tfrac12\sum_k\dot\Xi_k^2\gg V$ | the roll | $w\to+1$ with $c_s^2=\mathrm{d}p/\mathrm{d}\varepsilon=1$ at fixed $V$, the stiff end of the same interval |
| a bath of quanta | the occupations supplied from outside | $p=\varepsilon/3$ and $\varepsilon=\frac{\pi^2}{30}g_*T^4$ with $g_*=102$ |

The potential-dominated row is not a curiosity: it is why a scalar's $w=-1$ is not evidence of a vacuum, and the radiation-like $w=\tfrac13$ appears only when a bath equipartitions the modes. In the bath row, $g_*=102$ counts fifteen vectors at two polarisations, sixteen scalars and eight Weyl fields at the fermionic weight, against $110$ counted components — $g_*=30+16+\tfrac78\cdot64=102$, and the difference $110-102=8$ is $32/8$, the only place the chart's count and the thermal weight disagree.

### 4. The checks the band passes

The pressure is $-V$ at rest and $+\tfrac12\sum\dot\Xi^2-V$ at maximal roll, so $w$ sweeps $[-1,+1]$; at $\rho_k=0$ both $p$ and $\varepsilon$ vanish and $T$ is undefined rather than zero; $\sum_k\rho_k\pi_k=2V$ because $V$ is homogeneous of degree two; $\varepsilon-3p=(\tfrac12\dot\Xi^2+V)-3(\tfrac12\dot\Xi^2-V)=4V-\sum\dot\Xi^2$; $\mu_{\mathrm{chm}}=-\partial_{t'}S$ is a frequency carrying the phase's units with no amplitude in it; and $\sum_k\rho_k\mathrm{d}\pi_k=\mathrm{d}V$ identically because the four $\pi_k$ are partial derivatives of one $V$.

The trace identity is exact for the scalar sector and zero for the other two: the whole $\varepsilon-3p$ comes from the condensate, and the fifteen massless connections and sixteen massless Weyl fields contribute nothing to it. The scope is above $M_{\mathrm{VR}}$: group $\mathrm{SU}(4)$, vacuum $\Xi=0$, four label densities, fifteen massless connections, eight massless Weyl fields, one hundred and ten real components, with no coupling set to zero and no limit taken.

## Five-Sentence Summary

1. The closure is one pressure $p=\tfrac12\sum\dot\Xi_k^2-V$, four label potentials $\pi_k=\partial V/\partial\rho_k$ that Euler's theorem sums to $2V$, and a trace $\varepsilon-3p=4V-\sum\dot\Xi_k^2$.
2. The pressure is the stress's spatial trace and not $\partial V/\partial\rho_k$, and confusing the two turns $w=-1$ into $w=+1$.
3. Gibbs–Duhem holds structurally because the four potentials are derivatives of one function, while a fitted potential would fail it.
4. The temperature is missing: a density is an amplitude and an occupation is a number, so $\beta$ is a datum of a state, and only the chemical potential, the phase's frequency, crosses from the action to the thermal state.
5. Three configurations are exact — vacuum with undefined $T$, potential-dominated with $w=-1$, rolling with $w\to+1$ — and the bath gives $p=\varepsilon/3$ with $g_*=102$ against $110$ components.

## One-Sentence Version

The primordial fluid's closure is exact in its cold variables — one pressure, four label potentials summing to $2V$, a scalar-only trace — but incomplete in its thermal ones, since the action supplies a chemical potential and no temperature.

## What This Simplification Omits

- The received-letters note, the band's three tests (stated once elsewhere), the notation table and further reading.

Kept: the boxed closure; the homogeneity argument and the $w=+1$ warning; the four-potential content and the degenerate corner; Gibbs–Duhem; the amplitude-versus-occupation argument with $\Theta=\beta\lvert\vec h_\Psi\rvert$; the chemical potential formula; the refusal about entropy and the rigid-flow qualification; all four configurations with their values; the $g_*=102$ count and the $32/8$ difference; all seven checks; the trace identity; and the scope.
