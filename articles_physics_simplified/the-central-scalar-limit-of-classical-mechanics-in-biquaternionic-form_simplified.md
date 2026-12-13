# __The Central-Scalar Limit of Classical Mechanics in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/the-central-scalar-limit-of-classical-mechanics-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The central-scalar limit is the restriction in which every scalar of a problem — mass, energy, potential, time — is a central scalar, a real multiple of $e_t$ in the Hermitian sector, and every configuration quantity is a real vector in $\mathrm{span}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb B_\Phi$, with no vector direction of $\mathbb B_\Psi$ occupied — which makes the central force exactly the force that commutes with the position and angular-momentum conservation the same algebraic condition.

**Symbols:** $\mathbb B=\mathbb C\otimes_\mathbb R\mathbb H$; $\mathbb B_\Phi$ the anti-Hermitian (material) sector, $\mathbb B_\Psi$ the Hermitian (informational) sector, $\mathbb B_C$ the centre; $\tilde R_\Phi$ the worldline, $r_t'=t'$ the temporal coefficient; $\vec r$ position, $\vec p$ momentum, $\vec v$ velocity, $\vec F$ force, $m$ mass; $T$ kinetic energy, $V$ potential, $E$ energy; $\vec L$ angular momentum; $\langle\cdot\rangle_\natural$ the biquaternion norm; $R$ a rotation rotor; $[\cdot,\cdot]$ the quaternion commutator, $\{\cdot,\cdot\}$ the Poisson bracket; $r,\theta$ polar coordinates, $A$ area, $h=L/m$, $u=1/r$; $\kappa$ a force constant, $p$ the conic parameter, $e$ eccentricity.

## The Load-Bearing Ideas

### 1. Where the world is placed, and the kinetic sign

The full worldline is $\tilde R_\Phi(r_t')=ir_t'e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z$; in the non-relativistic limit the scalar direction $ie_t$ becomes inert and the configuration space is $ie_t\mathbb R\oplus\mathrm{span}\{\vec e_x,\vec e_y,\vec e_z\}\subset\mathbb B_\Phi$. Every non-vector quantity is central: mass $me_t$, kinetic energy $\frac12m\lvert\vec v\rvert^{2}e_t$, potential $V(r)e_t$, time the parameter multiplying $ie_t$ — Hermitian, hence in the informational sector, while the configuration is material. The kinetic energy of a pure vector is minus half the quaternion square, $\frac12m\vec v^{2}=-\frac12m\lvert\vec v\rvert^{2}e_t$, since $\vec v^{2}=-\lvert\vec v\rvert^{2}e_t$; the physically positive $T=-\frac12m\vec v^{2}=\frac12m\langle\vec v\rangle_\natural=\frac12m\lvert\vec v\rvert^{2}e_t$ is the norm of the velocity up to the mass, the sign being the same $\vec e_{\imath}^{2}=-e_t$ that gives the three-space its Euclidean norm.

### 2. The definition, and two limits distinguished

The limit is a restriction on allowed elements: position, momentum $m\,d\vec r/dt'$ and force $d\vec p/dt'$ real vectors; a central scalar potential $\tilde\Xi=V(\lvert\vec r\rvert)e_t$ in $\mathbb B_\Psi$, depending on position only through the rotation-invariant $\lvert\vec r\rvert=\sqrt{\langle\vec r\rangle_\natural}$; a central scalar energy $Ee_t$. Because $\langle R\vec rR^{*}\rangle_\natural=R\langle\vec r\rangle_\natural R^{*}=\langle\vec r\rangle_\natural$ for a unit real rotor $R$, a central scalar potential is automatically spherically symmetric — its symmetry is trivial. Two logically independent restrictions are combined: the non-relativistic limit, a statement about kinematics ($v$ small, the boost degenerating to a shear, $ie_t$ inert), and the central-scalar restriction, a statement about which directions are occupied (scalars central, configuration real vector, no $\mathbb B_\Psi$ vector excited).

### 3. Central force, angular momentum, and one algebraic condition

A force is central when $\vec F\parallel\vec r$, equivalently $\vec r\times\vec F=0$, equivalently $[\vec r,\vec F]=0$ — since $\vec a\vec b=-\vec a\cdot\vec b\,e_t+\vec a\times\vec b$ and $[\vec a,\vec b]=2\vec a\times\vec b$ — so a central force is exactly one that commutes with the position. Angular momentum is $\vec L=\vec r\times\vec p=\frac12[\vec r,\vec p]$, the vector part of the product $\vec r\vec p=-\vec r\cdot\vec p\,e_t+\vec L$, the scalar part being minus the inner product. Conservation follows in two lines: $d\vec L/dt'=\frac12([d\vec r/dt',\vec p]+[\vec r,\vec F])=\frac12[\vec r,\vec F]$, since $[d\vec r/dt',d\vec r/dt']=0$ and $d\vec p/dt'=\vec F$, so $d\vec L/dt'=0$ if and only if $[\vec r,\vec F]=0$ — the conservation of angular momentum and the centrality of the force are the same algebraic condition. Planar motion follows: $\vec r\cdot\vec L=0$ puts the motion in a plane, where $L=mr^{2}d\theta/dt'$ and the areal velocity $dA/dt'=\frac12r^{2}d\theta/dt'=L/(2m)$ is constant — Kepler's law, and it holds for every central force, not only the inverse-square one.

