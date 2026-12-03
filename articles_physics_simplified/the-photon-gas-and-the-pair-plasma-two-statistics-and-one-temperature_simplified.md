# __The Photon Gas and the Pair Plasma: Two Statistics and One Temperature (simplified)__

----> <a href="../articles_physics/the-photon-gas-and-the-pair-plasma-two-statistics-and-one-temperature.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The photon gas contributes two polarisations and $aT^4$; the pair plasma contributes two species with opposite chemical potentials, and neutrality gives $\mu=0$: $\varepsilon_\gamma=aT^{4}$, $n_\gamma=16\pi\zeta(3)(k_BT)^{3}/(h^{3}c^{3})$, $\varepsilon_{e^{+}e^{-}}=\frac78\varepsilon_\gamma$ and $n_{e^{-}}=\frac34 n_\gamma$ per species, so the mixture has $g_{*}=2+\frac78\times4=5.5$. The pair's total energy is $\frac74\varepsilon_\gamma$ and the mixture's is $(1+\frac74)aT^4=\frac{11}{4}aT^4=g_*\,aT^4/2$.

## The Load-Bearing Ideas

### 1. The photon integral evaluated

The energy density is twice the one-polarisation integral, because the photon has two transverse states. With $\mathrm d^3p=4\pi p^2\mathrm dp$ and $x=cp/k_BT$, so $p=(k_BT/c)x$ and $\mathrm dp=(k_BT/c)\mathrm dx$,

$$
\varepsilon_\gamma=2\int\frac{\mathrm d^{3}p}{h^{3}}\frac{cp}{e^{cp/k_BT}-1}
=\frac{8\pi(k_BT)^{4}}{h^{3}c^{3}}\int_0^\infty\frac{x^{3}\mathrm dx}{e^{x}-1}
=\frac{8\pi^{5}}{15}\frac{(k_BT)^{4}}{h^{3}c^{3}},
$$

using $\int x^3\mathrm dx/(e^x-1)=\Gamma(4)\zeta(4)=6\cdot\pi^4/90=\pi^4/15$. The coefficient is $8\pi^5/15$ and not $\pi^2/15$: the difference is $(2\pi)^3$, the conversion from angular measure to cycles, the same conversion that turns $h$ into the angular action. Writing $\varepsilon_\gamma=aT^4$,

$$
a=\frac{8\pi^{5}k_B^{4}}{15h^{3}c^{3}}=7.566\times10^{-16}\ \mathrm{J\,m^{-3}K^{-4}} .
$$

The number is small because $h^3c^3$ in the denominator is large, which is why a room-temperature photon gas is negligible and the microwave background is not.

### 2. The number, the pressure and the entropy

One fewer power of $x$ gives $n_\gamma=8\pi(k_BT)^3/(h^3c^3)\int_0^\infty x^2\mathrm dx/(e^x-1)$ with $\int x^2\mathrm dx/(e^x-1)=2\zeta(3)$, so

$$
n_\gamma=\frac{16\pi\zeta(3)}{h^{3}c^{3}}(k_BT)^{3}=2.029\times10^{7}\left(\frac{T}{\mathrm K}\right)^{3}\ \mathrm{m^{-3}},
$$

since $16\pi\zeta(3)=60.42$. The pressure is $p_\gamma=\varepsilon_\gamma/3$, because a massless mode's energy scales as $V^{-1/3}$; the entropy is $s_\gamma=(\varepsilon_\gamma+p_\gamma)/T=\frac43aT^3$, so $\varepsilon_\gamma/s_\gamma=3T/4$, which at $2.725\ \mathrm{K}$ is $2.04\ \mathrm{K}$ or $2.82\times10^{-23}\ \mathrm{J}$ per unit entropy. The chemical potential is zero because the photon number is not conserved: the only conserved number in the electromagnetic sector is the charge, which the photon does not carry. That value is the statement that a photon gas is the archetype of a $p=\varepsilon/3$ fluid, and the entropy is the quantity that survives a change of volume without a temperature being assigned to it.

| quantity at $T=2.725\ \mathrm{K}$ | value | how it follows |
|---|---|---|
| $n_\gamma$ | $4.11\times10^{8}\ \mathrm{m^{-3}}$ | $2.029\times10^{7}\times2.725^{3}$ |
| $\varepsilon_\gamma$ | $4.17\times10^{-14}\ \mathrm{J\,m^{-3}}$ | $aT^{4}$ |
| $\varepsilon_\gamma$ in mixed units | $0.260\ \mathrm{eV\,cm^{-3}}$ | $4.17\times10^{-14}/1.602\times10^{-19}/10^{6}$ |
| $\rho_\gamma=\varepsilon/c^{2}$ | $4.64\times10^{-31}\ \mathrm{kg\,m^{-3}}$ | $\varepsilon/8.988\times10^{16}$ |
| $s_\gamma$ | $2.04\times10^{-14}\ \mathrm{J\,m^{-3}K^{-1}}$ | $\frac43aT^{3}$ |

