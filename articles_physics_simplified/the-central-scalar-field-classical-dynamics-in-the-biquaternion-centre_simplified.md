# __The Central Scalar Field: Classical Dynamics in the Biquaternion Centre (simplified)__

----> <a href="../articles_physics/the-central-scalar-field-classical-dynamics-in-the-biquaternion-centre.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra has a distinguished two-dimensional real subspace commuting with everything — the centre $\mathbb{B}_C=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$ — and a field valued there obeys $\left(\Box_\Phi-(2\pi\nu_m)^{2}\right)\tilde\Xi=-g\rho\,e_t$, whose static point source gives the Yukawa field $\tilde\Xi=gQ\,e^{-r/(1/(2\pi\nu_m))}/(4\pi r)\,e_t$, whose interaction with a test source is exactly the central-force problem.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ with $e_t=1$, $\vec e_\imath^{2}=-e_t$; $\mathbb{B}_\Psi$ and $\mathbb{B}_\Phi$ the two sectors; $\mathbb{B}_C$ the centre; $\tilde\Xi=\xi e_t$ with $\xi=\xi_1+i\xi_2$ a complex scalar; $\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ the central d'Alembertian; $\nu_m$ the mass frequency so $1/(2\pi\nu_m)$ is the range; $\rho$ the prescribed source density, $Q$ the source strength, $g$ the field coupling, $g_{\mathrm t}$ the test coupling; $\kappa=gg_{\mathrm t}Q/(4\pi)$; $A=gQ/(4\pi)$; $\theta_{\mathrm{pwp}}$ the plane-wave angle; $\theta_{\mathrm{cen}}$ the central phase; $\tilde J_\Phi$ the conserved current.

## The Load-Bearing Ideas

### 1. The centre, and why a scalar lives there

$\mathbb{B}_C=\{\tilde Q\in\mathbb{B}:[\tilde Q,\vec e_\imath]=0\}=\{Q_te_t:Q_t\in\mathbb{C}\}=\mathrm{span}_\mathbb{R}\{e_t,ie_t\}$: a subalgebra isomorphic to $\mathbb{C}$, two-dimensional over $\mathbb{R}$, meeting the sectors in one real direction each, $\mathbb{B}_C\cap\mathbb{B}_\Psi=\mathbb{R}e_t$ and $\mathbb{B}_C\cap\mathbb{B}_\Phi=\mathbb{R}ie_t$. It is closed under multiplication, since $Q_te_t\cdot Q_{t,2}e_t=Q_tQ_{t,2}e_t$, so a centre-valued field admits polynomial self-interactions without leaving the scalar sector. The field is $\tilde\Xi=\xi e_t$ with $\xi=\xi_1+i\xi_2$, the real part occupying the informational sector's scalar direction and the imaginary part the material sector's — the algebraic reason the second-order scalar structure does not organise itself by the sectors. A centre-valued field is a Lorentz scalar in two senses: invariant under rotor conjugation, since it commutes with the rotor, and inert under the rotations of its value space.

### 2. The action and the field equation

$\mathcal L=-\frac12\sum_\imath\partial_\imath\xi\partial_\imath\xi-\frac12(2\pi\nu_m)^{2}\xi^{2}+g\rho\xi$ with $d^4r=c\,dr_t'\,dr_x\,dr_y\,dr_z$: the standard kinetic and mass terms with the sign that makes the energy positive, and the source coupling with the sign fixed by like sources attracting. Its Euler–Lagrange equation is $\left(\Box_\Phi-(2\pi\nu_m)^{2}\right)\tilde\Xi=-g\rho\,e_t$, and the operator is a central scalar differential operator with real coefficients, so it acts on the single component: the biquaternion field equation and the ordinary scalar equation are the same equation. The free field obeys $\left(\Box_\Phi-(2\pi\nu_m)^{2}\right)\tilde\Xi=0$, the biquaternionic Klein–Gordon equation read as a classical wave equation.

### 3. Plane waves and the range

