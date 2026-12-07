# __Internal Summary of the Biquaternion Universe Non Relativistic Non Quantum Approximation__

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Non Relativistic Non Quantum Approximation*, twenty-five articles. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It keeps the algebra and drops $\frac{1}{2\pi}$; the non-relativistic side is the slow-motion limit $v\to0$. What remains is classical mechanics, classical rotation, classical electromagnetism and classical thermodynamics, written in $\mathbb{B}$. It is the ground floor of the physics corpus, and every later category returns to it in a limit.

**The two structural gains of the algebra at this level.** The phase space is one quaternion, with the metric as the real part and the symplectic form as the imaginary part. The rotation is one rotor, with the angular velocity as $\tilde u^{\natural}d\tilde u/dr'_t$ and no Euler angles.

**The five menu subsections.**

| Subsection | Settles |
|---|---|
| Generalities | the category's placement as Case $3$ of the lattice, both coordinates cut in an order that is part of the case, the Thomas half, the corner as the section's only terminal one, the three collapses, and $g=2$ derived as a double-cover ratio with its magnitude imported; then Lagrangian and Hamiltonian mechanics, the action principle, the symplectic form, the Poisson bracket, rigid bodies, Hannay, Pancharatnam, Jones matrices |
| Effects without intrinsic magnetism | the free particle, the oscillator, central forces, Kepler, Coulomb and $SO(4)$, the Foucault pendulum |
| Effects with intrinsic magnetism | Larmor precession, Einstein–de Haas and Barnett, the classical origin of $g=2$ |
| Focus on informational aspects | coarse-graining entropy, Fisher information, the Lyapunov exponent, Landauer, Maxwell's demon |

**The one-sentence version.** Classical mechanics is the real and imaginary parts of one quaternionic product, and classical rotation is a congruence by a rotor.

## 1. Generalities

**The phase space is one quaternion.**

$$
\vec Z=\vec q+i\vec p\in\mathbb{B},
$$

$$
\boxed{\;\mathrm{Sc}\bigl(\vec Z^{*}\vec W\bigr)=\bigl(\vec q\!\cdot\!\vec r+\vec p\!\cdot\!\vec s\bigr)+i\bigl(\vec q\!\cdot\!\vec s-\vec p\!\cdot\!\vec r\bigr)\;}
$$

$$
g(\vec Z,\vec W)=\mathrm{Re}\,\mathrm{Sc}\bigl(\vec Z^{*}\vec W\bigr)=\vec q\!\cdot\!\vec r+\vec p\!\cdot\!\vec s,
\qquad
\omega(\vec Z,\vec W)=\mathrm{Im}\,\mathrm{Sc}\bigl(\vec Z^{*}\vec W\bigr)=\vec q\!\cdot\!\vec s-\vec p\!\cdot\!\vec r .
$$

**The non-trivial claim.** The metric and the symplectic form are the real and imaginary parts of one Hermitian product, and the complex structure that relates them is multiplication by $i$:

$$
g(JQ_x,JQ_y)=g(Q_x,Q_y),\qquad \omega(Q_x,Q_y)=g(JQ_x,Q_y),\qquad \omega=\sum_{k\in\{x,y,z\}} dq_k\wedge dp_k .
$$

This is the Kähler triple of the phase space, and it is supplied by the algebra and not added to it.

**The Poisson bracket and the commutator.**

$$
\{f,g\}=\sum_{k\in\{x,y,z\}}\Bigl(\frac{\partial f}{\partial q_k}\frac{\partial g}{\partial p_k}-\frac{\partial f}{\partial p_k}\frac{\partial g}{\partial q_k}\Bigr),
\qquad
\boxed{\;\{f,g\}\ \frac{\longleftrightarrow}{i \frac{1}{2\pi}}\ [f,g]\;}
$$

**The non-trivial claim, and the corpus states it as a warning.** The two sides are objects of different kinds: one is a number and the other an operator, and the correspondence is a *similarity*, not an identity. The three checks

$$
\{q_i,q_j\}=0,\quad \{p_i,p_j\}=0,\quad \{q_i,p_j\}=\delta_{ij}
\longleftrightarrow
\frac{1}{i \frac{1}{2\pi}}[q_i,q_j]=0,\quad \frac{1}{i \frac{1}{2\pi}}[p_i,p_j]=0,\quad \frac{1}{i \frac{1}{2\pi}}[q_i,p_j]=\delta_{ij}
$$

