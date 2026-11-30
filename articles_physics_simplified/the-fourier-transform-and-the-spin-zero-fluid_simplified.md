# __The Fourier Transform and the Spin-Zero Fluid: The Mode Is a Unit Velocity (simplified)__

----> <a href="../articles_physics/the-fourier-transform-and-the-spin-zero-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin-zero fluid's one defect — its four-velocity is invertible only where the quantum potential vanishes — is cured exactly at a mode, because a mode has constant scale, so $\Box_\Phi\varrho=0$ and $Q_{\mathrm{qnt}}=0$ with no approximation in any parameter, the mass shell it satisfies is the plain one, and $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$ so the four-velocity is a unit element; the quantum potential therefore acts on the radius of the momentum-space support and the connection on its centre, and a mode's charge density has the sign of its energy, so it lies on one sheet only.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ on a central field with $\varrho$ the amplitude, $\theta_{\mathrm{pha}}$ the phase, $\varepsilon=\pm1$; $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action, $\rho_{\mathrm{num}}=\varrho^{2}$ the density; a mode is $\tilde\Xi=ae^{i(2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t^{\prime}r_t^{\prime})}e_t$ with $\varrho=\lvert a\rvert$, $\rho_{\mathrm{num}}=\lvert a\rvert^{2}$, $\vec v=\frac{h\vec\nu_\Phi}{m}$, $\gamma=\frac{h\nu_t^{\prime}}{2\pi mc}$; $\tilde\Upsilon_\Phi$ the four-wave-number label, $\mathcal N(\tilde\Upsilon_\Phi)=\nu_t^{\prime\,2}-\lvert\vec\nu_\Phi\rvert^{2}-\nu_m^{2}$ the symbol; $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$ the quantum potential, $\tilde V_\Phi=\frac{\tilde P_\Phi}{m}$ the four-velocity with ${}_{\natural}$ its conjugate; $E=\frac{h}{2\pi}c\,2\pi\nu_t^{\prime}$, $\vec p=h\vec\nu_\Phi$, $m$ the mass, $c$ the speed of light, $\nu_m=\frac{mc}{h}$; $\varkappa\tilde A_\Phi$ the connection with coupling $\varkappa$, $\tilde A_\Phi$ its potential; $\rho_{\mathrm{chg}}$ the charge density, $Z$ the partition function, $n$ the number of spatial dimensions.

## The Load-Bearing Ideas

### 1. At a mode the quantum potential vanishes and the velocity is a unit

A mode is one point of $\tilde\Upsilon_\Phi$ and one complex amplitude, $\tilde\Xi=ae^{i(2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t^{\prime}r_t^{\prime})}e_t$: the scale is constant, so $\Box_\Phi\varrho=0$ and $Q_{\mathrm{qnt}}=0$ — not an approximation in any parameter. The amplitude equation, which is the mass shell with the curvature term, therefore loses the curvature term and becomes $\frac{E^{2}}{c^{2}}-\lvert\vec p\rvert^{2}=m^{2}c^{2}$, and the unit velocity follows exactly, $\langle\tilde V_\Phi\rangle_{\natural}=-\frac{1}{m^{2}}(\frac{E^{2}}{c^{2}}-\lvert\vec p\rvert^{2})=-c^{2}$. The check on the two modes $(2\pi\vec\nu_\Phi,2\pi\nu_t^{\prime})=(0.7,1.220656)$ and $(0.3,1.044031)$, with lengths in units of $1/\nu_m$ and momenta in units of $mc$, gave $\langle\tilde V_\Phi\rangle_{\natural}=-1.000000$ in both cases. So the companion's qualification is a statement about how many modes are present: the velocity is invertible wherever the local word is a single mode, and the failure of the unit is the measure of a superposition. The stated objection — that "$Q_{\mathrm{qnt}}=0$ at a mode" is trivial because $Q_{\mathrm{qnt}}$ carries derivatives and a plane wave has none — is answered by the fact that the vanishing is what makes the shell plain and the velocity a unit, which is a statement about the fluid and not about the derivative.

### 2. Radius against centre: what the two potentials do

The quantum potential changes the radius of the shell, $m^{2}c^{2}\mapsto m^{2}c^{2}+2mQ_{\mathrm{qnt}}$, so the local support is a hyperboloid of a different size; the connection changes the centre, $\tilde\Upsilon_\Phi\mapsto\tilde\Upsilon_\Phi-\frac{\varkappa\tilde A_\Phi}{h}$, so the local support is a translated hyperboloid. A radius cannot be removed by a change of variable and a centre can, so the quantum potential is an intrinsic deformation and the connection is a change of chart. The radius reading survives the sum: for a general solution the two compose and the local support is a translated hyperboloid of shifted radius, the mass shell of the companion. The support of a solution is the pole set of the kernel, so the labels a transform can occupy are those where $\mathcal N(\tilde\Upsilon_\Phi)=0$, and the residue there is the mode's weight.