A plane wave $\tilde\Xi=\tilde\Xi_0\exp(i\theta_{\mathrm{pwp}})$ with $\theta_{\mathrm{pwp}}=2\pi\vec\nu_\Phi\cdot\vec r-\omega r_t'/c$ and $\tilde\Xi_0\in\mathbb{C}$ requires $\omega^{2}=c^{2}4\pi^{2}\nu_\Phi^{2}+c^{2}(2\pi\nu_m)^{2}$. The wave speed is frequency-dependent and exceeds $c$ for every finite $1/(2\pi\nu_m)$: $\omega/\nu_\Phi=c\sqrt{1+\nu_m^{2}/\nu_\Phi^{2}}>c$ — the field is dispersive and the phase velocity is not the signal velocity. A static field obeys $(\Delta_\Phi-(2\pi\nu_m)^{2})\xi=-g\rho$; the Green's function of the screened Poisson operator decays exponentially, $G(r)=\exp(-r/(1/(2\pi\nu_m)))/(4\pi r)$ with $r=\lvert\vec r\rvert$, so $1/(2\pi\nu_m)$ is the range: beyond a few such lengths the field is exponentially suppressed, while in the massless case $2\pi\nu_m=0$ the range is infinite.

### 4. The static central solution and its energy

A point source of strength $Q$ at the origin gives $\tilde\Xi=\frac{gQ\,e^{-r/(1/(2\pi\nu_m))}}{4\pi r}e_t$, the Yukawa field; in the massless limit it becomes $\tilde\Xi=\frac{gQ}{4\pi r}e_t$, the $1/r$ potential the central-force articles treat as the inverse-square force's potential energy. The solution is static and spherically symmetric, a function of $r$ alone, and centre-valued at every point, so it commutes with every rotor. The moving case is the scalar counterpart of the Liénard–Wiechert potential: $\tilde\Xi=\frac{gQ}{4\pi}\frac{1}{R(1-\vec\beta\cdot\vec u)}e_t$ at retarded time $r_{\mathrm{ret},t}'=r_t'-R$, with the same retarded denominator but one potential function and no vector counterpart. The energy density $T_{tt}=\frac{1}{2c^{2}}(\partial\xi/\partial r_t')^{2}+\frac12(\vec\nabla_\Phi\xi)^{2}+\frac12(2\pi\nu_m)^{2}\xi^{2}>0$ is positive for every configuration. For the massless field $\xi=A/r$ with $A=gQ/(4\pi)$, the gradient energy outside a sphere of radius $a$ is $E_{\mathrm{field}}(a)=2\pi A^{2}\int_a^\infty dr/r^{2}=2\pi A^{2}/a=g^{2}Q^{2}/(8\pi a)$ — exact and checked by direct integration, positive as it must be, and divergent as $a\to0$, the classical self-energy of the point-source idealisation and not a property of the framework.

### 5. The test particle reduces to the central-force problem

A test source of coupling $g_{\mathrm t}$ and unit strength in that field has potential energy $E(r)=-g_{\mathrm t}\xi(r)=-\frac{gg_{\mathrm t}Q\,e^{-r/(1/(2\pi\nu_m))}}{4\pi r}=-\kappa\frac{e^{-r/(1/(2\pi\nu_m))}}{r}$ with $\kappa=gg_{\mathrm t}Q/(4\pi)>0$, negative and increasing to zero at infinity: the configuration is bound. In the massless limit $E(r)=-\kappa/r$ and $\vec F=-\vec\nabla_\Phi E=-\frac{\kappa}{r^{2}}\vec u_r$, exactly the inverse-square force of the central-force articles. The force is central for an algebraic reason: the field is centre-valued and therefore invariant under rotations, its gradient transforms as a vector, and $\vec F=g_{\mathrm t}\frac{d\xi}{dr}\vec u_r$ is a real vector parallel to the position, pointing inward because $d\xi/dr<0$ for an attractive field, so $[\vec r,\vec F]=0$. The reduction is exact: for $2\pi\nu_m=0$ the relativistic orbit is the precessing conic of the companion article, $r=p/[1+e\cos\omega(\theta-\theta_0)]$; for $\nu_m>0$ the potential is Yukawa with force $F=-\kappa e^{-r/(1/(2\pi\nu_m))}(r/(1/(2\pi\nu_m))+1)/r^{2}$ and the Binet equation is no longer linear. The coupling's meaning is fixed: $\kappa=gg_{\mathrm t}Q/(4\pi)$ is a product of field coupling, test coupling and source strength, and the framework does not fix these numbers.

