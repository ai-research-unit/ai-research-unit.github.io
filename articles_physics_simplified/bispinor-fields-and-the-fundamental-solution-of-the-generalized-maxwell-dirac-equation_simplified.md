# __Bispinor Fields and the Fundamental Solution of the Generalized Maxwell–Dirac Equation (simplified)__

----> <a href="../articles_physics/bispinor-fields-and-the-fundamental-solution-of-the-generalized-maxwell-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the shifted operator factors as a conjugation of the wave operator, $-\Box_\Phi+m^{2}+2m\partial/\partial\tau=\exp(-m\tau)(-\Box_\Phi)\exp(+m\tau)$, the fundamental solution of the programme's generalized Maxwell–Dirac equation is $\exp(-m\tau)$ times the massless wave kernel — light-cone sharp — and the same construction gives bispinors of a scalar potential whose dispersion is exactly linear, $\omega=\rho\pm|\vec\zeta|$, with an amplitude that is a multiple of the corpus's Hermitian idempotent.

**Symbols:** $\tilde\nabla_\Phi$ the corpus gradient, $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r_t^{\prime 2}$ the corpus d'Alembertian; the bigradients $\vec\nabla_{+}=i\tilde\nabla_\Phi$ and $\vec\nabla_{-}=i(\tilde\nabla_\Phi)^{\natural}$ with $\partial/\partial\tau=\partial/\partial r_t^{\prime}$, so $\vec\nabla_{-}\vec\nabla_{+}=-\Box_\Phi$; $m$ the programme's mass, $\kappa$ the corpus's central shift with $\kappa=-im$, $\rho$ a real shift, $B,F$ the bispinor and source, $G$ the source term; $\tilde\Xi_m$ the fundamental solution, $R=|r_x\vec e_x+r_y\vec e_y+r_z\vec e_z|$, $\mathrm H_{\mathrm{hvs}}$ the step, $\delta$ the delta; $\nu_{\mathrm{hel}}$ the Helmholtz wave number with $2\pi\nu_{\mathrm{hel}}=i\omega-m$; $\vec\zeta$ the plane-wave vector, $\vec u_\zeta=\vec\zeta/|\vec\zeta|$, $\omega$ the frequency; $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\frac12(e_t\pm i\vec u)$ the rank-one Hermitian idempotent, $\natural$ the norm pairing $\langle\tilde Q\rangle_\natural=\sum_\imath Q_\imath^{2}$; $a$ the kernel's mixing constant, $B_0$ a homogeneous first-order solution, $\xi$ the Helmholtz kernel, $\theta_{\mathrm{mat}}=\omega_n\tau$ the Matsubara angle.

## The Load-Bearing Ideas

### 1. The conventions, and where the programme and the corpus part

In the source's notation $\vec\nabla_{+}=\partial/\partial\tau+i\vec\nabla_\Phi=i\tilde\nabla_\Phi$ and $\vec\nabla_{-}=\partial/\partial\tau-i\vec\nabla_\Phi=i(\tilde\nabla_\Phi)^{\natural}$, so the source's wave operator is minus the corpus's d'Alembertian, $\vec\nabla_{-}\vec\nabla_{+}=\vec\nabla_{+}\vec\nabla_{-}=-\Box_\Phi$, and its mass $m$ relates to the corpus's shift by $\kappa=-im$ — the source's operator differs in sign from the corpus's. The corpus's own Dirac pair is chirality off-diagonal, $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$, and squares to $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi_{R,L}=0$ with no first-order term, because the mass enters once on each side. The source's shifted operator squares differently: $(\vec\nabla_{-}+m)(\vec\nabla_{+}+m)=-\Box_\Phi+m^{2}+2m\partial/\partial\tau=(\partial/\partial\tau+m)^{2}-\Delta_\Phi$, and in the imaginary case $m=i\rho$ it is $-\Box_\Phi-\rho^{2}+2i\rho\partial/\partial\tau$. That is the KGFSh operator, and the sign difference is where the two programmes part.

### 2. The kernel is the wave kernel with an exponential weight

