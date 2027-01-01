# __Creation Pressure and the Two Branches__

----> <a href="../articles_physics_simplified/creation-pressure-and-the-two-branches_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## The Thermodynamic Balance

All equations are in the Original Planck Units, $h=c_0=G=k_B=1$.

A fluid with physical particle number density $n$ has
$$
N\propto n a^3
$$
particles in a comoving volume; $N$ is the number of particles in a comoving cell, $n$ the number in a unit proper volume, and the two differ by the volume factor $a^{3}$. Define the fractional creation rate per particle
$$
\Gamma\equiv\frac{\dot N}{N}=\frac{\dot n}{n}+3H ,
$$
the net rate of creation minus annihilation in a comoving cell. For a fluid of energy density $\rho$ and pressure $p$, the thermodynamic balance in the presence of creation is
$$
\dot\rho+3H(\rho+p)=\Gamma(\rho+p),
$$
equivalently
$$
\dot\rho+3H(\rho+p+p_c)=0,
\qquad
p_c=-\frac{\rho+p}{3H}\,\Gamma .
$$
This is the Prigogine / Lima–Calvão–Waga creation-pressure form. The creation term is not a source in the energy equation: it is a pressure that cancels part of the dilution, or equivalently a negative pressure added to the effective stress. The identity is exact when the created particles have the equation of state of the fluid, which is the case for the dust sector used below, where $\rho=mn$ and $p=0$.

## The Two Checks

The formula must reduce to ordinary conservation when nothing is created:
$$
\Gamma=0\quad\Longrightarrow\quad p_c=0,\quad \dot\rho+3H(\rho+p)=0 .
$$
For dust this is $n\propto a^{-3}$, the ordinary dilution. And with $\rho+p>0$ and $H>0$,
$$
\Gamma>0\ \Longrightarrow\ p_c<0 .
$$
Creation therefore pushes space. Conversely, $\Gamma<0$ (net annihilation) gives $p_c>0$, which pulls.

## The Degenerate Case

If $\rho+p=0$ the source vanishes for **any** $\Gamma$:
$$
\rho+p=0\quad\Longrightarrow\quad p_c=0,\quad \dot\rho=0 .
$$
A vacuum-like sector is a fixed point of the balance whatever the creation rate does, because the fluid has no pressure to exchange work with. This is not a pathology; it is what makes the combined dark sector consistent, and it is used in [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html), where the particle and tension terms cancel in $\rho+p$ while $\rho$ stays positive.

## The Fixed Point

Let the rate be proportional to the expansion rate, $\Gamma=gH$ with $g$ a number. Then
$$
\frac{\dot n}{n}=\Gamma-3H=(g-3)H
\quad\Longrightarrow\quad
n\propto a^{\,g-3},
\qquad
\rho=mn\propto a^{\,g-3} .
$$
The scaling has four cases. For $g=0$ it is ordinary dilution, $a^{-3}$. For $0<g<3$ the density dilutes more slowly than dust. For $g=3$ it is **constant**: the creation exactly replaces the dilution, $n$ stays fixed as the volume grows, and the density does not move. For $g>3$ the density grows.

The constant-density solution is therefore a fixed point at $g=3$, and it is not attracting: perturb $g=3+\varepsilon$ and $\rho\propto a^{\varepsilon}$, which grows without bound for $\varepsilon>0$ and decays for $\varepsilon<0$. Keeping $\rho_d$ approximately constant over an epoch requires $\Gamma=3H$ to hold **throughout** that epoch, not merely today. This is an assumption on the coupling, not a consequence of the balance; it is listed as an open item in [Micro-Grain, Open Problems and Observational Status](micro-grain-open-problems-and-observational-status.html).

## The Effective Equation of State at the Fixed Point

