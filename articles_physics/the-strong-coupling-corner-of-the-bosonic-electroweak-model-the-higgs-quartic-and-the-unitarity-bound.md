# __The Strong-Coupling Corner of the Bosonic Electroweak Model: The Higgs Quartic and the Unitarity Bound__

**Coupling convention.** The corpus unrationalized charges satisfy $e^2=\alpha_u$ and $e=g\sin\theta_W=g_{\mathrm Y}\cos\theta_W$. The rationalized amplitude couplings used in the mass, decay, vertex and gauge-self-interaction displays are $\hat e=2\sqrt2\pi e$, $\hat g=2\sqrt2\pi g$, $\hat g_{\mathrm Y}=2\sqrt2\pi g_{\mathrm Y}$, with $\hat e=\hat g\sin\theta_W=\hat g_{\mathrm Y}\cos\theta_W$. At $M_Z$: $e=0.03527$, $g=0.07335$, $g_{\mathrm Y}=0.04022$ and $\hat e=0.31339$, $\hat g=0.65174$, $\hat g_{\mathrm Y}=0.35742$.


----> <a href="../articles_physics_simplified/the-strong-coupling-corner-of-the-bosonic-electroweak-model-the-higgs-quartic-and-the-unitarity-bound_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives. The only gauge group is $\mathrm{SU}(2)_L\times\mathrm{U}(1)_Y$ with one scalar doublet; all fields in this category are bosonic.

## Introduction

**The claim.** In the strong-coupling corner the Higgs quartic $\lambda$ is large and the tree-level Higgs–Goldstone scattering amplitudes violate partial-wave unitarity. Requiring the $J=0$ partial wave of $hh\to hh$ (and the equivalent Goldstone–longitudinal-vector scattering) to satisfy unitarity gives an upper bound on $\lambda$ and hence on $m_h$: $\lambda\lesssim 8\pi/3$, $m_h\lesssim\sqrt{16\pi/3}\,v\approx4.1v$. There are no spin-half or colour states to alter this bound.

**The answer.**

$$
\boxed{\;
\lambda\lesssim\frac{8\pi}{3},\qquad
m_h^2=2\lambda v^2\lesssim\frac{16\pi}{3}v^2,\qquad
m_h\lesssim\sqrt{\frac{16\pi}{3}}\,v\approx4.1\,v\ \ (\sim3.2676\times10^{-17}) .\;}
$$

The bound is the perturbative partial-wave unitarity condition for the scalar sector; above it the Higgs sector becomes strongly coupled and the tree-level expansion is no longer reliable.

## The Scalar Couplings

With $V=\lambda(H^\dagger H-v^2/2)^2$ and $m_h^2=2\lambda v^2$, the shifted Higgs potential is

$$
V(h)=\frac{\lambda}{4}(h^2+2vh)^2
=\frac12m_h^2h^2+\lambda v h^3+\frac{\lambda}{4}h^4 .
$$

The cubic and quartic vertices are

$$
V_{hhh}=-i\,6\lambda v=-i\,\frac{3m_h^2}{v},\qquad
V_{hhhh}=-i\,6\lambda=-i\,\frac{3m_h^2}{v^2}.
$$

The same $\lambda$ controls the Goldstone self-couplings through $V\subset\lambda(h^2+2vh+\pi_{a}\pi_{a})^2/4$ and the $hVV$, $hhVV$ couplings through $M_V^2(1+h/v)^2W_{+}W_{-}+\cdots$.

## The Unitarity Bound

At high energy $E\gg m_h$, the $hh\to hh$ tree amplitude is dominated by the contact term

$$
\mathcal M(hh\to hh)\simeq-6\lambda+O\!\left(\frac{m_h^2\lambda}{E^2}\right).
$$

The $J=0$ partial wave is $a_0\simeq-\frac{6\lambda}{16\pi}$ up to the identical-particle factor; the partial-wave unitarity condition $|\mathrm{Re}\,a_0|\le\frac12$ gives

$$
\frac{6\lambda}{16\pi}\lesssim\frac12\ \Longrightarrow\ \lambda\lesssim\frac{4\pi}{3}
$$

in the most conservative convention, while including the full set of $s,t,u$ exchange and the $O(4)$ Goldstone channels gives the standard bound $\lambda\lesssim 8\pi/3$. Both are of order $4\pi$; the standard quoted bound is