The engine is the conjugation identity $-\Box_\Phi+m^{2}+2m\partial/\partial\tau=\exp(-m\tau)(-\Box_\Phi)\exp(+m\tau)$, verified on a test field, so every solution of the homogeneous scalar equation is an exponentially weighted wave: $(-\Box_\Phi+m^{2}+2m\partial/\partial\tau)u=0$ exactly when $u=\exp(-m\tau)v$ with $-\Box_\Phi v=0$. For real $m$ the weight is a genuine exponential in $\tau$; for the corpus's real $\kappa=\rho$, that is the source's imaginary $m=i\rho$, it is a phase. Transforming in $\tau$ with $\omega$ conjugate and $2\pi\nu_{\mathrm{hel}}=i\omega-m$ gives $\{\Delta_\Phi-4\pi^{2}\nu_{\mathrm{hel}}^{2}\}\mathcal F_\tau[\tilde\Xi_m]+\delta(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)=0$, whose fundamental solution is $\frac{1}{4\pi R}(a\exp(-2\pi\nu_{\mathrm{hel}}R)+(1-a)\exp(2\pi\nu_{\mathrm{hel}}R))$, and the inverse transform fixes the support: $\tilde\Xi_m=\frac{\exp(-m\tau)}{4\pi R}[a\mathrm H_{\mathrm{hvs}}(\tau)\delta(\tau-R)+(1-a)\mathrm H_{\mathrm{hvs}}(-\tau)\delta(\tau+R)]+\tilde\Xi_m^{0}$. Two corrections follow from the derivation: the two light-cone terms carry the common factor $\exp(-m\tau)$ and not $\exp(-mR)$ — they agree on the retarded cone, which is why the retarded formula is right — and the retarded member is $\tilde\Xi_m=\frac{\exp(-mR)}{4\pi R}\delta(\tau-R)$, that is $\exp(-m\tau)$ times the massless retarded kernel $G_{\mathrm{ret}}=\frac{1}{4\pi R}\delta(\tau-R)$. The sharp, light-cone-supported kernel is the analytic gain: the corpus's massive scalar operator behaves differently, and the shifted kernel is $\tilde\Xi_m=\exp(-m\tau)G_{\mathrm{ret}}$ precisely because a kernel is a solution for the shifted operator exactly when $\exp(m\tau)G$ is one for the wave operator.

### 3. The general solution, and what $B_0$ is

For $(\vec\nabla_{+}+m)B=F$ the solution is $B=B_0+(\vec\nabla_{-}+m)(F*\tilde\Xi_m)$, with $B_0$ any solution of the first-order homogeneous equation $(\vec\nabla_{+}+m)B_0=0$ or its companion $(\vec\nabla_{-}+m)B_0=0$ — not of the KGFSh equation whose kernel is being used. The first-order kernel is not small, and $B_0$ must not be read as its zero: the class question below concerns the scalar equation, not the first-order one.

### 4. Bispinors of a scalar field, and the linear dispersion

The bispinors are generated by the monogenic completion $\tilde\Xi_\rho=(\vec\nabla_{-}+i\rho)\tilde\Xi_\rho$ with $(\vec\nabla_{+}+i\rho)\tilde\Xi_\rho=0$ whenever $(-\Box_\Phi-\rho^{2}+2i\rho\partial/\partial\tau)\tilde\Xi_\rho=0$, verified on the plane-wave family. The plane waves are $\tilde\Xi_{\vec\zeta,\pm}=\exp(i(\vec\zeta\cdot(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)-(\rho\pm|\vec\zeta|)\tau))$, so the dispersion is exact and linear, $\omega=\rho\pm|\vec\zeta|$ — checked against its alternative at the difference-scheme floor, while the relativistic form fails.

| branch | $\omega$ | group velocity | phase velocity |
| --- | --- | --- | --- |
| upper | $\rho+\lvert\vec\zeta\rvert$ | exactly $1$ in units of $c$ | $1+\rho/\lvert\vec\zeta\rvert$, superluminal |
| lower | $\rho-\lvert\vec\zeta\rvert$ | exactly $1$ in units of $c$ | $1-\rho/\lvert\vec\zeta\rvert$, subluminal |
| at $\lvert\vec\zeta\rvert=\rho$ | $2\rho$ and $0$ | — | the second is a static spatial pattern |

Nothing in this family transports a signal faster than the massless speed, since the group velocity is exactly $1$ on both branches at every wave number, while the phase velocity is not. The source reads the same formulas as a shifted cone, which the d'Alembertian article already verified: the symbol varies over a cone whose apex is displaced, not over the corpus's mass shell.

### 5. The null amplitude is the corpus's idempotent

