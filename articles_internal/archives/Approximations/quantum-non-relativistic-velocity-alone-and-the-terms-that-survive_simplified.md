# __Quantum Non-Relativistic: $v/c\to0$ Alone, and the Terms That Survive (simplified)__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

----> <a href="quantum-non-relativistic-velocity-alone-and-the-terms-that-survive.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Move the velocity coordinate and leave the loop coordinate alone, and the result is non-relativistic quantum electrodynamics — electrons, photons and nuclei, in which the electron may still radiate, still carry an anomalous moment and still be bound, but in which the positron has been integrated out:

$$
\mathcal{L}_{\mathrm{NRQED}}=\tilde{\Xi}^\dagger\Bigl(iD_0+\frac{\mathbf{D}^2}{2m}+\frac{\mathbf{D}^4}{8m^3}+c_F\frac{e}{2m}\boldsymbol\sigma\cdot\mathbf{B}+c_D\frac{e}{8m^2}\nabla\cdot\mathbf{E}+\cdots\Bigr)\tilde{\Xi}-\tfrac14\sum_{\mu\nu}\varepsilon_\mu\varepsilon_\nu F_{\mu\nu}F_{\mu\nu},
$$

with $D_0=\partial_0+ieA_0$, $\mathbf{D}=\nabla-ie\mathbf{A}$, and the coefficients $c_F,c_D,\dots$ fixed by matching to QED at the electron mass. It is the corner in which the most precisely verified predictions in physics live.

Why it is not the previous corner: that one also sends $v/c\to0$ but sends $h\to0$ first, and the difference is decisive — there the spin–orbit coefficient was a classical kinematic fact, here the $c_F$ multiplying the magnetic moment is $1+\alpha/\pi+\cdots$ and the entire Lamb shift is a loop that survives the velocity limit.

## The Load-Bearing Ideas

### 1. The limit, applied to two rows, with the antiparticle put inside the coefficients

$$
\sum_f\bar{\tilde{\Xi}}_f\bigl(i\sum_\mu\varepsilon_\mu\gamma_\mu D_\mu-m_f\bigr)\tilde{\Xi}_f-\tfrac14\sum_{\mu\nu}\varepsilon_\mu\varepsilon_\nu F_{\mu\nu}F_{\mu\nu}\;\xrightarrow{\ v/c\to0\ }\;\mathcal{L}_{\mathrm{NRQED}},
$$

with the antiparticle integrated out rather than dropped, so that it reappears in the coefficients.

The deleted set is the lower component and the negative-energy states; the surviving set is the upper component and its first relativistic corrections — and $c_F=1+\frac{\alpha}{\pi}+\cdots$ is where the antiparticle went, not absent from the corner but inside a coefficient, which is the difference between this corner and a truncation that simply deletes the positron. The field row passes through untouched, because Maxwell's density is already velocity-free; and of the four operators three are corrections while the fourth, $\mathbf{D}^2/2m$ surviving with its minimal coupling intact, is the reason the corner is not the free layer — the four-point and three-point couplings are still there, only their relativistic relatives are gone.

### 2. Three routes that must agree

Route one, Foldy–Wouthuysen: apply a unitary transformation block-diagonalising the Dirac Hamiltonian in powers of $1/m$, whose upper block becomes a two-component Hamiltonian with the kinetic correction $\mathbf{p}^4/8m^3$, the spin–orbit term, the Darwin term and the magnetic coupling — the transformation is a series, and truncating it is the corner's truncation.

Route two, integrate out the antiparticle: the Dirac field splits into a large and a small two-component part, the small part is solved for and substituted, and since its energy cost is $2m$ (it is *heavy*) removing it is an integration at the scale $2m$ whose price is a set of contact terms.

Route three, match: write every operator allowed by the symmetries — Hermiticity, rotational invariance, parity, charge conjugation and the residual $\mathrm{U}(1)$ — with arbitrary coefficients, and fix them by computing the same observable in full QED and in the corner. This is the route that makes the corner predictive beyond its leading terms, because it produces $c_F$ rather than assuming it.

What the three share: each produces the same operator list, and each produces coefficients that are not free but functions of $\alpha$ and $\log(m/\mu)$ — the corner has no new parameters, only matched ones.

### 3. What the corner reproduces

The hydrogen spectrum to the fine structure: the leading terms give the Bohr levels, the relativistic correction, the spin–orbit and Darwin terms, and the $j$-dependent fine structure follows — shared with the previous corner and not the achievement.

The Lamb shift, $1.4295\times10^{-34}$ for $n=2$: the loop produces a $\log(m/\mu)$ that the corner's own operators carry as a coefficient, the physical prediction is independent of $\mu$, and this is the first corner in the section that can reproduce the measured splitting.

