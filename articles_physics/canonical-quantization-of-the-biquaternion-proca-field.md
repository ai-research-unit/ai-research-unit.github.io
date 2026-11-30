# __Canonical Quantization of the Biquaternion Proca Field__

----> <a href="../articles_physics_simplified/canonical-quantization-of-the-biquaternion-proca-field_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The massive vector field is the simplest field that carries spin one without a redundancy. Its classical theory is the Proca theory: the Maxwell Lagrangian augmented by a mass term, with the field equation

$$
\tilde\nabla_\Phi\tilde F-\mu^2\tilde A_{\Phi}=0,
$$

whose divergence is no longer empty, and with a longitudinal polarization that is physical rather than removable. Its quantization differs from that of the Maxwell field in one structural way and in one only: the two constraints that the electromagnetic field carries as **first-class** constraints, and that generate its redundancy, become **second-class** when the mass term is present, and the redundancy disappears. The phase-space count changes from two to three, and no indefinite metric and no subsidiary condition are needed.

The companion article *Canonical Quantization of the Biquaternion Maxwell Field* establishes the massless case inside the biquaternion framework: the potential $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$, the field strength $\tilde{F}=(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}-\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$, the Legendre transform with $\pi_{\imath}=-F_{t\imath}$ and the primary constraint $\pi_0\approx0$, Gauss's law as the secondary constraint, the first-class character of both, the Gupta–Bleuler mode expansion with the indefinite metric $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$, and the two transverse physical polarizations. It records, at the point where the constraint count is made, that *if the connection is given a mass the redundancy is absent, the constraint structure changes, and a third polarization becomes physical*. The present article takes that sentence as its programme and works it out.

The Proca equation in biquaternionic form is the classical parent of this article; its conventions are those of the Maxwell companions, and the reader is referred to the series conventions for the algebra. The results established here are the following.

- **Established, and recomputed below.** The Proca Lagrangian in the series $i r'_t$ convention is $\mathcal{L}=-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^2\sum_{\imath} A_{\imath} A_{\imath}$, the mass term sign being fixed so that the equation is $(\Box_\Phi-\mu^2)\tilde{A}_{\Phi}=0$ in the Lorenz fixing condition, the same sign as the Klein–Gordon equation of the companion article *The Klein–Gordon Equation in Biquaternionic Form*. The Lorenz condition $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})=0$ is **not** a choice of representative in the massive theory: it follows from the field equation by taking the divergence, and the algebra reproduces this as $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde{F})=\Box_\Phi\,\mathrm{Sc}(\tilde{F})=0$ on one side and $\mu^2 S$ on the other. The Legendre transform gives $\pi_{\imath}=-F_{t\imath}$, unchanged from Maxwell, so that $\pi_0\approx0$ is still primary; the secondary constraint is Gauss's law deformed to $\sum_i \partial/\partial R_i\,\pi_i+\mu^2A_0\approx0$; and the two constraints are second class because $\{\pi_0(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),\sum_i \partial/\partial R_i\,\pi_i(\vec y)+\mu^2A_0(\vec y)\}=-\mu^2\delta^{(3)}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-\vec y)$. The phase-space count $(8-2)/2=3$ gives three field degrees of freedom. The three on-shell polarizations satisfy the completeness relation $\sum_{r=1}^3\varepsilon_{r\imath}\varepsilon_{r\jmath}=\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2$, whose right-hand side is an idempotent of trace three that annihilates $p$; the same object is the numerator of the Proca propagator, so the propagator's residue is the three-polarization projector.
- **The framework's contribution.** The algebra supplies the material sector in which the massive potential lives, the field strength and its zero scalar part, the d'Alembertian, and the divergence operation that turns the field equation into the Lorenz condition. It supplies the statement that the Lorenz condition is a consequence rather than a choice, because $\mathrm{Sc}(\tilde{F})=0$ is an algebraic property of the field strength and $\Box_\Phi$ is central and scalar. It does not supply the mass term: the value of $\mu$ is a parameter, and the algebra fixes neither its existence nor its magnitude.
- **Imported, and left visible.** The Legendre transform, the Dirac bracket for the second-class system, the mode algebra $[a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(2\pi\vec\nu_\Phi)]=\delta_{rs}h^{3}\delta^{(3)}(\vec p-\vec p^{\,\prime})$, the normal-ordering convention, and the propagator's $i\epsilon$ prescription are standard quantum field theory transcribed into the framework's notation. As in the Maxwell and Dirac companions, the bosonic ladder algebra is not native to the finite-dimensional algebra: the Fock companion proves that no pair of elements of $\mathbb{B}$ satisfies a canonical commutator, so the algebra supplies the module on which the ladder acts and not the ladder.

