# __Internal Summary of Electromagnetism in Pati–Salam Model__

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

## Introduction

**What this file is.** A compressed map of the menu section *Biquaternion Universe Electromagnetism*, thirty-two articles counted from the anchors of `physics.md`, none of them renamed and not one equation rewritten. The menu restored the section as a category of its own after the Pati–Salam migration had briefly folded it into the particle-physics block, so the counting below is the section's own and not a share of a larger one. It gives the objects, the boxed equations and the non-trivial claims. No proofs: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It writes Maxwell's theory as one equation in one element, then uses that compression to reach results that the four-vector formulation reaches slowly: the null field, the shear-free congruence, the optical metric of a medium, the chiral diagonalisation, and the nonlinear programmes that the algebra makes writable.

**The four menu subsections and what each settles.**

| Subsection | Settles |
|---|---|
| Generalities | the category as a particular case of the SMEFT Lagrangian: the projection, the decoupling, the ledger; then the photon as the unbroken mixture, Maxwell in the letters, the field strength and its invariants, the energy–momentum tensor, the complex potential of a self-dual field, the duality rotation and the Riemann–Silberstein vector, the two kinds of local transformation, the Lorentz force |
| Null Fields, Radiation and Congruences | null fields and the shear-free congruence, the boost of a plane wave as a rotation and a dilation, the time-harmonic operator, the parabolic Dirac operator, shock waves, radiation from accelerated charges, the retarded potentials, the circle electron |
| The Field in Media | the local complex structure at work, the effective optical metric, plane-wave propagation, chiral media |
| Deformations, Speculative Sectors and External Programmes | non-commutative Maxwell, nonlinear Maxwell, the electro-gravimagnetic field and the magnetic charge–mass hypothesis, harmonic particles, the aether and photons programme, subluminal and superluminal waves |

**The single structural fact.** The field strength is one pure vector of $\mathbb{B}_V$ whose two halves lie in the two sectors:

$$
\tilde F=i\sqrt{\epsilon}\,\vec E-\sqrt{\mu}\,\vec H,\qquad
\mathrm{Sc}\,\tilde F=0,\qquad
\underbrace{i\sqrt{\epsilon}\,\vec E}_{\in\,\mathbb{B}_{\Psi}}\;+\;\underbrace{\bigl(-\sqrt{\mu}\,\vec H\bigr)}_{\in\,\mathbb{B}_{\Phi}} .
$$

The electric half is informational and the magnetic half is material. This is why the electric and magnetic fields behave differently under the operations of the framework, and why a boost mixes them.

**The one-sentence version.** One element, one gradient, one equation, and the two sectors carry the two fields.

## 1. The Field Strength and the Single Equation

**The potential and the field.**

$$
\tilde A_\Phi=A_0+\vec A,\qquad A_0=i\,a'_t,\qquad
\tilde F=\frac{1}{\sqrt{\mu}}\Bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi-\mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)\Bigr),
$$

$$
\boxed{\;\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)=\sqrt{\mu}\,\tilde F\;}
$$

**The equation.**

$$
\boxed{\;\tilde\nabla_\Phi\tilde F=-\sqrt{\mu}\,\tilde J_\Phi\;}
$$

with the retarded solution

$$
\boxed{\;\tilde F(\tilde Q)=+\sqrt{\mu}\int\tilde G_{\Phi,\tilde\nabla_\Phi}(\tilde Q-\tilde R_{\Phi,2})\,\tilde J_\Phi(\tilde R_{\Phi,2})\,d^{4}R_2\;}
$$

**The non-trivial claim.** The equation is a *product*, so the constraint $\mathrm{div}\,\vec B=0$ is not a separate equation: it is the scalar part of the product. The corpus states that the constraint is a consequence of the formula and not an extra condition imposed beside it, and it notes that a current with a non-vanishing scalar part produces a field with a scalar part, whose value is the retarded average of that violation.

**The invariants.**

$$
\boxed{\;\langle\tilde F\rangle_{\natural}=\sum_{k\in\{x,y,z\}}\bigl(i\sqrt{\epsilon}E_k-\sqrt{\mu}H_k\bigr)^{2}\;}
$$

