# __Mean Field: The Large-$N$ Corner and the Fluid That Comes Out (simplified)__

----> <a href="../articles_physics/mean-field-the-large-n-corner-and-the-fluid-that-comes-out.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Move two coordinates together — $1/N\to0$ ($N$ the number of constituents or colours) and the gradient, meaning the density varies slowly compared with the inter-particle or coherence scale — and the quantum field becomes a fluid: the variables are a density, a velocity and a spin, the equations are continuity, Euler and spin transport, and the quantum potential, the term that produces interference, is discarded by construction.

$$
\sum_\mu\varepsilon_\mu\partial_\mu(\rho u_\mu)=0,\qquad \rho\sum_\nu\varepsilon_\nu u_\nu\partial_\nu u_\mu=\partial_\mu p,\qquad \sum_\nu\varepsilon_\nu u_\nu\partial_\nu s_\mu=\text{BMT},\qquad \text{with } s\cdot u=0,
$$

with $\rho$ the density, $u_\mu$ the four-velocity, $p$ the pressure and $s_\mu$ the spin. Why it is not the classical corner: there the loop is removed and every degree of freedom kept, so the scalar sector is a field equation; here the loop is not the coordinate moved — $1/N$ is, with the gradient — and the result is a closed system for a finite number of hydrodynamic variables.

## The Load-Bearing Ideas

### 1. One deletion and one addition

The amplitude–phase split is exact and the corner's one deletion is the quantum potential: substituting $\Xi=\sqrt\rho\,e^{iS\frac{2\pi}{h}}$ into the general Schrödinger-type row gives, identically and with no approximation,

$$
\mathcal{L}=-\rho\Bigl(\dot S+\frac{(\nabla S)^2}{2m}+V\Bigr)-\frac{h^2}{32\pi^2m}\frac{(\nabla\rho)^2}{\rho},
$$

with $S$ the phase and $V$ the potential — and the corner deletes the second term, which is the quantum potential in its density form, $-\frac{h^2}{8\pi^2m}\frac{\nabla^2\sqrt\rho}{\sqrt\rho}$ up to a total derivative:

$$
\mathcal{L}_{\mathrm{fluid}}=-\rho\Bigl(\dot S+\frac{(\nabla S)^2}{2m}+V\Bigr)-\varepsilon(\rho).
$$

The pressure is the one thing the corner must add rather than delete: $\varepsilon(\rho)$ is the fluid's own equation of state and is in no row of the general display, summarising the interactions of the $N$ constituents whose mean field this is — so this is the only corner of the eight that both deletes a term and has to supply one, and that is why its content is a fluid and not a Lagrangian.

The two equations it gives are the two it is named for:

$$
\dot\rho+\nabla\cdot(\rho\mathbf{u})=0,\qquad \dot{\mathbf{u}}+(\mathbf{u}\cdot\nabla)\mathbf{u}=-\frac{\nabla p}{\rho}-\frac{\nabla V}{m},\qquad \mathbf{u}=\frac{\nabla S}{m},
$$

with the quantised circulation $\oint\mathbf{u}\cdot d\mathbf{l}=hn/m$ the residue of the one thing deleted, kept as a boundary condition on the flow.

### 2. The arrow: three steps, the third being the truncation

Step one, the amplitude–phase split: write the field as $\Xi=\sqrt\rho\,e^{iS\frac{2\pi}{h}}$, so that $\rho$ is a density and $u_\mu=\partial_\mu S/m$ is a velocity — the substitution is exact, nothing discarded yet.

Step two, the quantum potential: the real part of the equation produces $u_\nu\partial_\nu u_\mu=\partial_\mu\bigl(-\frac{h^2}{8\pi^2m^2}\frac{\Box\sqrt\rho}{\sqrt\rho}\bigr)$, which is Euler's equation with an extra pressure-like term — the only term not a function of $\rho$ and $u$ alone through a local equation of state, and what makes the system quantum.

Step three, the gradient expansion: the quantum potential is $\mathcal{O}(\ell^2/L^2)$, where $\ell$ is the scale over which $\rho$ varies at the level of a wavelength and $L$ the scale over which it varies macroscopically; dropping it leaves Euler's equation for a perfect fluid with the pressure supplied by the equation of state, and that drop is the corner.

Where $1/N$ enters: for a many-body system the same expansion organises as $1/N$ — the leading term is the mean field, the next is the fluctuation, and the fluctuation is what the corner discards — so the two coordinates are the same statement written twice, small gradients and large $N$ both saying that the collective variables are slow compared with the microscopic ones.

### 3. What the corner reproduces

The continuity equation, exactly: it follows from the imaginary part of the wave equation with nothing discarded, so the corner's first equation is exact in both coordinates.

