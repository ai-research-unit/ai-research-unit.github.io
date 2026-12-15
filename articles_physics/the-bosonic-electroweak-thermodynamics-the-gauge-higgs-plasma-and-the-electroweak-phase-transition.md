# __The Bosonic Electroweak Thermodynamics: The Gauge-Higgs Plasma and the Electroweak Phase Transition__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-bosonic-electroweak-thermodynamics-the-gauge-higgs-plasma-and-the-electroweak-phase-transition_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** The bosonic electroweak plasma has twelve degrees of freedom both above and below the breaking scale: four massless vector polarisations plus four real scalar components in the symmetric phase, and three massive vectors at three polarisations, the photon at two and one Higgs at one in the broken phase. The high-temperature effective potential includes gauge-boson and scalar thermal terms but no spin-half contribution; the gauge-boson cubic term produces a barrier and a first-order critical temperature in the one-loop calculation.

**The answer.** With $t=\ln\mu$ replaced by temperature and $h$ the background Higgs,

$$
\boxed{\;
V_T(h;T)
=\frac12\bigl(-\mu^2+cT^2\bigr)h^2-E\,T\,h^3+\frac{\lambda}{4}h^4+\cdots,
\qquad
c=\frac{3\hat g^2+\hat g_{\mathrm Y}^2}{16}+\frac{\lambda}{2},
\qquad
E=\frac{2g^3+\bigl(g^2+g_{\mathrm Y}^2\bigr)^{3/2}}{96\pi} .\;}
$$

There is no $y_t^2/4$ in $c$ and no top loop in $E$; the only terms are gauge-boson and scalar loops.

## The Plasma Content

| Phase | Massless vectors | Massive vectors | Scalars | $g_*$ |
|---|---:|---:|---:|---:|
| symmetric, $T\gg v$ | $4\times2=8$ | $0$ | $4$ real | $12$ |
| broken, $T\ll v$ | $1\times2=2$ | $3\times3=9$ | $1$ (Higgs) | $12$ |

The symmetric phase has four massless gauge connections (two polarisations each) and four real scalar components. In the broken phase the three Goldstones are eaten by $W_{\pm}$ and $Z$, giving three massive vectors with three polarisations each, while the photon remains with two and the Higgs with one. The total is twelve in both phases. There are no spin-half species and no colour species in the plasma.

The pressure and energy density follow from the free energy:

$$
F=-T\ln Z,\qquad
p=-\frac{\partial F}{\partial V},\qquad
\varepsilon=T^2\frac{\partial}{\partial T}\left(\frac{p}{T}\right).
$$

For a free gas of twelve bosonic degrees of freedom, $p=\frac{\pi^2}{90}g_*T^4$, $\varepsilon=\frac{\pi^2}{30}g_*T^4$ at high temperature, with corrections from the gauge and scalar masses. There is no Fermi-Dirac term and no colour factor.

## The High-Temperature Potential

At high temperature the one-loop effective potential for the background $h$ is obtained from the same bosonic loops that give the zero-temperature effective potential:

$$
V_T(h;T)=V(h)+\frac{T^2}{24}\sum_i n_i m_i^2(h)
-\frac{T}{12\pi}\sum_i n_i m_i^3(h)+\cdots,
$$

where the sum runs over bosonic degrees of freedom: the four gauge fields (with masses $m_W(h)=\hat g\,h/2$, $m_Z(h)=\sqrt{\hat g^2+\hat g_{\mathrm Y}^2}\,h/2$, $m_A=0$) and the scalar doublet (with the radial and three Goldstone background masses). The $T^2$ term gives the Debye mass

$$
cT^2=\frac{T^2}{24}\left[3\left(2m_W^2(h)+m_Z^2(h)\right)/h^2+\ldots\right]+\frac{\lambda}{4}T^2,
$$

which evaluates to the $c$ in the boxed answer. The cubic term comes from the nonzero Matsubara zero modes of the bosons:

$$
E=\frac{2m_W^3+m_Z^3}{12\pi v^3}
=\frac{2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}}{96\pi}.
$$

No spin-half loop contributes: in the Standard Model the top quark (with colour multiplicity three) adds $+y_t^2T^2/4$ to $c$ and no cubic term (fermions have no zero Matsubara mode), and it is absent here. There is no colour contribution either.