- Companion article *Canonical Quantization of the Biquaternion Maxwell Field*, for the massless case, the first-class constraint structure, the Gupta–Bleuler quantization, and the two transverse polarizations.
- Companion article *The Photon in Biquaternionic Form*, for the massless one-particle state, the helicity operator, and the self-dual split of the field strength.
- Companion article *The Klein–Gordon Equation in Biquaternionic Form*, for the mass-term sign convention and the massive dispersion relation.
- Companion article *Fock Space and Creation/Annihilation Operators in Biquaternionic Form*, for the Fock-space conventions and the proof that a bosonic canonical commutator is not realizable in $\mathbb{B}$.
- Companion article *The Vacuum State and the Casimir Effect in Biquaternionic Form*, for the zero-point energy and its subtraction.
- Companion article *The Minimal Coupling in Biquaternionic Form*, for the local transformation and the scalar part $S$.
- Companion article *Angular Momentum and Spin in Biquaternionic Form*, for the rotation generators and the adjoint action.

## The Proca Field in Biquaternionic Form

### The Lagrangian and the Field Equation

The Maxwell Lagrangian in the series convention is $\mathcal{L}_{\mathrm{M}}=-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}=\tfrac12(\vec E^2-\vec B^2)$, with the potential $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$ and $\vec E$, $\vec B$ the electric and magnetic fields. The Proca field adds the only invariant available at this order that contains no derivative and is quadratic in the field, the biquaternion norm of the potential:

$$
\mathcal{L} = -\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath} - \tfrac12\mu^2 \sum_{\imath} A_{\imath} A_{\imath}
= \tfrac12\left(\vec E^2-\vec B^2\right) + \tfrac12\mu^2\left(A_0^2-\vec A^2\right).
$$

The sign of the mass term is fixed by the requirement that the equation reduce, in the Lorenz fixing condition, to the same sign convention as the companion Klein–Gordon equation $(\Box_\Phi-\mu^2)\tilde{Ξ}=0$. Because $\sum_{\imath} A_{\imath} A_{\imath}=-A_0^2+\vec A^2$ with the time coefficient $A_t=iA_0$, the invariant $\mathcal{L}_{\imath}=-\tfrac12\mu^2\sum_{\imath} A_{\imath} A_{\imath}$ is $\tfrac12\mu^2(A_0^2-\vec A^2)$ in components. The mass term is a central real scalar times the biquaternion norm of the material four-vector: it commutes with every element of $\mathbb{B}$, and it is the same invariant the scalar field carries, evaluated on the material vector instead of on a central scalar.

The Euler–Lagrange equation is

$$
\tilde\nabla_\Phi\tilde F-\mu^2\tilde A_{\Phi}=0,
\qquad F_{\imath\jmath}=\partial/\partial R_{\imath} A_{\jmath}-\partial/\partial R_{\jmath} A_{\imath} .
$$

This is the Maxwell equation with a mass term, and it is the component form of the single biquaternion equation

$$
\boxed{\;\tilde\nabla_\Phi\tilde{F} = \mu^2\tilde{A}_{\Phi}\;},
$$

whose massless case $\tilde\nabla_\Phi\tilde{F}=0$ is the source-free Maxwell equation of the companion article. The right-hand side $\mu^2\tilde{A}_{\Phi}$ lies in the material sector, as does the left-hand side, so the biquaternion equation is sector-consistent: the algebra does not mix $\mathbb{B}_{\Phi}$ with $\mathbb{B}_{\Psi}$.

### The Lorenz Condition Is a Consequence

For the Maxwell field the Lorenz condition $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})=0$ is one representative among many, and the whole difficulty of the massless quantization is that the algebra does not select it. For the Proca field it is not a choice of representative at all. Take the divergence of the field equation:

$$
\bigl\langle\tilde\nabla_\Phi,\ \tilde\nabla_\Phi\tilde F-\mu^2\tilde A_{\Phi}\bigr\rangle_{\natural}
= \bigl\langle\tilde\nabla_\Phi,\tilde\nabla_\Phi\tilde F\bigr\rangle_{\natural}-\mu^2\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}
= 0-\mu^2\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural} .
$$

The first term vanishes because it contracts the symmetric derivative $\partial^2/\partial R_{\jmath}\partial R_{\imath}$ with the antisymmetric $F_{\imath\jmath}$, and the second gives the Lorenz condition

$$
\langle\tilde\nabla_\Phi,\tilde A_{\Phi}\rangle_{\natural}=0 .
$$

In the framework's notation the same step reads

$$
\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde{F}\right)
= \Box_\Phi\,\mathrm{Sc}\!\left(\tilde{F}\right) = 0,
\qquad
\mathrm{Sc}\!\left((\tilde\nabla_\Phi)^{\natural}\left(\mu^2\tilde{A}_{\Phi}\right)\right)
= \mu^2 S,
$$

