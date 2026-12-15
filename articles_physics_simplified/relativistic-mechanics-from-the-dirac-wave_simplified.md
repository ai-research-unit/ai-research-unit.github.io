# __Relativistic Mechanics from the Dirac Wave: The Non-Quantum Limit in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/relativistic-mechanics-from-the-dirac-wave.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Claim.** The mass shell is the leading term of a short-wavelength expansion of the biquaternionic Dirac wave: at order zero the phase satisfies $(\partial_tS_{\tilde\Xi})^{2}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}=m^{2}$, and with minimal coupling present the same step yields $(\partial_tS_{\tilde\Xi}+q\xi_{\mathrm{pot}})^{2}-\lvert\nabla S_{\tilde\Xi}-q\vec A\rvert^{2}=m^{2}$, whose flow is $\vec v=\vec\pi/\mathcal{E}$ and whose gradient is the Lorentz force.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; the chiral pair $\tilde\Xi_R,\tilde\Xi_L$ with the dynamics $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$ and $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$; $\nu_m=m$ the mass wave number; $\Box_\Phi=\Delta_\Phi-\partial^{2}/\partial r_t'^{2}$ the wave operator; the polar form $\tilde\Xi=Ae^{i\theta_{\mathrm{phs}}}\xi$ with real amplitude $A$, spinor $\xi$ and phase $\theta_{\mathrm{phs}}=2\pi S_{\tilde\Xi}$; $\epsilon=1/(2\pi\nu_\Phi L)$ the small parameter; $\tilde\Upsilon_\Phi=\tilde P_\Phi$; $E=-\partial_tS_{\tilde\Xi}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$; $q$ the charge, $\xi_{\mathrm{pot}}$ the scalar potential, $\vec A$ the vector potential; $\Pi_t=\partial_tS_{\tilde\Xi}+q\xi_{\mathrm{pot}}$, $\vec\pi=\vec\nabla_\Phi S_{\tilde\Xi}-q\vec A$, $\mathcal{E}=-\Pi_t$; $\vec E,\vec B$ the fields; $v=\tanh\theta_{\mathrm{rap}}$.

## The Load-Bearing Ideas

### 1. The identity, and what dropping one line gives

Multiplying $(\Box_\Phi-4\pi^{2}\nu_m^{2})\tilde\Xi=0$ by $-1/4\pi^{2}$ and dividing by $\tilde\Xi$ gives an exact identity in the two real functions $A$ and $S_{\tilde\Xi}$: $-[(\partial_tS_{\tilde\Xi})^{2}-\lvert\nabla S_{\tilde\Xi}\rvert^{2}-m^{2}]+\frac{1}{4\pi^{2}}[\frac{\partial_t^{2}A}{A}-\frac{\vec\nabla_\Phi^{2}A}{A}]+\frac{ih}{2\pi A^{2}}[\partial_t(A^{2}\partial_tS_{\tilde\Xi})-\vec\nabla_\Phi\cdot(A^{2}\vec\nabla_\Phi S_{\tilde\Xi})]=0$. Three lines, three orders: the first is a difference of energies of scale $p^{2}$ with no $1/(2\pi)$ in it; the second, over the first, is $1/(2\pi)^{2}p^{2}L^{2}=\epsilon^{2}$ and its bracket is the quantum potential; the third is the order-$\epsilon$ line. Dropping the $\epsilon^{2}$ line leaves the mass shell $E^{2}-\lvert\vec p\rvert^{2}=m^{2}$, the relativistic Hamilton–Jacobi equation, with the phase a complete integral and its gradient the four-momentum. The limit discards the quantum potential; the $\epsilon$ line is not an error but the next order.

### 2. The mass is recovered, not derived

The first line carries $m$ only because $\nu_m$ did: the expansion adds $E=-\partial_tS_{\tilde\Xi}$ and $\vec p=\vec\nabla_\Phi S_{\tilde\Xi}$ and nothing else, so the mass shell is not predicted by the algebra nor created by the limit. What the limit supplies is the reading of the phase's gradient. The three wave numbers each divide $1/(2\pi)$ out of a mass, a momentum or an energy: $\nu_m=m$, $\vec\nu_\Phi=\vec p$, and the temporal one $\omega/2\pi$.