## The Phase Transition

The potential

$$
V(h;T)=\frac12\bigl(-\mu^2+cT^2\bigr)h^2-ETh^3+\frac{\lambda}{4}h^4
$$

has a symmetric minimum $h=0$ and, for temperatures below a critical value, a broken minimum $h\neq0$. At the critical temperature the two minima are degenerate. Solving $V(h_c;T_c)=0$ and $V'(h_c;T_c)=0$ gives

$$
h_c=\frac{2ET_c}{\lambda},\qquad
T_c^2=\frac{\mu^2}{c-2E^2/\lambda}.
$$

The barrier between the minima is produced by the cubic term $-ETh^3$, which is present because the gauge bosons are bosons; thus the one-loop bosonic transition is first order. The latent heat is the difference of energy densities at $T_c$; the sphaleron of [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html) is the saddle separating the two phases.

The phase transition is a crossover in a more complete treatment because rescattering and daisy resummation modify the cubic term; the one-loop potential above is the perturbative starting point. In the bosonic category there is no top-quark decoupling, no colour plasma and no spin-half contribution to the free energy.

## The Thermodynamics of the Broken Phase

Below $T_c$ the plasma has massive $W_{\pm}$ and $Z$, massless photons and a Higgs. The pressure is

$$
p(T)=\frac{\pi^2}{90}\left(9T^4+\ldots\right)
-\sum_i\frac{m_i^2T^2}{24}+\cdots,
$$

with the gauge and Higgs masses setting the low-temperature expansion. The photon gas is the only strictly massless component; the massive vectors and Higgs decouple below their masses. There is no neutrino or fermion gas, and no quark-gluon plasma.

The energy-momentum tensor of the plasma is conserved; the fluid description is [The Bosonic Electroweak Fluid](the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule.html). The free energy has no spin-half contribution, so the equation of state is entirely bosonic.

## The Free Energy and the Degrees of Freedom

The thermodynamics is obtained from the partition function

$$
Z(T,V)=\int\mathcal D\phi\,e^{-\int_0^\beta d\tau\int d^3x\,\mathcal L_E[\phi]},
\qquad
F=-T\ln Z,
$$

in Euclidean time with period $\beta=1/T$, and with the gauge-fixing and ghost terms included. The pressure and energy density are

$$
p=-\frac{\partial F}{\partial V},\qquad
\varepsilon=T\frac{\partial p}{\partial T}-p
=T^2\frac{\partial}{\partial T}\left(\frac{p}{T}\right).
$$

At high temperature, when the masses are negligible compared with $T$, the free bosonic gas of twelve degrees of freedom has

$$
p=\frac{\pi^2}{90}g_*T^4,\qquad
\varepsilon=\frac{\pi^2}{30}g_*T^4,\qquad
s=\frac{2\pi^2}{45}g_*T^3,
$$

with $g_*=12$. The twelve degrees of freedom are the four massless gauge connections with two polarisations each (eight) and the four real scalar components, all massless in the symmetric phase. There is no Fermi–Dirac term and no colour multiplicity; the polyatomic species count is exactly twelve in both phases. In the broken phase the same twelve degrees of freedom are the three massive vectors at three polarisations (nine), the photon at two and the Higgs at one. The equality is the statement that symmetry breaking rearranges the bosonic degrees of freedom without changing their total number.

The pressure of a bosonic species of mass $m$ at temperature $T$ is

$$
p_i(T)=\frac{g_iT^4}{2\pi^2}\int_0^\infty dk\,\frac{k^2}{\sqrt{k^2+m^2/T^2}}\frac{1}{e^{\sqrt{k^2+m^2/T^2}}-1},
$$

and the energy density is the corresponding integral with the Boltzmann factor. In the high-temperature expansion, this gives

$$
p_i=\frac{g_i\pi^2T^4}{90}-\frac{g_im_i^2T^2}{24}+\frac{g_im_i^3T}{12\pi}+\cdots
$$