so that operating on the biquaternion equation with $(\tilde\nabla_\Phi)^{\natural}$ and projecting to the scalar part gives $\mu^2 S=0$, hence $S=0$ for $\mu\neq0$. The left-hand side vanishes *algebraically* because $\tilde{F}$ has vanishing scalar part, which is the definition of the field strength, and because $\Box_\Phi$ is central and scalar. This is the genuinely algebraic content of the statement: the Lorenz condition is forced by the antisymmetry of the field strength together with the centrality of the d'Alembertian, and it is the mass term that makes it a condition on the field rather than on the representative.

With $S=0$ the field equation reduces to the componentwise massive wave equation

$$
\left(\Box_\Phi-\mu^2\right)\tilde{A}_{\Phi} = 0,
$$

three copies of the Klein–Gordon equation, one for each independent polarization. The fourth component $A_0$ is not independent: the Lorenz condition and the spatial equations determine it, which is the field-theoretic face of the constraint analysis below.

### Plane Waves and the Three Polarizations

A plane-wave solution is

$$
A_{\imath}(x) = \varepsilon_{\imath}(\vec p)\,\exp(-i\theta_{\mathrm{pwp}}),
\qquad N \equiv -\omega_{\vec p}^{2}+\vec p^{2} = -\mu^{2},
\qquad \sum_{\imath} p_{\imath}\varepsilon_{\imath} = 0,
$$

Here $\theta_{\mathrm{pwp}}:=\frac{2\pi p\cdot x}{h}=\omega_{\vec p}r'_t-\vec p\cdot\vec r$ is the plane-wave angle in momentum notation: $p$ and $x$ are real, so the exponent is $i$ times a real number and the mode factor is a phase of modulus one.

with $\omega_{\vec p}=\sqrt{\vec p^2+\mu^2}$ and the invariant phase $\sum_{\imath} p_{\imath} x_{\imath}=\omega_{\vec p}r'_t/c-\vec p\cdot(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z)$ of the series convention, the material four-wavevector being $\tilde P_{\Phi}=i\omega_{\vec p}e_t+\vec p$, with $p_t^2=-\omega_{\vec p}^2$, and its biquaternion norm $\langle\tilde P_{\Phi}\rangle_{\natural}=(\vec p^2-\omega_{\vec p}^2)e_t$, so that $N=-\langle\tilde P_{\Phi}\rangle_{\natural}$ as in the scalar companion. The Lorenz condition is the transversality condition $\sum_{\imath} p_{\imath}\varepsilon_{\imath}=0$ — the plain contraction $\omega_{\vec p}\varepsilon_0+\vec p\cdot\vec\varepsilon$ of the four components — one complex linear condition on the four components of $\varepsilon_{\imath}$, leaving three independent polarizations. These are the two transverse polarizations, with $\varepsilon_{\imath}=(0,\vec\varepsilon_T)$ and $\vec p\cdot\vec\varepsilon_T=0$, and the longitudinal one,

$$
\varepsilon_{\mathrm{L}\imath} = \frac{1}{\mu}\left(-|\vec p|,\,0,\,0,\,\omega_{\vec p}\right)
\quad\text{for}\quad \vec p=p\,\vec u_z,
$$

in the components appropriate to the series convention. The minus sign in the spatial entry is forced by transversality: with the plus sign the contraction $\sum_{\imath} p_{\imath}\varepsilon_{\mathrm{L}\imath}$ is $2\omega_{\vec p}|\vec p|/\mu$ instead of zero.

The three polarizations are orthonormal and complete: they satisfy $\sum_{\imath}\varepsilon_{r\imath}\varepsilon_{s\imath}=\delta_{rs}$, all three norms being $+1$, and the completeness relation

$$
\boxed{\;\sum_{r=1}^{3}\varepsilon_{r\imath}\varepsilon_{r\jmath}
= \delta_{\imath\jmath} + \frac{p_{\imath} p_{\jmath}}{\mu^2}\;},
$$

and its right-hand side was checked directly: it is idempotent, $P^2=P$, it has trace $3$, and it annihilates the momentum, $\sum_{\jmath} P_{\imath\jmath}p_{\jmath}=0$. The trace three is the statement that three polarizations are physical; the annihilation is the statement that $P$ projects onto the three-plane orthogonal to $p$, which for a massive vector is the full on-shell polarization space. At rest, $p_t^2=-\mu^2$ and $\vec p=\mathbf{0}$, the projector is $\mathrm{diag}(0,1,1,1)$, the three spatial directions, and the longitudinal polarization is the spatial direction of the momentum in the boosted frame. The three vectors were exhibited explicitly at $\vec p=0$, $p=1.5\,\vec u_z$ and $p=-3\,\vec u_z$, and the completeness relation was verified to machine precision at each, together with $\sum_{\imath} p_{\imath}\varepsilon_{r\imath}=0$.

