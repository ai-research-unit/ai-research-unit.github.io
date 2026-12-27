# __Relativistic Mechanics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/relativistic-mechanics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The eight equations of relativistic mechanics — four-position, invariant interval, four-velocity, four-momentum, mass-shell relation, four-force, action and current — can all be written in the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ using the $i r'_t$ convention, and in that language each becomes an algebraic identity: the interval is the biquaternion norm of a displacement, the four-vectors are elements of the anti-Hermitian subspace $\mathbb{B}_{\Phi}$, the mass-shell relation is a fixed norm, and charge conservation is the vanishing scalar part of a quaternion-conjugate gradient.

The purpose is not to derive new physics but to rewrite the established equations so that the algebraic structure of the theory is manifest; the identities are algebraic, not physical, and that is why the algebra is the natural home of relativistic mechanics.

## The Load-Bearing Ideas

### 1. The interval is a norm, and the metric's minus sign is algebraic

The four-position biquaternion is

$$
\tilde R_\Phi=i r'_{t}\,e_t+r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z,
$$

with $r'_t\in\mathbb{R}$ the temporal coordinate and $r_x,r_y,r_z\in\mathbb{R}$ the three spatial coordinates, all four lengths; the scalar part is the imaginary time coordinate $i r'_t$ and the vector part is the spatial position. It lives in the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ (imaginary scalar part, real vector part), matching the four-vector $x_{\imath}=(i r'_t,r_x,r_y,r_z)$; it is a material element, what is observed, and its observable is the informational reading $i\tilde R_\Phi\in\mathbb{B}_{\Psi}$ (the Hermitian representative), whose eigenvalues are the readings.

The invariant interval between two nearby events is the biquaternion norm of the displacement $d\tilde R_\Phi$:

$$
ds^2=d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}=(i\,dr'_t)^2+dr_x^2+dr_y^2+dr_z^2=-d{r'_{t}}^2+dr_x^2+dr_y^2+dr_z^2,
$$

with $d\tilde R_\Phi^{\natural}=i\,dr'_t\,e_t-d(r_x\vec e_x+r_y\vec e_y+r_z\vec e_z)$ the quaternion conjugate. The minus sign in the time–time component arises algebraically from $i^{2}=-1$, not from an independently postulated metric. For a general element $\tilde{Q}=Q_te_t+\vec Q$ of $\mathbb{B}_{\Phi}$ with $Q_t=i q'_t$ imaginary and $\vec Q$ real, the norm is the real scalar $\langle\tilde{Q}\rangle_{\natural}=Q_t^{2}+\lvert\vec Q\rvert^{2}=-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ of inertia $(3,1)$ — the quadratic form used throughout — and it is invariant under the Lorentz group, which here is the group of rotor conjugations.

### 2. Four-velocity and four-momentum, and their fixed norms

The four-velocity of a particle with velocity $\vec v$ is

$$
\tilde{V}_{\Phi}=\gamma\bigl(i\,e_t+\vec v\bigr)=i\cosh\theta_{\mathrm{rap}}\,e_t+\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},\qquad \gamma=\frac{1}{\sqrt{1-\vec v^{2}}}=\cosh\theta_{\mathrm{rap}},\qquad \vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}},
$$

so the boost's parameter is the rapidity $\theta_{\mathrm{rap}}$, with $\beta=\lvert\vec v\rvert=\tanh\theta_{\mathrm{rap}}$, $\gamma=\cosh\theta_{\mathrm{rap}}$ and $\sinh\theta_{\mathrm{rap}}=\sinh\theta_{\mathrm{rap}}$; the speed and the factor are its readings. The normalisation below is then $\cosh^{2}\theta_{\mathrm{rap}}-\sinh^{2}\theta_{\mathrm{rap}}=1$, the unit hyperbola whose arc length is the rapidity.

with imaginary scalar part $i\gamma$ and real vector part $\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, so it too lies in $\mathbb{B}_{\Phi}$; it satisfies the normalisation

$$
\tilde{V}_{\Phi}\tilde{V}_{\Phi}^{\natural}=\gamma^{2}\bigl(-1+\vec v^{2}\bigr)=-1,
$$

the biquaternion form of $v_{\imath}v_{\imath}=-1$. This is a constraint and not an identity: not every biquaternion satisfies it, only the four-velocities of physical particles.

The four-momentum is $\tilde{P}_{\Phi}=m\tilde{V}_{\Phi}=m\cosh\theta_{\mathrm{rap}}(i\,e_t+\vec v)=iE e_t+\vec p$, with $m$ the rest mass, $E=m\cosh\theta_{\mathrm{rap}}$ the relativistic energy and $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the three-momentum; its scalar part is $iE$ and its vector part $\vec p$, so it also lies in $\mathbb{B}_{\Phi}$. Hence the mass-shell relation

