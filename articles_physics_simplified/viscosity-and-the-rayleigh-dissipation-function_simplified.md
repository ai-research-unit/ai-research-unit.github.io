# __Viscosity and the Rayleigh Dissipation Function (simplified)__

----> <a href="../articles_physics/viscosity-and-the-rayleigh-dissipation-function.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Viscosity removes no datum — the barotropic fluid still has its four — but it removes the phase: the viscous force is not the variation of a functional, because the dissipation it produces has a fixed sign and no action built from the flow alone can carry a fixed-sign term, so the energy falls at the rate $\mathrm{d}E/\mathrm{d}t'=-2\int F_{\mathrm{rlh}}$ and the linear equivalent that does exist, Hopf–Cole into the heat equation, is a diffusion and not a wave.

**Symbols:** $S_{ij}=\frac12(\partial_iv_j+\partial_jv_i)$ the strain rate, $\vec v$ velocity, $\vec\nabla_\Phi$ the material gradient; $\sigma_{ij}$ the stress, $p_{\mathrm{th}}$ pressure, $\digamma_{\mathrm{vis}}$ shear viscosity, $\zeta_{\mathrm{blk}}$ bulk viscosity, $\delta_{ij}$ the Kronecker delta; $\rho_{\mathrm{mass}}$ mass density, $\digamma_{\mathrm{kin}}=\digamma_{\mathrm{vis}}/\rho_{\mathrm{mass}}$ the kinematic viscosity; $F_{\mathrm{rlh}}$ the Rayleigh dissipation function; $E$ energy, $s_{\mathrm{spc}}$ specific entropy, $s_{\mathrm{ent}}$ entropy density, $T$ temperature, $t'$ time; $\mathrm{Lag}$ the Lagrangian, $q_i$ coordinates, $F$ a Rayleigh function; $u$ a one-dimensional velocity, $x$ the coordinate, $Ξ_{\mathrm{wfn}}$ the Hopf–Cole potential; $k$ wavenumber, $\omega$ frequency, $c$ wave speed, $\tau_{\mathrm{dmp}}$ a relaxation time.

## The Load-Bearing Ideas

### 1. The Newtonian stress and the equation of motion

The strain rate is the symmetric part of the velocity gradient, $S_{ij}=\frac12(\partial_iv_j+\partial_jv_i)$, with trace $\delta_{ij}S_{ij}=\vec\nabla_\Phi\cdot\vec v$; the stress is $\sigma_{ij}=-p_{\mathrm{th}}\delta_{ij}+2\digamma_{\mathrm{vis}}S_{ij}+\zeta_{\mathrm{blk}}\delta_{ij}\vec\nabla_\Phi\cdot\vec v$, with $\digamma_{\mathrm{vis}}$ the shear viscosity and $\zeta_{\mathrm{blk}}$ the bulk viscosity. Its three parts have different status: the pressure is a datum fixed by the law of state, the shear term is what makes a fluid stick to a wall, and the bulk term resists compression. The equation of motion is the stress's divergence: $\partial_{t'}\vec v+(\vec v\cdot\nabla)\vec v=-\frac{1}{\rho_{\mathrm{mass}}}\vec\nabla_\Phi p_{\mathrm{th}}+\frac{1}{\rho_{\mathrm{mass}}}\partial_j\sigma_{\mathrm{vsc},ij}+\vec f_{\mathrm{ext}}$ with $\sigma_{\mathrm{vsc},ij}=2\digamma_{\mathrm{vis}}S_{ij}+\zeta_{\mathrm{blk}}\delta_{ij}\vec\nabla_\Phi\cdot\vec v$; for constant $\digamma_{\mathrm{vis}}$ and incompressible flow this is $\digamma_{\mathrm{kin}}\Delta_\Phi\vec v$ with $\digamma_{\mathrm{kin}}=\digamma_{\mathrm{vis}}/\rho_{\mathrm{mass}}$, giving Navier–Stokes.

### 2. The dissipation function, exact and non-negative

