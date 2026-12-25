# __The Path Integral and the Proca Equation in Biquaternionic Form (simplified)__

**Charge convention.** Charges are dimensionless Original Planck charges with $\epsilon_0=1$; the elementary charge magnitude is $e^{2}=\alpha_u=1/861.023$, the Coulomb potential is $e/r$, the force is $e_1e_2/r^2$, and the electron carries $-e$. The charge/coupling letter $q$ is signed as stated on the page: $q=Qe$ where the page uses the electric-charge sign, and $q=-Qe$ where it uses the opposite coupling sign.

----> <a href="../articles_physics/the-path-integral-and-the-proca-equation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The free Proca integral is an ordinary Gaussian — no insertion, no orbit, no compensating determinant — because the mass term removes the obstruction the massless integral has, and the operator splits exactly as $P=(\Box_\Phi-4\pi^2\nu_m^2)P_T-4\pi^2\nu_m^2P_L$ with $P_L$ of rank one, so $\det P=-4\pi^2\nu_m^2(k^2-4\pi^2\nu_m^2)^3$ and the one-loop effective action is exactly three times a scalar's.

**Symbols:** $\tilde A_\Phi=i a_t^{\prime}e_t+\vec A$ the anti-Hermitian potential (four real components); $\tilde F$ the field strength; $\nu_m=m$; $P$ the Proca operator; $D\tilde A_\Phi=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ the divergence; $P_L=\tilde\nabla_\Phi\Box_\Phi^{-1}D$ the longitudinal projector and $P_T=1-P_L$ its complement; $k^2$ the symbol of $\Box_\Phi$; $\tilde J_\Phi$ the material source; $h$ Planck's constant; $\xi$ the Maxwell fixing parameter.

## The Load-Bearing Ideas

### 1. The configuration space and an ordinary Gaussian

The reality of the field is the condition $\tilde A_\Phi^*=-\tilde A_\Phi$, which cuts the eight real dimensions of $\mathbb{B}$ to the four of $\mathbb{B}_\Phi$; the action is $S[\tilde A_\Phi]=\int d^4r[\frac12\mathrm{Re}\,\mathrm{Sc}(\tilde F\tilde F)-\frac12 4\pi^2\nu_m^2\langle\tilde A_\Phi\rangle_{\natural}]$, real by construction, with the first term the Maxwell density $\frac12(\epsilon\vec E^2-\vec B^2/\mu)$.

The source couples without conjugation: for $\tilde J_\Phi\in\mathbb{B}_\Phi$ the product $\tilde J_\Phi\tilde A_\Phi$ is Hermitian, so $\mathrm{Sc}(\tilde J_\Phi\tilde A_\Phi)$ is real, and $S_J=S+\int d^4r\,\mathrm{Sc}(\tilde J_\Phi\tilde A_\Phi)$ — the star has nothing to do on an anti-Hermitian element except return it.

The integral is $Z[\tilde J_\Phi]=\int\mathcal{D}\tilde A_\Phi\exp(2\pi iS+2\pi i\int d^4r\,\mathrm{Sc}(\tilde J_\Phi\tilde A_\Phi))$ with the flat measure on the anti-Hermitian configurations: no insertion, no orbit, no determinant to compensate. On a lattice the statement is an ordinary finite-dimensional integral and is exact: at $N$ sites the field is $4N$ real numbers and $Z_N[J]=(2\pi)^{2N}(\det A)^{-1/2}\exp(\frac12J^TA^{-1}J)$. At one site with eigenvalues $0.7,1.3,2.1,3.4$ and a random source, direct quadrature gave $24.507861622165$ and the closed form $24.507861623587$, a relative agreement of $5.8\times10^{-11}$.

The two-point function is the inverse of the quadratic form: $\langle\tilde A_\Phi(x)\tilde A_\Phi(y)\rangle=i\frac{1}{2\pi}P^{-1}(x-y)$, and that inverse is the Proca propagator.

### 2. The operator's three–one split needs no frame

