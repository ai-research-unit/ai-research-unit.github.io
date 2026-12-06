# __WKB and Eikonal: The Adiabatic Corner and the Spin That Precesses (simplified)__

----> <a href="../articles_physics/wkb-and-eikonal-the-adiabatic-corner.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Move two coordinates at once — the loop order and the adiabatic ratio, meaning the action varies rapidly compared with the wavelength — and the wave equation becomes a phase carried along a trajectory, giving the WKB approximation in bound systems and the eikonal approximation in scattering: one phase, one trajectory, one spin that precesses.

$$
\Xi\sim\frac{1}{\sqrt{|\mathbf{p}|}}\exp\!\Bigl(\frac{2\pi i}{h}\int\mathbf{p}\cdot d\mathbf{x}\Bigr),\qquad \dot{\mathbf{p}}=-\nabla V,\qquad \frac{ds_\mu}{d\tau}=\text{BMT},
$$

with $\mathbf{p}$ the momentum, $V$ the potential and $s_\mu$ the spin four-vector obeying the BMT precession equation. What survives is interference between nearby paths; what dies is every path whose action is not stationary.

Why this corner is separate from the classical one: classical relativity sends $h\to0$ and says nothing about how fast the action varies, giving the exact classical field equation; here the further statement that $\partial S$ is large selects the *stationary phase* of the path integral, and that selection produces a trajectory rather than a field.

## The Load-Bearing Ideas

### 1. The corner does not delete a term; it evaluates the density on one path

Substituting $\Xi=\sqrt\rho\,e^{iS\frac{2\pi}{h}}$ into the general scalar row turns one complex row into two real equations:

$$
\tfrac12\partial_\mu\Xi\,\partial_\mu\Xi-\tfrac12m^2\Xi^2\quad\longrightarrow\quad(\partial S)^2-m^2=0,\qquad \partial_\mu\bigl(\rho\,\partial_\mu S\bigr)=0,
$$

with $\rho$ the amplitude squared and $S$ the phase — the Hamilton–Jacobi equation and the continuity equation. The modified object is therefore not a Lagrangian but its extremal value, the eikonal phase, written on the one path the corner keeps:

$$
S_{\mathrm{eik}}=\int\mathbf{p}\cdot d\mathbf{x}-\int H\,dt,\qquad \chi(\mathbf{b})=-\frac{2\pi}{hv}\int_{-\infty}^{\infty}V(\mathbf{b},z)\,dz,\qquad \sigma=\frac{4\pi}{hv}\int V\,dz,
$$

with $\mathbf{b}$ the impact parameter, $\chi$ the eikonal phase and $\sigma$ the total cross-section it gives. What is deleted is the transverse variation of the amplitude and the second functional derivative of the action — those two carrying the interference and the $\mathcal{O}\!\left(\frac{h^2}{4\pi^2}\right)$ corrections that produce Airy and rainbow structure — so the corner's "Lagrangian" is a number on a path and not a density on spacetime.

### 2. The arrow: an ansatz, with the orders collected

Step one, the phase: write $\Xi=A\,e^{iS\frac{2\pi}{h}}$ with $A$ slowly varying, substitute into the Klein–Gordon or Schrödinger equation, and collect powers of $\frac{h}{2\pi}$ — at order $\left(\frac{h}{2\pi}\right)^0$ the phase satisfies $(\partial S)^2=m^2$, which is Hamilton–Jacobi, and at order $\left(\frac{h}{2\pi}\right)^1$ the amplitude satisfies the transport equation $\partial_\mu(A^2\partial_\mu S)=0$.

Step two, the spin: the spin does not enter the phase but the transport — the spin vector is parallel-transported along the trajectory and precesses by the BMT equation, so the corner carries both the orbital phase and the spin precession from the same trajectory.

Step three, the same expansion in scattering form: for a fast particle crossing a potential the phase is $\exp\!\big(-i\frac{2\pi}{hv}\int V\,dz\big)$ along a straight line, and the amplitude is the Fourier transform of $e^{i\chi(\mathbf{b})}-1$ in the impact parameter — stationary phase applied to the path integral, with the trajectory frozen while the phase accumulates.

| Name | Trajectory | Phase |
|---|---|---|
| WKB | closed; the phase is quantised | bound-state version |
| eikonal | open; the phase is integrated | scattering version |

The two names are one expansion, and the adiabatic ratio is the same in both: the potential must vary slowly over a wavelength.

### 3. What the corner reproduces

Bohr–Sommerfeld quantisation, $\oint p\,dq=h\left(n+\tfrac12\right)$, reproduces the Coulomb spectrum exactly including the Rydberg constant, and the harmonic oscillator exactly — the two cases where the WKB series terminates, which is why they are exact and not merely accurate.

