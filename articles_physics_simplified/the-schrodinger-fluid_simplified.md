# __The Schrödinger Fluid (simplified)__

----> <a href="../articles_physics/the-schrodinger-fluid.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Schrödinger fluid is the one member of the block on which the fluid reading closes with no qualification: the word collapses to three data $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$, the equation becomes the pressureless Madelung pair exactly, the single density is both marker and conserved density, the quantum term is an exact stress $\sigma_{Q,ij}=\frac{hc}{16\pi^{2}\nu_m}\rho_{\mathrm{num}}\partial_i\partial_j\ln\rho_{\mathrm{num}}$, and the vorticity is a genuine three-vector curl that vanishes identically — with inertia $m$ and no factor of $\gamma$.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$; $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ the central field with scale $\varrho>0$, angle $\theta_{\mathrm{pha}}$, a half-open interval of one half turn, branch $\varepsilon=\pm1$; $\rho_{\mathrm{num}}=\varrho^{2}$ the density, $S=\frac{h}{2\pi}\theta_{\mathrm{pha}}$ the action defined modulo $h$; $\vec v=\frac{\vec\nabla_\Phi S}{m}$ the velocity with $m$ the mass, $\vec j=\rho_{\mathrm{num}}\vec v$ the current; $V$ the external potential, $Q$ the quantum potential; $\nu_m=\frac{mc}{h}$ the mass wave number, $h$ the action quantum, $c$ the speed of light; $t^{\prime}$ the time coordinate, $\Delta_\Phi$ the spatial Laplacian, $\vec\nabla_\Phi$ the spatial gradient, $\mathrm D/\mathrm Dt$ the material derivative; $\sigma_{Q,ij}$ the quantum stress; $\vec\omega$ the vorticity, $n$ the winding of the phase; $\tilde U_{\Psi,\mathrm b}$ the boost with rotor, $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. The word collapses to three data

The field is central, $\tilde\Xi=\Xi_t e_t$, so the boost has neither rapidity nor axis to carry and is $e_t$, the rotor likewise, and the word is three data at each event: the scale, giving $\rho_{\mathrm{num}}=\varrho^{2}$; the angle, giving the action modulo $h$; and the branch $\varepsilon=\pm1$, the sign deposited by the half turn the angle's range excludes. Three real data against the two real components of one complex coefficient — a reader who counts two has forgotten the branch. The branch is a datum and not a variable of the flow: the continuity equation is even in $\varepsilon$ and the Hamilton–Jacobi equation does not see it. There is no redundancy to fix and no free function to choose.

### 2. The pair is exact

Substituting the word gives $\frac{\partial S}{\partial t^{\prime}}+\frac{\lvert\nabla S\rvert^{2}}{2m}+V+Q=0$ and $\frac{\partial\rho_{\mathrm{num}}}{\partial t^{\prime}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\frac{\vec\nabla_\Phi S}{m})=0$, with $Q=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Delta_\Phi\varrho}{\varrho}=-\frac{hc}{16\pi^{2}\nu_m}(\Delta_\Phi\ln\rho_{\mathrm{num}}+\frac12\lvert\nabla\ln\rho_{\mathrm{num}}\rvert^{2})$. The operator in $Q$ is the Laplacian and not the d'Alembertian, because the equation is first order in time and second order in space — that is the whole of the difference from the companion. The pair is the reverse Madelung map at zero pressure, and it is the only row of that table where a fluid produces a free linear equation. One equation fixes the phase's rate and one the density's, and neither restricts the other's initial function.

### 3. One density, positive, with no sheet

There is one density and it is both the marker density and the conserved density, $\rho_{\mathrm{num}}=\varrho^{2}>0$ with $\partial_{t^{\prime}}\rho_{\mathrm{num}}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$ and $\vec j=\rho_{\mathrm{num}}\vec v$. In the second-order case the temporal slot of the current is $\rho_{\mathrm{chg}}=\gamma\rho_{\mathrm{num}}$, a signed quantity differing from the marker density by the time dilation factor; here the two coincide, the only rung on which they do. The density is positive by construction, being $\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)$, so there is no sign, no sheet, no antiparticle and no threshold. 
### 4. The Euler equation, with inertia $m$

