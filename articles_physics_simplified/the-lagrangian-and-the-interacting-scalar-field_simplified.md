# __The Lagrangian and the Interacting Scalar Field (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-interacting-scalar-field.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Adding one central quartic term $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, with $N=\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)$ the density, to the free Klein–Gordon action of one complex-coefficient element $\tilde\Xi$ gives the exact semilinear equation $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=\varpi_{\mathrm{cpl}}N\tilde\Xi$, whose only structural effect is to make the mass squared density-dependent, $\nu_m^{2}+\varpi_{\mathrm{cpl}}N$; the current, the symmetry and the constraint count are the free theory's, and no scattering theory is constructed.

**Symbols:** $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$; $\tilde\Xi$ the scalar field, one element with four complex coefficients; $\operatorname{Sc}$ the scalar part, ${}^{*}$ the Hermitian conjugation; $N=\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)=\varrho^{2}$ the density, real and non-negative, a density per unit volume and not a particle number; $\varpi_{\mathrm{cpl}}$ the real coupling with the dimensions that make $\varpi_{\mathrm{cpl}}N$ a squared wave number; $\Box_\Phi$ the d'Alembertian; $\nu_m=\frac{mc}{h}$ the mass wave number, $m$ the mass, $h$ the action quantum, $c$ the speed of light; $\nu_\Phi$ the momentum wave number, $\omega$ the angular frequency, $r_t^{\prime}$ the material time; $j_\imath=2\operatorname{Im}\operatorname{Sc}[\tilde\Xi^{*}\partial_\imath\tilde\Xi]$ the current; $T_{00}$ the energy density; $\theta$ the global phase.

## The Load-Bearing Ideas

### 1. The action: the free one plus one central term

The action is $S[\tilde\Xi,\tilde\Xi^{*}]=\int\mathrm d^{4}r\{\operatorname{Sc}[(\partial_{r_t^{\prime}}\tilde\Xi)^{*}\partial_{r_t^{\prime}}\tilde\Xi-\sum_{\imath\in\{x,y,z\}}(\partial_{r_k}\tilde\Xi)^{*}\partial_{r_k}\tilde\Xi-4\pi^{2}\nu_m^{2}\tilde\Xi^{*}\tilde\Xi]-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}\}$, the free part sign for sign and the interaction one central term. Three properties each check in a line: it is real, since $N$ is real so $N^{2}$ is real and positive and $\varpi_{\mathrm{cpl}}$ is real; it is invariant under the global phase $\tilde\Xi\mapsto e^{i\theta}\tilde\Xi$, because $e^{-i\theta}e^{i\theta}=e_t$ leaves $\tilde\Xi^{*}\tilde\Xi$ unchanged; and it is not a mass term, being quartic rather than quadratic and not absorbable into $\nu_m^{2}$ because $N$ varies from point to point and solution to solution. The coefficient is $\frac{\varpi_{\mathrm{cpl}}}{4}$ and not $\varpi_{\mathrm{cpl}}$ so that the equation's right side carries $\varpi_{\mathrm{cpl}}$ and not $2\varpi_{\mathrm{cpl}}$.

### 2. The variation and the equation

The interaction's variation is $\delta(-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2})=-\frac{\varpi_{\mathrm{cpl}}}{2}N\delta N=-\varpi_{\mathrm{cpl}}N\operatorname{Sc}(\delta\tilde\Xi^{*}\tilde\Xi)$, using that $N$ is real and the second term is the conjugate of the first inside $\operatorname{Sc}$; collecting with the free bracket gives $\delta S=\int\mathrm d^{4}r\operatorname{Sc}[\delta\tilde\Xi^{*}((\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi-\varpi_{\mathrm{cpl}}N\tilde\Xi)]+(\text{boundary})$, so stationarity for every $\delta\tilde\Xi^{*}$ forces $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=\varpi_{\mathrm{cpl}}\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)\tilde\Xi$. The boundary term is the free one, the interaction carrying no derivative and so adding nothing to the surface term. The equation is nonlinear but semilinear — the second derivative appears linearly and the nonlinearity is algebraic — and its right side is homogeneous of degree three in the field.

### 3. The nonlinearity is not a constraint

One real function, one second-order equation, an invertible momentum: the interaction changes none of the three, so the constraint structure is the free scalar's. The interaction's only structural addition is a density-dependent mass: the term $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$ carries no derivative and so contributes nothing to the momentum conjugate to the field. Not claimed: that the action is integrable, that its solutions are global, or that its energy is bounded below — those are properties of the potential and belong to a different analysis.

