# __The Lagrangian and the Proca Equation in Momentum Space (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-proca-equation-in-momentum-space.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** At a mode the Proca action is one quadratic form in the four amplitudes, $\mathcal{Q}(A)=\frac12([kA]^2-(k^2-4\pi^2\nu_m^2)A\cdot A)$ with $[kA]=2\pi\nu_t^{\prime}a_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec a$, so the variational principle becomes linear algebra: stationarity is the symbol equation, the Lorenz constraint is the vanishing of the coefficient along the wave number — $\frac12\nu_m^2|A|^2$, the same number at every frequency — and the constraint is a redundancy, not a broken symmetry.

**Symbols:** $k$ the four-wave-number; $k^2=4\pi^2\nu_t^{\prime2}-4\pi^2\nu_\Phi^2$; $2\pi\nu_t^{\prime}=\omega$; $\nu_m=m$ the mass wave number; $A$ the amplitude with components $a_t^{\prime}$ and $\vec a$; $[kA]$ the scalar contraction; $\mathcal{Q}$ the mode form; $\mathcal{S}$ the symbol; $\digamma_{\mathrm{amp}}$ a longitudinal amplitude scale.

## The Load-Bearing Ideas

### 1. The licence, and the one identity the transform adds

Replacing every derivative by its multiplier and every field by its transform, the density's transform is supported on the difference of the two wave numbers, so at a mode $S=\int\frac{d^4k}{(2\pi)^4}\mathcal{Q}(A)$ with $\mathcal{Q}$ as above.

The identity worth having: the action at a fixed frequency is the quadratic form whose kernel is the symbol, which turns the variational principle into linear algebra and the equation into a null space. The licence is constant coefficients: a mode is defined only where the coefficients are constant, so no statement here can see a boundary condition, a topological charge or a spatially varying coefficient.

### 2. Varying at a mode has no boundary term

$\delta\mathcal{Q}=\mathrm{Sc}[\delta X^*\mathcal{S}(\omega,2\pi\vec\nu_\Phi)X]$ with no integration by parts, no surface term and no boundary condition, because a boundary term appears only when a derivative is varied and here none is. Vanishing for every $\delta X^*$ forces the bracket to vanish, by the same positivity argument as in the element article — choose $\delta X^*$ equal to the bracket and the scalar part becomes a sum of squared moduli — giving the symbol equation $\mathcal{S}X=0$.

The passage from the action to the equation is one line and exact: the fixed-frequency action's stationarity and the symbol equation are the same statement, verified by the gradient of the form, $-\digamma_{\mathrm{frm}}\sigma A$, to $2.1\times10^{-11}$ on a random amplitude at $2\pi\nu_t^{\prime}=1.2$.

### 3. Zero, pole and degeneracy are one locus

The transverse coefficient is $-\frac12(k^2-4\pi^2\nu_m^2)A\cdot A$, so the form is degenerate on the Lorenz plane precisely at $k^2=4\pi^2\nu_m^2$ — the same surface as the form companion's $\det\sigma=0$ and as the propagator's denominator. Writing $N(k)=k^2-4\pi^2\nu_m^2$: the variational output is $N=0$, the symbol is $N$ times a projector, and the propagator is $1/N$ — the action's vanishing selects the support, the symbol's singularity gives the pole, the form's degeneracy says the amplitude is unconstrained there.

Unlike the Dirac case, where the second variation is one central scalar and the zero is a number's vanishing, here the second variation is a matrix with two distinct eigenvalues, so the degeneracy is partial: rank one on the shell. And the pole's residue is the transverse projector, supported on the Lorenz plane and vanishing along the wave number — which is why the longitudinal mode contributes nothing to the residue.

### 4. The Legendre transform reports, and does not produce, the constraint

The mode form is quadratic in the frequency, so the transform inverts in general; but the mass term removes one degree of freedom, and the direction it removes is the one where the transform's derivative does not depend on the frequency. The two roots of the quadratic are the two mass-shell branches, differing by the sign of the frequency — not two particles but the same form read at $\pm\omega$, with the density's sign distinguishing them.