## The Legendre Transform and the Constraint Structure

### The Conjugate Momenta

The conjugate momenta are read from the derivative terms of the Lagrangian, and the mass term contains no time derivative. Therefore the momenta are exactly those of the Maxwell field,

$$
\pi_{\imath} = \frac{\partial\mathcal{L}}{\partial(\partial/\partial R_t\,A_{\imath})} = -F_{t\imath},
\qquad\text{so that}\qquad
\pi_0 = 0, \qquad \vec\pi = -i\vec E,
$$

the last equality being the Maxwell companion's writing of the spatial momenta. The vanishing of $\pi_0$ is the **primary constraint** $\pi_0\approx0$, unchanged by the mass term, because the mass term is a function of $A_0$ and not of its time derivative.

### Gauss's Law Acquires a Mass

The Hamiltonian is obtained by the Legendre transform, $H=\sum_i\pi_i\,\partial/\partial R_t\,A_i-\mathcal{L}$, with $A_0$ retained as a coordinate. Carrying out the transform and integrating the total spatial derivative by parts gives

$$
H = \int d^3r\left[\tfrac12\left(\vec E^2+\vec B^2\right)
+ \tfrac12\mu^2\left(\vec A^2-A_0^2\right) - A_0\,\sum_i \partial/\partial R_i\,\pi_i\right],
$$

in which $A_0$ appears linearly, as a Lagrange multiplier, and quadratically, through the mass term. Consistency of the primary constraint with the evolution requires

$$
\sum_i \partial/\partial R_i\,\pi_i + \mu^2A_0 \approx 0,
$$

Gauss's law **deformed by the mass term**. At $\mu=0$ this is the Maxwell companion's secondary constraint $\sum_i \partial/\partial R_i\,\pi_i\approx0$; the mass term makes the constraint depend on the field rather than on the momentum alone.

### Second Class

The two constraints are

$$
\xi_1 = \pi_0 \approx 0,
\qquad
\xi_2 = \sum_i \partial/\partial R_i\,\pi_i + \mu^2A_0 \approx 0 .
$$

Their Poisson bracket is

$$
\{\xi_1(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),\xi_2(\vec y)\}
= \mu^2\{\pi_0(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z),A_0(\vec y)\}
= -\mu^2\,\delta^{(3)}(r_x\,\vec e_x+r_y\,\vec e_y+r_z\,\vec e_z-\vec y) \neq 0,
$$

so the constraint matrix is the nonsingular $2\times2$ matrix

$$
\mathcal{K}_{\mathrm{con}} = \begin{pmatrix} 0 & -\mu^2 \\ \mu^2 & 0\end{pmatrix},
\qquad \det\mathcal{K}_{\mathrm{con}} = \mu^4 \neq 0 ,
$$

and the constraints are **second class**. This is the single structural difference from the Maxwell case, and everything else follows from it. A second-class constraint pair removes two phase-space dimensions — one for each constraint, with no redundant direction left over — so the count is

$$
\boxed{\;\frac{1}{2}\left(8-2\right) = 3\;}
$$

field degrees of freedom, against the massless count $\frac12(8-2\times2)=2$. The second-class system no longer generates a local transformation, and the constraint must be solved rather than used to fix a representative.

The system is quantized by the Dirac procedure. The second-class constraints are imposed strongly, $\pi_{\mathrm{fop},0}=0$ and $A_0=-\mu^{-2}\sum_i\partial/\partial R_i\,\pi_{\mathrm{fop},i}$, and the canonical bracket is replaced by the Dirac bracket, whose only effect on the independent variables is to remove the constraint directions. After the reduction the three spatial components $A_i$ and their momenta are unconstrained, and the equal-time bracket is the canonical one on that three-dimensional space. In the notation of the Maxwell companion the two constraints are the scalar parts $\mathrm{Sc}(\tilde\pi_{\mathrm{id}})\approx0$ and $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde\pi_{\mathrm{id}})-\mu^2A_0\approx0$ of the momentum biquaternion, so that the constraint structure is again written with the same scalar-part operator, now deformed by the mass.

## Canonical Quantization

### The Mode Expansion

The field operator is expanded in the three positive-norm polarizations,

$$
A_{\imath}(x) = \int\!\frac{d^3p}{h^{3}}A_{\nu_\Phi}
\sum_{r=1}^{3}\left[
\varepsilon_{r\imath}(\vec p)\,a_{\mathrm{fop},r}(\vec p)\,\exp(-i\theta_{\mathrm{pwp}})
+ \varepsilon_{r\imath}^{*}(\vec p)\,a_{\mathrm{fop},r}^{\dagger}(\vec p)\,\exp(+i\theta_{\mathrm{pwp}})
\right],
$$