### 6. The central phase, the current, and no intrinsic magnetism

A complex central scalar carries $\tilde\Xi\to e^{i\theta_{\mathrm{cen}}}\tilde\Xi$ with real $\theta_{\mathrm{cen}}$; because $i$ is central, $e^{i\theta_{\mathrm{cen}}}$ commutes with every element and in particular with the gradient, so this is a symmetry of the field equation. The complex Lagrangian is invariant and Noether's theorem gives $\tilde J_\Phi=\frac{i}{2}(\xi^{*}\tilde\nabla_\Phi\xi-\xi\tilde\nabla_\Phi\xi^{*})$ with $\langle\tilde\nabla_\Phi,\tilde J_\Phi\rangle_{\natural}=0$ on shell, checked on a superposition of two on-shell plane waves of different momenta; the time component is the charge density and its integral the charge, and the current vanishes identically for a real field. The normalisation of the current is a convention, its conservation is not. There is no intrinsic magnetism, for three independent reasons: no internal vector, hence no spin, since the centre is the rotationally invariant subspace with no internal direction for a rotation to act on; no vector potential, hence no magnetic field, since the equation is a single scalar equation with no connection or field-strength tensor, so the static solution has a scalar potential only; and no spin–orbit coupling of intrinsic origin, since the Zeeman, Stern–Gerlach and spin–orbit couplings all require the internal vector the central scalar lacks — the field-theoretic form of the spin-zero condition.

## What the Article Does Not Claim

It does not fix $g$, $g_{\mathrm t}$, $Q$ or the mass length $1/(2\pi\nu_m)$: the algebra fixes the potential's form once they are given, and the inverse-square law follows from the massless limit. It does not treat a dynamical source: the source density is prescribed, and its back-reaction is a coupled system left aside. It does not regulate the self-energy: the point-source divergence is a classical statement whose resolution belongs to whatever regulates the source at short distances. It does not claim intrinsic magnetism, spin or a vector potential. The normalisation of the current is a convention, not a result.

## Five-Sentence Summary

1. The centre is the algebra's unique rotationally invariant subalgebra, so a scalar field must live there and obeys a single central scalar equation.
2. Plane waves are dispersive with phase speed above $c$, and the static field has exponential range $1/(2\pi\nu_m)$.
3. A point source gives the Yukawa field, reducing to $gQ/(4\pi r)$ when massless, with positive energy density and a point-source self-energy diverging as $1/a$.
4. A test source sees the Yukawa potential and, when massless, exactly the inverse-square central force with $\kappa=gg_{\mathrm t}Q/(4\pi)$.
5. The central phase gives a conserved current by Noether's theorem, and the absence of an internal vector is why there is no intrinsic magnetism.

## One-Sentence Version

A centre-valued scalar field in the biquaternion algebra obeys one central scalar Klein–Gordon equation, whose static Yukawa solution and test-particle interaction reduce exactly to the central-force problem, with a conserved central-phase current and no intrinsic magnetism.

## What This Simplification Omits

- The open questions; the notation table and further reading; the detailed stress–energy conservation display; the algebraic-reading section, whose statements are absorbed into the ideas above.

Kept: the claim; the symbol list; the centre's definition, closure and sector intersections; the two-sense scalar property; the action and field equation; the dispersion relation and range; the Yukawa and massless solutions, the retarded formula and the energy with its divergence; the interaction energy, central-force identity and both orbit cases; the phase, current and three no-magnetism reasons; every non-claim.
