# __Geometric Phases of Non-Relativistic Spin in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/geometric-phases-of-non-relativistic-spin-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** For a spin-$\frac12$ whose Bloch vector is carried around a closed curve, the state returns but the spinor returns only up to the geometric phase $\gamma_{\mathrm{geo}}=-\frac12\theta_{\mathrm{sol}}{}_{\mathrm{sgn}}$, one half the oriented solid angle of the curve — a phase carried by the spinor, absent from the idempotent, and organised in the algebra as a central phase multiplying a rotor.

**Symbols:** $\tilde\Xi$ the spinor; $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\frac12(e_t\pm i\vec u)$; $\tilde\varpi_\Psi=\frac12(e_t+i\vec s_\Psi)$; $\theta_{\mathrm{dgp}}$ the dynamical angle; $\gamma_{AA}$ the Aharonov–Anandan phase; $\gamma_{\mathrm{geo}}$ the geometric phase; $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ the solid angle of a cone of half-angle $\theta_0$, with oriented value $\theta_{\mathrm{sol}}{}_{\mathrm{sgn}}=\pm\theta_{\mathrm{sol}}$; $\omega_L=\gamma B$ the Larmor frequency; $T=2\pi/\omega_L$ the precession period; $\theta_{\mathrm{blc}}$ the Bloch-vector turning angle; $\Omega_{\mathrm{eff}}$ the rotating-frame rate; $\operatorname{Sc}$ the scalar part.

## The Load-Bearing Ideas

### 1. Two phases, separated by a subtraction

Under a time-independent Hamiltonian the state acquires $\tilde\Xi(T)=\exp(-i\theta_{\mathrm{dgp}})\tilde\Xi(0)$ with $\theta_{\mathrm{dgp}}=\frac{2\pi}{hc}ET$, the dynamical phase, proportional to duration. For a cyclic solution with total phase $\theta_{\mathrm{pha},\mathrm{tot}}$, the Aharonov–Anandan phase is $\gamma_{AA}=\theta_{\mathrm{pha},\mathrm{tot}}+\frac{2\pi}{hc}\int_0^{T}\langle\tilde\Xi\lvert\tilde H_\Psi\rvert\tilde\Xi\rangle dr'_t$: well defined for any cyclic evolution, adiabatic or not, invariant under rephasing, and depending on the curve in projective space rather than on its speed. In the algebra the energy integral is $\langle\tilde H_\Psi\rangle=\operatorname{Sc}(\tilde\varpi_\Psi\tilde H_\Psi^{*})/\operatorname{Sc}(\tilde\varpi_\Psi)$ and the total phase is $\arg 2\operatorname{Sc}(\tilde\Xi(0)^{\dagger}\tilde\Xi(T))$, so the subtraction removes exactly the energy-accounted part. Slow transport of the Hamiltonian makes this the Berry phase $\oint\mathcal A$ with $\mathcal A=i\langle n(R)\lvert d\rvert n(R)\rangle$.

### 2. The exact precessing spin gives $\pi(1-\cos\theta_0)$

Take $\tilde H_\Psi=-\frac{hf_{\mathrm{frq},L}}{2}i\vec e_z$ with $\omega_L=\gamma B>0$ and prepare the spin along $\vec u_y=(\sin\theta_0,0,\cos\theta_0)$, so its Bloch vector precesses on a cone of half-angle $\theta_0$ about $\vec u_z$ and returns at $T=\frac{2\pi}{\omega_L}$. In the matrix representation $\tilde\Xi(0)=(\cos\frac{\theta_0}{2},\sin\frac{\theta_0}{2})^{T}$ and $U(T)=\exp(\frac{i}{2}\omega_LT\sigma_3)=\exp(i\pi\sigma_3)=-I_2$, so the total phase is $\pi$ and $\tilde\Xi(T)=-\tilde\Xi(0)$. The dynamical integral is elementary since $\langle\sigma_3\rangle=\cos\theta_0$ is conserved, giving $-\frac{\omega_L}{2}\cos\theta_0T=-\pi\cos\theta_0$, hence $\gamma_{AA}=\pi-\pi\cos\theta_0=\pi(1-\cos\theta_0)=\frac{\theta_{\mathrm{sol}}}{2}$ with $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$. The traversal is clockwise seen from $+\vec u_z$, so $\theta_{\mathrm{sol}}{}_{\mathrm{sgn}}=-\theta_{\mathrm{sol}}$ and the general formula returns $\gamma_{\mathrm{geo}}=+\frac{\theta_{\mathrm{sol}}}{2}$; as $\theta_0\to0$ or $\theta_0\to\pi$ the curve degenerates and the geometric phase vanishes.

### 3. Half the solid angle, with three consequences

The general formula is $\gamma_{\mathrm{geo}}=-\frac12\theta_{\mathrm{sol}}{}_{\mathrm{sgn}}(\mathcal{C})$, with the solid angle counted positive for traversal in the right-hand sense about the outward normal of the cap; the factor $\frac12$ is the spin-$\frac12$ value (for spin $s$ it would be $s$ times the solid angle, with a sign). The formula is reparametrisation invariant, defined modulo $2\pi$, and sign-sensitive: reversing the traversal reverses the sign. Because the idempotent is quadratic in the spinor, $\tilde\Pi_{\mathrm{id}}=\tilde\Xi\tilde\Xi^{\dagger}/(2\operatorname{Sc}(\tilde\Xi^{\dagger}\tilde\Xi))$, a phase $\tilde\Xi\mapsto e^{i\theta_{\mathrm{cen}}}\tilde\Xi$ cancels between $\tilde\Xi$ and $\tilde\Xi^{\dagger}$: the Bloch ball records exactly the object in which the geometric phase is absent.

