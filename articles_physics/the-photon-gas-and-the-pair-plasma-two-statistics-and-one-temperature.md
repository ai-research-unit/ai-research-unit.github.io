# __The Photon Gas and the Pair Plasma: Two Statistics and One Temperature__

----> <a href="../articles_physics_simplified/the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** The photon and the electron are both quanta of the same promoted theory, but one obeys Bose–Einstein
and the other Fermi–Dirac. At a temperature above the pair threshold both are present, and the question is whether the
two distributions can be summed into one gas with one temperature and one effective count — and exactly how much the
fermion's statistics costs relative to the boson's.

**The claim.** The photon gas contributes two polarisations and $aT^{4}$. The pair plasma contributes two species with
opposite chemical potentials, and neutrality gives $\mu=0$. In the massless limit the pair contributes $\frac78$ of the
photon's energy and $\frac34$ of its number per species, and the mixture has the effective count $g_{*}=5.5$.

**The answer.**

$$
\boxed{\;
\varepsilon_\gamma=aT^{4},\quad
n_\gamma=\frac{16\pi\zeta(3)}{h^{3}c^{3}}(k_BT)^{3},\quad
\varepsilon_{e^{+}e^{-}}=\frac78\varepsilon_\gamma,\quad
n_{e^{-}}=\frac34 n_\gamma,\quad
g_{*}=2+\frac78\times4=5.5
\;}
$$

The pair entries in the box are per species; the two-species totals are twice them, so the pair's total energy is
$\frac74\varepsilon_\gamma$ and the mixture's energy is $(1+\frac74)aT^{4}=\frac{11}{4}aT^{4}=g_*aT^{4}/2$.

**What it does not do.** It does not compute the interacting plasma's transport, and it does not treat the neutrino
background. It states the two ideal gases and their mixture.

**Standing.** The conventions are those of *Algebra and Element Conventions*: the metric is $\delta_{\imath\jmath}$
with four $+1$, the weight is $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$, the measure is $\mathrm d^4r_\Phi$ with the $1/c$ in the time
slot, and the charge is $ϙ$ with $ϙ^{2}/(4\pi)=\alpha$. The mode count uses $h$: one state occupies
$h^{3}$ of phase space, and $k_B$ is written explicitly in every thermal factor.

## The Photon Gas

**The integral, evaluated.** The energy density is twice the one-polarisation integral, because the photon has two
transverse states:

$$
\varepsilon_\gamma=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{cp}{e^{cp/k_BT}-1}.
$$

Use spherical coordinates, $\mathrm d^{3}p=4\pi p^{2}\mathrm dp$, and the variable $x=cp/k_BT$, so that
$p=(k_BT/c)x$ and $\mathrm dp=(k_BT/c)\mathrm dx$. Then $\mathrm d^{3}p/h^{3}=4\pi(k_BT)^{3}x^{2}\mathrm dx/(h^{3}c^{3})$
and $cp=k_BTx$:

$$
\varepsilon_\gamma
=2\int_0^\infty\frac{4\pi(k_BT)^{3}x^{2}\mathrm dx}{h^{3}c^{3}}\frac{k_BTx}{e^{x}-1}
=\frac{8\pi(k_BT)^{4}}{h^{3}c^{3}}\int_0^\infty\frac{x^{3}\mathrm dx}{e^{x}-1}
=\frac{8\pi^{5}}{15}\frac{(k_BT)^{4}}{h^{3}c^{3}}.
$$

The last step uses $\int_0^\infty x^{3}\mathrm dx/(e^{x}-1)=\Gamma(4)\zeta(4)=6\cdot\pi^{4}/90=\pi^{4}/15$. The
coefficient is therefore $8\pi^{5}/15$ and not $\pi^{2}/15$: the difference is $(2\pi)^{3}$, the conversion from the
angular measure to cycles, which is the same conversion that turns $h$ into the angular action.

**The radiation constant.** Writing $\varepsilon_\gamma=aT^{4}$,

