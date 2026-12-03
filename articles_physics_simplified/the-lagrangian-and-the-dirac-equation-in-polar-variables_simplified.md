# __The Lagrangian and the Dirac Equation in Polar Variables (simplified)__

----> <a href="../articles_physics/the-lagrangian-and-the-dirac-equation-in-polar-variables.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the complete polar word $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ into the Dirac action adds nothing and drops nothing — the eight parameters are coordinates on the carrier — and two things come out: a kinetic term in closed form, $\frac{h}{2\pi}c\,\varrho^2(\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$, which settles a momentum table with three vanishing momenta (four constraints); and a mass term that vanishes identically on the frame's parts unless the bilinear carries a fixed unit direction that reverses the value.

**Symbols:** $\varrho>0$ the scale; $\theta_{\mathrm{pha}}$ the phase; $\theta_{\mathrm{rpd}}\ge0$ the rapidity with $\tilde U_{\Psi,\mathrm b}=\exp(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b})$; $\tilde u_{\mathrm r}$ the rotor with angle $\theta_{\mathrm{axr}}\in[0,2\pi]$; $\Pi_\pm=\frac12(e_t\pm i\vec e_z)$ the idempotents, with $\Pi_\pm^2=\Pi_\pm$, $\Pi_+\Pi_-=0$, $\Pi_\pm^{*}=\Pi_\pm$, $\Pi_\pm^{\natural}=\Pi_\mp$; $\vec\omega_{\mathrm r}=\tilde u_{\mathrm r}^{-1}\dot{\tilde u}_{\mathrm r}$ the rotor's body angular velocity; $\hat n_{\mathrm{rot}}=\tilde u_{\mathrm r}^{-1}\vec u_{\mathrm b}\tilde u_{\mathrm r}$ the boost axis in the body frame; $\gamma=\cosh\theta_{\mathrm{rpd}}$; $\nu_m=mc/h$; $\mathcal V$ the reduced mass potential; $\vec v$ a fixed unit direction; $A_x$ the one-form; $U$ the potential; $\Omega=dA$.

## The Load-Bearing Ideas

### 1. The word is a bijection, so the substitution is free

The element action is $S=\frac{hc}{4\pi}\int d^4\varrho\,\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\nabla_\Phi^{\natural}\tilde\Xi_L+\tilde\Xi_R^{*}\tilde\nabla_\Phi\tilde\Xi_R-2\pi\nu_m(\tilde\Xi_L^{*}\tilde\Xi_R+\tilde\Xi_R^{*}\tilde\Xi_L)]$, and the word is a bijection from eight parameters onto the invertibles of $\mathbb{B}$. Two exact identities carry the substitution: the star conjugation fixes the idempotents, so $\tilde\Xi_{L,R}^{*}=\Pi_\pm\tilde\Xi^{*}$ and the kinetic terms can be written with the field on the right; and in the homogeneous setting, with $\partial_\imath=0$, both $\tilde\nabla_\Phi$ and $(\tilde\nabla_\Phi)^{\natural}$ reduce to $-i\partial_{r_t^{\prime}}$.

So $\mathrm{Sc}[\tilde\Xi_{L,R}^{*}\dot{\tilde\Xi}_{L,R}]=\mathrm{Sc}[\Pi_\pm\tilde\Xi^{*}\dot{\tilde\Xi}\Pi_\pm]$, the kinetic Lagrangian is $\frac{h}{2\pi}c\,\mathrm{Im}\,\mathrm{Sc}[\Pi_+\tilde\Xi^{*}\dot{\tilde\Xi}\Pi_++\Pi_-\tilde\Xi^{*}\dot{\tilde\Xi}\Pi_-]$, and the projectors can be dropped because $\mathrm{Sc}$ is cyclic: $\mathrm{Sc}[\Pi_\pm X\Pi_\pm]=\mathrm{Sc}[\Pi_\pm^2X]=\mathrm{Sc}[\Pi_\pm X]$, and the two add to $\mathrm{Sc}[X]$. The projectors are what makes the two parts add with the same sign; on the scalar part they do nothing.

### 2. The kinetic term in closed form, and the momentum table

