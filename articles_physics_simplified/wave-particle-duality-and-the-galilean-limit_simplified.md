# __Wave–Particle Duality and the Galilean Limit: Why the Schrödinger Symbol Is Affine (simplified)__

----> <a href="../articles_physics/wave-particle-duality-and-the-galilean-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The Galilean limit does not approximate a solution; it truncates the degree of the symbol in the energy wave number, and the residue is affine — $\sigma_{\mathrm s}(\nu_{\mathrm s},\vec\nu_\Phi)=\nu_{\mathrm s}-\frac{\nu_\Phi^{2}}{2\nu_m}$, one term of degree one and one of degree two with a non-vanishing offset — because the Galilei boost law carries a quadratic term $\frac12\nu_m\lvert\vec\beta_b\rvert^{2}$ in the boost velocity, which no linear symbol can absorb; that same truncation fixes one integer appearing three times (the order in the energy, the sheets of the zero set, the initial data) and destroys the graded rank that carried the relativistic polarisation count.

**Symbols:** $\sigma_{\mathcal P}=\nu_t^{\prime\,2}-\nu_\Phi^{2}-\nu_m^{2}$ the Klein–Gordon symbol, $\sigma_{\mathrm s}$ the Schrödinger symbol; $\nu_t^{\prime}$ the energy wave number, $\nu_m=\frac{mc}{h}$ the mass wave number with $m$ the mass and $h$ the action quantum, $\vec\nu_\Phi$ the momentum wave number with $\nu_\Phi=\lvert\vec\nu_\Phi\rvert$; $\nu_{\mathrm s}:=\frac{E-mc^{2}}{hc}=\nu_t^{\prime}-\nu_m$ the energy above rest; $\mathcal P$ the second-order operator, $\mathcal S=\frac{1}{i}\frac{\partial}{\partial r_t^{\prime}}-2\pi\nu_m+\frac{1}{4\pi\nu_m}\Delta_\Phi$ the Schrödinger operator with $\Delta_\Phi=\vec\nabla_\Phi^{2}$, $\mathcal R$ the residue with symbol $\nu_{\mathrm s}^{2}$; $\theta_{\mathrm{rst}}=2\pi\nu_mr_t^{\prime}$ the rest-clock angle; $\vec v_b=c\vec\beta_b$ the boost velocity, $\gamma$ the Lorentz factor; $\lambda_m=1/\nu_m$ the mass length; $\mathbb B\tilde\Pi_{\mathrm{id}}\cong\mathbb C^{2}$ the module, $L_{\sigma_{\mathrm s}}$ left multiplication by the symbol, $\dim\ker$ and $\dim\operatorname{coker}$ its kernel and cokernel; $\tilde\Upsilon_\Phi$, $\tilde J_\Phi$ the wave-number and current elements, $\rho$, $\vec J$ the density and current, $\operatorname{Sc}$ the scalar part, ${}^{\natural}$ the quaternion conjugation.

## The Load-Bearing Ideas

### 1. The rest clock and the affine variable

Writing $\nu_t^{\prime}=\nu_m+\nu_{\mathrm s}$ and substituting gives $\sigma_{\mathcal P}=(\nu_m+\nu_{\mathrm s})^{2}-\nu_\Phi^{2}-\nu_m^{2}=2\nu_m\nu_{\mathrm s}+\nu_{\mathrm s}^{2}-\nu_\Phi^{2}=2\nu_m(\nu_{\mathrm s}-\nu_\Phi^{2}/(2\nu_m))+\nu_{\mathrm s}^{2}$, so with $\sigma_{\mathrm s}=\nu_{\mathrm s}-\frac{\nu_\Phi^{2}}{2\nu_m}$ the identity reads $\sigma_{\mathcal P}=2\nu_m\sigma_{\mathrm s}+\nu_{\mathrm s}^{2}$. Both sides have constant coefficients, so the identity is also one of operators, $\mathcal P=2\nu_m\mathcal S+\mathcal R$, where $\mathcal S\chi=0$ is the free Schrödinger equation for the envelope after the rest clock $e^{-i\theta_{\mathrm{rst}}}$ has been divided out, with $\theta_{\mathrm{rst}}=2\pi\nu_mr_t^{\prime}$ a real angle. The residue is $\nu_{\mathrm s}^{2}$ and nothing else; the relative size of the dropped term is $\frac{\nu_{\mathrm s}^{2}}{2\nu_m\nu_{\mathrm s}}=\frac{\nu_{\mathrm s}}{2\nu_m}=\frac{\gamma-1}{2}$, which is $\frac{\beta^{2}}{4}$ at leading order — at $\beta=0.01$ the exact value is $2.5002\times10^{-5}$ against $\beta^{2}/4=2.5000\times10^{-5}$. Setting $\sigma_{\mathrm s}=0$ gives $\nu_{\mathrm s}=\frac{\nu_\Phi^{2}}{2\nu_m}$, a single sheet opening along the energy variable; $\sigma_{\mathrm s}$ is not even in $\nu_{\mathrm s}$, so it is the zero set of no homogeneous polynomial.