Differentiating the Hamilton–Jacobi equation in space gives $\frac{\mathrm D\vec v}{\mathrm Dt}=\frac{\partial\vec v}{\partial t^{\prime}}+(\vec v\cdot\nabla)\vec v=-\frac{1}{m}\vec\nabla_\Phi(V+Q)$, with inertia $m$ and no factor of $\gamma$. The velocity is a velocity and not a momentum: in the companion the flow variable is a four-vector whose norm the equation fixes, and it deserves a shell; here it is a three-vector with no constraint, so the reverse map's force item is met exactly, with no factor and no frame qualifier. The vorticity vanishes wherever the action is twice differentiable, $\vec\omega=\vec\nabla_\Phi\times\vec v=\frac{1}{m}\vec\nabla_\Phi\times\nabla S=0$, and this is the vorticity and not a frame artefact, because the three-velocity is a three-vector and not the spatial part of a four-vector — a difference of kind from the companion. The circulation is quantised by the nodes and not by the flow, $\oint\vec v\cdot\mathrm d\vec l=\frac{cn}{\nu_m}$ around a loop linking a nodal line of winding $n$ and zero around one linking none; the rank is zero, and the price is that the helicity $\vec v\cdot\vec\omega$ vanishes identically.

### 5. The quantum term is an exact stress, and the viscosity argument does not transfer

The quantum force is the divergence of a symmetric tensor, $\sigma_{Q,ij}=\frac{hc}{16\pi^{2}\nu_m}\rho_{\mathrm{num}}\partial_i\partial_j\ln\rho_{\mathrm{num}}$ with $\partial_j\sigma_{Q,ij}=-\rho_{\mathrm{num}}\partial_iQ$; the proof is term by term using $\Delta_\Phi\varrho/\varrho=\frac12\Delta_\Phi f+\frac14\lvert\nabla f\rvert^{2}$ with $f=\ln\rho_{\mathrm{num}}$, and the identity was also checked symbolically on a general smooth density with all three components of the divergence vanishing identically. Its trace is not the quantum potential — $\sigma_{Q,ii}=-\rho_{\mathrm{num}}Q-\frac{hc}{32\pi^{2}\nu_m}\rho_{\mathrm{num}}\lvert\nabla\ln\rho_{\mathrm{num}}\rvert^{2}$ — so the mean stress equals minus the quantum potential only where the density is uniform, and no function of the density's value reproduces the force. The companion's bar against viscosity is an argument from the parity of an operator, and this equation does not have that parity; what survives is reversibility, as the anti-linear involution $t^{\prime}\to-t^{\prime}$ with $i\to-i$. Not claimed: the fluid is not linear because its equation is, since the data obey a nonlinear system with the interference term $2\sqrt{\rho_1\rho_2}\cos(\ldots)$. Removed in passing from the second-order rung: the normalisation of the four-velocity, the sign of the temporal slot with its two sheets, and the dispersion constraint — each a relativistic property a reader of the companion might mistake for a property of the correspondence.

## Five-Sentence Summary

1. The word collapses to a scale, an angle and a branch, three data against one complex coefficient's two components.
2. The equation becomes the Madelung pair exactly, with the Laplacian in the quantum potential because the equation is first order in time.
3. The single positive density is both marker and conserved density, with no sign, no sheet and no threshold.
4. The Euler equation has inertia $m$ and no $\gamma$, and the vorticity vanishes identically as a genuine three-vector statement.
5. The quantum force is the divergence of an exact stress, whose trace is not the quantum potential, and reversibility survives as an anti-linear involution rather than as an operator parity.

## One-Sentence Version

The first-order rung is where the fluid reading needs no qualifier: three data give the exact pressureless pair, one positive density, an Euler equation with inertia $m$ and no $\gamma$, and a vanishing genuine vorticity, with the quantum term an exact stress.

## What This Simplification Omits

- The conventions restatement; the reverse-Madelung table's position; the mass-shell comparison table in full; the established-versus-interpretation section; the notation table and the further-reading list.

Kept: the claim; the symbol list; the three data; the exact pair with the Laplacian; the one density; the Euler equation, vorticity and circulation; and the stress identity with its trace and the not-claimed list.