With the parent's logarithmic derivative $\tilde\Xi^{-1}\dot{\tilde\Xi}=\frac{\dot\varrho}{\varrho}+i\dot\theta_{\mathrm{pha}}+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\dot{\tilde U}_{\Psi,\mathrm b})\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\dot{\tilde u}_{\mathrm r}$ and $\tilde\Xi^{*}\tilde\Xi=\varrho^2\tilde u_{\mathrm r}^{-1}\tilde U_{\Psi,\mathrm b}^2\tilde u_{\mathrm r}$, the scalar part is $\mathrm{Sc}[\tilde\Xi^{*}\dot{\tilde\Xi}]=\varrho^2(\gamma\frac{\dot\varrho}{\varrho}+\frac12\dot\gamma)+i\varrho^2(\gamma\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\,\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$.

Four of the five contributions are real and drop out of the imaginary part: the scale's $\dot\varrho/\varrho$ and the boost's $\mathrm{Sc}[\tilde U_{\Psi,\mathrm b}\dot{\tilde U}_{\Psi,\mathrm b}]=\frac12\dot\gamma$ are real. Hence the boxed kinetic term $\mathcal{L}_{\mathrm{kin}}=\frac{h}{2\pi}c\,\varrho^2(\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\,\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$.

The momenta follow by inspection, because the display contains no rate of $\varrho$, of $\theta_{\mathrm{rpd}}$ or of $\vec u_{\mathrm b}$: those enter only through $\varrho^2$, $\cosh\theta_{\mathrm{rpd}}$ and $\hat n_{\mathrm{rot}}$, so $p_r=0$, $p_{\theta_{\mathrm{rpd}}}=0$, $p_{u_{\mathrm b}}=0$ (two components) identically for every configuration and velocity. The other four are $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\,\varrho^2\cosh\theta_{\mathrm{rpd}}=\frac{h}{2\pi}c\,\rho_{\mathrm{num}}\gamma$ and $\vec p_{\mathrm{spin}}=-\frac{h}{2\pi}c\,\varrho^2\sinh\theta_{\mathrm{rpd}}\,\hat n_{\mathrm{rot}}$, the vector whose contraction with $\vec\omega_{\mathrm r}$ gives the rotor's three momenta.

The spin's momentum is locked to the boost: $\vec p_{\mathrm{spin}}$ is proportional to $\sinh\theta_{\mathrm{rpd}}$, so in the rest frame the rotor carries no momentum however fast it turns, and the action's dynamical content is the phase alone. The sign is the Dirac sign: this kinetic term is $+\frac{h}{2\pi}c\,\mathrm{Im}\,\mathrm{Sc}[\tilde\Xi^{*}\dot{\tilde\Xi}]$ where the Schrödinger one is negative.

### 3. The Lagrangian is a one-form plus a potential, so the system is constrained

Every velocity enters linearly, so $\mathcal{L}=A_x(q)\dot q^x-U(q)$ with $U=\frac{h}{2\pi}c\,2\pi\nu_m\varrho^2\mathcal V$, the eight coordinates $q=(\varrho,\theta_{\mathrm{pha}},\theta_{\mathrm{rpd}},$ two angles of $\vec u_{\mathrm b}$, three of $\tilde u_{\mathrm r})$, and the one-form $A=\frac{h}{2\pi}c\,\varrho^2[\cosh\theta_{\mathrm{rpd}}d\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\,\hat n_{\mathrm{rot}}\cdot(\tilde u_{\mathrm r}^{-1}d\tilde u_{\mathrm r})]$.

The eight momenta are the components of $A$, $p_x=A_x(q)$ — which is why three of them vanish and why no velocity can be recovered from a momentum: the Hessian $\partial^2\mathcal L/\partial\dot q^x\partial\dot q^y$ vanishes identically. The equations are $\Omega_{xy}\dot q^y=\partial_xU$ with $\Omega=dA$ closed because $d^2=0$: eight equations, first order.

The phase's equation is $\frac{d}{dt^{\prime}}(\varrho^2\cosh\theta_{\mathrm{rpd}})=0$, the conservation of the phase momentum, the polar form of the electric charge. The scale's is $\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r}=2\pi\nu_m\mathcal V$, since the rotor's kinetic term depends on $\varrho$ only through the common factor $\varrho^2$ — which is what makes the Lagrangian a one-form. The rapidity's is $\sinh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\cosh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r}=2\pi\nu_m\partial\mathcal V/\partial\theta_{\mathrm{rpd}}$.

