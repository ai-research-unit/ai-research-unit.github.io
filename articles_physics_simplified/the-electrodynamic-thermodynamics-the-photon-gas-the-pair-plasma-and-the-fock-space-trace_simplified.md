# __The Electrodynamic Thermodynamics: The Photon Gas, the Pair Plasma, and the Fock-Space Trace (simplified)__

----> <a href="../articles_physics/the-electrodynamic-thermodynamics-the-photon-gas-the-pair-plasma-and-the-fock-space-trace.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The thermal state is the Gibbs trace over the promoted Fock space, $Z=\mathrm{Tr}\,e^{-H/k_BT}$, and with the photon's two polarisations and the pair's two spin states counted it gives $\varepsilon_\gamma=(8\pi^{5}/15)(k_BT)^{4}/(h^{3}c^{3})$, $p_\gamma=\varepsilon_\gamma/3$, and $n_{e^{-}}=n_{e^{+}}\Longrightarrow\mu=0$. One temperature governs two statistics, and the trace is what defines both.
We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## The Load-Bearing Ideas

### 1. The trace and its factorisation

The thermal state is $\rho=Z^{-1}e^{-H/k_BT}$ with $Z=\mathrm{Tr}\,e^{-H/k_BT}$, and every expectation is $\mathrm{Tr}(\rho\,\mathcal O)$; the two statistics enter through the trace's basis, bosons with $+$ and fermions with $-$. Because $H=\sum_r\omega_r n_r$ and the modes are independent, the trace factorises into a product of geometric series:

$$
Z_{\mathrm B}=\prod_r\bigl(1-e^{-\omega_r/k_BT}\bigr)^{-1},
\qquad
Z_{\mathrm F}=\prod_r\bigl(1+e^{-\omega_r/k_BT}\bigr),
\qquad
\langle n_r\rangle_{\mathrm B}=\frac{1}{e^{\omega_r/k_BT}-1},
\qquad
\langle n_r\rangle_{\mathrm F}=\frac{1}{e^{(\omega_r-\mu)/k_BT}+1}.
$$

Taking the logarithm turns the product into a sum and differentiating turns the sum into the occupation. The two occupation numbers are the whole thermal content of the statistics, and the rest is a sum over modes:

| quantity | boson | fermion |
|---|---|---|
| $\log Z_r$ | $-\log(1-e^{-\omega/k_BT})$ | $+\log(1+e^{-\omega/k_BT})$ |
| $\langle n_r\rangle$ | $(e^{\omega/k_BT}-1)^{-1}$ | $(e^{\omega/k_BT}+1)^{-1}$ |
| $\langle n_r\rangle$ at $\omega\ll k_BT$ | $k_BT/\omega$ | $1/2$ |
| $\langle n_r\rangle$ at $\omega\gg k_BT$ | $e^{-\omega/k_BT}$ | $e^{-\omega/k_BT}$ |

### 2. The pressure, and the KMS condition

The pressure is the volume derivative at fixed temperature, $p=k_BT\,\partial\log Z/\partial V$. A massless mode has $\omega=ck$ with $k\propto V^{-1/3}$, so $\partial\omega/\partial V=-\omega/(3V)$ and

$$
p=-\sum_r\langle n_r\rangle\frac{\partial\omega_r}{\partial V}=\frac{1}{3V}\sum_r\omega_r\langle n_r\rangle=\frac{\varepsilon}{3}.
$$

The factor $\frac13$ is therefore not an assumed equation of state for radiation: it is the scaling of a massless mode's energy with the volume, and a massive mode changes it. The KMS condition states the same state differently: its correlators are periodic in imaginary time with period $h/(k_BT)$, which at $T=7.673\times10^{-33}$ is $1.30\times10^{32}$.

### 3. The photon gas

Two polarisations, $\omega=ck$, and one state per $h^3$ give

$$
\varepsilon_\gamma=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{cp}{e^{cp/k_BT}-1}
=\frac{8\pi^{5}}{15}\frac{(k_BT)^{4}}{h^{3}c^{3}}
=aT^{4},
\qquad
a=1.632\times10^{2} .
$$

The coefficient is $\pi^2/15$ written with $h$: the $8\pi^5/15$ is $\pi^2/15$ times $(2\pi)^3$, the conversion from angular measure to cycles, using $\int_0^\infty x^3\mathrm dx/(e^x-1)=\pi^4/15$. The pressure is $\varepsilon_\gamma/3$, the massless gas's equation of state and the same tracelessness as the Maxwell stress. With $\int x^2\mathrm dx/(e^x-1)=2\zeta(3)$, the number is