$$
a=\frac{8\pi^{5}k_B^{4}}{15h^{3}c^{3}}=7.566\times10^{-16}\ \mathrm{J\,m^{-3}K^{-4}}.
$$

The number is small because $h^{3}c^{3}$ in the denominator is large; it is the reason a room-temperature photon gas
is negligible and the microwave background is not.

**The number.** The same substitution with one fewer power of $x$ gives

$$
n_\gamma=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{1}{e^{cp/k_BT}-1}
=\frac{8\pi(k_BT)^{3}}{h^{3}c^{3}}\int_0^\infty\frac{x^{2}\mathrm dx}{e^{x}-1}
=\frac{16\pi\zeta(3)}{h^{3}c^{3}}(k_BT)^{3},
$$

using $\int x^{2}\mathrm dx/(e^{x}-1)=2\zeta(3)$. Numerically $16\pi\zeta(3)=60.42$ and

$$
n_\gamma=2.029\times10^{7}\left(\frac{T}{\mathrm K}\right)^{3}\ \mathrm{m^{-3}} .
$$

**The pressure and the entropy.** The pressure is one third of the energy density, $p_\gamma=\varepsilon_\gamma/3$,
because a massless mode's energy scales as $V^{-1/3}$ and $p=-\partial E/\partial V$ at fixed entropy. The entropy
density follows from $s=(\varepsilon_{\mathrm{den}}+p)/T$:

$$
s_\gamma=\frac{4}{3}\frac{\varepsilon_\gamma}{T}=\frac{4}{3}aT^{3},
\qquad
\frac{\varepsilon_\gamma}{s_\gamma}=\frac{3T}{4}.
$$

The ratio is a temperature, not a number: at $T=2.725\ \mathrm{K}$ it is $2.04\ \mathrm{K}$, or $2.82\times10^{-23}\ \mathrm{J}$
per unit of entropy.

**The present universe.** At $T=2.725\ \mathrm{K}$ the densities are

| quantity | value | how it follows |
|---|---|---|
| $n_\gamma$ | $4.11\times10^{8}\ \mathrm{m^{-3}}$ | $2.029\times10^{7}\times2.725^{3}$ |
| $\varepsilon_\gamma$ | $4.17\times10^{-14}\ \mathrm{J\,m^{-3}}$ | $aT^{4}$ |
| $\varepsilon_\gamma$ in mixed units | $0.260\ \mathrm{eV\,cm^{-3}}$ | $4.17\times10^{-14}/1.602\times10^{-19}/10^{6}$ |
| $p_\gamma$ | $1.39\times10^{-14}\ \mathrm{Pa}$ | $\varepsilon_{\mathrm{den}}/3$ |
| $\rho_\gamma=\varepsilon_{\mathrm{den}}/c^{2}$ | $4.64\times10^{-31}\ \mathrm{kg\,m^{-3}}$ | $\varepsilon_{\mathrm{den}}/8.988\times10^{16}$ |
| $s_\gamma$ | $2.04\times10^{-14}\ \mathrm{J\,m^{-3}K^{-1}}$ | $\frac43aT^{3}$ |

The mass density is $2.8\times10^{-4}$ of a proton mass per cubic metre, which is why the microwave background gravitates
so weakly and why its energy budget is quoted in $\mathrm{eV\,cm^{-3}}$ rather than in kilograms.

**The chemical potential.** Zero, because the photon number is not conserved: the number is a function of $T$ and not
an independent variable. A non-zero $\mu_\gamma$ would require a conserved photon number, and the only conserved number
in the electromagnetic sector is the charge, which the photon does not carry.

## The Pair Plasma

**The integral.** Each species has two spin states, and the electron's number is

$$
n_{e^{-}}=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{1}{e^{(E_p-\mu)/k_BT}+1},
\qquad
E_p=\sqrt{p^{2}c^{2}+m^{2}c^{4}} .
$$

The positron's integral is the same with $\mu\to-\mu$, which is charge conjugation's statement in the trace.