$$
\mathrm{Re}\langle\tilde F\rangle_{\natural}=-\epsilon\bigl(\vec E^{2}-c^{2}\vec B^{2}\bigr),\qquad
\mathrm{Im}\langle\tilde F\rangle_{\natural}=-2\epsilon c\,\vec E\!\cdot\!\vec B .
$$

**The non-trivial claim.** The two classical invariants are the real and imaginary parts of one biquaternion norm. The norm vanishes exactly for a null field, and a null field is a zero divisor. The corpus uses this as the algebraic definition of "radiation field": a field whose norm is zero.

**The energy–momentum.**

$$
\boxed{\;\tilde\Sigma_\Psi=\tfrac12\tilde F\tilde F^{*}=W+\frac{i}{c}\vec S\;}
$$

**The non-trivial claim.** The energy density and the Poynting vector are the two parts of one Hermitian element. The stress–energy tensor is the same object read in components; the corpus's exercise states the conservation law in both readings and checks that they agree.

**Local transformations.** The first kind is the phase rotation of the potential; the second kind is

$$
\tilde A_{\Phi,2}=\tilde U\tilde A_\Phi\tilde U^{*},
$$

the congruence by a unit rotor. The non-trivial claim is that the local transformation of the second kind is *the same operation* as the Lorentz transformation, so local covariance and Lorentz covariance are one statement in this algebra. The corpus marks the difference: the first kind leaves $\tilde F$ invariant, the second rotates it.

**The members of the field-and-invariants block without a block of their own.** `the-photon-as-the-unbroken-mixture`, `the-complex-potential-of-a-self-dual-maxwell-field`, `exercise-duality-rotation-and-the-riemann-silberstein-vector`, `exercise-the-electromagnetic-field-of-a-moving-charge`. Exercises and programmes: each is reachable, none carries a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/maxwells-equations-in-the-biquaternionic-formulation.md`, `articles_physics/the-field-strength-biquaternion-and-its-invariants.md`, `articles_physics/exercise-the-electromagnetic-energy-momentum-tensor.md`, `articles_physics/local-transformations-of-the-first-and-second-kind-in-biquaternionic-form.md`.

## 2. Media and the Local Complex Structure

**The constitutive relations, and the local speed.**

$$
\vec D=\epsilon\vec E,\qquad \vec B=\mu\vec H,\qquad c=\frac{1}{\sqrt{\epsilon\mu}},\qquad Z=\sqrt{\frac{\mu}{\epsilon}},\qquad
\epsilon=\frac{1}{cZ},\quad \mu=\frac{Z}{c}.
$$

**The optical metric.** The medium enters through the conversion $t'=r'_t/c$, and the interval becomes

$$
\langle d\tilde Q\rangle_{\natural}=-d{r'_t}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}
=-c^{2}dt'{}^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}.
$$

**The non-trivial claim.** The Lorentzian metric is *read off* the algebra and not postulated: the inertia $(3,1)$ is the sign pattern of the norm on $\mathbb{B}_\Phi$. The medium changes $c$ and therefore changes the cone, which is why the optical metric of a medium is a conformal rescaling of the vacuum one.

**Chiral media, and the diagonalisation.** A chiral medium adds the magnetoelectric coupling; the time-harmonic system diagonalises into two circular polarisations,

$$
\vec N_\pm=\sqrt{\epsilon}\,\vec E\pm i\sqrt{\mu}\,\vec H,
$$

each obeying a Beltrami equation

$$
\mathrm{rot}\,\vec N_\pm=2\pi\nu_\Phi^{\pm}\,\vec N_\pm ,
$$

with two different wavenumbers $\nu_\Phi^{+}\neq\nu_\Phi^{-}$.

**The non-trivial claim.** Optical activity is the statement that the two idempotents of the polarisation sphere propagate with different wavenumbers, hence different phases, hence a rotation of the plane of linear polarisation. The quaternionic form shows that the two Beltrami equations are one equation in the two sectors, and that the chirality parameter is the difference of the two wavenumbers.

**The time-harmonic operator and the Cauchy integral.** For a lossy isotropic medium the stationary system diagonalises into two conjugate quaternionic operators, and the solution is a quaternionic Cauchy integral with a kernel that is the fundamental solution of that operator. This is the medium version of the retarded Green's function.

**The parabolic Dirac operator.** The operators $D\pm i\partial/\partial r'_t$, with $D$ the Moisil–Teodorescu operator, characterise the solutions of the stationary Maxwell system; the corpus records the Fourier reformulation of A. Guillén-Villalobos and co-authors and separates what the framework already had from what the reformulation adds.

**The members of *The Field in Media* without a block.** `exercise-plane-wave-propagation-in-a-medium`. Exercises and programmes: each is reachable, none carries a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/electromagnetism-in-media-the-local-complex-structure-at-work.md`, `articles_physics/the-effective-optical-metric-of-the-local-complex-structure.md`, `articles_physics/maxwells-equations-in-chiral-media-the-quaternionic-reformulation.md`, `articles_physics/the-time-harmonic-maxwell-operator-and-the-quaternionic-cauchy-integral.md`, `articles_physics/the-parabolic-dirac-operator-and-the-fourier-reformulation-of-maxwells-equations.md`.

