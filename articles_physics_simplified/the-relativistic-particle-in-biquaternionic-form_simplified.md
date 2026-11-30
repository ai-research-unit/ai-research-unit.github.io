# __The Relativistic Particle in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-relativistic-particle-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A relativistic particle is a timelike worldline $\tilde R_\Phi$ in the material sector, and everything about it is kinematic: the biquaternion norm $\langle\cdot\rangle_{\natural}$ restricted to $\mathbb{B}_\Phi$ *is* the Minkowski interval, the four-velocity is a unit timelike vector with norm $-c^{2}$, and the mass shell is the level set $\langle\tilde P_\Phi\rangle_{\natural}=-m^{2}c^{2}$ — that is, $E^{2}=\vec p^{2}c^{2}+m^{2}c^{4}$.

**Symbols:** $\mathbb{B}_\Phi$ the material sector of the biquaternion algebra, whose elements are anti-Hermitian, $\tilde R_\Phi=ir'_t e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$; $\langle X\rangle_{\natural}=XX^{\natural}$ the biquaternion norm; $\digamma_{\mathrm{prm}}$ an arbitrary curve parameter; $\tau$ proper time; $\tilde V_\Phi$ the four-velocity, $\gamma=dr'_t/d\tau$ the Lorentz factor, $\vec v$ the ordinary velocity; $\theta_{\mathrm{rpd}}$ the rapidity with unit direction $\vec u$; $\tilde P_\Phi$ the four-momentum with $E=\gamma mc^{2}$ and $\vec p=\gamma m\vec v$; $\tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$ a Lorentz rotor, with boost factor $\tilde U_{\Psi,\mathrm b}$; $S$ the action, $\mathrm{Lag}$ the Lagrangian; $m$ the rest mass, $c$ the speed of light.

## The Load-Bearing Ideas

### 1. The interval is the biquaternion norm

