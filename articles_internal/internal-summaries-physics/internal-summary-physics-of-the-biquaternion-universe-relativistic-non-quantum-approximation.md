# __Internal Summary of the Biquaternion Universe Relativistic Non Quantum Approximation__

**Two articles left the category, 2026-11-27.** *Stress–Energy, Conservation Laws and the Field Action* and *Hamiltonian Field Theory* are not non-quantum limits: they are the general statements about the one action, and they now sit in *Biquaternion Universe Action* — the first in *From the Action to the Field Equation*, after Noether, and the second at the close of *The Lagrangian*. The map below keeps them, because their content belongs to this file's argument about the limit's classical end, and the category now counts twenty-eight articles. Section §*Generalities* of the menu says the same in one sentence.


## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Relativistic Non Quantum Approximation*, thirty articles. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It takes the relativistic quantum equations and removes $\frac{1}{2\pi}$. The result is classical relativistic mechanics, classical field theory and the classical spinning particle, all in the algebra. The method is one and the same in every article: write the field in polar form, let the amplitude vary slowly, collect the leading order.

**What the limit is, exactly.** It is a limit on the gradients of the amplitude, not a limit on $\frac{1}{2\pi}$:

$$
\frac{|\vec\nabla_\Phi\ln A|}{2\pi\nu_\Phi}\sim\varepsilon_{\mathrm{ad}},\qquad
\frac{1}{4\pi^{2}\nu_\Phi^{2}}\Bigl|\frac{\Delta_\Phi A}{A}\Bigr|\sim\varepsilon_{\mathrm{ad}}^{2}.
$$

The first inequality drops the quantum term from the momentum; the second drops the quantum potential from the Hamilton–Jacobi equation. Both are needed, and the corpus states them separately each time.

**The six menu subsections.**

| Subsection | Settles |
|---|---|
| Generalities | the category's placement as Case $2$ of the lattice, the corner as the display's tree value with the ledger that does not move, and why the cut falls on the amplitude's gradient rather than on $\frac{1}{2\pi}$; then the relativistic particle, the Dirac wave's limit, the light cone, the null momentum |
| Spin 0 origin | central forces, the central scalar field, the Klein–Gordon limits |
| Spin $\tfrac12$ origin | Thomas precession, the Bargmann–Michel–Telegdi equation, the Dirac limits |
| Spin 1 origin | the Proca limits |
| Focus on informational aspects | causality as an information barrier, relational time from the sector exchange |

**The one-sentence version.** Remove $\frac{1}{2\pi}$ from the polar form and the algebra returns the classical world.

## 1. Generalities

**The worldline and the interval.**

$$
\tilde R_\Phi(\lambda)=ir'_t(\lambda)e_t+r_x(\lambda)\vec e_x+r_y(\lambda)\vec e_y+r_z(\lambda)\vec e_z,
$$

