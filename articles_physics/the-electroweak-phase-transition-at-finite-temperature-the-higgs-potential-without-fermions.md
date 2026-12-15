# __The Electroweak Phase Transition at Finite Temperature: The Higgs Potential Without Fermions__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-electroweak-phase-transition-at-finite-temperature-the-higgs-potential-without-fermions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** At finite temperature the bosonic electroweak model has a thermal Higgs potential obtained from the gauge-boson and scalar loops; there are no spin-half or colour contributions. The one-loop high-temperature potential has a symmetric minimum $h=0$ and a broken minimum, with a cubic barrier from the gauge-boson Matsubara zero modes. The critical temperature and the jump of the order parameter are fixed by $g,g_{\mathrm Y},\lambda$ and the thermal mass parameter.

**The answer.**

$$
\boxed{\;
V_T(h;T)=\frac12\left(-\mu^2+cT^2\right)h^2-ETh^3+\frac{\lambda}{4}h^4+\cdots,\qquad
c=\frac{3\hat g^2+\hat g_{\mathrm Y}^2}{16}+\frac{\lambda}{2},\quad
E=\frac{2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}}{96\pi};\;}
$$

with $\mu^2=\lambda v^2$ and $m_h^2=2\lambda v^2$, so $v=\sqrt{\mu^2/\lambda}$. There is no $y_t^2$ in $c$ and no top loop in $E$; the plasma has no fermions and no colour.

## The Thermal Potential

The one-loop finite-temperature effective potential for the background $h$ (the neutral component expectation value, before shifting to the physical Higgs fluctuation) is

$$
V_T(h;T)=V_0(h)+T^2\sum_{\text{bosons}} n_i\frac{m_i^2(h)}{24}
-\frac{T}{12\pi}\sum_{\text{bosons}} n_i m_i^3(h)+\cdots,
$$

where the sum runs over the four gauge connections and the four real scalar components. The zero-temperature potential is

$$
V_0(h)=-\frac{\mu^2}{2}h^2+\frac{\lambda}{4}h^4
=\frac{\lambda}{4}(h^2-v^2)^2+\text{const}.
$$

The background masses are

$$
m_W^2(h)=\frac{\hat g^2h^2}{4},\quad
m_Z^2(h)=\frac{(g^2+g_{\mathrm Y}^2)h^2}{4},\quad
m_A^2=0,
$$

and the scalar background masses are $m_h^2(h)=3\lambda h^2-\mu^2$ (radial) and $m_\pi^2(h)=\lambda h^2-\mu^2$ (three Goldstones), with $m_\pi^2=0$ at $h=v$.

## The Thermal Mass and Cubic Term

The $T^2$ term from the bosonic sum is

$$
\frac{T^2}{24}\left[6\frac{m_W^2(h)}{h^2}+3\frac{m_Z^2(h)}{h^2}+6\lambda\right]
=\frac{T^2}{24}\left[\frac{3g^2}{2}+\frac{3(g^2+g_{\mathrm Y}^2)}{4}+6\lambda\right]
=\frac{T^2}{2}\left(\frac{3\hat g^2+\hat g_{\mathrm Y}^2}{16}+\frac{\lambda}{2}\right).
$$

Comparing with $\frac12 cT^2h^2$ gives

$$
c=\frac{3\hat g^2+\hat g_{\mathrm Y}^2}{16}+\frac{\lambda}{2}.
$$

The cubic term comes from the zero Matsubara modes of the gauge bosons:

$$
E=\frac{2m_W^3(h)+m_Z^3(h)}{12\pi h^3}
=\frac{2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}}{96\pi}.
$$

Fermions have no zero Matsubara mode, so they would not contribute to the cubic term even if present; here they are absent entirely. The Higgs cubic is already included in the tree potential; the high-temperature expansion above treats the gauge cubic as the leading barrier term.

## The Critical Temperature

For $T$ near the transition the potential is

$$
V_T(h;T)=\frac12\left(-\mu^2+cT^2\right)h^2-ETh^3+\frac{\lambda}{4}h^4 .
$$

The extrema satisfy

$$
h\left[-\mu^2+cT^2-ETh+\lambda h^2\right]=0 .
$$

