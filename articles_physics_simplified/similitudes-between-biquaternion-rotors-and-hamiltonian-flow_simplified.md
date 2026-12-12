# __Similitudes Between Biquaternion Rotors and Hamiltonian Flow (simplified)__

----> <a href="../articles_physics/similitudes-between-biquaternion-rotors-and-hamiltonian-flow.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A unit-norm biquaternion rotor $\tilde Q\mapsto R\tilde Q R^{*}$ and a Hamiltonian flow $dx/dr'_t=\{x,H\}$ share one shape — each is the exponential of a derivation — and on the coadjoint orbit, for linear Hamiltonians, they are the exact same one-parameter group; but the resemblance is a similitude, not an identity: it holds on a definite island and breaks at carriers, at non-linear Hamiltonians, in the boost sector, and already at free motion.

## The Load-Bearing Ideas

### 1. The shared shape, and the difference of kind

| | Rotor | Hamiltonian flow |
|---|---|---|
| Generating object | $G\in SL(2,\mathbb{C})$ | $H\in C^{\infty}(P)$ |
| Generator (derivation) | $\zeta_G=[G,\cdot]$ on $\mathbb{B}$ ($*$-unitary sector) | $D_H=\{\cdot,H\}$ on $C^{\infty}(P)$ |
| Exponential | $R=\exp(r'_tG)$ | flow ${\xi_{\mathrm{flw}}}_{r'_t}^{H}$ |
| Finite transformation | $\tilde Q\mapsto R\tilde Q R^{*}$ | $x\mapsto{\xi_{\mathrm{flw}}}_{r'_t}^{H}(x)$ |
| Carrier | finite-dimensional algebra $\mathbb{B}$ | infinite-dimensional space of functions |

The resemblance is of generators and exponentials, not an identification of structures, because the first column acts on a finite-dimensional algebra and the second on an infinite-dimensional algebra of functions, and a general derivation in the second column need not be of the form $\zeta_G$.

### 2. The exact agreement on the coadjoint orbit

Take $\vec S=S_1\vec e_x+S_2\vec e_y+S_3\vec e_z$, a real pure quaternion, with the Lie–Poisson bracket $\{S_i,S_j\}=\varepsilon_{\imath\jmath\ell}S_{\imath}$ and Casimir $S_1^{2}+S_2^{2}+S_3^{2}$; the orbits are the spheres $\lvert\vec S\rvert=\text{const}$, the Bloch sphere $\lvert\vec S\rvert=1$ being the pure-state orbit, and every Hamiltonian preserves $\vec S^{2}$ automatically. For the linear Hamiltonian $H(\vec S)=\omega\,\vec u_{\mathrm r}\cdot\vec S$, the flow is $\frac{dS_i}{dr'_t}=\omega(\vec u_{\mathrm r}\times\vec S)_i$ — precession about $\vec u_{\mathrm r}$ at angular velocity $\omega$ — while the rotor $R(r'_t)=\exp(r'_tG)$ with $G=\tfrac{\omega}{2}\vec u_{\mathrm r}$ is unit-norm (the generator is traceless) and rotates $\vec S$ about $\vec u_{\mathrm r}$. The generators agree exactly:

$$
\boxed{\ [G,\vec S]=2\,G\times\vec S=\omega\,\vec u_{\mathrm r}\times\vec S=\{\vec S,H\}\ }
$$

since $[G,\vec S]=G\vec S-\vec SG=2G\times\vec S$ and $2G=\omega\vec u_{\mathrm r}$; equivalently the Hamiltonian generating the flow of $G$ is $H_G(\vec S)=2G\cdot\vec S$. The factor $2$ is the spinor double cover: the rotor parameter is half the rotation angle, so the Hamiltonian, generating the rotation at the full rate, is twice the natural pairing — and if the generator is taken in the adjoint representation, $G_{\mathrm{vec}}=2G$, the Hamiltonian is the plain pairing $H=G_{\mathrm{vec}}\cdot\vec S$ and no factor appears. Both sides are derivations agreeing on the coordinate functions $S_i$, hence on the polynomial algebra they generate, and the agreement descends to the orbit because both annihilate the Casimir; consequently

$$
\boxed{\ \rho\bigl(\exp(r'_tG)\bigr)={\xi_{\mathrm{flw}}}_{r'_t}^{H_G}\quad\text{on the orbit, for all }r'_t\ }
$$

Verified: the generator identity to $2\times10^{-16}$ on three independent axes and the flow identity to $8\times10^{-15}$ out to $r'_t=2$, on two independent Hamiltonians, $\omega_3S_3$ and $\omega_1S_1$, with the rotor normalisation respected throughout. The map $G\mapsto H_G$ is a linear isomorphism from the compact Lie algebra $\mathfrak{su}(2)$ onto the linear functions on the orbit, intertwining the exponential with the flow — the exact sense of the similitude. The generator is not the Legendre transform of the kinetic energy: that is the quadratic Casimir $\tfrac12\vec S\cdot\vec S$, which has vanishing bracket with every $S_i$ and generates no flow at all — a constant of the motion, not a generator.

### 3. Break (1): different carriers and dimensions

A rotor is an element of a finite-dimensional group — $SL(2,\mathbb{C})$, real dimension six, or its $*$-unitary subgroup $SU(2)$, real dimension three — acting on $\mathbb{B}$ (real dimension eight) by a representation; a Hamiltonian flow is an element of the group of canonical transformations, whose Lie algebra is the functions modulo constants, infinite dimensional for a continuous phase space. The correspondence is therefore an *inclusion*: the linear Hamiltonians generate a finite-dimensional subgroup, the image of the rotation subgroup $SU(2)$ of real dimension three, and it is not a surjection in either direction. A general flow is canonical but not a rotor, and a general rotor acts on the whole algebra while its Hamiltonian twin is defined only on the orbit and only through the linear Hamiltonian.

### 4. Break (2): a non-linear Hamiltonian

Take $H(\vec S)=\digamma_{\mathrm{cff}}S_3^{2}$ (with $\digamma_{\mathrm{cff}}$ a coefficient), still a perfectly good Hamiltonian on the same phase space. Its flow is $\frac{dS_i}{dr'_t}=2\digamma_{\mathrm{cff}}S_3(\vec u_z\times\vec S)_i$ — precession about $\vec e_z$ whose angular velocity $2\digamma_{\mathrm{cff}}S_3$ depends on the latitude: $1.8\digamma_{\mathrm{cff}}$ at $S_3=0.9$ and $0.6\digamma_{\mathrm{cff}}$ at $S_3=0.3$. The generator at the point is the inner derivation by $G(\vec S)=\digamma_{\mathrm{cff}}S_3\vec u_z$, which matches at every point — but $G(\vec S)$ depends on the point: there is no single fixed element $G$ with $[G,\vec S]=2\digamma_{\mathrm{cff}}S_3(\vec u_z\times\vec S)$ for all $\vec S$, because the left side is linear in $\vec S$ with fixed $G$ and the right side is quadratic. Hence this flow is not the flow of any rotor, and the obstruction is quantitative and was checked pointwise: matching by an inner derivation at $\vec S$ requires a field-dependent generator — $\digamma_{\mathrm{cff}}S_3\vec u_z$ up to an element of the centralizer of $\vec S$ — and no fixed $G$ works for all $\vec S$. So the phrase "they agree on their generators" fails precisely here: for a non-linear Hamiltonian the *generator itself* is a vector field outside the image of the rotor Lie algebra, and there is no rotor to agree with even infinitesimally.

### 5. Break (3): the boost sector

The spin orbit uses $*$-unitary rotations; the relativistic part uses boosts. In the positive-rapidity convention, $\Lambda=\exp(+\tfrac{\theta_{\mathrm{bst}}}{2}i\vec u_{\mathrm b})=\cosh\tfrac{\theta_{\mathrm{bst}}}{2}+i\sinh\tfrac{\theta_{\mathrm{bst}}}{2}\vec u_{\mathrm b}$, of unit norm and Hermitian, $\Lambda^{*}=\Lambda$; acting on $\tilde V_{\Phi,\mathrm{lab}}=\gamma(i\,e_t+\vec v)=\cosh\theta_{\mathrm{rap}}(i\,e_t+\tanh\theta_{\mathrm{rap}}\,\vec u_{\mathrm{rap}})$ with $\vec u_{\mathrm b}=\vec u_{\mathrm{rap}}$ it gives the rest-frame velocity, $\Lambda\tilde V_{\Phi,\mathrm{lab}}\Lambda^{*}=i\,e_t$ — verified at $v=0.3$ and $v=0.6$, the transformed time component $i$ and the spatial part vanishing at the $10^{-16}$ level. Its generator $G=\tfrac12i\vec u_{\mathrm b}$ lies in the scalar-free part of $\mathbb{B}_\Psi$, not in $\mathbb{B}_\Phi$, and its action is the anticommutator $\zeta_G(\tilde Q)=G\tilde Q+\tilde QG$, which is not a derivation of $\mathbb{B}$: the Leibniz defect is $0.51$ on a representative case, and the finite map $\rho(\Lambda)$ is not an algebra automorphism (defect $0.62$). So in the boost sector the rotor is still a group action preserving the norm, but an action by linear maps that are not algebra automorphisms, generated by a map that is not a derivation. The correspondence with Hamiltonian flow is lost for a sharper reason: the infinitesimal boost is not a vector field on the spin orbit at all — for $G=\tfrac12i\vec u_{\mathrm b}$,

$$
\zeta_G(\vec S)=G\vec S+\vec SG=-i(\vec u_{\mathrm b}\cdot\vec S)e_t,
$$

an imaginary scalar (verified numerically on random orbit points), lying along $e_t$ outside the three-dimensional real pure-quaternion space that carries the orbit — not a tangent vector to the orbit, not even in the space. The boost therefore does not act on the spin orbit, and the agreement is with the rotation subgroup alone — the sector where the pure boosts do not close, their commutator producing the Thomas–Wigner rotation.

### 6. Break (4): free motion and translation

On the phase plane $(q,p)$ with $H=p^{2}/(2m)$, the flow is the shear $(q,p)\mapsto(q+\tfrac{p}{m}r'_t,\,p)$, translating by an amount proportional to the momentum. Represent a material four-vector as $\tilde R_\Phi=i\,e_t+q\vec e_x$ with $\langle\tilde R_\Phi\rangle_{\natural}=-1+q^{2}$; the shear changes $q$, hence changes the norm: with $q=1$, $p/m=0.7$, the norm moves from $0.0000$ at $r'_t=0$ to $0.8225$ at $r'_t=0.5$ and $1.8900$ at $r'_t=1.0$. A rotor conjugation preserves the norm, so this flow is not any rotor conjugation — not even a norm-preserving map. The obstruction is that a rotor conjugation is linear in $\tilde Q$ and fixes the origin, $\Lambda\,0\,\Lambda^{*}=0$, while a translation is affine and moves the origin; no unit-norm biquaternion generates a shift, and the dimension count settles it (the restricted Poincaré group has ten real dimensions, $SU(2)$ six). The generator of a translation, $\partial/\partial R_{\imath}$, is a derivation of the function algebra but not an inner derivation of $\mathbb{B}$ — the same failure as the non-linear example in a sharper form: there the generator was the inner derivation of a point-dependent element, here it is the inner derivation of no element at all. A borderline case: the harmonic oscillator's flow is a rotation of the phase plane and its dynamical group $SU(1,1)$ is realised by boosts with the phase by the compact rotation, but identifying the oscillator phase plane with a plane of $\mathbb{B}_\Phi$ is an additional step the algebra itself does not supply.

### 7. The normalisation has no counterpart

Unit norm, $\langle R\rangle_{\natural}=RR^{\natural}=e_t$, is what makes the conjugation preserve the norm and $\mathbb{B}_\Phi$ and what selects the scalar-free generators — and it must be kept distinct from unitarity, $RR^{*}=e_t$. The two coincide for real quaternions (rotations) but not in general: a boost rotor is unit-norm and Hermitian, hence not $*$-unitary; while a quantum evolution operator $\exp(-i\theta_{\mathrm{evo}})$ with a Hamiltonian having a trace part is $*$-unitary but has $N=\exp(-2i\theta_{\mathrm{evo}})e_t\neq e_t$. On the flow side there is no counterpart: every function $H$ generates a canonical flow, with no equation $H$ or the flow must satisfy — the analogue of "the generator is traceless" would be "the Hamiltonian preserves the symplectic form", which every Hamiltonian does. $SU(2)$ is a constrained object; the flow group is not — and that asymmetry is one reason the resemblance is not an isomorphism.

## What the Article Does Not Claim

- It does not claim an isomorphism: the generator-and-exponential pattern is shared, the structures are not isomorphic.
- The agreement is not global: it is an inclusion of the three-dimensional rotation subgroup into an infinite-dimensional group, on the orbit, for linear Hamiltonians only.
- The boost sector is not a derivation, not an automorphism, and not an action on the spin orbit — the defects $0.51$ and $0.62$ are not numerical noise to be repaired.
- Free motion is outside from the start, and translations are not rotors; the oscillator match requires an extra identification.
- Unit norm is not unitarity, and "unit modulus" is a constraint on the biquaternion norm, not on matrix unitarity.

## Five-Sentence Summary

1. A rotor and a Hamiltonian flow share the shape of a derivation exponentiated to a one-parameter group, but one is a group action on a finite-dimensional algebra and the other the flow of a vector field on a phase space.
2. On the coadjoint orbit with the linear Hamiltonian $H=\omega\vec u\cdot\vec S$ the two agree exactly, with $[G,\vec S]=\{\vec S,H_G\}$ and $H_G=2G\cdot\vec S$, the factor $2$ being the spinor double cover, verified to $2\times10^{-16}$ and $8\times10^{-15}$.
3. The agreement is only an inclusion: finite against infinite dimensions, three-dimensional rotation subgroup against the whole canonical group.
4. A non-linear Hamiltonian has a latitude-dependent generator with no fixed algebra element, the boost's generator is an anticommutator with defects $0.51$ and $0.62$ whose image is an imaginary scalar off the orbit, and free motion's shear does not even preserve the norm.
5. The unit-norm constraint that carves out $SU(2)$ has no analogue on the flow side, which is why the similitude must be stated together with its boundary.

## One-Sentence Version

Rotor conjugation and Hamiltonian flow are the same one-parameter group exactly on the coadjoint orbit for linear Hamiltonians, and everywhere else only a likeness — of shape, not of structure.

## What This Simplification Omits

- The full verification runs, the derivation of the Lie–Poisson flow, the geodesic-flow reading of the free rotor, the oscillator discussion in full, and the Summary of Notation and Further Reading.

Kept: both constructions with their generators; the five-row comparison table with all five rows; the difference-of-kind statement; the orbit with its bracket, Casimir, spheres and Bloch sphere; the linear Hamiltonian, its precession, the rotor and the two boxed identities with the factor-2 explanation and the adjoint alternative; the descent-to-the-orbit argument; both tolerances, both Hamiltonians and the range $r'_t=2$; the linear isomorphism statement; the Casimir-is-not-a-generator remark; the dimension and inclusion statements; the non-linear example with the flow, both latitude values, the field-dependent generator and the pointwise check; the boost with its convention, Hermiticity, verification values, sector, anticommutator, both defects and the off-orbit image; the Thomas–Wigner remark; the shear with all three norm values and the origin argument; the ten-versus-six count; the translation generator statement; the oscillator caveat; the unit-norm versus unitarity distinction with the evolution-operator counterexample and the no-counterpart asymmetry.