Define $F_{\mathrm{rlh}}=\digamma_{\mathrm{vis}}S_{ij}S_{ij}+\frac12\zeta_{\mathrm{blk}}(\vec\nabla_\Phi\cdot\vec v)^{2}$, the continuum Rayleigh dissipation function; then $\sigma_{\mathrm{vsc},ij}\partial_jv_i=2F_{\mathrm{rlh}}$ by expansion, the shear part contributing $2\digamma_{\mathrm{vis}}S_{ij}S_{ij}$ because $\sum_{ij}(\partial_jv_i)S_{ij}=\sum_{ij}S_{ij}S_{ij}$, and the bulk part $\zeta_{\mathrm{blk}}(\vec\nabla_\Phi\cdot\vec v)^{2}$. The energy of an isolated viscous flow decreases: with no external force and no boundary flux, $\mathrm{d}E/\mathrm{d}t'=-2\int F_{\mathrm{rlh}}\,\mathrm{d}^{3}r\leq0$, equality only at rest, since $F_{\mathrm{rlh}}$ is a sum of squares vanishing exactly when strain rate and divergence vanish together. The same quantity is entropy production: with no heat conduction, $\rho_{\mathrm{mass}}T\,\mathrm{d}s_{\mathrm{spc}}/\mathrm{d}t'=2F_{\mathrm{rlh}}$, hence $\partial_{t'}s_{\mathrm{ent}}+\vec\nabla_\Phi\cdot(s_{\mathrm{ent}}\vec v)=\frac{2F_{\mathrm{rlh}}}{T}\geq0$ — the sign of the second law, and a fixed-sign term cannot be the variation of a functional even in the velocities.

### 3. Why there is no action

Rayleigh's device inserts the force rather than deriving it: it keeps the equations in Lagrangian form by putting the viscous force on the right, $\frac{\mathrm{d}}{\mathrm{d}t'}\frac{\partial\mathrm{Lag}}{\partial(\mathrm{d}q_i/\mathrm{d}t')}-\frac{\partial\mathrm{Lag}}{\partial q_i}=-\frac{\partial F}{\partial(\mathrm{d}q_i/\mathrm{d}t')}$, at the cost that the force is added by hand, energy stops being conserved and the formalism's symmetry content is spent. Variational formulations exist — doubling variables, an auxiliary field, a dissipation functional — and all reproduce the viscous equations at a price: the action is not the flow's. The cleanest statement is time reversal: the viscous term is odd under $t'\mapsto-t'$ and has a fixed sign, whereas an action built from the flow alone is even in the time derivatives. So viscosity removes the phase and not a datum: the four data of the barotropic fluid are untouched and the count is unchanged, but the object whose gradient would be the velocity — the phase that exists when the flow extremises an action — is gone.

### 4. The one-dimensional exception: Burgers to heat