The symmetric minimum $h=0$ exists for all $T$. The broken minimum $h_b$ and the critical temperature $T_c$ at which $V_T(h_c;T_c)=V_T(0;T_c)=0$ are

$$
h_c=\frac{2ET_c}{\lambda},\qquad
T_c^2=\frac{\mu^2}{c-2E^2/\lambda},\qquad
h_c=\frac{2ET_c}{\lambda}.
$$

The transition is first order in this one-loop calculation: the cubic term produces a barrier and the order parameter jumps from $0$ to $h_c$. The latent heat is the difference of energy densities at $T_c$; the sphaleron is the saddle separating the phases, discussed in [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html). In the bosonic model there is no baryon-number violation: the sphaleron is a gauge-Higgs saddle, not a fermion-number changing process, because there are no fermions.

## Daisy Resummation and Qualifications

At higher temperature the perturbative expansion requires daisy resummation: the thermal masses of the longitudinal gauge bosons and the scalar shift the potential by terms proportional to $T(m_i^3(h,T)-m_i^3(h))$, with $m_i^2(h,T)=m_i^2(h)+c_iT^2$. In the bosonic model the daisies are gauge and scalar only; there is no top or colour daisy. The resummation weakens the first-order barrier, and the transition may become a crossover.

The high-temperature expansion used above is valid for $T\gg m_i(h)$ and fails near the broken minimum when $T\ll m_W$. The full thermal functions are

$$
J_B(y)=\int_0^\infty dx\,x^2\ln\left(1-e^{-\sqrt{x^2+y^2}}\right),\qquad
V_T(h;T)=\frac{T^4}{2\pi^2}\sum_i n_i J_B(m_i^2(h)/T^2),
$$

with no fermionic $J_F$ term because there are no fermions. The cubic term in the high-temperature expansion comes from the small-$y$ expansion of $J_B$.

## The Thermal Effective Potential in Detail

The one-loop finite-temperature effective potential is obtained by summing the free-energy contributions of all bosonic modes in the background of the homogeneous field $h$. In the imaginary-time formalism the Euclidean momentum has a discrete Matsubara frequency $\omega_n=2\pi nT$ for bosons; integrating over the spatial momentum gives the thermal function

$$
J_B(y)=\int_0^\infty dx\,x^2\ln\left(1-e^{-\sqrt{x^2+y^2}}\right),
\qquad y^2=\frac{m^2(h)}{T^2}.
$$

The potential is

$$
V_T(h;T)=V_0(h)+\frac{T^4}{2\pi^2}\sum_i n_i J_B\left(\frac{m_i^2(h)}{T^2}\right),
$$

with integer weights $n_i$ counting the bosonic degrees of freedom. The sum runs over the four gauge connections and the four real scalar components; there is no fermionic $J_F$ term because there are no spin-half fields. The zero-temperature piece is

$$
V_0(h)=-\frac{\mu^2}{2}h^2+\frac{\lambda}{4}h^4
=\frac{\lambda}{4}(h^2-v^2)^2-\frac{\lambda v^4}{4},
$$

with $\mu^2=\lambda v^2$ and $m_h^2=2\lambda v^2$. The constant vacuum energy is dropped.

The high-temperature expansion of the bosonic thermal function is

$$
J_B(y)=-\frac{\pi^4}{45}+\frac{\pi^2}{12}y^2-\frac{\pi}{6}y^3-\frac{1}{32}y^4\ln\frac{y^2}{a_b}+\cdots,
$$

with $a_b$ a numerical constant. Substituting the field-dependent masses gives the potential displayed in the boxed result:

$$
V_T(h;T)=\frac12\left(-\mu^2+cT^2\right)h^2-ETh^3+\frac{\lambda}{4}h^4+\cdots,
$$

where the $T^2$ term comes from the $y^2$ term of $J_B$ and the cubic term from the $-y^3$ term. The coefficients are

$$
c=\frac{3\hat g^2+\hat g_{\mathrm Y}^2}{16}+\frac{\lambda}{2},
\qquad
E=\frac{2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}}{96\pi}.
$$