for a bosonic species; the cubic term is the source of the barrier in the effective potential. Fermions would have a $+\frac{g_f m_f^2T^2}{48}$ term and no cubic term, but there are no fermions in the plasma. The photon is massless and contributes only the $T^4$ term; the massive $W$, $Z$ and Higgs decouple below their masses.

## The High-Temperature Effective Potential

The finite-temperature effective potential for a constant background $h$ is obtained by summing the one-loop bosonic vacuum diagrams with the thermal propagators:

$$
V_T(h;T)=V(h)+\frac{T^2}{24}\sum_i n_i m_i^2(h)
-\frac{T}{12\pi}\sum_i n_i m_i^3(h)+\cdots,
$$

where the sum runs over the bosonic degrees of freedom and $n_i$ counts them. The field-dependent masses in the background $h$ are

$$
m_W(h)=\frac{\hat g\,h}{2},\qquad
m_Z(h)=\frac{\sqrt{g^2+g_{\mathrm Y}^2}h}{2},\qquad
m_A(h)=0,
$$

and the scalar masses are the eigenvalues of the Hessian of $V$ at $h$, which at large $h$ are $m_h^2(h)\simeq3\lambda h^2$ and $m_\pi^2(h)\simeq\lambda h^2$ for the three Goldstones. The $T^2$ term produces the Debye mass coefficient

$$
c=\frac{3\hat g^2+\hat g_{\mathrm Y}^2}{16}+\frac{\lambda}{2},
$$

which can be read off by expanding the gauge and scalar contributions to the $T^2$ term. In the parent Standard Model the top quark adds $y_t^2/4$ to $c$; here it is absent because there is no Yukawa coupling and no top quark. The cubic term comes from the zero Matsubara modes of the bosons and is

$$
E=\frac{2m_W^3(v)+m_Z^3(v)}{12\pi v^3}
=\frac{2g^3+\left(g^2+g_{\mathrm Y}^2\right)^{3/2}}{96\pi}.
$$

There is no fermionic cubic term because fermions have antiperiodic boundary conditions and no zero Matsubara mode. The gauge-boson cubic term is positive and provides the barrier. There is no contribution from colour or gluons and no top-quark contribution to either $c$ or $E$.

## The Phase Transition

With the cubic term retained, the potential near the transition is

$$
V(h;T)=\frac12\left(-\mu^2+cT^2\right)h^2-E\,T\,h^3+\frac{\lambda}{4}h^4 .
$$

The symmetric minimum is $h=0$. A broken minimum appears when the quadratic coefficient becomes negative or when the cubic term creates a second minimum; at the critical temperature the two minima are degenerate. Solving $V(h_c;T_c)=0$ and $V'(h_c;T_c)=0$ gives

$$
h_c=\frac{2ET_c}{\lambda},\qquad
T_c^2=\frac{\mu^2}{c-2E^2/\lambda}.
$$

The cubic term makes the transition first order in this one-loop calculation: there is a barrier between the symmetric and broken minima, and the transition proceeds by nucleation of bubbles of the broken phase. The sphaleron of [The Sphaleron](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html) is the static saddle separating adjacent gauge vacua and sets the barrier height at nonzero temperature; it is a bosonic object and does not carry a fermion number. The latent heat is the difference of energy densities between the two phases at $T_c$; the free-energy difference vanishes at $T_c$ by definition.

The one-loop first-order result is modified by daisy resummation: the Matsubara zero modes acquire thermal Debye masses, which should be resummed to obtain a gauge-invariant and quantitatively reliable potential. With the resummation the cubic term is reduced and the transition in the bosonic electroweak model may become a crossover or a weak first order; the qualitative statement is that the bosonic plasma has a smooth change of the degrees of freedom at the electroweak scale. The absence of the top quark removes the main source of explicit symmetry breaking that controls the strength of the Standard Model transition, and the absence of color removes the gluon contribution to the Debye mass.

## The Broken Phase and the Low-Temperature Plasma

Below the transition the plasma consists of massive $W_{\pm}$ and $Z$, the massless photon and the Higgs. The pressure in the low-temperature expansion is

$$
p(T)=\frac{\pi^2}{90}\,2\,T^4
+\sum_{i=W,Z,h}\left(\frac{g_i\mu_i^2T^2}{24}+\cdots\right),
$$

