# __Relativistic Mechanics from the Dirac Wave: The Non-Quantum Limit in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/relativistic-mechanics-from-the-dirac-wave.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The mass shell is the leading term of a short-wavelength expansion of the biquaternionic Dirac wave: at order zero the phase satisfies $\frac{1}{c^{2}}(\partial_tS_{\tilde\Xi})^{2}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}=m^{2}c^{2}$, and with minimal coupling present the same step yields $\frac{1}{c^{2}}(\partial_tS_{\tilde\Xi}+ϙ\xi_{\mathrm{pot}})^{2}-\lvert\nabla S_{\tilde\Xi}-ϙ\vec A\rvert^{2}=m^{2}c^{2}$, whose flow is $\vec v=c^{2}\vec\pi/\mathcal{E}$ and whose gradient is the Lorentz force.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the chiral pair $\tilde\Xi_R,\tilde\Xi_L$ with the dynamics $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$; $\nu_m=mc/h$ the mass wave number; $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r_t'^{2}$ the wave operator; the polar form $\tilde\Xi=Ae^{i\theta_{\mathrm{phs}}}\xi$ with real amplitude $A$, spinor $\xi$ and phase $\theta_{\mathrm{phs}}=2\pi S_{\tilde\Xi}/h$; $\varepsilon_{\mathrm{ad}}=1/(2\pi\nu_\Phi L)$ the small parameter; $\tilde\Upsilon_\Phi=\tilde P_\Phi/h$; $E=-\partial_tS_{\tilde\Xi}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$; $ϙ$ the charge, $\xi_{\mathrm{pot}}$ the scalar potential, $\vec A$ the vector potential; $\Pi_t=\partial_tS_{\tilde\Xi}+ϙ\xi_{\mathrm{pot}}$, $\vec\pi=\vec\nabla_\Phi S_{\tilde\Xi}-ϙ\vec A$, $\mathcal{E}=-\Pi_t$; $\vec E,\vec B$ the fields; $\beta=v/c$.

## The Load-Bearing Ideas

### 1. The identity, and what dropping one line gives

Multiplying $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$ by $-h^{2}/4\pi^{2}$ and dividing by $\tilde\Xi$ gives an exact identity in the two real functions $A$ and $S_{\tilde\Xi}$: $-[\frac{(\partial_tS_{\tilde\Xi})^{2}}{c^{2}}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}-m^{2}c^{2}]+\frac{h^{2}}{4\pi^{2}}[\frac{1}{c^{2}}\frac{\partial_t^{2}A}{A}-\frac{\vec\nabla_\Phi^{2}A}{A}]+\frac{ih}{2\pi A^{2}}[\frac{1}{c^{2}}\partial_t(A^{2}\partial_tS_{\tilde\Xi})-\vec\nabla_\Phi\cdot(A^{2}\vec\nabla_\Phi S_{\tilde\Xi})]=0$. Three lines, three orders: the first is a difference of energies of scale $p^{2}$ with no $h/2\pi$ in it; the second, over the first, is $h^{2}/(2\pi)^{2}p^{2}L^{2}=\varepsilon_{\mathrm{ad}}^{2}$ and its bracket is the quantum potential; the third is the order-$\varepsilon_{\mathrm{ad}}$ line. Dropping the $\varepsilon_{\mathrm{ad}}^{2}$ line leaves the mass shell $\frac{E^{2}}{c^{2}}-\lvert\vec p\rvert^{2}=m^{2}c^{2}$, the relativistic Hamilton–Jacobi equation, with the phase a complete integral and its gradient the four-momentum. The limit discards the quantum potential; the $\varepsilon_{\mathrm{ad}}$ line is not an error but the next order.

### 2. The mass is recovered, not derived

The first line carries $m$ only because $\nu_m$ did: the expansion adds $E=-\partial_tS_{\tilde\Xi}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ and nothing else, so the mass shell is not predicted by the algebra nor created by the limit. What the limit supplies is the reading of the phase's gradient. The three wave numbers each divide $h/2\pi$ out of a mass, a momentum or an energy: $\nu_m=mc/h$, $\vec\nu_\Phi=\vec p/h$, and the temporal one $\omega/2\pi$.

### 3. Minimal coupling and the coupled eikonal

