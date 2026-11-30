# __The Classical Spinning Particle: The Bargmann–Michel–Telegdi Equation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The spin of a classical charged particle obeys the two-term Bargmann–Michel–Telegdi equation $\frac{dS_\imath}{d\tau}=\frac{ϙ}{m}[\frac{g}{2}\sum_\jmath F_{\imath\jmath}S_\jmath-(\frac{g}{2}-1)\frac{1}{c^{2}}v_\imath B]$, and the biquaternion algebra fixes the equation's structure — two terms and no others, with coefficients tied by orthogonality — while leaving $g$ to the particle.

**Symbols:** $\tilde V_\Phi=\gamma(ice_t+\vec v)$ the four-velocity with $\langle\tilde V_\Phi\rangle_{\natural}=-c^{2}$; $\tilde S_\Psi=iS_0e_t+\vec S_{\mathrm{vec}}\in\mathbb{B}_\Phi$ the spin four-vector with $\langle\tilde S_\Psi,\tilde V_\Phi\rangle=\mathrm{Sc}(\tilde S_\Psi\tilde V_\Phi^{\natural})=0$; $\vec s$ the rest-frame spin, $S_0=\vec S_{\mathrm{vec}}\cdot\vec v/c$; $F$ the field strength with components $F_{tk}=E_\imath/c$, $F_{j\imath}=\epsilon_{j\imath l}B_l$; $B=\sum_{k,\jmath}S_\imath F_{k\jmath}v_\jmath$ the invariant spin–field–velocity scalar; $ϙ=-q$ the charge letter, $m$ the mass, $\tau$ proper time; $g$ the gyromagnetic factor, $\gamma_g=gϙ/2m$ and $\vec\mu=\gamma_g\vec s$; $\mathrm{F}(\tilde V_\Phi)=-\frac{1}{c}P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$ the field action with $P_{\mathbb{B}_\Phi}(\tilde Q)=\frac12(\tilde Q-\tilde Q^{*})$; $\langle\tilde S_\Psi\rangle_{\natural}=\vec s^{2}$ the invariant magnitude; $\vec\omega_L$ the Larmor rate, $\vec\omega_T$ the Thomas rate.

## The Load-Bearing Ideas

### 1. The spin is a four-vector orthogonal to the four-velocity

Orthogonality, $\mathrm{Sc}(\tilde S_\Psi\tilde V_\Phi^{\natural})=0$, is what makes the spin a property of the particle rather than of the frame: it says the time component vanishes in the momentary rest frame. It solves for that component, $S_0=\vec S_{\mathrm{vec}}\cdot\vec v/c$, so the four components carry exactly the three of the rest-frame spin $\vec s=\tilde U_{\mathrm{lor},\vec v}\tilde S_\Psi\tilde U_{\mathrm{lor},\vec v}^{*}|_{\mathrm{vec}}$. The magnitude $\langle\tilde S_\Psi\rangle_{\natural}=\vec s^{2}$ is a Lorentz invariant, constant on any solution, the classical counterpart of the fixed spin quantum number $\frac{h}{4\pi}$. The moment is $\vec\mu=\gamma_g\vec s$ with $\gamma_g=gϙ/2m$, defined in the instantaneous rest frame, whose covariant completion is the pair $(\tilde S_\Psi,\gamma_g)$. The spin vector is the classical intrinsic angular momentum, not the little-group quantum number, which only fixes its magnitude; the spin-tensor description $S_\imath=\frac{1}{2c}\epsilon_{\imath\jmath\rho\sigma}v_\jmath S_{\rho\sigma}$ makes orthogonality automatic and is the one that extends to extended bodies.

### 2. Two structures, and only two

