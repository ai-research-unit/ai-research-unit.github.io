# __Internal Summary of the Biquaternion Universe Relativistic Quantum Theory__

**The category this summary maps no longer exists.** *Biquaternion Universe Relativistic Quantum Theory* was dissolved on 2026-12-03 and its articles were archived, with their `_simplified` twins, in `articles_internal/archives/Relativistic Quantum Theory/`. It was not deleted: the source files stand as they were, and the ideas they held alone were written into listed articles first, each recorded in `articles_internal/migration-relativistic-quantum.md`. Read the summary below as a record of what the category said, not as a map of where anything is now.

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Relativistic Quantum Theory*, one hundred and ninety-one articles. It gives the objects, the boxed equations, and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It writes the relativistic one-particle theory of spin $0$, $\tfrac12$ and $1$ in the algebra, then the informational reading of the same objects. The pattern is constant: one element of $\mathbb{B}$, one gradient, one product. The Klein–Gordon equation is the product of the gradient with its conjugate. The Dirac equation is a pair of first-order equations whose two members are the two chiral halves. The Proca equation is the same pair read on a bivector-valued field.

**The five menu subsections.**

| Subsection | Settles |
|---|---|
| Generalities | the category as a particular case of the SMEFT Lagrangian selected by content and not by truncation, the four quadrants of $(\frac{1}{2\pi},v)$, and the content drawn from the projection and the free layer; then states, observables, spin, the three wavenumbers, the d'Alembertian, the action, the path integral, the measurement problem, helicity |
| Spin 0 | the Klein–Gordon equation, its polar form, its variational and path-integral forms, the coupled case, the first-order root, the propagator |
| Spin 1/2 | the Dirac equation, its polar form, the Gordon decomposition, minimal coupling, the antilinear structure, Foldy–Wouthuysen, Zitterbewegung, hydrogen, scattering |
| Spin 1 | the Proca equation, the third polarisation, the ceiling at spin one, Rarita–Schwinger |
| Focus on informational aspects | the relativistic qubit, frame-dependent entanglement, the multi-qubit boundary, Bell states, monogamy, teleportation |

**The one-sentence version.** Every equation of relativistic quantum mechanics of one particle is one product in $\mathbb{B}$, and every quantum postulate is a scalar part of a product in $\mathbb{B}_{\Psi}$.

## 1. Generalities: States, Observables, Spin

**The observable and the state.**

$$
\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi,\qquad h_t\in\mathbb{R},\ \vec h_\Psi\in\mathbb{R}^3,
$$

$$
\tilde{Ϛ}_{\Psi}=\tfrac12\bigl(e_t+i\vec s_{\Psi}\bigr),\qquad |\vec s_\Psi|\le1,\qquad B^{3}=\{\vec s_\Psi:|\vec s_\Psi|\le1\}.
$$

The pure states are the boundary $|\vec s_\Psi|=1$; the maximally mixed state is the centre.

**The two pairings, and which is which.**

$$
\langle\tilde H_{\Psi,1},\tilde H_{\Psi,2}\rangle_{*}=h_{t,1}h_{t,2}+\vec h_{\Psi,1}\!\cdot\!\vec h_{\Psi,2},
\qquad
\langle\tilde H_\Psi\rangle_{\natural}=h_t^{2}-|\vec h_\Psi|^{2}.
$$

The Hermitian pairing is positive; the quaternionic norm is indefinite. The states live on the cone of the first, the mass shell on the level set of the second.

**The spin and the possible values.** The spin operator is the adjoint action of the vector part, and the eigenvalue equation gives the half-integers and the integers:

$$
\tilde S_\Psi^{2}=\frac{1}{4\pi^{2}}s(s+1)e_t,\qquad \langle\vec S\rangle=\frac{1}{2\pi}\,s\,\vec u,\qquad \langle\vec S^{2}\rangle=\frac{1}{4\pi^{2}}s(s+1),
$$

$$
\tilde S_{\Psi}^{2}=\tfrac34\frac{1}{4\pi^{2}}e_t\quad\text{on the spin-}\tfrac12\text{ carrier},\qquad
\tilde S_{\Psi,\mathrm{adj}}^{2}=2\frac{1}{4\pi^{2}}\operatorname{id}_V\quad\text{on the adjoint (spin-1) carrier}.
$$

**The non-trivial claim.** The possible spins are determined and not assumed: the spin-$\tfrac12$ carrier is the idempotent-and-nilpotent module, whose two states are $\tfrac{h}{4\pi}$ and $-\tfrac{h}{4\pi}$; the spin-1 carrier is the adjoint action on $\mathbb{B}_V$, and its three states are $\pm \frac{1}{2\pi}$ and $0$. No other finite carrier occurs.

$$
\tilde S_{\Psi,3}\tilde\Pi_{\mathrm{id},+}=\frac{1}{4\pi}\tilde\Pi_{\mathrm{id},+},\qquad \tilde S_{\Psi,3}\vec\Pi_{\mathrm{nil},-+}=-\frac{1}{4\pi}\vec\Pi_{\mathrm{nil},-+},
$$

$$
\tilde S_{\Psi,\mathrm{adj},3}\varepsilon_\pm=\pm \frac{1}{2\pi}\,\varepsilon_\pm,\qquad \tilde S_{\Psi,\mathrm{adj},3}\varepsilon_0=0 .
$$

**The three wavenumbers.** One four-momentum, divided by $h$, gives three numbers:

$$
\tilde\Upsilon_\Phi=\tilde P_\Phi=i\,\nu_t^{\prime}\,e_t+\vec\nu_\Phi,\qquad \nu_t^{\prime}=E,\quad \vec\nu_\Phi=\vec p,\quad \nu_m=m,
$$

$$
\tilde\Upsilon_\Phi\tilde\Upsilon_\Phi^{\natural}=-\nu_t^{\prime\,2}+\nu_\Phi^{2}=-\nu_m^{2}\quad\text{that is}\quad \nu_t^{\prime\,2}=\nu_\Phi^{2}+\nu_m^{2}.
$$

**The non-trivial claim.** The three wavenumbers are the three components of one element; the mass shell is the norm of that element. An agent that treats $\nu_m$ as an independent parameter breaks the identity.

**The d'Alembertian is a product.**

$$
\boxed{\;\Box_\Phi=\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}=(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi=\Delta_\Phi-\frac{\partial^{2}}{\partial {r'_t}^{2}}\;}
$$

$$
\tilde\nabla_\Phi=\sum_{\imath} e_{\imath}\frac{\partial}{\partial R_{\imath}},\qquad
(\tilde\nabla_\Phi)^{\natural}=\sum_{\imath} \varepsilon_{\imath} e_{\imath}\frac{\partial}{\partial R_{\imath}},\qquad \varepsilon_t=+1,\ \varepsilon_{x,y,z}=-1 .
$$

and it is central, so it commutes with left multiplication: $\Box_\Phi(\tilde Q_1\tilde\Xi)=\tilde Q_1(\Box_\Phi\tilde\Xi)$.

**The action and the stationary principle.** The relativistic action of the corpus is

$$
S=-m\int\sqrt{-d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}},
$$

and the field Lagrangian is

$$
\mathcal L=+\mathrm{Sc}\bigl[((\tilde\nabla_\Phi)^{\natural}\tilde\Xi^{*})(\tilde\nabla_\Phi\tilde\Xi)\bigr]+4\pi^{2}\nu_m^{2}\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde\Xi\bigr].
$$

**The path integral, and what its weight is.** The weight is a central element, not a complex number:

$$
\boxed{\;\exp(i\theta_{\mathrm{act}})=\cos\!\Big(2\pi S\Big)e_t+\sin\!\Big(2\pi S\Big)i e_t\in\mathbb{B}_{C}=\operatorname{span}_{\mathbb{R}}\{e_t,ie_t\}\;}
$$

$$
S=\int_{r'_{t,i}}^{r'_{t,f}}\mathrm{Sc}\bigl(\tilde\Upsilon_\Phi\,d\tilde R_\Phi^{\natural}\bigr),\qquad
\exp(i\theta_{\mathrm{act}})\bigl(\exp(i\theta_{\mathrm{act}})\bigr)^{\dagger}=e_t .
$$

**The non-trivial claim.** The Feynman weight is $*$-unitary but not $\natural$-unitary unless $2\pi S\in\pi\mathbb{Z}$. The distinction matters: the path integral lives in the centre, where both the phase and its conjugate are available, and that is why the two sectors can be summed over one measure.

**The measurement, in three lines.**

$$
p_\pm=\frac{2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},1,2}(\vec u_\Psi)\tilde{Ϛ}_{\Psi}\bigr)}{2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}},\qquad
\Gamma_{\tilde\Pi_{\mathrm{id},1,2}}(\tilde{Ϛ}_{\Psi})=\tilde\Pi_{\mathrm{id},1,2}\tilde{Ϛ}_{\Psi}\tilde\Pi_{\mathrm{id},1,2}=p_\pm\tilde\Pi_{\mathrm{id},1,2},
$$

$$
\boxed{\;\tilde{Ϛ}_{\Psi,d}=p_+\tilde\Pi_{\mathrm{id},1+p}{}_-\tilde\Pi_{\mathrm{id},2}=\tfrac12\bigl(e_t+i(\vec u_\Psi\!\cdot\!\vec s_\Psi)\vec u_\Psi\bigr)\;}
$$

**The non-trivial claim.** The collapse is the congruence by the idempotent, and the post-measurement state is the mixture of the two outcomes with the Born weights. No separate projection postulate is needed; the projection is a multiplication.

**The decomposition of a measurement apparatus.** Every instrument splits into a positive part and a unitary part:

$$
\tilde Q_3=\tilde H_{\Psi,\mathrm{pos}}\tilde Q_p,\qquad \tilde H_{\Psi,\mathrm{pos}}=\sqrt{\tilde Q_3\tilde Q_3^{*}},
$$

which is the polar decomposition read as the split between the *strength* of the measurement and its *channel*.

**Helicity.** The helicity is the spin projected on the momentum, and it is an element of the informational sector:

$$
\lambda=\vec u_p\!\cdot\!\vec S,\qquad \vec u_p=\frac{\vec p}{|\vec p|},\qquad
\lambda=\frac{1}{4\pi}i\vec u_p\in\mathbb{B}_{\Psi},\qquad \lambda=\frac{i}{4\pi}\mathrm{ad}_{\vec u_p},
$$