### 3. The pair plasma: neutrality and the two integrals

Each species has two spin states, and the electron's number is $n_{e^-}=2\int\mathrm d^3p/h^3\,(e^{(E_p-\mu)/k_BT}+1)^{-1}$ with $E_p=\sqrt{p^2c^2+m^2c^4}$; the positron's is the same with $\mu\to-\mu$. Neutrality reads $n(\mu)=n(-\mu)$, and $n(\mu)$ is strictly increasing because differentiating the integrand in $\mu$ multiplies it by $e^{(E-\mu)/k_BT}/(e^{(E-\mu)/k_BT}+1)^2>0$, so $\mu=0$. In the massless limit at $\mu=0$, $E_p=cp$ and

$$
n=\frac{8\pi(k_BT)^{3}}{h^{3}c^{3}}\int_0^\infty\frac{x^{2}\mathrm dx}{e^{x}+1}
=\frac{12\pi\zeta(3)}{h^{3}c^{3}}(k_BT)^{3}=\frac34 n_\gamma,
\qquad
\varepsilon=\frac78\cdot\frac{8\pi^{5}}{15}\frac{(k_BT)^{4}}{h^{3}c^{3}}=\frac78\varepsilon_\gamma,
$$

because the Fermi integrals are $(1-2^{-2})\Gamma(3)\zeta(3)=\frac34\cdot2\zeta(3)$ and $(1-2^{-3})\Gamma(4)\zeta(4)=\frac78\cdot\pi^4/15$. The $\frac34$ is the exclusion principle removing one quarter of the bosonic count; the energy weights the high-$x$ tail more heavily, so exclusion costs $\frac18$ there against $\frac14$ in the number. The two fractions are therefore not independent: they are the two moments of the same Fermi integral, and the difference between them is what makes a massive pair plasma's pressure fall below $\varepsilon/3$. Two species double the values: $\varepsilon_{e^+e^-}=\frac74\varepsilon_\gamma=1.75\,aT^4$ and $n_{e^-}+n_{e^+}=\frac32n_\gamma$.

| integral | boson | fermion | fermion/boson |
|---|---|---|---|
| $\int_0^\infty x^{2}\mathrm dx/(e^{x}\mp1)$ | $2\zeta(3)=2.404$ | $\frac32\zeta(3)=1.803$ | $\frac34$ |
| $\int_0^\infty x^{3}\mathrm dx/(e^{x}\mp1)$ | $\pi^{4}/15=6.494$ | $\frac78\pi^{4}/15=5.682$ | $\frac78$ |

### 4. The threshold, the mass correction and freeze-out

The mass correction, expanding in $m^2c^4/E^2$, is $n=n_0[1-(\ln2/(3\zeta(3)))(m_ec^2/k_BT)^2]$ with $\ln2/(3\zeta(3))=0.192$, so at $k_BT=2m_ec^2$ the density is low by $0.192/4=4.8$ per cent; the energy's correction has a different coefficient, which is why a massive pair plasma has $p<\varepsilon/3$. The pair threshold is $2m_ec^2=1.022\ \mathrm{MeV}$, or $1.19\times10^{10}\ \mathrm{K}$ if all the energy is thermal, but suppression begins at $k_BT=m_ec^2=0.511\ \mathrm{MeV}$, that is $T=5.93\times10^{9}\ \mathrm{K}$, because the tail supplies the second half. At $k_BT\ll m_ec^2$ the density is the Boltzmann form $n_{e^-}\approx2(2\pi m_ek_BT)^{3/2}/h^3\,e^{-(m_ec^2-\mu)/k_BT}$, and freeze-out occurs at $k_BT\sim m_ec^2/20\approx25\ \mathrm{keV}$, where $e^{-20}=2.06\times10^{-9}$ leaves about one pair per $10^9$ photons. The observed electron excess is the same order — the baryon-to-photon ratio is $6\times10^{-10}$ — but it is a baryon asymmetry, not a thermal relic; the article states an order, not an identity. The Boltzmann form is the low-temperature tail of the same integral, and the freeze-out temperature is where the tail's exponential begins to cost more than the expansion can supply.

### 5. The mixture

Summing the two gases at one temperature,

$$
\varepsilon=aT^{4}\Bigl(1+\frac74\Bigr)=\frac{11}{4}aT^{4}=2.75\,aT^{4},
\qquad
g_{*}=2+\frac78\times4=5.5,
$$

with the relation $\varepsilon=g_*\,aT^4/2$, the $\frac12$ being the photon's two states.