The last two together fix the rates, their determinant being $\cosh^2\theta_{\mathrm{rpd}}-\sinh^2\theta_{\mathrm{rpd}}=1$: $\dot\theta_{\mathrm{pha}}=2\pi\nu_m(\cosh\theta_{\mathrm{rpd}}\mathcal V-\sinh\theta_{\mathrm{rpd}}\partial_{\theta_{\mathrm{rpd}}}\mathcal V)$ and $\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r}=2\pi\nu_m(\sinh\theta_{\mathrm{rpd}}\mathcal V-\cosh\theta_{\mathrm{rpd}}\partial_{\theta_{\mathrm{rpd}}}\mathcal V)$; at rest the first line is $\dot\theta_{\mathrm{pha}}=2\pi\nu_m\mathcal V$, the parent's rate.

The boost axis's two equations are $\sinh\theta_{\mathrm{rpd}}\frac{\partial}{\partial u_{\mathrm b}}(\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})+2\pi\nu_m\frac{\partial\mathcal V}{\partial u_{\mathrm b}}=0$, containing $\vec\omega_{\mathrm r}$ and not $\dot\theta_{\mathrm{pha}}$, so they fix the rotor's rotation transverse to the boost axis; the rotor's three equations are dynamical.

### 4. The constraints, and the bracket that does not vanish

The four vanishing momenta — three parameters, one of them two-component — are the primary constraints, and their equations contain no acceleration. They are second class: $\{p_r,p_{\theta_{\mathrm{pha}}}-A_\theta\}=\partial A_\theta/\partial\varrho=2\frac{h}{2\pi}c\,\varrho\cosh\theta_{\mathrm{rpd}}\ne0$ for every $\varrho>0$, so one non-vanishing bracket suffices, the Dirac bracket differs from the Poisson bracket, and the Lagrangian is degenerate in Dirac's sense rather than merely having cyclic coordinates.

The count is a count of rates and not of equations: eight parameters and eight equations, and fewer than eight rates, the difference being the number of primary constraints, read off the coefficients rather than argued. What the article does not produce is the bracket algebra among the constraints, and it says so instead of assuming it — and it does not close the constrained system, so the flow is not the element equation's flow.

**And coupling changes nothing here.** The connection is central and enters the phase bracket only, so it multiplies no rate: $\pi_\varrho$ is still zero, six parameters still carry no momentum, and the count of primary constraints is the free one. **A coupled polar action has the same constraint structure, not a dual one**, which is why the count carries over without recomputation.

### 5. The mass term needs a fixed direction that reverses the value

With $\tilde\Xi_L=\tilde\Xi\Pi_+$ and $\tilde\Xi_R=\tilde\Xi\Pi_-$, $\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_R]=\mathrm{Sc}[\Pi_+\tilde\Xi^{*}\tilde\Xi\Pi_-]=\mathrm{Sc}[\Pi_-\Pi_+\tilde\Xi^{*}\tilde\Xi]=0$, using $\Pi_+^{*}=\Pi_+$, cyclicity and $\Pi_-\Pi_+=0$; the conjugate term vanishes the same way, and nothing beyond the idempotents and the trace property is assumed.

This is the variational form of the parent's warning that reading the pair's letters as values gives no non-zero solution. The repair: right multiplication by $i\vec v$ with $\vec v$ a fixed unit direction reverses the value because $\vec v\vec e_z=-\vec e_z\vec v$ for $\vec v\perp\vec e_z$, so $\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_Ri\vec v]\ne0$ for $\vec v\perp\vec e_z$ and zero for $\vec v\parallel\vec e_z$ — the direction is fixed by the frame's third direction and is not a free choice.

The polar action in full: $S=\int dt^{\prime}\frac{h}{2\pi}c\{\varrho^2(\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})-\varrho^2 2\pi\nu_m\mathcal V\}$ with $\mathcal{L}_{\mathrm{mass}}=-\frac{h}{2\pi}c\,2\pi\nu_m\varrho^2\mathcal V$ and $\mathcal V=\frac{2}{\varrho^2}\mathrm{Re}\,\mathrm{Sc}[\tilde\Xi_L^{*}\tilde\Xi_Ri\vec v]$, a function of the boost, the rotor and the fixed direction only — no dependence on $\varrho$ or $\theta_{\mathrm{pha}}$.

### 6. Currents, reconstruction limits, and what the principle adds

The phase symmetry $\theta_{\mathrm{pha}}\mapsto\theta_{\mathrm{pha}}+$ const gives $p_{\theta_{\mathrm{pha}}}=\frac{h}{2\pi}c\varrho^2\cosh\theta_{\mathrm{rpd}}$, so the conserved density is $\rho_{\mathrm{pol}}=\varrho^2\cosh\theta_{\mathrm{rpd}}$, positive for every field and equal to $\varrho^2$ on the central slice; the sign is positive because the box carries $+\frac{h}{2\pi}c$, where the Schrödinger chart's carries the other sign. The rotor carries the spin, and its conjugate momentum is the body angular momentum; the mass term is what makes the spin direction a variable rather than a representative. The mass term kills the axial current: the vector current survives because it is the phase's, while the axial current is the difference of the two chiral currents.

