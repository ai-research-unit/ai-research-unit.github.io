# __The Spin-Half Path Integral in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-spin-half-path-integral-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin-$\frac12$ path integral is a sum over histories of coherent states on the sphere of directions, and its "kinetic" term is not a total derivative but the Wess–Zumino term $S_{WZ}=-\frac{h\theta_{\mathrm{sol}}}{4\pi}$ with $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ — one half the oriented solid angle, that is the geometric phase — whose saddle point is classical Larmor precession and whose coefficient is the spin, so that for a half-integer spin the instanton amplitudes cancel and tunnelling is quenched.

**Symbols:** $\varkappa_{\mathrm{stg}}=\tan\frac{\theta}{2}\exp(i\theta_{\mathrm{azm}})$ the stereographic coherent-state coordinate on $\mathbb{CP}^1$; $\lvert z\rangle$ the coherent state with Bloch vector $\vec u(z)$; $\epsilon=T/N$ the time slice; $G_{\mathrm{prop}}$ the propagator; $S$ the action; $S_{WZ}$ the Wess–Zumino term; $\theta_{\mathrm{sol}}$ the solid angle; $\theta_{\mathrm{act}}=\frac{2\pi\operatorname{Re}S}{h}$ the action angle; $\omega$ the symplectic form; $\tilde H_\Psi=-\frac{hf_{\mathrm{frq},L}}{2}i\vec u_t\cdot\mathbf e$ the Hamiltonian; $\gamma$ the gyromagnetic ratio; $c$ the speed of light.

## The Load-Bearing Ideas

### 1. The coherent-state integral and its measure

The coherent states $\lvert z\rangle=\frac{1}{\sqrt{1+\lvert z\rvert^{2}}}(\lvert+\rangle+z\lvert-\rangle)$ have overlap $\langle z_2\lvert z\rangle=\frac{1+\bar z_2z}{\sqrt{(1+\lvert z_2\rvert^{2})(1+\lvert z\rvert^{2})}}$ and resolution of identity $\mathbb 1=\frac{2}{\pi}\int_{\mathbb{CP}^1}\frac{d^{2}z}{(1+\lvert z\rvert^{2})^{2}}\lvert z\rangle\langle z\rvert$, the factor $2$ being $2s+1$ at $s=\frac12$. Discretising $[0,T]$ into $N$ slices of width $\epsilon=T/N$ and inserting the identity at each step with $\langle z_{k+1}\lvert\exp(-\frac{2\pi i\epsilon\tilde H_\Psi}{h})\rvert z_k\rangle\approx\langle z_{k+1}\lvert z_k\rangle\exp(-i\epsilon\langle z_k\lvert\tilde H_\Psi\rvert z_k\rangle\frac{2\pi}{h})$ gives the explicit propagator $G_{\mathrm{prop}}=\lim_{N\to\infty}(\frac{2}{\pi})^{N}\int\prod_{k=1}^{N-1}\frac{d^{2}z_k}{(1+\lvert z_k\rvert^{2})^{2}}\prod_{k=0}^{N-1}\langle z_{k+1}\lvert z_k\rangle\exp(-\frac{2\pi i\epsilon}{h}\langle z_k\lvert\tilde H_\Psi\rvert z_k\rangle)$, with $z_0=z_i$ and $z_N=z_f$.

### 2. The action contains the Wess–Zumino term