Minimal coupling replaces the gradient, $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\frac{\partial}{\partial R_\imath}+\frac{2\pi iϙ}{h}A_\imath$, with the temporal entry $A_t=i\xi_{\mathrm{pot}}/c$; the entries carry a coupling of sign opposite the electric charge, so writing $-ϙ$ for the coupling makes them the kinetic momentum of ordinary notation, $\vec\pi=\vec p-q\vec A$. The norm is the coupled eikonal, boxed: $\frac{1}{c^{2}}(\partial_tS_{\tilde\Xi}+ϙ\xi_{\mathrm{pot}})^{2}-\lvert\nabla S_{\tilde\Xi}-ϙ\vec A\rvert^{2}=m^{2}c^{2}$; the relative sign is not a choice, since under $S_{\tilde\Xi}\mapsto S_{\tilde\Xi}-ϙ\chi$, $\xi_{\mathrm{pot}}\mapsto\xi_{\mathrm{pot}}+\partial_t\chi$, $\vec A\mapsto\vec A-\vec\nabla_\Phi\chi$ only this pairing is invariant. In that writing $\Pi_t=\partial_tS_{\tilde\Xi}+ϙ\xi_{\mathrm{pot}}$ and $\vec\pi=\vec\nabla_\Phi S_{\tilde\Xi}-ϙ\vec A$, so $\mathcal{E}=-\Pi_t=E-ϙ\xi_{\mathrm{pot}}$ is the kinetic energy and the flow is $\vec v=c^{2}\vec\pi/\mathcal{E}$ — which is $\vec\pi=\gamma m\vec v$ and $\mathcal{E}=\gamma mc^{2}$ read backwards, not $\vec\pi/m$.

### 4. The gradient of the eikonal is the Lorentz force

Differentiating the coupled eikonal with respect to $x_i$ and using $\partial_i\partial_tS_{\tilde\Xi}=\partial_t\partial_iS_{\tilde\Xi}$ gives $\frac{\Pi_t}{c^{2}}(\partial_t\partial_iS_{\tilde\Xi}+ϙ\partial_i\xi_{\mathrm{pot}})=\pi_j(\partial_i\partial_jS_{\tilde\Xi}-ϙ\partial_iA_j)$; substituting $\vec v=-c^{2}\vec\pi/\Pi_t$, the two second-derivative terms cancel because partial derivatives commute, leaving $\frac{d\pi_i}{dt}=ϙ(-\partial_i\xi_{\mathrm{pot}}-\partial_tA_i)+ϙ v_j(\partial_iA_j-\partial_jA_i)$, that is boxed $\frac{d\vec\pi}{dt}=ϙ(\vec E+\vec v\times\vec B)$ with $\vec E=-\vec\nabla_\Phi\xi_{\mathrm{pot}}-\partial_t\vec A$ and $\vec B=\vec\nabla_\Phi\times\vec A$, and $d/dt=\partial_t+\vec v\cdot\nabla$ along the flow. Precisely: minimal coupling supplies the charge and the potentials, the limit supplies the force, and nothing else enters — not the spin, and not $m$ beyond the flow.

### 5. Order one is the current, and the spin cannot appear at order zero

Vanishing of the third line is $\frac{1}{c^{2}}\partial_t(A^{2}\partial_tS_{\tilde\Xi})-\vec\nabla_\Phi\cdot(A^{2}\vec\nabla_\Phi S_{\tilde\Xi})=0$, i.e. $\sum_\imath\partial_\imath(A^{2}\partial_\imath S_{\tilde\Xi})=0$ — the relativistic continuity equation with $j_\imath=A^{2}\partial_\imath S_{\tilde\Xi}$, and nothing was approximated, so the limit delivers a flow that already conserves. The spin cannot appear at order zero for a structural reason: the leading multiplier is a single biquaternion and the eikonal is its norm $\langle\tilde\Upsilon_\Phi\rangle_{\natural}$, and a norm is central, so it commutes with $\xi$ and cannot act on it; the spin, $\tilde S_{\Psi,k}=\frac{h}{4\pi}i\vec e_\imath$ Hermitian in $\mathbb{B}_\Psi$, belongs to order one, where the two orderings of the coupled gradient stop commuting. The two limits compose: this one takes the relativistic wave to the relativistic flow, and the companion's $\beta$ limit then subtracts the rest phase $e^{-ik_mct}$, after which $\mathcal{E}\to mc^{2}$ and $\vec\pi\to m\vec v$, giving $m\frac{d\vec v}{dt}=ϙ(\vec E+\vec v\times\vec B)$; the parameters $\beta$ and $\varepsilon_{\mathrm{ad}}$ are independent.

