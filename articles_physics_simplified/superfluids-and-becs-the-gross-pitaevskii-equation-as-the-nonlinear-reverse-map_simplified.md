# __Superfluids and BECs: The Gross–Pitaevskii Equation as the Nonlinear Reverse Map (simplified)__

----> <a href="../articles_physics/superfluids-and-becs-the-gross-pitaevskii-equation-as-the-nonlinear-reverse-map.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** A dilute Bose gas at zero temperature has an order parameter $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}e^{2\pi iS}$ as its fundamental object, and its Madelung pair — continuity plus Hamilton–Jacobi with the quantum potential — is exactly the reverse map's pair with the quadratic pressure $p_{\mathrm{th}}=\frac12g\rho_{\mathrm{num}}^{2}$, so the linear Schrödinger equation is the $g=0$ idealisation and not the law.

**Symbols:** $Ξ_{\mathrm{wfn}}$ the order parameter (complex amplitude), $n_{\mathrm{num}}$ its modulus with $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$ (number density), $n_0,\rho_0$ reference values, $S$ the action; $m$ the particle mass, $\vec v$ the condensate velocity, $\vec\nabla_\Phi$ the material gradient, $\Delta_\Phi$ the Laplacian, $t'$ time, $\nu_m$ a mass parameter; $g$ the contact coupling, $p_{\mathrm{th}}$ pressure, $\rho_{\mathrm{mass}}$ mass density, $a_{\mathrm{sc}}$ the s-wave scattering length; $\mu_{\mathrm{chm}}$ the chemical potential, $c_{\mathrm{s}}$ sound speed, $\xi$ the healing length; $V_{\mathrm{tr}}=\frac12m\omega_{\mathrm{tr}}^{2}r^{2}$ the harmonic trap with frequency $\omega_{\mathrm{tr}}$, $R_{\mathrm{TF}}$ the Thomas–Fermi radius; $g_{\mathrm{att}}$ the attractive coupling magnitude, $n_{\mathrm{sol}}$ the soliton amplitude, $\digamma_{\mathrm{qnt}}$ the quantum potential.

## The Load-Bearing Ideas

### 1. The order parameter and its Madelung pair

The condensate is one complex function, $Ξ_{\mathrm{wfn}}=n_{\mathrm{num}}e^{2\pi iS}$ with $n_{\mathrm{num}}^{2}=\rho_{\mathrm{num}}$ and $\vec v=\frac1m\vec\nabla_\Phi S$, obeying the Gross–Pitaevskii equation $i\frac{1}{2\pi}\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{c}{8\pi^{2}\nu_m}\Delta_\PhiΞ_{\mathrm{wfn}}+g\lvertΞ_{\mathrm{wfn}}\rvert^{2}Ξ_{\mathrm{wfn}}$, with $g$ the contact coupling, positive for repulsion and negative for attraction. Its Madelung pair is the reverse map's pair with a quadratic pressure: the imaginary part is continuity, the real part the Hamilton–Jacobi equation with the quantum potential and $V=g\rho_{\mathrm{num}}$, and the pressure is $p_{\mathrm{th}}=\frac g2\rho_{\mathrm{num}}^{2}$ — the polytrope of exponent $2$. So the contact interaction and the quadratic pressure are one datum. For a dilute gas of hard spheres $g=4\pi\frac{1}{4\pi^{2}}a_{\mathrm{sc}}/m$ with $a_{\mathrm{sc}}$ the s-wave scattering length, so the nonlinear term is fixed by a two-body scattering measurement.

### 2. Two exact solutions: uniform condensate and bright soliton

The uniform condensate fixes the chemical potential and the healing length: with $Ξ_{\mathrm{wfn}}=n_0\exp(-i\mu_{\mathrm{chm}}2\pi t')$ and $\mu_{\mathrm{chm}}=g\rho_0$ the equation holds identically; a long-wavelength disturbance propagates at $c_{\mathrm{s}}^{2}=\frac{\mathrm{d}p_{\mathrm{th}}}{\mathrm{d}\rho_{\mathrm{mass}}}=\frac{g\rho_0}{m}$, and a short-wavelength one is cut off at the healing length $\xi=\frac{1}{2\pi\sqrt{2mg\rho_0}}=\frac{1}{2\pi\sqrt{2}\,m\,c_{\mathrm{s}}}$ — the distance over which the density recovers from a boundary value, the two scales differing by the only dimensionless combination the uniform state has. In a harmonic trap $V_{\mathrm{tr}}=\frac12m\omega_{\mathrm{tr}}^{2}r^{2}$ the quantum potential is negligible where the density is large, and the balance of trap against interaction gives $g\rho_{\mathrm{num}}(r)=\mu_{\mathrm{chm}}-\frac12m\omega_{\mathrm{tr}}^{2}r^{2}$ with $R_{\mathrm{TF}}=\sqrt{\frac{2\mu_{\mathrm{chm}}}{m\omega_{\mathrm{tr}}^{2}}}$ — an inverted parabola vanishing at the radius, legitimate when $R_{\mathrm{TF}}\gg\xi$ and failing at the edge. With $g=-g_{\mathrm{att}}<0$ the equation admits $n_{\mathrm{sol}}\,\mathrm{sech}(2\pi\sqrt{2m\mu_{\mathrm{chm}}}x)e^{i\mu_{\mathrm{chm}}2\pi t'}$ with $n_{\mathrm{sol}}^{2}=2\mu_{\mathrm{chm}}/g_{\mathrm{att}}$, checked by substitution: its density is sech squared, its velocity zero, and the shape is preserved because the kinetic dispersion and the interaction's steepening cancel exactly.