$$
\boxed{\;c^{2}d\tau^{2}=-\langle d\tilde R_\Phi\rangle_{\natural}
=c^{2}d{r'_t}^{2}-\bigl(dr_x^{2}+dr_y^{2}+dr_z^{2}\bigr)\;}
$$

$$
\text{timelike: }N<0,\qquad \text{null: }N=0,\qquad \text{spacelike: }N>0 .
$$

**The four-velocity and the rapidity.**

$$
\boxed{\;\tilde V_\Phi=\frac{d\tilde R_\Phi}{d\tau}=\gamma\bigl(ic\,e_t+\vec v\bigr)\;}
$$

$$
\langle\tilde V_\Phi\rangle_{\natural}=\gamma^{2}\bigl(-c^{2}+\vec v^{2}\bigr)=-c^{2},
$$

$$
v=c\tanh\theta_{\mathrm{rpd}},\qquad \gamma=\cosh\theta_{\mathrm{rpd}},\qquad \gamma v=c\sinh\theta_{\mathrm{rpd}} .
$$

**The non-trivial claim.** The unit-norm condition on the four-velocity is the statement $\gamma^{2}(1-v^{2}/c^{2})=1$, and it is *one* equation. The rapidity is the logarithm of the two eigenvalues of the velocity, so the additive parameter of the boost is spectral.

**The particle's momentum and mass.**

$$
\tilde P_\Phi=m\tilde V_\Phi=i\frac{E}{c}e_t+\vec p,\qquad
\boxed{\;m^{2}c^{2}=-\langle\tilde P_\Phi\rangle_{\natural}\;}
$$

$$
\tilde P_\Phi=2i\frac{E}{c}\tilde\Pi_{\mathrm{id}}(-\vec u),\qquad \tilde\Pi_{\mathrm{id}}(\vec u)=\tfrac12(e_t+i\vec u).
$$

**The non-trivial claim.** The mass is the norm, and the norm of a null momentum is zero. For the null case the mass term is not supplied by the cone: the corpus states explicitly what the cone derives (the dispersion relation at $m=0$) and what must be added (the identification of $E$ with a frequency, and therefore $\frac{1}{2\pi}$).

**The action, and the Hamilton–Jacobi equation.**

$$
S=-mc\int\sqrt{-d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}},\qquad
\tilde p\,\tilde\Xi=\bigl(\vec\nabla_\Phi S-i \frac{1}{2\pi}\vec\nabla_\Phi\ln A\bigr)\tilde\Xi,
$$

$$
\boxed{\;\frac{E^{2}}{c^{2}}-|\vec p|^{2}=m^{2}c^{2}\;}
$$

and with minimal coupling,

$$
\boxed{\;\frac{1}{c^{2}}\bigl(\partial_tS+ϙ\digamma_{\mathrm{pot}}\bigr)^{2}-\bigl|\nabla S-ϙ\vec A\bigr|^{2}=m^{2}c^{2}\;}
$$

**The Lorentz force, and where it comes from.** Differentiating the Hamilton–Jacobi equation along the trajectory:

$$
\frac{d\vec\pi}{dt}=ϙ\bigl(\vec E+\vec v\times\vec B\bigr),\qquad
\vec E=-\vec\nabla_\Phi\digamma_{\mathrm{pot}}-\partial_t\vec A,\qquad \vec B=\vec\nabla_\Phi\times\vec A .
$$

**The non-trivial claim.** The Lorentz force is a consequence of the Hamilton–Jacobi equation for a charged particle, not an independent postulate. The two invariants of the field, $\vec E^{2}-\vec B^{2}$ and $\vec E\!\cdot\!\vec B$, are the real and imaginary parts of the field norm:

$$
\sum_{{\imath},{\jmath}}F_{{\imath}{\jmath}}F_{{\imath}{\jmath}}=2{\imath}\,\mathrm{Re}\langle\tilde F\rangle_{\natural}.
$$

**Stress–energy and the field action.**

$$
S[\tilde\Xi]=\int\mathcal L\,d^{4}r,\qquad d^{4}r=c\,dr'_t\,dr_x\,dr_y\,dr_z,\qquad \sum_{\imath}\partial_{\imath} T_{{\imath}{\jmath}}=0,
$$

$$
\boxed{\;\mathcal L_\xi=-\tfrac12\sum_{\imath}\partial_{\imath}\tilde\Xi\,\partial_{\imath}\tilde\Xi^{\natural}-2\pi^{2}\nu_m^{2}\tilde\Xi\tilde\Xi^{\natural}\;}
$$

**The non-trivial claim.** The Lagrangian is real because the two terms are self-conjugate; the Euler–Lagrange equation it produces is the Klein–Gordon equation with the sign that matches the boxed d'Alembertian. The corpus records the sign conventions in one table because they are the commonest source of error.

**Hamiltonian field theory.** The canonical momenta are the derivatives of the Lagrangian with respect to the time derivative of the field; the Hamiltonian is the Legendre transform; the Poisson bracket of two fields is the antisymmetric form on the material sector. The energy density is the $T_{tt}$ component.

**The members without a block.** The generalities of the non-quantum limit: mechanics read off the Dirac wave, the light cone as the zero-divisor cone, and the null four-momentum: `relativistic-mechanics-from-the-dirac-wave`, `the-light-cone-as-the-biquaternion-zero-divisor-cone`, `the-null-four-momentum`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-relativistic-particle-in-biquaternionic-form.md`, `articles_physics/relativistic-mechanics-from-the-dirac-wave-the-non-quantum-limit-in-biquaternionic-form.md`, `articles_physics/stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form.md`, `articles_physics/hamiltonian-field-theory-in-biquaternionic-form.md`, `articles_physics/the-non-quantum-limit-of-the-biquaternion-model.md`, `articles_physics/the-null-four-momentum-what-the-cone-derives-and-what-must-be-added.md`.

## 2. Spin Zero Origin

**The central force problem.** A central potential preserves the orbital angular momentum

$$
\tilde L_{\mathrm{orb},i}=\varepsilon_{ijk}r_jp_k\,e_t,
$$

and the orbit lies in a plane. In the algebra the plane is a two-dimensional subalgebra spanned by two vectors, and the conserved element is the bivector of the plane.

**The central scalar field.** The scalar field of the centre obeys the Klein–Gordon equation with a central source; its static solution is the Coulomb potential, and the constant is fixed by the flux through a sphere. The non-trivial statement is that the scalar field of the centre is *not* the electrostatic potential: the potential is the temporal component of a material-sector four-vector, and the centre is a different subspace.

**The Klein–Gordon limits.** The non-quantum limit of the polar Klein–Gordon equation gives

$$
\frac{1}{2m}\langle\vec\nabla_\Phi S\rangle_{\natural}=E-V
\quad\text{relativistically:}\quad
\frac{(\partial_tS)^{2}}{c^{2}}-|\nabla S|^{2}=m^{2}c^{2},
$$

and the corpus writes the four variants (plain and coupled, with and without the variational principle) with the same result. The coupled case adds a mass matrix; its diagonalisation is a congruence, so the two mass eigenstates are the two eigenvalues.

**The members without a block.** The scalar sector: the Lagrangian and the central scalar field, the Lagrangian and the Klein–Gordon equation, the coupled Klein–Gordon equation, and its Lagrangian: `the-lagrangian-and-the-central-scalar-field`, `the-lagrangian-and-the-klein-gordon-equation-in-the-non-quantum-limit`, `the-coupled-klein-gordon-equation-in-the-non-quantum-limit`, `the-lagrangian-and-the-coupled-klein-gordon-equation-in-the-non-quantum-limit`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-relativistic-central-force-problem-in-biquaternionic-form.md`, `articles_physics/the-central-scalar-field-classical-dynamics-in-the-biquaternion-centre.md`, `articles_physics/the-klein-gordon-equation-in-the-non-quantum-limit.md`.

## 3. Spin Half Origin

**Thomas precession.** Two successive boosts do not compose to a boost; the missing rotation is the Thomas rotation. The exact rotor formula is

$$
\boxed{\;\tan\frac{\theta_{\mathrm{wgn}}}{2}
=\frac{\sinh^{2}\frac{\theta_{\mathrm{rpd}}}{2}\sin\theta}
{\cosh^{2}\frac{\theta_{\mathrm{rpd}}}{2}+\sinh^{2}\frac{\theta_{\mathrm{rpd}}}{2}\cos\theta}\;}
$$

and the small-acceleration limit gives the standard rate

$$
\vec\omega_T=\frac{1}{c^{2}}\frac{\gamma^{2}}{\gamma+1}\,\vec a\times\vec v .
$$

**The non-trivial claim.** Thomas precession is not a dynamical effect. It is the non-closure of the boost subgroup, and it appears in the algebra as the rotation factor of the product of two boost rotors:

$$
\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}=\tilde U_{\Psi,\mathrm b}\,\tilde u,\qquad \tilde U_{\Psi,\mathrm b}\in\mathbb{B}_{\Psi},\quad \tilde u\in\mathbb{B}_{H}.
$$