show the parallel, and the higher brackets $\{q,p^{2}\}=2p$, $\{q^{2},p^{2}\}=4qp$, $\{q^{3},p^{3}\}=9q^{2}p^{2}$ show where the parallel stops: the quantum counterparts carry ordering corrections.

**The action principle and its non-quantum content.** The variation of the action gives the Euler–Lagrange equations; the polar form of the field gives the Hamilton–Jacobi equation. The corpus states that the two routes agree and that the classical limit is the statement $\delta S=0$ read as a condition on the phase.

**Rigid bodies, and the angular velocity as a rotor derivative.**

$$
\tilde u=\exp\Bigl(\tfrac{\theta_{\mathrm{axr}}}{2}\vec u\Bigr)
=\cos\tfrac{\theta_{\mathrm{axr}}}{2}e_t+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\vec u,
$$

$$
\boxed{\;\vec\omega_b=+2\,\tilde u^{\natural}\frac{d\tilde u}{dr'_t},\qquad
\vec\omega_s=+2\,\frac{d\tilde u}{dr'_t}\tilde u^{\natural}\;}
$$

$$
I\frac{d\vec\omega}{dr'_t}+\vec\omega\times I\vec\omega=\vec\tau,
\qquad
I_1\dot\omega_1=(I_2-I_3)\omega_2\omega_3+\tau_1\quad\text{and cyclic.}
$$

**The non-trivial claim.** The angular velocity is the logarithmic derivative of the rotor, and the Euler equations are the statement that the derivative of the rotor has a vanishing scalar part. The body frame and the space frame are the two sides of one derivative: $d\tilde u=\tilde u\,\vec\omega_b\,dr'_t/2=\vec\omega_s\,\tilde u\,dr'_t/2$.

**Hannay's angles.**

$$
\boxed{\;\delta\theta_k=-\frac{\partial}{\partial I_k}\oint\sum_{\imath}\mathcal A_{\imath}(R)\,dR_{\imath}\;}
$$

**The non-trivial claim.** The classical geometric phase is the derivative of the adiabatic connection with respect to the action, and the quantum Berry phase is the same connection evaluated on the eigenstate. The two phases are one-form integrals of one object, read at two levels.

**Pancharatnam and Jones.** The polarisation sphere is the Bloch sphere; the Pancharatnam phase is the holonomy of the connection on it. A Jones matrix decomposes into a diattenuator and a retarder:

$$
J=\text{(positive Hermitian)}\cdot\text{(unitary)},
$$

which is the polar decomposition of the matrix, and in the algebra it is the Cartan decomposition of a general element. The corpus states that a polariser is an idempotent and that a retarder is a rotor.

**One member without a block.** `the-non-quantum-limit-of-the-action-principle-and-the-lagrangian` states the action principle that the equations of the section come from; it is named here because its content is the section's premise, not a claim the section adds.

**Source.** `articles_physics/the-symplectic-form-and-the-biquaternion-norm-cone.md`, `articles_physics/similitudes-between-the-poisson-bracket-and-the-quantum-commutator.md`, `articles_internal/archives/Standard Model Approximations/rigid-body-dynamics-and-the-biquaternion-rotor.md`, `articles_physics/hannays-angles-and-the-classical-geometric-phase-in-biquaternionic-form.md`, `articles_physics/pancharatnams-phase-and-the-polarization-sphere-in-biquaternionic-form.md`, `articles_internal/archives/Standard Model Approximations/the-polar-decomposition-of-a-jones-matrix-diattenuation-retardance-and-polarizers.md`, and *The Lagrangian and Hamiltonian Mechanics*, an older article that no live page carries: `articles_maths/lagrangian-and-hamiltonian-systems` is the only page on the subject and its title is not this one's, so it is named as a candidate and not cited as a source.

## 2. Effects Without Intrinsic Magnetism

**The free particle and inertial frames.** A free particle moves on a straight line in $\mathbb{B}_\Phi$, and a change of inertial frame is a boost congruence. The non-trivial statement is that the straightness is preserved by the congruence because the congruence preserves the norm, so "inertial" and "norm-preserving" are one word.

**The oscillator and the two-sector structure.** The harmonic oscillator is

$$
\ddot q=-\omega^{2}q,
$$

and its phase-space orbit is a circle in the plane $(q,p)$. The two-sector structure enters when the complex combination $z=q+ip$ is read: the rotation of $z$ by the phase is the time evolution, and the energy is the modulus squared. The oscillator is the simplest system in which the two sectors exchange roles under a quarter turn.

**The central-scalar limit.** A central potential in the centre gives a radial equation with the centrifugal term; the algebra contributes nothing beyond the centre, and the corpus states this as a *limitation*: the centre is a field, not a module, so a central problem that needs angular structure leaves the centre.

**Kepler and Coulomb.** The Kepler orbit is an ellipse in a plane, and the plane is a two-dimensional subalgebra. The Coulomb problem has the hidden symmetry

$$
\mathfrak{so}(4)\cong\mathfrak{su}(2)\oplus\mathfrak{su}(2),
$$

and the Runge–Lenz vector is the generator of the second $\mathfrak{su}(2)$. The non-trivial claim is that the two $\mathfrak{su}(2)$ factors are the self-dual and anti-self-dual halves of the bivector plane, so the hidden symmetry is the self-dual split of the previous category.

**The Foucault pendulum.** The precession is the holonomy of the parallel transport of the swing plane on the sphere. The rate is $\Omega\sin\theta_{\mathrm{phs}}$, and the algebraic statement is that the transport is a rotor congruence around the vertical, so the holonomy is the solid angle enclosed by the path of the swing direction.

**One member without a block.** `the-classical-coulomb-problem-and-its-hidden-so4-symmetry-in-biquaternionic-form` is the Kepler problem of the section with its hidden symmetry made explicit; the section's claims cover it and its own statement is the worked example rather than a new result.

**Source.** `articles_physics/the-classical-free-particle-and-inertial-frames-in-biquaternionic-form.md`, `articles_physics/the-classical-harmonic-oscillator-and-the-two-sector-structure-in-biquaternionic-form.md`, `articles_physics/the-central-scalar-limit-of-classical-mechanics-in-biquaternionic-form.md`, `articles_physics/central-forces-and-the-classical-kepler-problem-in-biquaternionic-form.md`, `articles_physics/the-classical-coulomb-problem-and-its-hidden-so4-symmetry-in-biquaternionic-form.md`, `articles_physics/the-foucault-pendulum-and-classical-holonomy-in-biquaternionic-form.md`.

## 3. Effects With Intrinsic Magnetism

**Larmor precession.** The magnetic moment is $\vec\mu=\gamma\vec S$, and the torque equation $\dot{\vec S}=\vec\mu\times\vec B$ gives the precession at $\omega_L=\gamma B$. In the algebra the precession is the congruence

$$
\tilde S_\Psi(r'_t)=\tilde u(r'_t)\,\tilde S_\Psi(0)\,\tilde u(r'_t)^{*},\qquad
\tilde u=\exp\Bigl(\tfrac{\omega_L}{2}r'_t\vec u_B\Bigr).
$$

**Einstein–de Haas and Barnett.** A change of the magnetisation rotates the body, and a rotation magnetises it. Both are the same statement: the total angular momentum is conserved when the spin part is converted into the orbital part, and the conversion is a rotation of the rotor.

**The classical origin of $g=2$.**

$$
\vec\mu=\gamma\vec S=g\frac{ϙ}{2m}\vec S,\qquad
\rho_c(\vec r)=\frac{ϙ}{m}\rho_m(\vec r),
$$

$$
\vec\mu=\tfrac12\int\rho_c(\vec r)\,\vec r\times(\vec\omega\times\vec r)\,d^{3}r=\tfrac12\mathcal M\vec\omega,\qquad
\vec L=I\vec\omega,
$$

$$
\boxed{\;\gamma_{\mathrm{conv}}=\frac{ϙ}{2m},\quad g=1\;}
\qquad
\boxed{\;g=\frac{m}{ϙ}\frac{\mathcal M_{zz}}{I_{zz}}=2\quad\Longleftrightarrow\quad \mathcal M_{zz}=2\frac{ϙ}{m}I_{zz}\;}
$$

**The non-trivial claim.** The value $g=1$ follows from a uniform charge-to-mass ratio. The value $g=2$ follows when the charge is concentrated at the rim, $\mathcal M_{zz}=2(\varrho/m)I_{zz}$, as for a thin ring. The corpus therefore states that $g=2$ is classical *geometry* and not a quantum accident, and it warns that the identification of the two densities is an assumption.

**The vector carrier of the menu.** The menu's one article of the vector-carrier subsection, `the-elastic-displacement-field-in-a-classical-solid-three-polarizations-at-two-speeds`, is the spin-one origin without magnetism: the displacement is a material vector, the gradient splits $3\otimes3=1\oplus3\oplus5$ into dilatation, local rotation and shear, and the two elastic branches give three polarisations at two speeds with the local rotation free. It is listed rather than blocked because it demonstrates the section's carrier on a classical solid and adds no claim the section does not already carry.

**Source.** `articles_physics/larmor-precession-and-the-classical-magnetic-moment-in-biquaternionic-form.md`, `articles_physics/the-einstein-de-haas-and-barnett-effects-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-classical-origin-of-g-2-in-biquaternionic-form.md`.

## 4. The Ceiling: Multipoles Above the Dipole, Recorded

**The multipole expansion.** The potential of a charge distribution is

$$
\Xi=\frac{1}{4\pi\epsilon_0}\Bigl[\frac{ϙ}{r}+\frac{\vec p\!\cdot\!\vec u}{r^{2}}+\frac{1}{2r^{3}}\mathcal Q_{ij}\vec u_i\vec u_j+\cdots\Bigr],
$$

and the terms are the symmetric traceless tensors of rank $0,1,2,\dots$.

**The vibrating ellipsoid.** A vibrating drop has quadrupole and higher oscillations; the frequencies are the eigenvalues of the elastic operator on the symmetric traceless tensors. The corpus writes the mode expansion in the algebra and finds that only the $l=0$ and $l=1$ modes are indexed by subspaces of $\mathbb{B}$.

**The tower the algebra cannot index.**

**The non-trivial claim.** $\mathbb{B}=\mathbb{B}_C\oplus\mathbb{B}_V$ has a part of dimension $2$ and a part of dimension $6$; the irreducible tensors of rank $l$ have dimension $2l+1$, and those are $1,3,5,7,\dots$. Only $l=0$ and $l=1$ match. Every higher multipole is a *derived* object (a symmetric traceless product), not a subspace. An agent that assumes otherwise will look for a rank-2 subspace and not find one.

**Demoted.** The three articles that state this, `the-multipole-expansion-and-the-quadrupole-interaction-in-biquaternionic-form`, `the-vibrating-ellipsoid-and-higher-multipole-oscillations-in-biquaternionic-form` and `multipole-moments-at-every-order-the-biquaternion-algebra-cannot-index-the-tower`, are moved to `articles_internal/archives/` and are no longer in the menu.

## 5. Informational Aspects

**The entropy functional.**

$$
\boxed{\;\mathcal S(\tilde{Ϛ}_\Psi)=-2\,\mathrm{Sc}\bigl(\tilde{Ϛ}_\Psi\log\tilde{Ϛ}_\Psi\bigr)
=h\Bigl(\sqrt{1-4\,\mathrm{Sc}\langle\tilde{Ϛ}_\Psi\rangle_{\natural}}\Bigr)=h(|\vec s_\Psi|)\;}
$$

**The non-trivial claim.** The entropy is a function of the norm, and the entropy is maximal where the norm is *not* zero — the same inversion as in the quantum category. Coarse-graining is the replacement of a state by its average over a cell of the ball; the entropy increases because the radius shrinks.

**Fisher information.**

$$
g_{rr}=\frac{1}{1-|\vec s_\Psi|^{2}}=\frac{1}{4\,\mathrm{Sc}\langle\tilde{Ϛ}_\Psi\rangle_{\natural}},
$$

and the Cramér–Rao bound is $\mathrm{Var}(\vartheta_{\mathrm{est}})\ge1/(mF(\vartheta))$.

**The non-trivial claim.** The Fisher metric on the radial coordinate is the inverse of the norm. The norm therefore plays three roles at once: it is the mixedness, the inverse of the Fisher length, and the squared chord in the ball. The three readings agree because all three are the same quadratic form.

**The Lyapunov exponent.** A nearby trajectory separates as $e^{\lambda r'_t}$; in the algebra the separation is a difference of two elements and the exponent is read from the growth of its norm. The corpus states that a positive exponent is a flow of information from the system to the unresolved degrees of freedom, so it is the classical counterpart of decoherence.

**Landauer's principle.**

$$
\boxed{\;Q_{\min}=k_BT\log2\;}
$$

$$
\delta S_{\mathrm{info}}=-\log2,\qquad \delta S_{\mathrm{info}}+\delta S_{\mathrm{env}}\ge0\ \Longrightarrow\ \delta S_{\mathrm{env}}\ge\log2 .
$$

**The non-trivial claim.** The erasure of one bit is the collapse of two idempotents into one, and the entropy drop is $\log2$ *because* the two idempotents are equiprobable in the erased state. The heat is the price of the sector exchange: the informational entropy is paid into the material sector as energy.

**Maxwell's demon.** The demon measures and then acts; the measurement costs at least $k_BT\log2$ per bit when the record is erased, and the books balance. The algebra contributes the accounting: the record is an element of $\mathbb{B}_\Psi$, the erasure is a projection, and the energy is the scalar part of a material element.

**Source.** `articles_physics/coarse-graining-and-the-biquaternion-entropy-functional.md`, `articles_internal/archives/Standard Model Approximations/fisher-information-and-the-biquaternion-norm.md`, `articles_internal/archives/Standard Model Approximations/the-lyapunov-exponent-and-information-loss-in-the-biquaternion-framework.md`, `articles_physics/landauers-principle-and-the-material-informational-exchange-in-biquaternionic-form.md`, `articles_physics/maxwells-demon-and-the-informational-sector-in-biquaternionic-form.md`.

## Summary

**The category in six formulas.**

$$
\vec Z=\vec q+i\vec p,\qquad \omega=\mathrm{Im}\,\mathrm{Sc}(\vec Z^{*}\vec W),\qquad g=\mathrm{Re}\,\mathrm{Sc}(\vec Z^{*}\vec W),
$$

$$
\{f,g\}\leftrightarrow\frac{1}{i \frac{1}{2\pi}}[f,g],\qquad
\vec\omega_b=2\,\tilde u^{\natural}\dot{\tilde u},\qquad
\mathcal S=h\bigl(\sqrt{1-4\,\mathrm{Sc}\langle\tilde{Ϛ}_\Psi\rangle_{\natural}}\bigr).
$$

**Three results to keep.** Phase space is one quaternion and the symplectic form is its imaginary part. The angular velocity is the logarithmic derivative of the rotor. $g=2$ is classical geometry, not a quantum accident.

**Two refusals.** The category does not claim that the Poisson bracket *is* the commutator; it states a similarity and its limits. It does not claim that the algebra indexes every multipole; it states exactly where the indexing stops.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec Z=\vec q+i\vec p$ | phase-space element |
| $g$, $\omega$, $J$ | metric, symplectic form, complex structure |
| $\tilde u$ | rotation rotor |
| $\vec\omega_b$, $\vec\omega_s$ | body-frame, space-frame angular velocity |
| $\mathcal A_{\imath}$ | adiabatic connection |
| $\mathcal S$ | entropy functional |
| $g_{rr}$ | Fisher metric in the radius |
| $Q_{\min}$ | Landauer heat |

## Further Reading

Core: `the-lagrangian-and-hamiltonian-mechanics`, `the-symplectic-form-and-the-biquaternion-norm-cone`, `rigid-body-dynamics-and-the-biquaternion-rotor`, `coarse-graining-and-the-biquaternion-entropy-functional`. Traps: `similitudes-between-the-poisson-bracket-and-the-quantum-commutator`, `multipole-moments-at-every-order-the-biquaternion-algebra-cannot-index-the-tower`, `the-classical-origin-of-g-2-in-biquaternionic-form`.
