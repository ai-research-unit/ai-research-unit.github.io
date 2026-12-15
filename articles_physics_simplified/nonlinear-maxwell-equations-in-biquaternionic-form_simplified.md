# __Nonlinear Maxwell Equations in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/nonlinear-maxwell-equations-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Kotkovskiy's nonlinear system follows correctly from the single principle that the energy–momentum flow of a free field is conserved — $\mathrm{Re}\{F^*DF\}=0$ — and it embeds Maxwell's equations as a special case, but the embedding runs one way only: the system is four equations for six field components, so two directions of the field's time derivative are free at every point, it fixes no dispersion relation, and three of the paper's printed statements are wrong.

**Symbols:** $F=\vec E+i\vec H$ the field biquaternion (a pair $(s,\vec q)$ with $s\in\mathbb{C}$, $\vec q\in\mathbb{C}^3$), $F^*$ its conjugate; $D=(\partial/\partial r_t^{\prime},\vec\nabla_\Phi)$ the gradient biquaternion, $DF$ its left product with $F$; $(F^*DF)$ the quadratic form, real-valued; $e_t=\vec\nabla_\Phi\cdot\vec E$, $g_0=\vec\nabla_\Phi\cdot\vec H$, $\vec J_0=\partial\vec E/\partial r_t^{\prime}-\vec\nabla_\Phi\times\vec H$, $\vec I_0=\partial\vec H/\partial r_t^{\prime}+\vec\nabla_\Phi\times\vec E$ the four regular currents; $W=\frac12(E^2+H^2)$ the energy density, $\vec S=\vec E\times\vec H$ the Umov–Poynting vector, $\sigma_{\alpha\beta}=E_\alpha E_\beta+H_\alpha H_\beta-\frac12\delta_{\alpha\beta}(E^2+H^2)$ the stress, $T_{\alpha\beta}=-\sigma_{\alpha\beta}$ the elastic part; $\theta_{\mathrm{pwp}}=\omega r_t^{\prime}-2\pi\vec\nu_\Phi\cdot\vec r$ the plane-wave angle; $\Omega=\vec\nabla_\Phi\times\vec S$ the twist; $f$, $\theta_{\mathrm{pha}}$ the flat normal field's amplitude and phase; $\alpha$ the Coulomb strength, $e$ the charge.


**Charge convention in the quoted source.** The paper writes $e=4\pi\alpha$ with the rationalized coupling; the corpus uses the unrationalized charge $e$ with $e^{2}=\alpha_u=1/861.023$ (Coulomb potential $e/r$, force $e_1e_2/r^{2}$) and writes the rationalized fine-structure constant as $2\pi\alpha_u=1/137.036$. The paper's formulas below are quoted in the source's convention.


## The Load-Bearing Ideas

### 1. One principle, one quadratic form, four equations

The paper's axiom is that the energy–momentum of a free field is conserved in space-time: the flux of $\Sigma$ across any closed three-dimensional hypersurface vanishes. The biquaternionic Ostrogradsky–Gauss formula turns that integral into a volume integral of $(F^*DF)=2\mathrm{Re}\{F^*DF\}$, so the vanishing for every four-volume gives point by point $(F^*DF)=0$ and $\mathrm{Re}\{F^*DF\}=0$. That is the whole derivation, and it expands into four equations which, with $W=\frac12(E^2+H^2)$, $\vec S=\vec E\times\vec H$ and $\sigma_{\alpha\beta}=E_\alpha E_\beta+H_\alpha H_\beta-\frac12\delta_{\alpha\beta}(E^2+H^2)$, read as the energy balance $\partial W/\partial r_t^{\prime}+\vec\nabla_\Phi\cdot\vec S=0$ and the momentum balance $\partial\vec S/\partial r_t^{\prime}+\vec\nabla_\Phi W=Q$. The sign of the elastic part matters: with $T_{\alpha\beta}=-\sigma_{\alpha\beta}$ the divergence identity closes; the printed forms agree with the identity to the floating-point floor.

### 2. Maxwell is embedded, but the embedding does not reverse