**The classical spinning particle.** The Bargmann–Michel–Telegdi equation is

$$
\boxed{\;\frac{dS_{\imath}}{d\tau}=\frac{ϙ}{m}\Bigl[\frac{g}{2}\sum_{\jmath} F_{{\imath}{\jmath}}S_{\jmath}-\Bigl(\frac{g}{2}-1\Bigr)\frac{1}{c^{2}}v_{\imath} B\Bigr],\qquad B=\sum_{\lambda,{\jmath}}S_\lambda F_{\lambda{\jmath}}v_{\jmath}\;}
$$

and in the algebra

$$
\frac{d\tilde S_\Psi}{d\tau}=\frac{ϙ}{m}\Bigl[\frac{g}{2}\mathrm F(\tilde S_\Psi)-\Bigl(\frac{g}{2}-1\Bigr)\frac{1}{c^{2}}\bigl\langle\tilde S_\Psi,\mathrm F(\tilde V_\Phi)\bigr\rangle\tilde V_\Phi\Bigr],
$$

$$
\mathrm F(\tilde V_\Phi):=-\sqrt{\mu}\,P_{\mathbb{B}_\Phi}\bigl(\tilde V_\Phi\tilde F\bigr).
$$

**The non-trivial claims, three of them.** The spin is an element of the *informational* sector and it is transported by a congruence, so the spin precesses without a torque on the orbital motion. The orthogonality $\langle\tilde S_\Psi,\tilde V_\Phi\rangle=\mathrm{Sc}(\tilde S_\Psi\tilde V_\Phi^{\natural})=0$ is preserved by the flow. The value $g=2$ is the value at which the second term vanishes, so the anomalous moment is the coefficient of the only term that the algebra distinguishes.