On the longitudinal direction the form reduces to $\frac12\nu_m^2(A\cdot A)$ and the frequency has dropped out, so the derivative there is the mass and not the frequency, and the transform returns the coefficient $\nu_m^2$ and no branch. What the transform does not do is produce the constraint: the constraint is already in the form, and the transform only reports it as a coefficient that does not move. And the transform is taken before the equation is imposed — on shell the form vanishes and the transform of the on-shell form is zero on both branches and on the longitudinal direction alike, so the article does not take it.

### 5. The constraint is a coefficient vanishing

The directional derivative along the wave number is $\sum_{\imath}\frac{\partial\mathcal{Q}}{\partial A_{\imath}}2\pi\nu_{\imath}=[kA]k^2-(k^2-4\pi^2\nu_m^2)(A\cdot k)=4\pi^2\nu_m^2[kA]$, because $A\cdot k=[kA]$ and the two $k^2$ terms cancel — so the derivative along $\nu_{\imath}$ is the mass times the Lorenz form, and stationarity in every direction gives $\nu_m^2[kA]=0$, the parent's $\nu_m^2S=0$ in plane-wave form.

At $\nu_m=0$ the form is $\frac12([kA]^2-k^2A\cdot A)$, whose longitudinal coefficient is zero identically, so the variation along $\nu_{\imath}$ produces no condition and the amplitude along it is free — that freedom is the redundancy, and a quadratic form with a null direction does not select one. The parent's statement that $S=0$ can be reached by a local transformation is the statement that the null direction can be removed by a choice.

The temporal coefficient contains no $\omega^2$: $\frac{\partial^2\mathcal{Q}}{\partial A_0^2}=\frac12(2\pi\nu_t^{\prime2}-k^2+4\pi^2\nu_m^2)=\frac12(2\pi\vec\nu_\Phi^2+4\pi^2\nu_m^2)$, while $\frac{\partial^2\mathcal{Q}}{\partial A_{\imath}^2}=\frac12(\kappa_{\imath}^2+k^2-4\pi^2\nu_m^2)$ carries the frequency — and measured at $2\pi\nu_m=0.7$ and $2\pi\vec\nu_\Phi=(0.3,0.2,0.1)$, the temporal coefficient is $0.315000000$ at $2\pi\nu_t^{\prime}=0.5$, $1.2$ and $2.0$ alike.

A coefficient with no $\omega^2$ is a constraint: the Hessian's temporal entry is a number, so the equation for $A_0$ is algebraic in the frequency and can be solved and substituted — the parent's primary constraint. No amount of minimal coupling can put an $\omega^2$ on $A_0$, because $F_{0k}=\partial_0A_{\imath}-\partial_{\imath} A_0$ contains no $\partial_0A_0$; the three spatial coefficients move because they are the propagating ones.

### 6. The longitudinal coefficient is the mass alone, and the trace is the mass

Put $A\parallel\nu_{\imath}$, so $A=\digamma_{\mathrm{amp}}2\pi\nu_{\imath}$ and $[kA]=\digamma_{\mathrm{amp}}k^2$: then $\mathcal{Q}(\digamma_{\mathrm{amp}}k)=\frac12\digamma_{\mathrm{amp}}^2 4\pi^2\nu_m^2k^2=\frac12 4\pi^2\nu_m^2(A\cdot A)$, the $k^4$ cancelling — the statement that the field term does not act along the wave number.

| $\nu_m$ | $2\pi\nu_t^{\prime}=0.5$ | $2\pi\nu_t^{\prime}=1.2$ | $2\pi\nu_t^{\prime}=2.0$ | $\frac12\nu_m^2\lvert A\cdot A\rvert$ |
|---|---|---|---|---|
| $0.7$ | $+0.245000000$ | $+0.245000000$ | $+0.245000000$ | $+0.245000000$ |
| $0.3$ | $+0.045000000$ | $+0.045000000$ | $+0.045000000$ | $+0.045000000$ |
| $0$ | $0$ | $0$ | $0$ | $0$ |

