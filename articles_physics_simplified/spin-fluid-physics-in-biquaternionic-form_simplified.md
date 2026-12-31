# __Spin Fluid Physics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/spin-fluid-physics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A fluid whose elements carry spin has a second conserved quantity and therefore two currents — the energy-momentum element and the spin element — and its new thermodynamic variable is the spin polarization $\omega_{k\jmath}$ (an antisymmetric array of six independent components: three rotations and three boosts), conjugate to the spin potential $\mu_{\mathrm{spn}}$; the article's most useful content is the caution that $\partial p_{\mathrm{th}}/\partial\omega_{k\jmath}\neq S_{\Psi,k\jmath}$ in general — the identity holds only on the equilibrium surface, and a closure that assumes it has assumed away the physics.

## The Load-Bearing Ideas

### 1. Two potentials, and the first law with a third term

$$
dw_{\mathrm{fl}}=T\,ds_{\mathrm{ent}}+\mu_{\mathrm{chm}}\,d\rho_{\mathrm{num}}+\tfrac12\omega_{k\jmath}\,dS_{\Psi,k\jmath},
$$

with $w_{\mathrm{fl}}$ the energy density, $T$ the temperature, $s_{\mathrm{ent}}$ the entropy density, $\mu_{\mathrm{chm}}$ the chemical potential, $\rho_{\mathrm{num}}$ the number density, $S_{\Psi,k\jmath}$ the spin density and every index low — the first law for a spin fluid, whose third term a spinless fluid does not have; the factor one half counts the antisymmetric pairs once.

The spin potential is not the angular velocity. $\mu_{\mathrm{spn}}=(\partial w_{\mathrm{fl}}/\partial\rho_{\mathrm{num,spn}})_{s_{\mathrm{ent}},\rho_{\mathrm{num}}}$ ($\rho_{\mathrm{num,spn}}$ the number density of polarized elements) measures how much energy one more polarized element costs, whereas $\omega_{k\jmath}$ measures how fast the frame turns; the two are equal in equilibrium and different off it — the distinction the closure caution turns on. The state is the pointwise temperature, the chemical potential and the spin potential, and the equation of state is the earlier one with a third variable:

$$
p_{\mathrm{eff}}=p_{\mathrm{th}}\bigl(\rho_{\mathrm{num}},\beta,\mu_{\mathrm{spn}}\bigr)+p_{\mathrm{qnt}}\bigl(\rho_{\mathrm{num}}\bigr),
$$

the quantum part unchanged because it depends on the density alone, the thermal part gaining the spin potential through the polarization's contribution to the energy.

### 2. The polarization element, and the two- against three-index split

The polarization is the rotor's generator read as a thermodynamic variable. With the rotor $\tilde u_{\mathrm r}$ and its generator $\tilde\omega_\Psi=\tfrac12\omega_{k\jmath}\tilde e_{k\jmath}$ (the antisymmetric part of the algebra's basis),

$$
\tilde S_{\Psi,k}=\frac{1}{4\pi}\,\tilde u_{\mathrm r}\tilde e_{k\jmath}\tilde u_{\mathrm r}^{\natural}\,\omega_{k\jmath},
$$

the rotor conjugating the generator into the fluid's frame and the factor $\frac{1}{4\pi}$ making the components angular momenta — the spin element is what the rotor looks like when summed over a volume. Write $S_{\Psi,k\jmath}\equiv S_{\Psi,t,k\jmath}$: the two-index object is the angular momentum in the $\upsilon\jmath$ plane per unit proper volume, and the current carries three labels — one for the transport direction and two for the plane. Every thermodynamic relation uses the two-index density and every conservation or transport equation the three-index current, and the distinction is not bookkeeping: $\omega_{k\jmath}$ has two indices, so only the two-index object can be contracted with it. The rotor has norm one, so the spin element is regular as long as the rotor is; on the zero-divisor cone its quaternionic norm vanishes and the polarization has no inverse, and a fluid expansion around a degenerate polarization is not the same expansion. (The spin here is the rotor's; the Proca spin is a different representation — a two-form, the antisymmetric part of the bilinear, with rank two rather than one — and a reader who carries this article's polarization equation to the Proca rung will get the rank wrong.)

### 3. Rotation and polarization are different variables, tied only in equilibrium

$$
\omega_{\mathrm{vrt},\imath\jmath}=\partial_{\imath}v_{\Phi,\jmath}-\partial_{\jmath}v_{\Phi,\imath}
$$