### 3. The zero label is where the action and the transform meet

The transform of the density read at the zero label is the density integrated over space, $\rho_{\mathrm{chg},\mathrm{trf}}(0)=\int\mathrm d^{n}x\,\rho_{\mathrm{chg}}(x)$, the total charge, and $Z=Z[0]$. So three objects sit at the zero label, and the zero label is the only label at which the action and the transform meet without a convolution — everywhere else the transform of a product is a convolution and the two integrals cannot be compared. A constant change of chart is invisible to the action and visible to the transform: the Lagrangian is a sum of norms of products and the norm is multiplicative, so a constant unit right-multiplication factors out of the action, while a character respects sums and every chart change in the block is a product.

### 4. The two sheets, and the sign of the density

The charge density is $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$ with $\gamma=E/(mc^{2})$, so $\rho_{\mathrm{chg}}=\frac{h\nu_t^{\prime}}{2\pi mc}\lvert a\rvert^{2}$ for the mode $(2\pi\vec\nu_\Phi,2\pi\nu_t^{\prime})$, and a negative-frequency mode carries a negative charge density. The two sheets of the hyperboloid are two disjoint supports, so no mode can straddle them: a point of the support is on one sheet only. A superposition that occupies both sheets has a density of both signs, and the amplitudes decide: on one hundred events with $2\pi\vec\nu_\Phi=5.0$ on the positive sheet, amplitudes $0.5$ and $1.0$ gave $-1.777$ to $+2.317$, and equal amplitudes gave $0.0005$ to $8.188$. The exact statement that survives every case is the per-mode one: a mode's density has the sign of its energy, exactly, and the two sheets are disjoint supports; anything beyond that is a statement about amplitudes.

### 5. The two rungs, and what separates them

| | the Schrödinger rung | the Klein–Gordon rung |
| --- | --- | --- |
| the shell | none: the Hamilton–Jacobi equation constrains nothing | $\frac{E^{2}}{c^{2}}-\lvert\vec p\rvert^{2}=m^{2}c^{2}+2mQ_{\mathrm{qnt}}$ |
| the support of a solution | any set of points of momentum space | a measure on the two-sheeted hyperboloid |
| the sign of the density | one sign, always | the sign of the energy |
| the velocity | $h\vec\nu_\Phi/m$, unbounded | $h\vec\nu_\Phi/m$ with $\gamma$ fixed by the shell |
| $Q$ at a mode | zero | zero |
| what $Q$ does | deforms the density | deforms the radius of the support |

The last row is the rung above's whole addition: at the first-order rung the quantum potential has no shell to deform and its only face is the density, while here it has a shell and deforms its radius. The fifth row is the invariant across the rungs: the quantum potential vanishes at a mode at both, for the same reason and with no parameter in the statement. Not claimed: the vanishing of $Q_{\mathrm{qnt}}$ at a mode is exact only for a single mode, and the per-mode sign statement is the only exact one about the density.

## Five-Sentence Summary

1. A mode has a constant scale, so its quantum potential vanishes exactly and the mass shell it satisfies is the plain one, $E^{2}/c^{2}-\lvert\vec p\rvert^{2}=m^{2}c^{2}$.
2. Its four-velocity is therefore invertible exactly, with $\langle\tilde V_\Phi\rangle_{\natural}=-1.000000$ in units of $c^{2}$ on both checked modes, so the companion's qualification names exactly the single-mode places.
3. The quantum potential acts on the radius of the momentum-space support and the connection on its centre; a radius cannot be removed by a change of variable and a centre can.
4. A mode's charge density $\frac{h\nu_t^{\prime}}{2\pi mc}\lvert a\rvert^{2}$ has the sign of its energy, and the two sheets are disjoint supports, so only a superposition can carry both signs.
5. The passage to the first-order rung removes the shell and with it the radius reading, and keeps the vanishing of $Q_{\mathrm{qnt}}$ at a mode unchanged.

## One-Sentence Version

A mode's constant scale makes its quantum potential vanish exactly, which makes its four-velocity a unit element, which is why the fluid's single defect is a statement about superpositions rather than about modes — while the quantum potential deforms the radius of the support and the connection only shifts its centre.

## What This Simplification Omits

- The conventions restatement; the detailed discussion of the transform's kernel, characters and the obstruction to chart changes; the limits-of-validity section; the open questions; the notation table and the further-reading list.

Kept: the claim; the symbol list; the mode with the quantum potential's exact vanishing and the two checked modes; the radius-versus-centre comparison with the kernel's pole set; the zero label; the two sheets with the superposition intervals; and the two-rung table with the not-claimed list.
