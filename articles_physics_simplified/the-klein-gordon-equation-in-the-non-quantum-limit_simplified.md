# __The Klein–Gordon Equation in the Non-Quantum Limit (simplified)__

----> <a href="../articles_physics/the-klein-gordon-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Take the parent's polar word, count one spatial derivative of the scale as the small parameter $\varepsilon_{\mathrm{ad}}$, and the parent's boxed pair separates into a mass shell at order zero, a continuity equation no order touches, and a quantum potential at order two whose smallness against the rest energy is a second and different parameter $\delta$.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\varepsilon e_t$ the polar word with scale $\varrho$ and phase $\theta_{\mathrm{pha}}$; $S_{\tilde\Xi}=\frac{h}{2\pi}\theta_{\mathrm{pha}}$; $\tilde\nabla_\Phi$ the material gradient, $\Box_\Phi$ its norm; $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$ with $L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert$; $\delta=1/(2\pi\nu_mL)=h/(2\pi mcL)=\varepsilon_{\mathrm{ad}}\gamma\beta$; $\nu_\Phi=\lvert\vec p\rvert/h$; $m$ the mass, $E$ the energy, $\vec p$ the momentum; $\rho_{\mathrm{num}}$ the proper density, $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}E/(mc^{2})$, $\vec j=\rho_{\mathrm{num}}\vec p/m$; $Q_{\mathrm{qnt}}$ the quantum potential; $T_{\mathrm{kin}}$ the kinetic energy.

## The Load-Bearing Ideas

### 1. Two parameters, and they differ

$\varepsilon_{\mathrm{ad}}$ is the semiclassical parameter, comparing one derivative of the scale with one of the phase; $\delta$ is the one-particle parameter, comparing the amplitude's length with the Compton wavelength, and $\delta=\frac{1}{2\pi\nu_mL}=\frac{h}{2\pi mcL}=\varepsilon_{\mathrm{ad}}\frac{2\pi\nu_\Phi}{2\pi\nu_m}=\varepsilon_{\mathrm{ad}}\gamma\beta$. $\delta\ll1$ says the amplitude varies slowly on the Compton scale — the one-particle precondition, that the region be large against the length at which pairs are made. The two conditions are not the same, and the ordering matters: $\delta<\varepsilon_{\mathrm{ad}}$ exactly when the particle is non-relativistic, $\lvert\vec p\rvert<mc$, since $\gamma\beta<1$ there, while for an ultra-relativistic particle $\delta>\varepsilon_{\mathrm{ad}}$. The criterion is written on what the equation differentiates: the covariant derivative acts on the phase, so the large number is $\nu_\Phi=\lvert\vec p\rvert/h$ and the small one $L^{-1}=\lvert\vec\nabla_\Phi\ln\varrho\rvert$.