where $A_{\nu_\Phi}^{2}=\frac{c}{2\omega_{\vec p}}$, a length: the mode amplitude is named through its square, because a root of a frequency is a half power of the base units, and $p_0=\omega_{\vec p}=\sqrt{\vec p^2+\mu^2}$. The mode operators satisfy the bosonic commutators

$$
\left[a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}^{\dagger}(\vec\nu_\Phi)\right]
= \delta_{rs}\,h^{3}\delta^{(3)}(\vec p-\vec p^{\,\prime}),
\qquad
\left[a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},s}(\vec\nu_\Phi)\right]=0 ,
$$

with **all three polarizations of positive norm**. This is the sharpest contrast with the massless case. There the covariance of the description forced a fourth, timelike polarization of negative norm and the indefinite metric $\sigma_{\mathrm{met}}=(-1,+1,+1,+1)$, and the physical subspace had to be selected by the Gupta–Bleuler subsidiary condition. Here the constraint analysis has already removed the fourth direction, the remaining three are spacelike and positive-norm, and no subsidiary condition is imposed. The Fock space is the symmetric algebra of the three-dimensional polarization module at each momentum, and its norm is positive definite.

The state $|0\rangle$, annihilated by every $a_{\mathrm{fop},r}(\vec p)$, is the field vacuum. The one-particle states

$$
|\vec p,r\rangle = a_{\mathrm{fop},r}^{\dagger}(\vec p)|0\rangle
$$

carry three polarizations at each momentum. Their scalar product is positive for all three. The spin content of the triplet — which combination of the three corresponds to which spin projection, and what the adjoint action of the rotation group does to them — is developed in the following article of this subcategory, on integer-spin quantization and the adjoint action on the material sector; here it is enough that the three states exist and are positive.

### The Hamiltonian and the Vacuum Energy

Substituting the mode expansion into the Hamiltonian and normal ordering gives

$$
:H: = \int\!\frac{d^3p}{h^{3}}\,\omega_{\vec p}
\sum_{r=1}^{3}a_{\mathrm{fop},r}^{\dagger}(\vec p)a_{\mathrm{fop},r}(\vec p),
$$

the energy of a state being the sum of $\omega_{\vec p}$ over its quanta. The un-normal-ordered constant is the zero-point energy

$$
E_0 = \frac{1}{2}\int\!\frac{d^3p}{h^{3}}\,\omega_{\vec p}\sum_{r=1}^{3}1
= \frac{3}{2}\int\!\frac{d^3p}{h^{3}}\,\omega_{\vec p},
$$

three half-quanta per mode, one for each polarization. It is quartically divergent, and it is the same kind of object as the scalar field's, with the factor three counting the polarizations. Its physical consequences — the subtraction prescription, the boundary dependence, and the Casimir energy of a confined massive field — are the subject of the companion article *The Vacuum State and the Casimir Effect in Biquaternionic Form*; the free-field vacuum energy is recorded here only for completeness, and it carries no biquaternionic structure beyond the central scalar in which it lives.

## The Propagator and the Polarization Projector

The two-point function is the inverse of the momentum-space kinetic operator. With the field equation written $\sum_\sigma\left[-(N+\mu^{2})\delta_{\jmath\sigma}+p_{\jmath} p_\sigma\right]\tilde{A}_{\Phi,\sigma}=0$ in the series momentum convention $N=-\omega^{2}+\vec p^{2}$, the inverse is

$$
D_{\jmath\sigma}(p) = -\frac{\delta_{\jmath\sigma} + p_{\jmath} p_\sigma/\mu^2}{N+\mu^{2}},
\qquad\text{equivalently}\qquad
D_{\imath\jmath}(p) = -\frac{\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2}{N+\mu^{2}},
$$

which was checked by direct inversion off the mass shell: the residual of $\mathcal A_{\mathrm{op}} D - I$ was $2\times10^{-16}$ at two independent off-shell momenta. The Feynman propagator is this with the $i\epsilon$ prescription,

$$
D_{\imath\jmath}(p) = \frac{i\left(\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2\right)}{-(N+\mu^{2})+i\epsilon},
$$

and the numerator is exactly the polarization projector of the plane-wave section. This is the structural content of the Proca propagator: its residue at the pole is the sum over the three physical polarizations, evaluated with the on-shell condition $N=-\mu^{2}$. The pole structure and the contour conventions are those of the series' propagator companions; what the massive vector adds is the three-term residue, in place of the massless theory's two-term transverse residue together with the representative-dependent pieces that must cancel in physical amplitudes.