$$
\lambda(-\vec p)=-\lambda(\vec p),\qquad \lambda(\vec p')=\tilde u\,\lambda(\vec p)\,\tilde u^{*}.
$$

**The members without a block.** The foundation articles the section rests on: fundamental versus derived elements, the foundations of quantum structure, the centre as the classical sector, angular momentum and spin, the ontology of the state, and the conformal massless limit: `fundamental-and-derived-elements-in-the-biquaternion-framework`, `quantum-physics-foundations-and-structure`, `the-centre-of-the-biquaternion-algebra-as-the-classical-sector`, `angular-momentum-and-spin-in-biquaternionic-form`, `the-ontology-of-the-quantum-state-under-the-biquaternion-framework`, `conformal-invariance-and-the-massless-limit-in-biquaternionic-form`. Each is reachable here; none states a claim the section does not, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/quantum-physics-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-determination-of-the-possible-spins-in-biquaternionic-form.md`, `articles_physics/the-three-wavenumbers-of-a-particle.md`, `articles_physics/the-biquaternion-dalembertian-and-its-greens-functions.md`, `articles_internal/archives/Relativistic Quantum Theory/the-path-integral-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-measurement-problem-in-algebraic-form.md`, `articles_physics/helicity-in-biquaternionic-form.md`.

## 2. Spin Zero: the Klein–Gordon Equation

**The equation, in one product.**

$$
\boxed{\;\bigl(\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi=0,\qquad \tilde\Xi=\Xi_t e_t+\Xi_x\vec e_x+\Xi_y\vec e_y+\Xi_z\vec e_z\;}
$$

**The componentwise reduction, and it is immediate because the d'Alembertian is central:**

$$
\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\Xi_{\imath}=0,\qquad {\imath}\in\{t,x,y,z\}.
$$

**The non-trivial claim.** Four real scalar fields, one biquaternion. The vector part is not a physical vector: the four components are independent solutions and the algebra's product does not mix them. The corpus therefore calls the spin-zero field *the centre field* and states that it lies outside the state module.

**The first-order root.** The operator factors, and the two factors are the chiral pair of the spin-$\tfrac12$ case:

$$
\tilde\nabla_\Phi\tilde Q_1=2\pi\nu_m\tilde Q_2,\qquad \tilde\nabla_\Phi\tilde Q_2=2\pi\nu_m\tilde Q_1,
$$

$$
\bigl((\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m\bigr)\bigl(\tilde\nabla_\Phi-2\pi\nu_m\bigr)
=\Box_\Phi-2\pi\nu_m(\tilde\nabla_\Phi)^{\natural}+2\pi\nu_m\tilde\nabla_\Phi-4\pi^{2}\nu_m^{2}.
$$

**The polar variables, and the linearisation.** Writing $\tilde\Xi=\tilde\Xi_0\exp(-i\theta_{\mathrm{pwp}})$ and separating real and imaginary parts gives the Madelung pair: the Hamilton–Jacobi equation with the quantum potential, and the continuity equation. This is the bridge to the fluid-physics category.

**The coupled case.** Two fields of masses $m_1$, $m_2$ couple through a term in the Lagrangian; the diagonalisation of the mass matrix is again a congruence, and the two eigenmasses are the two eigenvalues of the $2\times2$ matrix of couplings. No new algebraic object appears.

**The propagator.** The Green's function is the inverse of the boxed operator in the transform variable, and its pole structure is the two-sheeted mass shell. The contour is the statement of which sector is propagated.

**The members without a block.** The Klein–Gordon equation in its forms plus the duality articles: the Lagrangian and its polar version, the interacting scalar field, the path integral in two, the Fourier transform in two, momentum space, the coupled field in eight guises, the three wave–particle-duality articles, and the one-equation survey: `the-lagrangian-and-the-klein-gordon-equation`, `the-lagrangian-and-the-klein-gordon-equation-in-polar-variables`, `the-lagrangian-and-the-interacting-scalar-field`, `the-path-integral-and-the-klein-gordon-equation-in-biquaternionic-form`, `the-path-integral-and-the-klein-gordon-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-klein-gordon-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-klein-gordon-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-klein-gordon-equation-in-momentum-space`, `the-coupled-klein-gordon-equation-in-biquaternionic-form`, `the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-klein-gordon-equation`, `the-lagrangian-and-the-coupled-klein-gordon-equation-in-polar-variables`, `the-path-integral-and-the-coupled-klein-gordon-equation-in-biquaternionic-form`, `the-path-integral-and-the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-coupled-klein-gordon-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-klein-gordon-equation-in-momentum-space`, `wave-particle-duality-and-the-galilean-limit`, `wave-particle-duality-and-the-three-positions-of-one-zero`, `wave-particle-duality-and-the-weight-of-a-level-set`, `the-klein-gordon-object-every-article-on-one-equation`. Each is reachable here; none states a claim the section does not, so they are named rather than blocked.

**Source.** `articles_physics/the-klein-gordon-equation-in-the-non-quantum-limit.md`, `articles_physics/the-klein-gordon-equation-in-the-non-quantum-limit.md`, `articles_internal/archives/Relativistic Quantum Theory/the-first-order-root-of-the-biquaternion-klein-gordon-operator.md`, `articles_internal/archives/Relativistic Quantum Theory/spin-zero-and-the-centre-why-the-scalar-field-lies-outside-the-state-module.md`, `articles_physics/the-klein-gordon-propagator-and-its-greens-functions-in-biquaternionic-form.md`.

## 3. Spin One Half: the Dirac Equation

**The equation, and it is a pair.**

$$
\boxed{\;\tilde\nabla_\Phi\tilde\Xi_{R}=2\pi\nu_m\tilde\Xi_{L},\qquad (\tilde\nabla_\Phi)^{\natural}\tilde\Xi_{L}=2\pi\nu_m\tilde\Xi_{R}\;}
$$

$$
\nu_m=m.
$$

**The non-trivial claims, four of them.**

The two lines are the two chiral halves, and the mass is the only coupling between them. Setting $\nu_m=0$ decouples and gives the two Weyl equations:

$$
\tilde\nabla_\Phi\tilde\Xi_R=0,\qquad (\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=0 .
$$

The chirality is a *right multiplication*, not a left one:

$$
\tilde X\vec e_z=-i\tilde X\ \Longrightarrow\ \tilde X\text{ carries the value }L,\qquad
\tilde X\vec e_z=+i\tilde X\ \Longrightarrow\ \tilde X\text{ carries the value }R .
$$

This is obstruction O22 made constructive: left multiplication cannot see chirality, so the corpus carries it on the right.

The square of the Dirac operator is the Klein–Gordon operator, one line of algebra:

$$
(\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde\Xi_R=\Box_\Phi\tilde\Xi_R=2\pi\nu_m(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=4\pi^{2}\nu_m^{2}\tilde\Xi_R,
$$

$$
\boxed{\;\bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi_{R}=0,\qquad \bigl(\Box_\Phi-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi_{L}=0\;}
$$

The plane wave is a null element times an idempotent:

$$
\tilde\Upsilon_\Phi=i\nu_t^{\prime}\,e_t+\nu_t^{\prime}\vec e_z=2i\nu_t^{\prime}\tilde\Pi_{\mathrm{id},-},\qquad \tilde\Pi_{\mathrm{id},-}=\tfrac12(e_t-i\vec e_z).
$$

**The current and the Gordon decomposition.** The density is a Hermitian form, and the current splits into a convection part and a magnetisation part:

$$
j_0=\mathrm{Sc}\bigl(\tilde\Xi^{*}\tilde\Xi\bigr)=|\tilde\Xi_t|^{2}+|\tilde\Xi_x|^{2}+|\tilde\Xi_y|^{2}+|\tilde\Xi_z|^{2},
$$

$$
\boxed{\;\bar{\tilde\Xi}\,i\,e_{\imath}\,\tilde\Xi\,\vec e_{{\jmath}({\imath})}=\frac{i}{4\pi\nu_m}\bigl(\bar{\tilde\Xi}\,\partial_{\imath}\tilde\Xi-\overline{\partial_{\imath}\tilde\Xi}\,\tilde\Xi\bigr)+\frac{1}{2\pi\nu_m}\partial_{\jmath}\bigl(\bar{\tilde\Xi}\,\sigma_{{\imath}{\jmath}}\,\tilde\Xi\bigr)\;}
$$

with $\jmath(t)=x$ and $\jmath(\eta)=y$. The two terms are the convection current and the spin current; the second one is what makes $g=2$ and not $g=1$.

**The antilinear structure and the two kinds of mass.**

$$
\tilde Q^{*}=\overline{\tilde Q^{\natural}}=\bigl(\bar{\tilde Q}\bigr)^{\natural},\qquad \tilde Q^{\flat}=-\tilde Q^{*},
$$

$$
\boxed{\;\text{Dirac field}: 8\text{ real components},\qquad \text{Majorana field}: 4\text{ real components}\;}
$$

**The non-trivial claim.** The Majorana condition is a reality condition with respect to a conjugation that is antilinear in the coefficients; the Dirac field has twice the components because the mass term pairs a field with its conjugate field, not with itself. The mass term is written

$$
\mathcal L_{\text{Dirac}}=-m_D\,\mathrm{Sc}\bigl(\tilde\Xi^{*}i\tilde\Xi\vec e_x\bigr).
$$

**Minimal coupling.** The gradient is replaced by the locally covariant gradient, and the coupling is a **left multiplication** by the potential:

$$
\boxed{\;\tilde\nabla_{\mathrm{gco},\Phi}=\tilde\nabla_\Phi+2\pi i\,ϙ\tilde A_\Phi,\qquad
(\tilde\nabla_{\mathrm{gco},\Phi})^{\natural}=(\tilde\nabla_\Phi)^{\natural}+2\pi i\,ϙ\tilde A_\Phi^{\natural}\;}
$$

The conjugate of the operator is the quaternion conjugate, not the operator of the opposite charge. That asymmetry is the reason the electric and magnetic entries cannot be read as two independent couplings.

**Foldy–Wouthuysen.** Split the Hamiltonian into an even part and an odd part with respect to the mass grading:

$$
H=\beta\bigl(m+\beta O\bigr),\qquad H^{2}=m^{2}+O^{2},\qquad O^{2}=\vec p^{\,2}\ \text{free}.
$$

The FW transformation is the unitary that removes $O$ order by order; in the algebra it is a congruence by a rotation rotor. The eigenvalues are $\pm\sqrt{m^{2}+\vec p^{2}}$, the mass shell again.

**Zitterbewegung.** The velocity operator is $\pm 1$ on the two branches, so the position has a drift and a trembling term:

$$
\boxed{\;\vec r(r'_t)=\vec r(0)+\frac{\vec p}{H}r'_t-\frac{i}{4\pi H}\bigl(e^{2i\theta_{\mathrm{evo}}}-1\bigr)\vec A\;}
$$

with $\theta_{\mathrm{evo}}=\mathrm{Sc}(\tilde H_\Psi)4\pi^{2} \,r'_t$ and $\vec A=\vec\alpha(0)-\vec p/H$. Because $\{\alpha_k,H\}=2p_k\,\mathrm{id}$, the velocity splits exactly into a drift and a trembling term, and the trembling frequency is $2\pi 2E$. The non-trivial point is that the frequency is twice the energy over $\frac{1}{2\pi}$: the interference is between the two branches.

**The hydrogen atom.** The Dirac equation with the Coulomb potential $V(r)=-\kappa/r$, $\kappa=\mathfrak{Z}e^{2}/(4\pi\epsilon_0)$, gives the exact fine structure. The spin–orbit coupling is written with the spin generator

$$
\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k,
$$

and the $\vec\pi$-expansion carries the relativistic kinetic correction, the Darwin term and the spin–orbit term in one bracket. The energy levels are the Dirac levels; the degeneracy in $\ell$ is lifted by the spin–orbit term.

**The Klein paradox, the oscillator, pair creation.** The Klein paradox is the statement that a step potential higher than $2m$ produces a transmitted current with the sign of the antiparticle; the algebraic reason is that the transmitted wave is a superposition with the *other* idempotent $\tilde\Pi_{\mathrm{id},+}$. The Dirac oscillator is the minimal coupling with a linear potential; its spectrum is equally spaced in the non-relativistic limit. Pair creation in a bounded region is the same idempotent flip in a time-dependent potential.

**Scattering.** Compton, Møller and Bhabha are computed with the polarisation algebra of the photon, which is a bivector of $\mathbb{B}$; the trace theorems of the corpus replace the gamma-matrix traces.

**The alternative formulations.** Hestenes's spacetime algebra, Daviau's space Clifford form and Parra's four options are three rewritings of the same pair of equations. The s-vector representation and the Ding triality construction give the same spinor in three other letters. Triality is the statement that the three eight-dimensional representations of $\mathrm{Spin}(8)$ rotate into one another; in $\mathbb{B}$ only the vector and the two spinor halves occur, so the third leg is absent.

**The members without a block.** The Dirac equation in every form the corpus writes it, then its solutions and its processes: the polar form, the Lagrangian and its polar version, the path integral in two, the Fourier transform in two, momentum space, the coupled field in eight guises with quantum electrodynamics among them, the explicit and degenerate solutions, the Dirac–Maxwell correspondence, the chiral and Clifford readings (cyclic, Hestenes, Daviau, Parras, the reflection, the $S$-vector, triality), the solutions-and-limit article, three exercises, the nonlinear Thirring model, the electron and the one-electron atom, the Klein paradox, the oscillator, pair creation, supersymmetric quantum mechanics, the bispinor solution, the three scattering articles (Thomson–Compton, Møller, Bhabha), the one-equation survey, and the Petiau system: `the-dirac-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-dirac-equation`, `the-lagrangian-and-the-dirac-equation-in-polar-variables`, `the-path-integral-and-the-dirac-equation-in-biquaternionic-form`, `the-path-integral-and-the-dirac-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-dirac-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-dirac-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-dirac-equation-in-momentum-space`, `the-coupled-dirac-equation-in-biquaternionic-form`, `the-coupled-dirac-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-dirac-equation`, `the-lagrangian-and-quantum-electrodynamics`, `the-lagrangian-and-the-coupled-dirac-equation-in-polar-variables`, `the-path-integral-and-the-coupled-dirac-equation-in-biquaternionic-form`, `the-path-integral-and-the-coupled-dirac-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-coupled-dirac-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-dirac-equation-in-momentum-space`, `explicit-solutions-of-the-biquaternionic-dirac-equation`, `the-dirac-maxwell-correspondence-in-biquaternionic-form`, `degenerate-solutions-of-the-biquaternionic-dirac-equation`, `the-chiral-algebra-of-biquaternions-and-the-cyclic-representation-of-the-dirac-equation`, `the-dirac-hestenes-equation-and-spacetime-algebra-in-biquaternionic-form`, `the-daviau-map-and-the-space-clifford-formulation-of-the-dirac-equation`, `parras-four-options-of-the-dirac-equation-and-the-discrete-symmetries`, `the-reflection-and-the-rotation-in-biquaternionic-form`, `the-s-vector-representation-of-the-dirac-spinor-in-biquaternionic-form`, `triality-and-the-ding-construction-for-the-dirac-spinor-in-biquaternionic-form`, `the-dirac-equation-in-biquaternionic-form-solutions-and-the-non-relativistic-limit`, `exercise-plane-wave-solutions-of-the-biquaternion-dirac-equation`, `exercise-chirality-and-the-weyl-spinors`, `the-nonlinear-dirac-equation-and-the-thirring-model-in-biquaternionic-form`, `the-electron-in-biquaternionic-form`, `biquaternion-representation-of-spin-one-half-and-the-relativistic-one-electron-atom`, `exercise-the-non-relativistic-limit-and-the-pauli-equation`, `the-klein-paradox-in-biquaternionic-form`, `the-dirac-oscillator-in-biquaternionic-form`, `pair-creation-in-a-bounded-region-in-biquaternionic-form`, `supersymmetric-quantum-physics-in-the-biquaternion-framework`, `bispinor-fields-and-the-fundamental-solution-of-the-generalized-maxwell-dirac-equation`, `thomson-and-compton-scattering-the-biquaternion-polarization-algebra`, `moller-scattering-in-biquaternionic-form`, `bhabha-scattering-in-biquaternionic-form`, `the-dirac-object-every-article-on-one-equation`, `the-petiau-system-and-the-quantisation-of-mass-in-biquaternionic-form`. Each is reachable here; none states a claim the section does not, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/the-dirac-equation-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/klein-gordon-from-the-dirac-square-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-gordon-decomposition-of-the-dirac-current-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-minimal-coupling-of-the-biquaternion-dirac-field-to-electromagnetism.md`, `articles_internal/archives/Relativistic Quantum Theory/the-foldy-wouthuysen-transformation-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/zitterbewegung-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-hydrogen-atom-in-biquaternionic-form-the-relativistic-case.md`.

## 4. Spin One: the Proca Equation and the Ceiling

**The massive spin-1 equation.**

$$
\boxed{\;\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi,\qquad \tilde F=(\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)\;}
$$

with the Lagrangian

$$
\mathcal L=-\tfrac14\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}F_{{\imath}{\jmath}}+2\pi^{2}\nu_m^{2}\sum_{\imath} A_{\imath} A_{\imath},\qquad F_{{\imath}{\jmath}}=\partial_{\imath} A_{\jmath}-\partial_{\jmath} A_{\imath} .
$$