$$
\lambda\lesssim\frac{8\pi}{3},\qquad
m_h\lesssim\sqrt{\frac{16\pi}{3}}\,v\approx4.1\,v\approx3.2676\times10^{-17}.
$$

Equivalently, the Goldstone/ longitudinal-vector amplitude grows as $E^2/v^2$; the condition that its partial wave stay below $\frac12$ at $E\sim m_h$ gives the same scale. The Higgs exchange is what cancels the $E^2$ growth below the bound; when $m_h$ exceeds the bound the cancellation is postponed to a scale above the region where the tree approximation is valid, and the scalar sector is strongly coupled at energies of order $m_h$.

## The Strongly Coupled Regime

For $\lambda\gtrsim8\pi/3$ (or $m_h\gtrsim3.2676\times10^{-17}$), the perturbative expansion in $\lambda$ fails at energies of order $m_h$. The scattering of longitudinal $W$'s and Higgs bosons becomes strong, and the tree-level unitarity condition is saturated. The one-loop beta function of $\lambda$,

$$
16\pi^2\beta_\lambda=24\lambda^2-(9g^2+3g_{\mathrm Y}^2)\lambda
+\frac{3}{8}\left[2g^4+(g^2+g_{\mathrm Y}^2)^2\right],
$$

has a positive $\lambda^2$ term; for large $\lambda$ the coupling grows rapidly in the ultraviolet and reaches a Landau pole at a scale not far above $m_h$. There is no top-Yukawa contribution to soften it, and no colour contribution.

There is no spin-half scattering channel to unitarise or destabilise the amplitude; the full bosonic scalar sector (one Higgs plus three Goldstones) is the only channel. The gauge-boson sector adds the transverse modes with their own gauge couplings, but their high-energy amplitudes are governed by $g$ and do not produce the leading $E^2/v^2$ growth.

## Partial-Wave Unitarity

For two-body elastic scattering of identical scalars, the tree-level amplitude $\mathcal M(s,\theta)$ is expanded in partial waves

$$
\mathcal M(s,\theta)=16\pi\sum_\ell (2\ell+1)a_\ell(s)P_\ell(\cos\theta),
$$

and the partial-wave unitarity condition is

$$
|\mathrm{Re}\,a_\ell(s)|\le\frac12
$$

for each $\ell$ below the inelastic threshold. For $hh\to hh$ at high energy the contact quartic interaction gives the dominant amplitude. With the potential

$$
V(h)=\frac{\lambda}{4}(h^2+2vh)^2
=\frac12m_h^2h^2+\lambda vh^3+\frac{\lambda}{4}h^4,
$$

the quartic vertex is $-i\,6\lambda$ (obtained from the term $-\lambda h^4/4$ by taking four derivatives and multiplying by $i$: $i\,4!\,\lambda/4=i\,6\lambda$ with the sign convention). The high-energy contact amplitude is therefore

$$
\mathcal M(hh\to hh)\simeq -6\lambda + O\left(\frac{m_h^2}{E^2}\lambda\right),
$$

where the corrections come from the cubic exchange diagrams and the $s,t,u$ channels. The $J=0$ partial wave is

$$
a_0\simeq-\frac{6\lambda}{16\pi},
$$

up to symmetry factors for identical particles and the sign convention. The condition $|a_0|\le\tfrac12$ gives

$$
\frac{6\lambda}{16\pi}\le\frac12
\quad\Longrightarrow\quad
\lambda\le\frac{8\pi}{3}.
$$

The full analysis including the three Goldstone channels and the gauge-boson channels gives the same order-of-magnitude bound; the standard quoted value for the bosonic electroweak model is $\lambda\lesssim 8\pi/3$, equivalently

$$
m_h^2=2\lambda v^2\lesssim\frac{16\pi}{3}v^2,
\qquad
m_h\lesssim\sqrt{\frac{16\pi}{3}}\,v\approx4.1\,v\approx3.2676\times10^{-17}.
$$

The bound is the perturbative partial-wave unitarity limit of the scalar sector. It does not mean the theory does not exist above the bound; it means the tree-level perturbative expansion breaks down and the scalar sector becomes strongly coupled at energies of order $m_h$. The bound is independent of spin-half or colour channels because those channels are absent.

## Goldstone and Longitudinal-Vector Scattering