$$
n_\gamma=\frac{16\pi\zeta(3)}{h^{3}c^{3}}(k_BT)^{3}=1.349\times10^{-96}\left(\frac{T}{2.816\times10^{-33}}\right)^{3} ,
$$

not conserved — the photon is its own antiparticle and $\mu_\gamma=0$ — so it is a function of $T$. The entropy is $s_\gamma=4\varepsilon_\gamma/(3T)=4aT^3/3$, and $\varepsilon_\gamma/s_\gamma=3T/4$, which at $7.673\times10^{-33}$ is $5.744\times10^{-33}$ or $5.751\times10^{-33}$ per unit entropy.

| quantity at $T=7.673\times10^{-33}$ | value |
|---|---|
| $n_\gamma$ | $2.733\times10^{-95}$ |
| $\varepsilon_\gamma$ | $5.655\times10^{-127}$ |
| $p_\gamma$ | $1.885\times10^{-127}$ |
| $s_\gamma$ | $9.825\times10^{-95}$ |
| $\rho_\gamma=\varepsilon_\gamma/c^{2}$ | $5.656\times10^{-127}$ |

### 4. The pair plasma

Electrons and positrons each have two spin states, with $\mu_{e^-}=-\mu_{e^+}=\mu$. Neutrality, $n_{e^-}-n_{e^+}=0$, reads $n(\mu)=n(-\mu)$; since $n(\mu)$ is strictly increasing — its integrand's derivative in $\mu$ is positive — this forces $\mu=0$. With a background of ions the condition is $n_{e^-}-n_{e^+}=n_{\mathrm{ion}}$ and fixes a non-zero $\mu$. In the massless limit at $\mu=0$ each species has $n=12\pi\zeta(3)(k_BT)^3/(h^3c^3)$, which is $\frac34$ of the photon's number, and $\varepsilon=\frac78\frac{\pi^2}{15}(k_BT)^4/(h^3c^3)$ per species, because the Fermi integrals carry $1-2^{-2}=\frac34$ and $1-2^{-3}=\frac78$. The pair total is $\frac74\varepsilon_\gamma=1.75\,aT^4$, with $p=\varepsilon/3$. Below the threshold the pairs annihilate: $2m_ec^2=3.340\times10^{-23}$ is $3.351\times10^{-23}$ if all the energy is thermal, but suppression begins at $k_BT=m_ec^2=1.670\times10^{-23}$ because the tail supplies the second half. The mass correction is

$$
n=n_0\left[1-\frac{\ln 2}{3\zeta(3)}\left(\frac{m_ec^{2}}{k_BT}\right)^{2}\right],
\qquad
\frac{\ln 2}{3\zeta(3)}=0.192 ,
$$

so at $k_BT=2m_ec^2$ the density is low by $0.192/4=4.8$ per cent. Freeze-out occurs at $k_BT\sim m_ec^2/20\approx8.169\times10^{-25}$, where $e^{-20}=2.06\times10^{-9}$, leaving about one pair per $10^9$ photons.

### 5. The mixture

In equilibrium the two gases share one temperature, and writing $\varepsilon=g_*\,aT^4/2$ — the $\frac12$ being the photon's two polarisations — gives

$$
g_*=2+\frac78\times4=2+3.5=5.5,
\qquad
\varepsilon=2.75\,aT^4 .
$$

| species | spin states | weight | contribution to $g_*$ |
|---|---|---|---|
| photon | $2$ | $1$ | $2$ |
| $e^{-}$ | $2$ | $\frac78$ | $1.75$ |
| $e^{+}$ | $2$ | $\frac78$ | $1.75$ |
| total | $6$ | — | $5.5$ |

Below $k_BT\ll m_ec^2$ the pairs are gone and $g_*=2$; the transition is not a jump but the Boltzmann suppression of the two fermion lines. That the temperature is one is a rate statement: at $k_BT=3.268\times10^{-23}$ the photon density is $n_\gamma=2.1\times10^{-66}$, the annihilation cross section times $c$ is $\pi r_e^2c=8.35\times10^{125}$, and the rate $n\langle\sigma v\rangle$ is of order $1.35\times10^{-26}$ against an expansion rate of order $1.35\times10^{-43}$.

### 6. The degenerate limit: two numbers where one was enough

$0\le f_F\le1$ is the whole difference from the two lower bands: at $T=0$ a Fermi gas is a **filled sphere**, not a vacuum. So it has a **pressure at zero temperature** — degeneracy pressure, which no classical fluid and no photon gas has:

$$p=\frac{1}{5m}\Bigl(\frac{6\pi^{2}}{g}\Bigr)^{2/3}n^{5/3}\ (\text{non-rel}),\qquad p\propto n^{4/3}\ (\text{ultra-rel}),$$