In the continuum limit the product of overlaps becomes $\exp(-\int_0^{T}\langle z\lvert\partial/\partial r'_t\rvert z\rangle dr'_t)=\exp(\frac{2\pi i}{h}S_{WZ})$, and the action is $S[z]=\int_0^{T}(i\frac{h}{2\pi}\langle z\lvert\partial/\partial r'_t\rvert z\rangle-\langle z\lvert\tilde H_\Psi(r'_t)\rvert z\rangle)dr'_t$, with $G_{\mathrm{prop}}=\int\mathcal D[z]\exp(i\theta_{\mathrm{act}})$. With $z=r\exp(i\theta_{\mathrm{azm}})$ at fixed $r$, $\langle z\lvert\partial/\partial r'_t\rvert z\rangle=\frac{\bar z\,dz/dr'_t-z\,d\bar z/dr'_t}{2(1+\lvert z\rvert^{2})}=\frac{id\theta_{\mathrm{azm}}/dr'_t\,r^{2}}{1+r^{2}}$, so the kinetic integrand is $-\frac{h}{2\pi}\frac{r^{2}}{1+r^{2}}d\theta_{\mathrm{azm}}/dr'_t=-\frac{h}{2\pi}\sin^{2}\frac{\theta}{2}d\theta_{\mathrm{azm}}/dr'_t$. Over a closed loop at fixed $\theta=\theta_0$ traversed once counterclockwise, $S_{WZ}=i\frac{h}{2\pi}\oint\langle z\lvert\partial/\partial r'_t\rvert z\rangle dr'_t=-2\pi\frac{h}{2\pi}\sin^{2}\frac{\theta_0}{2}=-\frac{h\theta_{\mathrm{sol}}}{4\pi}$ with $\theta_{\mathrm{sol}}=2\pi(1-\cos\theta_0)$ — the geometric phase of the loop. The identification was verified numerically for $\theta_0=0.4,\,1.0,\,1.57,\,2.2,\,2.9$, where $\int i\langle z\lvert dz/dr'_t\rangle dr'_t$ equals $-\theta_{\mathrm{sol}}/2$ for every value. This is the central structural fact: the kinetic term is not expressible in terms of the star $\vec u$ alone; it is the phase of the spinor.

### 3. The Hamiltonian term and the saddle point

For $\tilde H_\Psi=-\frac{hf_{\mathrm{frq},L}}{2}i\vec u_t\cdot\mathbf e=-\gamma B\tilde S_\Psi(\vec u_t)$ the coherent-state expectation is $\langle z\lvert\tilde H_\Psi\rvert z\rangle=-\frac{hf_{\mathrm{frq},L}}{2}\vec u(z)\cdot\vec u_t$, the classical Zeeman energy, so $S[z]=\int_0^{T}[-\frac{h}{2\pi}\sin^{2}\frac{\theta}{2}d\theta_{\mathrm{azm}}/dr'_t+\frac{hf_{\mathrm{frq},L}}{2}\vec u(z)\cdot\vec u_t]dr'_t$, the first term geometric and the second dynamical. The Wess–Zumino term supplies the symplectic structure: its geometric part is a one-form in the star coordinates with $\omega=-\frac{h}{4\pi}\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$, which is $\frac{h}{2\pi}$ times the Berry curvature. The resulting equation is $d\vec s_\Psi/dr'_t=\frac{\gamma}{c}\vec s_\Psi\times\vec B=\frac{\omega_L}{c}\vec s_\Psi\times\vec u_t$ with $\lvert\vec s_\Psi\rvert=1$ — the Larmor/Bloch precession of the classical spin vector, which is the saddle point. The pair $(\omega,\langle H\rangle)$ makes the sphere a one-degree-of-freedom phase space, and the path integral is its quantisation.

### 4. The spinor integral over the double cover

The same propagator is a Grassmann integral $G_{\mathrm{prop}}=\int\mathcal D\tilde\Xi^{\dagger}\mathcal D\tilde\Xi\,\exp(i\theta_{\mathrm{act}})$ with $S=\int(\frac{ih\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}d\tilde\Xi}{2\pi dr'_t}-\langle\tilde\Xi\lvert\tilde H_\Psi\rvert\tilde\Xi\rangle)dr'_t$, subject to $\tilde\Xi^{\dagger}iR_{\mathrm{axf},\vec e_x}\tilde\Xi=1$, which fixes the purity of the state. The two forms are related by $\varkappa_{\mathrm{stg}}=\tilde\Xi_2/\tilde\Xi_1$, the stereographic coordinate of the Majorana construction; the spinor carries four real parameters, the constraint and the projection leaving the sphere. In the algebra the coherent state is the idempotent $\tilde\Pi_{\mathrm{id},1}(\vec u(z))$, so the coherent-state integral is an integral over the sphere of idempotents with energy $2\operatorname{Sc}(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*})$, and the Wess–Zumino term is the central phase of the rotor along the path. The double cover is the two formulations: the idempotent integral is the sphere, the spinor integral its double cover, and the Wess–Zumino term the fibre — the obstruction to writing the action purely in terms of the idempotent.

### 5. Why the phase's imaginary unit must be central

A path contributes a **phase**, so the weight needs a root of $-1$. The algebra has two kinds — $\pm i$ (central) and the unit pure quaternions $\vec u$ — and only the central one works, for three reasons.

**The generator need not be anti-Hermitian.** With $J=\vec e_z$ and $\tilde H_\Psi=i\vec e_x$, $J\tilde H_\Psi=\vec e_z(i\vec e_x)=i\vec e_y$ is Hermitian, not anti-Hermitian, and $\exp(-i\pi\vec e_y)=\cosh\pi\,e_t-i\sinh\pi\,\vec e_y\neq e_t$: the norm is not preserved.

**The phase is not global — and this is the reason specific to the path integral.** Under $\vec e_\imath\mapsto-i\sigma_\imath$, $\exp(\vec e_z\theta)\mapsto\operatorname{diag}(e^{-i\theta},e^{+i\theta})$: the two spin components acquire **opposite** phases. That is a spin rotation, not a phase — it moves the state on the Bloch sphere rather than leaving it in its ray. A path must contribute one phase, and only the centre supplies one.

**The choice would be extra input.** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ contains $\mathbb{C}$ by construction; a real non-central root is a point of the Bloch sphere, so using it fixes a preferred axis the algebra does not supply — Adler's observation that a quaternionic theory must choose a complex structure.

**Qualification.** A *fixed* $J$ does not destroy interference — two paths still combine to $2\cos(\delta S/(h/2\pi))$ times a unit element of $\operatorname{span}\{e_t,J\}$. What fails is **canonicity and uniformity**: the phase lives in a chosen plane, the amplitude is a quaternion, and the plane is an input.

### 6. The topological term and the quenching of tunnelling

The Wess–Zumino term cannot be written as the integral of a local function of $\vec u$ alone, because the symplectic form of the sphere is not exact: $\lvert\int_{S^{2}}\omega\rvert=2\pi\frac{h}{2\pi}$, the flux of a unit charge, and the Chern number of the spin-$\frac12$ band is non-zero. It is a theta term whose coefficient is the spin $s$ in units of $\frac{h}{2\pi}$; for spin-$\frac12$ the coefficient gives the half-integer phase $\theta_{\mathrm{sol}}/2$. For a spin in a field with easy-axis anisotropy the classical ground states are two opposite directions and tunnelling between them is an instanton; the on-shell action contains the Wess–Zumino term with an imaginary part proportional to the solid angle swept. For a half-integer spin that imaginary part is an odd multiple of $i\pi$, so the two instanton amplitudes cancel and tunnelling is quenched; for an integer spin the phase is a multiple of $2\pi$ and tunnelling survives — the Kramers-degeneracy statement in path-integral language, which the framework reproduces and does not alter. Not claimed: the Hamiltonian, the field and the initial and final states are external data — the path integral represents the dynamics, it does not supply it.

### 7. The fermionic Gaussian is a Pfaffian, and the pairing must exist

The Grassmann integral gives $\mathrm{Pf}(A)=\pm\sqrt{\det A}$ — **the Pfaffian, not the determinant**. The antisymmetric form is supplied by $\flat=-*$ on the odd part, so **the pairing is a fact about the involution, not about a measure**. The sign is the ordering parity, so one evaluation contains **both Majorana parity sectors**.

### 8. The labels cannot be numbers

A bosonic coherent state is labelled by a complex number, and that is what turns operators into derivatives. A fermionic one cannot be: its eigenvalue must anticommute with the operator, so the label is a Grassmann number with $\xi^{2}=0$ and no numerical value. The coherent state itself is an algebra element, but the **label is outside** $\mathbb{B}$ — the algebra has no nilpotent that anticommutes with everything — so the fermionic integral runs over a Grassmann algebra attached to the module, not over a subset of the algebra. At finite temperature the same fact is the antiperiodic boundary condition of the fermionic trace.

## Five-Sentence Summary

1. The spin-$\frac12$ propagator is a path integral over coherent states on $\mathbb{CP}^1$ with the invariant measure $\frac{2}{\pi}\frac{d^{2}z}{(1+\lvert z\rvert^{2})^{2}}$.
2. Its kinetic term is the Wess–Zumino term, equal to $-\frac{h\theta_{\mathrm{sol}}}{4\pi}$ over a closed loop, one half the oriented solid angle, verified at five values of $\theta_0$.
3. Varying the action with symplectic form $\omega=-\frac{h}{4\pi}\sin\theta\,d\theta\wedge d\theta_{\mathrm{azm}}$ gives the Larmor precession $d\vec s_\Psi/dr'_t=\frac{\gamma}{c}\vec s_\Psi\times\vec B$.
4. The equivalent Grassmann spinor integral lives on the double cover, related to the coherent-state form by $\varkappa_{\mathrm{stg}}=\tilde\Xi_2/\tilde\Xi_1$.
5. The Wess–Zumino term is a theta term with coefficient the spin, quenching half-integer tunnelling while integer tunnelling survives.

## One-Sentence Version

The spin path integral's non-total-derivative kinetic term is the geometric phase, its saddle point is Larmor precession, and its topological coefficient is the spin.

## What This Simplification Omits

- The introduction's list of six established results in full; the open questions; the notation table and further reading; the detailed does/does-not inventory.

Kept: the claim; the symbol list; the measure and discretised integral; the Wess–Zumino computation with its numerical verification; the Hamiltonian term, symplectic form and saddle-point equation; the spinor form and the double-cover reading; the three reasons a non-central root cannot serve as the phase's imaginary unit — the non-anti-Hermitian generator with $\cosh\pi$, the $\operatorname{diag}(e^{-i\theta},e^{+i\theta})$ relative phase, and the extra input — with the interference qualification; and the theta-term and quenching consequences with the external-data caveat.