Nine entries, three frequencies, one column: the value does not depend on $\nu_t^{\prime}$ at all, and no other coefficient of the form is constant in that way. The transverse coefficient is the contrast — on the Lorenz plane $\mathcal{Q}=-\frac12(k^2-4\pi^2\nu_m^2)A\cdot A$, which moves with $k^2$ — so the form is one constant direction and three moving ones, which is the count of degrees of freedom.

A coefficient proportional to the mass is the mass: the variation along $\nu_{\imath}$ vanishes for every $\digamma_{\mathrm{amp}}$ when $\nu_m=0$. And $\mathrm{tr}\,\sigma=4(k^2-4\pi^2\nu_m^2)-k^2=3k^2-16\pi^2\nu_m^2$, which at $k^2=4\pi^2\nu_m^2$ is $-\nu_m^2$ exactly — on the mass shell the symbol's trace is the mass and nothing else, independent of wave vector, frequency and direction.

The trace does not vanish anywhere physical: $\mathrm{tr}\,\sigma=0$ requires $k^2=\frac43 4\pi^2\nu_m^2$, which is not the mass shell, so the massive vector field's symbol is never traceless — the parent's conformal non-invariance is the same fact. For the currents: no phase symmetry means no conserved charge, and what survives the transform is energy–momentum, the symbol acting as the energy per mode — the same quadratic form read twice, with the mass fixing the longitudinal energy and leaving the transverse modes their Maxwell dispersion.

## Five-Sentence Summary

1. At a mode the action is a quadratic form whose kernel is the symbol, so variation with no boundary term gives the symbol equation exactly, verified to $2.1\times10^{-11}$.
2. Zero of the form, pole of the propagator and degeneracy of the amplitude are one locus, $k^2=4\pi^2\nu_m^2$, where the form degenerates partially and the residue is the transverse projector.
3. The Legendre transform reports the constraint rather than producing it, returning the coefficient $\nu_m^2$ along the longitudinal direction where the frequency has dropped out.
4. The Lorenz condition is the vanishing of the coefficient along the wave number — $4\pi^2\nu_m^2[kA]=0$ — and the temporal coefficient $\frac12(\vec\nu_\Phi^2+\nu_m^2)$ has no $\omega^2$, which is the primary constraint.
5. The longitudinal coefficient is $\frac12 4\pi^2\nu_m^2|A\cdot A|$, constant at $0.245000000$ across three frequencies for $\nu_m=0.7$, and the symbol's trace on shell is $-\nu_m^2$, so the massive vector field is never traceless.

## One-Sentence Version

In momentum space the Proca variational principle is the vanishing of a quadratic form whose kernel is the symbol, and its coefficient structure is the physics: one constant longitudinal direction worth $\frac12\nu_m^2|A|^2$, three frequency-carrying transverse ones, and a temporal coefficient with no $\omega^2$ that is the primary constraint.

## What This Simplification Omits

- The conventions recap in full, the derivation of the mode form's support, the detailed projector algebra of the residue, the full Legendre-transform discussion of density per mode, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the mode form and its identity; the constant-coefficient licence; the variation with no boundary term and the positivity argument; the $2.1\times10^{-11}$ gradient check; the zero-pole-degeneracy locus with the rank-one remark and the projector residue; the Legendre transform's two branches, its longitudinal behaviour and its two limitations; the directional derivative and $\nu_m^2[kA]=0$; the massless redundancy; the temporal and spatial second derivatives with the $0.315000000$ value at three frequencies; the minimal-coupling remark; the longitudinal computation and its table; the transverse contrast; the trace $3k^2-16\pi^2\nu_m^2$ with $-\nu_m^2$ on shell and the $\frac43$ condition for vanishing; and the current discussion.
