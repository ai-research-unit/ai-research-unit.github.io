# __Radiation from Accelerated Charges in Biquaternionic Form (simplified)__

**Charge and coupling convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, and the electron carries $q=-e$. Electromagnetic potentials use the unrationalized normalization $\tilde A_\Phi=\mu q\,\tilde V_\Phi/(D\cosh\theta_{\mathrm{rap}})$ with no $4\pi$ in the potential.


----> <a href="../articles_physics/radiation-from-accelerated-charges-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The retarded field of a point charge splits into a velocity part that falls as $1/R^2$ and is not null and an acceleration part that falls as $1/R$ and is null — a nilpotent zero divisor $\tilde F_a^2=0$ — and it is that second part alone that carries energy to infinity, giving the Liénard–Wiechert power with its $\cosh^{6}\theta_{\mathrm{rap}}$ and $\cosh^{4}\theta_{\mathrm{rap}}$ enhancements.

**Symbols:** $\tilde F=i\vec E-c\vec B$ the field strength, $\tilde A_\Phi=i a_t^{\prime}e_t+\vec A$ the potential, $\tilde J_\Phi=ic\rho e_t+\vec J$ the four-current, $\Box_\Phi$ the biquaternionic d'Alembertian; $q$ the charge, $\vec r_q$ its worldline, $\vec v$ its velocity, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, $\cosh\theta_{\mathrm{rap}}=(1-\tanh^{2}\theta_{\mathrm{rap}})^{-1/2}=\cosh\theta_{\mathrm{rap}}$; retarded clock $t^{\prime}_{\mathrm{ret}}=t^{\prime}-R/c$; $\vec R$ the retarded separation, $R=|\vec R|$, $\vec u_R=\vec R/R$; $\kappa=1-\vec u_R\cdot\vec v$ and $D=R\kappa$; $\tilde V_\Phi=\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)$ the four-velocity biquaternion with $\langle\tilde V_\Phi\rangle_\natural=-c^2$; $\epsilon$, $\mu$ the vacuum constants.

## The Load-Bearing Ideas

### 1. The Liénard–Wiechert potential as one biquaternion

The retarded solution of $\Box_\Phi\tilde A_\Phi=-4\pi\mu\tilde J_\Phi$ for a point charge localises the source at the retarded clock $t^{\prime}_{\mathrm{ret}}=t^{\prime}-R/c$ (the remaining integral over the emission clock picks up the factor $1/(1-\vec u_R\cdot\vec v)$), giving $\tilde A_\Phi=\mu q\frac{i\,e_t+\vec v}{R-\vec R\cdot\vec v}$. The retardation of a point charge is the only place the light-cone structure enters; everything after is algebra. Two biquaternions are named: the retarded separation $iRe_t+\vec R$, which is null since $(iR)^2+|\vec R|^2=-R^2+R^2=0$ — a zero divisor on the light cone — and the four-velocity $\tilde V_\Phi$, of norm $-c^2$. With $D\equiv R-\vec R\cdot\vec v=R\kappa$, the scalar part computes to $\operatorname{Sc}((\tilde V_\Phi/\cosh\theta_{\mathrm{rap}})(iRe_t+\vec R)^\natural)=-cD$, so $\tilde A_\Phi=\frac{\mu q}{D}\tilde V_\Phi/\cosh\theta_{\mathrm{rap}}$: a single biquaternion built from one null and one timelike element, with scalar part $\xi_{\mathrm{scp}}=\frac{q}{\epsilon D}$ and $\vec A=\frac{\vec v}{c^2}\xi_{\mathrm{scp}}$.

### 2. The field splits in two, and the parts differ structurally

In the Lorenz condition the scalar part vanishes, so $\tilde F=(\tilde\nabla_\Phi)^\natural\tilde A_\Phi$ and $\vec B=\frac1c\vec u_R\times\vec E$, with

