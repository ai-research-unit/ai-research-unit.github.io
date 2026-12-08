**RETIRED, 2026-11-27.** The category is dissolved. Its twenty-nine carrier-independent articles are the section `### From the Field Equation to the Quantum Field` in *Biquaternion Universe Action* — the postulate and its ledger, the ladder and the state space, the objects built on the ladder, the three results read off the measure and the gauge promotion — together with the spectral triple, which sits in `### From the Action to the Field Equation`; the four horizon and modular articles are in *Biquaternion Universe Relativistic Quantum Thermodynamics*; and the forty carrier-bound articles are in the `#### The quantum apparatus` slot of the band of the field each one quantises, in *Biquaternion Universe Relativistic Quantum Theory*, *Biquaternion Universe Electromagnetism*, *Biquaternion Universe Strong Force* and *Biquaternion Universe Gravity and Cosmology*, with the four condensed-matter results in *Biquaternion Universe Non Relativistic Approximation of Quantum Theory* and Goldstone's theorem in *Biquaternion Universe Vacuum Restructuring*. The four spin bands of the dissolved category were copies of the bands the relativistic quantum category already carries, and its generalities comment is the one statement that no longer has a heading. The body below is kept as the record of what the sixty-nine articles said, not as a map of a category; the counts and the phrase "the category" in it refer to the state before the dissolution.

# __Internal Summary of the Biquaternion Universe Quantum Fields__

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Quantum Fields*, sixty-nine articles. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It quantises the fields of the two previous categories: the scalar, the Dirac, the Maxwell, the Proca, the Rarita–Schwinger and the graviton field. The algebra supplies the Fock space, the vacuum and the grading; the corpus supplies the standard machinery (Wick, Bogoliubov, path integrals, LSZ, BRST) rewritten in it.

**The structural fact that organises the category.** The vacuum is a **minimal idempotent**:

$$
\tilde\Pi_{\mathrm{id},+}=\tfrac12\bigl(e_t+i\vec e_z\bigr)=|0\rangle\langle 0|,\qquad \tilde\Pi_{\mathrm{id}}^2=\tilde\Pi_{\mathrm{id}},\qquad \mathrm{rank}\,\mathsf M_2(\tilde\Pi_{\mathrm{id}})\in\{0,1,2\}.
$$

So "no particles" is not a vector added to the theory: it is a rank-one projection inside the algebra, and the Fock space is built on it:

$$
\mathcal F=\bigoplus_{n\ge0}\bigl(\mathcal H_1^{\otimes n}\bigr)_{\pm},\qquad
|0\rangle\in\bigl(\mathcal H_1^{\otimes 0}\bigr)_{\pm}\cong\mathbb{C}.
$$

**The price, stated at once.** An idempotent is a zero divisor. The vacuum state is therefore on the boundary of the cone, and every statement of the category that uses a polar decomposition, a logarithm or an inverse must say how it avoids the boundary. The corpus does this case by case, and the failures are collected in the last subsection.

**The five menu subsections.**

| Subsection | Settles |
|---|---|
| Generalities | vacuum, Fock space, grading, GNS, Wick, Bogoliubov, path integrals, generating functional, Schwinger–Dyson, determinant, S-matrix, LSZ, scattering, spin–statistics, CPT, charge conjugation, thermal circle, Unruh, Hawking, RG, conformal anomaly, theta vacuum, bosonization, spectral triple |
| Spin 0 | Klein–Gordon quantisation, scalar Fock space, pair creation, path integral, Goldstone |
| Spin 1/2 | Dirac quantisation, the sea, fermionic Fock space, Grassmann states, propagator, path integral, doubling, matter, Jordan–Wigner, Kramers, anomalous moment |
| Spin 1 and above | Maxwell, photon, Casimir, Proca, integer spin, BRST, representative path integral, Wilson loops, Rarita–Schwinger, graviton, anyons |
| Focus on informational aspects | relative entropy, strong subadditivity, Reeh–Schlieder, Bisognano–Wichmann, modular Hamiltonian, replica, area law |

**The one-sentence version.** Quantisation in this algebra is the choice of a rank-one idempotent, and everything else — statistics, vacuum energy, modular flow — is read from its two-sector structure.

## 1. Generalities

**The state and the GNS form.**

