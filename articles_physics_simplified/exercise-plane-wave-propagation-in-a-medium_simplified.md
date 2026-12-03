# __Exercise: Plane-Wave Propagation in a Medium (simplified)__

----> <a href="../articles_physics/exercise-plane-wave-propagation-in-a-medium.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Substituting the plane-wave ansatz $\tilde F=\tilde F_0\exp(i\theta_{\mathrm{pwp}})$ into the source-free biquaternionic Maxwell equation turns the differential equation into an algebraic annihilation $\tilde P_\Phi\tilde F_0=0$, and that single statement forces the four plane-wave conditions, the dispersion relation $2\pi\nu_\Phi=\omega/c$, the impedance relation, and the null amplitudes of both the field and the energy–momentum biquaternion.

**Symbols:** $c=1/\sqrt{\epsilon\mu}$, $Z=\sqrt{\mu/\epsilon}$, $c_0=1/\sqrt{\epsilon_0\mu_0}$, $n(\omega)=c_0/c(\omega)$; $\tilde F=\tilde F_0\exp(i\theta_{\mathrm{pwp}})=i\vec E-c\vec B$ the field strength, $\vec N=\vec E+ic\vec B$ the Riemann–Silberstein vector; $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t^{\prime}/c$ the plane-wave angle, real since $\omega$ and $\vec\nu_\Phi$ are real in a non-dissipative medium; $\tilde P_\Phi=\frac{i\omega}{c}e_t+2\pi\vec\nu_\Phi$ the four-wavevector biquaternion; $\vec u_\Phi=2\pi\vec\nu_\Phi/|2\pi\vec\nu_\Phi|$ the unit wave direction; $W$ the energy density, $\vec S=\vec E\times\vec H$ the Poynting vector, $\tilde\Sigma_\Psi=\frac12\tilde F\tilde F^*$ the energy–momentum biquaternion; $\langle\cdot\rangle_\natural$ the biquaternion norm; $\vec J_{\mathrm e}$, $\vec J_{\mathrm m}$ the electric and magnetic source currents; $k=2\pi\nu_\Phi$ the wave number.

## The Load-Bearing Ideas

### 1. The gradient becomes a constant biquaternion, so Maxwell becomes algebraic

A plane wave is an eigenfunction of every $\partial/\partial R_{\imath}$, so $\tilde\nabla_\Phi$ acts on it by left multiplication by the constant $i\tilde P_\Phi$, and $\tilde\nabla_\Phi\tilde F=0$ becomes $\tilde P_\Phi\tilde F_0=0$. The field strength is a pure vector with complex amplitude components, so every condition must be read as a complex equation and every amplitude relation as a modulus relation. Writing out the product gives the four conditions: $2\pi\vec\nu_\Phi\cdot\vec E_0=0$, $2\pi\vec\nu_\Phi\cdot\vec H_0=0$, $2\pi\vec\nu_\Phi\times\vec E_0=\omega\mu\vec H_0$, $2\pi\vec\nu_\Phi\times\vec H_0=-\omega\epsilon\vec E_0$ — the two transversality conditions and the two curl relations. For a nonzero field these force the dispersion relation $4\pi^2\nu_\Phi^2=\omega^2\epsilon\mu=\omega^2/c^2$ and then $\vec H_0=Z^{-1}\vec u_\Phi\times\vec E_0$. The qualitative point is that the parent asserts these conditions; here they are derived from the one equation.

### 2. The amplitude is null, and so is the energy–momentum biquaternion

From $\vec H_0=Z^{-1}\vec u_\Phi\times\vec E_0$ and $c\mu=Z$ one gets $-c\vec B_0=-Z\vec H_0=-\vec u_\Phi\times\vec E_0$, so the magnetic half is the transverse rotation of the electric half and $\tilde F_0=i\vec E_0-\vec u_\Phi\times\vec E_0=i\vec N_0$ with $\vec N_0=\vec E_0+i\vec u_\Phi\times\vec E_0$. For a pure-vector biquaternion the norm is $\langle\tilde F_0\rangle_\natural=\tilde F_0\tilde F_0^\natural=\sum_{\imath} F_{\imath}^2$, and $\vec N_0\cdot\vec N_0=\vec E_0^2-(\vec u_\Phi\times\vec E_0)^2+2i\vec E_0\cdot(\vec u_\Phi\times\vec E_0)$ vanishes because the last term is identically zero and the first two cancel by $(\vec u_\Phi\times\vec E_0)^2=(\vec u_\Phi\cdot\vec u_\Phi)\vec E_0^2-(\vec u_\Phi\cdot\vec E_0)^2=\vec E_0^2$ for an invertible $\vec u_\Phi$ and transverse $\vec E_0$. Hence $\langle\tilde F_0\rangle_\natural=-\vec N_0\cdot\vec N_0=0$, and since $\tilde F_0^2=-\langle\tilde F_0\rangle_\natural=0$ the amplitude is nilpotent — a nonzero nilpotent element of $\mathbb B$ is a zero divisor. The four-wavevector is null too, $\langle\tilde P_\Phi\rangle_\natural=(i\omega/c)^2+4\pi^2\nu_\Phi^2=0$ by the dispersion relation; both objects lie on the zero-divisor cone and their product vanishes. The energy–momentum biquaternion inherits this: $\tilde\Sigma_\Psi=\frac{W}{\epsilon}(e_t+i\vec u_\Phi)$ has norm $\frac{W^2}{\epsilon^2}(1-\vec u_\Phi\cdot\vec u_\Phi)=0$, so the wave is null in field strength and in energy–momentum simultaneously.