### 4. The holonomy as a rotor plus a central phase

Over a closed loop the evolution is $\tilde U=\exp(i\theta_{\mathrm{cen}})\tilde u$ with $\tilde u=\exp(-\frac12\theta_{\mathrm{blc}}\vec u_x)=\cos\frac{\theta_{\mathrm{blc}}}{2}e_t-\sin\frac{\theta_{\mathrm{blc}}}{2}\vec u_x$, where $\theta_{\mathrm{blc}}$ is the angle the Bloch vector is turned. The rotor $\tilde u\in\mathbb B_H$ rotates the Bloch vector and is observable through the state's orientation; the central phase $\exp(i\theta_{\mathrm{cen}})\in\mathbb B_C$ multiplies the spinor and carries the dynamical part $\exp(-\frac{2\pi i}{hc}\int\langle\tilde H_\Psi\rangle dr'_t)$, observable only through interference with another amplitude. The AA phase is the statement that for spin-$\frac12$ the spinor phase and the loop's geometry are locked: the geometric phase is one half the oriented solid angle. The same connection extends to non-cyclic paths by the Pancharatnam rule $\arg\langle\tilde\Xi_1\lvert\tilde\Xi_2\rangle=\arg2\operatorname{Sc}(\tilde\Xi_1^{\dagger}\tilde\Xi_2)$, covariant under rephasing.

### 5. Double cover: $4\pi$ periodicity

A full $2\pi$ rotation returns the idempotent, $\tilde u(2\pi)\tilde\Pi_{\mathrm{id},1,2}(\vec u_x)\tilde u(2\pi)^{*}=\tilde\Pi_{\mathrm{id},1,2}(\vec u_x)$ with $\tilde u(2\pi)=\exp(-\pi\vec e_z)=-e_t$, but acts on the spinor as multiplication by $-e_t$; only a rotation by $4\pi$ is the identity on the spinor. In the algebra this is the statement that the group realised on the spinor is $\mathrm{SU}(2)$, the double cover of the $\mathrm{SO}(3)$ realised on the state. At $\theta_0=\pi/2$ the phase after one period is exactly $\pi$, and the sign is the one neutron interferometry reveals.

### 6. Arbitrary rotation rate interpolates between adiabatic and sudden

For a field direction rotating about $\vec u_z$ at $\omega$ with $\vec u_x(r'_t)=(\sin\theta_0\cos(\omega r'_t/c),-\sin\theta_0\sin(\omega r'_t/c),\cos\theta_0)$, the corotating-frame Hamiltonian is $\tilde H_{\Psi,R}=-\frac{h}{4\pi}[(\omega_L\cos\theta_0-\omega)i\vec e_z+\omega_L\sin\theta_0\,i\vec e_x]$ with $\vec h_{\mathrm{eff}}=(\omega_L\sin\theta_0,0,\omega_L\cos\theta_0-\omega)$ and $\Omega_{\mathrm{eff}}=\sqrt{\omega_L^{2}+\omega^{2}-2\omega\omega_L\cos\theta_0}$. Adiabatic limit $\omega\ll\omega_L$: $\Omega_{\mathrm{eff}}\to\omega_L$, $\vec h_{\mathrm{eff}}\to\omega_L\vec u_x(0)$, the spin follows the instantaneous eigenstate and the holonomy is the solid-angle phase. Sudden limit $\omega\gg\omega_L$: $\Omega_{\mathrm{eff}}\to\omega$, the effective field is dominated by the $-\omega$ term, the spin cannot follow, and the geometric phase is suppressed. At resonance $\omega=\omega_L\cos\theta_0$ the longitudinal component vanishes, $\vec h_{\mathrm{eff}}=\omega_L\sin\theta_0\vec u_x$, and the spin precesses about an equatorial axis. Not claimed: the split, the AA and Berry phases, the solid-angle formula, the $4\pi$ periodicity and the rotating-field structure are all standard, and no deviation is claimed.

## Five-Sentence Summary

1. The dynamical phase is proportional to duration, and subtracting the energy integral from the total phase leaves the Aharonov–Anandan phase.
2. For a spin precessing on a cone of half-angle $\theta_0$ the AA phase is exactly $\pi(1-\cos\theta_0)=\theta_{\mathrm{sol}}/2$, with $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$.
3. In general the geometric phase is $-\frac12$ the oriented solid angle, reparametrisation invariant, defined modulo $2\pi$ and sign-sensitive.
4. The spinor carries the phase while the idempotent does not, and the holonomy is a central phase times a rotor, with $2\pi$ returning the state but only $4\pi$ the spinor.
5. A field rotating at arbitrary rate interpolates between the adiabatic solid-angle holonomy and the sudden limit through $\Omega_{\mathrm{eff}}=\sqrt{\omega_L^{2}+\omega^{2}-2\omega\omega_L\cos\theta_0}$.

## One-Sentence Version

The geometric phase of a spin is the holonomy of its spinor — one half the oriented solid angle — carried as a central phase beside a rotor, invisible in the idempotent and exact for a precessing spin.

## What This Simplification Omits

- The introduction's advance list; the Berry connection and curvature derivations; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the dynamical/AA split; the exact precessing-spin computation; the solid-angle formula with its consequences; the rotor-plus-central-phase reading with Pancharatnam extension; the $4\pi$ statement; and the rotating-field effective rate with its three limits.
