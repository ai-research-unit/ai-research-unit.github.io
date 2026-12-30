# __The KMS Condition and the Biquaternion Framework__

----> <a href="../articles_physics_simplified/the-kms-condition-and-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The **KMS condition** — named after Kubo, Martin, and Schwinger — is the correct abstract characterization of thermal equilibrium in quantum statistical mechanics and quantum field theory. It states that the correlation functions of a thermal state extend analytically to a strip of width $\beta$ in the complex time plane, with $\beta =\frac{1}{2\pi T}$, and satisfy a specific boundary condition that exchanges the order of the operators. The condition is satisfied by both bosonic and fermionic thermal states — the boundary relation itself is the same in both cases, while the statistics enter through the time-ordered correlation functions — and it is the reason the imaginary-time (Matsubara) formalism works.

The KMS condition has imaginary time built into its structure. The analytic continuation $t' \to t' + i\beta$ is not a convenience; it is the content of the condition. This suggests that a framework in which imaginary time is **intrinsic** — not an analytic continuation, but the natural coordinate — might be a natural setting for the condition.

The material sector $\mathbb{B}_{\Phi}$ of the biquaternion algebra is such a framework. Its time coordinate is $i t'$, which is imaginary by construction. The purpose of this article is to make this structural fit explicit, to state the KMS condition in the biquaternion language, and to flag what is established and what remains to be developed.

The article is organized as follows. First the KMS condition is recalled as established physics, for both bosons and fermions. Then the role of imaginary time in the condition is made explicit. Then the material sector $\mathbb{B}_{\Phi}$ is recalled, and the naturalness of imaginary time in this sector is discussed. Then the KMS condition is stated in the biquaternion language, and the structural fit is analyzed. The article closes with the status of the interpretation and with directions for future work.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with its remarkable subspaces as in the basic algebra article; the three used here are the quaternion subspace $\mathbb{B}_{H}$, the material sector $\mathbb{B}_{\Phi}$, and the informational sector $\mathbb{B}_{\Psi}$. Throughout, Boltzmann's constant is one.

## The KMS Condition

### Statement

Consider a quantum system at inverse temperature $\beta =\frac{1}{2\pi T}$, in the time coordinate $t'=r'_t$, described by a state $\omega_\beta$ and a one-parameter group of time translations $\alpha_{t'}$ (the Heisenberg evolution). For any two operators $A, B$ in the algebra of observables, define the thermal correlation function

$$
F_{AB}(t') = \omega_\beta\big(A\, \alpha_{t'}(B)\big).
$$

This is a **complex-valued** function of the real variable $t'$: the state $\omega_\beta$ is a linear functional on the algebra, so the value of $\omega_\beta$ on the algebra element $A\,\alpha_{t'}(B)$ is a complex number.

The **KMS condition** at inverse temperature $\beta$ states that:

1. The function $F_{AB}(t')$ extends analytically from the real axis to the strip
$$
0 < \mathrm{Im}(t') < \beta,
$$
and is continuous on its closure.

2. On the boundary of the strip, the boundary values are related by
$$
F_{AB}(t' + i\beta) = F_{BA}(-t'),
$$

So the value of the correlation function at imaginary time $t' + i\beta$ equals the correlation function of the reversed pair evaluated at the reversed time $-t'$. The condition is the **periodicity** of the correlation function in imaginary time, accompanied by the exchange of the two operators and the reversal of the time argument.

### Why It Characterizes Thermal Equilibrium

The KMS condition is not merely a property of thermal states. Under suitable technical conditions, it **characterizes** them: if a state satisfies the KMS condition at inverse temperature $\beta$, then it is the thermal state at that temperature. This is the content of the Haag–Hugenholtz–Winnink theorem (1967), which establishes that the KMS condition is the correct abstract formulation of the zeroth law of thermodynamics.

The KMS condition therefore plays a role in thermal physics analogous to the role the vacuum state plays in zero-temperature QFT: it is the structural characterization of a distinguished state, defined by an analytic property rather than by a specific density matrix.

### Bosons and Fermions

The two statistics differ not in the boundary relation satisfied by $F_{AB}$, which reads $F_{AB}(t' + i\beta) = F_{BA}(-t')$ in both cases, but in the **time-ordered** correlation function, where the exchange of two fermionic operators carries an additional minus sign. That sign requires the $\mathbb{Z}_2$ grading of the operator algebra, which the biquaternion framework does not yet provide (see **The Fermionic Case and the Structure of the Algebra**).

**Bosonic operators.** Both $F_{AB}$ and the time-ordered correlation function satisfy

$$
F_{AB}(t' + i\beta) = F_{BA}(-t').
$$

The correlation function is **periodic** in imaginary time with period $\beta$, up to the exchange of the two operators and the reversal of the time argument.

**Fermionic operators.** The unordered correlation function satisfies the same relation,

$$
F_{AB}(t' + i\beta) = F_{BA}(-t'),
$$

whereas the **time-ordered** fermionic correlation function is **antiperiodic** in imaginary time with period $\beta$. Equivalently, the time-ordered fermionic correlation functions are periodic with period $2\beta$ without any operator exchange.

This distinction between the time-ordered correlation functions is the origin of the two families of **Matsubara frequencies**: the Fourier modes of bosonic fields in the compact imaginary time direction are $2\pi n/\beta$, whereas for fermionic fields they are $(2n+1)\pi/\beta$.

The distinction between the two cases is not an accident. It follows from the spin–statistics theorem: bosons are described by integer-spin fields (whose correlation functions are periodic in imaginary time), and fermions are described by half-integer-spin fields (whose correlation functions are antiperiodic). The sign acquired on exchanging the operators is the reflection of the spin structure of the field.

### The Origin of the Imaginary-Time Formalism

The KMS condition is the reason the imaginary-time (Matsubara) formalism works. The analyticity of the correlation functions in the strip $0 < \mathrm{Im}(t') < \beta$ means that the Fourier transform in imaginary time has a discrete spectrum: the Matsubara frequencies. The partition function at temperature $T$ can be expressed as a functional integral over fields defined on a Euclidean spacetime with the imaginary time direction compactified on a circle of circumference $\beta$.

So the KMS condition is the algebraic origin of the imaginary-time formalism. It is what makes the Euclidean formulation of thermal field theory well-defined, and it is the reason the Matsubara frequencies appear.

### The Role of Imaginary Time

The KMS condition has imaginary time built into it in a specific way. The condition is not a statement about the thermal state on real time; it is a statement about the **analytic continuation** of the correlation function to imaginary time.

The shift $t' \to t' + i\beta$ is not a coordinate change or a Wick rotation. It is the **shift** along the imaginary direction of the complex time plane, and the KMS condition is the boundary condition at the edge of the strip. The inverse temperature $\beta$ is the **width** of the strip.

So the KMS condition is intrinsically an imaginary-time statement. Without imaginary time, there is no KMS condition.

## The Material Sector and Its Intrinsic Imaginary Time

The material sector $\mathbb{B}_{\Phi}$ is the four-dimensional real subspace of $\mathbb{B}$ of elements of the form

$$
\tilde R_\Phi = i t'\, e_t + r_x\, \vec e_x + r_y\, \vec e_y + r_z\, \vec e_z, \qquad t', r_x, r_y, r_z \in \mathbb{R}.
$$

The first coefficient is **imaginary** ($i t'$), and the three remaining coefficients are **real**. In the physical identification, $t'$ is the material time and $r'_t=t'$ its length, so the first coefficient is $i t'$.

The imaginary character of the time coordinate is **intrinsic** to the material sector. It is not introduced by analytic continuation, and it is not the result of a Wick rotation. It is the algebraic structure of the subspace: the time coordinate multiplies the imaginary unit $i$, which is the fundamental scalar of the biquaternion algebra.

The d'Alembertian on $\mathbb{B}_{\Phi}$ is

$$
\Box_\Phi = -\frac{\partial^2}{\partial {r'_{t}}^2} + \Delta_\Phi,
$$

which is the ordinary Lorentzian wave operator. The wave operator has the same form as in standard relativistic physics, but the imaginary time is now an algebraic feature of the framework, not a computational device.

## The KMS Condition in the Biquaternion Framework

### Statement in the Biquaternion Framework

Let $\tilde Q_1$ and $\tilde Q_2$ be elements of the biquaternion algebra $\mathbb{B}$ (interpreted as observables), and let $\omega_\beta$ be a thermal state on the algebra, i.e., a positive linear functional $\omega_\beta : \mathbb{B} \to \mathbb{C}$ with $\omega_\beta(e_t) = 1$. Define the thermal correlation function

$$
F_{\tilde Q_1\tilde Q_2}(t') = \omega_\beta\big(\tilde Q_1\, \alpha_{t'}(\tilde Q_2)\big),
$$

where $\alpha_{t'}$ is the Heisenberg evolution in the time direction of $\mathbb{B}_{\Phi}$.

**A note on the notation.** The correlation function $F_{\tilde Q_1\tilde Q_2}(t')$ is **complex-valued**, not biquaternion-valued: the state $\omega_\beta$ is a complex-valued functional on the algebra. The biquaternion content is in the **operators** $\tilde Q_1$ and $\tilde Q_2$, which lie in the algebra. This is the standard setting of the KMS condition, and the biquaternion framework provides a specific realization of the algebra on which the state is defined.

The **KMS condition** in the biquaternion framework states that:

1. The function $F_{\tilde Q_1\tilde Q_2}(t')$ extends analytically to the strip
$$
0 < \mathrm{Im}(t') < \beta,
$$
and is continuous on its closure.

2. On the boundary of the strip,
$$
\boxed{\;F_{\tilde Q_1\tilde Q_2}(t' + i\beta) = F_{\tilde Q_2\tilde Q_1}(-t')\;},
$$

This is the same condition as in the standard formulation, with the operators taking values in the biquaternion algebra. It holds for both bosonic and fermionic fields.

### The Structural Fit

The KMS condition acquires a natural algebraic interpretation in the material sector for three reasons.

**First, the imaginary time is intrinsic.** The time coordinate of $\mathbb{B}_{\Phi}$ is $i t'$, which is imaginary by construction. The shift $t' \to t' + i\beta$ moves the real parameter $t'$ off the real axis in the complex time plane. The imaginary direction along which the shift occurs is spanned by the coefficient $i t'$ of the material sector; the real part of the complexified time is spanned by the coefficient $h_t$ of the informational sector. So the complexified time direction in which the KMS analyticity takes place is the **sum** of the imaginary time direction of $\mathbb{B}_{\Phi}$ and the real time direction of $\mathbb{B}_{\Psi}$.

**Second, the complexified time direction has a natural algebraic realization.** The complexification of $\mathbb{B}_{\Phi}$ as a real subspace of $\mathbb{B}$ is $\mathbb{B}$ itself:

$$
\boxed{\;\mathbb{B}_{\Phi} \oplus i\,\mathbb{B}_{\Phi} = \mathbb{B}_{\Phi} \oplus \mathbb{B}_{\Psi} = \mathbb{B}\;}.
$$

The complexified time direction of $\mathbb{B}_{\Phi}$ — the direction in which the KMS continuation takes place — is therefore a specific 2-dimensional complex subspace of $\mathbb{B}$, spanned by the imaginary time coefficient $i t'$ of $\mathbb{B}_{\Phi}$ and the real time coefficient $h_t$ of $\mathbb{B}_{\Psi}$. The KMS condition, which requires analyticity in this complexified direction, has a natural home in the algebra.

**Third, the modular Hamiltonian lives in $\mathbb{B}_{\Psi}$.** In the algebraic formulation of the KMS condition, the modular Hamiltonian $H_{\mathrm{modular}}=-\log\mathcal{M}_{\mathrm{mod}}$ (where $\mathcal{M}_{\mathrm{mod}}$ is the modular operator) generates the modular evolution. In a finite-dimensional setting, $\mathcal{M}_{\mathrm{mod}}$ is the density matrix $\rho$, and $H_{\mathrm{modular}}=-\log\rho$. The density matrix is a positive Hermitian element of the algebra, so $H_{\mathrm{modular}}=-\log\rho$ is a **Hermitian element** of the algebra, and therefore lies in the Hermitian subspace $\mathbb{B}_{\Psi}$. This is an algebraic fact, not an interpretation. The interpretive content is that the modular Hamiltonian, being a Hermitian element, is naturally an object of the informational sector: temperature, modular evolution, and the imaginary-time shift are all encoded in $\mathbb{B}_{\Psi}$-valued operators acting on $\mathbb{B}_{\Phi}$-valued fields.

### The Thermal Route and the Rotation

The thermal formalism downstream of the KMS condition is usually reached by a Wick rotation, and it is reached without one. This is where the condition's intrinsic imaginary time has a precise consequence.

**The standard route, quoted.** The usual treatment continues the real time, $\tau = it'$ with $t' = -i\tau$: the material-time coefficient $i t'$ becomes the real $\tau$, the $i t'$ metric becomes the Euclidean metric, and the wave biquaternion is read on the real scalar axis, where its biquaternion norm is definite. This is correct, and it is what the literature does (*Interpretation of the Wick Rotation in the Biquaternion Universe*).

**The alternative route, which needs no rotation.** The imaginary direction is already in the material sector, so the imaginary-time bookkeeping of the construction can stay there; the state does not: the positive cone is not in $\mathbb{B}_{\Phi}$ (see the boundary note below). The wave biquaternion is kept as the material element
$$
\tilde{P}_{\Phi,E} = i\omega_n e_t + \vec p_\Phi \in \mathbb{B}_{\Phi} ,
$$
and its positivity is carried by the **Hermitian form**, $\langle\tilde{P}_{\Phi,E},\tilde{P}_{\Phi,E}\rangle_{*} = \omega_n^2 + \vec p_\Phi^2 = k_{\mathrm{eu}}^2 \ge 0$, a real scalar by construction; the biquaternion norm of the same element, $\langle\tilde{P}_{\Phi,E}\rangle_{\natural} = -\omega_n^2+\vec p_\Phi^2$, is indefinite and cannot serve. The two routes agree by the identity $\langle i\omega_n e_t+\vec p,\,i\omega_n e_t+\vec p\rangle_{*} = \langle -\omega_n e_t+\vec p\rangle_{\natural}$, so they give the same propagator and the same frequencies; the alternative is developed in *The Matsubara Thermal Formalism in Biquaternionic Form*.

**Where the positivity comes from.** The thermal correlator's positivity is not an extra assumption of the thermal theory: it is the central-root case of the Bochner theorem for the biquaternion transform. The kernel $\exp(i\theta_{\mathrm{mat}})$ is the exponential of the central root $\rho = i$, which is anti-self-adjoint, $\rho^{*}=-\rho$, and degenerate, and anti-self-adjointness is exactly the criterion under which the theorem holds — the central imaginary and the real roots being the roots for which the transform of a positive measure is positive definite, *The Bochner Theorem for the Biquaternion Transform: the Hermitian Form and the Root*.

The angle is $\theta_{\mathrm{mat}}=\omega_n\tau$: the Matsubara frequency $\omega_n=2\pi n/\mathcal B$ is real and the interval $\tau$ is real, so the angle is real.

### The Fermionic Case and the Structure of the Algebra

The fermionic case deserves a separate note. In the standard formulation, the antiperiodicity of the **time-ordered** fermionic correlation functions in imaginary time is a consequence of the spin–statistics theorem, and it is tied to the spin structure of the fermionic field.

In the biquaternion framework, fermionic fields are spinors: they lie in the fundamental module of the algebra, which is a two-dimensional complex representation. The operator $(-1)^F$ that appears in the standard treatment (the fermion number mod 2) is defined on the Fock space of a fermionic field theory. To read the fermionic KMS condition in the biquaternion framework, one would need to introduce a $\mathbb{Z}/2$ **grading** on the algebra — a decomposition of the algebra into even and odd parts with respect to the fermion number, together with the rule that fermionic operators anticommute rather than commute. This grading is an additional structure that is not automatically present in the biquaternion algebra; it would need to be specified.

The fermionic KMS condition might then be readable as a statement about the spin structure of the algebra, with the antiperiodicity corresponding to a specific transformation of the spinor module. This is a direction for future work, not a result of the present article.

**Boundary: no positive cone in the material sector.** The material sector $\mathbb{B}_{\Phi}$ is the anti-Hermitian half of the algebra; its algebra norm $\langle\tilde Q\rangle_{\natural}=-{r'_t}^2+|\vec r|^2$ is indefinite of signature $(3,1)$, and there is no positive cone, no order unit, no density matrix, no Gibbs state and no entropy there. The state $\omega_\beta$ is a positive linear functional on the algebra, i.e. an object of the informational sector, and the KMS condition is a condition on that state. What the material sector contributes is the imaginary-time direction $i t'$ and the d'Alembertian; it is not the carrier of the thermal state. The operator-level congruence picture (no state on $\mathbb{B}_{\Phi}$, hyperbolic rapidity, Laplace half-plane, heat semigroup) is developed in *The Circle and the Hyperbola: Two Readings of the Congruence Parameter* and *What the Material Congruence Flow Transfers and What It Refuses*.

## What Is Established and What Is Interpretation

**Established (physics).**

- The KMS condition: the correct abstract characterization of thermal equilibrium in quantum statistical mechanics and quantum field theory.
- Its analytic structure: the extension of correlation functions to a strip of width $\beta$ in the complex time plane.
- Its equivalence to the Gibbs formula under suitable technical conditions (the Haag–Hugenholtz–Winnink theorem).
- Its satisfaction by both bosonic and fermionic states; the boundary relation is the same in both cases, the statistics entering through the time-ordered correlation functions.
- Its role as the origin of the imaginary-time (Matsubara) formalism.

**Established (algebra).**

- The material sector $\mathbb{B}_{\Phi}$ of the biquaternion algebra and its intrinsic imaginary time coordinate $i t'$.
- The complexification of $\mathbb{B}_{\Phi}$ as the full algebra $\mathbb{B}$.
- The modular Hamiltonian $H_{\mathrm{modular}}=-\log\rho$ is a Hermitian element of the algebra, hence lies in $\mathbb{B}_{\Psi}$.
- The identity $\langle i\omega_n e_t+\vec p,\,i\omega_n e_t+\vec p\rangle_{*} = \langle -\omega_n e_t+\vec p\rangle_{\natural}$ between the Hermitian form at a material element and the biquaternion norm at the rotated one; the material-sector thermal route and the rotated route therefore agree.

**Interpretation.**

- That the KMS condition acquires a natural algebraic interpretation in the material sector, because the imaginary time is intrinsic to the sector and the modular Hamiltonian lies in $\mathbb{B}_{\Psi}$.
- That this provides a structural interpretation of the KMS condition in which the material and informational sectors are connected through the thermal structure.
- That the antiperiodicity of the time-ordered fermionic correlation functions would be related to a $\mathbb{Z}/2$ grading of the algebra, if such a grading is introduced.

**Open.**

- Whether the reformulation of the KMS condition in the biquaternion framework leads to new results.
- Whether the fermionic twist has a specific interpretation in terms of the spinor representation, and how the $\mathbb{Z}/2$ grading should be defined.
- Whether the KMS condition connects to the informational sector in a substantive way beyond the algebraic fact of the modular Hamiltonian's location.

## Directions for Future Work

The following directions seem promising.

**1. The modular Hamiltonian in $\mathbb{B}_{\Psi}$.** The modular Hamiltonian $H_{\mathrm{modular}}$ is a Hermitian element of $\mathbb{B}$, hence lies in $\mathbb{B}_{\Psi}$. What is its further structure? What are its eigenvalues in a specific thermal state, and how do they relate to the temperature?

**2. The KMS condition for biquaternion-valued fields.** The KMS condition is usually stated for scalar or spinor fields. What is the correct statement when the operators take values in the biquaternion algebra? Do the additional degrees of freedom (the four complex coefficients) introduce new structure?

**3. The fermionic twist.** The antiperiodicity of the **time-ordered** fermionic correlation functions in imaginary time is tied to the spin–statistics theorem. In the biquaternion framework, fermions are spinors, which lie in a specific module over the algebra. Does the twist have a natural formulation in terms of the module structure, and what is the correct $\mathbb{Z}/2$ grading to introduce?

**4. The relation to the Unruh and Hawking effects.** The KMS condition is the fundamental structure behind the Unruh effect (an accelerated observer sees a thermal bath) and the Hawking temperature of black holes. Does the biquaternion framework provide a cleaner or more unified treatment of these phenomena?

**5. The reach of the material-sector route.** The relation between the KMS condition and the Wick rotation is now fixed: the thermal formalism downstream of the condition is reached either by the rotation — the standard route — or, without one, in the material sector with the Hermitian form (*The Thermal Route and the Rotation* above, and *The Matsubara Thermal Formalism in Biquaternionic Form*). What remains open is not the relation but its reach: whether the material route survives where the rotation does not, namely the real-time and transport cases, where the Euclidean weight that makes the rotated integral converge is unavailable.

**6. Numerical methods.** The imaginary-time formalism is the basis of lattice connection theory and Monte Carlo computations. If the biquaternion framework provides a cleaner formulation of the KMS condition, might it suggest new numerical methods for finite-temperature QFT?

## Summary

The KMS condition is the correct abstract characterization of thermal equilibrium in quantum statistical mechanics and quantum field theory. It states that the correlation functions of a thermal state extend analytically to a strip of width $\beta$ in the complex time plane, with $\beta =\frac{1}{2\pi T}$, and satisfy a boundary condition that exchanges the order of the operators and reverses the time argument; the statistics do not enter this relation, but the time-ordered correlation functions, where the fermionic exchange carries a minus sign.

The KMS condition has imaginary time built into it. The analytic continuation $t' \to t' + i\beta$ is not a convenience; it is the content of the condition.

The material sector $\mathbb{B}_{\Phi}$ of the biquaternion algebra has imaginary time intrinsically: its time coordinate is $i t'$, which is imaginary by construction. The KMS condition, which is stated in terms of the imaginary time, acquires a natural algebraic interpretation in this sector. The shift $t' \to t' + i\beta$ is a shift in the time coefficient $q'_t = t'$ by an imaginary amount, and the complexified time direction in which the KMS continuation takes place is the sum of the imaginary time direction of $\mathbb{B}_{\Phi}$ and the real time direction of $\mathbb{B}_{\Psi}$.

The modular Hamiltonian $H_{\mathrm{modular}}=-\log\rho$ of the KMS condition is a Hermitian element of the algebra, and therefore lies in the informational sector $\mathbb{B}_{\Psi}$. This is an algebraic fact, not an interpretation. Its interpretive content is that the modular evolution, the temperature, and the imaginary-time shift are all encoded in $\mathbb{B}_{\Psi}$-valued operators acting on $\mathbb{B}_{\Phi}$-valued fields. This provides a natural structural interpretation of the KMS condition, in which the material and informational sectors are connected through the thermal structure.

The thermal formalism downstream of the condition is usually reached by the Wick rotation, and it is reached without one: the wave biquaternion can stay in $\mathbb{B}_{\Phi}$ as $i\omega_n e_t+\vec p$, where its positivity is the Hermitian form's, and the thermal correlator's positivity is the central-root case of the Bochner theorem. The rotation is the standard route; the material-sector route is the alternative, and the two agree by an identity.

The reformulation is an interpretation, not a derivation. The KMS condition is established physics; the biquaternion framework provides a natural setting for it, but does not derive it. Whether the reformulation leads to new results is an open question.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$ | Material sector: imaginary time, real space |
| $\mathbb{B}_{\Psi}$ | Informational sector: real time, imaginary space |
| $\mathbb{B}_{H}$ | Quaternion subspace |
| $t'$ | Material time |
| $r'_t=t'$ | Material length coordinate |
| $\beta =\frac{1}{2\pi T}$ | Inverse temperature, a time |

| $\omega_\beta$ | Thermal state at inverse temperature $\beta$ |
| $\alpha_{t'}$ | Heisenberg evolution |
| $F_{AB}(t')$ | Thermal correlation function (complex-valued) |
| $F_{AB}(t' + i\beta) = F_{BA}(-t')$ | KMS condition |
| $\tilde{P}_{\Phi,E} = i\omega_n e_t+\vec p_\Phi \in \mathbb{B}_{\Phi}$ | Euclidean wave biquaternion of the material (no-rotation) route |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*} = \mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*}) = \sum_{\imath} Q_{1\imath}\overline{Q_{2\imath}}$ | Hermitian form; carries the thermal positivity without a rotation |
| $H_{\mathrm{modular}}=-\log\rho$ | Modular Hamiltonian (Hermitian, in $\mathbb{B}_{\Psi}$) |
| $\omega_n = 2\pi n/\beta$ | Bosonic Matsubara frequencies |
| $\omega_n = (2n+1)\pi/\beta$ | Fermionic Matsubara frequencies |

## Further Reading

- R. Kubo, "Statistical-mechanical theory of irreversible processes. I," *Journal of the Physical Society of Japan* **12** (1957) 570–586, for the original formulation.
- P. C. Martin and J. Schwinger, "Theory of many-particle systems. I," *Physical Review* **115** (1959) 1342–1373, for the derivation of the condition.
- R. Haag, N. M. Hugenholtz, and M. Winnink, "On the equilibrium states in quantum statistical mechanics," *Communications in Mathematical Physics* **5** (1967) 215–236, for the characterization of thermal equilibrium.
- R. Haag, *Local Quantum Physics: Fields, Particles, Algebras* (Springer, 1996), for the algebraic formulation.
- M. Takesaki, *Tomita's Theory of Modular Hilbert Algebras and Its Applications* (Springer, 1970), for the modular theory of von Neumann algebras.
- M. Le Bellac, *Thermal Field Theory* (Cambridge, 1996), for the imaginary-time formalism and its applications.
- J. I. Kapusta and C. Gale, *Finite-Temperature Field Theory: Principles and Applications* (Cambridge, 2006), for the modern treatment.
- W. G. Unruh, "Notes on black-hole evaporation," *Physical Review D* **14** (1976) 870–892, for the Unruh effect.
- S. W. Hawking, "Particle creation by black holes," *Communications in Mathematical Physics* **43** (1975) 199–220, for the Hawking temperature.