The right side must be a four-vector, linear in $F$ and $S$, and the available contractions are $(F\cdot S)_\imath=\sum_\jmath F_{\imath\jmath}S_\jmath$ and $(F\cdot v)_\imath=\sum_\jmath F_{\imath\jmath}v_\jmath$ with $\sum_{\imath,\jmath}F_{\imath\jmath}v_\imath v_\jmath=0$ by antisymmetry; the relevant scalar is $B=\sum_{k,\jmath}S_\imath F_{k\jmath}v_\jmath$, and $S_\imath$ itself is excluded because it would change the fixed invariant $\langle\tilde S_\Psi\rangle_{\natural}$. So the ansatz is $\frac{dS_\imath}{d\tau}=\frac{ϙ}{m}[\alpha(F\cdot S)_\imath+\beta v_\imath B]$ with $\alpha,\beta$ dimensionless, and the magnitude is preserved automatically. Orthogonality forces one relation: using $m\,du_\imath/d\tau=ϙ\sum_\jmath F_{\imath\jmath}v_\jmath$ and $\sum_{\imath,\jmath}v_\imath F_{\imath\jmath}S_\jmath=-B$, one gets $v_\imath dS_\imath/d\tau=-\frac{ϙ}{m}(\alpha+\beta c^{2})B$, while $0=\frac{d}{d\tau}\langle\tilde S_\Psi,\tilde V_\Phi\rangle$ gives $-\frac{ϙ}{m}B$, hence $\alpha+\beta c^{2}=1$ and $\beta=(1-\alpha)/c^{2}$. Orthogonality is thus preserved identically, for every field, by a one-parameter family; the second coefficient is not independent.

### 3. The rest-frame torque fixes the remaining coefficient

In the instantaneous rest frame $v_\imath=(c,\mathbf{0})$, $\tilde S_\Psi=(0,\vec s)$, the second term vanishes, and the field term gives $\frac{d\vec s}{d\tau}=\frac{ϙ}{m}\alpha\,\vec s\times\vec B$ because $S_0=0$ removes the electric contribution. Matching the gyromagnetic torque $\frac{d\vec s}{d\tau}=\gamma_g\vec s\times\vec B=(gq/2m)\vec s\times\vec B$ gives $\alpha=\frac{g}{2}$ and $\beta=\frac{1}{c^{2}}(1-\frac{g}{2})=-\frac{1}{c^{2}}(\frac{g}{2}-1)$. The division of labour is the point: the algebra does not choose $g$, a dynamical property of the particle, but it chooses the structure.

### 4. The biquaternion form

With the field action $\mathrm{F}(\tilde V_\Phi)=-\frac{1}{c}P_{\mathbb{B}_\Phi}(\tilde V_\Phi\tilde F)$, whose anti-Hermitian projection lies in the material sector, and the lemma that $\mathrm{F}(\tilde V_\Phi)=\tilde\Sigma_\Psi$ with $W_\imath=\sum_\jmath F_{\imath\jmath}V_\jmath$ for $\tilde F=i\vec E-c\vec B$, $\vec B=\mu\vec H$, the invariant becomes a material pairing: $\langle\tilde S_\Psi,\mathrm{F}(\tilde V_\Phi)\rangle=\mathrm{Sc}(\tilde S_\Psi\mathrm{F}(\tilde V_\Phi)^{\natural})=B$. So the equation is $\frac{d\tilde S_\Psi}{d\tau}=\frac{ϙ}{m}[\frac{g}{2}\mathrm{F}(\tilde S_\Psi)-(\frac{g}{2}-1)\frac{1}{c^{2}}\langle\tilde S_\Psi,\mathrm{F}(\tilde V_\Phi)\rangle\tilde V_\Phi]$, every object an element of $\mathbb{B}_\Phi$ or a real scalar, and manifestly a statement inside the material sector, verified by recomputation on random field and velocity configurations. The $-1/c$ cancels the field strength's normalisation: the electric half of $\tilde F$ is the Hermitian part $i\vec E$ and the magnetic half the anti-Hermitian part $-c\vec B$.

### 5. What $g$ means, and the degenerate case $g=2$