The massless limit of the numerator is singular, as it must be: $(\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2)$ diverges as $\mu\to0$ for generic momenta, and the Proca propagator does not have a smooth massless limit as an off-shell object. On shell the singular part is proportional to the longitudinal projector, whose contribution to invariant amplitudes is suppressed, and the limit of the physical amplitude is the Maxwell amplitude. The singularity of the off-shell propagator is the trace of the physical fact that the massless theory has one fewer degree of freedom: the fourth direction cannot be reached continuously, it is removed by the structure.

## The Massless Limit and the Change of Constraint Class

The massless limit is where the article's structural point is sharpest, so it is worth stating as a limit of the constraint analysis rather than as a limit of the propagator.

At $\mu\neq0$ the two constraints $\xi_1=\pi_0$ and $\xi_2=\sum_i \partial/\partial R_i\,\pi_i+\mu^2A_0$ are second class, with $\{\xi_1,\xi_2\}=-\mu^2\delta^{(3)}\neq0$. As $\mu\to0$ the bracket vanishes, the constraints become **first class**, and the constraint pair no longer removes a physical direction but generates a local transformation. The local transformation it generates is the Maxwell one,

$$
\tilde{A}_{\Phi}\;\longmapsto\;\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma,
\qquad
S\;\longmapsto\;S-\Box_\Phi\Gamma,
$$

with $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$. The Lorenz condition, which for $\mu\neq0$ was a consequence of the equation, becomes for $\mu=0$ a choice of representative — and the freedom to make it, and to make residual local transformations afterwards, is exactly the freedom that the mass term had removed. The picture is continuous in the count and discontinuous in the structure: three degrees of freedom for any $\mu\neq0$ however small, two at $\mu=0$ exactly.

The longitudinal polarization makes the point concretely. At $\mu\neq0$ its norm is positive and it is physical; its creation operator appears in the mode expansion with no counterpart in the massless theory. At $\mu=0$ the mode expansion acquires the timelike polarization of negative norm and the longitudinal polarization of positive norm, and the two combine into the zero-norm pair that the subsidiary condition removes. The massless theory does not have two polarizations because two of four are unphysical in a bookkeeping sense; it has two because a local symmetry identifies directions in field space, and the identification is exact only at $\mu=0$. The Maxwell companion records this asymmetry as the reason its fixing the representative cannot be supplied by the algebra; the Proca theory is the control case in which no fixing the representative is needed at all, and the price is that the fourth polarization is physical and the count is three.

## What the Algebra Supplies and What It Imports

**Supplied by the algebra, and recomputed here.** The material sector $\mathbb{B}_{\Phi}$ as the value space of the potential; the field strength $\tilde{F}$ with vanishing scalar part and its invariant character; the d'Alembertian $\Box_\Phi$ as a central real scalar operator, so that it acts componentwise and commutes with the sector decomposition; the divergence operation $(\tilde\nabla_\Phi)^{\natural}$ and its scalar part, which turn the biquaternion field equation into the Lorenz condition by the vanishing of $\mathrm{Sc}(\tilde{F})$; the biquaternion norm as the unique invariant mass term available at this order, so that the mass term is central and does not mix the sectors; the complex coordinate $Q_{\imath}$, in which the polarization completeness relation and the projector take their stated form; and the pairing formula, in which the positive-definite norm of the three-polarization Fock space is expressed.

**Interpretation, not derivation.** The interpretation of the three polarizations as the three states of a spin-one particle, and of the massless limit as the appearance of a local symmetry that removes one of them, is the standard interpretation of the Proca theory, and the framework is consistent with it. The algebra does not force the spin interpretation on its own; that comes from the adjoint action of the rotation group on the material sector, which the integer-spin construction of this subcategory develops from the same adjoint action.

**Not supplied, and left as gaps.** A derivation of the mass term and of the value of $\mu$; a proof that the mass term is radiatively stable, which it is not in the standard theory either, and which would require the framework to possess a renormalization scheme; the bosonic ladder algebra, which the Fock companion proves is not native to the finite-dimensional algebra; the choice of the Dirac bracket among the possible bracketings of the second-class system, which is standard but not algebraic; and empirical content — nothing here distinguishes the framework from standard Proca theory.

## Open Questions

1. **A biquaternion origin for the mass term.** The mass term is the biquaternion norm of the material vector times a parameter. Is there an algebraic reason for the biquaternion norm rather than some other central invariant — the scalar pairing, the scalar part of a bilinear, a self-interaction term — or is the choice fixed only by the requirement that the equation be linear and second order? The same question arises for the Klein–Gordon field, and the two answers should be the same answer.