### 3. The linear limit is the non-interacting idealisation

With $g=0$ the equation is the free equation of the trilogy, $i\frac{1}{2\pi}\partial_{t'}Ξ_{\mathrm{wfn}}=-\frac{c}{8\pi^{2}\nu_m}\Delta_\PhiΞ_{\mathrm{wfn}}$; in the fluid's variables the pressure vanishes, so the limit is the pressureless, second-gradient fluid. So the linear equation is the non-interacting limit and not the fundamental law: the order parameter is the same object in both cases, and what changes is whether the interaction is present. In the one condensed-matter system where a Schrödinger-like equation is fundamental, the fundamental equation is the nonlinear one, the linear one being the idealisation obtained by turning the interaction off.

### 4. The direction: order parameter first, fluid read from it

The theory's variable is $Ξ_{\mathrm{wfn}}$; density and velocity are defined from it by the polar decomposition; the pressure is not an independent datum but a function of the density, and the constant $\frac{1}{2\pi}$ here is the map's $\sigma_{\mathrm{dsp}}$ at the condensate's value — a length squared over a time, fixed by the medium. The condensate fraction, the healing length around a defect, the Thomas–Fermi radius and the soliton's width are all measured, and each measures the order parameter's parameters, none a pressure in a fluid. Superfluid helium's normal and superfluid components, with the superfluid flow irrotational and its circulation quantised in units of $c/\nu_m$, are derived from the condensate's order parameter.

### 5. The caveat: formulas agree, objects do not

The reading denies it is a superfluid, and the denial is about the object, not the formulas: both write a complex function as modulus times phase, both read the phase's gradient as a velocity, and both find the circulation quantised when the phase winds — and that sharing is why the vocabulary transfers, not evidence that the objects coincide. A condensate's healing length is a physical length set by $g$ and $\rho_0$; the reading's field has no healing length, because it has no interaction and no density to heal to — so the two agree in formulas using only $\frac{1}{2\pi}$ and disagree on the object that fixes it, which is the sharpest test of the difference.

## What the Article Does Not Claim

It does not claim every superfluid is a dilute Bose gas: helium is strongly interacting and its two-fluid model is not the Gross–Pitaevskii equation. It does not claim the reading's field is a condensate in any limit: it is not, and the thesis does not need it to be. It does not claim the bright soliton is stable in three dimensions without a trap: in three dimensions an attractive condensate collapses, and the soliton is a one-dimensional object. It does not claim the agreement of the circulation quantum with the field's is an agreement of objects: it is an agreement of formulas. It does not claim the Thomas–Fermi profile holds at the edge: the approximation neglects the quantum potential and fails there. It does not claim the linear equation is the fundamental one.

## Five-Sentence Summary

1. A dilute Bose gas's order parameter obeys Gross–Pitaevskii, whose Madelung pair is the reverse map's pair with the quadratic contact pressure.
2. The uniform condensate gives $\mu_{\mathrm{chm}}=g\rho_0$, the sound speed $c_{\mathrm{s}}^{2}=g\rho_0/m$ and the healing length $\xi$.
3. The trapped condensate gives the Thomas–Fermi parabola and radius, and the attractive one a bright sech-squared soliton.
4. Setting $g=0$ gives the free linear equation, so the linear Schrödinger equation is the non-interacting idealisation, not the law.
5. The order parameter is written first and the fluid read from it, with the formulas shared by superfluidity but the objects different.

## One-Sentence Version

The Gross–Pitaevskii order parameter's Madelung pair is the reverse map with a quadratic pressure, so the linear Schrödinger equation is only its non-interacting limit and the fluid is the reading of an object that is not itself a superfluid.

## What This Simplification Omits

- The substitution checks for the uniform state and soliton; the full Thomas–Fermi derivation; the superfluid-helium exposition; the notation table and further reading.

Kept: the claim; the symbol list; the order parameter and both maps; the uniform state, sound speed and healing length; the Thomas–Fermi profile and radius; the bright soliton; the $g=0$ limit; the direction and the caveat; every non-claim.