Maxwell's equations with electric and magnetic sources are exactly the vanishing of the four regular currents, $e_t=g_0=0$ and $\vec J_0=\vec I_0=0$; the nonlinear system is $\mathrm{Re}\{F^*J\}=0$ with $J=(e_t+ig_0,\vec J_0+i\vec I_0)$, so every Maxwell field is a solution exactly, with residual $0$. The converse fails, and the counting says why: the six real quantities $\partial\vec E/\partial r_t^{\prime}$ and $\partial\vec H/\partial r_t^{\prime}$ enter the four equations linearly, and the coefficient matrix has rank $4$ of $6$ — two free directions at every point. Hence the system fixes no dispersion relation, and every constant-amplitude plane wave $F=\vec A\exp(i\theta_{\mathrm{pwp}})$ with any real $(\omega,\vec\nu_\Phi)$ is a solution, to $5.3\times10^{-15}$, with $99$ of $100$ samplings non-null. Superposition fails, as it must for a nonlinear equation: over $100$ random sums the residual was non-zero in all cases — though a sum of two Maxwell plane waves is a solution, trivially, because it is itself a Maxwell field. So the abstract's claim that the principle "presupposes more general nonlinear equations" is true in one direction only.

### 3. The associated-field theorem is the strongest positive result

If $F_0$ is any solution of the linear Maxwell system and $f(r_t^{\prime},\vec r)=\exp(i\theta_{\mathrm{pwp}})$ is the phase factor of a plane wave, then $F=F_0f$ solves the nonlinear system; the paper calls $F$ the field associated with $F_0$. The step is $DF=(F_0\cdot\nabla f,\,F_0\partial f/\partial r_t^{\prime}-iF_0\times\nabla f)$, and the equations then hold because $\frac12F\cdot F^*$, $\frac i2F\times F^*$ and $(F_0\vec\nu_1)F_0^*+(F_0^*\vec\nu_1)F_0$ are real; it holds for a non-constant $F_0$ as well, to $9.9\times10^{-16}$. Its consequence is large: with $F_0$ constant it gives every constant-amplitude plane wave, and with the Coulomb field it gives the central-symmetric solution $F=\frac{\alpha\vec r}{r^3}\exp(i\theta_{\mathrm{pha}}(r_t^{\prime}))$ — the Coulomb field with a running phase — which solves the equation to $1.2\times10^{-12}$ for any phase function of time alone, an arbitrary nonlinear phase giving $1.7\times10^{-13}$. Applying the gradient in the rest frame gives $J_1=\vec\nabla_\Phi\cdot\frac{\alpha\vec r}{r^3}=4\pi\alpha\delta(\vec r)$, so comparing with the singular current $e\gamma(1,\vec v)\delta(\vec r-\vec r_1)=e\cosh\theta_{\mathrm{rap}}(1,\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})\delta(\vec r-\vec r_1)$ gives $e=4\pi\alpha$: the charge the singularity carries as a source coincides with the charge it carries as a test particle.

### 4. Three printed defects, each verified

First, the continuity relation: the printed first line $\partial e_t/\partial r_t^{\prime}+\vec\nabla_\Phi\cdot\vec J_0=0$ is wrong; the true identity is $\partial e_t/\partial r_t^{\prime}-\vec\nabla_\Phi\cdot\vec J_0=0$, and the printed sum equals twice $\partial(\vec\nabla_\Phi\cdot\vec E)/\partial r_t^{\prime}$, which was $4.9$ at worst over $100$ random samplings and is generically nonzero; the second line, $\partial g_0/\partial r_t^{\prime}-\vec\nabla_\Phi\cdot\vec I_0=0$, is correct. Second, the closed form of the flat normal field: from $\vec E=(\vec a\cos\theta_{\mathrm{pha}}+\vec b\sin\theta_{\mathrm{pha}})f$, $\vec H=(\vec a\sin\theta_{\mathrm{pha}}-\vec b\cos\theta_{\mathrm{pha}})f$ one gets $F=f\exp(i\theta_{\mathrm{pha}})(\vec a-i\vec b)$, not the printed $(\vec a\exp(i\theta_{\mathrm{pha}})+\vec b\exp(-i\theta_{\mathrm{pha}}))f$; the two agree only at $\theta_{\mathrm{pha}}=\pi/4$, and the discrepancy was $2.6$ at worst over $100$ random phases. Third, the dichotomy "a Maxwell normal plane field has no twist" is false: with $\vec a=\vec e_x$, $\vec b=\vec e_y$, $f=(1+r_t^{\prime}+r_z)\exp(r_x)$ and $\theta_{\mathrm{pha}}=-r_y$ the field satisfies all four Maxwell equations to $0$, is a flat normal null field with $|\vec E|=|\vec H|$, $\vec E\cdot\vec H=0$ and $F^2=0$, and has $\Omega=(0,\,2f\partial f/\partial r_x,\,0)=(0,\,2(1+r_t^{\prime}+r_z)\exp(2r_x),\,0)$, verified to $1.4\times10^{-14}$ and nonzero wherever $r_t^{\prime}+r_z\neq-1$. The correct statement is a pair of conditions: for the flat normal field the Maxwell equations hold if and only if $\partial f/\partial r_t^{\prime}=\partial f/\partial n$, $\partial\theta_{\mathrm{pha}}/\partial n=0$, $\partial f/\partial a=-f\partial\theta_{\mathrm{pha}}/\partial b$ and $\partial f/\partial b=f\partial\theta_{\mathrm{pha}}/\partial a$ — one fixing propagation along the normal, the other a Cauchy–Riemann pair for $\ln f$ and $\theta_{\mathrm{pha}}$ in the plane, solvable precisely when $\ln f$ is planar-harmonic. Both pairs can hold at once, which is why the counterexample exists.