**The neutrality, proved.** The plasma is neutral, $n_{e^{-}}(\mu)=n_{e^{+}}(\mu)=n_{e^{-}}(-\mu)$. The function
$n(\mu)$ is strictly increasing, because differentiating the integrand with respect to $\mu$ multiplies it by
$e^{(E-\mu)/k_BT}/(e^{(E-\mu)/k_BT}+1)^{2}>0$. A strictly increasing function takes each value once, so
$n(\mu)=n(-\mu)$ forces $\mu=-\mu$ and hence $\mu=0$. The proof is the whole of the neutrality condition in the ideal
gas; with a background of ions the equality is $n_{e^{-}}-n_{e^{+}}=n_{\mathrm{ion}}$ and the same monotonicity fixes a
non-zero $\mu$.

**The massless limit, in full.** At $\mu=0$ and $m\to0$, $E_p=cp$ and the substitution $x=cp/k_BT$ gives

$$
n=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{1}{e^{cp/k_BT}+1}
=\frac{8\pi(k_BT)^{3}}{h^{3}c^{3}}\int_0^\infty\frac{x^{2}\mathrm dx}{e^{x}+1}.
$$

The Fermi integral is $\int x^{2}\mathrm dx/(e^{x}+1)=(1-2^{-2})\Gamma(3)\zeta(3)=\frac34\cdot2\zeta(3)$, so

$$
n=\frac{12\pi\zeta(3)}{h^{3}c^{3}}(k_BT)^{3}=\frac34 n_\gamma .
$$

The $\frac34$ is the factor $1-2^{-2}$: the exclusion principle removes one quarter of the bosonic count.

**The energy, in full.** One more power of $x$:

$$
\varepsilon_{\mathrm{den}}=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{cp}{e^{cp/k_BT}+1}
=\frac{8\pi(k_BT)^{4}}{h^{3}c^{3}}\int_0^\infty\frac{x^{3}\mathrm dx}{e^{x}+1}.
$$

Now $\int x^{3}\mathrm dx/(e^{x}+1)=(1-2^{-3})\Gamma(4)\zeta(4)=\frac78\cdot\frac{\pi^{4}}{15}$, so

$$
\varepsilon_{\mathrm{den}}=\frac78\cdot\frac{8\pi^{5}}{15}\frac{(k_BT)^{4}}{h^{3}c^{3}}=\frac78\varepsilon_\gamma .
$$

The exponent in the suppression factor is $1-2^{-3}$ and not $1-2^{-2}$: the energy integral weights the high-$x$ tail
more heavily, and the exclusion costs $\frac18$ there against $\frac14$ in the number. That difference is the whole of
the $\frac34$ versus $\frac78$.

**The pair total.** Two species double the per-species values:

$$
\varepsilon_{e^{+}e^{-}}=2\cdot\frac78\varepsilon_\gamma=\frac74\varepsilon_\gamma=1.75\,aT^{4},
\qquad
n_{e^{-}}+n_{e^{+}}=\frac32n_\gamma .
$$

**The two statistics, side by side.** The whole difference between the gases is two integrals, and the table states
them once.

| integral | boson | fermion | fermion/boson |
|---|---|---|---|
| $\int_0^\infty x^{2}\mathrm dx/(e^{x}\mp1)$ | $2\zeta(3)=2.404$ | $\frac32\zeta(3)=1.803$ | $\frac34$ |
| $\int_0^\infty x^{3}\mathrm dx/(e^{x}\mp1)$ | $\pi^{4}/15=6.494$ | $\frac78\pi^{4}/15=5.682$ | $\frac78$ |

The number ratio is $\frac34$ and the energy ratio is $\frac78$, and the difference is not a convention: the energy
weights the tail, where the exclusion is cheaper in relative terms.

**The mass correction.** For $k_BT$ large compared with $m_ec^{2}$ the integrals expand in $m^{2}c^{4}/E^{2}$. The
leading number correction is

$$
n=n_0\left[1-\frac{\ln 2}{3\zeta(3)}\left(\frac{m_ec^{2}}{k_BT}\right)^{2}\right],
\qquad
\frac{\ln 2}{3\zeta(3)}=0.192 ,
$$