### 3. Energy and flux, instantaneously and on average

| quantity | instantaneous | time average |
| --- | --- | --- |
| energy density | $W=\frac12(\epsilon\vec E^2+\mu\vec H^2)=\epsilon\vec E^2$ | $\langle W\rangle=\frac14(\epsilon\lvert\vec E_0\rvert^2+\mu\lvert\vec H_0\rvert^2)=\frac{\epsilon\lvert\vec E_0\rvert^2}{2}$ |
| Poynting vector | $\vec S=\vec E\times\vec H=cW\vec u_\Phi$ | $\langle\vec S\rangle=\frac12\operatorname{Re}(\vec E_0\times\vec H_0^*)=\frac{\lvert\vec E_0\rvert^2}{2Z}\vec u_\Phi$ |
| flux density relation | $\lvert\vec S\rvert=cW$ at every instant | $\lvert\langle\vec S\rangle\rvert=c\langle W\rangle$ |

For a single running wave $\vec H=Z^{-1}\vec u_\Phi\times\vec E$ holds instantaneously, so $|\vec H|=|\vec E|/Z$ and $|\vec B|=|\vec E|/c$, whence $\mu\vec H^2=\epsilon\vec E^2$; the flux is $\vec S=\frac{\vec E^2}{Z}\vec u_\Phi=cW\vec u_\Phi$ using $\epsilon Z=1/c$. The averages follow from $\langle\vec E^2\rangle=\frac12|\vec E_0|^2$ and $\vec E_0\times\vec H_0^*=\frac{|\vec E_0|^2}{Z}\vec u_\Phi$. The conservation law also holds: $\tilde\nabla_\Phi\tilde\Sigma_\Psi=0$ because the gradient acting on the phase brings out $\tilde P_\Phi$, and the product $\tilde P_\Phi(e_t+i\vec u_\Phi)$ vanishes, since $2\pi\nu_\Phi=\omega/c$ and $\vec\nu_\Phi\vec u_\Phi=-\nu_\Phi e_t$ — the source-free case of the parent's law.

### 4. Nullness belongs to one running wave, not to superpositions

Superposing two counter-propagating waves of the same frequency and linear polarisation gives $\vec E=2E_0\cos2\pi\nu_\Phi z\cos(\omega r_t^{\prime}/c)\vec u_x$ and $\vec H=\frac{2E_0}{Z}\sin2\pi\nu_\Phi z\sin(\omega r_t^{\prime}/c)\vec u_y$, so $\vec E\cdot\vec H=0$ but $\vec E^2-c^2\vec B^2=4E_0^2(\cos^2 2\pi\nu_\Phi z\cos^2\omega r_t^{\prime}/c-\sin^2 2\pi\nu_\Phi z\sin^2\omega r_t^{\prime}/c)$ is not identically zero: it equals $2E_0^2$ at $2\pi\nu_\Phi z=\pi/4$, $\omega r_t^{\prime}/c=0$ and $-2E_0^2$ at $\omega r_t^{\prime}/c=\pi/2$. So $I_1\neq0$ for the standing wave. The nullness established in idea 2 is a property of a single running wave, and a superposition does not inherit it — a caution the parent's wording invites but does not state.

### 5. Dispersion makes the complex structure spectral

At frequency $\omega$ the temporal component acts as $\partial/\partial R_t=-\frac{i}{c(\omega)}\partial/\partial r_t^{\prime}\to-\frac{i}{c(\omega)}(-i\omega)=-\frac{\omega}{c(\omega)}$, a real eigenvalue, so the operator eigenvalue is $-\frac{\omega}{c(\omega)}e_t+i\vec\nu_\Phi$. The imaginary time axis is scaled by $c(\omega)$, different at each frequency, while the algebra and the scalar $i$ stay fixed: the complex structure is spectral in the sense that its unit is a function of frequency. The phase velocity is $v_p=\frac{\omega}{2\pi\nu_\Phi}=\frac{c_0}{n(\omega)}=c(\omega)$ and the group velocity is $v_g=\frac{d\omega}{dk}=\left(\frac{dk}{d\omega}\right)^{-1}=\frac{c_0}{n(\omega)+\omega\,dn/d\omega}$. The distinction is physical: a single monochromatic wave has no envelope and travels at $v_p$, while a narrow superposition travels at $v_g$ — the sum of two frequencies $\omega\pm\delta\omega$ gives the envelope $\cos(\delta\nu_\Phi z-\delta\omega r_t^{\prime}/c)$ whose speed $\delta\omega/\delta\nu_\Phi$ tends to $v_g$ as $\delta\omega\to0$. In vacuum $n=1$ and $dn/d\omega=0$, so $v_g=v_p=c_0$, and the dispersion relation, impedance relation and nullness all reduce to their vacuum forms.

