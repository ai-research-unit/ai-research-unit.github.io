# __The Equation of State and the Barotropic Condition (simplified)__

----> <a href="../articles_physics/the-equation-of-state-and-the-barotropic-condition.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The law of state $p_{\mathrm{th}}=p_{\mathrm{th}}(\rho_{\mathrm{mass}},s_{\mathrm{spc}})$ is what closes Euler and continuity, and barotropicity — pressure a function of the density alone — is a closure condition, not a thermodynamic one: it removes the independent entropy, drops the count from five to four, and exactly removes the baroclinic torque $\vec\nabla_\Phi\rho_{\mathrm{mass}}\times\nabla p_{\mathrm{th}}/\rho_{\mathrm{mass}}^{2}$ that would otherwise generate vorticity from rest.

**Symbols:** $p_{\mathrm{th}}$ thermodynamic pressure, $\rho_{\mathrm{mass}}$ mass density, $s_{\mathrm{spc}}$ specific entropy; $c_{\mathrm{s}}^{2}=(\partial p_{\mathrm{th}}/\partial\rho_{\mathrm{mass}})_{s_{\mathrm{spc}}}$ the squared sound speed; $t'$ time, $\vec v$ velocity, $\vec\omega_{\mathrm{vrt}}$ vorticity, $\vec\nabla_\Phi$ the material gradient; $h$ specific enthalpy, $T$ temperature; $\kappa$ a constant, $\gamma$ the polytropic exponent; $\mu_{\mathrm{mol}}$ the mean molecular weight, $m_{\mathrm{mrk}}$ a marker mass, $g$ a coupling; $\rho_{\mathrm{num}}$ number density; $\chi$ an extra state variable; $Q_{\mathrm{kor}}$ the second-gradient (Korteweg) term.

## The Load-Bearing Ideas

### 1. The two variables, and what the condition restricts

A general fluid's pressure depends on density and entropy, $p_{\mathrm{th}}=p_{\mathrm{th}}(\rho_{\mathrm{mass}},s_{\mathrm{spc}})$; the squared sound speed is $c_{\mathrm{s}}^{2}=(\partial p_{\mathrm{th}}/\partial\rho_{\mathrm{mass}})_{s_{\mathrm{spc}}}$, the derivative at fixed entropy. That makes five continuous data at a point — density, three velocity components, specific entropy — and a barotropic fluid four, because the entropy is no longer independent: that is the whole content of the condition. It is a restriction on the fluid, not on its flow: it does not say the flow is isentropic, only that the pressure does not care — a barotropic flow can still change its entropy locally through dissipation.

### 2. The baroclinic torque, and Gibbs–Duhem

The vorticity equation of an inviscid fluid is $\partial_{t'}\vec\omega_{\mathrm{vrt}}=\vec\nabla_\Phi\times(\vec v\times\vec\omega_{\mathrm{vrt}})+\frac{\vec\nabla_\Phi\rho_{\mathrm{mass}}\times\nabla p_{\mathrm{th}}}{\rho_{\mathrm{mass}}^{2}}$; the last term is the baroclinic torque, the only source of vorticity in a flow starting from rest, and it vanishes exactly when the two gradients are parallel — the case for a barotropic fluid. The exact condition is Gibbs–Duhem and barotropicity is its strong form: the pressure force per unit mass is $\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}=\vec\nabla_\Phi h-T\nabla s_{\mathrm{spc}}$ with $\mathrm{d}h=T\,\mathrm{d}s_{\mathrm{spc}}+\mathrm{d}p_{\mathrm{th}}/\rho_{\mathrm{mass}}$, so it is a gradient exactly when the flow is isentropic, $\vec\nabla_\Phi s_{\mathrm{spc}}=\vec 0$, and barotropicity is sufficient for that. A baroclinic flow started from rest becomes rotational, so barotropicity suffices for a flow to stay irrotational if it starts irrotational; the converse fails, since a barotropic flow can be rotational if vorticity is given at the start. The three obstructions usually stated independently are not independent: baroclinicity manufactures vorticity and viscosity manufactures entropy, so a fluid failing one tends to fail another.

### 3. The barotropic families: one exponent

With the polytropic law $p_{\mathrm{th}}=\kappa\rho_{\mathrm{mass}}^{\gamma}$, the sound speed follows from the exponent alone, $c_{\mathrm{s}}^{2}=\kappa\gamma\rho_{\mathrm{mass}}^{\gamma-1}$.

| Fluid | $\gamma$ | $p_{\mathrm{th}}$ | $c_{\mathrm{s}}^{2}$ |
| --- | --- | --- | --- |
| Isothermal gas | $1$ | $\kappa\rho_{\mathrm{mass}}$ | $\kappa$ |
| Degenerate electron gas, relativistic | $4/3$ | $\kappa\rho_{\mathrm{mass}}^{4/3}$ | $\frac43\kappa\rho_{\mathrm{mass}}^{1/3}$ |
| Degenerate electron gas, non-relativistic | $5/3$ | $\kappa\rho_{\mathrm{mass}}^{5/3}$ | $\frac53\kappa\rho_{\mathrm{mass}}^{2/3}$ |
| Quadratic law | $2$ | $\kappa\rho_{\mathrm{mass}}^{2}$ | $2\kappa\rho_{\mathrm{mass}}$ |

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

The isothermal case has constant sound speed: a gas at one temperature has $p_{\mathrm{th}}=\rho_{\mathrm{mass}}T/(\mu_{\mathrm{mol}}\times3.04\times10^{-20})$ and $c_{\mathrm{s}}^{2}=T/(\mu_{\mathrm{mol}}\times3.04\times10^{-20})$, so $\gamma=1$. Degeneracy pressure has $\gamma=5/3$ for non-relativistic and $\gamma=4/3$ for ultra-relativistic electrons, and the two exponents give the Chandrasekhar mass its value: stable at $5/3$, marginal at $4/3$. The quadratic case is a medium with pairwise interaction: a contact interaction gives $p_{\mathrm{th}}=\frac g2\rho_{\mathrm{num}}^{2}=\frac{g}{2m_{\mathrm{mrk}}^{2}}\rho_{\mathrm{mass}}^{2}$, so $\gamma=2$. The four rows are one family with one parameter, and the physics is in which parameter nature picks — which is why the later article writes the nonlinear wave equation with a single function $V(\rho_{\mathrm{num}})$.

### 4. Where it fails, and what the force contains

Barotropicity fails wherever a second thermodynamic variable is carried and matters: combustion's mixture fraction, a stellar interior's radiative flux and temperature gradient, the ocean's salinity and temperature. The failing fluid carries $\chi$ with its own equation $\partial_{t'}\chi+\vec v\cdot\nabla\chi=\text{(source)}$ and pressure $p_{\mathrm{th}}(\rho_{\mathrm{mass}},\chi)$; the count is five again, and the fluid is outside the class while the source does not drive $\chi$ to a function of $\rho_{\mathrm{mass}}$. So the condition is about closure: a fluid is barotropic when its state is one-dimensional, and a two-variable state is one degree of freedom more than the count allows, with no target in the field. It constrains one term and not the force: a body force is a function of position, a capillary (Korteweg) stress depends on density gradients, and the force per unit mass can be $-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}-\vec\nabla_\Phi Q_{\mathrm{kor}}$ with $Q_{\mathrm{kor}}$ the second-gradient term — the first term is the pressure's, the second the medium's. A pressureless medium is barotropic in the strongest sense, $p_{\mathrm{th}}=0$ everywhere, and can still carry a force not local in the density: barotropicity is necessary for the image, not sufficient.

