# __The Free Spin-Half Thermodynamics: Fermi–Dirac Saturation and the Two Parameters a Degenerate Gas Needs__

----> <a href="../articles_physics_simplified/the-free-spin-half-thermodynamics-fermi-dirac-saturation-and-the-two-parameters-a-degenerate-gas-needs_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The question.** [The quantised Dirac field](the-quantized-dirac-field-in-biquaternionic-form.html) has a Fock space of bounded occupations. **What does the bound do to the closure, why does a degenerate gas need two parameters where a classical one needs one, and what happens to the spin potential here?**

**The answer.**

$$
\boxed{\;n=\frac{g}{(2\pi)^{3}}\int\!\mathrm{d}^{3}k\,f_{F}(\omega-\mu),\quad f_{F}=\bigl(e^{\beta(\omega-\mu)}+1\bigr)^{-1},\quad p=\frac{g}{3(2\pi)^{3}}\int\!\mathrm{d}^{3}k\,\frac{k^{2}}{\omega}f_{F}.\;}
$$

**Two statements and a return.** **The occupation is bounded**, so the gas has a pressure at zero temperature — a degeneracy pressure no classical fluid and no Bose gas has. **The finite-temperature closure needs two parameters**, $n$ and $T$, and the equation of state is a surface rather than a curve.

**The article's thesis.** This is the band where the closure is **complete and constrained at once**: complete because the Fock space supplies the distribution, constrained because exclusion makes the zero-temperature state a filled Fermi sphere rather than a vacuum. **And the spin potential is still missing**, now with a sharper face: the Fock space knows the spin, and the closure still has no variable for its polarisation.

**The scope.** The free Dirac field, mass $m$, four components, two spin states, one species; the thermal state is a Gibbs state on the fermionic Fock space.

**Position.** Second of the three free-rung thermal articles. [The Fock space](the-fermionic-fock-space-in-biquaternionic-form.html) supplies the occupations, [the spin-half fluid](the-spin-half-energy-momentum-tensor.html) supplies the stress, and this one supplies the state.

**The received letters, recorded once.** The literature writes the Dirac spinor ψ; this article writes $\tilde\Xi_{\mathrm{sp}}$.

## The Bounded Occupation

**One inequality, and everything follows from it.**

$$
0\le f_{F}(\omega)\le1\ \text{for every }\omega,\qquad \text{so the }T=0\text{ state is a filled sphere and not a vacuum}.
$$

**The bound is on the occupation per mode**, which is the statement that a state cannot hold two quanta of the same momentum and spin. **Its thermodynamic face is the degeneracy pressure**: at $T=0$ the gas fills the Fermi sphere to $k_{F}=(6\pi^{2}n/g)^{1/3}$ and

$$
p=\frac{g}{30\pi^{2}m}\bigl(6\pi^{2}n/g\bigr)^{5/3}=\frac{1}{5m}\Bigl(\frac{6\pi^{2}}{g}\Bigr)^{2/3}n^{5/3}\ \text{(non-relativistic)},\qquad p\propto n^{4/3}\ \text{(ultrarelativistic)} .
$$

**Two powers and they are exact**, and the difference between them is the same statement the trace makes: a relativistic gas has $\varepsilon=3p$ and a non-relativistic one $\varepsilon\propto n^{5/3}$.

**So the equation of state is a function of the density at $T=0$ and of two variables at $T>0$**, which is the contrast with the scalar and the vector bands.

## Two Parameters, and the Trace

**The count of independent data is the article's accounting.**

| regime | data | why |
|---|---|---|
| $T=0$ | $n$ | the Fermi momentum fixes everything |
| $T>0$, non-degenerate | $n$, $T$ | the classical limit, $\mu\ll m$ |
| $T>0$, degenerate | $n$, $T$ | the pressure is the Fermi pressure plus a $T^{2}$ correction |
| spin-polarised | $n$, $T$, $P$ | the polarisation is a third variable, and no band of this block computes its potential |

**The fourth row is the return of [the classical band's gap](the-spin-half-fluid-thermodynamics-a-spin-potential-named-and-an-antisymmetric-stress-that-carries-no-charge.html)**, and here it is not a formality: the Fock space has a spin label, so a polarised state is a distinct state of the same field, **and the closure has no $\mu_{\mathrm{spn}}$ to price it.**

**The trace is the mass term's and is exact.**

$$
\varepsilon-3p=\frac{g\,m}{(2\pi)^{3}}\int\!\mathrm{d}^{3}k\,\frac{m}{\omega}f_{F}=\bigl\langle m\bar{\tilde\Xi}_{\mathrm{sp}}\tilde\Xi_{\mathrm{sp}}\bigr\rangle ,
$$

**which vanishes for $m=0$ and is positive for every finite mass.** **That is the fermionic counterpart of the scalar's trace identity**: the trace measures the condensate and not the occupation.

## Their Solutions

**Three, and the second is where the two parameters earn their place.**

**The vacuum.** $\mu=0$, $T=0$: no quanta above the Dirac sea, $p=\varepsilon=0$. **The sea itself is the zero-point sum and the ledger refuses it**, exactly as it refuses the bosonic one.

**A degenerate gas.** $T\to0$, $n$ fixed: $p\propto n^{5/3}$ non-relativistically and $n^{4/3}$ relativistically, **both exact and both functions of the density alone.**

**A polarised gas.** $P\neq0$ at fixed $n$ and $T$: the pressure changes because the Fermi surfaces of the two spin species differ, **and the closure cannot say by how much without a spin potential.** That is the band's one open thermodynamic variable, and it is open for the same reason one rung up.

## Checks

1. $0\le f_{F}\le1$ per mode, so the occupation saturates.
2. $p\propto n^{5/3}$ non-relativistically and $n^{4/3}$ relativistically at $T=0$.
3. $\varepsilon-3p=\langle m\bar{\tilde\Xi}_{\mathrm{sp}}\tilde\Xi_{\mathrm{sp}}\rangle$, zero at $m=0$.
4. $\mu\ll m$ is the non-degenerate limit, where $n$ and $T$ suffice.
5. Polarisation is a third variable with no conjugate potential.
6. The Dirac sea is the zero-point sum and is refused.

## Summary

**The fermionic band closes and is constrained**: Fermi–Dirac supplies the distribution, exclusion gives a pressure at zero temperature, and the trace is the condensate's.

**Two parameters at finite temperature, one at zero, and a third — the polarisation — for which no band of this block computes a potential.**

## Summary of Notation

| symbol | meaning |
|---|---|
| $f_{F}$ | the Fermi–Dirac occupation, bounded by one |
| $k_{F}=(6\pi^{2}n/g)^{1/3}$ | the Fermi momentum at $T=0$ |
| $\langle m\bar{\tilde\Xi}_{\mathrm{sp}}\tilde\Xi_{\mathrm{sp}}\rangle$ | the trace, the condensate's contribution |
| $P$ | the polarisation, a variable whose potential the corpus defines and no band here computes |

## Further Reading

- [The Quantized Dirac Field in Biquaternionic Form](the-quantized-dirac-field-in-biquaternionic-form.html). The expansion whose occupations these are.
- [The Fermionic Fock Space in Biquaternionic Form](the-fermionic-fock-space-in-biquaternionic-form.html). The space the Gibbs state lives on.
- [The Spin-Half Fluid's Thermodynamics](the-spin-half-fluid-thermodynamics-a-spin-potential-named-and-an-antisymmetric-stress-that-carries-no-charge.html). The classical band, where the same potential is missing.
