# __Internal Summary of the Biquaternion Universe Non Relativistic Approximation of Quantum Theory__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Non Relativistic Approximation of Quantum Theory*, eighty articles. It gives the objects, the boxed equations, the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It takes the relativistic theory of the previous category and drops the corrections that vanish at low speed. Two things survive the limit and one thing does not.

| Survives | Does not survive |
|---|---|
| the algebra, the state, the Born weight, the spin generators | the chirality: the two halves merge into one spinor |
| the congruence action, the idempotents, the channels | the mass-shell condition as a norm: it becomes the Schrödinger equation |

**The five menu subsections.**

| Subsection | Settles |
|---|---|
| Generalities | the category's placement as Case $4$ of the lattice, the velocity cut with the loop kept, the ledger that grows with the tower of matched operators, deletion as compression rather than loss, the error smaller than its expansion parameter, the imported coefficient as a fourth failure mode, and the action as an axiom; then the double slit, the quantum–classical divide, the commutation relation as an independent axiom |
| Spin 1 | the generalised Bloch ball, the qutrit obstruction |
| Spin 1/2 | spin, Stern–Gerlach, resonance, Zeeman and Stark, geometric phases, the Majorana representation, spin squeezing, addition of angular momenta, two spin-$\tfrac12$, Wigner–Eckart, anyons |
| Spin 0 | the Schrödinger equation, its polar form, the non-quantum limit, the standard solved problems |
| Focus on informational aspects | entropy, POVMs, contextuality, Bell and CHSH, discord, no-cloning, decoherence, channels, gates, error correction |

**The one-sentence version.** The Schrödinger equation is the statement that the time derivative of the field is a material-sector element acting on it, and every quantum-information fact of one qubit is a statement about the ball.

## 1. Generalities

**The double slit** is the interference of two idempotents: the two paths contribute two elements, and the intensity is the Hermitian pairing of their sum. The pattern is the cross term. The article states that the algebraic content is the same as the Hilbert-space content, and that no path information is available when the two contributions remain coherent.

**The quantum–classical divide** is the boundary of the ball. The pure states are $|\vec s_\Psi|=1$; the classical states are the centre $\vec s_\Psi=0$. Nothing in between is classical, and the corpus refuses the reading of $h\to0$ as the definition of classicality: the limit that produces classical mechanics is the one of the next section, and it is a limit on the *phase gradient*, not on $\frac{1}{2\pi}$.

**The commutation relation is an axiom.** The corpus does not derive

$$
[r_j,p_k]=i \frac{1}{2\pi}\,\delta_{jk}
$$

from the algebra. It states it as an independent axiom, and it records why: the algebra supplies the generators and the products, but the identification of the position with a multiplication operator and of the momentum with a derivative is a further step. The imaginary unit in $i \frac{1}{2\pi}$ is the central one, and it is what makes the commutator anti-Hermitian and the group unitary.

**Source.** `articles_internal/archives/Standard Model Approximations/the-double-slit-experiment-in-biquaternionic-form.md`, `articles_physics/the-quantum-classical-divide-in-the-biquaternion-framework.md`, `articles_physics/the-biquaternion-framework-and-the-canonical-commutation-relation-an-independent-axiom.md`.

## 2. Spin Zero: the Schrödinger Equation

**The equation, and the direction of the generator.**

$$
i \frac{1}{2\pi}\,\frac{\partial}{\partial r'_t}\tilde\Xi=\tilde H_\Psi\tilde\Xi,\qquad \tilde H_\Psi=h_t\,e_t+i\vec h_\Psi\in\mathbb{B}_{\Psi},\qquad \tilde\Xi\in\mathbb{B}.
$$

$$
\frac{\partial}{\partial r'_t}\tilde\Xi=2\pi\bigl(-i\tilde H_\Psi\bigr)\tilde\Xi,\qquad -i\tilde H_\Psi\in\mathbb{B}_{\Phi}.
$$

**The non-trivial claim.** The Hamiltonian is informational and the generator of time translation is material: $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$. The factor $i$ moves the element between the sectors, and this is why the time evolution is a one-parameter family of congruences and not a one-parameter family of multiplications.

The multiplication by $i$ is $\mathbb{C}$-linear and swaps the sectors:

$$
i\,\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi},\qquad i\,\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi}.
$$