### 5. The count

| Rung | Data | Removed by |
| --- | --- | --- |
| General fluid | $5$ | — |
| Barotropic fluid | $4$ | this article: no independent entropy |
| Barotropic irrotational fluid | $2$ | the vorticity article: velocity is a gradient |

Two rungs and not one, because neither condition implies the other: a barotropic fluid can be rotational and an irrotational fluid can be baroclinic; the ladder is a conjunction, and the later article's map is defined on the bottom rung only. An amplitude has two real data, a modulus and an argument, and the bottom rung has density and potential: that correspondence of counts is the whole scope of the reverse map.

## What the Article Does Not Claim

It does not claim barotropic fluids are rare: they are the norm in the applications that use them, and the table is short because the physics is short. It does not claim a baroclinic fluid has no wave equivalent: it claims only that it is outside the class on which the next article's map is defined. It does not claim the second-gradient term is a pressure: it is the divergence of a stress, a different object. It does not claim the barotropic condition is a thermodynamic statement: it is a closure condition. It does not claim the obstructions are independent: baroclinicity manufactures vorticity and viscosity manufactures entropy. It does not claim barotropicity is sufficient for the image: it is necessary and not sufficient. It does not claim the three conditions are separate hypotheses, nor that barotropicity implies an isentropic flow.

## Five-Sentence Summary

1. The law of state is what closes Euler and continuity, and its two variables give a general fluid five data and a barotropic fluid four.
2. The baroclinic torque $\vec\nabla_\Phi\rho_{\mathrm{mass}}\times\nabla p_{\mathrm{th}}/\rho_{\mathrm{mass}}^{2}$ is the only source of vorticity from rest, and barotropicity removes it.
3. Gibbs–Duhem makes the pressure force a gradient exactly when the flow is isentropic, and barotropicity is its strong sufficient form.
4. One polytropic exponent fixes pressure and sound speed, covering isothermal, degenerate relativistic and non-relativistic, and quadratic laws.
5. The condition is a closure condition that constrains only the pressure term, leaving body forces and Korteweg stresses untouched and the ladder at two conditions.

## One-Sentence Version

The equation of state closes the fluid, and barotropicity — pressure a function of density alone — is a closure condition that removes the independent entropy, kills the baroclinic torque, and leaves the necessary but not sufficient condition for a two-data description.

## What This Simplification Omits

- The two-dimensional curl derivation; the corpus-position framing; the notation table and further reading; the summary's restatement; the details of the failing-fluid examples.

Kept: the claim; the symbol list; the two variables and sound speed; the baroclinic torque and Gibbs–Duhem; both tables with all four polytropic rows and the $p_{\mathrm{th}}$ values; the failure cases; the Korteweg force split; both count tables; every non-claim.