| Object | Order in $\varepsilon_{\mathrm{ad}}$ | Order against $m^{2}c^{2}$ | Kept by the limit |
| --- | --- | --- | --- |
| $(\partial S/\partial r_t')^{2}-\lvert\nabla S\rvert^{2}$ | $0$ | $1$ | yes |
| $\frac{h^{2}}{4\pi^{2}}\Box_\Phi\varrho/\varrho$ | $2$ | $\delta^{2}$ | no |

The second column is why a reader can be misled: the discarded term is order $\varepsilon_{\mathrm{ad}}^{2}$ against the kinetic energy and order $\delta^{2}$ against the rest energy, and it is the same term. Which denominator is right: the mass shell is a difference of two terms each of size $m^{2}c^{2}$ for a slow particle, so the error of the relation is not the shift's size against the largest term.

### 2. Order zero is the mass shell as a normalisation

Deleting the quantum potential from the amplitude line gives $(\frac{\partial S_{\tilde\Xi}}{\partial r_t'})^{2}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}=m^{2}c^{2}$, that is $\frac{E^{2}}{c^{2}}-\lvert\vec p\rvert^{2}=m^{2}c^{2}$; in the algebra this is the norm statement $\langle\tilde\nabla_\Phi S_{\tilde\Xi}\rangle_{\natural}=-m^{2}c^{2}$, the exact form being $\langle\tilde\nabla_\Phi S_{\tilde\Xi}\rangle_{\natural}=-m^{2}c^{2}+\frac{h^{2}}{4\pi^{2}}\Box_\Phi\varrho/\varrho$. The eikonal is a normalisation, not an energy balance: the shell says the phase gradient has a fixed norm. The sign is negative because the field lies in $\mathbb{B}_\Phi$, the anti-Hermitian sector, where the quaternionic norm of a timelike element is negative. The characters are straight timelike lines: with constant $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ and $E=-c\,\partial_{r_t'}S_{\tilde\Xi}$ on the shell, $\frac{d\vec r}{dt'}=\frac{c^{2}\vec p}{E}=\vec v$ with $\lvert\vec v\rvert<c$ — a congruence of timelike lines and the statement that velocity is momentum over energy. The free plane wave is semiclassical exactly: for constant $\varrho$ the discarded term vanishes, so the limit changes nothing.

### 3. Order one is the transport, exact and untouched

The transport is $\frac{\partial}{\partial r_t'}(\rho_{\mathrm{num}}\frac{\partial S_{\tilde\Xi}}{\partial r_t'})-\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec\nabla_\Phi S_{\tilde\Xi})=0$, which is $c\,\partial\rho_{\mathrm{chg}}/\partial t'+\vec\nabla_\Phi\cdot\vec j=0$ with $\rho_{\mathrm{chg}}=\rho_{\mathrm{num}}E/(mc^{2})$ and $\vec j=\rho_{\mathrm{num}}\vec p/m$. It is exact and the limit cannot spoil it: no term is dropped at any order, and it is invariant under $S_{\tilde\Xi}\to-S_{\tilde\Xi}$ because it is linear in the gradient on both sides — which is why the two sheets satisfy the same equation. The current is density times four-velocity, $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde P_\Phi/m=\rho_{\mathrm{num}}\tilde V_\Phi$, with a positive real coefficient. The reading is the relativistic Madelung fluid of a spin-zero field, Takabayasi's — but it is not a fluid with a pressure in the thermodynamic sense.

### 4. Order two is the quantum potential, with two sizes

The discarded term is $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^{2}\nu_m}\frac{\Box_\Phi\varrho}{\varrho}$, and its sharper form $Q_{\mathrm{qnt}}=-\frac{hc}{8\pi^{2}\nu_m}[\frac12\Box_\Phi\ln\rho_{\mathrm{num}}+\frac14(\partial\ln\rho_{\mathrm{num}})^{2}]$ says it is a functional of the density alone — the curvature of the density on a logarithmic scale, large where the density varies rapidly in proportion, and defined without reference to the phase. The operator is the d'Alembertian and not the Laplacian: the Schrödinger article's potential is $-\frac{h^{2}}{4\pi^{2}}\Delta_\Phi\varrho/(2m\varrho)$, while this one carries the scale's second time derivative. Its size has two readings: $\frac{\lvert 2mQ_{\mathrm{qnt}}\rvert}{m^{2}c^{2}}=\frac{h^{2}}{(2\pi)^{2}m^{2}c^{2}L^{2}}=\delta^{2}$ and $\frac{\lvert Q_{\mathrm{qnt}}\rvert}{T_{\mathrm{kin}}}\sim\varepsilon_{\mathrm{ad}}^{2}$ — the first says the mass shell is undisturbed on scales large against the Compton wavelength, the second that the momentum is undisturbed at order $\varepsilon_{\mathrm{ad}}^{2}$, both true and answering different questions. The approximation stops at a definite place: with $\varrho=\exp(-x^{2}/4\sigma^{2})$ the ratio to the kinetic energy is $\varepsilon_{\mathrm{ad}}^{2}\lvert x^{2}/4\sigma^{2}-1/2\rvert$, which reaches one at $x\simeq2\sigma/\varepsilon_{\mathrm{ad}}$.

### 5. What the second order changes, and what it does not

It changes the eikonal's character — an energy balance becomes a normalisation, a particle's energy becomes a congruence's norm — and it changes the classical object: order zero now delivers relativistic mechanics, with $\vec v=c^{2}\vec p/E$. It does not change the transport equation's status: exact in both families, and in both the statement that a density is carried by a velocity field, that velocity being the four-velocity's spatial part here. It does not remove the defect: the charge density's sign is the energy's sign in the exact pair, and the limit does not touch the exact pair's second line; a limit that removed a defect would be a limit of a different equation.

## What the Article Does Not Claim

It does not claim the two parameters are one condition, and it does not claim the limit is good at order $\varepsilon_{\mathrm{ad}}^{2}$ against the rest energy. It does not claim to remove the charge-sign defect, and it does not claim convergence of the amplitude's series. The relativistic Madelung pair is Takabayasi's, the mass shell the parent's, and the density-functional quantum potential standard; what is added is the separation of the criterion from $\delta$ and the two readings of the second order. The restriction is the parent's: the pair is the central field's, $\theta_{\mathrm{rpd}}=0$ and $\tilde u_{\mathrm r}=\varepsilon e_t$, a class invariant only under a central Hamiltonian.

## Five-Sentence Summary

1. Two parameters enter: $\varepsilon_{\mathrm{ad}}$ for the scale's derivative against the phase's, and $\delta$ for the amplitude's length against the Compton wavelength.
2. Order zero is the mass shell read as a fixed norm, whose characters are straight timelike lines with $\vec v=c^{2}\vec p/E$.
3. Order one is the transport, exact at every order and untouched, giving the Madelung fluid without a thermodynamic pressure.
4. Order two is the quantum potential, of size $\delta^{2}$ against the rest energy and $\varepsilon_{\mathrm{ad}}^{2}$ against the kinetic energy.
5. The second order changes the eikonal's character but neither the transport's exactness nor the charge-sign defect.

## One-Sentence Version

Counting one derivative of the scale as small splits the parent's polar pair into a normalisation-like mass shell, an exact transport, and a quantum potential whose smallness against the rest energy is the distinct one-particle parameter $\delta$.

## What This Simplification Omits

- The conventions; the notation table and further reading; the verification section; the summary's restatement.

Kept: the claim; the symbol list; both parameters and their ordering; the order table with both denominators; the mass-shell normalisation, sign and rays; the exact transport and its current; the quantum potential's two forms, operator contrast and two sizes with the breakdown point; the changes and non-changes; every non-claim.
