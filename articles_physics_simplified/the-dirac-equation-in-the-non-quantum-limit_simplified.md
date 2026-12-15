# __The Dirac Equation in the Non-Quantum Limit (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-dirac-equation-in-the-non-quantum-limit.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The word has four factors and its derivative four brackets, and the limit is an ordering of these four: the phase's bracket is order zero, the scale's and the frame's are order one, and the products are order two — so order zero gives the mass shell together with the algebraic frame that fixes the polarisation, and order one gives three transport laws, for the density, the velocity and the spin.

**Symbols:** $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, defined where $N(\tilde\Xi)\ne0$, with scale $\varrho$, phase $\theta_{\mathrm{pha}}$, boost $\tilde U_{\Psi,\mathrm b}$ and rotor $\tilde u_{\mathrm r}$ — four factors and eight real parameters; $\mathcal A_{\imath}=\frac12\partial_{\imath}\ln\varrho^{2}+i\partial_{\imath}\theta_{\mathrm{pha}}+\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}+\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$ the logarithmic derivative; $\tilde\Upsilon_\Phi$ the momentum element; $\tilde V_\Phi=i\tilde U_{\Psi,\mathrm b}^{-2}=\gamma(ie_t+\vec v)$ the four-velocity, $\gamma=\cosh\theta_{\mathrm{rap}}$, $\vec v=\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$; $\tilde S_\Psi=\rho_{\mathrm{num}}\frac{1}{4\pi}i\vec u_s$ with $\vec u_s=\tilde u_{\mathrm r}\vec e_z\tilde u_{\mathrm r}^{\natural}$, $\vec u_s^{2}=-e_t$, the spin; $\rho_{\mathrm{num}}$ the number density, $\epsilon=1/(2\pi\nu_\Phi L)$ the criterion, $\nu_m=m$, $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$, $\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$ the mechanical momentum.

## The Load-Bearing Ideas

### 1. Four brackets of four types

| Term | Type | What it is |
| --- | --- | --- |
| $\frac12\partial_{\imath}\ln\varrho^{2}$ | real central scalar | the density's transport |
| $i\partial_{\imath}\theta_{\mathrm{pha}}$ | central imaginary | the momentum, $\tilde\Upsilon_\Phi$ |
| $\tilde u_{\mathrm r}^{-1}(\tilde U_{\Psi,\mathrm b}^{-1}\partial_{\imath}\tilde U_{\Psi,\mathrm b})\tilde u_{\mathrm r}$ | Hermitian | the velocity's transport |
| $\tilde u_{\mathrm r}^{-1}\partial_{\imath}\tilde u_{\mathrm r}$ | real vector part | the spin's transport |

The second bracket is the four-momentum exactly: with $\partial/\partial R_t=-i\partial/\partial r_t'$ and $\partial/\partial R_{\imath}=\partial/\partial r_{\imath}$, $\tilde\nabla_\Phi\theta_{\mathrm{pha}}=iE e_t+\vec p=\tilde\Upsilon_\Phi$ with $\vec p=\frac{1}{2\pi}\nabla\theta_{\mathrm{pha}}$ and $E=-\frac{1}{2\pi}\,\partial\theta_{\mathrm{pha}}/\partial r_t'$ — no factor inserted by hand, since both temporal slots are $i$ times a rate. The third bracket is the four-velocity up to a factor, the fourth the spin's frame: the spin is the density times the image of the declared axis with unit magnitude, and the boost is absent from it because a boost does not rotate a direction transverse to itself in the rest frame.

### 2. The ordering

$\epsilon=1/(2\pi\nu_\Phi L)$, one power per derivative of a slowly varying quantity, with the phase the only fast one: the scale's bracket is order $1$, the phase's order $0$, the boost's order $1$ because the velocity field of a slowly varying fluid varies on the fluid's own scale, and the rotor's order $1$ because the spin follows the momentum, which varies at order one — the content of the Lorentz force. Quadratic products of first-order brackets are order two, as are second derivatives of the scale; order two is where the quantum potential lives. The ordering uses neither the potential's strength, since the free equation has none, nor $\beta$, since the boost is a frame and not a small quantity: the expansion parameter is one, and it measures derivatives of slowly varying quantities, not the size of the frame.

### 3. Order zero: the algebraic frame and the mass shell

Keeping the phase bracket alone, $\partial_{\imath}\tilde\Xi=i(\partial_{\imath}\theta_{\mathrm{pha}})\tilde\Xi$, so the derivative is a left multiplication by the momentum and the equation becomes algebraic: $2\pi i\tilde\Upsilon_\Phi\tilde\Xi_{0,R}=2\pi\nu_m\tilde\Xi_{0,L}$, $2\pi i\tilde\Upsilon_\Phi^{\natural}\tilde\Xi_{0,L}=2\pi\nu_m\tilde\Xi_{0,R}$ and $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$. The third relation is not independent: with $\tilde\Upsilon_\Phi=i\nu_m\tilde M$ and $N(\tilde M)=1$ the norm follows, and conversely every element of that norm is of that form — the mass shell is, in the parent's words, a restatement and not a new condition. Order zero therefore contains one relation among the four components of $\tilde\Upsilon_\Phi$ and one relation between the chiral halves that fixes the frame given the momentum, $\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$ with $\mathcal B_\Psi=\tilde U_{\Psi,\mathrm b}^{-2}$: the mass couples the halves through the boost, and the boost is what the velocity is made of. Classically, with $\vec p=\vec\nabla_\Phi S$, the shell is $E^{2}-\lvert\vec p\rvert^{2}=m^{2}$ and the velocity is $\vec v=\vec p/E$, so the rays are the timelike geodesics of flat space. The polarisation condition has no scalar counterpart: a Klein–Gordon field's order zero fixes the momentum and leaves the frame empty, whereas here the frame is the polarisation, fixed up to the two branches and the two signs of the spin axis. The frame's ordering is stated as a hypothesis, and the mass-shell relation is repeated with the parent's own objection accepted.

