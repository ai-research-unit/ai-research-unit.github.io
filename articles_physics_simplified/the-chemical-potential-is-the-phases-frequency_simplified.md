# __The Chemical Potential Is the Phase's Frequency (simplified)__

----> <a href="../articles_physics/the-chemical-potential-is-the-phases-frequency.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The chemical potential of this corpus's fluid is not a new field: it is the rate at which the polar word's phase advances, $\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_\mu$ ($\mu_{\mathrm{chm}}$ the chemical potential, $S$ the action, dimensionless, $t'$ the time, $\omega_\mu=-\partial_{t'}\theta_{\mathrm{pha}}$ the phase's frequency, $\theta_{\mathrm{pha}}=2\pi S$ the phase angle), so it is the temporal component of the same gradient whose spatial components are the momentum — derived, not postulated, which is why the local thermal state has three independent fields and not four, and why the thermal weight's $\mu$ is a holonomy around one turn of the imaginary-time circle.

## The Load-Bearing Ideas

### 1. The identification, with the constants carried

The polar decomposition is written $\tilde\Xi=n_{\mathrm{num}}e^{2\pi iS}$ ($n_{\mathrm{num}}$ the amplitude, $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$ the proper density). The exponent is a number because $S$ and $h$ carry the same unit; the corpus's rule that an exponent is dimensionless forces the $2\pi$ rather than a bare $S$. Differentiating gives the two gradients,