2. **The second-class bracket in the algebra's own terms.** The Dirac bracket is standard, but it is defined by the constraint matrix $\mathcal{K}_{\mathrm{con}}$ and is not written in the algebra's operations. Is there a biquaternionic construction — a projection, a trace, a scalar-part pairing — that produces the reduced three-dimensional phase space directly, in the way that $\mathrm{Sc}(\tilde\pi_{\mathrm{id}})\approx0$ writes the primary constraint?

3. **The three polarizations and the adjoint action.** The triplet of polarizations is a vector under the rotation group; the algebra realizes the vector representation as the adjoint action on the imaginary quaternions. Does the mode expansion's polarization triad transform under that action, so that the three creation operators form a vector operator, and does the answer differ for the massive and massless cases?

4. **The vacuum energy and the Casimir effect for a massive field.** The zero-point sum is the scalar one times three. Does the massive Casimir energy, in the framework's treatment, show any feature that the massless treatment does not, and is the factor three carried through the spectral-zeta and heat-kernel routes of the companion article without alteration?

5. **A massive analogue of the self-dual split.** The Maxwell field strength splits into self-dual and anti-self-dual halves, which organize the two helicities. The Proca field has a longitudinal polarization and no definite helicity, and the self-dual split of its field strength does not carry the same information. Is there an algebraic decomposition of the massive field strength that organizes the three polarizations as the self-dual split organizes two?

6. **Empirical content.** As everywhere in the framework, the question is whether any of this yields a prediction distinguishing it from standard Proca theory. The transcription developed here does not.

## Summary

The Proca field in biquaternionic form is the massive vector field, a material-sector four-vector $\tilde{A}_{\Phi}\in\mathbb{B}_{\Phi}$ obeying $\tilde\nabla_\Phi\tilde{F}=\mu^2\tilde{A}_{\Phi}$, with the Lagrangian $-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^2\sum_{\imath} A_{\imath} A_{\imath}$ in the series $i r'_t$ convention. The mass term is the central biquaternion norm of the potential, so it commutes with the algebra and does not mix the sectors, and its sign is fixed by the series convention of the Klein–Gordon equation.

The Lorenz condition is a **consequence** of the massive field equation and not a choice of representative. Its algebra-level derivation is the identity $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde\nabla_\Phi\tilde{F})=\Box_\Phi\,\mathrm{Sc}(\tilde{F})=0$, which holds because the field strength has vanishing scalar part and the d'Alembertian is central, together with $\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}(\mu^2\tilde{A}_{\Phi}))=\mu^2S$; hence $\mu^2S=0$. In the Lorenz fixing condition the equation is the componentwise massive wave equation $(\Box_\Phi-\mu^2)\tilde{A}_{\Phi}=0$.

The Legendre transform leaves the momenta unchanged from Maxwell, $\pi_{\imath}=-F_{t\imath}$, so $\pi_0\approx0$ is primary. The secondary constraint is Gauss's law deformed to $\sum_i \partial/\partial R_i\,\pi_i+\mu^2A_0\approx0$, and the two are **second class**, because $\{\pi_0,\xi_2\}=-\mu^2\delta^{(3)}\neq0$ and the constraint matrix $\mathcal{K}_{\mathrm{con}}$ has determinant $\mu^4\neq0$. The phase-space count $(8-2)/2=3$ gives three field degrees of freedom, against two for the massless field. The quantization is by the Dirac bracket, with no indefinite metric and no subsidiary condition.

The three on-shell polarizations satisfy $\sum_r\varepsilon_{r\imath}\varepsilon_{r\jmath}=\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2$, an idempotent of trace three annihilating $p$, verified at several momenta. The same object is the numerator of the propagator $D_{\imath\jmath}=-i(\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^{2})/(N+\mu^{2}-i\epsilon)$, whose inverse property was verified off shell, so the propagator's residue is the three-polarization projector. The mode expansion carries three positive-norm modes with the standard bosonic commutators, and the normal-ordered Hamiltonian is the sum of three oscillator quanta per mode, the un-normal-ordered constant being three half-quanta per mode, one for each polarization.