### 6. Monochromatic and stationary limits

With the harmonic dependence $\exp(-i\theta_{\mathrm{pwt}})$, $\theta_{\mathrm{pwt}}=\omega r_t^{\prime}/c$, the field equation $\partial/\partial R_t\tilde F+\operatorname{rot}\tilde F=-\vec j$ with $\vec j=Z\vec J_{\mathrm e}-i\vec J_{\mathrm m}$ becomes $\operatorname{rot}\tilde F-2\pi\nu_\Phi\tilde F=-\vec j$. Applying the rotor and using $\operatorname{rot}\operatorname{rot}=\operatorname{grad}\operatorname{div}-\Delta_\Phi$ gives the Helmholtz equation $\Delta_\Phi\tilde F+4\pi^2\nu_\Phi^2\tilde F=\vec{\mathcal S}$ with $\vec{\mathcal S}=2\pi\nu_\Phi\vec j+\operatorname{rot}\vec j+\operatorname{grad}R_0$, $R_0=i\rho/\epsilon$, whose radiating solution $4\pi\tilde F=-\int\frac{\exp(ikR)}{R}\vec{\mathcal S}(\vec y)d^3y$ is unique under the Sommerfeld radiation condition. The medium enters only through $2\pi\nu_\Phi=\omega/c$: the single constant $c$ replaces the pair $(\epsilon,\mu)$. For a time-independent field the equation becomes the Poisson equation $\Delta_\Phi\tilde F=\operatorname{rot}\vec j+\operatorname{grad}R_0$, solved by $\tilde F=-(4\pi R)^{-1}*(\operatorname{rot}\vec j+\operatorname{grad}R_0)$.

### 7. The gaps the exercise flags

The conditions are asserted, not derived, in the parent — a reader cannot tell which plane-wave statements are inputs and which are consequences without this derivation. Every result uses $c(\omega)$ real, which holds in a transparent frequency window; near a resonance the absorbing case lies outside the framework as written. The energy density used is the non-dispersive one, whereas the standard dispersive density is the Brillouin form $W=\frac12\big(\frac{d(\omega\epsilon)}{d\omega}\vec E^2+\frac{d(\omega\mu)}{d\omega}\vec H^2\big)$, so the conservation law is proved for the non-dispersive expression. And the label "Lorentz invariant" for $I_1=\vec E^2-c^2\vec B^2$ and $I_2=\vec E\cdot\vec B$ is inherited from the vacuum parent and is not established for a medium.

## What the Article Does Not Claim

- It does not close the absorbing case.
- It does not work out the dispersive Brillouin energy density.
- It does not establish the Lorentz-invariant label for a field in a medium.

## Five-Sentence Summary

1. A plane wave makes the biquaternionic gradient a constant left multiplier, turning $\tilde\nabla_\Phi\tilde F=0$ into $\tilde P_\Phi\tilde F_0=0$.
2. That annihilation yields the four conditions, the dispersion relation $2\pi\nu_\Phi=\omega/c$, the impedance relation and a nilpotent amplitude.
3. The energy–momentum biquaternion is likewise null, so the wave is a zero divisor in field and in energy simultaneously.
4. Instantaneously $\vec S=cW\vec u_\Phi$ and on average $|\langle\vec S\rangle|=c\langle W\rangle$, while a standing wave is not null.
5. Dispersion makes the complex structure's unit $c(\omega)$ spectral, with $v_p=c(\omega)$ and $v_g=c_0/(n+\omega\,dn/d\omega)$, and four gaps remain: asserted conditions, real speeds only, non-dispersive energy, and inherited invariance labels.

## One-Sentence Version

The single algebraic annihilation $\tilde P_\Phi\tilde F_0=0$ for a plane wave in a medium yields the four field conditions, the dispersion relation, the null amplitude and the null energy–momentum biquaternion, with energy flowing at $cW\vec u_\Phi$ and the complex structure's unit becoming the spectral $c(\omega)$.

## What This Simplification Omits

- The detailed algebraic expansions of the annihilation, the derivation of the group velocity from the two-frequency superposition beyond the envelope statement, the potential decomposition of the static case, the further problems and notation table.

Kept: the claim; the symbol list; the eigenfunction reduction and all four conditions with the dispersion and impedance relations; the nullness of amplitude, four-wavevector and energy–momentum with the vector identities; the instantaneous and averaged energy/flux table with the conservation law; the standing-wave counterexample with its two values; the spectral reading with $v_p$, $v_g$ and the vacuum limit; the Helmholtz and Poisson equations with the Sommerfeld condition; and all four gaps including the Brillouin expression.