### 4. The reduction to one dimension

With $L$ constant the kinetic energy separates, $T=\frac12m(dr/dt')^{2}+\frac{L^{2}}{2mr^{2}}$, and the energy becomes a one-dimensional problem in the radius with effective potential $V_{\mathrm{eff}}(r)=V(r)+\frac{L^{2}}{2mr^{2}}$: $E=\frac12m(dr/dt')^{2}+V_{\mathrm{eff}}(r)$ constant, and $m\,d^{2}r/dt'^{2}=-dV_{\mathrm{eff}}/dr=-dV/dr+L^{2}/(mr^{3})$. Binet's equation for the orbit, with $u=1/r$ and $h=L/m$, is $\frac{d^{2}u}{d\theta^{2}}+u=-\frac{F(1/u)}{mh^{2}u^{2}}$ with $F(r)$ the outward radial force. For the linear force $F(r)=-m\omega^{2}r$ it becomes $\frac{d^{2}u}{d\theta^{2}}+u=\omega^{2}/(h^{2}u^{3})$, nonlinear in $u$, yet its orbits are closed ellipses centred on the origin; for the inverse-square force it is $\frac{d^{2}u}{d\theta^{2}}+u=\frac{\kappa}{mh^{2}}=\frac1p$ with $p=L^{2}/(m\kappa)$, giving $u=1/p+C\cos(\theta-\theta_0)$ and $r=p/(1+e\cos(\theta-\theta_0))$ with $e=Cp$ — the conic of the Kepler and Coulomb problems.

### 5. The rotation group and the bracket algebra

Rotations of the real three-space are adjoint actions of unit real rotors, $\vec a\mapsto R\vec aR^{*}$ with $R=\cos\frac\theta2+\sin\frac\theta2\vec u$, and the generators are the real vector directions themselves up to a factor two, $[\vec e_{\imath},\vec e_{\jmath}]=2\epsilon_{\imath\jmath k}\vec e_{\imath}$. The components of $\vec L$ satisfy $\{L_{\mathrm{orb},i},L_{\mathrm{orb},j}\}=\epsilon_{\imath\jmath\ell}L_{\mathrm{orb},k}$ under the Poisson bracket, the classical form of the quantum commutation relations. The quaternion commutator and the Poisson bracket must not be conflated: the former is a product in a three-dimensional subspace and equals twice the cross product. What the limit excludes: internal vectors $i\vec s\in\mathbb B_\Psi$ (which would precess under torques and produce spin-orbit and magnetic effects); noncentral scalars (which would break rotation invariance); noncentral vector couplings such as $q\vec v\times\vec B$; and the general Lagrangian, Hamiltonian and symplectic formalism, which belongs to another subcategory.

## What the Article Does Not Claim

It does not claim the central-scalar limit is only the non-relativistic limit: the two restrictions are logically independent, and this subcategory takes both. It does not claim spherical symmetry is an extra assumption: a central scalar potential is automatically symmetric because the norm is central. It does not claim the areal law needs an inverse-square force: it holds for every central force. It does not claim the quaternion commutator and the Poisson bracket are one algebra. It does not include internal vectors, noncentral scalars, noncentral vector couplings, or the general Lagrangian and Hamiltonian formalism. It does not claim the linear-force Binet equation is linear: it is nonlinear in $u$, though its orbits are closed ellipses.

## Five-Sentence Summary

1. In the limit, scalars are central multiples of $e_t$ in the Hermitian sector and configuration quantities are real vectors in the material sector, with the kinetic energy the norm of the velocity.
2. The limit combines the non-relativistic kinematic restriction with the central-scalar restriction on occupied directions.
3. A central force is exactly one commuting with the position, angular momentum is half that commutator, and its conservation is the same condition.
4. Planar motion and the constant areal velocity follow, and the radial reduction with effective potential leads to Binet's equation and the conic orbits.
5. Rotations act by unit real rotors and the angular-momentum components obey the Poisson-bracket algebra, while internal vectors and noncentral couplings are excluded.

## One-Sentence Version

The central-scalar limit places all scalars in the centre of the Hermitian sector and all configuration in the real three-space of the material sector, which turns the central force into the commuting force, angular-momentum conservation into that same condition, and the two-body problem into a one-dimensional scalar problem with Binet's equation.

## What This Simplification Omits

- The angular-momentum planar-motion derivation detail; the numerical-checks paragraph; the notation table and further reading; the summary's restatement; the sibling-subcategory discussion.

Kept: the claim; the symbol list; the placement and kinetic sign; the definition and the two limits; the central-force criterion, $\vec L$ as commutator and conservation; the areal law; the effective potential and Binet's equation with both force laws; the rotation and bracket algebra; the exclusions; every non-claim.