The Born amplitude, from the eikonal phase: expanding $e^{i\chi}-1$ in $\chi$ and Fourier transforming gives the first Born approximation, so the corner contains perturbation theory as its weak-potential limit — a genuine check, since the eikonal is derived without Feynman diagrams and must agree with them.

Spin precession in a storage ring: the BMT equation along a circular trajectory gives a precession rate proportional to $a=(g-2)/2$ plus the Thomas term, which is the operating principle of the muon $g-2$ experiment and of every polarised-beam measurement — the corner is not an approximation to that experiment but the description of it.

The Airy connection at a turning point: where $p$ vanishes the WKB solution is replaced by an Airy function, and the connection formulas supply the correct phase shift — the $\tfrac12$ in Bohr–Sommerfeld, and the Stokes phenomenon at a caustic.

### 4. What the corner cannot reproduce

No tunnelling: a forbidden region requires a complex action, and the transmitted amplitude is $e^{-2\,\mathrm{Im}\,S\frac{2\pi}{h}}$, exponentially small in $\frac{h}{2\pi}$ and therefore invisible in the asymptotic series — the corner can be extended to produce the exponential, but the extension is a non-perturbative statement of a different kind.

No interference between non-stationary paths: stationary phase keeps the paths whose action is stationary and discards the rest, so two slits give two stationary paths and the corner keeps their interference, but any path whose action differs from the stationary one by more than $\frac{h}{2\pi}$ is discarded with every diffraction correction.

No exact spectrum beyond two cases: the WKB series is asymptotic — exact for Coulomb and oscillator, approximate for everything else, divergent if pushed, with the anharmonic oscillator reproduced to the correct order and not beyond. And no caustics without repair: at a turning point the amplitude diverges and the repair is a local Airy analysis, while where several caustics meet the repair needs a higher special function and until one is supplied the corner is silent.

### 5. The error bar: the curvature of the action against its gradient

The expansion parameter is the dimensionless quantity $\epsilon=\lambda|\partial^2 S|/|\partial S|^2$ — the de Broglie wavelength against the scale over which the potential varies — and for a hydrogenic orbit $\epsilon\sim Z\alpha$ (with $Z$ the nuclear charge and $\alpha$ the fine-structure constant), so the corner is good to $10^{-2}$ in hydrogen and worse for heavier atoms, where $Z\alpha$ grows with $Z$; that is worse than the non-relativistic corner, which is why the two are used for different things.

The Fresnel zone: the discarded paths are those outside a tube of width $\sqrt{\lambda L}$ around the classical trajectory, and the correction is the ratio of that width to the transverse scale of the potential — in the eikonal this says the straight-line approximation holds when the deflection is small against the momentum over the transverse scale.

## Five-Sentence Summary

1. Taking the adiabatic limit together with the loop-order limit turns the wave equation into a phase on a trajectory, which is WKB in bound systems and eikonal in scattering.
2. The corner deletes the transverse variation of the amplitude and the second derivative of the action, so its object is an action on a path rather than a density on spacetime.
3. The phase satisfies Hamilton–Jacobi, the amplitude satisfies the transport equation, and the spin is parallel-transported with BMT precession.
4. It reproduces Bohr–Sommerfeld quantisation exactly for Coulomb and oscillator, the Born amplitude, storage-ring precession with $a=(g-2)/2$, and the Airy connection giving $\tfrac12$.
5. It cannot produce tunnelling, interference between non-stationary paths, exact spectra beyond two cases, or caustics without repair, and its error is $\epsilon\sim Z\alpha$, about $10^{-2}$ in hydrogen.

## One-Sentence Version

The adiabatic corner keeps one phase, one trajectory and one precessing spin, reproducing Bohr–Sommerfeld and Born amplitudes, refusing tunnelling and non-stationary interference, and erring at order $\epsilon\sim Z\alpha$.

## What This Simplification Omits

- The summary, notation table, further reading, the checks section, and the cross-references to classical relativity, the Airy analysis and the muon-measurement articles.

Kept: the claim with the boxed asymptotics; the stationary-phase contrast with classical relativity; the amplitude-phase reduction to both equations; the eikonal phase, $\chi(\mathbf{b})$ and $\sigma$; the deleted set with the Airy-and-rainbow note and the not-a-density remark; all three arrow steps with both orders and the scattering form; the WKB-versus-eikonal table; all four reproductions with $\oint p\,dq=h(n+\tfrac12)$, $a=(g-2)/2$ and the $\tfrac12$; all four failures with the tunnelling exponential and the $\frac{h}{2\pi}$ discard rule; and the error parameter $\epsilon$ with $Z\alpha$, $10^{-2}$ and the Fresnel zone $\sqrt{\lambda L}$.