The operator is $P\tilde A_\Phi=\Box_\Phi\tilde A_\Phi-\tilde\nabla_\Phi D\tilde A_\Phi-4\pi^2\nu_m^2\tilde A_\Phi$, which is $\tilde\nabla_\Phi\tilde F-4\pi^2\nu_m^2\tilde A_\Phi$ with $\tilde F=\mathrm{Vect}((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi)$ — the Proca equation. With $P_L=\tilde\nabla_\Phi\Box_\Phi^{-1}D$ and $P_T=1-P_L$, one has $DP_L=D\tilde\nabla_\Phi\Box_\Phi^{-1}D=D$ because $D\tilde\nabla_\Phi=\Box_\Phi$ (the divergence of a gradient is the d'Alembertian), so $P_L$ and $P_T$ are idempotent and $P_TP_L=0$ — the Helmholtz decomposition, built from the algebra's two canonical operators with no polarisation vector and no momentum frame.

Applying them gives $P\,P_L\tilde A_\Phi=-4\pi^2\nu_m^2P_L\tilde A_\Phi$ and hence the boxed split $P=(\Box_\Phi-4\pi^2\nu_m^2)P_T-4\pi^2\nu_m^2P_L$, with $P_L$ of rank one and $P_T$ of rank three. The mass is the only thing that acts on the longitudinal direction: every other term annihilates $P_L$, because the d'Alembertian and the gradient-of-divergence cancel there exactly.

### 3. The determinant and the count of three

$\det P=(\det(\Box_\Phi-4\pi^2\nu_m^2))^3\cdot(-4\pi^2\nu_m^2)$, the cube from the rank-three projector and the single factor from the rank-one one; in momentum space $\det P=-4\pi^2\nu_m^2(k^2-4\pi^2\nu_m^2)^3$, with eigenvalues $-\nu_m^2$ once along $k$ and $k^2-\nu_m^2$ three times on the transverse plane.

Both statements were checked exactly: for eight random timelike momenta with $2\pi\nu_m=0.7$ the computed eigenvalues matched $\{-\nu_m^2,k^2-\nu_m^2,k^2-\nu_m^2,k^2-\nu_m^2\}$ to a relative $2.5\times10^{-15}$. The cube is the three polarisations: the Gaussian's amplitude per mode is $(\det)^{-1/2}$, so the transverse factor contributes $(k^2-\nu_m^2)^{-3/2}$ — three powers, one per state.

The inverse displays the same split: $P^{-1}=\frac{P_T}{\Box_\Phi-4\pi^2\nu_m^2}-\frac{P_L}{4\pi^2\nu_m^2}$, which in momentum space is $\frac{g_{\imath\jmath}-2\pi\nu_{\imath} 2\pi\nu_{\jmath}/\nu_m^2}{k^2-4\pi^2\nu_m^2+i\epsilon}$ — the standard Proca propagator. Both forms were checked against each other on six random momenta, agreeing to $4.4\times10^{-16}$ after raising indices, and the projector form inverts the operator to $1.2\times10^{-14}$.

### 4. The ghost is invisible

The longitudinal eigenvalue is $-\nu_m^2$ at every momentum, with no $k$ and no source in it, so $\prod_{\imath}(-\nu_m^2)$ is a constant multiplying $Z[\tilde J_\Phi]$ and cancelling in every normalised correlator. It contributes a phase and not a modulus: the Gaussian factor $(-\nu_m^2)^{-1/2}$ for $\nu_m^2>0$ is $i/|\nu_m|$, a constant times $i$, and the product over modes is a formal phase — the article states it as formal.

It is not the spacelike branch of the polar chart and not a particle: it is the longitudinal eigenvalue of the covariant operator, negative because the Proca operator is indefinite in the Lorentzian sign pattern — the kinetic term already is, in the time direction. The Euclidean operator has no ghost at all: with $\delta_{\imath\jmath}$ in place of $g_{\imath\jmath}$ the eigenvalues are $m^2$ once and $N+m^2$ three times and the determinant is $+m^2(N+m^2)^3$, positive for every $p$ and every $m>0$ — checked at $p=(0.2,0.1,-0.3,0.5)$, $(1,0.4,0,0.2)$, $0$ and $(3,-2,1,0.5)$.

### 5. The massless limit exists on conserved sources and only there

At $\nu_m=0$ the longitudinal eigenvalue vanishes, $\det P=0$, the Gaussian has a flat direction at every momentum, and the flat direction is the orbit $\tilde A_\Phi\mapsto\tilde A_\Phi+\tilde\nabla_\Phi\chi$ — so the Proca integral needs no fixing of the representative and the Maxwell integral cannot do without one. This is not a technical convenience: it is the same statement as "the mass breaks the local symmetry", read as a path integral.

Contracting the inverse with a source gives $\tilde J_\Phi P^{-1}\tilde J_\Phi=\frac{\tilde J_T^2}{\Box_\Phi-4\pi^2\nu_m^2}-\frac{(\tilde J_L)^2}{4\pi^2\nu_m^2}$, and the second term diverges as $\nu_m\to0$ unless $\tilde J_L=0$, i.e. unless $D\tilde J_\Phi=0$. The numbers: for a conserved source the longitudinal term was exactly zero at every $\nu_m$ tried, and for a non-conserved one it grew as $1/\nu_m^2$, from $1.07\times10^2$ at $2\pi\nu_m=10^{-1}$ to $1.07\times10^8$ at $2\pi\nu_m=10^{-4}$.

The Maxwell fixing parameter has no Proca analogue: there the longitudinal coefficient is a free number $\xi$, here it is fixed at $1/\nu_m^2$ by the mass, so the theory has no representative to fix and no parameter.

### 6. The semiclassical expansion and what the integral adds

The saddle is the classical field, and it splits with the operator: $P\tilde A_{\mathrm{cl},\Phi}=-\tilde J_\Phi$ implies $\tilde A_{\mathrm{cl},\Phi}=-\frac{P_T\tilde J_\Phi}{\Box_\Phi-4\pi^2\nu_m^2}+\frac{P_L\tilde J_\Phi}{4\pi^2\nu_m^2}$ — the transverse part propagates, the longitudinal part does not, its operator being a constant, so a gradient source produces an unsuppressed classical field with no wave equation in it.

The one-loop term is $\Gamma_{\mathrm{1\,loop}}=\frac12\mathrm{tr}\log P=3\cdot\frac12\mathrm{tr}\log(\Box_\Phi-4\pi^2\nu_m^2)+\frac12\mathrm{tr}\log(-4\pi^2\nu_m^2)$, the last term field-free: the one-loop effective action of the free Proca field is exactly three times a free scalar's, and the ghost adds a constant.

The saddle's divergence is fixed by the source and not the equation: applying $D$ to $P\tilde A_{\mathrm{cl},\Phi}=-\tilde J_\Phi$ kills the first two terms and gives $-4\pi^2\nu_m^2D\tilde A_{\mathrm{cl},\Phi}=D\tilde J_\Phi$, so the Lorenz condition holds exactly when the source is conserved — the constraint is neither imposed nor lost but a relation between saddle and source.

Adds: the frame-free derivation of the three–one split; the exactness of the ghost's eigenvalue, constant with no derivative, so its contribution is a constant and its sign the metric's; and the statement that no representative needs fixing, the rank of $P_L$ being the whole argument. Does not add a value: the propagator, the determinant and the one-loop effective action are the standard ones; the measure is formal as for every field in the corpus; and a dynamical connection is not treated, which is what keeps the integral Gaussian.

## Five-Sentence Summary

1. The Proca integral is an ordinary Gaussian with a flat measure, verified on a lattice to a relative $5.8\times10^{-11}$ against direct quadrature.
2. The operator splits as $P=(\Box_\Phi-4\pi^2\nu_m^2)P_T-4\pi^2\nu_m^2P_L$ using only the divergence and the gradient, with $P_L$ of rank one and $P_T$ of rank three.
3. The determinant is $-4\pi^2\nu_m^2(k^2-4\pi^2\nu_m^2)^3$, its cube being the three polarisations, and the ghost is the field-independent longitudinal eigenvalue $-\nu_m^2$ contributing only a formal phase.
4. At $\nu_m=0$ the flat direction is the gauge orbit, so only the Proca integral exists unfixed, and the limit exists on conserved sources and only there, diverging as $1/\nu_m^2$ otherwise.
5. The one-loop effective action is exactly three times a scalar's, the Lorenz condition holds when the source is conserved, and no closed form here is new.

## One-Sentence Version

The free Proca path integral is an ordinary Gaussian whose determinant's cube is the three polarisations, whose ghost is a field-independent eigenvalue $-\nu_m^2$, and whose massless limit exists only for conserved sources — a frame-free derivation of a standard result.

## What This Simplification Omits

- The conventions section, the derivation of the action's middle term from the polar identity, the open questions, the summary, the notation table and the further reading.

Kept: the claim; the symbol list; the reality condition and the action; the source pairing; the functional with its flat measure; the lattice identity with both numbers and the $5.8\times10^{-11}$ agreement; the two-point function; the operator and the projector algebra with $D\tilde\nabla_\Phi=\Box_\Phi$; the boxed split and the ranks; the determinant in both forms; the eigenvalue check to $2.5\times10^{-15}$; the cube reading; the propagator in both forms with the $4.4\times10^{-16}$ and $1.2\times10^{-14}$ checks; the ghost's constancy, phase and non-particle status; the Euclidean signs with the four checked momenta; the vanishing eigenvalue and the orbit; the source contraction with the $1.07\times10^2$ and $1.07\times10^8$ values; the $\xi$ comparison; the saddle split; the one-loop trace; the saddle divergence relation; and the adds/does-not-add list.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the operator's three-one split, and the projection read is the longitudinal weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