The reconstruction has limits this field does not share with the scalar: the rotor's angular velocity enters the action, so the inverse map must recover the rotor axis and the angle, and it must recover the direction $\hat n_{\mathrm{rot}}$ coupling the boost; at $\theta_{\mathrm{rpd}}=0$ the cross term vanishes and with it every trace of the rotor's rate, so a reconstruction at zero rapidity is blind to the spin; $\varrho>0$ excludes the zero element and the cone's apex; the rotor's angle must be closed at $2\pi$, or the word misses every element whose rotor factor is $-e_t$, the negative real axis among them; and the reconstruction is pointwise, so it cannot see the phase's winding around a zero of $\varrho$.

What the principle adds: the polar form of the element action in one closed display and the momentum table. What it does not add: no new prediction, no new solution, no closure of the constrained system, and no simplification of the four brackets, which remain the natural form. The structural statement, with its qualification: away from rest the canonical objects are the phase and the spin, but since $\vec p_{\mathrm{spin}}$ is proportional to $\sinh\theta_{\mathrm{rpd}}$, at rest the spin is not canonical either, and the unconditional form of the claim fails at $\theta_{\mathrm{rpd}}=0$.

And no Lagrange multipliers are needed for the unit conditions: the rotor is $\tilde u_{\mathrm r}=\exp(\frac{\theta_{\mathrm{axr}}}{2}\vec u_{\mathrm r})$ with a unit axis, so $\hat s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$ satisfies $\hat s^2=-e_t$ identically — Takabayasi's multipliers impose what the word already carries, and the four constraints here are Euler–Lagrange equations, not multipliers.

## Five-Sentence Summary

1. The polar word is a bijection from eight parameters, so the substitution into the element action changes no content, and the idempotent identities reduce the kinetic term to $\frac{h}{2\pi}c\,\mathrm{Im}\,\mathrm{Sc}[\tilde\Xi^{*}\dot{\tilde\Xi}]$.
2. The closed form $\frac{h}{2\pi}c\varrho^2(\cosh\theta_{\mathrm{rpd}}\dot\theta_{\mathrm{pha}}-\sinh\theta_{\mathrm{rpd}}\hat n_{\mathrm{rot}}\cdot\vec\omega_{\mathrm r})$ shows that $\varrho$, $\theta_{\mathrm{rpd}}$ and $\vec u_{\mathrm b}$ carry no momenta, so the system has four primary second-class constraints.
3. The Euler–Lagrange equations are $\Omega\dot q=dU$ with $\Omega$ closed, and the phase and rapidity equations fix the rates because $\cosh^2-\sinh^2=1$.
4. The element mass bilinear vanishes on the frame's parts, and returns only with a fixed direction $i\vec v$ that reverses the value, so the polar action's mass term costs that direction.
5. The currents are the phase charge $\varrho^2\cosh\theta_{\mathrm{rpd}}$ and the rotor's spin momentum, which is proportional to $\sinh\theta_{\mathrm{rpd}}$ and so vanishes at rest.

## One-Sentence Version

In polar variables the Dirac action becomes a one-form plus a mass potential, its kinetic term in closed form leaves four second-class constraints among the eight parameters, and its mass term survives only with a fixed direction that reverses the value, while the spin's momentum is locked to the boost.

## What This Simplification Omits

- The conventions section in full, the parameter ranges and the $2\pi$ endpoint discussion, the bracket-basis versus parameter-basis comparison, the Takabayasi comparison in detail, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the element action; the two exact identities; the projector removal with cyclicity; the logarithmic derivative and the scalar part; the closed kinetic form; the four vanishing momenta and the two surviving ones; the rest-frame statement; the sign against Schrödinger; the one-form structure with $U$, $A$ and $\Omega$; the eight momentum components and vanishing Hessian; the phase, scale, rapidity and boost-axis equations; the determinant $1$ and the rest-frame rate; the second-class bracket value; the rates-versus-equations count; the mass vanishing with its idempotent proof; the $i\vec v$ repair and its perpendicularity; the full polar action with $\mathcal V$; the phase charge and its sign; the axial current's fate; the five reconstruction limits; the adds/does-not-add ledger; the qualified structural claim; and the multiplier remark.
