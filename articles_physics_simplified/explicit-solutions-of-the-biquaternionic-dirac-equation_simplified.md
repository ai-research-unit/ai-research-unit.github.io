# __Explicit Solutions of the Biquaternionic Dirac Equation (simplified)__

----> <a href="../articles_physics/explicit-solutions-of-the-biquaternionic-dirac-equation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternionic Dirac pair is solved by a plane wave whose gradient becomes left multiplication by $2\pi i\tilde\Upsilon_\Phi$, so the massless member reduces to $\tilde\Upsilon_\Phi\tilde\Xi_0=0$ — a nonzero polarization exists only for a null wave biquaternion — and the massive member requires the shell condition $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2$, that is $\nu_t^{\prime2}=\|\vec\nu_\Phi\|^2+\nu_m^2$.

**Symbols:** $\tilde\Xi=\tilde\Xi_L+\tilde\Xi_R$ one element of $\mathbb{B}$; $\tilde\Xi_0$ the constant polarization biquaternion; $\tilde\Upsilon_\Phi=\tilde P_\Phi=2\pi i\nu_t^{\prime}e_t+\vec e_xk_1+\vec e_yk_2+\vec e_zk_3$ the wave biquaternion with $2\pi\nu_t^{\prime}=\omega$; $\tilde R_\Phi=e_t(ir_t^{\prime})+\vec e_xr_x+\vec e_yr_y+\vec e_zr_z$ the position; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $\nu_m=m$; $\kappa$ the shift; $\langle\cdot\rangle_\natural$ the quaternion norm; $u$ a scalar potential; $\zeta$ a scalar phase function.

## The Load-Bearing Ideas

### 1. Massless plane waves: the polarization is annihilated by the wave biquaternion

$\tilde\Xi(\tilde R_\Phi)=\tilde\Xi_0\exp(i\,\mathrm{Sc}(\tilde\Upsilon_\Phi\tilde R_\Phi^{\natural}))=\tilde\Xi_0\exp(i(2\pi\vec\nu_\Phi\cdot\vec r-2\pi\nu_t^{\prime}r_t^{\prime}))$ solves the massless member written $R$, because $\tilde\nabla_\Phi\tilde\Xi=2\pi i\tilde\Upsilon_\Phi\tilde\Xi$ and the equation $\tilde\nabla_\Phi\tilde\Xi=0$ becomes $\tilde\Upsilon_\Phi\tilde\Xi_0=0$.

Nonzero solutions exist only when $\tilde\Upsilon_\Phi$ is a zero divisor, that is null: $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=\tilde P_\Phi\tilde P_\Phi^{\natural}/(h^2/4\pi^2)=0$ — the light cone. The kernel has complex dimension two, and the basis operator acts on it with the two eigenvalues $+1$ and $-1$, one state each.

### 2. Massive plane waves: the shell condition

The same single central-phase wave with $\tilde\Xi_0=\tilde\Xi_{0,L}+\tilde\Xi_{0,R}$ solves the pair, the gradient acting as left multiplication by $2\pi i\tilde\Upsilon_\Phi$ and its conjugate by $2\pi i\tilde\Upsilon_\Phi^{\natural}$, so $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L}$ and $2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R}$.

Eliminating $\tilde\Xi_{0,L}$ gives $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,R}=-\nu_m^2\tilde\Xi_{0,R}$, so a nonzero solution requires $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^2$, that is $-\nu_t^{\prime2}+\|\vec\nu_\Phi\|^2=-\nu_m^2$, the standard relation $\nu_t^{\prime2}=\|\vec\nu_\Phi\|^2+\nu_m^2$ with $E=\frac{1}{2\pi}\,2\pi\nu_t^{\prime}$.

### 3. The field as the shifted gradient of a scalar potential

With the shifted gradient $\tilde\nabla_\Phi+\kappa$, $(\tilde\nabla_\Phi+\kappa)((\tilde\nabla_\Phi)^{\natural}+\kappa)=\Box_\Phi-2i\kappa e_t\partial/\partial r_t^{\prime}+\kappa^2$, because the spatial parts cancel in the sum $\tilde\nabla_\Phi+(\tilde\nabla_\Phi)^{\natural}=-2ie_t\partial/\partial r_t^{\prime}$. So a scalar solution of that operator produces a field of the algebra: $(\Box_\Phi-2i\kappa e_t\partial/\partial r_t^{\prime}+\kappa^2)u=0$ implies $(\tilde\nabla_\Phi+\kappa)(((\tilde\nabla_\Phi)^{\natural}+\kappa)u)=0$ — one element built from another by differentiation, with no column and no second carrier. At $\kappa=0$ this is the completion $\tilde\Xi\mapsto(\tilde\nabla_\Phi)^{\natural}\tilde\Xi$.

Why the elementary field is null: for the plane-wave potential $\xi_{\mathrm{scl}}=\exp(-i\theta_{\mathrm{pwp}})$ the field is $((\tilde\nabla_\Phi)^{\natural}+\kappa)\xi_{\mathrm{scl}}=((\kappa-\omega)e_t-2\pi i\nu_x\vec e_x-2\pi i\nu_y\vec e_y-2\pi i\nu_z\vec e_z)\xi_{\mathrm{scl}}$, whose quaternion norm is the shifted symbol $(\omega-\kappa)^2-\|2\pi\vec\nu_\Phi\|^2$. The norm vanishes exactly when the potential solves the shifted scalar equation, so the field is a zero divisor on the shifted cone, as the massless plane-wave fields are on the light cone.