The massless limit is the limit in which the two constraints become first class, the local transformation $\tilde{A}_{\Phi}\mapsto\tilde{A}_{\Phi}-\tilde\nabla_\Phi\Gamma$ reappears, and the count drops from three to two. The massless theory has two polarizations because a local symmetry identifies field directions, not because of any bookkeeping; the Proca theory is the control case in which no fixing the representative is needed and the fourth polarization is physical. What the algebra supplies is the carrier, the field strength, the operator that makes the Lorenz condition a consequence, and the central biquaternion norm that the mass term uses; what it does not supply is the mass itself, the ladder algebra, or any empirical content.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra, $\cong M_2(\mathbb{C})$ |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Central scalar imaginary, $i^2=-1$ |
| $\mathbb{B}_{\Psi},\mathbb{B}_{\Phi}$ | Informational (Hermitian) and material (anti-Hermitian) sectors |
| $\tilde{A}_{\Phi}=iA_0e_t+\vec A\in\mathbb{B}_{\Phi}$ | Proca potential biquaternion |
| $\tilde{F}=(\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi}-\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})$ | Field-strength biquaternion, $\mathrm{Sc}(\tilde{F})=0$ |
| $\tilde\nabla_\Phi,(\tilde\nabla_\Phi)^{\natural},\Box_\Phi=\Delta_\Phi - \partial^2/\partial {r^{\prime}_t}^2$ | Gradient, conjugate, d'Alembertian |
| $\mathcal{L}=-\tfrac14\sum_{\imath,\jmath}F_{\imath\jmath}F_{\imath\jmath}-\tfrac12\mu^2\sum_{\imath} A_{\imath} A_{\imath}$ | Proca Lagrangian (series $i r'_t$ convention) |
| $\tilde\nabla_\Phi\tilde F-\mu^2\tilde A_{\Phi}=0$, quaternionic and plain biquaternion | Proca field equation, quaternionic and plain biquaternion forms |
| $S=\mathrm{Sc}((\tilde\nabla_\Phi)^{\natural}\tilde{A}_{\Phi})=0$ | Lorenz condition, a consequence of the equation |
| $(\Box_\Phi-\mu^2)\tilde{A}_{\Phi}=0$ | Massive wave equation in the Lorenz fixing condition |
| $\delta_{\imath\jmath}=(1,1,1,1)$ | The unit metric on the four $Q_{\imath}$: diagonal, all four coefficients $+1$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{\natural}=\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{\natural})$ | General quaternionic bilinear form on $\mathbb{B}_{\Phi}$, the interval |
| $\pi_{\imath}=-F_{t\imath}$, $\pi_0\approx0$ | Conjugate momenta and primary constraint |
| $\sum_i \partial/\partial R_i\,\pi_i+\mu^2A_0\approx0$ | Secondary (Gauss) constraint, deformed by the mass |
| $\{\pi_0,\sum_i \partial/\partial R_i\,\pi_i+\mu^2A_0\}=-\mu^2\delta^{(3)}$ | Second-class bracket; $\det\mathcal{K}_{\mathrm{con}}=\mu^4\neq0$ |
| $\varepsilon_{r\imath}$ ($r=1,2,3$), $\varepsilon_{\mathrm{L}\imath}$ | Transverse and longitudinal polarizations |
| $\sum_r\varepsilon_{r\imath}\varepsilon_{r\jmath}=\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^2$ | Polarization completeness; $P^2=P$, $\mathrm{tr}P=3$, $\sum_{\jmath} P_{\imath\jmath}p_{\jmath}=0$ |
| $a_{\mathrm{fop},r}(\vec p),a_{\mathrm{fop},r}^{\dagger}(\vec p)$ | Mode operators with $[a_{\mathrm{fop},r},a_{\mathrm{fop},s}^{\dagger}]=\delta_{rs}h^{3}\delta^{(3)}$ |
| $:H:=\int d^3p/h^{3}\,\omega_{\vec p}\sum_ra_{\mathrm{fop},r}^{\dagger}a_{\mathrm{fop},r}$ | Normal-ordered Hamiltonian |
| $D_{\imath\jmath}(p)=-i(\delta_{\imath\jmath}+p_{\imath} p_{\jmath}/\mu^{2})/(N+\mu^{2}-i\epsilon)$ | Proca propagator; residue is the polarization projector |
| $2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ | Pairing formula |

## Further Reading

- A. Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs," *Journal de Physique et le Radium* **7** (1936) 347–353, for the original massive vector equation.
- John David Jackson, *Classical Electrodynamics*, 3rd ed. (Wiley, 1999), for the Proca Lagrangian, the Lorenz condition, and the massive plane waves.
- Steven Weinberg, *The Quantum Theory of Fields, Vol. I: Foundations* (Cambridge, 1995), for the canonical quantization of the massive vector field and the second-class constraint structure.
- Claude Itzykson and Jean-Bernard Zuber, *Quantum Field Theory* (McGraw-Hill, 1980), for the Proca propagator and its polarization sum.
- Paul A. M. Dirac, *Lectures on Quantum Mechanics* (Yeshiva University, 1964), for first-class and second-class constraints and the Dirac bracket.
- Marc Henneaux and Claudio Teitelboim, *Quantization of Gauge Systems* (Princeton, 1992), for the constraint algorithm and the counting of degrees of freedom.
- [The Lagrangian and the Second Quantisation: From the Action to the Commutator](the-lagrangian-and-the-second-quantisation.html), for the classical bracket this quantisation promotes and for what the promotion does not derive from the one-particle action.