### 4. Order one: three transport laws

The density's law is $\frac{\partial\rho_{\mathrm{num}}}{\partial r_t'}+\vec\nabla_\Phi\cdot(\rho_{\mathrm{num}}\vec v)=0$, the continuity equation with the frame's velocity — the scalar part of the first-order system, the same law the Klein–Gordon family produces, with current $\rho_{\mathrm{num}}\tilde V_\Phi$. The velocity's law transports $\tilde V_\Phi$ by the boost's connection: empty for a straight ray in the free case, and with a coupling $\frac{d\vec\pi}{dt'}=q(\vec E+\vec v\times\vec B)$ with $\vec\pi=m\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$; the spin enters nowhere in it, and that absence is exact. The spin's law transports $\vec u_s$ by the rotor's connection: $\frac{d\vec u_s}{dt'}=\vec\Omega_{\mathrm{sp}}\times\vec u_s$, with the precession's angular velocity $\vec\Omega_{\mathrm{sp}}$ having a magnetic contribution and a kinematic one — the Thomas precession, which is not optional, being what the composition of two non-collinear boosts produces. The two laws are separate because the boost and the rotor are two independent factors of the word, hence two independent brackets, hence two transport laws.

### 5. Order two: nothing of the equation's own

The Dirac equation is first order, so its polar form carries no amplitude-curvature term of the Klein–Gordon type: there is no $\Box_\Phi\varrho/\varrho$ in it and no second derivative of the scale standing alone. What is order two is a product of two order-one brackets: the derivative of the word is one element $\mathcal A_{\imath}$, and a second derivative produces $\mathcal A_{\imath}\mathcal A_{\jmath}$-type products. The scalar part reproduces the Klein–Gordon quantum potential only when the equation is iterated: applying the first-order equation twice returns a second-order equation for the chiral parts, whose scalar part is that potential. The spin-dependent part of order two is not in the corpus, and the article records that as a gap: the vector part of the quadratic bracket would be a spin direction times a curvature, the spin's back-reaction on the transport.

### 6. What the limit produces, and what is not ordered

A fluid with a velocity, a spin density and no pressure: density $\rho_{\mathrm{num}}$, four-velocity $\tilde V_\Phi$, spin $\rho_{\mathrm{num}}\frac{1}{4\pi}\vec u_s$, current $\rho_{\mathrm{num}}\tilde V_\Phi$ — the word's four factors give the four ingredients. The classical object is not a point particle: it has position, momentum and a spin field with its own transport law, so the limit gives the mechanics of a spinning fluid, of which the spinning particle is a special case. The two statements that survive from the exact theory without being ordered are the current, $\tilde J_\Phi=\rho_{\mathrm{num}}\tilde V_\Phi=i\gamma\rho_{\mathrm{num}}e_t+\rho_{\mathrm{num}}\sinh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}}$, and the spin, both being density times an invertible element, and an invertible element is not a small quantity. The one statement that is ordered and is not a transport law is the mass shell: order zero, algebraic, and in the word the unitarity of the boost.

## What the Article Does Not Claim

It does not claim the frame's ordering as a result: it is a hypothesis, stated as one, that the boost's and rotor's derivatives are order $\epsilon$ because the fluid and its spin vary slowly. It does not claim the mass-shell relation as new: it is a restatement, and the parent's objection is accepted and repeated. It does not claim a quantum potential of its own, and it does not supply the spin-dependent order-two term, which is recorded as a gap. The complete polar decomposition exists only for an $N$-regular element, $N(\tilde\Xi)\ne0$, and the limit is defined on that domain and nowhere else, a node being where both halves vanish. The WKB structure, the polarisation condition, the BMT equation and the Thomas precession are standard, not new here. No solution of the Dirac equation was integrated, no precession rate computed numerically, and no order-two spin term derived.

## Five-Sentence Summary

1. The word has four factors and the derivative four brackets — real central, central imaginary, Hermitian, real vector part — and the limit orders them.
2. The phase's bracket is order zero, the scale's and frame's order one, with $\epsilon=1/(2\pi\nu_\Phi L)$ the criterion.
3. Order zero is the algebraic pair with the mass shell $\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_m^{2}$ and the frame relation $\tilde\Xi_{0,L}=-\mathcal B_\Psi\tilde\Xi_{0,R}$.
4. Order one carries continuity, the Lorentz force and the precession including Thomas's, two laws because the boost and rotor are independent factors.
5. Order two exists only as products, the scalar part reproducing the Klein–Gordon quantum potential on iteration, while the current and the spin survive unordered.

## One-Sentence Version

The Dirac non-quantum limit orders the polar word's four brackets, giving an algebraic order zero that fixes both the mass shell and the polarisation, three order-one transport laws, and no amplitude-curvature term of the equation's own.

## What This Simplification Omits

- The conventions and notation table; the further reading; the numeric verification details for the logarithmic derivative and the bracket types.

Kept: the claim; the symbol list; the four-bracket table and the momentum identification; the ordering table's content and its exclusions; the order-zero equations, the restatement caveat and the classical reading; all three transport laws with Thomas precession; the order-two discussion and the gap; the fluid reading and the unordered current and spin; every non-claim and the domain restriction.