$$
\partial_{t'}S=-E,\qquad \vec\nabla_\Phi S=\vec p,
$$

the energy $E$ and momentum $\vec p$, the second becoming the flow by the guidance relation $\vec v=\vec p/m=\vec\nabla_\Phi S/m$ ($m$ the mass). The temporal partner of the guidance relation has been in the corpus all along and has not been named:

$$
\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_\mu .
$$

The chemical potential is the fourth component of the same gradient whose spatial components are the momentum: the energy per particle, read at a point, a frequency times the action quantum. The constants, one per slot:

| quantity | read from the word | the constant that converts | what it is conjugate to |
|---|---|---|---|
| density | $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$ | none; a modulus squared | the chemical potential |
| flow | $\vec\nabla_\Phi S$ | $1/m$, the mass | the momentum |
| energy per particle | $-\partial_{t'}S$ | none; already an energy | the time |
| phase frequency | $-\partial_{t'}\theta_{\mathrm{pha}}$ | $\frac{1}{2\pi}$ | the phase's shift |
| temperature | the period $\beta$ | $k_B$ | the entropy |

The fourth row is the article's claim, the fifth its context — the row the reverse map does not display, because that map is written at fixed time.

Why the sign is what it is. A plane wave advancing in time with positive energy has $\theta_{\mathrm{pha}}=2\pi(-Et+\vec p\cdot\vec r)$, so $-\partial_{t'}S=+E$. The minus in the definition is the statement that a positive-energy mode's phase decreases, and a reader who drops it gets a chemical potential of the wrong sign in every Euler relation below.

### 2. Why it is not an independent field

This article says what $\mu$ is instead of a datum: a derivative of the configuration's phase, hence a function of the field. The test that makes it sharp: if $\mu$ were independent, a configuration could change at fixed density, pressure and flow while $\mu$ moved, and the Euler relation would be a constraint rather than an identity. In fact no such change exists: at fixed $n_{\mathrm{num}}$ the word has one phase, its rate is fixed by the field equation, and $\mu$ moves only when the configuration moves — independence would require a second phase, and the polar word has one per diagonal entry.

The neutral case is the cleanest check: a real field has $\theta_{\mathrm{pha}}\equiv0$ by reality, so $\omega_\mu=0$ and $\mu_{\mathrm{chm}}=0$ — a real scalar has no chemical potential, no charge and no phase current; the identification predicts this without an extra rule, which an independent field would not.

The count is the scalar column's. The identification is general — a word with several phases has several potentials — so the matrix rung's word carries four diagonal phases and therefore four chemical potentials, the diagonal of $\mathrm{U}(4)$, each conserved as the Noether charge of its diagonal $\mathrm{U}(1)$; a fluid with four densities has four chemical potentials, and the count still adds no independent field. The three articles are one chain: the state's data, the potential conjugate to the charge among them, and the functional that generates all of them.

### 3. The twist: $\mu$ is the holonomy of the thermal circle

At temperature $T$ the imaginary-time direction is a circle of circumference $\beta=\frac{1}{2\pi k_BT}$ ($k_B$ Boltzmann's constant). Transport the phase once around that circle and it does not return to itself:

$$
\theta_{\mathrm{pha}}(\tau+\beta)-\theta_{\mathrm{pha}}(\tau)=-2\pi\beta\mu_{\mathrm{chm}}=-\beta\omega_\mu ,
$$

a pure number, so the boundary condition on the field is twisted, with twist angle $\beta\omega_\mu$. With $\beta=\frac{1}{2\pi k_BT}$,

$$
\beta\omega_\mu=\frac{\mu_{\mathrm{chm}}}{k_BT},
$$

so the field is multiplied by $e^{-\mu_{\mathrm{chm}}/(k_BT)}$ on going once around — that multiplier is the fugacity, and the grand-canonical weight $\exp(-(E-\mu_{\mathrm{chm}}N)/(k_BT))$ becomes a statement about turns of the phase: each particle carries one turn's worth of phase, and one turn costs $-\mu_{\mathrm{chm}}/(k_BT)$ of exponent. The two statements of one object: in imaginary time the twist is a holonomy — Matsubara frequencies shifted by the background connection's temporal component around the circle; in real time a frequency — the phase rotating at rate $\mu$. Neither is more fundamental, and the identification $\mu=-\partial_{t'}S$ is what makes them the same number. So a local thermal state is specified by one period and one twist: $\beta$ and $\mu$ are the length and the holonomy of the same circle, not two independent thermodynamic fields — a point has no circle, but it carries the period and twist of its own imaginary-time neighbourhood. A reader who thinks of $\mu$ as a density-like field will over-count the local data; one who thinks of it as a twist will count three.

### 4. Gibbs–Duhem read as a statement about rates

$$
dp_{\mathrm{th}}=s_{\mathrm{ent}}dT+n_{\mathrm{num}}d\mu_{\mathrm{chm}},\qquad w_{\mathrm{fl}}+p_{\mathrm{th}}=Ts_{\mathrm{ent}}+\mu_{\mathrm{chm}}n_{\mathrm{num}},
$$

Gibbs–Duhem and Euler, with $p_{\mathrm{th}}$ the thermal pressure, $s_{\mathrm{ent}}$ the entropy density, $w_{\mathrm{fl}}$ the energy density. Holding $T$ fixed, $n_{\mathrm{num}}=\partial p_{\mathrm{th}}/\partial\mu_{\mathrm{chm}}>0$: a faster phase is a higher pressure at fixed temperature. Holding $\mu$ fixed, $s_{\mathrm{ent}}=\partial p_{\mathrm{th}}/\partial T$ in the temperature variable and $s_{\mathrm{ent}}=-\frac{\beta}{T}\partial p_{\mathrm{th}}/\partial\beta$ in the period variable, where $\partial p_{\mathrm{th}}/\partial\beta<0$ — the pressure falls as the period lengthens, because a longer period is a colder state. The two signs are one statement: pressure rises with both rates, and one rate is written as its reciprocal.

Euler's relation is homogeneity of degree one in the extensive data, and its field content is that the action's density carries no length scale except the mass: a scale-invariant fluid saturates it with $w_{\mathrm{fl}}=3p_{\mathrm{th}}$ and $\mu_{\mathrm{chm}}n_{\mathrm{num}}=0$ — the radiation check — while a massive fluid carries the mass in $\mu_{\mathrm{chm}}$, which is why $\mu$ has a rest-energy offset at zero temperature.

The offset, stated so it is not mistaken for an error: for a non-relativistic condensate the frequency is measured from the rest energy, $\mu_{\mathrm{chm}}=mc^{2}+\frac{1}{2\pi}\omega_\mu$ ($c$ the light speed); the corpus's mass wave number $2\pi\nu_m=2\pi mc$ is exactly this offset written as a rate, which is why the mass term in the density is the same object as the zero of the chemical potential. A reader who forgets the offset finds $\mu_{\mathrm{chm}}=mc^{2}$ for a fluid at rest and concludes the pressure is nonzero at zero temperature.

Two statements, one potential: Euler and Gibbs–Duhem are not independent — the third test of the local-state article, integrability, says they are the same — and because $\mu$ is a derivative of the configuration and not a datum, they constrain nothing the field did not already fix; they are identities of the state, which is why a fitted pressure violates a Maxwell relation somewhere.

## What It Does Not Give

- No equation of state: it does not give $\mu$ as a function of $(T,n_{\mathrm{num}})$; the identification is compatible with every equation of state, saying what $\mu$ *is* at a configuration, not how it varies across them.
- No value: the value is read from the solution, from the phase's rate — the identification is a reading, not a prediction.
- No new conservation law: the conjugate charge is the phase's Noether charge, already derived elsewhere; what is added is that $(\mu,n_{\mathrm{num}})$ is the temporal pair of the guidance relation, so charge conservation and number transport are one statement read twice.
- No fixed sign convention across the corpus: the identification is stated for the convention in which a positive-energy mode's phase decreases, and a reader in the other must carry the sign consistently — the one place where a convention error is invisible in a modulus.
- No extension to a gauge charge without a choice: for a gauged $\mathrm{U}(1)$ the phase is gauge-dependent and $\mu$ is physical only through the twisted boundary condition, gauge invariant precisely because it is a holonomy; the covariant statement is the holonomy, the frequency its flat-space reading.

## Five-Sentence Summary

1. The chemical potential is the rate of the polar word's phase, $\mu_{\mathrm{chm}}=-\partial_{t'}S=\frac{1}{2\pi}\omega_\mu$, the temporal component of the same gradient whose spatial components are the momentum.
2. It is therefore derived and not postulated — a real field has $\mu=0$, no change of it is possible at fixed configuration, and the matrix rung simply repeats the identification four times for four diagonal phases.
3. Around the thermal circle the phase advances by $-\beta\omega_\mu=-\mu_{\mathrm{chm}}/(k_BT)$, so the boundary condition is twisted and the fugacity is the holonomy, making $(\beta,\mu)$ a circumference and a twist rather than two independent fields.
4. Gibbs–Duhem reads as rates — $n_{\mathrm{num}}=\partial p_{\mathrm{th}}/\partial\mu_{\mathrm{chm}}>0$ at fixed $T$, $s_{\mathrm{ent}}=-(\beta/T)\partial p_{\mathrm{th}}/\partial\beta$ with $\partial p_{\mathrm{th}}/\partial\beta<0$ — while Euler's relation is homogeneity, saturating at $w_{\mathrm{fl}}=3p_{\mathrm{th}}$ for radiation and carrying the mass as $\mu$'s rest-energy offset $mc^{2}$.
5. The identification gives no equation of state, no value, no new conservation law, no sign convention and no gauge extension without a choice — it gives the object, and the object is a derivative.

## One-Sentence Version

The chemical potential is the phase's frequency — the temporal partner of the guidance relation $\vec v=\vec\nabla_\Phi S/m$ — hence a derived quantity, a twist of the thermal circle equal to $\mu_{\mathrm{chm}}/(k_BT)$, and an object that constrains nothing beyond what the field already fixes.

## What This Simplification Omits

- The introduction's placement in the three-article chain, the reverse-map comparison, the full continuity-law discussion at the top rung, and the summary, notation table and further reading.

Kept: the identification with the sign argument; the constants table; the independence test with the real-field check and the matrix-rung count; the holonomy, fugacity and doubled-periodicity readings with the over-counting caution; Gibbs–Duhem as rates with both signs and the chain rule; Euler, the scale-invariant saturation and the mass offset with the $2\pi\nu_m$ identification; and all five "does not give" items.