### 4. The density-dependent mass, and the dispersion shift

The quartic term adds no force of a new kind; it changes the mass a mode carries by an amount proportional to the density that mode itself contributes. For a plane wave $\tilde\Xi=\tilde\Xi_0\exp(-i(\omega r_t^{\prime}/c-2\pi\vec\nu_\Phi\cdot\vec r))$ of constant amplitude and $N=\operatorname{Sc}(\tilde\Xi_0^{*}\tilde\Xi_0)$, the equation reads $(\frac{\omega^{2}}{c^{2}}-\nu_\Phi^{2})\tilde\Xi_0=(\nu_m^{2}+\varpi_{\mathrm{cpl}}N)\tilde\Xi_0$, so the dispersion is $\omega^{2}=c^{2}(4\pi^{2}\nu_\Phi^{2}+4\pi^{2}\nu_m^{2}+\varpi_{\mathrm{cpl}}N)$ and the mass squared is $\nu_m^{2}+\varpi_{\mathrm{cpl}}N$. For $\varpi_{\mathrm{cpl}}>0$ the shift is positive and a denser wave is stiffer; for $\varpi_{\mathrm{cpl}}<0$ it is negative and a sufficiently dense wave has negative effective mass squared, so the constant-amplitude solution becomes unstable, the threshold being $4\pi^{2}\nu_m^{2}+\varpi_{\mathrm{cpl}}N=0$. The claim forbids describing the interaction as a potential energy between particles: there are no particles here, only one field.

### 5. The currents, the stress, and what the principle adds

The current is the free one exactly, $j_\imath=2\operatorname{Im}\operatorname{Sc}[\tilde\Xi^{*}\partial_\imath\tilde\Xi]$, with the same sign convention and no contribution from the interaction, which carries no derivative; its conservation on solutions holds because the right side $\varpi_{\mathrm{cpl}}N\tilde\Xi$ transforms as the free term does. The stress gains one term, $T_{00}=\sum_\imath\lvert\partial_\imath\tilde\Xi\rvert^{2}+4\pi^{2}\nu_m^{2}N+\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$, so for $\varpi_{\mathrm{cpl}}>0$ every term is positive and the energy is bounded below by zero. The charge, the integral of $j_{r_t^{\prime}}$, keeps the sign of the phase's orientation as in the free case; the interaction changes neither the charge nor its sign. What the principle adds is one exact nonlinear equation with an exact current and an exact stress and the identification of the nonlinearity as a density-dependent mass; what it relabels are the free theory's structures, unchanged; what it does not reach is a scattering amplitude, which needs asymptotic states, an $S$-matrix, a perturbative expansion and a renormalisation of $\varpi_{\mathrm{cpl}}$, none of which this family has.

## Five-Sentence Summary

1. The interacting scalar action is the free Klein–Gordon action plus the central quartic term $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$ with $N=\operatorname{Sc}(\tilde\Xi^{*}\tilde\Xi)$.
2. Its variation gives the exact semilinear equation $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=\varpi_{\mathrm{cpl}}N\tilde\Xi$, with the free boundary term.
3. The interaction adds no constraint, because it carries no derivative and leaves one function, one second-order equation and an invertible momentum.
4. Its only structural effect is a density-dependent mass, shifting the mass squared to $\nu_m^{2}+\varpi_{\mathrm{cpl}}N$ and the dispersion to $\omega^{2}=c^{2}(4\pi^{2}\nu_\Phi^{2}+4\pi^{2}\nu_m^{2}+\varpi_{\mathrm{cpl}}N)$.
5. The current and symmetry are the free ones, the energy gains $+\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$ and is bounded below for $\varpi_{\mathrm{cpl}}>0$, and no scattering theory is constructed.

## One-Sentence Version

The smallest non-quadratic scalar action — the free one plus $-\frac{\varpi_{\mathrm{cpl}}}{4}N^{2}$ — produces an exact nonlinear equation whose entire content is a mass squared shifted by the field's own density, with the free current, free symmetry and free constraint structure untouched.

## What This Simplification Omits

- The detailed sign conventions of the free action, the full derivation of the boundary term, the discussion of the constrained members of the family, the notation table and the further-reading list.

Kept: the claim; the symbol list; the action with its three checked properties; the variation and the equation; the constraint count; the dispersion shift with the stability threshold; and the current, stress and the adds/relabels/does-not-reach statement.