**The polar form, and the existence condition.**

$$
\tilde\Xi=\varrho\,e^{i\theta_{\mathrm{pha}}}\,\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r},\qquad
\tilde U_{\Psi,\mathrm b}=\exp\Bigl(i\frac{\theta_{\mathrm{rpd}}}{2}\vec u_{\mathrm b}\Bigr),
$$

$$
\boxed{\;\text{the polar word of }\tilde\Xi\text{ exists}\iff\tilde\Xi\text{ is invertible}\iff N(\tilde\Xi)\neq0\iff\tilde\Xi\text{ is }N\text{-regular}\;}
$$

**The non-trivial claim.** The polar decomposition of a field is the polar decomposition of an element of a division algebra. It fails exactly on the zero-divisor cone. Every Madelung rewriting in the corpus inherits this condition, and the articles that use the polar form declare it.

**The two densities.**

$$
\langle\tilde\Xi\rangle_{\natural}=\varrho^{2}e^{2i\theta_{\mathrm{pha}}},\qquad
\rho_{\mathrm{num}}=2\,\mathrm{Sc}\bigl(\tilde\Xi^{\dagger}\tilde\Xi\bigr)=2\varrho^{2}\cosh\theta_{\mathrm{rpd}} .
$$

**The non-trivial claim.** The counting density and the algebraic density are different functions of the same field: one is $\varrho^{2}\cosh\theta_{\mathrm{rpd}}$, the other is $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$. An agent that normalises with the norm produces a non-conserved probability.

**The non-quantum limit.** The momentum acts as a phase gradient plus a quantum term:

$$
\tilde p\,\tilde\Xi=\Bigl[\vec\nabla_\Phi S-i \frac{1}{2\pi}\,\vec\nabla_\Phi\ln\varrho\Bigr]\tilde\Xi,
$$

and the limit is the pair of conditions

$$
\frac{|h\vec\nabla_\Phi\ln\varrho|}{2\pi |\vec\nabla_\Phi S|}\sim\varepsilon_{\mathrm{ad}},\qquad
\frac{1}{4\pi^{2}\nu_\Phi^{2}}\Bigl|\frac{\Delta_\Phi\varrho}{\varrho}\Bigr|\sim\varepsilon_{\mathrm{ad}},
$$

which give the Hamilton–Jacobi equation and the continuity equation:

$$
\boxed{\;\frac{1}{2m}\langle\vec\nabla_\Phi S\rangle_{\natural}=E-V\;},\qquad
\frac{\partial\varrho^{2}}{\partial t'}+\vec\nabla_\Phi\!\cdot\!\Bigl(\varrho^{2}\frac{\vec\nabla_\Phi S}{m}\Bigr)=0,
$$

$$
\frac{d\vec r}{dt'}=\frac{\vec p}{m},\qquad \frac{d\vec p}{dt'}=-\vec\nabla_\Phi V,\qquad
\varrho(x)=\frac{C}{\sqrt{|p(x)|}} .
$$

**The non-trivial claim.** The classical limit is a limit on the *gradient of the phase*, not on $\frac{1}{2\pi}$. The amplitude equation survives as the continuity equation, with the correct $1/\sqrt{p}$ focusing factor. The corpus keeps the quantum potential in the exact equation and drops it only under these two inequalities.

**The kinetic momentum, and the bracket that does not close.**

$$
\pi_k=p_k-ϙA_k,\qquad
[\pi_j,\pi_k]=i \frac{1}{2\pi}\,ϙ\,\varepsilon_{jk l}B_l .
$$

$$
\vec L_{\mathrm{kin}}=\vec L_{\mathrm{orb}}-ϙ\,\vec r\times\vec A,\qquad
\tilde L_{\mathrm{kin},z}=\tilde L_{\mathrm{orb},z}-\frac{ϙB}{2}\bigl(r_x^{2}+r_y^{2}\bigr)e_t .
$$

**The non-trivial claim.** The kinetic momenta do not commute, so the bracket of the kinetic momenta is not the canonical bracket, and the kinetic angular momentum is not the generator of rotations. The defect is proportional to $B$ and it is the origin of the Landau degeneracy.

**The standard problems.** Free packets spread with the width $\sigma(r'_t)$; the harmonic oscillator has the equally spaced spectrum and the coherent states are the orbits of the group; one-dimensional scattering gives the step, the barrier and the well; the unstable state is a pole in the lower half plane with a complex energy $E_0-i\Gamma/2$; the Coulomb problem is solved by the Duru–Kleinert transformation and gives the hydrogen spectrum; Rutherford scattering follows from the Coulomb propagator; the Landau levels follow from the non-closing bracket.

**The zero divisors as a physical locus.** The corpus devotes an article to the set $N(\tilde\Xi)=0$: it is where the polar form fails, where the density $\varrho$ is not defined, and where the algebraic description of a physical field degenerates. It is the same cone that the material sector calls the light cone.

**The members without a block.** The Schrödinger article in its forms and its solvable problems: the Lagrangian, the polar, the path-integral, the Fourier, the momentum-space, the coupled and the non-quantum-limit versions, then the free particle, the oscillator, the barrier, the decaying state, the Coulomb route, the hydrogen atom, Rutherford and the Landau levels, with the one-equation survey last: `the-lagrangian-and-the-schrodinger-equation`, `the-lagrangian-and-the-schrodinger-equation-in-polar-variables`, `the-path-integral-and-the-schrodinger-equation-in-biquaternionic-form`, `the-path-integral-and-the-schrodinger-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-schrodinger-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-schrodinger-equation-in-momentum-space`, `the-lagrangian-and-the-schrodinger-equation-in-the-non-quantum-limit`, `the-coupled-schrodinger-equation-in-biquaternionic-form`, `the-coupled-schrodinger-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-schrodinger-equation`, `the-lagrangian-and-the-coupled-schrodinger-equation-in-polar-variables`, `the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-form`, `the-path-integral-and-the-coupled-schrodinger-equation-in-biquaternionic-polar-variables`, `the-fourier-transform-and-the-coupled-schrodinger-equation-in-biquaternionic-form`, `the-fourier-transform-and-the-coupled-schrodinger-equation-in-biquaternionic-polar-variables`, `the-lagrangian-and-the-coupled-schrodinger-equation-in-momentum-space`, `the-coupled-schrodinger-equation-in-the-non-quantum-limit`, `the-lagrangian-and-the-coupled-schrodinger-equation-in-the-non-quantum-limit`, `the-free-particle-and-wave-packets-in-biquaternionic-form`, `the-harmonic-oscillator-in-biquaternionic-form`, `one-dimensional-scattering-in-biquaternionic-form`, `the-unstable-state-and-the-complex-energy-pole-in-biquaternionic-form`, `the-coulomb-path-integral-and-the-duru-kleinert-transformation-in-biquaternionic-form`, `the-hydrogen-atom-in-biquaternionic-form-the-non-relativistic-case`, `coulomb-scattering-and-rutherfords-formula-in-biquaternionic-form`, `landau-levels-in-biquaternionic-form`, `the-schrodinger-object-every-article-on-one-equation`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-schrodinger-equation-in-biquaternionic-form.md`, `articles_physics/the-schrodinger-equation-in-biquaternionic-polar-variables.md`, `articles_physics/the-schrodinger-equation-in-the-non-quantum-limit.md`, `articles_physics/the-kinetic-momentum-a-bracket-that-does-not-close.md`, `articles_internal/archives/Standard Model Approximations/zero-divisors-as-a-physical-locus-in-biquaternionic-form.md`.

## 3. Spin One Half

**The one-qubit formalism.** The state is the idempotent, the observable is Hermitian, the weight is the pairing:

$$
\langle\tilde H_\Psi\rangle_{\tilde\Pi_{\mathrm{id}}}=\frac{\langle\tilde\Pi_{\mathrm{id}},\tilde H_\Psi\rangle_{*}}{\langle\tilde\Pi_{\mathrm{id}},e_t\rangle_{*}}=2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id}}\tilde H_\Psi^{*}\bigr).
$$

**Stern–Gerlach.** The beam splitter is the pair of idempotents along the field axis; the two beams have intensities $p_\pm$ and the post-measurement states are the two idempotents. Nothing else is needed.

**Precession and resonance.** The evolution is the congruence by $\exp(-2\pi i\tilde H_\Psi t')$:

$$
\tilde Q(t')=\exp\Bigl(-i2\pi \tilde H_\Psi t'\Bigr)
=\exp\Bigl(-i2\pi h_t t'\Bigr)\bigl(\cos\theta\,e_t+\sin\theta\,\vec u_\Psi\bigr),\qquad
\theta=2\pi |\vec h_\Psi|\,t'.
$$

Rabi oscillations are the same formula with a time-dependent $\vec h_\Psi$; the resonance condition is the equality of the Larmor frequency and the drive frequency.

**Zeeman and Stark.** The Zeeman term is a linear shift in $\vec h_\Psi$ along the field; the Stark term is the same with the electric field, and the quadratic part is the induced dipole.

**Geometric phases.**

$$
|\tilde\Xi(r'_t)\rangle=\exp(i\theta_{\mathrm{ber}})\exp(-i\theta_{\mathrm{dyn}})|n(R(r'_t))\rangle,\qquad
\gamma_n=i\int_{\mathcal{C}}\langle n|\nabla_R n\rangle\!\cdot\!dR,
$$

$$
\tilde H_\Psi(\vec R)=\tfrac12 i\vec R=\tfrac12 i\bigl(R_1\vec e_x+R_2\vec e_y+R_3\vec e_z\bigr),
\qquad
\tilde H_\Psi=\tfrac{R}{2}\tilde\Pi_{\mathrm{id},1}(\vec u_R)-\tfrac{R}{2}\tilde\Pi_{\mathrm{id},2}(\vec u_R).
$$

**The non-trivial claim.** The Berry connection vanishes identically on the idempotent:

$$
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id}}\,\partial_{\imath}\tilde\Pi_{\mathrm{id}}\bigr)=0\qquad\text{for every parameter,}
$$

so the geometric phase is carried by the *frame* and not by the state. The parameter space of the two-level Hamiltonian is a two-sphere, and the phase is the solid angle.

**The Majorana representation.** The spinor is a polynomial in one complex variable, and its roots are the star points:

$$
P_{\mathrm{sp}}(z)=\sum_{s_z=-s}^{s}(-1)^{s-s_z}\binom{2s}{s+s_z}^{1/2}c_m\,z^{s+s_z},
$$

$$
P_{\mathrm{sp}}(z)=c_{1/2}z-c_{-1/2}=\tilde\Xi_1z-\tilde\Xi_2,\qquad
\varkappa_{\mathrm{stg}}=\frac{\tilde\Xi_2}{\tilde\Xi_1}=\tan\frac{\theta}{2}e^{i\theta_{\mathrm{azm}}},
$$

$$
\boxed{\;\tilde\Pi_{\mathrm{id},1}(\vec u_x)=\frac{\tilde\Xi\tilde\Xi^{\dagger}}{2\,\mathrm{Sc}(\tilde\Xi^{\dagger}\tilde\Xi)}\;}
$$

**The non-trivial claim.** The Majorana polynomial is the spinor in the stereographic chart, and the Möbius action of $SU(2)$ on the spinor is the Möbius action on the root. One root for one qubit; $2s$ roots for spin $s$.

**Squeezing.** Spin squeezing needs a non-linear Hamiltonian. The corpus proves that the biquaternion algebra supplies only the linear (spin-$\tfrac12$) and the adjoint (spin-1) carriers, so squeezing of a single spin is expressed with a quadratic term in the generators, and *Squeezing Beyond the Biquaternion Algebra* states the exact point where an extra structure is required.

**The members without a block.** Three exercises on measurement and six effects: `exercise-measuring-spin-along-an-arbitrary-direction`, `exercise-spin-precession-in-a-magnetic-field`, `exercise-successive-measurements-of-spin`, `the-zeeman-and-stark-effects-in-biquaternionic-form`, `exercise-two-spins-in-the-singlet-state`, `geometric-phases-of-non-relativistic-spin-in-biquaternionic-form`, `the-aharonov-casher-effect-in-biquaternionic-form`, `the-spin-half-path-integral-in-biquaternionic-form`, `spin-squeezing-and-the-tavis-cummings-model-in-biquaternionic-form`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/spin-1-2-quantum-physics-in-biquaternionic-form.md`, `articles_physics/the-stern-gerlach-experiment-in-biquaternionic-form.md`, `articles_physics/magnetic-resonance-and-rabi-oscillations-in-biquaternionic-form.md`, `articles_physics/the-berry-phase-and-geometric-phases-in-biquaternionic-form.md`, `articles_physics/the-majorana-representation-in-biquaternionic-form.md`, `articles_physics/squeezing-beyond-the-biquaternion-algebra.md`.

## 4. Spin One, and the Two-Spin Coupling

**The filing.** The Clebsch–Gordan material, the Wigner–Eckart theorem and the two-spin-half article are filed in the menu's *Spin 1/2* band, because each is a statement about two copies of that carrier; the generalised Bloch ball and the qutrit obstruction are filed in the *Spin 1* band. This section keeps the five together because they are one chain: the generators of §3, doubled, then read on the triplet.

**The generators and their ladder operators.**

$$
\tilde S_{\Psi,k}=\frac{1}{4\pi}i\vec e_k,\qquad
\tilde S_{\Psi,\pm}=\frac{1}{4\pi}\bigl(i\vec e_x\mp\vec e_y\bigr),
$$

$$
\tilde S_{\Psi,\pm}^{2}=0,\qquad \langle\tilde S_{\Psi,\pm}\rangle_{\natural}=0,\qquad \tilde S_\Psi^{2}=\tfrac34\frac{1}{4\pi^{2}}e_t .
$$

**The non-trivial claim.** The ladder operators are nilpotent and null. They are not observables and they have no norm; they are the two null directions of the spin algebra. This is why the raising and lowering cannot be read as physical transitions without a state to act on.

**Addition of angular momenta.** The total generators close on the same table:

$$
[\tilde S_{\Psi,\mathrm{tot},i},\tilde S_{\Psi,\mathrm{tot},j}]=i \frac{1}{2\pi}\,\epsilon_{ijk}\tilde S_{\Psi,\mathrm{tot},k},
$$

$$
\tilde S_{\Psi,\mathrm{tot},\pm}|s_{\mathrm{tot}},s_{\mathrm{tot},z}\rangle
=\frac{1}{2\pi}\sqrt{(s_{\mathrm{tot}}\mp s_{\mathrm{tot},z})(s_{\mathrm{tot}}\pm s_{\mathrm{tot},z}+1)}\;|s_{\mathrm{tot}},s_{\mathrm{tot},z}\pm1\rangle .
$$

The Clebsch–Gordan coefficients of two spin-$\tfrac12$ are the entries of the two-spin basis change; the singlet is

$$
|\mathrm{singlet}\rangle=\frac{1}{\sqrt2}\bigl(|\!\uparrow\downarrow\rangle-|\!\downarrow\uparrow\rangle\bigr).
$$

**The generalised Bloch ball for spin 1.**

$$
\tilde F_k=\tilde S_{\Psi,k}^{(1)}+\tilde S_{\Psi,k}^{(2)}
=\frac{1}{4\pi}\bigl(i\vec e_k\otimes e_t+e_t\otimes i\vec e_k\bigr),
$$

$$
[F_i,F_j]=i \frac{1}{2\pi}\,\epsilon_{ijk}F_k,\qquad F_1^{2}+F_2^{2}+F_3^{2}=2\frac{1}{4\pi^{2}}I_3 .
$$

**The qutrit obstruction, and it is the sharpest statement of the category.**

$$
\boxed{\;M\cong V^{\oplus k},\qquad \dim_{\mathbb{C}}M=2k\;}
$$

Every left module of $\mathbb{B}$ has even complex dimension. A three-level system has dimension three, so it is not a module, and the algebra cannot carry it. The attempt fails concretely:

$$
\boxed{\;J_+\neq0,\qquad J_+^{2}\neq0,\qquad J_+^{3}=0\;}
$$

in a three-dimensional module, while in $\mathbb{B}$ every ladder operator squares to zero. The corpus also proves that the derivations are not multiplications: the adjoint action is an inner derivation, and a three-dimensional irreducible representation would need an outer one.

**The members without a block.** One article extends the section to the condensate: `spin-1-condensates-and-the-spinor-order-parameter-in-biquaternionic-form`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/addition-of-angular-momenta-and-clebsch-gordan-coefficients-in-biquaternionic-form.md`, `articles_internal/archives/Standard Model Approximations/two-spin-half-particles-in-biquaternionic-form.md`, `articles_physics/the-generalized-bloch-ball-for-spin-1-in-the-biquaternion-framework.md`, `articles_physics/the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra.md`, `articles_physics/the-wigner-eckart-theorem-and-tensor-operators-in-biquaternionic-form.md`.

## 5. Informational Aspects

**Entropy, and the norm as its argument.**

$$
\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=\tfrac14\bigl(1-|\vec s_\Psi|^{2}\bigr)e_t,\qquad
\tilde{Ϛ}_\Psi^{2}-\tilde{Ϛ}_\Psi=-\langle\tilde{Ϛ}_\Psi\rangle_{\natural}e_t,
$$

$$
\boxed{\;S(\tilde{Ϛ}_\Psi)=h\Bigl(\frac{1+|\vec s_\Psi|}{2}\Bigr)
=h\Bigl(\frac{1+\sqrt{1-4\langle\tilde{Ϛ}_\Psi\rangle_{\natural}}}{2}\Bigr)\;}
$$

**The non-trivial claim.** The von Neumann entropy is a function of the biquaternion norm alone. Purity is $N=0$ and maximal mixedness is $N=\tfrac14$, which is the opposite of the naive reading: the norm vanishes on the *pure* states. This inversion is the single most quoted identity of the informational block.

**POVMs and the positive cone.** A POVM element is a positive element of the informational sector; the cone is the cone of the Hermitian form. The Born rule extends verbatim, and the measurement boundary is the polar decomposition of the Kraus operator into an effect and a backaction.

**Contextuality and Kochen–Specker.** A non-contextual hidden-variable model would assign values to all idempotents simultaneously; the algebra supplies at most a two-element idempotent frame, and the Kochen–Specker set of the corpus is the minimal one built from the idempotents. The obstruction is the non-distributivity of the lattice of idempotents, not a dimension count.

**Mutually unbiased bases.** Two bases are unbiased when their idempotents pair with weight $\tfrac12$. In $\mathbb{B}$ there are exactly three such bases, because the spin directions that are mutually unbiased are the three coordinate axes; this is the algebraic content of the qubit case of the MUB problem.

**Bell and CHSH.** The correlation function is the pairing of two idempotents; the CHSH bound is $2\sqrt2$ and the algebraic maximum is $4$. The corpus derives Tsirelson's bound from the positivity of the Hermitian form, not from an operator norm.

**Discord.** Discord is the entropy difference between the state and its post-measurement version. In the ball it is a function of the angle between $\vec s_\Psi$ and the measurement axis; it is non-zero exactly when the state is not an idempotent and not a product.

**No cloning.**

$$
\boxed{\;2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id}}(\tilde\Xi)\tilde\Pi_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)
=\Bigl(2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id}}(\tilde\Xi)\tilde\Pi_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr)\Bigr)^{2}
\ \Longrightarrow\ p\in\{0,1\}\;}
$$

**The non-trivial claim.** Cloning would force the overlap to equal its square for every pair of states, hence the overlap to be $0$ or $1$, hence the two states to be orthogonal or equal. The obstruction is algebraic and does not use linearity. The same computation gives the no-deleting and the no-broadcasting statements.

**Decoherence.**

$$
\Xi_{\mathrm{deph},p}(\tilde{Ϛ}_\Psi)=(1-p)\tilde{Ϛ}_\Psi+p\bigl(\tilde\Pi_{\mathrm{id},1}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},1+}\tilde\Pi_{\mathrm{id},2}\tilde{Ϛ}_\Psi\tilde\Pi_{\mathrm{id},2}\bigr),
$$

$$
\boxed{\;\vec s_\Psi\longmapsto\vec s_{\Psi,2}=(1-p)\vec s_\Psi+p(\vec u\!\cdot\!\vec s_\Psi)\vec u\;}
$$

**The non-trivial claim.** Dephasing is a contraction of the ball onto a diameter, and decoherence is *idempotent projection*, not a loss of information about the system: the information moves to the correlations with the environment, which the single-qubit algebra does not carry. The article states this limit explicitly.

**Channels.**

$$
\mathcal E(\tilde U\tilde Q\tilde U^{*})=\tilde U\,\mathcal E(\tilde Q)\,\tilde U^{*},\qquad
\mathcal E_\lambda(\tilde Q)=(1-\lambda)\tilde Q+\lambda\,\mathrm{Sc}(\tilde Q)\,e_t,
$$

$$
\text{multiplicative}\iff\text{Choi rank }1\iff\text{conjugation by a unit}\iff N\ \text{preserved},
$$

$$
r'=|M\vec s_\Psi+\vec t|\le r\ \Longrightarrow\ N'\ge N\ \Longrightarrow\ \text{purity non-increasing}.
$$

**The non-trivial claim.** The reversible channels are exactly the congruences by unit rotors, and they are exactly the operations that preserve the norm. Every other channel increases the norm, and the increase is the entropy production. This is the cleanest statement in the corpus of "the reversible part of quantum mechanics is a group and the rest is not".

**Gates, coding, error correction.** A gate is a unit rotor acting by congruence; a circuit is a product of rotors; superdense coding is the transmission of two classical bits through one idempotent pair; the stabiliser formalism is built on the commuting set of idempotents that the Pauli group supplies. The Shor and Steane codes are written in the same letters.

**The members without a block.** Exercises, channels and protocols: the native qubit, the Holevo bound, three entanglement exercises, the continuous-variable Bell inequality, discord, the exceptional point, biorthogonal quantum mechanics, the reversible–irreversible dichotomy, the covariant qubit channels, the channel exercise, the polar decomposition, superdense coding, gates and error correction: `the-native-qubit-and-the-defining-module-of-the-biquaternion-algebra`, `the-holevo-bound-and-accessible-information-in-biquaternionic-form`, `exercise-the-correlation-function-of-the-bell-states`, `exercise-the-reduced-state-of-an-entangled-subsystem`, `exercise-entanglement-entropy-and-the-partial-trace`, `the-bell-inequality-for-continuous-variables-in-biquaternionic-form`, `exercise-the-chsh-inequality-and-tsirelsons-bound`, `quantum-discord-and-correlations-beyond-entanglement-in-biquaternionic-form`, `exceptional-points-and-the-nilpotent-regime-in-the-biquaternion-spectrum`, `biorthogonal-quantum-mechanics-and-the-biquaternion-spectrum`, `quantum-channels-and-the-reversible-irreversible-dichotomy`, `covariant-qubit-channels`, `exercise-quantum-channels-and-dephasing-in-m`, `the-polar-decomposition-of-a-kraus-operator-effect-backaction-and-the-measurement-boundary`, `superdense-coding-in-biquaternionic-form`, `quantum-gates-and-circuits-in-biquaternionic-form`, `quantum-error-correction-and-the-stabilizer-formalism-in-biquaternionic-form`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/von-neumann-entropy-and-the-biquaternion-norm.md`, `articles_physics/povms-and-the-positive-cone-in-biquaternionic-form.md`, `articles_physics/contextuality-and-the-kochen-specker-theorem-in-biquaternionic-form.md`, `articles_physics/mutually-unbiased-bases-and-the-biquaternion-algebra.md`, `articles_physics/no-cloning-and-the-algebraic-obstruction-in-biquaternionic-form.md`, `articles_physics/decoherence-as-idempotent-projection.md`, `articles_physics/covariant-qubit-channels.md`.

## Summary

**The category in one table.**

| Item | Formula |
|---|---|
| Schrödinger | $i \frac{1}{2\pi}\,\partial_{r'_t}\tilde\Xi=\tilde H_\Psi\tilde\Xi$ |
| generator, in the material sector | $-i\tilde H_\Psi\in\mathbb{B}_{\Phi}$ |
| polar form | $\tilde\Xi=\varrho e^{i\theta_{\mathrm{pha}}}\tilde U_{\Psi,\mathrm b}\tilde u_{\mathrm r}$, exists iff $N\neq0$ |
| classical limit | $\tfrac{1}{2m}\langle\vec\nabla_\Phi S\rangle_{\natural}=E-V$ |
| entropy | $S=h\bigl(\tfrac12(1+\sqrt{1-4\langle\tilde{Ϛ}_\Psi\rangle_{\natural}})\bigr)$ |
| decoherence | $\vec s\mapsto(1-p)\vec s+p(\vec u\!\cdot\!\vec s)\vec u$ |
| reversible channels | congruences by unit rotors, $N$ preserved |
| qutrit | impossible: every module has even complex dimension |

**Four results to keep.** The time-translation generator is material and the Hamiltonian is informational. The polar form exists exactly on the invertible elements. The von Neumann entropy is a function of the norm, and the norm vanishes on the pure states. Spin 1 sits in $\mathbb{B}$ and spin 1 *as a qutrit* does not.

**Three refusals.** The category does not derive the commutation relation; it axiomatises it. It does not define classicality by $h\to0$. It does not claim that decoherence solves the measurement problem; it relocates the information.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde\Xi$ | wave function, an element of $\mathbb{B}$ |
| $\varrho$, $\theta_{\mathrm{pha}}$ | amplitude and phase of the polar form |
| $\theta_{\mathrm{rpd}}$, $\vec u_{\mathrm b}$ | rapidity and axis of the polar boost |
| $\theta_{\mathrm{ber}}$, $\theta_{\mathrm{dyn}}$ | Berry phase, dynamical phase |
| $\varkappa_{\mathrm{stg}}$ | stereographic (Majorana) coordinate |
| $\tilde S_{\Psi,\pm}$ | nilpotent ladder operators |
| $\mathcal E_\lambda$ | mixture-family channel |
| $h(p)$ | binary entropy |

## Further Reading

Core: `the-schrodinger-equation-in-biquaternionic-form`, `the-schrodinger-equation-in-biquaternionic-polar-variables`, `spin-1-2-quantum-physics-in-biquaternionic-form`, `von-neumann-entropy-and-the-biquaternion-norm`. Traps: `the-kinetic-momentum-a-bracket-that-does-not-close`, `the-qutrit-problem-three-level-systems-outside-the-biquaternion-algebra`, `decoherence-as-idempotent-projection`.