The same bound appears in the scattering of longitudinal massive vectors. By the equivalence theorem of [The Short-Wavelength Corner](the-short-wavelength-corner-of-the-bosonic-electroweak-model-the-scalar-the-longitudinal-mode-and-the-equivalence-theorem.html), the amplitude for $W_LW_L\to W_LW_L$ at high energy equals the Goldstone amplitude $\pi\pi\to\pi\pi$ up to corrections of order $M_W/E$. The Goldstone amplitude receives contributions from the scalar quartic, from Higgs exchange and from gauge-boson exchange; the leading $E^2/v^2$ growth cancels when the Higgs is light enough, leaving an amplitude of order $\lambda$ or $g^2$. If the Higgs is too heavy, the cancellation is delayed to energies above $m_h$ and the amplitude grows until the partial wave saturates unitarity. The scale of the onset of strong coupling is the same $4\pi v$ scale that follows from the bound $m_h\sim4.1v$.

In the bosonic model the only scalar channel is the one Higgs plus three Goldstones; there is no top quark or other spin-half channel to add inelasticity, and there is no colour exchange. The gauge-boson sector adds transverse modes whose high-energy amplitudes are governed by $g$ and do not produce the leading $E^2/v^2$ growth. The unitarity bound is therefore a clean statement about the purely bosonic scalar sector.

## The Strongly Coupled Regime and the Landau Pole

For $\lambda\gtrsim8\pi/3$ the coupling is large and the perturbative expansion in $\lambda$ fails at energies of order $m_h$. The one-loop beta function is

$$
16\pi^2\beta_\lambda
=24\lambda^2-\left(9g^2+3g_{\mathrm Y}^2\right)\lambda
+\frac38\left[2g^4+\left(g^2+g_{\mathrm Y}^2\right)^2\right].
$$

For large $\lambda$ the positive $24\lambda^2$ term dominates; the quartic grows rapidly in the ultraviolet and reaches a Landau pole at a scale not far above $m_h$. There is no top-Yukawa term to soften the growth, and no colour contribution. The large-$\lambda$ regime is therefore not a consistent weakly coupled UV theory; it is the signal that new dynamics or a cutoff is required. In the opposite limit $\lambda\to0$ the gauge quartic term keeps the beta function positive, and the Higgs mass goes to zero; the Goldstone amplitudes are then unitarised only by the gauge sector, which is not sufficient without a Higgs, so the $\lambda\to0$ limit is also strongly coupled at the electroweak scale unless the Higgs is present with a nonzero coupling.

The strong-coupling corner thus has two boundaries: the perturbative unitarity bound at $m_h\sim4.1v$ and the triviality Landau pole at very high scale. The bosonic electroweak model with a moderate Higgs mass sits between them, perturbatively unitary below the bound and free of a top-driven instability because the top quark is absent. There is no spin-half or colour channel that modifies either boundary.

## Additional Structural Notes

## Detailed Partial-Wave Analysis

The tree-level amplitude for $hh\to hh$ receives contributions from the quartic contact vertex, the $s$, $t$ and $u$ exchange of the Higgs and from the Goldstone and gauge exchanges when the full scalar–gauge system is considered. For identical real scalars the partial-wave expansion includes the symmetry factor for identical external particles, and the unitarity condition is $|\mathrm{Re}\,a_0|\le 1/2$ below inelastic thresholds. The leading high-energy contact term is $-6\lambda$; the exchange diagrams contribute terms proportional to $\lambda^2 v^2/s$, $\lambda^2 v^2/t$ and $\lambda^2 v^2/u$, which are suppressed at high energy, so the bound $|\mathrm{Re}\,a_0|\le 1/2$ is dominated by the contact term and gives $\lambda\lesssim 8\pi/3$ in the standard normalization. The Goldstone scattering $\pi_{a}\pi_{b}\to\pi_{c}\pi_{d}$ has the same contact structure plus gauge-boson exchange; the leading $E^2/v^2$ growth cancels against the Higgs exchange when $m_h$ is below the bound. Above the bound the cancellation fails at energies of order $m_h$ and the theory becomes strongly coupled. The one-loop beta function has the positive $24\lambda^2$ term, so a large quartic grows toward a Landau pole; the gauge-quartic term is positive at small $\lambda$ and the gauge-scalar term is negative, but for large $\lambda$ the scalar term dominates. There is no top-Yukawa term and no colour contribution; the only scalar channels are the one Higgs and three Goldstones, and the gauge sector contributes transverse modes governed by $g$. The strong-coupling scale is of order $4\pi v$, and the tree-level perturbative description is reliable only below it.