The hyperfine splitting, $1.9194\times10^{-34}$ for the $1s$ level: the spin–spin interaction is a tree-level operator of the corner, its precision limited by the proton's magnetic structure, a matching coefficient from the quark level and not an object of this theory.

The electron's anomalous moment to twelve digits: $a_e=1.15965218059(13)\times10^{-3}$ measured, and the corner's series in $\alpha$ reproduces it to the precision of the measurement — the corner's signature, because it requires the loop and forbids the pair, the leading term being $\alpha/2\pi$. And the $1s$–$2s$ transition in hydrogen, measured to a relative $10^{-15}$ and predicted to that accuracy once the proton radius is supplied, the corner not being the limit but the radius.

### 4. What the corner cannot reproduce

No pairs, so no positronium and no $e^+e^-\to\ldots$: the positron has been integrated out, and a bound state of an electron and a positron is a state of the deleted field, so any process above $2m_e$ is outside.

No running of $\alpha$ above $2m_e$: the corner has a fixed coupling and a matching scale, the logarithm that would be the running is inside $c_F$ and the other coefficients, and a process at $3.2676\times10^{-19}$ is described not here but by the corner that integrates out the $W$.

The proton radius is an input and not an output: the muonic-hydrogen Lamb shift is measured to $202.37\ \mathrm{meV}$ and the theory is limited by the proton charge radius, whose two determinations — from electronic hydrogen and from muonic hydrogen — differ by about $4\%$ in the radius, and that discrepancy is the statement that the radius is a matching coefficient of a lower-energy theory. And the Uehling potential's long tail is a matching, not a derivation: the vacuum-polarisation correction is a loop of the deleted field, appearing in the corner as a contact term plus a series valid only at distances longer than $1/m$, so at distances of order $1/m$ the corner has nothing to say.

### 5. The error bar, and why the corner beats it

| Source | Size | Note |
|---|---|---|
| the non-relativistic expansion | $(Z\alpha)^2=5.3\times10^{-5}$ | the truncation of the $1/m$ series |
| the omitted pair terms | $\exp(-2mr)$ | exponentially small at atomic distances, and this is why the corner works so well |
| the matching coefficients | $\mathcal{O}(\alpha^n)$ | order by order in $\alpha$, known to high $n$ |
| external inputs | the proton radius | the actual limitation |

The reason the corner beats its own expansion parameter is the exponential: the deleted field's effects are suppressed by $e^{-2mr}$, which at the Bohr radius is $e^{-2/\alpha}\approx e^{-274}$ — an astronomically small number — so a corner that deletes a field heavier than the inverse distance of interest pays an exponential rather than a power of the small parameter.

## Five-Sentence Summary

1. Taking $v/c\to0$ while keeping the loop gives NRQED, whose operators carry coefficients fixed by matching rather than new parameters.
2. The antiparticle is integrated out and reappears inside $c_F=1+\alpha/\pi+\cdots$, which is why the Lamb shift survives here and not in the previous corner.
3. Foldy–Wouthuysen, integrating out the antiparticle, and matching all agree on the operator list and on coefficients that are functions of $\alpha$ and $\log(m/\mu)$.
4. The corner reproduces the Lamb shift at $1.4295\times10^{-34}$, the hyperfine splitting at $1.9194\times10^{-34}$, $a_e$ to twelve digits and the $1s$–$2s$ transition to $10^{-15}$.
5. It has no pairs, no running above $2m_e$, and its real limitation is the proton radius, while its expansion parameter $5.3\times10^{-5}$ is beaten by the exponential $e^{-274}$.

## One-Sentence Version

Sending $v/c\to0$ without touching the loop yields NRQED, whose matched coefficients hide the integrated-out positron and whose exponential suppression makes it the most accurate corner of the section.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the boxed display's repetition in the derivation, the fine-structure operator detail, and the cross-references to the classical non-relativistic, Thomas-precession and matching articles.

Kept: the claim with the full NRQED Lagrangian and the definitions of $D_0$ and $\mathbf{D}$; the earlier-corner contrast with $c_F$ and the Lamb shift; the row-by-row reduction; the deleted and surviving sets with the $c_F$ explanation; the field row and the minimal-coupling survival; all three routes with their mechanisms and the $2m$ scale; the no-new-parameters statement; all five reproductions with $1.4295\times10^{-34}$, $1.9194\times10^{-34}$, $1.15965218059(13)\times10^{-3}$, $\alpha/2\pi$ and $10^{-15}$; all four failures with $2m_e$, $3.2676\times10^{-19}$, $202.37\ \mathrm{meV}$ and the $4\%$ radius discrepancy and the $1/m$ distance; and the four-row error table with $e^{-274}$.