### 5. What the verification established

| item | result |
| --- | --- |
| product law and basis dictionary ($\vec e_{\imath,\text{source}}=i\vec e_{\imath,\text{corpus}}$) | exact, with the printed $s_2\vec q_y$ forced to $s_2\vec q_x$ by associativity |
| the four equations in all their forms against $\mathrm{Re}\{F^*DF\}=0$ | $1.8$–$3.6\times10^{-15}$ |
| Maxwell implies the system | exactly $0$ |
| rank of the system in $(\partial\vec E/\partial r_t^{\prime},\partial\vec H/\partial r_t^{\prime})$ | $4$ of $6$, two free directions everywhere |
| Lorentz covariance of the quadratic form under $F_{\mathrm{tr}}=\bar UFU$ | $2.0\times10^{-14}$, with exactly four of the $64$ conjugation placements closing |
| $\frac12FF^*dZ$ and $\frac12F^*F\,dZ$ covariant | fail, by $8.8\times10^{1}$ and $3.7\times10^{2}$ — the paper's uniqueness claim holds in this sense |

The article records an external paper: it does not adopt the nonlinear equation as a corpus formulation, and it does not displace the corpus's $\tilde\nabla_\Phi\tilde F=-Z\tilde J_\Phi$, because the derived system is strictly weaker than Maxwell's equations. The Appendix's completeness proof of the uniqueness statement was not reproduced; the candidate and its covariant behaviour were verified directly, the completeness claim was not.

## What the Article Does Not Claim

- It does not adopt the nonlinear equation as a corpus formulation.
- It does not displace the corpus's Maxwell equation.
- It does not endorse the particle programme.
- It does not develop the backwards-time reading.

## Five-Sentence Summary

1. The paper derives its system from one principle — conservation of the field's energy–momentum flow — which becomes $\mathrm{Re}\{F^*DF\}=0$ and expands into four equations.
2. Maxwell's equations are the vanishing of the four regular currents, so every Maxwell field solves the system exactly, but the system has rank $4$ of $6$ and two free directions at every point.
3. Consequently there is no dispersion relation, every constant-amplitude plane wave is a solution, and superposition fails.
4. The associated-field theorem is correct: any Maxwell field times a plane phase solves the system, which yields the Coulomb field with a running phase and the source's charge relation $e=4\pi\alpha$ (quoted source convention; the corpus value is $e^{2}=\alpha_u$, equivalent to $e=\sqrt{\alpha_u}$).
5. Three printed statements fail — the first continuity line's sign, the closed form of the flat normal field, and the claim that Maxwell normal fields have no twist, for which an explicit counterexample with non-zero twist exists.

## One-Sentence Version

Kotkovskiy's nonlinear system follows correctly from the conservation of the energy–momentum flow and contains Maxwell's equations, but it is weaker than Maxwell — two of six derivative directions free, no dispersion relation, all plane waves admitted — and three of its printed claims, including a sign in the continuity relation and the impossibility of twist in a Maxwell normal field, are false.

## What This Simplification Omits

- The basis dictionary and Lorentz-action details, the singular-current and Lorentz-force section, the coherent-field discussion, the running-wave and vortex interpretation of the twist, the remaining verification rows, and the notation table.

Kept: the claim; the symbol list; the conservation principle with the quadratic form and both balance equations including the stress sign; the Maxwell embedding, the rank count, the plane-wave and superposition results; the associated-field theorem with its residual figures, the Coulomb wave and $e=4\pi\alpha$; all three defects with their numbers and the correct flat-normal conditions; the verification table; and the boundary that the equation is not adopted as a corpus formulation.