## 3. Null Fields, Twistors and Nonlinear Programmes

**Null fields and the shear-free congruence.** A null field has $\langle\tilde F\rangle_{\natural}=0$, so $\tilde F$ is a zero divisor. Two classical results join the algebraic statement:

**Bateman's representation**: every real null solution of the source-free equations is, locally, the real part of an exterior product of two eikonal gradients, $C=d\alpha\wedge d\beta$ with $\partial\alpha\!\cdot\!\partial\beta=0$.

**The Mariot–Robinson theorem**: the principal null direction of a null field is tangent to a shear-free congruence of null geodesics.

**The non-trivial claim.** The corpus's programme states that the congruence is primary and the field secondary. The join shows that the association already exists in *linear* Maxwell theory, where it constrains neither the profile nor the singularity; what the nonlinear system adds is the construction of the field from the congruence and the location of the singularity.

**Congruence twistors.** The twistor of a congruence is the pair of spinors of the algebra that encodes its direction and its shear. The corpus generates the fields of a congruence from its twistor and checks that the result is null and source-free.

**The boost of a plane wave.** A plane wave has a null momentum $\tilde P_\Phi=\frac{\omega}{c}(i+\vec u_\Phi)$ with $\langle\tilde P_\Phi\rangle_{\natural}=0$. A boost acts on it as a rotation times a dilation:

$$
\tilde P_{\Phi,2}=\tilde U_{\Psi,\mathrm b}\tilde P_\Phi\tilde U_{\Psi,\mathrm b}^{*}=\exp(d)\,\tilde u\,\tilde P_\Phi\,\tilde u^{*},
$$

because $(i+\vec u_\Phi)$ is an eigenvector of the left multiplication by $\vec u_\Phi$ with eigenvalue $i$. This one-line eigenrelation is the reason the boost of a null field is a rotation and a scaling: the null direction is an eigenvector, so the boost cannot change it.

**Shock electromagnetic waves.** Three regimes are separated, and the separation is the result. Linear Maxwell in vacuum has **no** shocks: the equations are linear and non-dispersive, so smooth data stay smooth. A nonlinear medium, with $\epsilon$ or $\mu$ depending on $|\tilde F|$, can steepen into a discontinuity. A plasma can form shock-like structures through the coupling to matter. Only the first regime is the linear biquaternion Maxwell system; the other two need a material extension, and the corpus says so.

**The nonlinear programmes.** Two are recorded as external programmes, and the corpus marks them as such.

*The algebrodynamical programme* (Kassandrov type) generates fields from the implicit condition

$$
\boxed{\;\Bigl(\frac{\partial\Sigma}{\partial z_0}\Bigr)^{2}-\Bigl(\frac{\partial\Sigma}{\partial z_1}\Bigr)^{2}-\Bigl(\frac{\partial\Sigma}{\partial z_2}\Bigr)^{2}-\Bigl(\frac{\partial\Sigma}{\partial z_3}\Bigr)^{2}=0\;}
$$

with the self-quantisation condition

$$
\boxed{\;ϙ=\frac{N}{4},\quad N\in\mathbb{Z}\;}
$$

and an induced causal geometry with $\vartheta=-\frac{q}{8\pi^{2}c^{2}M^{2}}$.

*The electro-gravimagnetic programme* (Alexeyeva type) identifies magnetic charge with gravitational mass. Its non-trivial content is the stress pseudotensor and the Cauchy theory; its identification is marked as a hypothesis of the author and not a consequence of the algebra.