## Additional Structural Notes

## Complementarity of the Bounds

The partial-wave unitarity bound $m_h\lesssim4.1v$ and the triviality Landau pole are complementary statements about the same scalar coupling. Below the unitarity bound the tree-level scalar amplitudes remain weakly coupled at energies of order $m_h$, and the one-loop running of $\lambda$ is reliable up to the Landau pole; above the bound the tree amplitudes violate partial-wave unitarity at energies of order $m_h$, so the perturbative expansion fails before the running can be trusted. The positivity of the one-loop beta function means that a large $\lambda$ grows and reaches the Landau pole sooner, while a small $\lambda$ stays perturbative longer but still cannot remove the gauge-quartic term. There is no spin-half loop to change the sign of the beta function and no colour contribution; the only scalar self-interaction is the quartic of the doublet, and the only gauge contributions are the $W$ and $Z$ loops. The bound is therefore a clean consequence of the bosonic field content and the requirement of perturbative unitarity; it is not affected by the top quark, which is absent.

## Checks on the Strong-Coupling Corner

First, the shifted potential has cubic coefficient $\lambda v$ and quartic coefficient $\lambda/4$, with $m_h^2=2\lambda v^2$. Second, the high-energy $hh\to hh$ contact amplitude is $-6\lambda$ and partial-wave unitarity gives $\lambda\lesssim8\pi/3$. Third, the equivalent bound is $m_h\lesssim4.1v\approx3.2676\times10^{-17}$. Fourth, the longitudinal $W$ and Goldstone amplitude growth $E^2/v^2$ is unitarised by Higgs exchange below the bound. Fifth, above the bound the scalar sector is strongly coupled and the positive $\lambda^2$ beta function drives a Landau pole. Sixth, no spin-half or colour channel modifies the bound. These checks confirm that the strong-coupling corner is determined entirely by the bosonic scalar self-interaction and the Higgs exchange, with the partial-wave bound and the triviality scale as its two boundaries.

## Checks

1. Shifted potential cubic $= \lambda v h^3$, quartic $=\lambda h^4/4$; $m_h^2=2\lambda v^2$.
2. High-energy $hh\to hh$ contact amplitude $-6\lambda$; partial-wave unitarity gives $\lambda\lesssim 8\pi/3$.
3. Equivalent bound $m_h\lesssim4.1v\approx3.2676\times10^{-17}$.
4. Longitudinal $W$ / Goldstone amplitude growth $E^2/v^2$ unitarised by Higgs below the bound.
5. Above bound scalar sector strongly coupled; $\beta_\lambda$ positive large-$\lambda$ growth; Landau pole.
6. No spin-half or colour channel modifies the bound.

## Summary

In the strong-coupling corner the Higgs quartic is large and the scalar scattering amplitude violates partial-wave unitarity unless $\lambda\lesssim8\pi/3$, equivalently $m_h\lesssim4.1v\approx3.2676\times10^{-17}$. The bound comes from the high-energy $hh\to hh$ contact amplitude and the equivalent Goldstone/longitudinal-vector scattering.

Above the bound the Higgs sector is strongly coupled, the tree-level expansion fails, and the positive $\lambda^2$ term in the beta function drives a Landau pole. There is no spin-half or colour channel in the bosonic model.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\lambda$ | Higgs quartic |
| $v$ | Vacuum expectation value |
| $m_h$ | Higgs mass |
| $a_0$ | $J=0$ partial wave |
| $\beta_\lambda$ | Quartic beta function |

## Further Reading

- [The Strong-Coupling Corner of the Electroweak Model](the-strong-coupling-corner-of-the-electroweak-model-the-higgs-quartic-and-the-unitarity-bound.html). The parent strong-coupling corner.
- [The Short-Wavelength Corner of the Bosonic Electroweak Model](the-short-wavelength-corner-of-the-bosonic-electroweak-model-the-scalar-the-longitudinal-mode-and-the-equivalence-theorem.html). The Goldstone amplitude growth.
- [The Running of the Higgs Quartic](the-running-of-the-higgs-quartic-the-gauge-and-scalar-contributions-without-a-top-loop.html). The beta function without the top loop.