**The Dirac limits.** The non-quantum limit of the polar Dirac equation gives the same Hamilton–Jacobi equation as the scalar case, plus a spin transport equation:

$$
\tilde\nabla_\Phi\tilde\Xi=\frac{2\pi 1}{h}\Bigl(\frac{\partial_tS_{\tilde\Xi}}{c}e_t+i\nabla S_{\tilde\Xi}\Bigr)\tilde\Xi+O(\varepsilon_{\mathrm{ad}}).
$$

The spin does not enter the trajectory at leading order; it enters at the next order, as the BMT equation above.

**The members without a block.** The Dirac sector: the Lagrangian and the Dirac equation, the Lagrangian and the Pauli equation, the coupled Dirac equation, and the Lagrangian of the coupled Dirac equation: `the-lagrangian-and-the-dirac-equation-in-the-non-quantum-limit`, `the-lagrangian-and-the-pauli-equation`, `the-coupled-dirac-equation-in-the-non-quantum-limit`, `the-lagrangian-and-the-coupled-dirac-equation-in-the-non-quantum-limit`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/thomas-precession-as-a-biquaternion-rotor-effect.md`, `articles_physics/the-classical-spinning-particle-the-bargmann-michel-telegdi-equation-in-biquaternionic-form.md`, `articles_physics/the-dirac-equation-in-the-non-quantum-limit.md`.

## 4. Spin One Origin

**The quadrupole.** The quadrupole tensor is symmetric and traceless, and it is a five-dimensional object:

$$
\mathcal Q_{ij}\in\operatorname{sym}^{2}_{0}(D^{(1)})\cong D^{(2)},\qquad \dim_{\mathbb{C}}\operatorname{sym}^{2}_{0}(D^{(1)})=5,
$$

$$
\Xi=\frac{1}{4\pi\epsilon_0}\Bigl[\frac{ϙ}{r}+\frac{\vec p\!\cdot\!\vec u}{r^{2}}+\frac{1}{2r^{3}}\mathcal Q_{ij}\vec u_i\vec u_j+\cdots\Bigr].
$$

**The non-trivial claim.** The algebra $\mathbb{B}=\mathbb{B}_C\oplus\mathbb{B}_V=D^{(0)}\oplus D^{(1)}$ carries only the monopole and the dipole. The quadrupole is the symmetric traceless square of the vector, and it is therefore the first multipole that the algebra does **not** carry as a subspace. This is the content of `multipole-moments-at-every-order-the-biquaternion-algebra-cannot-index-the-tower`.

**The Proca limits.** The non-quantum limit of the Proca equation gives the massive vector field with the subsidiary condition; the classical field is the Proca field, and the three polarisations are the three components that survive the condition.

**The ceiling, recorded and demoted.** The quadrupole is the symmetric traceless square of the vector, five-dimensional, and it is the first multipole the algebra does not carry as a subspace. The two articles that worked it out, `the-relativistic-quadrupole-in-biquaternionic-form` and `higher-multipoles-and-the-field-strength-decomposition-in-biquaternionic-form`, are demoted to `articles_internal/archives/` and are no longer in the menu.

**The members without a block.** The Proca sector: the Lagrangian and the Proca equation, the coupled Proca equation, and the Lagrangian of the coupled Proca equation: `the-lagrangian-and-the-proca-equation-in-the-non-quantum-limit`, `the-coupled-proca-equation-in-the-non-quantum-limit`, `the-lagrangian-and-the-coupled-proca-equation-in-the-non-quantum-limit`. Each is reachable here; none carries a claim the section states separately, so they are named rather than blocked.

**Source.** `articles_physics/the-proca-equation-in-the-non-quantum-limit.md`.

## 5. Informational Aspects

**Causality as an information barrier.**

$$
\langle\tilde Q_{qp}\rangle_{\natural}=-c^{2}(\delta r'_t)^{2}+|\delta\vec r|^{2},\qquad
p\preceq q\iff \langle\tilde Q_{qp}\rangle_{\natural}\le0\ \text{and}\ \delta r'_t\ge0 .
$$

**The non-trivial claim.** The causal order is the order of the norm cone, and the null cone is the set of elements that are not invertible:

$$
\mathcal Z=\{\tilde Q_1\neq0:\langle\tilde Q_1\rangle_{\natural}=0\}.
$$

A signal that travels on the cone carries a null element, and a null element annihilates something. The corpus reads this as the algebraic form of "the cone is a barrier": no invertible propagation crosses it.

**Relational time from the sector exchange.** The two temporal coefficients form one complex number, and the exchange of sectors is multiplication by $i$:

$$
z=h_t+i\,r'_t,\qquad
\boxed{\;z\mapsto iz=-r'_t+i\,ct\;}
$$

$$
\boxed{\;h_t=|z|\cos\theta_{\mathrm{cen}},\qquad r'_t=|z|\sin\theta_{\mathrm{cen}}\;}
$$

$$
\boxed{\;z\longrightarrow iz\longrightarrow-z\longrightarrow-iz\longrightarrow z\;}
$$

**The non-trivial claim.** The two clocks of the two sectors are the real and imaginary parts of one complex number. A quarter turn of $z$ exchanges the material clock and the informational clock. Relational time is therefore the phase of $z$, and the absolute time of the material sector is its imaginary part. The four steps of the cycle are the four units $e_t$, $ie_t$, $-e_t$, $-ie_t$, and only the first is a "tick".

**Source.** `articles_physics/causality-and-the-light-cone-as-an-information-barrier-in-biquaternionic-form.md`, `articles_physics/relational-time-from-the-sector-exchange-the-material-and-informational-clocks.md`.

## Summary

**The category in six formulas.**

$$
c^{2}d\tau^{2}=-\langle d\tilde R_\Phi\rangle_{\natural},\qquad
\tilde V_\Phi=\gamma(ic\,e_t+\vec v),\qquad
m^{2}c^{2}=-\langle\tilde P_\Phi\rangle_{\natural},
$$

$$
\frac{E^{2}}{c^{2}}-|\vec p|^{2}=m^{2}c^{2},\qquad
\frac{d\vec\pi}{dt}=ϙ(\vec E+\vec v\times\vec B),\qquad
\sum_{\imath}\partial_{\imath} T_{{\imath}{\jmath}}=0 .
$$

**Three results to keep.** The mass is the norm of the four-momentum, and the null case needs $\frac{1}{2\pi}$ added from outside. Thomas precession is the non-closure of the boost subgroup, not a force. The quadrupole is the first multipole the algebra cannot index.

**Two refusals.** The category does not derive the Lorentz force from a minimal-coupling principle; it derives it from the Hamilton–Jacobi equation of a minimally coupled particle. It does not claim that relational time is forced: it states that the algebra supplies the two clocks and one complex number, and that the identification is a reading.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde R_\Phi$, $\tilde V_\Phi$, $\tilde P_\Phi$ | position, four-velocity, four-momentum |
| $\tau$, $\theta_{\mathrm{rpd}}$ | proper time, rapidity |
| $S$ | Hamilton's principal function |
| $T_{{\imath}{\jmath}}$ | stress–energy |
| $\tilde S_\Psi$ | classical spin, informational sector |
| $\mathcal Q_{ij}$ | quadrupole tensor |
| $z=h_t+ir'_t$ | the complex time of the two sectors |

## Further Reading

Core: `the-relativistic-particle-in-biquaternionic-form`, `relativistic-mechanics-from-the-dirac-wave-the-non-quantum-limit-in-biquaternionic-form`, `stress-energy-conservation-laws-and-the-field-action-in-biquaternionic-form`. Traps: `the-null-four-momentum-what-the-cone-derives-and-what-must-be-added`, `multipole-moments-at-every-order-the-biquaternion-algebra-cannot-index-the-tower`, `thomas-precession-as-a-biquaternion-rotor-effect`.