**Superluminal and subluminal waves.** The corpus records the existence of both in the biquaternionic formulation and states the condition that separates them: the sign of the norm of the wave four-vector.

**The members of *Null Fields, Radiation and Congruences* without a block.** `exercise-the-retarded-potentials-and-the-greens-function`. Exercises and programmes: each is reachable, none carries a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/null-electromagnetic-fields-and-the-shear-free-congruence.md`, `articles_physics/congruence-twistors-and-the-fields-they-generate.md`, `articles_physics/the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation.md`, `articles_physics/shock-electromagnetic-waves.md`, `articles_physics/the-algebrodynamical-programme-nonlinear-cauchy-riemann-conditions-self-quantized-charge-and-induced-causal-geometry.md`, `articles_physics/the-electro-gravimagnetic-field-and-the-magnetic-charge-mass-hypothesis.md`, `articles_physics/subluminal-and-superluminal-electromagnetic-waves-in-biquaternionic-form.md`.

## 4. Sources, Forces and Radiation

**The Lorentz force.**

$$
\frac{d\vec\pi}{dt}=ϙ\bigl(\vec E+\vec v\times\vec B\bigr),
$$

and in the algebra the force is the vector part of a product of the field with the current. The non-trivial claim is that the force density is one element of $\mathbb{B}_\Phi$ whose scalar part is the power and whose vector part is the force.

**Radiation from accelerated charges.** The retarded potential is the convolution with the Green's function; the radiation field is the $1/r$ part; the angular distribution is

$$
\frac{dP}{d\Omega}\propto|\vec u_n\times(\vec u_n\times\dot{\vec v})|^{2}.
$$

The corpus writes the whole chain (Liťnard–Wiechert potential, field, power) in the algebra and checks that the result is the Larmor formula in the non-relativistic limit.

**The moving charge.** The field of a uniformly moving charge is the boost of the Coulomb field. In the algebra this is a congruence, and the result is the Heaviside ellipsoid: the field lines are radial in the rest frame and compressed in the direction of motion by the factor $\sqrt{1-v^{2}/c^{2}}$.

**The complex-displaced singularity and the circle electron.** The corpus displaces the singular set off $\mathbb{B}_\Phi$, into the complex extension of space, and the singularity becomes a **circle**. The field of the ring acquires an intrinsic magnetic-type component (the *mesomagnetic* component of Gsponer and Hurni), and Lanczos's self-energy is the finite difference of two separately divergent energies. The model is marked as a model: the finite self-energy is a result of the construction, not a prediction of the algebra.

**The members of *Deformations, Speculative Sectors and External Programmes* without a block.** `maxwells-theory-on-non-commutative-spaces-and-quaternions`, `nonlinear-maxwell-equations-in-biquaternionic-form`, `harmonic-elementary-particles-and-the-periodic-system-of-atoms`, `the-ether-and-photons-in-the-electro-gravimagnetic-programme`. Exercises and programmes: each is reachable, none carries a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/the-lorentz-force-in-biquaternion-form.md`, `articles_physics/radiation-from-accelerated-charges-in-biquaternionic-form.md`, `articles_physics/exercise-the-electromagnetic-field-of-a-uniformly-moving-charge.md`, `articles_physics/the-complex-displaced-singularity-and-the-circle-electron.md`.

## 5. The Lagrangian Articles of This Category

**Why this block.** The electromagnetic field has one action in this family and twelve coupled actions that use it, and the coupled ones are where the category's central sentence lives: the connection's equation is integrable because the matter's current is conserved.

**The free field and the assembly.**

- *The Lagrangian and the Electromagnetic Field* — one term; its sign and its reality; Gauss's law as a constraint; the potential's longitudinal part is not a degree of freedom.
- *The Lagrangian and Quantum Electrodynamics* — the assembly of the Dirac action with the covariant derivative and the Maxwell term; two equations, one current, one constant.

**The coupled scalar, spinor and vector.**

