# __Debye Screening: $\lambda_D$ and Where the Action Constant Re-enters a Classical Length__

----> <a href="../articles_physics/debye-screening-the-debye-length-and-where-h-re-enters-a-classical-length.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The Debye length $\sqrt{\epsilon_0kT/ne^{2}}$ contains no power of the action constant; but the same screening formula written through the compressibility becomes the Thomas–Fermi length when the gas is degenerate, and that length contains the action constant explicitly. The constant re-enters through the density of states, and the crossover is at $kT\sim E_F$.

$$
\boxed{\;
\lambda_D=\sqrt{\frac{\epsilon_0kT}{ne^{2}}}=1.70\times10^{28}
\quad(n=6.65\times10^{-84},T=2.82\times10^{-29}),
\qquad
\lambda_{TF}=\sqrt{\frac{\epsilon_0E_F}{ne^{2}}}=2.47\times10^{24}
\quad(n=6.65\times10^{-76})
\;}
$$

## The Load-Bearing Ideas

### 1. The screened potential

A test charge in the gas is screened: $\phi=\frac{q}{4\pi\epsilon_0r}e^{-r/\lambda_D}$. Poisson's equation with the linearised Boltzmann response, $\delta n=n\,e\phi/kT$, gives the length. The derivation uses the classical distribution — the Boltzmann factor is the $\varepsilon_{\mathrm{cls}}\to0$ limit of the Fermi distribution — and that is where the classicality enters.

### 2. What the length measures

$\lambda_D$ is the distance over which the gas can rearrange its charge. It grows with $T$, because a hotter gas has more thermal energy to spend on rearrangement, and shrinks with $n$ and $e$, because a denser or more strongly charged gas screens more effectively.

### 3. The degenerate limit

Below $kT\sim E_F$ the response becomes $\delta n=\frac32n\,\delta\mu/E_F$, and the length becomes
$\lambda_{TF}=\sqrt{\epsilon_0E_F/ne^{2}}$. The two are one formula with the thermal energy replaced by the Fermi energy.

### 4. Where the action constant enters

$$
E_F=\frac{1}{2m_e}\Bigl(\frac{3n}{8\pi}\Bigr)^{2/3}=5.88\times10^{-29},
\qquad
\lambda_{TF}\propto\frac{n^{-1/6}}{\sqrt{m_ee^{2}/\epsilon_0}}.
$$

The field equation has no action constant; the constitutive relation does. The constant enters through the density of states, and the screening length is the clearest example of a classical length carrying a quantum constant.

### 5. The unified form

$$
k_s^{2}=\frac{e^{2}}{\epsilon_0}\frac{\partial n}{\partial\mu},
\qquad
\frac{\partial n}{\partial\mu}=\frac{n}{kT}\ \text{classical},
\qquad
\frac{\partial n}{\partial\mu}=\frac32\frac{n}{E_F}\ \text{degenerate}.
$$

One formula, two responses. That is the general structure of a classical field theory with a quantum equation of state.

### 6. The applications and the boundary

Plasma: the Debye length sets where neutrality begins, and the electrons per Debye sphere measure the plasma's ideality. Electrolyte: the Debye–Hückel length is the same formula with the ions' masses and charges. Metal: the Thomas–Fermi length sets the surface-charge layer's thickness. Semiconductor: the doping places the gas between the regimes and the length interpolates. The quantity is static: no loop, no radiation, no retardation, and its quantum content is entirely in the equation of state.

## The Length

| regime | $\lambda_D$ | contains action constant? |
|---|---|---|
| laboratory plasma | $5.43\times10^{30}$ | no |
| ionosphere | $\sim2.47\times10^{32}$ | no |
| metal (Thomas–Fermi) | $1.23\times10^{24}$ | yes |

### 7. Where the constant enters

It enters through the compressibility, not through the field equation: the Fermi energy's $n^{2/3}/m_e$ replaces $kT$ in the response. The classical length and the quantum one share their structure and differ in one constitutive coefficient.

### 8. The length's limit

As $kT\to0$ the classical $\lambda_D$ diverges, and the divergence is the Boltzmann response's failure. The Thomas–Fermi length is finite at $T=0$, and the contrast is the article's re-entry point read as a limit.

## What the Article Does Not Claim

- It does not claim the Debye length contains the action constant; it claims the degenerate length does.
- It does not include dynamical screening or Friedel oscillations.
- It does not treat strong test charges; the linear response is assumed.
- It does not claim the two lengths are different formulas.

## Five-Sentence Summary

1. The Debye length $\sqrt{\epsilon_0kT/ne^{2}}$ is classical and contains no power of the action constant.
2. It comes from Poisson's equation with the Boltzmann response, and its value is $1.70\times10^{28}$ for a laboratory plasma.
3. In the degenerate regime the response becomes $\frac32n/E_F$ and the length becomes the Thomas–Fermi length, $2.47\times10^{24}$ for a metal.
4. The Fermi energy contains the action constant, so the degenerate length does too: $\lambda_{TF}\propto n^{-1/6}/\sqrt{m}$.
5. Both lengths are $k_s^{-2}=\frac{e^{2}}{\epsilon_0}\partial n/\partial\mu$: one formula, with the action constant in the response.

## One-Sentence Version

The Debye length is classical and constant-free, but its degenerate successor, the Thomas–Fermi length, contains the action constant through the density of states, so the constant re-enters a classical length at the crossover $kT\sim E_F$.

## What This Simplification Omits

- The conventions preamble, the solution's derivation detail, the self-consistency condition, the applications' detail, the neighbouring objects, the fifteen-item checks list, the notation table and the further reading.

Kept: the screened potential and the Boltzmann response; the length's meaning; the degenerate limit; the explicit action constant; the unified compressibility formula; the applications and the static boundary.