### 2. Affine means affine: two degrees, and the boost's quadratic term

Under $\nu_{\mathrm s}\to\digamma_{\mathrm{scl}}\nu_{\mathrm s}$ and $\vec\nu_\Phi\to\digamma_{\mathrm{scl}}\vec\nu_\Phi$ the symbol carries two different degrees, one and two, so no single degree exists and the offset does not vanish at the origin of $\nu_{\mathrm s}$ — which is where a linear symbol would vanish and where the Schrödinger symbol must not. With boost velocity $\vec v_b=c\vec\beta_b$ the wave numbers transform as $\vec\nu_\Phi\to\vec\nu_\Phi-\nu_m\vec\beta_b$ and $\nu_{\mathrm s}\to\nu_{\mathrm s}-\vec\nu_\Phi\cdot\vec\beta_b+\frac12\nu_m\lvert\vec\beta_b\rvert^{2}$: the third term is the one that matters, because the energy above rest does not transform linearly. The symbol is invariant exactly, since the square's cross term $-2\nu_m\vec\nu_\Phi\cdot\vec\beta_b$ divided by $2\nu_m$ cancels the linear term and the boost's square $\nu_m^{2}\beta_b^{2}$ divided by $2\nu_m$ cancels the quadratic one. The most general symbol $\sigma=a\nu_{\mathrm s}+c\nu_\Phi^{2}+d$ invariant under that law is $\sigma=c(\nu_{\mathrm s}-\frac{\nu_\Phi^{2}}{2\nu_m})+d$, a two-parameter family: the constant $d$ is untouched by the boost and is a constant potential, and fixing the zero of the energy so that $d=0$ — what the rest clock does — leaves the line spanned by $\sigma_{\mathrm s}$.

### 3. The mass is the cocycle

The locking constant $a=-2c\nu_m$ and the boost law's quadratic term both carry $\nu_m$, and they must: the one makes the symbol invariant and the other is what the invariance has to absorb. In the Poincaré algebra the mass is a Casimir built from the generators; in the Galilei algebra it is not in the algebra at all but a central charge of the extension — the boost's cocycle — and that is a different mathematical object, not a different name for the same one. The cocycle is also a length: $\nu_m=1/\lambda_m$, so the coefficient $-2c\nu_m$ is $-2c/\lambda_m$.

### 4. The count the degree fixes

One integer appears three times: a polynomial of degree $n$ in $\nu_{\mathrm s}$ has $n$ roots, so the zero set has $n$ sheets over the momentum; an equation of order $n$ in $\partial/\partial r_t^{\prime}$ needs $n$ initial data. For the relativistic symbol it is two, twice over; the exact roots are $\nu_{\mathrm s,\pm}=-\nu_m\pm\sqrt{\nu_m^{2}+\nu_\Phi^{2}}$, separated by $2\sqrt{\nu_m^{2}+\nu_\Phi^{2}}$, which tends to $2\nu_m$ as the momentum vanishes and grows from there and never vanishes. Expanding the positive root gives $\nu_{\mathrm s,+}=\nu_\Phi^{2}/(2\nu_m)-\nu_\Phi^{4}/(8\nu_m^{3})+\cdots$, the affine relation plus a quartic error; the retained term is $2\nu_m\nu_{\mathrm s}$ against a dropped $\nu_{\mathrm s}^{2}$, whose ratio $\nu_{\mathrm s}/(2\nu_m)$ is small exactly where $\lvert\nu_{\mathrm s}\rvert\ll2\nu_m$. The missing datum is the negative-frequency amplitude: not set to zero by hand at the end, but with no room in the equation, because the degree is one.