is the antisymmetric part of the flow's gradient; the polarization $\omega_{k\jmath}$ says how the elements spin about their own centres. A fluid can rotate without polarized elements and be polarized without rotating, and the labels ($\mathrm{vrt}$ on the vorticity) keep the two apart. Local equilibrium ties them:

$$
\mu_{\mathrm{eq},\mathrm{spn}}=\frac{f_{\mathrm{vrt},\mathrm{frq},\mathrm{mag}}}{2},\qquad P_{\mathrm{pol}}=\tanh\Bigl(\frac{\mu_{\mathrm{eq},\mathrm{spn}}}{T}\Bigr),
$$

with $f_{\mathrm{vrt},\mathrm{frq},\mathrm{mag}}$ the rotation vector's frequency magnitude and $P_{\mathrm{pol}}$ one element's polarization. At $f_{\mathrm{vrt},\mathrm{frq},\mathrm{mag}}=6.454\times10^{-22}$ and $T=4.901\times10^{-21}$ the polarization is $0.065\,738$ — a rotation fast by hadronic standards polarizes the fluid only weakly — and at $f_{\mathrm{vrt},\mathrm{frq},\mathrm{mag}}=2.151\times10^{-21}$ it is $0.215\,946$. The relation is the equilibrium one, used only to identify the equilibrium polarization; off equilibrium the two differ by the polarization's own relaxation. The energy density gains the spin-rotation coupling $e_{\mathrm{rot}}=-\tfrac12\omega_{\mathrm{vrt},k\jmath}S_{\Psi,k\jmath}$ — a polarized element aligned with the rotation sits lower in energy, a misaligned one higher; the replacement of the angular velocity by the vorticity is valid only in local equilibrium.

### 4. Spin gradients feed the stress and the production

A polarization gradient is a gradient of an intensive variable and contributes to the stress, $\tilde\Sigma_{\Psi,\mathrm{spn}}=-(\partial_{\imath}\mu_{\mathrm{spn}})\tilde S_{\Psi,k}$ in the first-order form, whose divergence is the force a polarization gradient exerts on the flow (the display is schematic in its indices; the full index algebra is bookkeeping without physics). So the flow and the spin cannot be solved separately — the two are one system, which is the sense in which spin fluid physics is not ordinary fluid physics with an extra field. The spin's contribution to the production is

$$
\sigma_{\mathrm{ent,spn}}=\frac{1}{T}\kappa_{\mathrm{spn}}\bigl(\partial_{\imath}\mu_{\mathrm{spn}}\bigr)\bigl(\partial_{\imath}\mu_{\mathrm{spn}}\bigr)\ \ge0,
$$

($\kappa_{\mathrm{spn}}$ the spin diffusion coefficient) — a square, its sign the non-negativity of $\kappa_{\mathrm{spn}}$, and the current stays Hermitian so the entropy article's declaration covers this term without a fresh $\mathrm{Re}$.

### 5. Diffusion and relaxation: the coefficient is one fact, twice

$$
J_{\Psi,\mathrm{spn},k}=-\kappa_{\mathrm{spn}}\partial_{\imath}\mu_{\mathrm{spn}},
$$

the same coefficient as in the production — one fact: a current proportional to a gradient produces entropy proportional to the gradient squared, and the second law fixes the sign. Combining with the conservation law and dividing by the susceptibility $\chi_{\mathrm{spn}}=\partial S_{\Psi}/\partial\mu_{\mathrm{spn}}$ gives

$$
\partial_t\mu_{\mathrm{spn}}=D_{\mathrm{spn}}\partial_{\imath}\partial_{\imath}\mu_{\mathrm{spn}}+\text{relaxation},\qquad D_{\mathrm{spn}}=\frac{\kappa_{\mathrm{spn}}}{\chi_{\mathrm{spn}}},
$$

written on the potential because that is the scalar the two-index object cannot carry alone — the diffusion length over a time $\tau$ is $\ell_{\mathrm{spn}}=\sqrt{D_{\mathrm{spn}}\tau}$, the length over which a polarization disturbance is felt. Writing the equation in the density instead of the potential is where the spin channel's index bookkeeping usually goes wrong: two indices on the left and none on the right is a type error, not a shorthand.

Relaxation, in the relaxation-time approximation quoted as standard:

$$
\frac{d}{dt}\bigl(S_{\Psi,k,k\jmath}-S_{\Psi,\mathrm{eq},k,k\jmath}\bigr)=-\frac{1}{\tau_{\mathrm{spn}}}\bigl(S_{\Psi,k,k\jmath}-S_{\Psi,\mathrm{eq},k,k\jmath}\bigr),
$$

the spin channel's answer to the shear's viscosity, whose content is one number: how long a polarized element remembers its polarization. With $\tau_{\mathrm{spn}}=1.234\times10^{19}=1.23416\times10^{19}$ the surviving fraction is $e^{-1}=0.367\,879$ after $1.234\times10^{19}$, $0.135\,335$ after $2.468\times10^{19}$, $0.018\,316$ after $4.937\times10^{19}$ and $4.540\times10^{-5}$ after $1.234\times10^{20}$ — the polarization is gone after a few relaxation times, which is why this is a description of the early stage of a collision and not its late stage. The relaxation term adds to $\sigma_{\mathrm{ent}}$ a piece proportional to the departure squared over $\tau_{\mathrm{spn}}T$, so the decay of the polarization heats the fluid as the decay of a shear does — separate squares of the same second law, counted separately. A first-order theory with a diffusive spin current and no relaxation is parabolic and acausal, exactly as first-order heat conduction is; $\tau_{\mathrm{spn}}$ is what makes the spin channel hyperbolic.

### 6. The caution: why the differential relations do not close

$\partial p_{\mathrm{th}}/\partial\omega_{k\jmath}=S_{\Psi,k\jmath}$ is a thermodynamic identity of the *equilibrium state*, not of the fluid equations. In equilibrium the pressure is a function of the complete set of state variables, so the derivative is a genuine partial one; off equilibrium the pressure is a *functional* of the state's history through the relaxation, so the left side is not defined as a partial derivative and the equality has no content:

$$
\frac{\partial p_{\mathrm{th}}}{\partial\omega_{k\jmath}}\neq S_{\Psi,k\jmath}\qquad\text{when }\omega_{k\jmath}\neq\omega_{\mathrm{eq},k\jmath},
$$

the two sides being different objects rather than two values of one — the left the derivative of the equation of state along the equilibrium surface, the right the actual spin density, which relaxes towards that surface at its own rate. The surface is where the measurements are: the $\Lambda$ hyperon's polarization and vector-meson spin alignment in a heavy-ion collision are read as the polarization the local vorticity and temperature fix, at $\mu_{\mathrm{spn}}=\omega/(4\pi)$ and $\tanh(\mu_{\mathrm{spn}}/T)$.

The count:

| Quantity | Count |
|---|---|
| Components of the flow element | $4$ |
| Temperature and chemical potential | $2$ |
| Components of the spin density | $6$ |
| The pressure and the energy density | $2$ |
| Unknowns | $14$ |
| Conservation of the energy-momentum element | $4$ |
| Conservation of the spin element | $6$ |
| The equation of state, $p$ and $w_{\mathrm{fl}}$ as functions of $T$ and $\mu$ | $2$ |
| The unit norm of the flow | $1$ |
| The second law | $0$ (it constrains, it does not determine) |
| Relations | $13$ |

The deficit is $14-13=1$, and the missing relation is the constitutive one for the spin — the spin current in terms of the polarization's gradient, which also fixes the polarization's relaxation. It cannot be supplied by the equilibrium identity, because that identity would replace six unknowns by the derivative of one function and leave the relaxation time undetermined. Substituting it adds no equation at all: it removes six unknowns, so the eight remaining are held by thirteen relations and the system is over-determined by five, the six spin conservation laws becoming six constraints on the flow. A generic flow satisfies none of them, so the "solution" is a flow slaved to its own polarization: parabolic, acausal, and correct only on the equilibrium surface where the constraints degenerate — which is why the shortcut is tempting and why it fails, exact on the surface and off it not even a consistent truncation. The identity is a *diagnostic* — a measurement of one side checks the other — and the *target* of the relaxation equation; using it as a definition is the error, using it as the relaxation's fixed point is the method.