| | velocity field $\tilde F_v$ | acceleration field $\tilde F_a$ |
| --- | --- | --- |
| dependence | position and velocity at $t^{\prime}_{\mathrm{ret}}$ | proportional to $d(\vec v)/dt^{\prime}_{\mathrm{ret}}$ |
| fall-off | $1/R^2$ | $1/R$ |
| form | $\vec E_v=\frac{q}{\epsilon}\frac{(\operatorname{sech}^{2}\theta_{\mathrm{rap}})(\vec u_R-\vec v)}{\kappa^3R^2}=\frac{q}{\epsilon}\frac{\operatorname{sech}^{2}\theta_{\mathrm{rap}}(\vec u_R-\tanh\theta_{\mathrm{rap}}\vec u_{\mathrm{rap}})}{\kappa^3R^2}$ | $\vec E_a=\frac{q}{\epsilon c}\frac{\vec u_R\times[(\vec u_R-\vec v)\times d(\vec v)/dt^{\prime}_{\mathrm{ret}}]}{\kappa^3R}$ |
| invariants | $I_{2,v}=0$, $I_{1,v}=(\vec u_R\cdot\vec E_v)^2>0$ | $I_{1,a}=I_{2,a}=0$ |
| algebraic type | not null, not a zero divisor | null, nilpotent, $\tilde F_a^2=0$ |

The velocity field is the contracted Coulomb field: at $\vec v=0$ it is $\frac{q}{\epsilon}\vec u_R/R^2$, and the $\operatorname{sech}^{2}\theta_{\mathrm{rap}}$ factor with $\vec u_R\to\vec u_R-\vec v$ is exactly Lorentz contraction of the Coulomb field; its norm $\langle\tilde F_v\rangle_\natural=-\epsilon I_{1,v}$ is non-zero. The acceleration field is transverse, $\vec u_R\cdot\vec E_a=0$, with $|\vec B_a|=|\vec E_a|/c$, so both invariants vanish, $\langle\tilde F_a\rangle_\natural=-\epsilon(I_{1,a}+2icI_{2,a})=0$, and since a pure vector has $\tilde F_a^2=-\langle\tilde F_a\rangle_\natural$ it is nilpotent: the radiation field is the zero-divisor cone realized pointwise. The same fact appears in the Riemann–Silberstein vector $\vec N_a=\vec E_a+i\vec u_R\times\vec E_a$, which is null, $\vec N_a\cdot\vec N_a=0$. Constant velocity gives $\tilde F=\tilde F_v$ — the content of the uniformly moving charge exercise — and the general case is the moving-charge exercise.

### 3. Energy escapes only through the acceleration field

Because $\vec E_a\perp\vec u_R$, its Poynting vector is purely radial, $\vec S_a=\vec E_a\times\vec H_a=\frac{|\vec E_a|^2}{\mu c}\vec u_R$, so the flux through a sphere of radius $R$ is $R^2|\vec E_a|^2/(\mu c)$ per unit solid angle, independent of $R$: the energy does not fall off and escapes to infinity, while the velocity field's contribution does not.

### 4. The power, and the two enhancements

The angular power per unit of observer time is $dP/d\Omega=R^2\vec S_a\cdot\vec u_R=\frac{q^2}{4\pi\epsilon c}\frac{|\vec u_R\times[(\vec u_R-\vec v)\times d(\vec v)/dt^{\prime}_{\mathrm{ret}}]|^2}{\kappa^6}$, the relativistic Larmor distribution, and integrating over the sphere gives $P=\frac{2q^2}{3\epsilon c^3}\sum_{\imath}(du_{\imath}/d\tau)^2$ in four-velocity components ($u_t=i\,\cosh\theta_{\mathrm{rap}}$, $u_{\imath}=\cosh\theta_{\mathrm{rap}} v_{\imath}$). In terms of the observer-clock derivative, $P=\frac{2q^2\cosh^{6}\theta_{\mathrm{rap}}}{3\epsilon c}[(\frac{d\vec v}{dt^{\prime}})^2-((\vec v)\times\frac{d\vec v}{dt^{\prime}})^2]$. Linear acceleration gives $P_{\mathrm{lin}}=\frac{2q^2\cosh^{6}\theta_{\mathrm{rap}}(\dot\tanh\theta_{\mathrm{rap}})^2}{3\epsilon c}$, the $\cosh^{6}\theta_{\mathrm{rap}}$ enhancement; circular motion gives $P_{\text{circ}}=\frac{2q^2\cosh^{4}\theta_{\mathrm{rap}}(\dot\tanh\theta_{\mathrm{rap}})^2}{3\epsilon c}$, the $\cosh^{4}\theta_{\mathrm{rap}}$ enhancement — for the same $|\dot\tanh\theta_{\mathrm{rap}}|$ transverse acceleration radiates less by a factor $\cosh^{2}\theta_{\mathrm{rap}}$. The angular distributions are $\frac{q^2(\dot\tanh\theta_{\mathrm{rap}})^2\sin^2\theta}{4\pi\epsilon c\kappa^6}$ for linear acceleration, the dipole $\sin^2\theta$ distorted by the beaming factor, with no radiation along the acceleration axis; and $\frac{q^2(\dot\tanh\theta_{\mathrm{rap}})^2}{4\pi\epsilon c\kappa^6}[\kappa^2-\frac{\sin^2\theta\cos^2\theta_{\mathrm{azm}}}{\cosh^{2}\theta_{\mathrm{rap}}}]$ for circular motion. The factor $\kappa^{-6}$ is the whole content of relativistic beaming: for $\tanh\theta_{\mathrm{rap}}\to1$, $\kappa$ is small only inside $\theta\lesssim1/\cosh\theta_{\mathrm{rap}}$.