Applying the bigradient to a plane wave gives, branch by branch, $(\vec\nabla_{+}+i\rho)\tilde\Xi_{\vec\zeta}^{+}=-|\vec\zeta|(i+\vec u_\zeta)\tilde\Xi_{\vec\zeta}^{+}$ and its three companions, and the null amplitude is $S_{\pm,\vec\zeta}=\frac12(i+\vec u_\zeta)\tilde\Xi_{\vec\zeta,\pm}$ with $\frac12(i+\vec u_\zeta)=i\tilde\Pi_{\mathrm{id},2}(\vec u_\zeta)$, the corpus's rank-one Hermitian idempotent, the pure state of the informational sector. Three properties follow exactly: the harmonic bispinor lies in the Peirce carrier, a minimal left ideal, since $S=i\tilde\Pi_{\mathrm{id},2}\tilde\Xi$ and the phase is central; the amplitude is in the material sector, $\tilde\Pi_{\mathrm{id},2}^{*}=\tilde\Pi_{\mathrm{id},2}$; and the harmonic bispinor is $N$-degenerate. One normalisation needs correcting: the pseudonorm $0$ is exact, while the norm is $1/\sqrt2$ with the source's printed factor, not $1$, and the unit-norm null representative is $\sqrt2$ times the printed one. The stationary family has the same structure, with $B=B(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)\exp(-i\theta_{\mathrm{mat}})$, $\theta_{\mathrm{mat}}=\omega_n\tau$ and real $\omega_n=2\pi n/\mathcal B$, the amplitude again a multiple of $\tilde\Pi_{\mathrm{id},2}$.

### 6. What is established and what is corrected

Established by recomputation: the composition lemma and the shifted square; the exponential-substitution identity, hence the sharp kernel; the general solution with $B_0$ in the first-order kernel; the monogenic completion and the exact plane-wave family with unit group velocity; the nullity of the harmonic amplitude and its identification with $i\tilde\Pi_{\mathrm{id},2}$; and the stationary route with the Helmholtz kernel $\xi$ and the same null amplitude. Corrected: Theorem 5, that for $\operatorname{Re}m\neq0$ the homogeneous equation has only the zero solution for $\tau\ge0$, is false as a statement about all solutions, since $u=\exp(-m\tau)v$ with any wave $v$ is a counterexample — the true statement is about tempered solutions; the two normalisation slips stand as stated; and the matrix section proves less than it appears to, because $D_j^{2}=I$ and the anticommutation of the three spacelike matrices is the regular representation of $ie_j$, not a Clifford algebra of spacetime, the fourth matrix $D^{0}=I$ commuting with everything so the source's index identity is about each matrix with itself. Nothing physical is derived: the equation is chosen, $\rho$ is free and fixed nowhere, and the dispersion is a shifted cone rather than the corpus's mass shell.

## Five-Sentence Summary

1. The source's bigradients are the corpus gradient times $i$ and its conjugate, so its wave operator is minus the d'Alembertian and its mass is $\kappa=-im$.
2. The shifted square carries a first-order term, and the conjugation identity turns its kernel into $\exp(-m\tau)$ times the massless kernel, light-cone sharp, with $\exp(-mR)/(4\pi R)\delta(\tau-R)$ the retarded member.
3. The inhomogeneous solution is $B=B_0+(\vec\nabla_{-}+m)(F*\tilde\Xi_m)$ with $B_0$ in the first-order kernel, not the scalar one.
4. The bispinors of a scalar potential obey the exact linear dispersion $\omega=\rho\pm|\vec\zeta|$ with unit group velocity and phase velocity $1\pm\rho/|\vec\zeta|$, and their amplitude is $\frac12(i+\vec u_\zeta)=i\tilde\Pi_{\mathrm{id},2}$, with norm $1/\sqrt2$ rather than $1$.
5. Theorem 5 fails as stated for the counterexample $u=\exp(-m\tau)v$, the matrix section only exhibits the regular representation, and no physics or mass value is derived.

## One-Sentence Version

The shifted operator's exponential conjugation makes the generalized Maxwell–Dirac kernel a weighted massless light-cone kernel, and the same algebra produces bispinors with linear dispersion $\omega=\rho\pm|\vec\zeta|$ whose null amplitude is the corpus's idempotent — all of it exact, and none of it a derivation of physics.

## What This Simplification Omits

- The explicit $4\times4$ matrices, the source's Fourier derivation in full, the Kirchhoff comparison, the open questions and the notation table.

Kept: the claim; the symbol list; the two conventions and where they part; the conjugation identity, the transform, the kernel display and its two corrections; the general solution with $B_0$'s warning; the dispersion with the branch table and its three velocity facts; the idempotent identification with its three properties and the norm correction; and the established/corrected ledger with Theorem 5 and the matrix section.