### 3. Minimal coupling and the coupled eikonal

Minimal coupling replaces the gradient, $\tilde\nabla_{\mathrm{gco},\Phi,\imath}=\frac{\partial}{\partial R_{\imath}}+2\pi iqA_{\imath}$, with the temporal entry $A_t=i\xi_{\mathrm{pot}}$; the entries carry a coupling of sign opposite the electric charge, so writing $-q$ for the coupling makes them the kinetic momentum of ordinary notation, $\vec\pi=\vec p-q\vec A$. The norm is the coupled eikonal, boxed: $(\partial_tS_{\tilde\Xi}+q\xi_{\mathrm{pot}})^{2}-\lvert\nabla S_{\tilde\Xi}-q\vec A\rvert^{2}=m^{2}$; the relative sign is not a choice, since under $S_{\tilde\Xi}\mapsto S_{\tilde\Xi}-q\chi$, $\xi_{\mathrm{pot}}\mapsto\xi_{\mathrm{pot}}+\partial_t\chi$, $\vec A\mapsto\vec A-\vec\nabla_\Phi\chi$ only this pairing is invariant. In that writing $\Pi_t=\partial_tS_{\tilde\Xi}+q\xi_{\mathrm{pot}}$ and $\vec\pi=\vec\nabla_\Phi S_{\tilde\Xi}-q\vec A$, so $\mathcal{E}=-\Pi_t=E-q\xi_{\mathrm{pot}}$ is the kinetic energy and the flow is $\vec v=\vec\pi/\mathcal{E}$ — which is $\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ and $\mathcal{E}=m\cosh\theta_{\mathrm{rap}}$ read backwards, not $\vec\pi/m$.

### 4. The gradient of the eikonal is the Lorentz force

Differentiating the coupled eikonal with respect to $x_i$ and using $\partial_i\partial_tS_{\tilde\Xi}=\partial_t\partial_iS_{\tilde\Xi}$ gives $\Pi_t(\partial_t\partial_iS_{\tilde\Xi}+q\partial_i\xi_{\mathrm{pot}})=\pi_j(\partial_i\partial_jS_{\tilde\Xi}-q\partial_iA_j)$; substituting $\vec v=-\vec\pi/\Pi_t$, the two second-derivative terms cancel because partial derivatives commute, leaving $\frac{d\pi_i}{dt}=q(-\partial_i\xi_{\mathrm{pot}}-\partial_tA_i)+q v_j(\partial_iA_j-\partial_jA_i)$, that is boxed $\frac{d\vec\pi}{dt}=q(\vec E+\vec v\times\vec B)$ with $\vec E=-\vec\nabla_\Phi\xi_{\mathrm{pot}}-\partial_t\vec A$ and $\vec B=\vec\nabla_\Phi\times\vec A$, and $d/dt=\partial_t+\vec v\cdot\nabla$ along the flow. Precisely: minimal coupling supplies the charge and the potentials, the limit supplies the force, and nothing else enters — not the spin, and not $m$ beyond the flow.

### 5. Order one is the current, and the spin cannot appear at order zero

Vanishing of the third line is $\partial_t(A^{2}\partial_tS_{\tilde\Xi})-\vec\nabla_\Phi\cdot(A^{2}\vec\nabla_\Phi S_{\tilde\Xi})=0$, i.e. $\sum_{\imath}\partial_{\imath}(A^{2}\partial_{\imath} S_{\tilde\Xi})=0$ — the relativistic continuity equation with $j_{\imath}=A^{2}\partial_{\imath} S_{\tilde\Xi}$, and nothing was approximated, so the limit delivers a flow that already conserves. The spin cannot appear at order zero for a structural reason: the leading multiplier is a single biquaternion and the eikonal is its norm $\langle\tilde\Upsilon_\Phi\rangle_{\natural}$, and a norm is central, so it commutes with $\xi$ and cannot act on it; the spin, $\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_{\imath}$ Hermitian in $\mathbb{B}_\Psi$, belongs to order one, where the two orderings of the coupled gradient stop commuting. The two limits compose: this one takes the relativistic wave to the relativistic flow, and the companion's $\beta$ limit then subtracts the rest phase $e^{-ik_mt}$, after which $\mathcal{E}\to m$ and $\vec\pi\to m\vec v$, giving $m\frac{d\vec v}{dt}=q(\vec E+\vec v\times\vec B)$; the parameters $\beta$ and $\epsilon$ are independent.