where the photon contributes the two massless polarisations and the massive species are Boltzmann suppressed below their masses. The photon gas is the only strictly massless component and dominates the entropy at very low temperature. There is no neutrino gas, no electron-positron gas, no quark-gluon plasma and no colour entropy. The energy-momentum tensor of the plasma is conserved and its fluid description is given by [The Bosonic Electroweak Fluid](the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule.html).

The transition scale is set by the vector masses and the Higgs mass; in the bosonic model there is no additional scale from fermion masses, no QCD scale and no neutrino decoupling. The thermodynamic functions are therefore functions of $T$ and the four bosonic parameters only. The entropy per unit volume is $s=\partial p/\partial T$; the effective number of bosonic degrees of freedom interpolates between $12$ at high temperature and the photon two plus the Boltzmann-suppressed massive states at low temperature. There is no contribution from fermionic thermal fluctuations and no colour degeneracy factor.

## Checks on the Thermodynamics

First, $g_*=12$ in both phases: the symmetric phase has $4\times2+4=12$ and the broken phase has $3\times3+2+1=12$. Second, there is no spin-half species and no colour species in the plasma or in the free energy. Third, the Debye coefficient is $c=(3\hat g^2+\hat g_{\mathrm Y}^2)/16+\lambda/2$, with no $y_t^2/4$ term. Fourth, the cubic coefficient is $E=[2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}]/(96\pi)$, with no top loop. Fifth, the critical values are $h_c=2ET_c/\lambda$ and $T_c^2=\mu^2/(c-2E^2/\lambda)$. Sixth, the one-loop cubic barrier gives a first-order transition, with daisy resummation required for a complete treatment. Seventh, the photon is massless and the massive vectors and Higgs decouple at low temperature. These checks show that the thermodynamic description is the purely bosonic finite-temperature continuation of the bosonic electroweak model and that it contains no fermion-number or colour thermodynamics.

## Checks

1. $g_*=12$ in both phases: symmetric $4\times2+4$; broken $3\times3+2+1$.
2. No spin-half species or colour species in the plasma.
3. $c=(3\hat g^2+\hat g_{\mathrm Y}^2)/16+\lambda/2$; no $y_t^2/4$.
4. $E=[2\hat g^3+(\hat g^2+\hat g_{\mathrm Y}^2)^{3/2}]/(96\pi)$; no top loop.
5. $h_c=2ET_c/\lambda$, $T_c^2=\mu^2/(c-2E^2/\lambda)$.
6. One-loop cubic barrier gives a first-order transition; a complete treatment includes daisy resummation.
7. Photon gas massless; massive vectors and Higgs decouple at low $T$.

## Summary

The bosonic electroweak plasma has twelve degrees of freedom in both phases and no spin-half or colour species. Its high-temperature potential has a Debye mass from gauge and scalar loops and a cubic barrier from gauge-boson zero modes, with no top-Yukawa term.

The one-loop potential gives a first-order critical temperature and Higgs value $h_c=2ET_c/\lambda$; the sphaleron is the saddle between phases. Below the transition the plasma consists of massive $W_{\pm},Z$, the photon and the Higgs.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $V_T(h;T)$ | Finite-temperature effective potential |
| $c$ | Debye mass coefficient |
| $E$ | Cubic coefficient |
| $T_c,h_c$ | Critical temperature and Higgs value |
| $g_*$ | Effective bosonic degrees of freedom |

## Further Reading

- [The Electroweak Sector Thermodynamics](the-electroweak-sector-thermodynamics-the-doublet-chart-the-two-charges-and-the-free-energy-the-sector-does-not-write.html). The parent thermodynamic chart.
- [The Sphaleron in the Bosonic Electroweak Model](the-sphaleron-in-the-bosonic-electroweak-model-the-barrier-without-fermions.html). The saddle between phases.
- [The Bosonic Electroweak Fluid](the-bosonic-electroweak-fluid-the-gauge-and-scalar-charts-and-the-multi-fluid-rule.html). The fluid continuation.
- [The Electroweak Phase Transition at Finite Temperature](the-electroweak-phase-transition-at-finite-temperature-the-higgs-potential-without-fermions.html). The detailed finite-temperature potential.