What the spin sector needs instead: a constitutive law $J_{\Psi,\mathrm{spn},k}=-\kappa_{\mathrm{spn}}\partial_{\imath}\mu_{\mathrm{spn}}+\cdots$ that introduces the current as a new field, and the Israel–Stewart resolution applied to the spin channel as it is applied to heat: the current becomes an independent variable, its relaxation equation $\tau_{\mathrm{spn}}\dot J_{\Psi,\mathrm{spn},k}+J_{\Psi,\mathrm{spn},k}=-\kappa_{\mathrm{spn}}\partial_{\imath}\mu_{\mathrm{spn}}$ supplies the missing relation, and each field the relaxation equation introduces arrives with the equation that determines it, so the deficit is carried along rather than closed. What finally removes it is a modelling choice and not a dynamical equation — the spin equation of state, or the convention fixing which of the two spin tensors is physical — and the article says so rather than presenting a closed system it has not got. $\kappa_{\mathrm{spn}}$, $\tau_{\mathrm{spn}}$ and the spin-rotation coupling remain parameters, constrained in sign by the second law and in no other way here.

### 7. The charged spin-half fluid, and where the charge enters

The charged equations differ from the free ones in **one place**: $\partial_{\imath}\theta_{\mathrm{pha}}\mapsto\partial_{\imath}\theta_{\mathrm{pha}}+2\pi\varkappa A_{\imath}$, with $eA_0$ in the chemical potential. Continuity, spin transport and the quantum stress are **copied from the free page** — the charge couples to the phase, never to the amplitude.

## What the Article Does Not Claim

- That the spin channel closes — the deficit is carried, not removed; the final step is a modelling choice.
- That the Proca spin is this spin — different representation, different rank.
- That the coefficients are computed, or that the two-fluid model's spin structure or the spin's coupling to the heat channel beyond existence has been written.
- That the equilibrium identity is a definition — it is a diagnostic and a fixed point.

## The Probability Fluid and the Pilot Wave

The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The spin fluid is one reading and the probability pair is another: the pair $(\rho_{\mathrm{num}},\vec j)$ and the guidance at the spinor rung are single because the conserved current is single, and the three choices of the spin-fluid transport belong to the spin fluid and not to the pair.

## Five-Sentence Summary

1. A spin fluid has two currents and two intensive variables — temperature and the spin potential conjugate to the antisymmetric polarization — and its first law carries the extra term $\tfrac12\omega_{k\jmath}dS_{\Psi,k\jmath}$.
2. The polarization is the rotor's generator read as a density, with a two-index density distinguished from a three-index current, and it is regular only while the rotor is on the non-degenerate part of the algebra.
3. Vorticity and polarization are distinct variables, tied only in equilibrium where $\mu_{\mathrm{eq,spn}}=f/2$ gives polarizations of $0.065\,738$ and $0.215\,946$ at the two quoted frequencies, and the spin-rotation coupling lowers the energy of an aligned element.
4. A polarization gradient feeds the stress and produces entropy as a square with coefficient $\kappa_{\mathrm{spn}}$, the same coefficient that carries the diffusive current with $D_{\mathrm{spn}}=\kappa_{\mathrm{spn}}/\chi_{\mathrm{spn}}$, while the relaxation on $\tau_{\mathrm{spn}}=1.234\times10^{19}$ erases the polarization in a few relaxation times.
5. The equilibrium identity $\partial p_{\mathrm{th}}/\partial\omega_{k\jmath}=S_{\Psi,k\jmath}$ cannot close the equations — the count leaves one relation missing, and substituting the identity over-determines the system by five — so the closure must come from a constitutive law and an Israel–Stewart relaxation equation for the spin current.

## One-Sentence Version

A spin fluid adds a polarization and its conjugate spin potential to the local state, and while the equilibrium identity between the pressure's polarization derivative and the spin density is exact on the equilibrium surface it cannot close the fluid equations — the count is short one relation, and the identity's use as a definition over-determines the system — so the spin channel needs its own constitutive law and relaxation time.

## What This Simplification Omits

- The introduction's map of which neighbouring article owns which object, the detailed index algebra of the spin gradient's stress term, the derivation of the diffusion equation from the balance, the second-order counting after the Israel–Stewart substitution in full, and the summary, notation table and further reading.

Kept: the first law and the two potentials with their difference; the equation of state; the polarization element with the density/current split and the degenerate-cone restriction, plus the Proca caveat; the vorticity distinction with the equilibrium tie and both polarization numbers; the spin-rotation coupling; the stress term and the production; the diffusion with $D_{\mathrm{spn}}$ and $\ell_{\mathrm{spn}}$; the relaxation with all four fractions and its two consequences; the caution with the full count table, the over-determination argument and the diagnostic/fixed-point rule; and the Israel–Stewart resolution with its open modelling step.