so at $k_BT=2m_ec^{2}$ the density is low by $0.192/4=4.8$ per cent. The energy's correction has a different
coefficient, and that difference is why a massive pair plasma has $p<\varepsilon_{\mathrm{den}}/3$: the trace of the stress tensor is
proportional to the mass, and the mass is the only scale that can break the tracelessness.

**The pressure.** $p=\varepsilon_{\mathrm{den}}/3$ in the massless limit; the mass makes the equation of state softer, and the
correction is of order $(m/k_BT)^{2}$.

**The threshold and the two temperatures.** The pair threshold is $2m_ec^{2}=1.022\ \mathrm{MeV}$, which is
$1.19\times10^{10}\ \mathrm{K}$ when the whole energy is thermal. In practice the suppression begins at
$k_BT=m_ec^{2}=0.511\ \mathrm{MeV}$, that is $T=5.93\times10^{9}\ \mathrm{K}$, because the tail supplies the second
half. Below $k_BT\sim m_ec^{2}$ the density is suppressed by $e^{-mc^{2}/k_BT}$, and the pairs annihilate. The
suppression is why the present universe has no pair plasma and the early one did.

## The Freeze-Out

**The Boltzmann tail.** At $k_BT\ll m_ec^{2}$ the Fermi integral is dominated by $E\approx m_ec^{2}+p^{2}/2m_e$, and

$$
n_{e^{-}}\approx\frac{2\,(2\pi m_ek_BT)^{3/2}}{h^{3}}e^{-(m_ec^{2}-\mu)/k_BT},
$$

the non-relativistic Maxwell–Boltzmann form with the spin factor two. The density falls exponentially, and the pairs
disappear when the annihilation rate $\Gamma=n\langle\sigma v\rangle$ falls below the expansion rate $H$.

**The numbers.** The annihilation cross section times $c$ is $\pi r_e^{2}c=7.5\times10^{-21}\ \mathrm{m^{3}s^{-1}}$, with
$r_e=2.818\times10^{-15}\ \mathrm{m}$. At $k_BT=1\ \mathrm{MeV}$ the photon density is
$3.2\times10^{37}\ \mathrm{m^{-3}}$, so the rate is of order $10^{17}\ \mathrm{s^{-1}}$ against $H$ of order
$1\ \mathrm{s^{-1}}$. Equilibrium holds by seventeen orders of magnitude.

**The freeze-out temperature.** The decoupling occurs at $k_BT\sim m_ec^{2}/20\approx25\ \mathrm{keV}$, where the
Boltzmann factor is

$$
e^{-m_ec^{2}/k_BT}=e^{-20}=2.06\times10^{-9}.
$$

The residual pair abundance is therefore of order one part in $10^{9}$ of the photon number. The observed electron
excess is of the same order — the baryon-to-photon ratio is $6\times10^{-10}$ — but the two numbers have different
origins: one is a thermal relic, the other a baryon asymmetry. The agreement is an order, not an identity, and the
article states it as an order.

## The Mixture

**The total energy.** Sum the two gases at one temperature:

$$
\varepsilon_{\mathrm{den}}=\varepsilon_\gamma+\varepsilon_{e^{+}e^{-}}
=aT^{4}\Bigl(1+\frac74\Bigr)=\frac{11}{4}aT^{4}=2.75\,aT^{4},
\qquad
g_{*}=2+\frac78\times4=5.5 .
$$

The two ways of writing the same number are worth keeping side by side: $g_*$ counts degrees of freedom with the
fermionic weight $\frac78$, and $\frac{11}{4}$ is what the count gives when the photon's two polarisations are the unit.
The relation is $\varepsilon_{\mathrm{den}}=g_*\,aT^{4}/2$, the factor $\frac12$ being the photon's two states.

**The effective count, itemised.**