Euler's equation with the correct equation of state: for a relativistic gas $p=\varepsilon/3$ and the sound speed is $c_s^2=1/3$, and the corner reproduces the relativistic Euler equation with the enthalpy in place of the mass density — the statement that the inertia of a relativistic fluid is its enthalpy and not its mass.

Quantised circulation: the velocity is a gradient, so $\oint u\cdot d\ell=(h/m)\times$ an integer about a nodal line, and the quantum of circulation survives because it is a topological statement about the phase, and the phase is retained — a quantum number emerging from a classical-looking system.

The spin transport equation: for a spin-½ system the fluid carries a spin density transported by the BMT equation with the Thomas term, and Takabayasi's four equations are exactly continuity, Euler, the spin transport and the equation-of-state closure — so the corner contains the adiabatic corner's spin precession, derived from a different starting point.

### 4. What the corner cannot reproduce

No interference: the double slit requires two packets with a definite phase relation, and the corner has a single-valued velocity field with no room for two branches — the dropped quantum potential is precisely the term that would produce the fringes, and keeping it would make the system quantum again and remove the closure.

No discrete spectrum: a fluid has a continuous set of states and no eigenvalues, so every quantised level — the hydrogen spectrum, the oscillator, the hadron masses — is outside, the corner's own quantised circulation being the exception that proves the rule, since it is topological and not spectral.

No tunnelling: a fluid cannot cross a barrier it lacks the energy for, because the velocity field is real, and the exponentially small amplitude has no fluid counterpart. And no fluctuations: the $1/N$ correction is the fluctuation, and the corner is the leading term of the $1/N$ expansion, so correlations, variance and every stochastic effect sit in the next order, which is a different corner.

### 5. The error bar: two coordinates, one of them not small

| Source | Size | Note |
|---|---|---|
| the gradient expansion | $(\ell/L)^2$ | small for a slowly varying density, and controllable |
| the $1/N$ expansion | $1/N=1/3$ for colour | not small, and not improvable by experiment |
| the neglected quantum potential | $\frac{h^2}{4\pi^2}\Box\sqrt\rho/(2m^2\sqrt\rho)$ | zero by construction in the corner |

The honest statement is that $1/N=1/3$ is not a small parameter: for QED with one species the expansion is in $1$ and there is no $N$, while for QCD with three colours it is in $1/3$ and a $30\%$ error is not an error bar but a warning — which is why the large-$N$ corner is used for *structure* (which operators are leading, which suppressed, why the meson spectrum is narrow) rather than for numbers.

The corner is exact where the gradient term vanishes: for a uniform density the quantum potential is zero identically, so the corner is exact for homogeneous systems at any $N$ — its radius is the scale over which the density varies, and its accuracy there is the gradient expansion and nothing else.

## Five-Sentence Summary

1. Moving $1/N$ and the gradient turns the field into a fluid described by continuity, Euler and spin-transport equations with $s\cdot u=0$.
2. The corner deletes the quantum potential, the only non-local term in $\rho$ and $u$, and must supply a pressure equation of state $\varepsilon(\rho)$ that no row contains.
3. The amplitude–phase split is exact, the quantum potential is $\mathcal{O}(\ell^2/L^2)$, and $1/N$ organises the same expansion as the leading mean field against the discarded fluctuation.
4. It reproduces continuity exactly, Euler with $p=\varepsilon/3$ and $c_s^2=1/3$, quantised circulation $(h/m)\times$integer, and the BMT spin transport behind Takabayasi's four equations.
5. It cannot produce interference, a discrete spectrum, tunnelling or fluctuations, and its $1/N=1/3$ is a $30\%$ warning rather than an error bar.

## One-Sentence Version

Deleting the quantum potential and supplying a pressure, the large-$N$ and slow-gradient corner yields a perfect fluid whose exactness rests on the gradient and whose $1/N=1/3$ is a warning, not an error bar.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, the relativistic-fluid derivation, and the cross-references to classical relativity, the adiabatic corner and Takabayasi's article.

Kept: the claim with the four boxed equations and the gloss of every symbol; the not-the-classical-corner contrast; the exact amplitude–phase Lagrangian with the quantum potential in both forms; the fluid Lagrangian and the pressure-addition argument; the continuity and Euler equations with the circulation residue; all three arrow steps with $\mathcal{O}(\ell^2/L^2)$; the $1/N$ doubling; all four reproductions with $p=\varepsilon/3$, $c_s^2=1/3$, the quantised circulation and Takabayasi; all four failures; and the three-row error table with $1/N=1/3$, the $30\%$ warning and the uniform-density exactness.