The completion is exhaustive and the mass takes the place of the shift: in the massive pair $\tilde\Xi_L=\frac{1}{\nu_m}\tilde\nabla_\Phi\tilde\Xi_R$ and $\tilde\Xi_R=\frac{1}{\nu_m}(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L$, so a free Dirac field carries nothing that one part does not already carry, and the consistency of the pair is the Klein–Gordon equation $\Box_\Phi\tilde\Xi_R=4\pi^2\nu_m^2\tilde\Xi_R$.

The potential is defined only up to a constrained shift: $u\mapsto((\tilde\nabla_\Phi)^{\natural}+\kappa)u$ is not injective, since any $u'$ with $((\tilde\nabla_\Phi)^{\natural}+\kappa)u'=0$ leaves the field unchanged, and such $u'$ come from the scalars — every $u\mapsto u+(\tilde\nabla_\Phi+\kappa)\zeta$ with $(\Box_\Phi-2i\kappa e_t\partial/\partial r_t^{\prime}+\kappa^2)\zeta=0$ leaves the field unchanged, checked on both branches of the shifted cone. The phase function is constrained by the scalar equation, which separates this freedom from a local phase: no arbitrary function, no connection, no curvature.

### 4. Spherical and cylindrical solutions by completion

Spherical solutions are built by the completion of scalar harmonic functions, but the construction is more involved than for Maxwell, because $\tilde\nabla_\Phi^2=\partial^2/\partial R_t^2-\Delta_\Phi+2\frac{\partial}{\partial R_t}\vec\nabla_\Phi$ has a non-vanishing first-order cross term, so $\tilde\nabla_\Phi^2\neq\Box_\Phi$. It is the conjugate gradient that squares to the d'Alembertian, $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Box_\Phi$, so the completion operator is $(\tilde\nabla_\Phi)^{\natural}$: if $\Box_\Phi\tilde\Xi=0$ then $\tilde\nabla_\Phi((\tilde\nabla_\Phi)^{\natural}\tilde\Xi)=\Box_\Phi\tilde\Xi=0$, a solution of the massless equation. Hence the massless spherical solutions are the completed spherical harmonics and form a basis of the solution space; the massive case combines the completed harmonics with the mass shell. The spherical solutions describe the angular-momentum states of a relativistic fermion, with $(n,\ell,m)$ the radial, orbital and magnetic quantum numbers; the cylindrical ones are constructed the same way from cylindrical harmonics and describe waveguide modes, with the transverse-electric and transverse-magnetic modes corresponding to the two spin states.

## Five-Sentence Summary

1. A plane wave turns $\tilde\nabla_\Phi$ into left multiplication by $2\pi i\tilde\Upsilon_\Phi$, so the massless member is $\tilde\Upsilon_\Phi\tilde\Xi_0=0$, solvable only for a null wave biquaternion.
2. Its kernel has complex dimension two, carrying the two eigenvalues $+1$ and $-1$ of the basis operator.
3. The massive wave requires the shell condition $\nu_t^{\prime2}=\|\vec\nu_\Phi\|^2+\nu_m^2$, obtained by eliminating one chiral value.
4. A scalar potential produces a Dirac field through the shifted conjugate gradient, and the field's quaternion norm is the shifted symbol, vanishing on the shifted cone.
5. The completion is exhaustive — the second half is $\frac{1}{\nu_m}$ times the gradient of the first — the potential's freedom is constrained by a scalar equation, and spherical and cylindrical solutions come from completed harmonics.

## One-Sentence Version

The biquaternionic Dirac equation is solved exactly by plane waves whose polarization is annihilated by a null wave biquaternion in the massless case and which obey $\nu_t^{\prime2}=\|\vec\nu_\Phi\|^2+\nu_m^2$ in the massive case, while all other solutions come from completing scalar potentials through the shifted conjugate gradient.

## What This Simplification Omits

- The introduction's framing and the order of presentation, the derivation of the massless kernel's dimension, the details of the massive elimination beyond the quoted result, the spherical and cylindrical constructions beyond the summary, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the massless plane-wave solution with its exponent; the gradient action; the polarization equation; the nullness condition with the wave-vector norm expression; the kernel dimension two and the two eigenvalues; the massive ansatz and the two coefficient equations; the shell condition in both forms with $E$; the shifted-gradient product with $-2i\kappa e_t\partial_{r_t^{\prime}}$; the scalar-to-field implication; the $\kappa=0$ completion; the plane-wave potential's field and its norm as the shifted symbol; the zero-divisor-on-the-shifted-cone statement; the exhaustive completion with $\frac{1}{\nu_m}$; the Klein–Gordon consistency; the constrained shift with the $\zeta$ condition and the both-branches check; the constrained-phase distinction; the $\tilde\nabla_\Phi^2$ cross term and $\tilde\nabla_\Phi^2\neq\Box_\Phi$; the conjugate completion; the basis of completed harmonics; the $(n,\ell,m)$ reading; and the cylindrical and TE/TM readings.