The displayed $E$ is the gauge-boson contribution to the cubic term. The complete one-loop cubic coefficient also contains a radial-Higgs piece proportional to $m_h^3(h)/h^3$; in the standard treatment this is often included in a total $E$ or kept with the daisy-resummed scalar; the gauge part above is the leading barrier source and the one conventionally quoted when the scalar contribution is treated separately. The three Goldstone background masses vanish at $h=v$ and therefore do not contribute a cubic term at the broken minimum. There is no top-quark or colour contribution to $c$ or $E$.

## The Order of the Transition

The extrema of the potential are found from

$$
\frac{\partial V_T}{\partial h}
=h\left[-\mu^2+cT^2-ETh+\lambda h^2\right]=0.
$$

The symmetric extremum $h=0$ always exists. The broken extrema are the roots of the quadratic in the bracket:

$$
h_\pm=\frac{ET\pm\sqrt{E^2T^2-4\lambda(cT^2-\mu^2)}}{2\lambda}.
$$

A broken minimum exists when $cT^2<\mu^2$ and the discriminant is positive; the barrier between $h=0$ and the broken minimum is present when the cubic term is nonzero. The critical temperature is defined by the coexistence condition $V_T(h_c;T_c)=V_T(0;T_c)$ with $\partial V_T/\partial h|_{h_c}=0$. Using the quartic polynomial,

$$
h_c=\frac{2ET_c}{\lambda},
\qquad
T_c^2=\frac{\mu^2}{c-2E^2/\lambda}.
$$

At $T_c$ the symmetric and broken minima are degenerate and the order parameter jumps from $0$ to $h_c$, so the one-loop transition is first order. The latent heat per unit volume is $\Delta\epsilon=3E T_c h_c^3/2$? More directly it is $T_c\,\Delta s$; the energy difference between the phases at $T_c$ is obtained from the thermodynamic relation $\epsilon=T\,dp/dT-p$ applied to the potential. The cubic term is the source of the barrier and of the first-order character.

The high-temperature expansion is valid for $T\gg m_i(h)$ for all modes included; near the broken minimum at low $T$ the expansion breaks down and the full $J_B$ functions must be used. The transition in the bosonic model is first order in the leading one-loop calculation; daisy resummation and higher-order thermal corrections can weaken the barrier and turn the transition into a crossover for some parameters. The critical temperature and the jump are fixed by $g,g_{\mathrm Y},\lambda,\mu$ (or $v$), and there is no top-quark contribution that would strengthen or weaken the barrier in the Standard Model.

## Daisy Resummation and the Thermal Masses

At temperatures near the transition the longitudinal gauge bosons and the scalar receive thermal masses from the $c_iT^2$ terms; the resummed potential is

$$
V_{\mathrm{daisy}}(h,T)=V_T(h,T)+\sum_i \frac{T}{12\pi}\left[m_i^3(h,T)-m_i^3(h)\right],
$$

with $m_i^2(h,T)=m_i^2(h)+\Pi_i(T)$, where $\Pi_i(T)$ are the thermal self-energies of the bosonic fields. In the bosonic model the self-energies come from gauge and scalar loops only; there is no top quark and no colour. The resummation affects the cubic term and can reduce the strength of the first-order transition; for a light Higgs the transition is a smooth crossover, while for a heavier Higgs it remains first order or becomes a crossover depending on the daisy-resummed parameters. The sphaleron, discussed in [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html), is the static saddle separating the symmetric and broken phases; in the bosonic model it is a gauge–Higgs configuration, and there is no baryon-number violation associated with it because there are no fermions and hence no fermion-number current.

## Additional Structural Notes

## Thermodynamics of the Transition