| species | spin states | statistical weight | contribution to $g_*$ |
|---|---|---|---|
| photon | $2$ | $1$ | $2$ |
| $e^{-}$ | $2$ | $\frac78$ | $1.75$ |
| $e^{+}$ | $2$ | $\frac78$ | $1.75$ |
| total | $6$ | — | $5.5$ |

**Why one temperature.** In equilibrium the two gases exchange energy through pair annihilation and Compton
scattering, and the rates are fast compared with the expansion. The one temperature is the equilibrium's, and it is
the same $T$ that appears in both distribution functions. The equality is not an assumption about the initial
conditions; it is maintained by the reactions, and it fails only when they fall out of equilibrium.

**The decoupling.** When the rates fall below the expansion, the two temperatures separate, and the neutrino's
decoupling is the standard example. The category's thermodynamics is the equilibrium case, and the decoupled case is
the cosmology's. After decoupling the photon temperature falls as $1/a$ and the neutrino temperature as $1/a$ with a
different effective count, so the ratio is fixed by the entropy transfer at the decoupling.

**The two limits.** For $k_BT\gg m_ec^{2}$, $g_*=5.5$ and $\varepsilon_{\mathrm{den}}=2.75\,aT^{4}$. For $k_BT\ll m_ec^{2}$ the pairs
are Boltzmann-suppressed and $g_*\to2$: at $k_BT=0.1\ \mathrm{MeV}$ the factor $e^{-5.11}=6.0\times10^{-3}$ makes the
pair contribution to $g_*$ about $0.02$, so $g_*=2.02$ and $\varepsilon_{\mathrm{den}}=aT^{4}$ to two per cent. The crossover is not a
step; it is the exponential, and its width is the factor twenty between $25\ \mathrm{keV}$ and $511\ \mathrm{keV}$.

**Entropy, and the temperature's history.** The entropy density is $s=\frac43aT^{3}$ for the photon gas and
$s=\frac43\cdot\frac78\cdot2aT^{3}$ for a massless pair, so the total is $s=\frac43g_{*s}aT^{3}$ with $g_{*s}=g_*$ when
every species is massless. Entropy conservation in a comoving volume, $sa^{3}=\text{const}$, gives

$$
T\propto\frac{1}{a\,g_{*s}^{1/3}} ,
$$

so a change in the effective count reheats the plasma: when the pairs annihilate and $g_{*s}$ drops from $5.5$ to $2$,
the photon temperature is raised by $(5.5/2)^{1/3}=1.40$ relative to the scaling it would have had. That factor is the
reason the cosmic neutrino background is cooler than the microwave background by $(4/11)^{1/3}=0.714$, and it is a
number this article can state without computing the decoupling in detail.

## The Trace Anomaly's Residue

The pressure's deviation from $\varepsilon_{\mathrm{den}}/3$ has a piece of order $\alpha^{2}(k_BT)^{4}/m^{4}$ at low temperature, and
the piece is the thermal Euler–Heisenberg term. It is the trace anomaly's finite-temperature residue, and the
effective theory's article computes the coefficient. At $k_BT=m_ec^{2}$ the relative size is
$\alpha^{2}=(1/137.036)^{2}=5.3\times10^{-5}$, and it falls as $(k_BT/m_ec^{2})^{4}$.

**Why it is small.** The deviation is a loop effect and a power suppression, and it matters only where the temperature
is comparable to the mass. The article states its origin and leaves the coefficient to the effective theory. The
scaling is the statement that the anomaly is a dimension-four operator's coefficient divided by the only mass scale
available, and the fourth power is the dimension of the energy density.

## Checks

