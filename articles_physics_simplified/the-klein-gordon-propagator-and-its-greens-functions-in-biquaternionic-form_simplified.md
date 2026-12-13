# __The Klein–Gordon Propagator and Its Green's Functions in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Because the Klein–Gordon operator $\Box_\Phi-4\pi^2\nu_m^2$ is a central scalar element, every Green's function is a central scalar times $e_t$ — the whole construction is the scalar construction tensored with the identity on the state module — and the framework's genuine contribution is to identify the light cone with the zero-divisor cone and the mass shell with a level set of the biquaternion norm, while the choice among the four kernels remains a physical boundary condition the algebra does not make.

**Symbols:** $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=\Delta_\Phi-\partial^2/\partial r_t^{\prime 2}$; $\nu_m=m$; $\tilde P_\Phi=i\omega e_t+2\pi\vec\nu_\Phi$; $\tilde R_\Phi=ir_t^{\prime}e_t+\vec r$; $\nu_t^{\prime}=\omega/(2\pi)$; $N=-\omega^2+|\vec p|^2/(h^2/4\pi^2)$ the wave-number norm; $\Omega_{\vec p}=\sqrt{4\pi^{2}\vec p^{2}+4\pi^2\nu_m^2}$; $r_x^2=-r_t^{\prime 2}+\vec r^2$ the invariant; $\mathrm{H}_{\mathrm{hvs}}$ the step function; $J_1$, $K_1$ the Bessel functions; $G_R$, $G_A$, $G_C$, $G_F$, $G_E$ the retarded, advanced, commutator, Feynman and Euclidean kernels.

## The Load-Bearing Ideas

### 1. The operator, its symbol, and the defining equation

On a plane wave the substitution $\partial/\partial r_t^{\prime}\to-i\omega$ and $\partial/\partial R_{\imath}\to ik_{\imath}$ gives $\Box_\Phi\mapsto4\pi^2\nu_t^{\prime 2}-4\pi^2\nu_\Phi^2$, so $\Box_\Phi-4\pi^2\nu_m^2\mapsto4\pi^2(\nu_t^{\prime 2}-\nu_\Phi^2-\nu_m^2)$, vanishing precisely on the mass shell $\langle\tilde\Upsilon_\Phi\rangle_\natural=-\nu_m^2$, equivalently $\nu_t^{\prime 2}=\nu_\Phi^2+\nu_m^2$ — the level set of the biquaternion norm at the fixed negative value $-\nu_m^2$, a two-sheeted hyperboloid.

The defining equation is fixed once: $(\Box_\Phi-4\pi^2\nu_m^2)G(\tilde R_\Phi)=-\delta^{(4)}(\tilde R_\Phi)$ with $\delta^{(4)}=\delta(r_t^{\prime})\delta^{(3)}(\vec r)$, the convolution using the physical measure $d^3y\,dr_{t,2}^{\prime}$; and the article works with $\Box_\Phi-4\pi^2\nu_m^2$ and never with $-\Box_\Phi+4\pi^2\nu_m^2$, so the momentum amplitude is $G(\omega,\vec p)=\frac{1}{4\pi^{2}\vec p^{2}+4\pi^2\nu_m^2-\omega^2}=\frac{1}{N+4\pi^2\nu_m^2}$, with the pole at $N=-4\pi^2\nu_m^2$.

### 2. The poles and the four prescriptions

The denominator vanishes at $\omega=\pm\Omega_{\vec p}$, and the on-shell energy $\frac{1}{2\pi}\Omega_{\vec p}$ is the one on the mass shell, which is a rapidity — $p=m\sinh\theta_{\mathrm{rap}}$, $\Omega_{\vec p}=m\cosh\theta_{\mathrm{rap}}$; $\frac{1}{2\pi}\Omega_{\vec p}=\sqrt{\vec p^2+m^2}$ is the usual relativistic energy; the four kernels differ only in how the real axis is deformed, and the displacements were checked explicitly with $\delta=\epsilon/(2\Omega_{\vec p})$. The prescription, denominator and support are as follows.

| Prescription | Denominator | Poles | Support |
| --- | --- | --- | --- |
| Retarded | $4\pi^{2}\vec p^{2}+\nu_m^2-(\omega+i\epsilon)^2$ | $\omega=\pm\Omega_{\vec p}-i\epsilon$ | future cone |
| Advanced | $4\pi^{2}\vec p^{2}+\nu_m^2-(\omega-i\epsilon)^2$ | $\omega=\pm\Omega_{\vec p}+i\epsilon$ | past cone |
| Feynman | $4\pi^{2}\vec p^{2}+\nu_m^2-\omega^2-i\epsilon$ | $\omega=+\Omega_{\vec p}-i\delta$, $\omega=-\Omega_{\vec p}+i\delta$ | whole space, causal |
| Principal value | $\mathrm{P}\frac{1}{\Omega_{\vec p}^2-\omega^2}$ | on the axis | on the cone |