The finite-temperature effective potential defines the pressure $p=-V_T$ and the energy density $\epsilon=T\partial p/\partial T-p$; at the critical temperature the two phases have equal pressure and the latent heat is $T_c$ times the entropy difference. In the one-loop high-temperature potential the cubic term produces a barrier between $h=0$ and the broken minimum, so the transition is first order: the order parameter jumps from zero to $h_c=2ET_c/\lambda$ and the energy density has a discontinuity. The symmetric phase has $h=0$ and the broken phase has $h\ne0$; the sphaleron is the static saddle of the energy functional separating them. In the bosonic model the sphaleron is a gauge–Higgs configuration with a finite energy of order $4\pi v/g$ times a numerical function of $\lambda/g^2$; it carries no fermion number because there is no fermion-number current and no chiral anomaly. The transition temperature and the sphaleron energy are fixed by $g,g_{\mathrm Y},\lambda$ and $v$. The daisy resummation of the longitudinal gauge bosons and the scalar shifts the cubic term and can weaken the barrier; for a light Higgs the transition becomes a smooth crossover, while for a heavier Higgs the first-order character can survive the resummation. The high-temperature expansion is valid for $T\gg m_i(h)$ and must be replaced by the full bosonic thermal functions near the broken minimum at low temperature. There are no fermion or colour contributions to the pressure, entropy, energy density, latent heat or sphaleron energy; the thermodynamics is entirely bosonic.

## Checks on the Finite-Temperature Potential

First, the thermal potential is $V_T=\frac12(-\mu^2+cT^2)h^2-ETh^3+\frac{\lambda}{4}h^4$ with $c=(3\hat g^2+\hat g_{\mathrm Y}^2)/16+\lambda/2$ and the gauge cubic $E=[2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}]/(96\pi)$. Second, the background masses are $m_W=\hat g\,h/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,h/2$, $m_A=0$, and the radial and three Goldstone scalar masses. Third, the critical point is $h_c=2ET_c/\lambda$ and $T_c^2=\mu^2/(c-2E^2/\lambda)$, and the one-loop transition is first order. Fourth, there are no spin-half or colour contributions to $c$, $E$, $J_B$ or the daisies. Fifth, the sphaleron is a gauge–Higgs saddle with no baryon-number violation because there are no fermions. Sixth, the high-temperature expansion is valid for $T\gg m_i$ and daisy resummation is needed near the transition. These checks confirm that the finite-temperature electroweak transition in the bosonic model is governed by gauge and scalar loops only and that its barrier, critical temperature and order follow from the four bosonic parameters.

## Checks

1. $V_T=\frac12(-\mu^2+cT^2)h^2-ETh^3+\frac{\lambda}{4}h^4$; $c=(3\hat g^2+\hat g_{\mathrm Y}^2)/16+\lambda/2$; $E=[2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}]/(96\pi)$.
2. Background masses $m_W=\hat g\,h/2$, $m_Z=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,h/2$, $m_A=0$; scalar radial and three Goldstone masses.
3. Critical point $h_c=2ET_c/\lambda$, $T_c^2=\mu^2/(c-2E^2/\lambda)$; one-loop transition first order.
4. No spin-half or colour contributions to $c$, $E$, $J_B$ or daisies.
5. Sphaleron is a gauge-Higgs saddle; no baryon-number violation without fermions.
6. High-temperature expansion valid $T\gg m_i$; daisy resummation needed near transition.

## Summary

At finite temperature the bosonic electroweak model has a thermal Higgs potential from gauge-boson and scalar loops only. The high-temperature potential has thermal mass $cT^2$ and gauge cubic $-ETh^3$, producing a first-order one-loop transition with critical temperature $T_c^2=\mu^2/(c-2E^2/\lambda)$ and jump $h_c=2ET_c/\lambda$.

There are no fermion or colour contributions. Daisy resummation modifies the transition and can make it a crossover. The sphaleron is a gauge-Higgs barrier, not a baryon-number-violating process, because there are no fermions.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $h$ | Background neutral scalar expectation |
| $T$ | Temperature |
| $c$ | Thermal mass coefficient |
| $E$ | Cubic coefficient |
| $T_c$ | Critical temperature |
| $J_B$ | Bosonic thermal function |

## Further Reading

- [The Bosonic Electroweak Thermodynamics](the-bosonic-electroweak-thermodynamics-the-gauge-higgs-plasma-and-the-electroweak-phase-transition.html). The plasma and phase-transition overview.
- [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html). The saddle without fermions.
- [The One-Loop Effective Potential of the Bosonic Electroweak Model](the-one-loop-effective-potential-of-the-bosonic-electroweak-model-the-coleman-weinberg-term-without-the-top.html). The zero-temperature counterpart.