- *The Lagrangian and the Coupled Klein–Gordon Equation* — the two equations cannot contradict, because the connection's equation is integrable exactly when the current is conserved.
- *The Lagrangian and the Coupled Klein–Gordon Equation in Polar Variables* — minimal coupling is a shift of the bracket.
- *The Lagrangian and the Coupled Klein–Gordon Equation in Momentum Space* — the matter's stationarity and the connection's are one question at one mode.
- *The Lagrangian and the Coupled Klein–Gordon Equation in the Non-Quantum Limit* — the covariant transport survives the deletion unchanged.
- *The Lagrangian and the Coupled Dirac Equation* — why the coupling is forced rather than chosen.
- *The Lagrangian and the Coupled Dirac Equation in Polar Variables* — the bracket expansion and the constraint structure in the chart.
- *The Lagrangian and the Coupled Dirac Equation in Momentum Space* — the curvature is the term that cannot be a number.
- *The Lagrangian and the Coupled Dirac Equation in the Non-Quantum Limit* — the coupling's reach after the truncation.
- *The Lagrangian and the Coupled Proca Equation* — the field term and the charge.
- *The Lagrangian and the Coupled Proca Equation in Polar Variables* — the mass term is a function of the frame.
- *The Lagrangian and the Coupled Proca Equation in Momentum Space* — the two terms transform differently.
- *The Lagrangian and the Coupled Proca Equation in the Non-Quantum Limit* — the coupling reaches the constraint and not the mass.

**The charged fluids.**

- *The Lagrangian and the Charged Spin-Zero Fluid* — the vorticity is the field strength.
- *The Lagrangian and the Charged Spin-Half Fluid* — norms survive and the vorticity stays the frame's.
- *The Lagrangian and the Charged Spin-One Fluid* — what the mass term still does once the connection is present, and what the carrier's doubling costs.
- *The Lagrangian and the Charged Schrödinger Fluid* — the coupling supplies the Clebsch structure.

**One limit that closes the Larmor question.**

- *The Lagrangian and the Pauli Equation* — $g=2$ is a ratio of two currents produced by the limit, not a parameter anyone chose; the error term is displayed.

**What the new slots change in this summary.** The constraint slot states that Gauss's law is the action's content and the representative choice is a representative's selection, so the two are not interchangeable; the summary above treats them as one mechanism in places. The current slot states that no free charge exists in the vacuum theory and that the sign of the source is a convention, which is the distinction the category's sign discussion needs.

## Summary

**The category in five formulas.**

$$
\tilde F=i\sqrt{\epsilon}\,\vec E-\sqrt{\mu}\,\vec H,\qquad
\tilde\nabla_\Phi\tilde F=-\sqrt{\mu}\,\tilde J_\Phi,\qquad
\mathrm{Vect}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde A_\Phi\bigr)=\sqrt{\mu}\,\tilde F,
$$

$$
\langle\tilde F\rangle_{\natural}=\sum_{k\in\{x,y,z\}}\bigl(i\sqrt{\epsilon}E_k-\sqrt{\mu}H_k\bigr)^{2},\qquad
\tilde\Sigma_\Psi=\tfrac12\tilde F\tilde F^{*}=W+\frac{i}{c}\vec S .
$$

**Four results to keep.** The electric half of the field is informational and the magnetic half is material. The two classical invariants are the real and imaginary parts of one norm. A null field is a zero divisor, and its principal direction is tangent to a shear-free congruence. The local transformation of the second kind is a Lorentz transformation.

**Two refusals.** The category does not claim that the algebra predicts the nonlinear programmes; it records them as external. It does not claim that the optical metric is new physics; it states that the metric is read off the norm.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde A_\Phi$ | potential, material sector |
| $\tilde F$ | field strength, pure vector of $\mathbb{B}_V$ |
| $\tilde J_\Phi$ | current |
| $\tilde\Sigma_\Psi$ | energy–momentum element |
| $\epsilon$, $\mu$, $c$, $Z$ | permittivity, permeability, speed, impedance |
| $\nu_\Phi^{\pm}$ | chiral wavenumbers |
| $W$, $\vec S$ | energy density, Poynting vector |

## Further Reading

Core: `maxwells-equations-in-the-biquaternionic-formulation`, `the-field-strength-biquaternion-and-its-invariants`, `electromagnetism-in-media-the-local-complex-structure-at-work`. Traps: `the-boost-of-an-electromagnetic-plane-wave-as-a-rotation-and-a-dilation`, `null-electromagnetic-fields-and-the-shear-free-congruence`, `local-transformations-of-the-first-and-second-kind-in-biquaternionic-form`.