### 6. The numbers kept

Electron at $\beta=0.01$: $2\pi\nu_m=2.589605\times10^{12}\ \mathrm{m^{-1}}$, $1/(2\pi\nu_m)=3.86159\times10^{-13}\ \mathrm{m}$ with $\lambda_m=2.426\times10^{-12}\ \mathrm{m}$, $mc^{2}=511\ \mathrm{keV}$, $\gamma=1.0000500$, $\gamma-1=5.0004\times10^{-5}$. The velocity from the flow, $\vec pc^{2}/E$ against $\vec p/m$, has ratio $\gamma=1.00005$ and is exact at every $\beta$; the kinetic energies $E-mc^{2}$ against $\lvert\vec p\rvert^{2}/2m$ have ratio $\frac{\gamma+1}{2}=1.000025$, exact as a ratio, with the Newtonian value high by $\frac{\gamma-1}{2}=2.5\times10^{-5}$. Checks: the order-zero identity was tested at five hundred values of $(x,t)$ — its real line to $4.3\times10^{-14}$, its imaginary line to $3.6\times10^{-15}$, the latter equal to the continuity equation to $2.7\times10^{-15}$ — and the Lorentz force was derived symbolically for arbitrary $S_{\tilde\Xi}$, $\xi_{\mathrm{pot}}$, $\vec A$ with zero residual. A plane wave is the case $\varepsilon_{\mathrm{ad}}=0$, where the eikonal is exactly $\frac{\omega^{2}}{c^{2}}-\lvert2\pi\vec\nu_\Phi\rvert^{2}=4\pi^{2}\nu_m^{2}$; at the other end a caustic makes $A$ diverge, $\varepsilon_{\mathrm{ad}}$ large, and the expansion void. The angle is $\theta_{\mathrm{pwp}}=p\cdot x/h=\omega r_t'-2\pi\vec\nu_\Phi\cdot\vec r$, a real four-momentum paired with a real position over $h/2\pi$.

## What the Article Does Not Claim

It is not the $\beta\ll1$ limit of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, which subtracts the rest phase and yields a non-relativistic wave; this yields a relativistic flow, and the two limits are different operations. It does not derive the mass shell from the algebra: the mass was carried by $\nu_m$ from the outset. It does not place the spin at order zero, and it does not claim to resolve the corpus's open problem about the Bargmann–Michel–Telegdi equation, which lives at order one where the coupled gradient's orderings stop commuting. The chiral pair and the non-quantum criterion are the companions'; added here are the eikonal of the coupled pair, its gradient as the Lorentz force, and the order-one transport equation.

## Five-Sentence Summary

1. The Dirac wave, expanded in amplitude and phase, gives one exact identity whose three lines are the energies, the quantum potential and the current.
2. Dropping the quantum-potential line leaves the mass shell as the relativistic Hamilton–Jacobi equation.
3. With minimal coupling the norm of the coupled eikonal is the mass shell with kinetic momentum, and its flow is $\vec v=c^{2}\vec\pi/\mathcal{E}$.
4. The gradient of that eikonal is the Lorentz force, with the charge from minimal coupling and the force from the limit.
5. Order one is the continuity equation, and the spin is absent at order zero because a norm is central and cannot act on a spinor.

## One-Sentence Version

The short-wavelength limit of the biquaternionic Dirac wave yields relativistic mechanics: the mass shell as order zero, the Lorentz force as the gradient of the coupled eikonal, and the current as order one.

## What This Simplification Omits

- The full three-line algebra; the notation table and further reading; the discussion of which companion owns which result beyond the summary given.

Kept: the claim; the symbol list; the exact identity and the order counting; the recovered-not-derived mass; minimal coupling, the sign argument and the eikonal norm; the Lorentz-force derivation; the order-one current, the centrality argument for the spin, the composition of limits; every number and tolerance in the case checked, including the caustic failure.