**The subsidiary condition, and why it is forced.** Taking the divergence kills the antisymmetric part and leaves

$$
4\pi^{2}\nu_m^{2}\langle\tilde\nabla_\Phi,\tilde A_\Phi\rangle_{\natural}=0\quad\Longrightarrow\quad \partial_{\imath} A^{{\imath}}=0 .
$$

**The non-trivial claim.** The Lorentz condition is not a representative choice for a massive field: it follows from the equation. The mass term breaks the local invariance, so the four components reduce to three, and the third polarisation is the longitudinal one. Its self-dual split is the subject of `the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength`.

**Spin $\tfrac32$ and higher, and why they sit in this band.** Rarita–Schwinger is the Dirac equation on a vector-spinor; in $\mathbb{B}$ it is the pair of chiral equations with one free vector index. Its carrier is the material four-vector tensored with the spinor, $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$, so the field is filed under *Spin 1*: the spin above one is a product of carriers and not a carrier. Higher spin is built the same way, and the corpus proves that the three carriers (centre, module, adjoint) exhaust the finite list: there is no fourth carrier inside the algebra.

**Degrees of freedom, read from the symbol.** The symbol of the wave operator has rank three on the cone and four off it for the Proca field, and the kernel is the orbit for the massless field. This is the algebraic version of the counting argument.