$$
\omega_{\tilde\Pi_{\mathrm{id}}}(\tilde Q_3)=2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id}}\tilde Q_3\bigr),\qquad
\mathcal H_{\tilde\Pi_{\mathrm{id},+}}\cong\mathbb{B}\,\tilde\Pi_{\mathrm{id},+}\cong\mathbb{C}^2 .
$$

**The grading, and the odd generators.**

$$
\vec\Pi_{\mathrm{nil},x}=\tfrac12\bigl(i\vec e_x-\vec e_y\bigr),\qquad \vec\Pi_{\mathrm{nil},y}=\tfrac12\bigl(i\vec e_x+\vec e_y\bigr),
$$

$$
\boxed{\;\vec\Pi_{\mathrm{nil},x}^{2}=0,\qquad \vec\Pi_{\mathrm{nil},y}^{2}=0,\qquad \{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t,\qquad [\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}]=i\vec e_z\neq e_t\;}
$$

$$
\tilde\Pi_{\mathrm{id},-}=\vec\Pi_{\mathrm{nil},y}\vec\Pi_{\mathrm{nil},x}=\tfrac12(e_t-i\vec e_z),\qquad (-1)^F=e_t-2\tilde\Pi_{\mathrm{id},-}=i\vec e_z .
$$

**The non-trivial claim of spin–statistics.** The two odd generators are nilpotent and their *anticommutator* is the identity while their *commutator* is $i\vec e_z$, whose scalar part is zero. A canonical commutator must equal a $c$-number times the identity; here only the anticommutator does. The bosonic option is therefore algebraically excluded, and the fermionic one is forced. Add to this the rotor's double cover,

$$
\boxed{\;\tilde u(2\pi,\vec u)=-e_t,\qquad \tilde u(4\pi,\vec u)=+e_t\;}
$$

and the theorem is complete in the algebra: half-integer spin means a sign under $2\pi$, and a sign under $2\pi$ means anticommutation.

**Field operators and the mode expansion.**