1. The photon integral. $\int x^{3}\mathrm dx/(e^{x}-1)=\pi^{4}/15$; $\varepsilon_\gamma=8\pi^{5}/15\,(k_BT)^{4}/(h^{3}c^{3})$.
2. The radiation constant. $a=7.566\times10^{-16}\ \mathrm{J\,m^{-3}K^{-4}}$.
3. The photon number. $\int x^{2}\mathrm dx/(e^{x}-1)=2\zeta(3)$; $n_\gamma=2.029\times10^{7}(T/\mathrm K)^{3}\ \mathrm{m^{-3}}$.
4. The present number. $T=2.725\ \mathrm{K}$ gives $n_\gamma=4.11\times10^{8}\ \mathrm{m^{-3}}$.
5. The present energy. $\varepsilon_\gamma=4.17\times10^{-14}\ \mathrm{J\,m^{-3}}=0.260\ \mathrm{eV\,cm^{-3}}$.
6. The present mass density. $\varepsilon_{\mathrm{den}}/c^{2}=4.64\times10^{-31}\ \mathrm{kg\,m^{-3}}$.
7. The present entropy. $s=\frac43aT^{3}=2.04\times10^{-14}\ \mathrm{J\,m^{-3}K^{-1}}=1.48\times10^{9}k_B\,\mathrm{m^{-3}}$.
8. The pair's neutrality. $\mu=0$, because $n(\mu)$ is strictly increasing and $n(\mu)=n(-\mu)$.
9. The pair's number. $12\pi\zeta(3)/(16\pi\zeta(3))=\frac34$.
10. The pair's energy. $(1-2^{-3})=\frac78$ per species; $\frac74$ in total.
11. The mixture. $g_*=2+\frac78\times4=5.5$; $\varepsilon_{\mathrm{den}}=2.75\,aT^{4}$.
12. The threshold. $2m_ec^{2}=1.022\ \mathrm{MeV}$; $1.19\times10^{10}\ \mathrm{K}$, with suppression from $5.93\times10^{9}\ \mathrm{K}$.
13. The freeze-out. $k_BT\sim25\ \mathrm{keV}$; $e^{-20}=2.06\times10^{-9}$.
14. The residue. $\alpha^{2}(k_BT)^{4}/m^{4}$; $5.3\times10^{-5}$ relative at $k_BT=m_ec^{2}$.

## Summary

The photon gas is $aT^{4}$ with two polarisations and zero chemical potential. The pair plasma is two species with
opposite potentials, neutrality giving $\mu=0$, and $\frac34$ and $\frac78$ of the photon's number and energy per
species in the massless limit.

The mixture has $g_{*}=5.5$, $\varepsilon_{\mathrm{den}}=2.75\,aT^{4}$ and one temperature in equilibrium. The trace anomaly's residue
is the pressure's deviation from $\varepsilon_{\mathrm{den}}/3$, of order $\alpha^{2}(k_BT)^{4}/m^{4}$, and the entropy count fixes the
temperature's history through $T\propto1/(a g_{*s}^{1/3})$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $a$ | the radiation constant, $8\pi^{5}k_B^{4}/(15h^{3}c^{3})$ |
| $n_\gamma$ | the photon number density |
| $\mu$ | the pair's chemical potential, zero by neutrality |
| $g_{*}$ | $2+\frac78\times4=5.5$, the effective species count |
| $g_{*s}$ | the entropy-weighted count, equal to $g_*$ when all species are massless |
| $\varepsilon_{\mathrm{den}}$ | the energy density |
| $T$ | the common temperature |

## Further Reading

- [The Electrodynamic Thermodynamics](the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html). The slot this article fills.
- [The Partition Function](the-partition-function-in-biquaternionic-form.html). The trace behind the integrals.
- [The Equation of State](the-equation-of-state-in-biquaternion-form.html). The pressure-density relation.
- [The Thermodynamics of a Quantum Fluid](the-thermodynamics-of-a-quantum-fluid-status-of-the-derivation.html). Where the derivation stands.
- [The Free Energy Functional](the-free-energy-functional-at-finite-temperature.html). The functional at finite temperature.
- [The KMS Condition](the-kms-condition-and-the-biquaternion-framework.html). The equilibrium's definition.
- [The Effective Theory](the-electrodynamic-effective-theory-euler-heisenberg-the-derivative-cut-and-the-media-background.html). The residue's coefficient.
- [The Photon in Biquaternionic Form](the-photon-in-biquaternionic-form.html). The photon as a particle.