### 5. Radiation reaction, and what the framework does not fix

A radiating charge must feel a back-reaction; in the point-particle idealization this is the Abraham–Lorentz–Dirac equation $m\,du_{\imath}/d\tau=f_{\text{ext}\,\imath}+\frac{2q^2}{3\epsilon c^3}(d^2u_{\imath}/d\tau^2-\frac{u_{\imath}}{c^2}\sum_{\jmath}(du_{\jmath}/d\tau)^2)$, whose bracketed term $K_{\mathrm{rad}\,\imath}$ is orthogonal to the worldline, $\sum_{\imath} K_{\mathrm{rad}\,\imath}u_{\imath}=0$, so it does no work in the instantaneous rest frame. Two caveats are stated plainly: the framework does not resolve the equation's pathologies — runaway solutions and pre-acceleration from treating the self-force as a local differential operator — and it does not derive the self-force. A rigorous derivation exists outside the framework, due to A. Gsponer, who defines the retarded field's energy flow and obtains the self-force in closed form, recovering the Abraham–von Laue expression and the Lorentz–Dirac equation; and an independent quaternion route to the same equation was taken by Paul Weiss in 1941. The point charge is an idealisation carrying infinite self-energy, and the limit of a classical extended charge is the boundary that derivation makes precise.

## What the Article Does Not Claim

- It does not re-derive the retarded solution it specializes.
- It does not resolve the runaway and pre-acceleration pathologies of the Lorentz–Dirac equation.
- It does not derive the self-force from the biquaternion framework.
- It does not remove the divergence of the point-charge self-energy.

## Five-Sentence Summary

1. The retarded potential is one biquaternion, $\frac{\mu q}{D}\tilde V_\Phi/\cosh\theta_{\mathrm{rap}}$, built from the null retarded separation and the timelike four-velocity.
2. The field splits into a velocity part falling as $1/R^2$ with $I_{1,v}>0$ and an acceleration part falling as $1/R$ with both invariants zero.
3. The acceleration field is a nilpotent zero divisor, $\tilde F_a^2=0$, and its radial Poynting flux is $R$-independent, so only it carries energy to infinity.
4. Its angular power gives $P=\frac{2q^2}{3\epsilon c^3}\sum(du_{\imath}/d\tau)^2$, with $\cosh^{6}\theta_{\mathrm{rap}}$ for linear and $\cosh^{4}\theta_{\mathrm{rap}}$ for circular acceleration and $\kappa^{-6}$ beaming.
5. The back-reaction is the Abraham–Lorentz–Dirac force, orthogonal to the worldline, whose pathologies the framework does not resolve and whose rigorous derivation lies outside it.

## One-Sentence Version

The retarded field of a point charge separates into a non-null $1/R^2$ velocity field and a null, nilpotent $1/R$ acceleration field, and only the latter radiates, with power $\frac{2q^2}{3\epsilon c^3}\sum(du_{\imath}/d\tau)^2$.

## What This Simplification Omits

- The spinor square-root factorisation of the zero divisor, the derivation of the Green's function, the extended discussion of Gsponer's and Weiss's derivations, and the summary, notation table and further reading.

Kept: the claim; the symbol list; the retarded convolution and its localisation, the null separation, the four-velocity norm and the compact potential with its scalar and vector parts; the five-row field comparison, the contracted-Coulomb limit, the invariant computations, nilpotency and the Riemann–Silberstein null vector; the Poynting argument; both power formulas, both enhancements, both angular distributions and the beaming statement; the Abraham–Lorentz–Dirac equation, its orthogonality, both caveats and the classical boundary.