### 6. The numbers kept

Electron at $\beta=0.01$: $2\pi\nu_m=1.049\times10^{-22}$, $1/(2\pi\nu_m)=9.531\times10^{21}$ with $\lambda_m=5.988\times10^{22}$, $m=1.670\times10^{-23}$, $\gamma=1.0000500$, $\gamma-1=5.0004\times10^{-5}$. The velocity from the flow, $\vec p/E$ against $\vec p/m$, has ratio $\gamma=1.00005=\cosh\theta_{\mathrm{rap}}$ at $\theta_{\mathrm{rap}}=0.010$ and is exact at every rapidity; the kinetic energies $E-m$ against $\lvert\vec p\rvert^{2}/2m$ have ratio $\frac{\gamma+1}{2}=1.000025$, exact as a ratio, with the Newtonian value high by $\frac{\gamma-1}{2}=2.5\times10^{-5}$. Checks: the order-zero identity was tested at five hundred values of $(x,t)$ — its real line to $4.3\times10^{-14}$, its imaginary line to $3.6\times10^{-15}$, the latter equal to the continuity equation to $2.7\times10^{-15}$ — and the Lorentz force was derived symbolically for arbitrary $S_{\tilde\Xi}$, $\xi_{\mathrm{pot}}$, $\vec A$ with zero residual. A plane wave is the case $\epsilon=0$, where the eikonal is exactly $\omega^{2}-\lvert2\pi\vec\nu_\Phi\rvert^{2}=4\pi^{2}\nu_m^{2}$; at the other end a caustic makes $A$ diverge, $\epsilon$ large, and the expansion void. The angle is $\theta_{\mathrm{pwp}}=p\cdot x=\omega r_t'-2\pi\vec\nu_\Phi\cdot\vec r$, a real four-momentum paired with a real position over $1/(2\pi)$.

## What the Article Does Not Claim

It is not the $\beta\ll1$ limit of *The Dirac Equation in Biquaternionic Form: Solutions and the Non-Relativistic Limit*, which subtracts the rest phase and yields a non-relativistic wave; this yields a relativistic flow, and the two limits are different operations. It does not derive the mass shell from the algebra: the mass was carried by $\nu_m$ from the outset. It does not place the spin at order zero, and it does not claim to resolve the corpus's open problem about the Bargmann–Michel–Telegdi equation, which lives at order one where the coupled gradient's orderings stop commuting. The chiral pair and the non-quantum criterion are the companions'; added here are the eikonal of the coupled pair, its gradient as the Lorentz force, and the order-one transport equation.

## Five-Sentence Summary

1. The Dirac wave, expanded in amplitude and phase, gives one exact identity whose three lines are the energies, the quantum potential and the current.
2. Dropping the quantum-potential line leaves the mass shell as the relativistic Hamilton–Jacobi equation.
3. With minimal coupling the norm of the coupled eikonal is the mass shell with kinetic momentum, and its flow is $\vec v=\vec\pi/\mathcal{E}$.
4. The gradient of that eikonal is the Lorentz force, with the charge from minimal coupling and the force from the limit.
5. Order one is the continuity equation, and the spin is absent at order zero because a norm is central and cannot act on a spinor.

## One-Sentence Version

The short-wavelength limit of the biquaternionic Dirac wave yields relativistic mechanics: the mass shell as order zero, the Lorentz force as the gradient of the coupled eikonal, and the current as order one.

## What This Simplification Omits

- The full three-line algebra; the notation table and further reading; the discussion of which companion owns which result beyond the summary given.

Kept: the claim; the symbol list; the exact identity and the order counting; the recovered-not-derived mass; minimal coupling, the sign argument and the eikonal norm; the Lorentz-force derivation; the order-one current, the centrality argument for the spin, the composition of limits; every number and tolerance in the case checked, including the caustic failure.
