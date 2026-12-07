# __The Rayleigh–Jeans Failure: Equipartition, Unbounded Modes and the Photon Gas the Corner Cannot Have__

----> <a href="../articles_physics/the-rayleigh-jeans-failure-equipartition-unbounded-modes-and-the-photon-gas-the-corner-cannot-have.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** Equipartition gives every Maxwell mode $kT$, the mode density $8\pi\nu^{2}/c^{3}$ is unbounded, and the energy density is infinite at every positive temperature. The corner's radiation thermodynamics fails by a mechanism, not by a correction, and the mechanism locates the action quantum in the count of accessible states of a mode.

$$
\boxed{\;
u(\nu)\,\mathrm d\nu=\frac{8\pi\nu^{2}}{c^{3}}\,kT\,\mathrm d\nu,
\qquad
u=\int_{0}^{\infty}\frac{8\pi\nu^{2}kT}{c^{3}}\,\mathrm d\nu=\infty
\;}
$$

## The Load-Bearing Ideas

### 1. Both factors are theorems of the corner

The mode density $8\pi\nu^{2}/c^{3}$ is a theorem of the Maxwell equation — two polarisations per wave vector, a sphere in wave-number space. Equipartition is a theorem of classical statistical mechanics: a harmonic oscillator at temperature $T$ has mean energy $kT$, independent of frequency. The corner has no third ingredient to alter either, so the product is its own answer and not an approximation a better calculation would improve.

### 2. The divergence is cubic

$\int_{0}^{\infty}\nu^{2}\,\mathrm d\nu$ diverges as $\nu^{3}$, the worst ultraviolet divergence a local field theory can produce in a thermodynamic quantity. The energy density, heat capacity and pressure are infinite and the free energy is minus infinity. The failure is not soft and not logarithmic.

### 3. A cutoff, for scale

Cutting at $\nu_{\max}=c/a$ with $a=2.468\times10^{24}$ gives $\nu_{\max}=4.053\times10^{-25}$ and

$$
u=\frac{8\pi kT}{3}\nu_{\max}^{3}
=8.378\times8.447\times10^{-31}\times6.658\times10^{-74}
=4.746\times10^{-103}
$$

at $T=8.447\times10^{-31}$. The measured $aT^{4}=1.633\times10^{2}\times5.087\times10^{-121}=8.31\times10^{-119}$ is smaller by $5.7\times10^{15}$. The cutoff dependence — the answer moves with its cube — is the proof that the classical theory has no prediction here.

### 4. What survives

$p=u/3$ survives, because it is a statement about the stress tensor and is independent of the occupation. The corner therefore has a radiation fluid with the right equation of state and an infinite normalisation: right stress, wrong energy. No peak, no displacement law, no Stefan–Boltzmann coefficient.

### 5. Where $h$ sits

The mode's action is $E/\nu$, and a classical oscillator can carry any action down to zero. The quantised mode's action is an integer multiple of the action quantum, so its states are spaced by $\nu$ and a mode with $\nu\gg kT$ has no accessible excited state. The density of modes is untouched; what changes is the count of *accessible* states per mode. The number of accessible modes is of order $(kT)^{3}$ per unit volume, with the crossover at $\nu=kT=8.447\times10^{-31}$ for $T=8.447\times10^{-31}$. That is the precise sense of the corpus's phrasing: the action quantum sits in the mode count, not in the dynamics.

### 6. The deformation

Restoring the action quantum replaces $kT$ by $\nu/(e^{\nu/kT}-1)$, whose small-argument limit is $kT$ and whose large-argument limit is the Wien tail. The corner takes the first limit at every frequency; the tail is what it can never reach. The failure is not of the Maxwell field, which is a good classical field, but of the pair (classical field, classical statistics): either member can be kept, and the corner keeps both.

### 7. No subtraction, only a cutoff

The quantised theory removes the vacuum divergence by normal ordering; the corner cannot, because its divergence is a statement about the theory and not a scheme's residue. Cutting the sum at a lattice spacing gives $u\sim kT/a^{3}$, a thermodynamic quantity that depends on microstructure — the mark of a missing mechanism. Zero-point subtraction would not help either: it removes the $T=0$ divergence and leaves the thermal one, so what is needed is a change in the mode count itself.

### 8. Where the chain breaks

Field element, stress tensor, fluid equations, thermodynamic identities: every link is an exact theorem of the classical field. The chain breaks at the mode sum, which is a statistical assumption laid on the theory, and that is the only place $h$ would have entered. Running the chain backwards, a measured Planck spectrum fixes the mode count and therefore $h$ without reference to the field equations. The one prediction that survives is $p=u/3$, which follows from the stress tensor's trace.

## The Numbers

| quantity | corner's value | note |
|---|---|---|
| energy per mode | $kT$ | equipartition |
| spectral density | $u_\nu\propto\nu^{2}kT$ | Rayleigh–Jeans, unbounded |
| total energy | $\propto T\nu_{\max}^{3}$ | divergent |
| equation of state | $p=u/3$ | survives the repair |
| scaling | $u\propto T^{4}$ | survives at fixed cutoff |

### 9. What the failure locates

The failure's shape is what identifies the missing physics: a power law is what a cutoff produces, and the measured exponential in $\nu/kT$ is what a quantum produces. The corner's thermodynamics is correct in its ratios and undefined in its scale, so the measured Planck spectrum fixes the action quantum through the failure and not through any field equation.

## What the Article Does Not Claim

- It does not derive the Planck spectrum or Stefan–Boltzmann; those belong to the quantised thermodynamics.
- It does not claim the classical field is wrong: its mode density and its $p=u/3$ are correct.
- It does not claim the lattice-cutoff number is a prediction; the cutoff dependence shows it is not.
- It does not add a small correction to the Rayleigh–Jeans law; the law is infinite.

## Five-Sentence Summary

1. Every Maxwell mode gets $kT$ by equipartition, and the mode density grows as $\nu^{2}$.
2. The product integrates to infinity at every positive temperature, cubically.
3. A lattice cutoff gives $4.746\times10^{-103}$ at $T=8.447\times10^{-31}$ against a measured $8.27\times10^{-119}$, and the cutoff dependence shows the answer is an artefact.
4. The equation of state $p=u/3$ survives because it does not depend on the occupation; the normalisation does not.
5. The action quantum sits in the accessible-state count of a mode, whose crossover frequency is $kT$.

## One-Sentence Version

The classical corner's photon gas has the right equation of state and an infinite energy density, because a classical mode can be excited by an arbitrarily small action and there are infinitely many of them.

## What This Simplification Omits

- The conventions preamble, the fluid limit's stress tensor, the informational-sector reading of the mode's action, the Casimir-difference neighbour, the fifteen-item checks list, the notation table and the further reading.

Kept: the two theorems and their product; the cubic divergence; the two numbers at $T=8.447\times10^{-31}$ and their ratio; the surviving equation of state; the accessible-state reading of $h$ and the crossover frequency; the deformation to the Planck occupation.