At rest, $\mathrm{F}(\tilde S_\Psi)|_{\mathrm{rest}}=(\frac{\vec E\cdot\vec s}{c},\vec s\times\vec B)$ and $B=\vec E\cdot\vec s$, so the spatial equation is $\frac{d\vec s}{d\tau}=\frac{ϙ}{m}\frac{g}{2}\vec s\times\vec B=\frac{gϙ}{2m}\vec s\times\vec B=\vec\mu\times\vec B$, which defines $\vec\mu$, while the time equation combines its two contributions into the single value that keeps orthogonality as the velocity begins to change — not a second dynamical law. The gyromagnetic factor is not determined by the classical model; the relativistic quantum theory gives the tree-level $g=2$, and the classical particle with $g=2$ reproduces the corresponding classical limit. At $g=2$ the second term vanishes and $\frac{dS_\imath}{d\tau}=\frac{ϙ}{m}\sum_\jmath F_{\imath\jmath}S_\jmath$ — the same equation as the Lorentz force for the four-velocity, so the transport is the same for every four-vector; in a purely magnetic field $\frac{dX_\imath}{d\tau}=\frac{ϙ}{m}(\vec X\times\vec B)_\imath$, and $S_{\mathrm{vec}}$ and $\gamma\vec v$ precess about $\vec B$ at the same proper-time rate $\lvert ϙ\rvert\lvert\vec B\rvert/m$. For $g\ne2$ the departure from spin-follows-velocity is $\frac{dS_\imath}{d\tau}-\frac{ϙ}{m}\sum_\jmath F_{\imath\jmath}S_\jmath=-(\frac{g}{2}-1)\frac{ϙ}{m}\frac{1}{c^{2}}v_\imath B$, governed by $(g/2-1)$ and by $B$ — the term whose non-relativistic limit is the anomalous precession measured in the $g-2$ experiments.

### 6. The laboratory limit: Larmor plus Thomas

For $\vec v\to\mathbf{0}$, $\gamma\to1$, $S_0\to0$ and $d/d\tau\to d/dt'=c\,d/dr_t'$, so $c\frac{d\vec S_{\mathrm{vec}}}{dr_t'}\to\frac{ϙ}{m}\frac{g}{2}\vec S_{\mathrm{vec}}\times\vec B=\vec\mu\times\vec B$, the Larmor equation with $\vec\omega_L=-(gq/2m)\vec B$. The relativistic corrections organise by term: the first transports the spin along the worldline and by itself does not preserve orthogonality, and the second supplies the compensation, whose kinematic part is the Thomas precession $\vec\omega_T=\frac{1}{c^{2}}\frac{\gamma^{2}}{\gamma+1}\vec a\times\vec v$, non-relativistically $\frac{1}{2c^{2}}\vec a\times\vec v$. That is why the naive spin–orbit term built from the rest-frame motional field is twice the observed one. In a pure magnetic field the invariant $B=S_{\mathrm{vec}}\cdot(\vec v\times\vec B)$ is first order in $v/c$, so the second term is of order $(g/2-1)v/c$ relative to the first and the leading precession is Larmor's.

## What the Article Does Not Claim

It does not claim the BMT equation as novel: it is the standard result of Bargmann, Michel and Telegdi (1959), and the covariant derivation by orthogonality and rest-frame conditions is the standard one. It does not determine $g$: the classical equation is agnostic, and the quantum electrodynamic value $g=2+2a$ needs the quantised field, which the non-quantum framework excludes. The rest-frame torque, the Larmor limit, the spin-follows-velocity property and the Thomas identification are transcribed, not added. The spin tensor, the Papapetrou–Dixon equations, radiation reaction and curved spacetime lie outside the point-particle scope. The equation's content is a statement about structure, verified by recomputation and not by integrating solutions.

## Five-Sentence Summary

1. The spin is a four-vector orthogonal to the four-velocity, with invariant magnitude $\vec s^{2}$ and moment $\vec\mu=(gϙ/2m)\vec s$.
2. Only two covariant structures exist, and orthogonality forces $\alpha+\beta c^{2}=1$, leaving one parameter.
3. The rest-frame torque fixes $\alpha=g/2$, giving the two-term BMT equation in biquaternion form.
4. At $g=2$ the spin follows the velocity, and $(g/2-1)$ measures the departure.
5. The laboratory limit is Larmor plus Thomas, which is why the naive spin–orbit term is twice the observed one.

## One-Sentence Version

The BMT equation follows from the two available covariant structures plus orthogonality and the rest-frame torque, with the biquaternion algebra supplying its sector-preserving form and leaving $g$ as the particle's own dynamical property.

## What This Simplification Omits

- The open questions; the notation table and further reading; the spin-tensor extension; the detailed verification recomputation and the two isolated limits' algebra.

Kept: the claim; the symbol list; the spin four-vector with orthogonality, invariant and moment; the two-structure enumeration and the $\alpha+\beta c^{2}=1$ derivation; the rest-frame matching; the field action and the biquaternion transcription; the $g=2$ degeneracy with its shared-rate value; the $(g/2-1)$ departure; the Larmor–Thomas laboratory limit; every non-claim.