### 5. The rank the degree does not fix

| frequency point | rank of $L_{\sigma_{\mathrm s}}$ | $\dim\ker$ | $\dim\operatorname{coker}$ |
| --- | --- | --- | --- |
| off the paraboloid, $\nu_{\mathrm s}\ne\nu_\Phi^{2}/(2\nu_m)$ | 2 | 0 | 0 |
| on the paraboloid, $\nu_{\mathrm s}=\nu_\Phi^{2}/(2\nu_m)$ | 0 | 2 | 2 |

Left multiplication by the scalar symbol is invertible exactly when $\sigma_{\mathrm s}\ne0$, and then it has the module's dimension; on the paraboloid it is zero. Relativistically the rank went from three to two across the light cone and the cokernel from one to two, and that step was the whole content of the count of degrees of freedom; here the rank is all-or-nothing, so there is no step. Hence the polarisation count changes its origin: relativistically it is a rank computed from the symbol, non-relativistically it is a dimension presupposed by the module; when the two happen to be equal they look like the same count and they are not. Rank plus cokernel still equals the module's dimension at every point, as rank plus cokernel equalled four earlier; only the total changed.

### 6. The same shift, and the condition on the source

Since $\operatorname{Sc}(\tilde\Upsilon_\Phi^{\natural}\tilde J_\Phi)=\vec\nu_\Phi\cdot\vec J-\nu_t^{\prime}c\rho$, the condition is $\vec\nu_\Phi\cdot\vec J=\nu_t^{\prime}c\rho$, homogeneous of degree one in the wave numbers with no offset and no mass. Substituting $\nu_t^{\prime}=\nu_m+\nu_{\mathrm s}$ gives $\vec\nu_\Phi\cdot\vec J=\nu_mc\rho+\nu_{\mathrm s}c\rho$, and the second term is not an offset in the condition but the rest frequency of the field the current belongs to, since $\rho$ and $\vec J$ are bilinear and a phase cancels between them. So the condition stays homogeneous in either variable while the symbol does not: a quadratic form plus a constant becomes a linear term plus a quadratic one. The condition on the source is the cokernel read through the scalar pairing; on the light cone the cokernel had two members, one conservation and one selection, and the non-relativistic equation has no light cone to be on.

## Five-Sentence Summary

1. Writing the energy wave number as its rest value plus an excess turns the Klein–Gordon symbol into $2\nu_m\sigma_{\mathrm s}+\nu_{\mathrm s}^{2}$, so the Schrödinger symbol is one degree-one term and one degree-two term with a non-vanishing offset.
2. The Galilei boost law's quadratic term in the boost velocity forces exactly that affine shape, and the most general invariant symbol of the stated degrees is the two-parameter family $c\sigma_{\mathrm s}+d$.
3. The mass appears both as the locking constant and as the boost's cocycle, which in the Galilei algebra is a central charge rather than a Casimir.
4. The degree fixes one integer three times — sheets, order in time, initial data — with the two roots separated by $2\sqrt{\nu_m^{2}+\nu_\Phi^{2}}$ and the truncation error $\frac{\beta^{2}}{4}$ at $\beta=0.01$.
5. The scalar symbol has no graded rank, so the polarisation count becomes a module dimension rather than a rank, while the source's condition stays homogeneous in either variable.

## One-Sentence Version

The Galilean limit truncates the Klein–Gordon symbol's degree in the energy, and the affine residue — one degree-one term, one degree-two term, a non-vanishing offset — is exactly what the Galilei boost's quadratic term demands and what costs the second sheet, the second initial datum and the graded rank.

## What This Simplification Omits

- The relation to the companion articles on the Fourier transform and on the count of degrees of freedom; the discussion of why no element has the affine property for a norm; the operator's two orders; the full rank-and-cokernel budget argument; the section on what the limit costs beyond the four losses named above; the limits-of-validity discussion ($\lvert\nu_{\mathrm s}\rvert\ll2\nu_m$, not $c\to\infty$); the notation table and the further-reading list.

Kept: the claim; the symbol list; the rest-clock derivation with the $2.5002\times10^{-5}$ versus $2.5000\times10^{-5}$ check; the affine shape and the exact boost invariance with the two-parameter family; the mass as cocycle; the three-named integer with the root separation and the quartic correction; the rank table and the changed origin of the polarisation count; and the source condition with its homogeneity.