$$
\tilde\Xi_{\mathrm{fop}}(X,r'_t)=\int d^{3}p\sqrt{\frac{1}{4\pi E_{\vec p}}}\sum_{r=1}^{2}\Bigl[a_{\mathrm{fop},r}(\vec p)\tilde\Xi_+^{(r)}(\vec p)e^{-i\cdots}+b^{\dagger}\cdots\Bigr].
$$

**Wick, Bogoliubov, path integrals.** The corpus restates Wick's theorem as the statement that the contraction is the two-point function of the GNS form; Bogoliubov transformations are the congruences that preserve the form; the functional integral is over the algebra-valued field with the action of the previous category; the generating functional and the effective action are the Legendre pair; the functional determinant is the Fredholm determinant of the operator, and it is where the conformal anomaly enters.

**S-matrix and LSZ.** The S-matrix is the congruence sandwiched between asymptotic Fock vacua; LSZ is the statement that the pole of the correlator at the mass shell is the residue of the one-particle state. The Lippmann–Schwinger equation for the quaternionic Dirac operator and the Faddeev Green's function are recorded with the radiation condition.

**CPT.** The discrete operations are elements of the algebra:

$$
\omega=-\vec e_z,\quad \omega^{2}=-e_t,\qquad \Gamma=i\omega=-i\vec e_z,\quad \Gamma^{2}=e_t,\qquad
C[\tilde\Xi]=\bigl(-\tilde\Xi_R^{J},\ \tilde\Xi_L^{J}\bigr).
$$

**The non-trivial claim.** CPT is a theorem about the reality structure of the algebra, not about the Lagrangian: the product $CPT$ is the anti-linear involution that fixes the field equation, and the three factors are its three ways of being written. Charge conjugation is the place where the division-ring structure matters: a charged particle needs the ring, a neutral particle is a fixed point, and a *truly* neutral particle is a fixed point of the full anti-linear map.

**Unruh and Hawking.**

$$
T=\frac{a}{4\pi^{2}},\qquad T=\frac{\kappa}{4\pi^{2}},\qquad T_{\mathrm H}=\frac{1}{16\pi^{2} M}.
$$

The derivation in the algebra uses the Rindler wedge $R=\{(r'_t,r_x):r_x>|r'_t|\}$, the hyperbolic coordinates

$$
x=\rho\cosh\eta,\qquad r'_t=\rho\sinh\eta,\qquad d\tau=\rho\,d\eta,\qquad a=\frac{1}{\rho},
$$

and the boost rotor $\tilde U_{\Psi,\mathrm b}(\theta_{\mathrm{rpd}})=\exp(\frac{\theta_{\mathrm{rpd}}}{2}G_1)$ with $G_1=i\vec e_x\in\mathbb{B}_\Psi$. For the black hole the surface gravity is

$$
\kappa^{2}=-\tfrac12\Bigl[\varepsilon_{r'_t}\varepsilon_r\Bigl(\frac{1}{2}\frac{df}{dr}\Bigr)^{2}+\varepsilon_r\varepsilon_{r'_t}\Bigl(\frac{1}{2}\frac{df}{dr}\Bigr)^{2}\Bigr]
$$

evaluated at the horizon, and the temperature follows. **The non-trivial claim.** The temperature is the period of the imaginary time circle, and the period is fixed by the algebra's boost parameter: the horizon is the place where the temporal unit degenerates, so the thermal circle is the *only* consistent continuation.

**The renormalisation group.**

$$
\boxed{\;\partial_{r'_t}\Gamma_k[\xi]=\mathrm{Sc}\Bigl[\bigl(\Gamma_k^{(2)}[\xi]+R_k\bigr)^{-1}\partial_{r'_t}R_k\Bigr],\qquad r'_t=\log\frac{k}{\Lambda}\;}
$$

**The non-trivial claim.** The flow is a one-loop exact statement about the second functional derivative, and it requires a *Euclidean* norm to regulate:

$$
\langle\tilde P_{\Phi}\rangle_{\natural}\le\Lambda^{2}\ \text{(indefinite)},\qquad
\langle\tilde P_{\Phi,E},\tilde P_{\Phi,E}\rangle_{*}=k_{\mathrm{eu}}^{2}\ge0 .
$$

The two-star pairing is positive on the Euclidean sector, so the shell $\Lambda/b<\sqrt{\cdot}<\Lambda$ is well defined there and only there. This is the algebraic reason why the Wilsonian regulator needs a rotation of the temporal unit.

**The conformal anomaly.**

$$
\boxed{\;T_{\imath}{}^{\imath}=\frac{c}{24\pi}R\;}\qquad(d=2),\qquad
\boxed{\;T_{\imath}{}^{\imath}=\frac{1}{(4\pi)^{2}}\bigl(c\,W^{2}-a\,E_4+b\,\Box_\Phi R\bigr)\;}\qquad(d=4).
$$

**The theta vacuum and bosonization.**

$$
|\theta_{\mathrm{vac}}\rangle=\sum_{Ϙ\in\mathbb{Z}}e^{i\theta_{\mathrm{vac}}Ϙ}|Ϙ\rangle,\qquad
S_{\mathrm{vac}}=\frac{\theta_{\mathrm{vac}}}{16\pi^{2}}\int d^{4}r\,\mathrm{tr}\Bigl(\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}\tilde F_{{\imath}{\jmath}}\Bigr)=\theta_{\mathrm{vac}}\,Ϙ,
$$

$$
\boxed{\;j_{\imath}\longleftrightarrow-\frac{1}{\sqrt{\pi}}\sum_{\jmath}\epsilon_{{\imath}{\jmath}}\varepsilon_{\jmath}\frac{\partial\xi_{\mathrm{scl}}}{\partial R_{\jmath}}\;}
$$

**The non-trivial claim about the theta angle.** $\exp(i\theta_{\mathrm{vac}}Ϙ)e_t$ lies in the centre $\mathbb{B}_C$ and commutes with every element. The theta angle is therefore a *central* phase, not a field-dependent one, and the vacuum angle cannot be removed by a field redefinition inside the algebra.

**The members without a block.** The machinery of the second quantisation, article by article: the Fock space, the grading and fermion parity, the superalgebra reading, the GNS construction, Wick, Bogoliubov, the Wick rotation, the functional integral and its determinant, the index theorem, the generating functional, Schwinger–Dyson, the $S$-matrix, LSZ, the Lippmann–Schwinger scattering, charge conjugation, the lattice and thermal circle, the spectral triple, the excitation mode function, and the two hub articles that count what imports the promotion: `fock-space-and-creation-annihilation-operators-in-biquaternionic-form`, `the-grading-fermion-parity-and-the-two-sectors-in-biquaternionic-form`, `the-superalgebra-reading-and-the-odd-extension-in-biquaternionic-form`, `the-hermitian-gns-construction-in-the-biquaternion-framework`, `the-wick-theorem-in-biquaternionic-form`, `bogoliubov-transformations-in-biquaternionic-form`, `interpretation-of-the-wick-rotation-in-the-biquaternion-universe`, `the-functional-integral-in-biquaternionic-form`, `the-functional-determinant-in-biquaternionic-form`, `the-index-theorem-and-the-zero-mode-count-in-biquaternionic-form`, `the-effective-action-the-legendre-transform-the-1pi-correlators-and-the-quantum-equation-of-motion`, `the-schwinger-dyson-equations-and-the-ward-takahashi-identities-in-biquaternionic-form`, `the-s-matrix-in-biquaternionic-form`, `the-lsz-reduction-formula-in-biquaternionic-form`, `scattering-for-the-quaternionic-dirac-operator-the-lippmann-schwinger-equation-the-radiation-condition-and-faddeevs-greens-function`, `charge-conjugation-and-the-division-ring-charged-neutral-and-truly-neutral-particles-in-biquaternionic-form`, `the-discrete-lattice-and-the-thermal-circle`, `the-biquaternion-algebra-does-not-support-a-spectral-triple-candidate-data-and-axiom-failures`, `excitation-mode-function-and-the-informational-sector`, `the-lagrangian-and-the-second-quantisation`, `the-quantisation-hub-the-sixteen-articles-that-import-the-promotion`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-biquaternion-vacuum-as-a-minimal-idempotent.md`, `articles_physics/the-spin-statistics-theorem-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-cpt-theorem-in-biquaternionic-form.md`, `articles_physics/the-unruh-effect-in-biquaternionic-form.md`, `articles_physics/hawking-radiation-in-biquaternionic-form.md`, `articles_physics/the-renormalization-group-in-biquaternionic-form.md`, `articles_physics/the-conformal-anomaly-in-biquaternionic-form.md`, `articles_physics/the-theta-vacuum-in-biquaternionic-form.md`, `articles_physics/bosonization-in-two-dimensions-in-biquaternionic-form.md`.

## 2. Spin Zero

**Quantisation.** The scalar field is expanded in modes with $[a(\vec p),a^{\dagger}(\vec p')]\propto\delta$, and the Fock space is the symmetric algebra on the one-particle space. The canonical momentum is the time derivative; the equal-time commutator is the canonical pair; the Hamiltonian is normal-ordered.

**Pair creation.** A background that depends on time mixes positive and negative frequencies; the Bogoliubov coefficients give the pair-production probability $|v/u|^{2}$. **The non-trivial claim.** In the algebra the mixing is a boost congruence, so the pair creation rate is the modulus of the boost parameter — the same quantity that gives the Unruh temperature.

**Goldstone's theorem.**

$$
V=\frac{\lambda}{4}\Bigl(\mathrm{Sc}(\tilde\Xi^{*}\tilde\Xi)-v^{2}\Bigr)^{2},\qquad
\boxed{\;m_h^{2}=\lambda v^{2},\qquad m_G^{2}=0\;}
$$

**The non-trivial claim.** The broken symmetry is a rotation of the phase $\theta_{\mathrm{cen}}$, so the Goldstone mode is the phase and its masslessness is the statement that a phase has no potential. The radial mode is the modulus. The split is the polar decomposition, one level down.

**The members without a block.** The quantised scalar field, and the Goldstone effective action: `the-quantized-scalar-field-in-biquaternionic-form`, `the-lagrangian-and-the-goldstone-effective-action`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/canonical-quantization-of-the-biquaternion-klein-gordon-field.md`, `articles_internal/archives/Relativistic Quantum Theory/the-scalar-fock-space-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/scalar-pair-creation-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-scalar-field-path-integral-in-biquaternionic-form.md`, `articles_physics/goldstones-theorem-in-biquaternionic-form.md`.

## 3. Spin One Half

**Quantisation, and the sea.** The Dirac field is expanded in the two spinor solutions and their conjugates; the anticommutator is forced (section 1). The Dirac sea is the filled negative-energy branch, and a hole in it is an antiparticle.

**Two interpretations, distinguished.** The corpus keeps the historical hole theory (a filled sea, holes as antiparticles) apart from the modern resolution, which is in *Canonical Quantization of the Biquaternion Dirac Field*: the field is expanded in positive and negative frequencies, and **if the modes commuted the energy would be unbounded below**, so the anticommutator is what makes the ground state stable. The hole theory is then a picture, not a mechanism. An agent must not present the sea as the corpus's explanation.

**Fermionic calculus.** Grassmann coherent states, the fermionic path integral and the Feynman propagator are written in the algebra. **The non-trivial claim** is that the Grassmann variables are *not* elements of $\mathbb{B}$: the algebra is not graded-commutative, and the anticommuting parameters must be adjoined. The corpus is explicit about this boundary.

**Fermion doubling.** The Nielsen–Ninomiya theorem is recorded: a local, Hermitian, chirally invariant lattice Dirac operator has doubled species. In the algebra the doubling is the statement that the two sectors give two branches and the lattice cannot separate them.

**Dirac matter.** Graphene, the Dirac cones and the topological insulators are recorded as the physical systems whose low-energy description is the Dirac operator; the corpus states which of their features are algebra and which are lattice.

**Jordan–Wigner and Kramers.** The Jordan–Wigner transformation maps a chain of qubits to fermions; in the algebra it is the map from the tensor algebra to the exterior algebra. Kramers degeneracy is the statement that an anti-unitary involution squaring to $-1$ forces a double degeneracy — in the algebra, the involution is conjugation composed with $i$.

**The anomalous moment.**

$$
a=\frac{g-2}{2},
$$

computed from the vertex correction. The corpus records the one-loop value and states the status: the number is standard, and the algebra reproduces it.

**The members without a block.** The Dirac field: its quantisation, its Fock space, its propagator, its path integral, the graphene cones, and Jordan–Wigner: `the-quantized-dirac-field-in-biquaternionic-form`, `the-fermionic-fock-space-in-biquaternionic-form`, `the-feynman-propagator-in-biquaternionic-form`, `the-fermionic-path-integral-in-biquaternionic-form`, `dirac-matter-graphene-dirac-cones-and-topological-insulators-in-biquaternionic-form`, `the-jordan-wigner-transformation-in-biquaternionic-form`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/canonical-quantization-of-the-biquaternion-dirac-field.md`, `articles_internal/archives/Relativistic Quantum Theory/the-dirac-sea-hole-theory-and-antimatter-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/grassmann-coherent-states-in-biquaternionic-form.md`, `articles_physics/fermion-doubling-and-the-nielsen-ninomiya-theorem-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/kramers-degeneracy-and-antiunitary-symmetry-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-anomalous-magnetic-moment-in-biquaternionic-form.md`.

## 4. Spin One and Above

**The photon and the Casimir effect.**

$$
\boxed{\;E_0=\sum_{r=0}^{3}\sigma_{\mathrm{met},r}\sum_{\text{modes}}\tfrac12\nu_k,\qquad \sum_{r=0}^{3}\sigma_{\mathrm{met},r}=-1+1+1+1=2\;}
$$

$$
\boxed{\;\frac{E_{\mathrm{EM}}}{A}=-\frac{\pi^{2}}{1440\pi a^{3}},\qquad \frac{F_{\mathrm{EM}}}{A}=-\frac{\pi^{2}}{480\pi a^{4}}\;}
$$

**The non-trivial claim.** The vacuum energy is the metric signature traced over the four polarisations: $-1$ for the scalar and $+1$ for each of the three vectors, so the sum is $2=\mathrm{tr}\,\eta$. The count is therefore not a convention but a signature count read in the algebra, and it is the reason the photon contributes two net degrees of freedom after the two unphysical ones cancel.

**Proca, Rarita–Schwinger, graviton.** Each is quantised by the same pattern: a constraint removes the unphysical branch, and the count of physical polarisations is the rank of the projector on the constraint surface. Integer-spin quantisation on the material sector uses the adjoint action, and the corpus proves that the adjoint representation carries integer spin only.

**BRST and the representative path integral.** The representative freedom is an odd symmetry of the extended action; the BRST operator is nilpotent, and the physical states are its cohomology. **The non-trivial claim.** In the algebra the BRST operator is the odd part of the derivation generated by the constraint, so its nilpotency is the statement that the constraint squares to zero.

**Wilson loops.**

$$
\Bigl\langle W_{ϙ_1}(C_1)W_{ϙ_2}(C_2)\Bigr\rangle=\exp\Bigl(2\pi i\frac{ϙ_1ϙ_2}{k}\mathrm{Lk}(C_1,C_2)\Bigr).
$$

**Anyons, and the fractional phase.**

$$
\boxed{\;\theta_{\mathrm{any}}=\pi e\,\Xi\pmod{2\pi},\qquad \theta_{\mathrm{any}}=2\pi s\pmod{2\pi}\;}
$$

**The non-trivial claim.** The exchange phase is *half* the Aharonov–Bohm phase of a full loop, because an exchange is a half-link. Anyonic statistics are therefore the statement that the braid group, and not the symmetric group, is the group of the configuration space.

**The members without a block.** None: the canonical quantisation of the graviton, `canonical-quantization-of-the-biquaternion-graviton-field`, is demoted to `articles_internal/archives/` and is no longer in the menu.

**The members without a block.** The Proca field and the connection: the canonical quantisation of the Proca field, integer-spin quantisation, the connection path integral, the information in the orbit, Yang–Mills with Faddeev–Popov, and the lattice connection: `canonical-quantization-of-the-biquaternion-proca-field`, `integer-spin-quantization-and-the-adjoint-action-on-the-material-sector-in-biquaternionic-form`, `the-connection-path-integral-in-biquaternionic-form`, `redundancy-and-the-information-in-the-orbit-in-biquaternionic-form`, `the-yang-mills-path-integral-and-the-faddeev-popov-procedure-in-biquaternionic-form`, `lattice-connection-theory-and-the-biquaternion-path-integral`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/canonical-quantization-of-the-biquaternion-maxwell-field.md`, `articles_physics/the-photon-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-vacuum-state-and-the-casimir-effect-in-biquaternionic-form.md`, `articles_physics/brst-symmetry-in-biquaternionic-form.md`, `articles_physics/wilson-loops-in-biquaternionic-form.md`, `articles_physics/anyons-and-braid-statistics-in-biquaternionic-form.md`.

## 5. Informational Aspects

**Modular structure.**

$$
\mathcal M_{\mathrm{mod}}(\tilde Q_3)=e^{-\tilde H_{\Psi,\mathrm{modular}}}\tilde Q_3\,e^{\tilde H_{\Psi,\mathrm{modular}}},\qquad
\tilde H_{\Psi,\mathrm{modular}}=-\log\tilde\varrho_\Psi,
$$

$$
\tilde H_{\Psi,\mathrm{modular}}=-\tfrac12\log\frac{1-|\vec s_\Psi|^{2}}{4}\,e_t-i\,\mathrm{artanh}(|\vec s_\Psi|)\,\vec u_s .
$$

**The non-trivial claim.** The modular Hamiltonian is $-\log$ of the state, and for the two-level state it has a closed form: a *real* scalar part and an *imaginary* vector part. The imaginary unit sits on the boost generator, so the modular flow is a boost. This is the algebraic content of Bisognano–Wichmann: the modular flow of a wedge is the boost that preserves it.

**The null space and Reeh–Schlieder.**

$$
\boxed{\;\mathcal N_{\tilde\varrho_\Psi}=\bigl\{\tilde Q_3:\tilde Q_3\tilde\varrho_\Psi=0\bigr\}=\bigl\{\tilde Q_3:\tilde Q_3\,\mathrm{range}(\tilde\varrho_\Psi)=0\bigr\}\;}
$$

**The non-trivial claim.** The GNS null space is the right annihilator of the state. So the representation is the left regular one, and its faithfulness is the statement $\tilde Q_3\tilde\varrho_\Psi=0\Rightarrow\tilde Q_3=0$ — which fails exactly when the state is a zero divisor. Reeh–Schlieder is therefore conditional in this algebra: it holds for a faithful (non-boundary) state and fails for a minimal idempotent. The corpus states both cases.

**Relative entropy, strong subadditivity, replica.** These are recorded with their algebraic statements: relative entropy is the difference of two modular Hamiltonians; strong subadditivity is the monotonicity of the relative entropy under restriction; the replica trick turns the entropy into a partition function on a branched cover, and the area law follows.

**The area law.**

$$
\boxed{\;S_A=\kappa\frac{|\partial A|}{\epsilon^{d-1}}+c_{d-1}\frac{|\partial A|}{\epsilon^{d-2}}+\cdots+\text{(universal terms)}\;}
$$

and, as a bound:

$$
\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C}),\qquad
\mathrm{rank}\,\rho_A\le2^{|\partial A|},\qquad
S_A\le\log\mathrm{rank}\,\rho_A\le|\partial A|\log2 .
$$