$$
\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=m^{2}\tilde{V}_{\Phi}\tilde{V}_{\Phi}^{\natural}=-m^{2},\qquad\text{i.e.}\qquad -E^{2}+\vec p^{2}=-m^{2},\qquad E^{2}=\vec p^{2}+m^{2} :
$$

the mass-shell relation is the *constraint that defines the physical four-momenta*, and in this language it says the biquaternion norm of the four-momentum is a fixed negative constant determined by the rest mass and the speed of light. Particles of different masses lie on different shells; massless particles lie on the *null shell* $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=0$, which is the light cone, the material-sector part of the zero-divisor set of the algebra.

### 3. The four-force is orthogonal to the four-momentum

The four-force is the proper-time derivative of the four-momentum,

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=\frac{d\tilde{P}_{\Phi}}{d\tau},
$$

with $\tau$ the proper time, defined by $d\tau=dr'_t/\gamma$; it lies in $\mathbb{B}_{\Phi}$ like $\tilde{P}_{\Phi}$. Since $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=-m^{2}$ is constant along the worldline, differentiating gives

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde{P}_{\Phi}^{\natural}+\tilde{P}_{\Phi}\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{\natural}=0,
$$

the biquaternion form of $f_{\imath}p_{\imath}=0$: the four-force is orthogonal to the four-momentum, which is why it can change the four-momentum's direction but not its norm, and hence not the rest mass.

For a charged particle in an electromagnetic field,

$$
\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=i\gamma q\bigl(\vec E\cdot\vec v\bigr)e_t+\gamma q\bigl(\vec E+\vec v\times\vec B\bigr),
$$

with $q$ the charge and $\vec E$, $\vec B$ the electric and magnetic fields; the scalar part is the power delivered to the particle (imaginary, as the $i r'_t$ convention requires of a four-vector) and the vector part is the relativistic three-force. The component formula is standard and unambiguous, but the expression of the same four-force as a biquaternion product of the field strength $\tilde F$ and the four-velocity $\tilde{V}_{\Phi}$ is *not* simply the real part of $\tilde F\tilde{V}_{\Phi}$: the correct expression involves the representation theory of $\mathbb{B}$ in the even subalgebra of $\mathrm{Cl}_{1,3}$ and is left open; the structural fact — that the four-force is an element of $\mathbb{B}_{\Phi}$ built from the field strength and the four-velocity — is correct, the explicit formula is deferred.

### 4. The action is stated, not derived

The action is one of the eight formulas and is derived nowhere in the article: $S=-m\int\sqrt{-d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}}$, a real Lorentz scalar. The variation, the worldline equation and the Euler–Lagrange machinery belong to a companion article. Relativity states the objects and their motion; the action principle is apparatus — and the article takes $\tilde P_{\Phi}=m\tilde V_{\Phi}$ as the *definition* of the four-momentum rather than as a consequence.

### 5. The conserved current is a scalar projection

The four-current is

$$
\tilde{J}_{\Phi}=i\,\rho\,e_t+\vec j,
$$

with $\rho$ the charge density and $\vec j$ the current density, again in $\mathbb{B}_{\Phi}$. Charge conservation is the biquaternion equation

$$
\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}\bigr)=0,
$$

with $(\tilde\nabla_\Phi)^{\natural}=e_t\partial/\partial R_t-\vec e_x\partial/\partial R_x-\vec e_y\partial/\partial R_y-\vec e_z\partial/\partial R_z$ the quaternion conjugate of the biquaternionic gradient. Expanding the scalar part gives $\partial/\partial R_t(i\rho)+\mathrm{div}\,\vec j=\partial\rho/\partial r'_t+\mathrm{div}\,\vec j$, so the condition is the standard continuity equation $\partial\rho/\partial r'_t+\mathrm{div}\,\vec j=0$.

The condition is the *scalar part* of $(\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi}=0$, and the full equation is stronger, since the vector part does not vanish in general: it involves the spatial derivatives of $\rho$ and $\vec j$ and does not correspond to a standard physical conservation law. So the continuity equation is the scalar projection of the biquaternion conservation law.

## The Eight Formulas

