# __The Fourier Transform and the Spin-One Fluid: The Frame Carries No Momentum (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-spin-one-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A Proca plane wave is a constant frame with an oscillating scale, so the wave number sits in the scale $r$ and not in a phase — which makes the vorticity of a mode zero, its field strength the pure density gradient $\mathrm{d}r\wedge u$, the Lorenz condition the transversality of the polarisation, and the mode basis local rather than global.

**Symbols:** $\tilde A_\Phi=\varepsilon\,i\,r\,\tilde U_{\Psi,\mathrm b}$ on the timelike branch, with $r>0$ the scale (density), $\varepsilon=\pm1$ the branch, $\tilde U_{\Psi,\mathrm b}$ the boost factor; $A_\imath=ru_\imath$ the components, $r=\sqrt{-\sum_\imath\varepsilon_\imath A_\imath A_\imath}$, $\sum_\imath\varepsilon_\imath u_\imath u_\imath=-1$; $u$ the constant direction (velocity), $\omega_{\imath\jmath}=\partial_\imath u_\jmath-\partial_\jmath u_\imath$ the vorticity; $\tilde F=\mathrm{d}r\wedge u+r\omega$ the field strength; $\theta_{\mathrm{pwp}}$ the plane-wave parameter with $\varepsilon=\operatorname{sign}\cos\theta_{\mathrm{pwp}}$; $\nu_\imath$ the wave number, $\nu_m=\frac{mc}{h}$; $\langle\cdot\rangle_\natural$ the Minkowski square; $E_\imath$ the field strength seen by the fluid, $a_\imath$ the acceleration.

## The Load-Bearing Ideas

### 1. The label is the scale

A plane wave's word is a constant frame and an oscillating scale: $r=|\cos\theta_{\mathrm{pwp}}|\sqrt{-\langle\tilde A_0\rangle_\natural}$, $\tilde U_{\Psi,\mathrm b}$ constant, $\varepsilon=\operatorname{sign}\cos\theta_{\mathrm{pwp}}$ — so $\partial_\imath r\neq0$, $\partial_\imath u_\jmath=0$, and the phase is absent because there is no phase. Read against the three lower rungs, the assignment of the label inverts:

| rung | the wave number sits in | the mode-blind datum |
| --- | --- | --- |
| Schrödinger | the phase | the density, the quantum layer |
| Klein–Gordon | the phase | the density, the quantum potential |
| spinor | the phase | the scale, the rotor |
| Proca | the scale | the direction, hence the vorticity |

The fourth row is the article's and it costs the rung its vorticity: a mode's direction is constant, so $\omega_{\imath\jmath}=0$.

### 2. The field strength of a mode is a density gradient

With a constant direction the field strength is $\tilde F=\mathrm{d}r\wedge u$, that is $F_{\imath\jmath}=\partial_\imath r\,u_\jmath-\partial_\jmath r\,u_\imath$, every component the wedge of one gradient with one constant vector; a check on a grid of one hundred events with $u=(1.6,0.9,0.5,0)$ normalised gave $F_{12}=0.967$ and exact agreement with the display. The fluid consequence is the source article's, now at a mode: with the Euler equation $a_\imath=-\nabla_\imath\ln r-E_\imath/r$ and $E_\imath=-\partial_\imath r$, one gets $a_\imath=-\partial_\imath\ln r+\partial_\imath\ln r=0$. A Proca mode is geodesic and its two forces cancel exactly — the pressure force and the field strength are the same vector with opposite signs at a mode, which is why the fluid's two-force structure is invisible there.

### 3. The Lorenz condition is the transversality of the polarisation

At a mode the Lorenz condition is one contraction, $\sum_\imath\varepsilon_\imath\partial_\imath(ru_\imath)=\sum_\imath\varepsilon_\imath u_\imath\partial_\imath r=-\sin\theta_{\mathrm{pwp}}\sum_\imath\varepsilon_\imath2\pi\nu_\imath u_\imath$, so it holds exactly when $\sum_\imath\varepsilon_\imath2\pi\nu_\imath u_\imath=0$. The check gave $\max|\sum_\imath\varepsilon_\imath u_\imath\partial_\imath r|=2.2\times10^{-16}$ under $\sum_\imath\varepsilon_\imath\nu_\imath u_\imath=0$. So "the Lorenz condition is the continuity equation" becomes, at a mode, "the continuity equation is the transversality of the polarisation" — the same statement in other letters, and the momentum-space form of the claim that the incompressibility is the mass's gift. The mass is what makes the transverse direction available at all: a unit timelike $u$ orthogonal to $k$ exists only if $k$ is timelike, and $k$ is timelike exactly when $k^{2}=4\pi^{2}\nu_m^{2}>0$; the mass enters through the dispersion relation $\nu_t^{\prime}{}^{2}=|\vec\nu_\Phi|^{2}+4\pi^{2}\nu_m^{2}$.

### 4. The mode basis is local

The scale of a plane wave is an absolute value, $r=\sqrt{-\langle\tilde A_0\rangle_\natural}|\cos\theta_{\mathrm{pwp}}|$ with $\varepsilon=\operatorname{sign}\cos\theta_{\mathrm{pwp}}$, and an absolute value of a cosine is not a single exponential: so a Proca mode is not a point of momentum space but a pair of points per node-interval, with the branch flipping at every node. The other three rungs have no such patchwork, because their words carry a genuine phase, so a plane wave is a single exponential and $\varepsilon$ is a constant the transform does not see. What the transform of a mode says, then, is a statement on a sheet: on one sheet the scale is $\sqrt{-\langle\tilde A_0\rangle_\natural}\cos\theta_{\mathrm{pwp}}$, whose transform is a pair of deltas at the two ends. The omission is the article's boundaries: everything above is on the timelike branch $\langle\tilde A_\Phi\rangle_\natural<0$; the spacelike branch has no velocity and no fluid reading; the transform carries $\mathbb B_\Phi$-valued fields to $\mathbb B_\Phi$-valued fields, one element of the material sector at one point; and at $\nu_m=0$ the transversality forces a lightlike $u$ and the chart fails, so the massless limit of the fluid does not exist at a mode.

## Five-Sentence Summary

1. A Proca plane wave carries its wave number in the scale and holds the frame constant, inverting the assignment of the three lower rungs where the phase carries it.
2. Because the direction is constant the vorticity vanishes, the field strength is the pure density gradient $\mathrm{d}r\wedge u$, and the mode is geodesic with its two forces cancelling.
3. The Lorenz condition becomes the transversality of the polarisation against the wave number, verified to $2.2\times10^{-16}$, and the mass is what makes a transverse timelike direction exist.
4. The absolute value in the scale means a mode lives on a sheet between nodes with the branch flipping, so the mode basis is local and the transform is a pair of deltas per sheet.
5. All of it holds on the timelike branch alone, for constant mass, within the material sector, and the massless limit does not exist at a mode.

## One-Sentence Version

Because the spin-one fluid's word has no phase, its plane wave puts the wave number in the scale and leaves the frame constant, so the mode has no vorticity, its field strength is a density gradient, its Lorenz condition is polarisation transversality, and its mode basis exists only sheet by sheet.

## What This Simplification Omits

- The conventions section, the derivation of the geodesic cancellation (quoted from the fluid article), the three open questions, and the notation table.

Kept: the claim; the symbol list; the plane-wave word with its three derivative statements and the four-rung table; the density-gradient field strength with $F_{12}=0.967$ and the acceleration cancellation; the transversality with its $2.2\times10^{-16}$ check and the mass's role with the dispersion relation; the local-basis argument with the sheet statement; and the four limits including the failing massless limit.