**The non-trivial claim.** The area law's *coefficient* is a counting statement: the rank of a reduced state is bounded by the number of boundary legs, because a cut through a tensor network cuts only the bonds that cross it. The algebra supplies the tensor structure $\mathbb{B}^{\otimes N}\cong M_{2^{N}}(\mathbb{C})$ and therefore the $\log2$ per bond.

**The members without a block.** The three information-theoretic articles the section stands on: relative entropy, strong subadditivity, and the modular Hamiltonian with the first law of entanglement: `relative-entropy-and-the-biquaternion-framework`, `strong-subadditivity-in-the-biquaternion-framework`, `the-modular-hamiltonian-and-the-first-law-of-entanglement-in-biquaternionic-form`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-modular-hamiltonian-in-biquaternionic-form.md`, `articles_physics/the-bisognano-wichmann-theorem-under-the-biquaternion-framework.md`, `articles_physics/the-reeh-schlieder-theorem-under-the-biquaternion-framework.md`, `articles_internal/archives/Relativistic Quantum Theory/entanglement-entropy-and-the-replica-trick-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-area-law-of-entanglement-entropy-in-biquaternionic-form.md`.

## Summary

**The category in six formulas.**

$$
|0\rangle\langle 0|=\tilde\Pi_{\mathrm{id},+}=\tfrac12(e_t+i\vec e_z),\qquad
\{\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}\}=e_t,\qquad \mathrm{Sc}[\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}]=0,
$$

$$
T=\frac{\kappa}{4\pi^{2}},\qquad T_{\imath}{}^{\imath}=\frac{1}{24\pi}R,\qquad
S_A\le|\partial A|\log2 .
$$

**Five results to keep.** The vacuum is a rank-one idempotent, hence a zero divisor, and that is why the boundary cases matter. Spin–statistics is forced by the vanishing scalar part of the odd commutator. The Casimir vacuum energy is the metric trace over four polarisations. The RG regulator needs the Euclidean pairing, which is the only positive one. The modular Hamiltonian is $-\log\varrho$ and its flow is the boost.

**Three refusals.** The category does not grade the algebra: Grassmann parameters are adjoined, not found. It does not claim Reeh–Schlieder unconditionally: it holds for faithful states only. It does not produce new numbers: it reproduces the standard ones.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Pi_{\mathrm{id},\pm}$ | minimal idempotents, vacuum and its complement |
| $\vec\Pi_{\mathrm{nil},x},\vec\Pi_{\mathrm{nil},y}$ | odd (fermionic) generators |
| $(-1)^F=i\vec e_z$ | fermion parity |
| $\mathcal F$ | Fock space |
| $\tilde H_{\Psi,\mathrm{modular}}$ | modular Hamiltonian |
| $\mathcal N_{\tilde\varrho}$ | GNS null space |
| $\sigma_{\mathrm{met},r}$ | metric sign of the polarisation |

## Further Reading

Core: `the-biquaternion-vacuum-as-a-minimal-idempotent`, `the-spin-statistics-theorem-in-biquaternionic-form`, `canonical-quantization-of-the-biquaternion-dirac-field`, `the-vacuum-state-and-the-casimir-effect-in-biquaternionic-form`. Traps: `the-reeh-schlieder-theorem-under-the-biquaternion-framework`, `grassmann-coherent-states-in-biquaternionic-form`, `the-renormalization-group-in-biquaternionic-form`.