With $\Gamma=gH$ the creation pressure is a fixed fraction of the density,
$$
p_c=-\frac{\rho+p}{3}\,\frac{\Gamma}{H}=-\frac{g}{3}\,(\rho+p),
$$
and for dust ($p=0$) the effective equation of state of the created sector is
$$
w_{\mathrm{eff}}=\frac{p_c}{\rho}=-\frac{g}{3}.
$$
The fixed point $g=3$ is therefore exactly $w_{\mathrm{eff}}=-1$: the constant-density solution and the vacuum equation of state are the same condition, not two coincidences. Away from the fixed point the two travel together: $g=3+\varepsilon$ gives $\rho\propto a^{\varepsilon}$ and $w_{\mathrm{eff}}=-1-\varepsilon/3$, so a departure from $\Lambda$CDM and a departure from constant density are the same statement. That is the model's one observable handle, and it is the reason the observational bound on $w$ converts directly into a bound on $\Gamma/H$, as noted in [Micro-Grain, Open Problems and Observational Status](micro-grain-open-problems-and-observational-status.html).

| $g=\Gamma/H$ | $\rho\propto$ | $w_{\mathrm{eff}}$ | reading |
|---|---|---|---|
| $0$ | $a^{-3}$ | $0$ | ordinary dust, no creation |
| $0<g<3$ | $a^{g-3}$ | $-g/3$ | dilutes, slower than dust |
| $3$ | $a^{0}$ | $-1$ | dark branch, $\Lambda$CDM |
| $6.6$ | $a^{3.6}$ | $-2.2$ | baryon branch, phantom, rejected |
| $>3$ | grows | $<-1$ | phantom-like |

## What Fixes the Dark Density and What Does Not

The identification fixes the product $m n=\rho_d$; it does not fix $m$ and $n$ separately, because no particle–cell count is assumed — see [Micro-Grain, Open Problems and Observational Status](micro-grain-open-problems-and-observational-status.html). The dark branch therefore has a free mass scale and predicts no particle number density, no mass, and no cross-section: $\rho_\Lambda$ sets the product only. It also does not explain why $\rho_d$ today is of the order of $\rho_m$ (the coincidence problem); the density is a coupling constant chosen to match, not an outcome.

## The Identification

The model's central claim is that the cosmological term is the coarse-grained creation stress:
$$
\rho_\Lambda=\frac{\Lambda}{8\pi}\;\longleftrightarrow\; -p_c ,
$$
with $\Lambda\equiv8\pi\rho_d$. Matching the observed $\rho_\Lambda\simeq1.1\times10^{-122}$ Planck units fixes the present creation rate instead of adding a free parameter. This is a phenomenological identification; neither $\Lambda$ nor the Friedmann equation is derived in the corpus. With the creation term included, the second Friedmann equation on the curved FLRW ansatz reads
$$
\frac{\ddot a}{a}=-\frac{4\pi}{3}\big(\rho_m+\rho_d+3(p_m+p_{c,d})\big),
\qquad
H^2=\frac{8\pi}{3}\big(\rho_m+\rho_d\big)-\frac{k}{a^2},
$$
where $p_{c,d}$ is the dark-sector creation pressure and a separate $p_{c,m}$ would enter if ordinary matter were also created. The corpus carries the FLRW frame for $k=0,\pm1$ ([FLRW in the Frame Route](flrw-in-the-frame-route.html)) but does not derive the Friedmann equations; the creation term is the new input.

## The Dark Branch

Let the created sector be dark particles of fixed rest mass $m$ with $\rho_d=m n>0$ and $p_d=0$. Matching $p_c=-\rho_d$ gives
$$
-\rho_d=-\frac{\rho_d}{3H}\,\Gamma
\quad\Longrightarrow\quad
\Gamma=3H .
$$
So the dark branch is exactly the $g=3$ fixed point of the previous section: new particles keep $n$ constant as the volume grows, $\rho_d$ stays constant with fixed $m$ and no evolving mass is needed, and $\Gamma=3H$ generates $N\propto a^3$, a factor $e^3\simeq20$ per Hubble time, doubling every $\ln 2/\Gamma\simeq3$ Gyr at the present rate $\Gamma\simeq6.8\times10^{-18}\,\mathrm{s}^{-1}$. The rest energy supplies $\rho_\Lambda$, the creation pressure supplies $p_c=-\rho_\Lambda$, and the effective stress has
$$
w_{\mathrm{eff}}=\frac{0+p_c}{\rho_d}=-1,
\qquad
\rho_d+p_{\mathrm{eff}}=0 :
$$
the null energy condition is saturated. The background is observationally $\Lambda$CDM. Because the density stays at the fixed point, the branch makes the creation rate a number fixed by $\rho_\Lambda$: today $\Gamma=3H_0$, one number for one observed quantity.