The frequency integral for the retarded displacement gives $\frac{1}{2\pi}\int d\omega\frac{e^{-i\theta_{\mathrm{pwt}}}}{4\pi^{2}\vec p^{2}+\nu_m^2-(\omega+i\epsilon)^2}=\mathrm{H}_{\mathrm{hvs}}(r_t^{\prime})\frac{\sin(\Omega_{\vec p}r_t^{\prime})}{\Omega_{\vec p}}$, and vanishes for $r_t^{\prime}<0$ because the contour closes above — the retarded kernel has support only in the future. For the Feynman displacement both poles contribute and the result, $\frac{ic}{2\Omega_{\vec p}}e^{-i\theta_{\mathrm{prp}}}$, is even in $r_t^{\prime}$.

### 3. The retarded kernel in position space

Differentiating the Bessel integral and using $J_0^{\prime}(z)=-J_1(z)$ gives the volume term $G_{\mathrm{rgs},R}(r_t^{\prime},r)=-\mathrm{H}_{\mathrm{hvs}}(r_t^{\prime})\frac{2\pi\nu_m}{4\pi\sqrt{-r_x^2}}J_1(2\pi\nu_m\sqrt{-r_x^2})$ for $-r_x^2=r_t^{\prime 2}-r^2>0$, and adding the cone's delta term: $G_R(\tilde R_\Phi)=\frac{\mathrm{H}_{\mathrm{hvs}}(r_t^{\prime})}{2\pi}[\delta(r_x^2)-\frac{2\pi\nu_m}{2\sqrt{-r_x^2}}J_1(2\pi\nu_m\sqrt{-r_x^2})\mathrm{H}_{\mathrm{hvs}}(-r_x^2)]$ with $r_x^2=-r_t^{\prime 2}+\vec r^2$. The delta term is the massless kernel and the Bessel term the massive correction, restricted to the cone's interior by the step.

Three checks: as $\nu_m\to0$ the Bessel term vanishes and only $\frac{\mathrm{H}_{\mathrm{hvs}}(r_t^{\prime})}{2\pi}\delta(r_x^2)$ remains, converting to a radial delta by the light-cone Jacobian; inside the cone the Bessel form satisfies the homogeneous equation, because the only source is at the origin; and the series for $J_1$ reproduces $J_1(1)=0.4400505857$ and $J_1(2)=0.5767248078$ to ten digits. The Jacobian: on the future cone $|\partial r_x^2/\partial r|_{r=r_t^{\prime}}=2r_t^{\prime}$, so $\delta(r_x^2)=\frac{1}{2r_t^{\prime}}\delta(r-r_t^{\prime})=\frac{1}{2r}\delta(r_t^{\prime}-r)$ and hence $\frac{1}{2\pi}\delta(r_x^2)=\frac{1}{4\pi r}\delta(r_t^{\prime}-r)$, its coefficient checked numerically to twelve digits.

### 4. The advanced kernel, and the boundary condition

The advanced displacement reverses both pole shifts and gives the mirror kernel $G_A(\tilde R_\Phi)=G_R(-r_t^{\prime},\vec r)=\frac{\mathrm{H}_{\mathrm{hvs}}(-r_t^{\prime})}{2\pi}[\delta(r_x^2)-\frac{2\pi\nu_m}{2\sqrt{-r_x^2}}J_1(2\pi\nu_m\sqrt{-r_x^2})\mathrm{H}_{\mathrm{hvs}}(-r_x^2)]$, supported on the past cone. It solves the same defining equation as $G_R$, and their difference $G_R-G_A=\frac{\mathrm{sgn}(r_t^{\prime})}{2\pi}[\delta(r_x^2)-\frac{2\pi\nu_m}{2\sqrt{-r_x^2}}J_1(2\pi\nu_m\sqrt{-r_x^2})\mathrm{H}_{\mathrm{hvs}}(-r_x^2)]$ is supported on the closed cone and is not zero. So the defining equation alone does not select a kernel — the selection is a boundary condition, the retarded one being the no-incoming-radiation condition. Both kernels are complex scalars times $e_t$, and so is their difference.

### 5. Microcausality and the Pauli–Jordan function