**The members without a block.** The Proca equation in its forms and its consequences: the polar form, the Lagrangian in four guises, the path integral in two, the Fourier transform in two, momentum space, the coupled field in seven guises, the degenerate solutions, the three wave–particle-duality articles that count degrees of freedom and charges, the topological mass route in two articles, and the one-equation survey last: `the-proca-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-proca-equation`, `the-lagrangian-and-the-electromagnetic-field`, `the-lagrangian-and-the-proca-equation-in-polar-variables`, `the-path-integral-and-the-proca-equation-in-biquaternionic-form`, `the-path-integral-and-the-proca-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-proca-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-proca-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-proca-equation-in-momentum-space`, `the-coupled-proca-equation-in-biquaternionic-form`, `the-coupled-proca-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-proca-equation`, `the-lagrangian-and-the-coupled-proca-equation-in-polar-variables`, `the-path-integral-and-the-coupled-proca-equation-in-biquaternionic-form`, `the-path-integral-and-the-coupled-proca-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-coupled-proca-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-coupled-proca-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-proca-equation-in-momentum-space`, `degenerate-solutions-of-the-biquaternionic-proca-equation`, `wave-particle-duality-and-the-count-of-degrees-of-freedom`, `wave-particle-duality-and-charge-conservation`, `dual-equivalence-of-the-dirac-and-topologically-massive-connections`, `the-lagrangian-and-the-topologically-massive-connection`, `the-proca-object-every-article-on-one-equation`. Each is reachable here; none states a claim the section does not, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/the-proca-equation-massive-spin-1-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-third-polarization-and-the-self-dual-split-of-the-massive-field-strength.md`, `articles_physics/wave-particle-duality-and-the-count-of-degrees-of-freedom.md`.

## 5. The Informational Aspects

**The superselection structure.** The material-informational split is superselection: no physical operation maps a material element to an informational one, because the two are the fixed spaces of a conjugation and every operation is a congruence. A relative phase between the sectors is unobservable.

**The relativistic qubit.** The qubit is the spinor module, the state is the idempotent, and the boost acts on the *representative* by left multiplication and on the *state* by congruence:

$$
|u\rangle\longmapsto \tilde U_{\mathrm{lor}}|u\rangle:=\mathsf M_2(\tilde U_{\mathrm{lor}})|u\rangle,\qquad
\tilde Q\longmapsto\tilde U_{\mathrm{lor}}\tilde Q\tilde U_{\mathrm{lor}}{}^{*}.
$$

**The non-trivial claim.** The two actions are different. The spinor action is unitary; the state action is not, because $\tilde U_{\mathrm{lor}}{}^{*}\tilde U_{\mathrm{lor}}=e_t$ holds for the rotation part only. This is the same statement as "rotations are channels, boosts are not", now at the level of one qubit.

**Frame-dependent entanglement.** Entanglement is a property of a state in a frame. A boost changes the spin entropy, and the invariant part of the change is the Wigner rotation. The corpus states the invariant and the read value separately; the read value is not Lorentz invariant.

**The multi-qubit boundary.** One biquaternion carries exactly one qubit. Two qubits need

$$
\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}\cong M_4(\mathbb{C}),
$$

and this is obstruction O13: the algebra has no internal tensor factorisation. The two routes are the *module route* (tensor the spinor modules) and the *algebra route* (tensor the algebras); they agree on the module and differ on the operations.

**The corner collapse.** In $\mathbb{B}\otimes\mathbb{B}$ the idempotents do not factorise freely: the four corners collapse onto one central bit, and the split is fixed by a sign condition rather than by a free choice. The Bell basis is the idempotent basis:

$$
\boxed{\;\tilde\Pi_{\mathrm{id},\epsilon}=\tfrac14\bigl(e_t\otimes e_t+\epsilon_1\vec e_x\otimes\vec e_x+\epsilon_2\vec e_y\otimes\vec e_y+\epsilon_3\vec e_z\otimes\vec e_z\bigr)\;}
$$

$$
\tilde\Pi_{\mathrm{id,singlet}}=\tfrac14\bigl(e_t\otimes e_t+\vec e_x\otimes\vec e_x+\vec e_y\otimes\vec e_y+\vec e_z\otimes\vec e_z\bigr),
\qquad E_a^{2}=E_a,\quad E_aE_b=\delta_{ab}E_a,\quad \sum_a E_a=e_t\otimes e_t .
$$

**The non-trivial claim.** The Bell states are not a basis chosen for convenience; they are the complete set of primitive idempotents of the tensor algebra. The concurrence is the determinant condition

$$
c_1c_4-c_2c_3=0\quad\text{for a product state},
$$

and the monogamy inequality follows from the same determinant.

**Teleportation, GHZ and W.** The three-qubit classification separates the GHZ class (the central bit is genuinely tripartite) from the W class (it is carried by a pair). Teleportation is the transport of an idempotent through a shared maximally entangled idempotent pair; the correction is a rotation rotor.

**The members without a block.** The composite and entangled side of the reading: spin entropy and the Lorentz group, the multi-qubit boundary and its two split articles, composite systems, the duo-complex bridge, GHZ and the three-qubit classification, the Bell basis as the idempotent basis, and entangled subsystems: `spin-entropy-and-the-lorentz-group-in-biquaternionic-form`, `the-multi-qubit-boundary-what-b-tensor-b-would-require`, `composite-systems-and-the-multi-qubit-extension`, `the-multi-qubit-split-i-the-antilinear-obstruction-and-the-corner-collapse`, `the-multi-qubit-split-ii-the-sign-condition-the-concurrence-form-and-the-central-bit`, `the-duo-complex-bridge-the-three-canonical-forms-and-their-tensor-powers`, `multi-partite-entanglement-ghz-w-and-the-three-qubit-classification`, `the-bell-basis-as-the-idempotent-basis-of-b-tensor-b`, `entangled-subsystems-in-the-biquaternion-framework`. Each is reachable here; none states a claim the section does not, so they are named rather than blocked.

**Source.** `articles_internal/archives/Relativistic Quantum Theory/the-material-informational-split-as-a-superselection-structure-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-relativistic-qubit-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/frame-dependent-entanglement-and-relativistic-quantum-information-in-biquaternionic-form.md`, `articles_internal/archives/Relativistic Quantum Theory/the-multi-qubit-boundary-what-b-tensor-b-would-require.md`, `articles_internal/archives/Relativistic Quantum Theory/the-bell-basis-as-the-idempotent-basis-of-b-tensor-b.md`, `articles_internal/archives/Relativistic Quantum Theory/entanglement-monogamy-and-the-ckw-inequality.md`, `articles_internal/archives/Relativistic Quantum Theory/quantum-teleportation-in-biquaternionic-form.md`.

## 6. The Lagrangian Articles of This Category

**Why this block.** Each equation of this category now carries a family of Lagrangian articles, and each of those answers a question the equation article cannot: what the action is, what its variation gives, which coefficient is structural, and what the constraint does. The lines below give one per article, so that a reader of this summary knows what the companion proves without leaving the summary.

**Spin zero.**

- *The Lagrangian and the Klein–Gordon Equation* — the action in element form splits into four scalar actions, and the non-central coefficient is the only coupling between them.
- *The Lagrangian and the Klein–Gordon Equation in Polar Variables* — the same action in the word's coordinates; the frame density weights every square and the Jacobian is invertible, so no constraint and no multiplier are needed.
- *The Lagrangian and the Klein–Gordon Equation in Momentum Space* — the symbol at one mode; the reality of the action is the anti-Hermiticity of its root, and a real spectrum is not enough.
- *The Lagrangian and the Klein–Gordon Equation in the Non-Quantum Limit* — the phase's rate is deleted inside the action and the transport equation survives with a displayed error term.
- *The Lagrangian and the Spin-Zero Fluid* — the fluid's two equations are the transport equation and the quantum Hamilton–Jacobi equation; the gradient energy is indefinite, so the energy is not positive term by term.

**Spin one half.**

- *The Lagrangian and the Dirac Equation* — the two-sided form has no action of its own; the action is the chiral pair's, and the conjugate momentum is a bilinear.
- *The Lagrangian and the Dirac Equation in Polar Variables* — the mass term fixes a direction in the word, and the eight parameters split into canonical and non-canonical.
- *The Lagrangian and the Dirac Equation in Momentum Space* — zero and pole are one object: the symbol's determinant vanishes exactly on the dispersion relation.
- *The Lagrangian and the Dirac Equation in the Non-Quantum Limit* — the polar action collapses to a one-form plus a potential, and the cost of the collapse is stated.
- *The Lagrangian and the Spin-Half Fluid* — the mass term and the declared direction; norms survive the chart and the vorticity stays the frame's.

**Spin one.**

- *The Lagrangian and the Proca Equation* — the constraint removes one degree of freedom, and the count of three follows from the action and not from a convention.
- *The Lagrangian and the Proca Equation in Polar Variables* — the mass term, the branch and the constraint are one statement in the chart.
- *The Lagrangian and the Proca Equation in Momentum Space* — the longitudinal coefficient is the mass alone.
- *The Lagrangian and the Proca Equation in the Non-Quantum Limit* — what survives is stated, and the mass term is the whole longitudinal action.
- *The Lagrangian and the Spin-One Fluid* — the mass term does two things: it fixes the frame and it removes the longitudinal mode.

**Spin three halves, and the ceiling.**

- *The Lagrangian and the Rarita–Schwinger Equation* — the equation is in the corpus and the action is not; one contraction is missing, and its absence is the article's content.

**What the new slots change in this summary.** Slot 7 of each article carries a claim the equation article does not make, and three of those claims revise statements made above in this summary. The Klein–Gordon action's four-way split is a statement about the algebra's four elements; the Proca count is a consequence of the constraint and not a choice of representative; and the Dirac momentum-space pole is the same object as the symbol's zero and not a second fact. Slot 6 adds the constraint statements, and slot 9 adds the sign convention, which the summaries treat as a convention and never as a result.

## Summary

**The category, compressed.**

| Sector | Equation | Boxed form |
|---|---|---|
| spin 0 | Klein–Gordon | $\bigl(\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}-4\pi^{2}\nu_m^{2}\bigr)\tilde\Xi=0$ |
| spin $\tfrac12$ | Dirac | $\tilde\nabla_\Phi\tilde\Xi_R=2\pi\nu_m\tilde\Xi_L$, $(\tilde\nabla_\Phi)^{\natural}\tilde\Xi_L=2\pi\nu_m\tilde\Xi_R$ |
| spin 1 | Proca | $\tilde\nabla_\Phi\tilde F=4\pi^{2}\nu_m^{2}\tilde A_\Phi$, $\partial_{\imath} A^{{\imath}}=0$ |
| spin $\tfrac32$ | Rarita–Schwinger | the Dirac pair with one vector index |
| qubit | state | $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ |
| two qubits | module | $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$, Bell idempotents |

**Five results an agent should not lose.**

The d'Alembertian is a product and it is central. The mass is the distance between the two chiral halves of the Dirac equation, and it is the only coupling between them. Chirality is a right multiplication because left multiplication is blind to it. The path-integral weight is a central element, $*$-unitary and not $\natural$-unitary. The Bell states are the primitive idempotents of the tensor algebra, and the multi-qubit obstruction is the absence of a tensor factorisation inside $\mathbb{B}$.

**Three things the category refuses.** It does not quantise: the fields are one-particle fields, and the second quantisation is the next step, stated once as a postulate in *From the Field Equation to the Quantum Field* in *Biquaternion Universe Action* and applied in each field's own band — including the twenty-six applications this category now carries in its own `#### The quantum apparatus` slots. It does not derive $h$: $h$ enters through $\nu_m=m$. It does not solve the measurement problem: it rewrites the collapse as a congruence and leaves the interpretation open.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Xi$, $\tilde\Xi_L$, $\tilde\Xi_R$ | field, left-chiral half, right-chiral half |
| $\tilde\nabla_\Phi$ | the gradient, $\sum_{\imath} e_{\imath}\partial/\partial R_{\imath}$ |
| $\Box_\Phi$ | $\tilde\nabla_\Phi(\tilde\nabla_\Phi)^{\natural}$ |
| $\tilde\Upsilon_\Phi$ | the four-wavevector, $\tilde P_\Phi$ |
| $\nu_m$, $\nu_t^{\prime}$, $\vec\nu_\Phi$ | mass, temporal and spatial wavenumbers |
| $\tilde A_\Phi$, $\tilde F$ | potential (material), field strength |
| $\tilde S_\Psi$ | spin operator, $\tfrac{h}{4\pi}i\vec e_k$ |
| $\lambda$ | helicity, $\tfrac{h}{4\pi}i\vec u_p$ |
| $\tilde\Pi_{\mathrm{id},\epsilon}$ | Bell idempotent in $\mathbb{B}\otimes\mathbb{B}$ |
| $\tilde H_{\Psi,\mathrm{pos}}$, $\tilde Q_p$ | positive part and unitary part of an instrument |

## Further Reading

For the core: `quantum-physics-in-biquaternionic-form`, `the-klein-gordon-equation-in-biquaternionic-form`, `the-dirac-equation-in-biquaternionic-form`, `the-proca-equation-massive-spin-1-in-biquaternionic-form`. For the traps: `antilinear-structure-and-the-two-kinds-of-mass-in-biquaternionic-form`, `the-gordon-decomposition-of-the-dirac-current-in-biquaternionic-form`, `the-multi-qubit-boundary-what-b-otimes-b-would-require`. For the informational block: `the-relativistic-qubit-in-biquaternionic-form` and `the-bell-basis-as-the-idempotent-basis-of-b-otimes-b`.
