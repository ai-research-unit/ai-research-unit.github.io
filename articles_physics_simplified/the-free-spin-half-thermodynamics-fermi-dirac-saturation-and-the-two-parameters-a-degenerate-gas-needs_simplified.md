# __The Free Spin-Half Thermodynamics: Fermi–Dirac Saturation and the Two Parameters a Degenerate Gas Needs (simplified)__

----> <a href="../articles_physics/the-free-spin-half-thermodynamics-fermi-dirac-saturation-and-the-two-parameters-a-degenerate-gas-needs.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The quantised Dirac field's Fock space has bounded occupations, so $0\le f_F(\omega)\le1$ for every $\omega$ and the gas has a pressure at zero temperature; the finite-temperature closure nonetheless needs two parameters, $n$ (the number density) and $T$ (the temperature), where the scalar and vector bands need fewer, and a third, the polarisation $P$, has no conjugate potential computed anywhere in the block.

**Symbols:** $g$ the degeneracy factor, $n$ the number density, $p$ the pressure, $\varepsilon$ the energy density, $\omega=\sqrt{k^{2}+m^{2}}$ the mode energy with $k$ the wave number and $m$ the mass, $\beta$ the inverse temperature, $\mu$ the chemical potential, $T$ the temperature, $f_F=(e^{\beta(\omega-\mu)}+1)^{-1}$ the Fermi–Dirac occupation, $k_F=(6\pi^{2}n/g)^{1/3}$ the Fermi momentum, $P$ the polarisation, $\tilde\Xi_{\mathrm{sp}}$ the spinor field, $\bar{\tilde\Xi}_{\mathrm{sp}}$ its adjoint.

## The Load-Bearing Ideas

### 1. The bounded occupation and its thermodynamic face

One inequality carries the article: $0\le f_F(\omega)\le1$ for every $\omega$, so the $T=0$ state is a filled sphere and not a vacuum. The bound is on the occupation per mode — a state cannot hold two quanta of the same momentum and spin — and its thermodynamic face is the degeneracy pressure: $p=\frac{g}{30\pi^{2}m}(6\pi^{2}n/g)^{5/3}=\frac{1}{5m}(\frac{6\pi^{2}}{g})^{2/3}n^{5/3}$ non-relativistically, and $p\propto n^{4/3}$ ultrarelativistically. Both powers are exact, and the difference between them is the same statement the trace makes: a relativistic gas has $\varepsilon=3p$ and a non-relativistic one $\varepsilon\propto p$. So the equation of state is a function of the density alone at $T=0$ and of two variables at $T>0$ — the contrast with the scalar and vector bands.

### 2. Two parameters, and the trace

The count of independent data is the article's accounting:

| regime | data | why |
| --- | --- | --- |
| $T=0$ | $n$ | the Fermi momentum fixes everything |
| $T>0$, non-degenerate | $n$, $T$ | the classical limit, $\mu\ll m$ |
| $T>0$, degenerate | $n$, $T$ | the pressure is the Fermi pressure plus a $T^{2}$ correction |
| spin-polarised | $n$, $T$, $P$ | the polarisation is a third variable, and no band of this block computes its potential |

The fourth row is the return of the classical band's gap. The trace is the mass term's and is exact: $\varepsilon-3p=\frac{gm}{(2\pi)^{3}}\int\mathrm d^{3}k\frac{m}{\omega}f_F=\langle m\bar{\tilde\Xi}_{\mathrm{sp}}\tilde\Xi_{\mathrm{sp}}\rangle$, which vanishes for $m=0$ and is positive for every finite mass; it is the fermionic counterpart of the scalar's trace identity, measuring the condensate and not the occupation.

### 3. The three solutions

The vacuum: $\mu=0$, $T=0$, no quanta above the Dirac sea, $p=\varepsilon=0$ — the sea itself is the zero-point sum and the ledger refuses it, exactly as it refuses the bosonic one. A degenerate gas: $T\to0$ at fixed $n$, $p\propto n^{5/3}$ non-relativistically and $n^{4/3}$ relativistically, both exact and both functions of the density alone. A polarised gas: $P\ne0$ at fixed $n$ and $T$, the pressure changes because the Fermi surfaces of the two spin species differ, and the closure cannot say by how much without a spin potential.

### 4. The distributions that give the closure

The closure is complete and constrained at once: complete because the Fock space supplies the distribution, constrained because exclusion bounds it. The occupations and pressure are $n=\frac{g}{(2\pi)^{3}}\int\mathrm d^{3}k\,f_F(\omega-\mu)$ and $p=\frac{g}{3(2\pi)^{3}}\int\mathrm d^{3}k\frac{k^{2}}{\omega}f_F$, with the distribution $f_F=(e^{\beta(\omega-\mu)}+1)^{-1}$; the free field has mass $m$, four components, two spin states, one species, and the thermal state is a Gibbs state on the fermionic Fock space. Checks: the occupation saturates per mode; the two density powers hold at $T=0$; the trace vanishes at $m=0$; $\mu\ll m$ is the non-degenerate limit where $n$ and $T$ suffice; polarisation is a third variable with no conjugate potential; and the Dirac sea is the zero-point sum and is refused.

## Five-Sentence Summary

1. Fermi–Dirac occupation is bounded by one per mode, so the zero-temperature state is a filled sphere and the gas has a degeneracy pressure.
2. That pressure is $\frac{1}{5m}(\frac{6\pi^{2}}{g})^{2/3}n^{5/3}$ non-relativistically and proportional to $n^{4/3}$ ultrarelativistically, both exact.
3. The equation of state needs $n$ alone at $T=0$ and $n$ and $T$ at $T>0$, with polarisation a third variable whose potential the block does not compute.
4. The trace $\varepsilon-3p=\langle m\bar{\tilde\Xi}_{\mathrm{sp}}\tilde\Xi_{\mathrm{sp}}\rangle$ measures the condensate, vanishing at $m=0$.
5. The three solutions are the refused vacuum, the degenerate gas fixed by density, and the polarised gas the closure cannot quantify.

## One-Sentence Version

Because the Dirac field's occupations are bounded by one, the free spin-half gas saturates into a degenerate Fermi sphere with exact $n^{5/3}$ and $n^{4/3}$ pressures, closes with two parameters at finite temperature, and leaves polarisation a third variable without a computed potential.

## What This Simplification Omits

- The article's framing as the second of three free-rung thermal articles, the received-letter note on the spinor symbol, the derivation of the integrated expressions, and the notation table with its further-reading list.

Kept: the claim; the symbol list; the bound and both density powers with the $\varepsilon=3p$ remark; the four-row data table and the trace; the three solutions; and the checks with the refused Dirac sea.