In one dimension the obstruction is removable and the result is linear: Burgers' equation $\partial_{t'}u+u\,\partial_xu=\digamma_{\mathrm{kin}}\partial_{xx}u$ (one-dimensional Navier–Stokes with no pressure) is carried by the Hopf–Cole transformation $u=-2\digamma_{\mathrm{kin}}\partial_x\lnΞ_{\mathrm{wfn}}$ into the heat equation $\partial_{t'}Ξ_{\mathrm{wfn}}=\digamma_{\mathrm{kin}}\partial_{xx}Ξ_{\mathrm{wfn}}$, exact for every positive $\digamma_{\mathrm{kin}}$. On the heat kernel $Ξ_{\mathrm{wfn}}=(t')^{-1/2}\exp(-x^{2}/(4\digamma_{\mathrm{kin}}t'))$ this gives $u=x/t'$, which solves Burgers with no pressure since $\partial_{t'}u=-x/t'^{2}$, $u\partial_xu=x/t'^{2}$ and $\digamma_{\mathrm{kin}}\partial_{xx}u=0$ — the inviscid rarefaction in similarity form. In three dimensions the transformation survives only for potential flow, $\vec v=-2\digamma_{\mathrm{kin}}\vec\nabla_\Phi\lnΞ_{\mathrm{wfn}}$ with $Ξ_{\mathrm{wfn}}$ solving $\partial_{t'}Ξ_{\mathrm{wfn}}=\digamma_{\mathrm{kin}}\Delta_\PhiΞ_{\mathrm{wfn}}$.

### 5. Why the heat equation is not a wave equation

The dispersion relation decides: a heat mode $\exp(i(kx-\omega t'))$ has $-i\omega=-\digamma_{\mathrm{kin}}k^{2}$, so $\omega=-i\digamma_{\mathrm{kin}}k^{2}$, purely imaginary, decaying at a rate proportional to $k^{2}$ and not oscillating; a wave mode has $\omega=\pm ck$, real, oscillating and not decaying, so no heat solution interferes. The kernels agree: the heat kernel is positive everywhere for $t'>0$, so a disturbance is felt everywhere immediately with decaying amplitude, while a wave kernel is supported on the cone. The heat equation is the overdamped limit of the damped wave equation $\partial_{t'}^{2}u+\frac{1}{\tau_{\mathrm{dmp}}}\partial_{t'}u=c^{2}\Delta_\Phi u$: for disturbances slow on $\tau_{\mathrm{dmp}}$ the second derivative is negligible and the equation closes to a diffusion, while the damped wave's frequencies $\omega=-i/(2\tau_{\mathrm{dmp}})\pm\sqrt{c^{2}k^{2}-1/(4\tau_{\mathrm{dmp}}^{2})}$ oscillate while they decay. So the exception confirms the thesis: the linear equivalent exists and is a diffusion, the overdamped face of a damped wave equation, and what viscosity removes is the sustained oscillation.

## What the Article Does Not Claim

It does not claim no variational principle exists for a viscous fluid: several do, at the named price. It does not claim the Hopf–Cole transformation works for a general three-dimensional flow: it works for potential flow and not for a rotational one. It does not claim viscosity is the only source of dissipation: heat conduction also produces entropy, and the entropy balance assumes it away. It does not claim viscosity removes a datum: the count is unchanged. It does not claim the absence of an action is a proven necessity rather than the programme's reading: the parity argument is exact, but that parity is what an oscillatory reading requires is an interpretation, and calling the heat equation "not a wave equation" is a definition resting on the imaginary spectrum and the cone-supported kernel.

## Five-Sentence Summary

1. The Newtonian stress is symmetric and linear in the strain rate, with pressure, shear and bulk parts of different status.
2. Its work rate is twice the Rayleigh dissipation function, so an isolated viscous flow's energy falls and its entropy production is $2F_{\mathrm{rlh}}/T\geq0$.
3. No action can carry that fixed-sign term, because it is odd under time reversal, so viscosity removes the phase and no datum.
4. In one dimension the Hopf–Cole transformation carries Burgers' equation exactly into the linear heat equation, and in three dimensions only for potential flow.
5. The heat equation is not a wave equation: its frequency is imaginary and its kernel is not cone-supported, being the overdamped limit of a damped wave equation — and what that costs is causality, an infinite signal speed, the fault being the instantaneity and not the sign: a relaxation time in the stress makes the fluxes inertial and restores a front speed, $\sqrt{\digamma_{\mathrm{kin}}/\tau}$, bounded by $c$ when $\digamma_{\mathrm{kin}}\le\tau c^{2}$.

## One-Sentence Version

Viscosity removes no datum but removes the phase, because its dissipation has a fixed sign that no action of the flow can carry, and its one linear equivalent — Hopf–Cole into the heat equation — is a diffusion, the overdamped face of a damped wave equation.

## What This Simplification Omits

- The component expansion of $\sigma_{\mathrm{vsc},ij}\partial_jv_i=2F_{\mathrm{rlh}}$; the full variational-formulation catalogue; the three-dimensional Hopf–Cole detail; the notation table and further reading; the summary's restatement.

Kept: the claim; the symbol list; the stress and equation of motion; the dissipation function, energy decay and entropy production; the no-action parity argument; the Burgers/heat transformation with the $u=x/t'$ check; the dispersion and kernel comparison and the overdamped limit; every non-claim.