For a displacement, $\langle d\tilde R_\Phi\rangle_{\natural}=d\tilde R_\Phi d\tilde R_\Phi^{\natural}=(idr'_t)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}=-dr_t'^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$: the algebra does not carry a metric attached from outside, because its own norm on the real four-dimensional subspace $\mathbb{B}_\Phi$ *is* the Minkowski form. A displacement is timelike, null or spacelike according to whether the norm is negative, zero or positive, and this particle is the timelike case. Proper time is then defined by the norm, not assumed: the physical content of a worldline is the displacement one-form, not its parametrisation.

### 2. The four-velocity is a unit timelike vector, and the rapidity linearises composition

Boxed, $\tilde V_\Phi=d\tilde R_\Phi/d\tau=\gamma(ic\,e_t+\vec v)$ with $\gamma=dr'_t/d\tau=1/\sqrt{1-\vec v^{2}/c^{2}}$; its norm is $\gamma^{2}[(ic)^{2}+\vec v^{2}]=\gamma^{2}(-c^{2}+\vec v^{2})=-c^{2}\gamma^{2}(1-\vec v^{2}/c^{2})=-c^{2}$, so the four-velocity runs over the future sheet of the hyperboloid $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$. The two real data $\gamma$ and $\vec v$ combine into one element of $\mathbb{B}_\Phi$, whose scalar part is $\mathrm{Sc}(\tilde V_\Phi)=ic\gamma=ic/\sqrt{1-\vec v^{2}/c^{2}}$. Parametrising by the rapidity, $v=c\tanh\theta_{\mathrm{rpd}}$, $\gamma=\cosh\theta_{\mathrm{rpd}}$, $\gamma v=c\sinh\theta_{\mathrm{rpd}}$, so $\tilde V_\Phi=ic\cosh\theta_{\mathrm{rpd}}e_t+c\sinh\theta_{\mathrm{rpd}}\vec u$ and the normalization reads $c^{2}(-\cosh^{2}\theta_{\mathrm{rpd}}+\sinh^{2}\theta_{\mathrm{rpd}})=-c^{2}$. Rapidities add, $\theta_{\mathrm{rpd},\mathrm{tot}}=\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2}$, giving $(v_1+v_2)/(1+v_1v_2/c^{2})=c\tanh(\theta_{\mathrm{rpd},1}+\theta_{\mathrm{rpd},2})$ — the additive variable is a hyperbolic angle and not the velocity, which is the algebraic statement that the mass shell is hyperbolic.

### 3. The mass shell is an algebraic identity

With $\tilde P_\Phi=m\tilde V_\Phi=\gamma m(ic\,e_t+\vec v)=i\frac Ec e_t+\vec p$, $E=\gamma mc^{2}$ and $\vec p=\gamma m\vec v$: the energy is the imaginary scalar part, $E=-ic\,\mathrm{Sc}(\tilde P_\Phi)$, and the momentum the real vector part. Boxed, $\langle\tilde P_\Phi\rangle_{\natural}=\tilde P_\Phi\tilde P_\Phi^{\natural}=-\frac{E^{2}}{c^{2}}+\vec p^{2}=-m^{2}c^{2}$, equivalent to $E^{2}=\vec p^{2}c^{2}+m^{2}c^{4}$. This is one of the few places where an equation of physics is identical to an algebraic statement about the norm: the mass shell is the level set $\langle\tilde P_\Phi\rangle_{\natural}=-m^{2}c^{2}$, a two-sheeted hyperboloid in the coordinates $(E/c,p_x,p_y,p_z)$ of which only the future sheet $E\ge mc^{2}$ is the particle's. Since the invariant is what the Lorentz group preserves, the classification of a particle as massive is frame-independent. Two limits fix the picture: as $m\to0$ with $\vec p$ fixed the shell collapses onto the null cone $\langle\tilde P_\Phi\rangle_{\natural}=0$ and the particle becomes a zero divisor; and $E=\gamma mc^{2}=mc^{2}+\frac12m\vec v^{2}+O(\vec v^{4}/c^{2})$.

### 4. Boosts compose as rotors, and non-collinear boosts rotate

A Lorentz transformation is rotor conjugation $\tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}{}^{*}$ with $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$; the boost factor is $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}},\vec u)=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u$, which is Hermitian, $\tilde U_{\Psi,\mathrm b}^{*}=\tilde U_{\Psi,\mathrm b}$. On the rest four-velocity the boost gives $\tilde U_{\Psi,\mathrm b}(ic\,e_t)\tilde U_{\Psi,\mathrm b}^{*}=ic\,e_t\tilde U_{\Psi,\mathrm b}^{2}=ic(\cosh\theta_{\mathrm{rpd}}e_t+i\sinh\theta_{\mathrm{rpd}}\vec u)=\gamma(ic\,e_t-\vec v)$, using that $ic\,e_t$ is central and $\tilde U_{\Psi,\mathrm b}^{2}=\cosh\theta_{\mathrm{rpd}}+i\sinh\theta_{\mathrm{rpd}}\vec u$. Collinear boosts commute and their rapidities add, reproducing $(v_1+v_2)/(1+v_1v_2/c^{2})$; non-collinear boosts do not commute, and their product is a boost together with a rotation — the Thomas–Wigner rotation, the statement that boosts do not form a subgroup.

### 5. The free action is the worldline's invariant length