The commutator function is $G_C=G_R-G_A$, normalized so that $[\tilde\Xi(\tilde R_\Phi),\tilde\Xi^{*}(\tilde R_{\Phi,2})]=G_C(\tilde R_\Phi-\tilde R_{\Phi,2})e_t$, the overall constant being a convention. Microcausality: for spacelike separation $r_x^2>0$, two things happen at once — the step $\mathrm{H}_{\mathrm{hvs}}(-r_x^2)$ vanishes and the delta is off its support — so $G_C=0$ and the field operators commute; for timelike separation the step is $1$ and the Bessel term contributes, so $G_C$ does not vanish. The support statement can be read without the Bessel function: the commutator is a difference of two kernels whose pole displacements place them respectively on the future and past cones. What the algebra contributes: the commutator is a central scalar times $e_t$ with no non-central part, because the field and the kernel are central, and the light cone supporting $G_C$ is the zero-divisor cone $\langle\tilde R_\Phi\rangle_\natural=0$.

### 6. The Feynman propagator, the Euclidean kernel, and composition

The Feynman propagator has its poles displaced to opposite sides; for spacelike separations it is the Wick-rotated Euclidean kernel, $G_E(\tilde Q_E)=\int d^4p_E\frac{e^{ip_E\cdot x_E}}{\vec p_E^2+4\pi^2\nu_m^2}=\frac{2\pi\nu_m}{4\pi^2\sqrt{\rho_E^2}}K_1(2\pi\nu_m\sqrt{\rho_E^2})$ with $\rho_E^2=x_E^2$, which decays exponentially at large spacelike separation with range $\nu_m=m$, the Compton wavelength. Composition: $(\Box_\Phi-4\pi^2\nu_m^2)G_F=-\delta^{(4)}$ and $\int d^3y\,dr_{t,2}^{\prime}G_F(\tilde R_\Phi-\tilde R_{\Phi,2})[-(\Box_\Phi-4\pi^2\nu_m^2)]\delta^{(4)}(\tilde R_{\Phi,2}-\tilde Q_3)=\delta^{(4)}(\tilde R_\Phi-\tilde Q_3)$, the operator acting on the delta and not on a second propagator, so that two propagators with one operator insertion return a single propagator.

### 7. The biquaternion reading

The kernel is central and the module is a spectator: every Green's function is a central scalar times $e_t$, and the construction is the scalar construction tensored with the identity on the state module — not a deficiency but the exact statement of spin $0$, a scalar field having no internal index for a non-central kernel to act on. The singular loci are the biquaternion norm's geometry: the light cone is the zero-divisor cone $\langle\tilde R_\Phi\rangle_\natural=0$ of the material sector, the mass shell the level set $\langle\tilde P_\Phi\rangle_\natural=-4\pi^2\nu_m^2$, and the poles, the retarded support, the commutator's vanishing and the Euclidean range are all faces of one object, the biquaternion norm read on $\mathbb{B}_\Phi$. The causal boundary condition is physical, not algebraic: the equation admits both kernels and the algebra is indifferent, the retarded choice being a physical input, and the framework locates the choice in the direction of the $i\epsilon$ displacement along $ir_t^{\prime}$ but does not derive it. The derivation is a transcription of standard scalar field theory into the framework's notation, the genuinely biquaternionic content lying in the identification of cone and shell with the biquaternion norm, and in the proof that nothing else of the algebra enters.

## Five-Sentence Summary

1. The operator is a central scalar, so every Green's function is a central scalar times $e_t$ and the state module is a spectator.
2. Its symbol vanishes on the mass shell, a level set of the biquaternion norm, and the defining equation is fixed with the negative delta.
3. The four kernels differ only by pole displacement, the retarded one having future-cone support and the advanced one past-cone support.
4. The retarded kernel is a cone delta plus a Bessel volume term, and the difference of the two kernels is the commutator function, which vanishes at spacelike separation.
5. The Feynman kernel gives the Euclidean Yukawa tail of range $\nu_m$, and the choice of kernel is a physical boundary condition the algebra does not supply.

## One-Sentence Version

Every biquaternion Klein–Gordon Green's function is a central scalar times $e_t$, and the algebra's real contribution is to identify the light cone and the mass shell with the biquaternion norm, leaving the choice of kernel to physics.

## What This Simplification Omits

- The open questions, the summary, the notation table, the further reading, and the detailed angular-integral reduction and contour bookkeeping.

Kept: the claim; the symbol list; the symbol computation with the mass shell; the defining equation with its measure and the amplitude's two forms; the pole locations and on-shell energy with $\delta=\epsilon/(2\Omega_{\vec p})$; the full four-prescription table; both frequency integrals and the future support; the volume term and the full boxed retarded kernel; all three checks including both Bessel reference values to ten digits; the light-cone Jacobian and its twelve-digit check; the advanced kernel and the nonzero difference with the boundary-condition conclusion; the commutator normalization, both microcausality halves, and the zero-divisor cone; the Euclidean kernel with $K_1$ and the Compton range; the composition identity; and the full biquaternion reading, including the spectator module, the norm's geometry, and the physical-not-algebraic boundary condition.