| species | spin states | statistical weight | contribution to $g_*$ |
|---|---|---|---|
| photon | $2$ | $1$ | $2$ |
| $e^{-}$ | $2$ | $\frac78$ | $1.75$ |
| $e^{+}$ | $2$ | $\frac78$ | $1.75$ |
| total | $6$ | — | $5.5$ |

The one temperature is the equilibrium's, maintained by pair annihilation and Compton scattering, and it fails only when the reactions fall out of equilibrium. For $k_BT\gg m_ec^2$, $g_*=5.5$; for $k_BT\ll m_ec^2$ the pairs are suppressed and $g_*\to2$ — at $k_BT=0.1\ \mathrm{MeV}$ the factor $e^{-5.11}=6.0\times10^{-3}$ makes the pair contribution about $0.02$, so $g_*=2.02$. The crossover is not a step but the exponential, its width the factor twenty between $25\ \mathrm{keV}$ and $511\ \mathrm{keV}$.

### 6. Entropy, the temperature's history, and the anomaly's residue

The entropy density is $s=\frac43g_{*s}aT^3$ with $g_{*s}=g_*$ when every species is massless, and entropy conservation in a comoving volume, $sa^3=\text{const}$, gives $T\propto1/(a\,g_{*s}^{1/3})$. When the pairs annihilate and $g_{*s}$ drops from $5.5$ to $2$, the photon temperature is raised by $(5.5/2)^{1/3}=1.40$ relative to the scaling it would have had, which is why the cosmic neutrino background is cooler than the microwave background by $(4/11)^{1/3}=0.714$. The entropy argument is the only place the two temperatures are related, and it is a statement about the photon bath alone: the neutrinos decouple while $g_{*s}$ still counts them, and the photons are heated afterwards by the pairs' annihilation. The pressure's deviation from $\varepsilon/3$ has a piece of order $\alpha^2(k_BT)^4/m^4$ at low temperature, the thermal Euler–Heisenberg term and the trace anomaly's residue; at $k_BT=m_ec^2$ its relative size is $\alpha^2=(1/137.036)^2=5.3\times10^{-5}$, falling as $(k_BT/m_ec^2)^4$.

## What the Article Does Not Claim

- It does not compute the interacting plasma's transport, nor treat the neutrino background.
- It does not assume the one temperature: the reactions maintain it, and it fails out of equilibrium.
- It does not treat the decoupled case, which is the cosmology's.
- It does not compute the trace anomaly's coefficient; it states the scaling and leaves the coefficient to the effective theory.
- It does not identify the thermal relic with the baryon asymmetry; the agreement is an order.

## Five-Sentence Summary

1. The photon energy is $2\int\mathrm d^3p/h^3\,cp/(e^{cp/k_BT}-1)=8\pi^5/15\,(k_BT)^4/(h^3c^3)=aT^4$ with $a=7.566\times10^{-16}$.
2. The photon number is $16\pi\zeta(3)(k_BT)^3/(h^3c^3)=2.029\times10^7(T/\mathrm K)^3\ \mathrm{m^{-3}}$, with zero chemical potential because the number is not conserved.
3. The pair plasma has $\mu=0$ by neutrality and, per species, $\frac34$ of the photon number and $\frac78$ of its energy, from $1-2^{-2}$ and $1-2^{-3}$.
4. The mixture has $g_*=2+\frac78\times4=5.5$ and $\varepsilon=\frac{11}{4}aT^4=2.75\,aT^4$ at one temperature.
5. Entropy conservation gives $T\propto1/(a g_{*s}^{1/3})$, so pair annihilation reheats the photons by $(5.5/2)^{1/3}=1.40$.

## One-Sentence Version

Two statistics, one temperature: the photon gas is $aT^4$ with two polarisations, the pair plasma is two species with $\mu=0$ and $\frac34$ and $\frac78$ of the photon's number and energy per species, and the mixture has $g_*=5.5$.

## What This Simplification Omits

- The full integral substitutions, the pressure and entropy derivations, the Boltzmann-tail derivation, the decoupling discussion, the entropy-transfer argument in full, the checks list, the summary of notation, the summary, and the further reading.

Kept: the evaluated photon integral and $a=7.566\times10^{-16}$; $n_\gamma$ and the present-universe table; the neutrality proof and the $\frac34$ versus $\frac78$ integrals with the comparison table; the mass correction, the threshold and the $e^{-20}$ freeze-out; the mixture $g_*=5.5$ with its table and the $0.1\ \mathrm{MeV}$ limit; and the entropy history with $(5.5/2)^{1/3}=1.40$, $(4/11)^{1/3}=0.714$ and $\alpha^2=5.3\times10^{-5}$.