both exact, and which power applies is fixed by the trace ($\varepsilon=3p$ only in the ultra-relativistic case). The independent data are $n$ at $T=0$, and **$n$ and $T$ in every regime above it** — the equation of state is a **surface, not a curve**, folded at $T=0$ where one coordinate suffices.

The trace is exact at every density: $\varepsilon-3p=\langle m\bar{\tilde\Xi}\tilde{\Xi}\rangle$, zero at $m=0$ — **the trace measures the condensate, not the occupation**.

And the gap is sharper here than one rung down: the Fock space **knows the spin**, a polarised state is a distinct state, and there is still **no spin potential** to price it. **The gap survives the quantisation that supplies the label**, so it is not an artefact of the classical description.

### 7. What second quantisation changes, and the anomaly's residue

The classical gas has no exclusion and no stimulated emission; the trace has both, and the two occupations are the difference. A classical Maxwell gas would have $n_\gamma$ independent of $T$, while the trace ties it to $T$ through $\mu_\gamma=0$. Normal ordering removes the zero-point sum, so the vacuum energy is zero by convention and the thermal energy is the excitation's; a different convention shifts the zero and changes nothing observable. The numbers are the trace's chemical potentials: $\mu_\gamma=0$ exactly, and $\mu_{e^-}=-\mu_{e^+}$ fixed by neutrality. The trace anomaly survives at finite temperature as a deviation of the pressure from $\varepsilon/3$ of order $\alpha^2(k_BT)^4/m^4$, the thermal Euler–Heisenberg term; at $k_BT=m_ec^2$ its relative size is $\alpha^2=(1/137)^2=5.3\times10^{-5}$, falling as $(k_BT/m_ec^2)^4$.

## What the Article Does Not Claim

- It does not derive the free energy from a lattice, nor compute the interacting plasma's transport.
- It does not treat the decoupled case: the category's thermodynamics is the equilibrium case.
- It does not compute the trace anomaly's coefficient; it states where the term comes from.
- It does not include the longitudinal and scalar modes: they are not in the physical space, so the photon count is two.
- It does not make the present mass density large: one Planck volume of the microwave background is $2.8\times10^{-4}$ of a proton mass.

## Five-Sentence Summary

1. The thermal state is $\rho=Z^{-1}e^{-H/k_BT}$ over the promoted Fock space, and $H=\sum\omega_r n_r$ factorises the trace into Bose and Fermi geometric series.
2. The pressure is $\varepsilon/3$ because a massless mode's energy scales as $V^{-1/3}$, and the KMS period is $h/(k_BT)=1.30\times10^{32}$ at $7.673\times10^{-33}$.
3. The photon gas has $\varepsilon_\gamma=aT^4$ with $a=1.632\times10^{2}$, $n_\gamma=1.349\times10^{-96}(T/2.816\times10^{-33})^3$ and $\mu_\gamma=0$.
4. The pair plasma has $\mu=0$ by neutrality and, per species, $\frac34$ of the photon's number and $\frac78$ of its energy, so the pair totals $1.75\,aT^4$.
5. The mixture has $g_*=5.5$ and $\varepsilon=2.75\,aT^4$, with the trace anomaly's residue of order $\alpha^2(k_BT)^4/m^4$.

## One-Sentence Version

The Gibbs trace over the promoted Fock space gives a photon gas with two polarisations and $aT^4$ and a pair plasma with $\mu=0$ by neutrality, $\frac34$ and $\frac78$ per species, and a mixture of $g_*=5.5$ at one temperature.

## What This Simplification Omits

- The derivations of the Bose and Fermi products, the full KMS discussion, the integral evaluations, the entropy derivation, the freeze-out and Boltzmann-tail details, the vacuum-energy and second-quantisation discussion in full, the checks list, the summary of notation, the summary, and the further reading.

Kept: the boxed trace, density and neutrality; the factorisation with $Z_{\mathrm B}$, $Z_{\mathrm F}$ and both occupations plus the comparison table; $p=\varepsilon/3$ from $\partial\omega/\partial V=-\omega/(3V)$ and the KMS period; $aT^4$, $a=1.632\times10^{2}$, $n_\gamma$ and the present-universe table; the neutrality proof, $\frac34$ and $\frac78$, the threshold, the $0.192$ mass correction and the $e^{-20}$ freeze-out; $g_*=5.5$, the species table and the $10^{17}$-against-$1.35\times10^{-43}$ rate; and the trace anomaly's $\alpha^2(k_BT)^4/m^4$.