## The Baryon Branch

If creation acted on ordinary dust ($\rho\simeq\rho_m$, $p=0$), matching $p_c=-\rho_\Lambda$ would require
$$
\Gamma=3H\,\frac{\rho_\Lambda}{\rho_m}\simeq6.6H
\quad\text{today},
\qquad
\rho_\Lambda/\rho_m\simeq2.2,
$$
so
$$
p_c=-\frac{\rho_m}{3H}\,\Gamma=-\rho_\Lambda\simeq-2.2\,\rho_m<-\rho_m :
$$
an effective phantom stress ($w_{\mathrm{eff}}\simeq-2.2<-1$). In the fixed-point language the baryon branch is $g=6.6$: the created density grows as $a^{3.6}$ instead of standing still, which is why the branch is not a constant-$\Lambda$ background. It is rejected because a phantom effective stress is not the tension the hypothesis has a creation event create, not because the model adopts the null energy condition as a postulate. The viable branch is therefore the dark one; deriving $\Lambda$ from baryon creation alone is not viable.

## Average Expansion and Future Contraction

At the present epoch creation exceeds annihilation, so the average is expansion, with the creation pressure contributing the acceleration. The stability of the fixed point says what happens if that stops: a rate below $\Gamma=3H$ gives $\varepsilon<0$, the dark density decays and $w_{\mathrm{eff}}$ rises above $-1$; if the rate falls far enough that $g<1$, the effective stress no longer accelerates, and with the accumulated mass still diluting as $a^{-3}$ the expansion can turn around. This future contraction is a secondary aspect of the model, not its present claim, and it is an extra assumption: constant $\Lambda$ never turns around.

## Relation to Existing Physics

- **Prigogine.** Irreversible thermodynamics with particle creation gives an effective negative pressure; this article is the direct use of that framework.
- **Lima–Calvão–Waga.** The creation-pressure form $p_c=-(\rho+p)\Gamma/(3H)$ is theirs and has been studied as a dark-energy candidate.
- **Friedmann cosmologies with creation.** The term is standard in that literature; the speculation here is the microphysical reading, $p_c\leftrightarrow p_T$, not the thermodynamics. The fixed-point analysis with $\Gamma\propto H$ is the same one that appears in the creation-pressure dark-energy papers under the name of a de Sitter attractor.
- **Running vacuum.** The identification of $\Lambda$ with a process that tracks the expansion rate rather than a constant is also the idea of running-vacuum models; there the source is the renormalisation scale, here it is the creation stress.

## What This Article Does Not Claim

It does not derive $\Lambda$: the identification is an ansatz. It does not derive the creation rate: $\Gamma$ is an input, and the coupling that sets it is open. It does not claim the dark branch is testable as against $\Lambda$CDM: the background coincides with it. It does not claim the baryon branch is viable: it is rejected. It does not claim the fixed point is reached from a generic initial state: $g=3$ is repulsive, so a constant dark density is a condition assumed for the epoch, not an outcome. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), uses $w_{\mathrm{eff}}=-\Gamma/(3H)$ as its only handle and inherits this row's verdict: the bound $|\Gamma/H-3|<0.06$ constrains an input and is not a test.

## Further Reading

- [Biquaternion Universe Dynamic Theory: Creation Pressure and Growth](biquaternion-universe-dynamic-theory-creation-pressure-and-growth.html), for the overview.
- [The Creation Tension and Its Conservation](the-creation-tension-and-its-conservation.html), for the stress whose pressure $p_c$ is.
- [FLRW in the Frame Route](flrw-in-the-frame-route.html), for the frame the Friedmann equations are written on.
- [Micro-Grain, Open Problems and Observational Status](micro-grain-open-problems-and-observational-status.html), for the open items.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the additional theory whose only handle on its event rate is this article's $w_{\mathrm{eff}}=-\Gamma/(3H)$.