| Quantity | Biquaternion formula | Constraint |
|---|---|---|
| Four-position | $\tilde R_\Phi=i r'_{t}e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$ | — |
| Invariant interval | $ds^2=d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}$ | $=-d{r'_{t}}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$ |
| Four-velocity | $\tilde{V}_{\Phi}=\gamma(i\,e_t+\vec v)$ | $\tilde{V}_{\Phi}\tilde{V}_{\Phi}^{\natural}=-1$ |
| Four-momentum | $\tilde{P}_{\Phi}=m\tilde{V}_{\Phi}$ | $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=-m^{2}$ |
| Mass-shell relation | $\tilde{P}_{\Phi}\tilde{P}_{\Phi}^{\natural}=-m^{2}$ | — |
| Four-force | $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde{P}_{\Phi}/d\tau$ | $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}\tilde{P}_{\Phi}^{\natural}+\tilde{P}_{\Phi}\tilde{\mathcal F}_{\Phi,\mathrm{frc}}^{\natural}=0$ |
| Action | $S=-m\int\sqrt{-d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}}$ | — |
| Current | $\tilde{J}_{\Phi}=ic\rho\,e_t+\vec j$ | $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{J}_{\Phi})=0$ |

The structural reading of the table: all the four-vectors live in $\mathbb{B}_{\Phi}$, which is the biquaternion image of Minkowski four-vector space and is closed under addition, real scalar multiplication and rotor conjugation; the mass-shell relation is a norm condition; and the conserved current is a scalar projection.

## What the Article Does Not Claim

- No new physics is derived: the equations are the established ones, rewritten; the identities are algebraic, not physical.
- No field equation is written: the mechanics closes without one, the mass-shell relation being the kinematic statement that a particle's four-momentum obeys whether or not a field is written for it; the Klein–Gordon and Dirac equations are not kinematics and are not stated here, and the article fixes no mass coefficient.
- The action is not derived, and the four-momentum is taken as defined, not derived.
- The Lorentz force as a biquaternion product of $\tilde F$ and $\tilde V_\Phi$ is not claimed: the component formula is standard, the product form is open.
- The full biquaternion conservation law is not a physical conservation law: only its scalar part is the continuity equation.

## Five-Sentence Summary

1. The eight formulas of relativistic mechanics are rewritten in the biquaternion algebra with the $i r'_t$ convention, so that their structure is manifest.
2. The four-position lies in the anti-Hermitian subspace $\mathbb{B}_{\Phi}$, and the interval is its displacement's biquaternion norm, whose time–time minus sign comes from $i^{2}=-1$.
3. The four-velocity and four-momentum are elements of $\mathbb{B}_{\Phi}$ with fixed norms $-1$ and $-m^{2}$, the latter being the mass-shell constraint, with the null shell as the zero-divisor cone.
4. The four-force, being a proper-time derivative of a fixed-norm four-momentum, is orthogonal to it, so it changes direction and not mass; the action is stated but not derived.
5. The conserved current is the four-current in $\mathbb{B}_{\Phi}$ whose quaternion-conjugate gradient has vanishing scalar part, which is exactly the continuity equation.

## One-Sentence Version

Relativistic mechanics in biquaternionic form is the observation that its eight standard equations become algebraic identities about the biquaternion norm and the anti-Hermitian subspace, with the mass shell a fixed norm and charge conservation a vanishing scalar part.

## What This Simplification Omits

- The conventions paragraph on the gradient, $\vec e_{\imath}^{2}=-e_t$, $c=1/\sqrt{\epsilon\mu}$ and $c_0$, the section on where the wave equations are treated, the long reading of de Haas's tensor-dynamics formulation with its Lorenz-fixing condition and its sign cautions, the six open questions, and the Summary of Notation and Further Reading.

Kept: the four-position with both compact and expanded forms, the subspace and observable statements; the interval with the conjugate, the $i^{2}=-1$ remark and the general norm with $(3,1)$ inertia; the four-velocity with $\gamma$, the normalisation $-1$ and the constraint-not-identity remark; the four-momentum with $E=m\cosh\theta_{\mathrm{rap}}$, $\vec p=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, the component expansion and $E^{2}=\vec p^{2}+m^{2}$; the shell structure and the null shell as the zero-divisor cone; the four-force with $d\tau=dr'_t/\gamma$, the orthogonality identity and its mass consequence; the electromagnetic component formula with the scalar power term; the open-product caveat with the $\mathrm{Cl}_{1,3}$ even subalgebra; the action with its integral, its Lorentz-scalar status and the definition-not-derivation remark; the four-current, $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde J_\Phi)=0$, the conjugate gradient, the expansion to $\partial\rho/\partial r'_t+\mathrm{div}\,\vec j=0$ and the scalar-projection caveat; the full eight-row table; the closure and subspace reading; and all five disclaimers.