Boxed, $S[\tilde R_\Phi]=-mc\int\sqrt{-d\tilde R_\Phi d\tilde R_\Phi^{\natural}}=-mc\int\sqrt{-\langle d\tilde R_\Phi\rangle_{\natural}}=-mc^{2}\int dr'_t/\gamma$; the sign is fixed so that a free particle moves forward in time with positive energy, and the root is real on a causal worldline. In coordinate velocity $\mathrm{Lag}(\vec v)=-mc^{2}\sqrt{1-\vec v^{2}/c^{2}}=-mc^{2}/\gamma$, whose canonical momentum is $\partial\mathrm{Lag}/\partial\vec v=\gamma m\vec v=\vec p$ — the physical momentum — with Legendre transform $E=\vec p\cdot\vec v-\mathrm{Lag}=\gamma mc^{2}$. The Euler–Lagrange equation makes $\tilde P_\Phi=m\tilde V_\Phi$ constant, i.e. the free worldline is the straight timelike line $d\tilde P_\Phi/d\tau=m\,d^{2}\tilde R_\Phi/d\tau^{2}=0$, the geodesic of flat $\mathbb{B}_\Phi$; the action is the length functional of the norm and the four-momentum its Noether charge under translations. It is a Lorentz scalar, since the norm is preserved by rotor conjugation and $d\tau$ is invariant.

### 6. The non-relativistic limit is the leading term

$\tilde V_\Phi=ic\,e_t+\vec v+O(\vec v^{3}/c^{2})$ and $\tilde P_\Phi=imc\,e_t+m\vec v+O(\vec v^{3}/c^{2})$, so the imaginary scalar becomes the constant $ic$ and the vector the ordinary velocity, with $E=mc^{2}+\vec p^{2}/2m+O(p^{4}/m^{3}c^{2})$ and $\vec p=m\vec v+O(v^{3}/c^{2})$. The rest energy $mc^{2}$ is the constant imaginary scalar part, dropped in the non-relativistic limit and leaving the kinetic energy $\vec p^{2}/2m$; and $\langle\tilde P_\Phi\rangle_{\natural}=-\frac{E^{2}}{c^{2}}+\vec p^{2}=-m^{2}c^{2}+O(v^{4}/c^{2})$, the leading corrections cancelling because $\frac12m\vec v^{2}$ in $E$ and $\vec p=m\vec v$ are the two halves of the same invariant.

## What the Algebra Supplies and What It Transcribes

Supplied by the algebra: the identification of the interval with the biquaternion norm, hence the causal trichotomy with the sign of $\langle\cdot\rangle_{\natural}$, and the placement of the worldline, the four-velocity and the four-momentum as elements of $\mathbb{B}_\Phi$. Transcribed from standard physics: the proper-time definition, the Lorentz factor, the velocity-addition law, $\mathrm{Lag}=-mc^{2}/\gamma$, the canonical momentum, the dispersion relation and the non-relativistic expansion — none of these is derived here. Interpretation: reading $\mathbb{B}_\Phi$ as the material sector and a timelike worldline in it as a physical particle is the framework's structural hypothesis, stated in the foundational articles.

## Five-Sentence Summary

1. The biquaternion norm on the material sector is the Minkowski interval, so causal type is the norm's sign.
2. The four-velocity is the unit timelike tangent, normalised to $-c^{2}$, and rapidity is the linearising coordinate.
3. The four-momentum's norm is exactly $-m^{2}c^{2}$, making the mass shell an algebraic level set.
4. Boosts are rotor conjugations that add rapidities when collinear and leave a Thomas–Wigner rotation when not.
5. The free action is the worldline's invariant length, whose canonical momentum is $\vec p$ and whose equation of motion is a straight line.

## One-Sentence Version

The relativistic particle is a timelike worldline in $\mathbb{B}_\Phi$ whose norm supplies the interval, the unit four-velocity, the mass shell and the free action, while the proper-time, addition and Lagrangian formulae are transcribed from standard physics.

## What This Simplification Omits

- The open questions; the fuller discussion of the causal trichotomy; the notation table and further reading.

Kept: the claim; the symbol list; the norm-interval identity; the four-velocity, its normalisation and rapidity parametrisation with the addition law; the mass shell identity, frame-independence and both limits; the rotor boosts, the rest-velocity computation and Thomas–Wigner; the action, Lagrangian, canonical momentum and geodesic; the non-relativistic expansion with the cancellation; the supplied-versus-transcribed split.
