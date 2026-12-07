# __Internal Summary of the Biquaternion Universe__

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe*, written for an AI agent that must reason inside the framework without reading twenty-seven articles. It gives the objects, the load-bearing formulas, and the non-trivial claims. It gives no proofs: an agent re-derives them. Every formula below is copied from the article named beside it, so any line can be audited in one fetch.

**What the category contains.** The proposal itself, its justification, its cost, its limits, and its conventions. It is the only category of the corpus that is not a physical theory but the frame in which the other eleven categories are written. Everything used later — the element, the two sectors, the four forms, the two actions, the norm, the metric — is fixed here.

**A defect to record.** Twenty-seven articles, counted from the anchors of `physics.md`, of which fifteen carry no block. Seven are argument, history and cost: `a-brief-history-of-biquaternions-in-physics`, `why-complexify-spacetime`, `the-temporal-dimension-why-the-temporal-unit-is-the-identity`, `the-quantum-relativity-tension-and-the-biquaternion-framework`, `the-biquaternion-universe-as-an-improvement-of-the-quaternionic-quantum-theory`, `the-computational-cost-of-biquaternion-arithmetic`, `reading-an-extra-component-the-gursey-default-the-reversion-test-and-the-prior-art-warning`. One states the mass shell in its own words: `the-mass-shell-and-the-scalar-part`. Seven fix the letters and are read as the shelf the whole summary stands on: `algebra-and-element-conventions`, `special-element-conventions`, `frame-and-metric-conventions`, `matrix-representations-conventions`, `operator-and-calculus-conventions`, `reserved-letters-conventions`, `conceptual-conventions`. The structural content of the category is complete without them; the listing of its arguments is not.

**The single structural fact.** The conjugation splits the algebra into two real subspaces, and multiplication by $i$ exchanges them:

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi},\qquad i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi},\qquad i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}\;}
$$

**The non-trivial claim.** The split is canonical and the swap is the algebra's own $i$, so the two sectors are not a choice of basis and not a pair of conventions. The consequence is negative and load-bearing: no complex structure exists on the informational sector, because the only $i$ available carries it out of the sector (obstruction O16). Every later category uses this: relativity is read on $\mathbb{B}_{\Phi}$, quantum physics on $\mathbb{B}_{\Psi}$, and the two are joined only by the swap.

**The one-sentence version.** One algebra, $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, one element per point, and one operation $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$ that serves at once as Lorentz transformation, quantum channel and measurement update; the Lorentzian signs come from $i^{2}=-1$ and not from a metric, and the quantum postulates come from the sector structure and not from axioms.

**How to use it.** Read §1 to §4 for the objects and the formulas. Read §13 before writing anything: it lists the six traps that the corpus has already paid for. Read §14 as the index of the load-bearing identities. The remaining sections are the arguments of the category, each with its obstruction or its price stated.

## 1. The Algebra and the Element

The algebra is the complexification of the quaternions, with basis $e_t=1,\vec e_x,\vec e_y,\vec e_z$:

$$
\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H},\qquad \tilde Q=Q_t\,e_t+Q_x\,\vec e_x+Q_y\,\vec e_y+Q_z\,\vec e_z,\qquad Q_{\imath}=q_{\imath}+iq'_{\imath}\in\mathbb{C},\ q_{\imath},q'_{\imath}\in\mathbb{R}.
$$

The product is the quaternion product with complex coefficients:

$$
\tilde Q_1\tilde Q_2=\bigl(Q_{1t}Q_{2t}-\vec Q_1\!\cdot\!\vec Q_2\bigr)+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2 .
$$

**Eight real coordinates, four complex coefficients.** The element is *not* an array, *not* a column, *not* an ideal. Every article of the corpus is written in this one letter, and a display that needs a matrix is a display about the $2\times2$ image, which is a reading and not the object.

**The product is the only operation.** There is no second product, no bracket assumed, no derivative assumed. Every kinematic and dynamical structure is read from this line.

**Source.** `articles_physics/introduction-to-the-biquaternion-universe.md`, `articles_physics/why-biquaternions.md`.

## 2. The Two Sectors

The conjugation $^{*}$ reverses the vector part and complex-conjugates the coefficients:

$$
\tilde Q^{*}=\bar Q_t\,e_t-\bar Q_x\,\vec e_x-\bar Q_y\,\vec e_y-\bar Q_z\,\vec e_z .
$$

The two sectors are its fixed spaces up to sign:

$$
\mathbb{B}_{\Psi}=\{\tilde Q:\tilde Q^{*}=\tilde Q\}=\{h_t\,e_t+i(h'_x\vec e_x+h'_y\vec e_y+h'_z\vec e_z)\},\qquad
\mathbb{B}_{\Phi}=\{\tilde Q:\tilde Q^{*}=-\tilde Q\}=\{i r'_t\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z\}.
$$

**The split and the swap.** $\mathbb{B}=\mathbb{B}_{\Phi}\oplus\mathbb{B}_{\Psi}$ as real vector spaces, and multiplication by $i$ exchanges them:

$$
i\mathbb{B}_{\Phi}=\mathbb{B}_{\Psi},\qquad i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}.
$$

**This is why there is no complex structure on $\mathbb{B}_{\Psi}$** (obstruction O16): the $i$ that a complex Hilbert space needs is the generator of the swap, so it leaves the sector. An agent must not write $i\tilde H_\Psi$ and call it an element of the same sector.

**The assignment.** The material sector $\mathbb{B}_{\Phi}$ carries relativity; the informational sector $\mathbb{B}_{\Psi}$ carries quantum physics. The assignment is a reading with a warrant, not an axiom: the Lorentzian form is indefinite on $\mathbb{B}_{\Phi}$ and the Hermitian form is positive definite on $\mathbb{B}_{\Psi}$.

**Source.** `articles_physics/introduction-to-the-biquaternion-universe.md`, `articles_physics/the-two-sectors-the-hermitian-split-and-the-four-bridges.md`.

## 3. The Metric, the Interval and the Physical Coordinates

The metric is the identity matrix, and it is read off the product, not postulated:

$$
\delta_{{\imath}{\jmath}}=(1,1,1,1),\qquad \delta_{{\imath}{\jmath}}=\frac{\mathrm{Sc}(e_{\imath} e_{\jmath})}{\mathrm{Sc}(e_{\imath} e_{\imath})} .
$$

The interval is the quaternionic norm of the differential, and the Lorentzian signs come from $i^{2}=-1$:

$$
\langle d\tilde Q\rangle_{\natural}=d\tilde Q\,d\tilde Q^{\natural}=\sum_{\imath} (dQ_{\imath})^2,
$$

$$
\langle d\tilde R_\Phi\rangle_{\natural}=-(dr'_t)^2+dr_x^2+dr_y^2+dr_z^2\quad\text{with } Q_t=icr'_t,
$$

$$
\langle d\tilde Q_\Psi\rangle_{\natural}=dq_t^2-(dq'_x)^2-(dq'_y)^2-(dq'_z)^2 .
$$

**The one substitution.** Writing $Q_t=ict'$ and $Q_k=ix'_k$ on $\mathbb{B}_{\Phi}$ turns the positive-definite tuple $(ct',x',y',z')$ into the Minkowski interval; the four coordinates of the tuple never change sign, and no index is raised or lowered. The material reading writes

$$
\tilde R_\Phi=i c t'\,e_t+x'\,\vec e_x+y'\,\vec e_y+z'\,\vec e_z ,
$$

while the informational reading keeps reality on $ct'$ and puts $i$ on the space:

$$
\tilde H_\Psi=ct'\,e_t+i(x'\vec e_x+y'\vec e_y+z'\vec e_z).
$$

**The temptation to refuse.** Absorbing the $i$ into $g=\mathrm{diag}(-1,1,1,1)$ recovers the textbook Clifford metric $\{\gamma'_{\imath},\gamma'_{\jmath}\}=2g_{{\imath}{\jmath}}I_4$ with $\gamma'=i\gamma$, and it is equivalent. The article lists seven costs of that choice; the decisive one is that the sign stops being auditable by squaring.

**The two light cones.** $\mathbb{B}_{\Phi}$ carries $(dr'_t)^2=dr_x^2+dr_y^2+dr_z^2$; $\mathbb{B}_{\Psi}$ carries $dq_t^2=(dq'_x)^2+(dq'_y)^2+(dq'_z)^2$.

**Source.** `articles_physics/the-unit-metric-in-the-biquaternion-universe.md`, `articles_physics/the-local-complex-structure-and-the-speed-of-light.md`.

## 4. The Two Actions and the Interlock of the Brackets

One operation serves three purposes:

$$
\Gamma_{\tilde Q_1}(\tilde Q_2)=\tilde Q_1\,\tilde Q_2\,\tilde Q_1^{*}.
$$

Read with $\tilde Q_1$ a unit-norm biquaternion, it is the Lorentz transformation. Read with $\tilde Q_1$ a state or a Kraus element, it is a quantum operation. Read at measurement, it is the update.

**The interlock.** The commutator lands in one sector and the anticommutator in the other:

$$
[\tilde Q_1,\tilde Q_2]\in\mathbb{B}_{\Phi},\qquad \{\tilde Q_1,\tilde Q_2\}\in\mathbb{B}_{\Psi}.
$$

**Why this is the central structural fact.** The Lie algebra of the Lorentz group is a subspace of the *material* sector, so the symmetry of spacetime and the anti-symmetry of the quantum commutator are one statement. For two material elements the commutator is the cross product:

$$
[\tilde R_{\Phi,1},\tilde R_{\Phi,2}]=2\,\vec r_{\Phi,1}\times\vec r_{\Phi,2}.
$$

**Warning.** The sector split is not an algebra grading: $\mathbb{B}_{\Psi}\mathbb{B}_{\Psi}\not\subseteq\mathbb{B}_{\Psi}$ (O15). Products are read through commutators or through the trace.

**Source.** `articles_physics/ai-physics-review.md`, `articles_physics/the-algebraic-vocabulary-element-conjugations-six-subspaces-and-two-ledgers.md`.

## 5. The Four Forms

Four forms are carried by the twelve products. The two that the physics uses constantly:

$$
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=\sum_{\imath} Q_{1{\imath}}\bar Q_{2{\imath}},
\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=\sum_{\imath} Q_{1{\imath}}Q_{2{\imath}}.
$$

The first is the Hermitian (positive-definite) pairing; the second is the quaternionic (indefinite) form. On the sectors:

$$
\langle\tilde H_{\Psi,1},\tilde H_{\Psi,2}\rangle_{*}=h_{t,1}h_{t,2}+\vec h_{\Psi,1}\!\cdot\!\vec h_{\Psi,2}\ge 0
\quad\text{on the cone},
$$

$$
\langle\tilde R_\Phi\rangle_{\natural}=-{r'_t}^2+r_x^2+r_y^2+r_z^2 .
$$

**The rule.** A positive number is obtained from a state with $\langle\cdot,\cdot\rangle_{*}$; a mass shell is obtained from a momentum with $\langle\cdot\rangle_{\natural}$. Confusing the two is the most common error an agent can make in this corpus (see §13).

**The trace reading.** In the $2\times2$ image,

$$
\mathsf M_2(\tilde H_\Psi)=h_t I_2+\vec h_\Psi\!\cdot\!\boldsymbol\sigma,\qquad
\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}(\tilde Q),
$$

so twice the scalar part *is* the matrix trace, and the Born denominator is a trace.

**Source.** `articles_physics/product-and-form-conventions.md`, `articles_physics/norm-and-pairing-conventions.md`, `articles_physics/the-four-products-composition-probability-causality-and-the-indefinite-form.md`.

## 6. Why the Material Sector Carries Relativity

**The group is forced by the norm.** The Lorentz group is exactly the group of unit-norm biquaternions acting by congruence:

$$
SL(2,\mathbb{C})\cong\{\tilde U_{\mathrm{lor}}\in\mathbb{B}:\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t\},\qquad
\tilde R_\Phi\longmapsto\tilde U_{\mathrm{lor}}\,\tilde R_\Phi\,\tilde U_{\mathrm{lor}}{}^{*}.
$$

The norm is preserved because the norm is multiplicative:

$$
\langle\tilde U\tilde R\tilde U^{*}\rangle_{\natural}=\langle\tilde U\rangle_{\natural}\langle\tilde R\rangle_{\natural}\langle\tilde U^{*}\rangle_{\natural}=\langle\tilde R\rangle_{\natural}.
$$

**The consequence.** The Lorentz group is not assumed and then represented; it is the group of the algebra's own norm. The interval, the light cone, the four-velocity with $\langle\tilde U_{\mathrm{lor}}\rangle_{\natural}=-c^{2}$, and the field strength are chapters of the same multiplication table. The electric and magnetic parts of a field are the two halves of a bivector, not two vectors glued by a tensor.

**Source.** `articles_physics/why-biquaternions.md`, `articles_physics/the-lorentz-group-as-biquaternion-norm-automorphisms.md`.

## 7. Why the Informational Sector Carries Quantum Physics

**Observables.** Only Hermitian elements have real spectra and a positive cone. The observables are the elements of $\mathbb{B}_{\Psi}$; a material element of $\mathbb{B}_{\Phi}$ is represented by its Hermitian image.

**States.** The state is a positive Hermitian element of unit trace:

$$
\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_\Psi),\qquad |\vec s_\Psi|\le 1,\qquad \mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=\tfrac12 .
$$

The pure states are the idempotents on the cone boundary:

$$
\tilde\Pi_{\mathrm{id}}=\tfrac12(e_t\pm i\vec u_{\mathrm r}),\qquad \tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}},\qquad \tilde\Pi_{\mathrm{id}}^{*}=\tilde\Pi_{\mathrm{id}},\qquad \langle\tilde\Pi_{\mathrm{id}}\rangle_{\natural}=0 .
$$

**The Born weight is a trace pairing, not a postulate:**

$$
p=\frac{\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*}}{\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}}
=\frac{\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})}{\mathrm{Sc}(\tilde{Ϛ}_{\Psi})}
=h_t+\vec s_\Psi\!\cdot\!\vec h_\Psi .
$$

**Why this matters.** The probability is $\tfrac12(1+\vec s\cdot\vec u_h)$ in the usual language, and here it is the scalar part of a product of two elements of one sector. The Born rule is therefore a computation inside the algebra, and the state space is the sector's positive cone.

**The boost.** A boost rotor is Hermitian, of unit biquaternion norm, and *not* $*$-unitary:

$$
\tilde U_{\mathrm b}=\cosh\tfrac{\theta_{\mathrm{rpd}}}{2}\,e_t+i\sinh\tfrac{\theta_{\mathrm{rpd}}}{2}\,\vec u_{\mathrm b},
\qquad
\tilde U_{\mathrm r}=\cos\tfrac{\theta_{\mathrm{axr}}}{2}\,e_t+\sin\tfrac{\theta_{\mathrm{axr}}}{2}\,\vec u_{\mathrm r}.
$$

The rotation is a real quaternion, hence $*$-unitary and of unit norm:

$$
\mathrm{U}(2)\cap\mathrm{SL}(2,\mathbb{C})=\mathrm{SU}(2).
$$

**The consequence that is quoted everywhere in the corpus.** Rotations are channels; boosts are not. A boost preserves the sector, the cone and the norm, and moves the state off the normalisation slice:

$$
\mathrm{Sc}\bigl(\tilde U_{\mathrm b}\tilde{Ϛ}_{\Psi}\tilde U_{\mathrm b}^{*}\bigr)=\tfrac12\bigl(\cosh\theta_{\mathrm{rpd}}+s_{\Psi\parallel}\sinh\theta_{\mathrm{rpd}}\bigr),\qquad
N'=\frac{N}{\bigl(\cosh\theta_{\mathrm{rpd}}+s_{\Psi\parallel}\sinh\theta_{\mathrm{rpd}}\bigr)^{2}} .
$$

**The read Bloch radius on the maximally mixed state.** It is $\tanh$ of the rapidity:

$$
|\vec s_\Psi|'=\tanh\theta_{\mathrm{rpd}} .
$$

**Source.** `articles_physics/ai-physics-review.md`, `articles_physics/states-observables-and-the-born-weight.md`.

## 8. Thermality Without the Wick Rotation

The Gibbs state is a congruence of the centre:

$$
\tilde{Ϛ}_{\Psi}(\beta)=\frac{e^{-\beta\tilde H_\Psi}}{\operatorname{tr}e^{-\beta\tilde H_\Psi}} .
$$

On a thermal axis the radius and the norm are

$$
|\vec s_\Psi|=\tanh\Theta,\qquad N=\tfrac14\operatorname{sech}^{2}\Theta ,
$$

and the inverse temperature is a rapidity that a boost translates additively:

$$
\Theta\longmapsto\Theta-\theta_{\mathrm{rpd}},\qquad \beta\longmapsto\beta-\frac{\theta_{\mathrm{rpd}}}{|\vec h_\Psi|} .
$$

**The non-trivial claims.** No Wick rotation is performed: imaginary time is a coordinate of the algebra, not an analytic continuation. The Gibbs path is a transversal to the unitary orbits, not one of them. The Curie law for the Bloch radius is recovered with an error of order $\Theta^{2}/3$, and it saturates.

**Source.** `articles_physics/inverse-temperature-as-a-rapidity-translation-addition-and-the-common-bound.md`, `articles_physics/the-gibbs-path-is-not-a-group-orbit.md`, `articles_physics/curies-law-for-the-bloch-radius-expansion-error-and-saturation-expansion-error-and-saturation.md`, `articles_physics/the-thermal-circle-inverse-temperature-is-an-inverse-time.md`.

## 9. One Identity, Four Conservation Laws

The identity: a $*$-unitary conjugation fixes the trace and the determinant of every element.

$$
2\,\mathrm{Sc}\,\tilde Q=2Q_t,\qquad \langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$

Read on $\mathbb{B}_{\Phi}$, the trace is energy and the norm is mass; read on $\mathbb{B}_{\Psi}$, the trace is normalisation and the norm is information:

$$
\operatorname{Tr}\tilde P_\Phi=2iE/c,\qquad \langle\tilde P_\Phi\rangle_{\natural}=-m^{2}c^{2},
$$

$$
2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=1,\qquad \langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}=\tfrac14\bigl(1-r^{2}\bigr).
$$

**The non-trivial part.** Energy is conserved and frame-dependent; mass is conserved and frame-independent. Mass is non-additive because of the cross term:

$$
E=mc^{2}\cosh\theta_{\mathrm{rpd}} .
$$

**The verdict on $h_0$.** The corpus has no quantum of information. The four candidate readings of a constant $h_0$ are examined and none is kept.

**Source.** `articles_physics/energy-and-information-four-conservation-laws-from-one-identity.md`.

## 10. The Mass Shell and the Scalar Part: the Asymmetry

One polynomial on two planes:

$$
\mathcal{N}=\langle\tilde Q\rangle_{\natural}=-m^{2}c^{2}\ \text{on }\mathbb{B}_{\Phi},\qquad
\mathcal{N}=\tfrac14\bigl(1-|\vec s_\Psi|^{2}\bigr)\ \text{on }\mathbb{B}_{\Psi}.
$$

**What a congruence preserves.** On the material plane, both the definition and the group fix the norm, so mass is fixed. On the informational plane, only the definition fixes the norm; the group moves the scalar part. A boost at $\theta=+0.4$, $\Theta=0.8$ sends $2\,\mathrm{Sc}$ to $0.808317724032$, while $\mathcal{N}$ stays fixed.

**The two traps.** $\mathcal{N}=0$ means *pure* on one plane and *null* on the other. The Hermitian form gives $\tfrac12$ on both an idempotent and the centre, so a value of $\tfrac12$ does not identify a state.

**Source.** `articles_physics/the-mass-shell-and-the-scalar-part-what-a-congruence-preserves.md`.

## 11. The AXF Display

The axis-free frame is built in the coefficient basis and its multiplication constants are its entries:

$$
e_{\imath} e_{\jmath}=\sum_\rho\varepsilon_{{\imath}{\jmath}}^{\ \ \rho}e_\rho,\qquad \varepsilon_{{\imath}{\jmath}}^{\ \ \rho}\in\{0,+1,-1\}.
$$

The ten properties: integer entries, signed permutations, orthogonality, entries equal to the structure constants, transpose equal to quaternion conjugation, real diagonal stitch $R=DL^{\mathsf T}D$ with $D=\operatorname{diag}(1,-1,-1,-1)$, quaternion group on $\mathbb{R}^{4}$, cyclic symmetry, the real slice, determinant one. Uniqueness holds among signed-permutation frames.

**The non-trivial claim.** The array is a conjugacy class, not an operator; the operator is unique. The Pauli and gamma displays are refused because each carries a direction in its notation, and the covariance test makes that direction visible.

**Source.** `articles_physics/the-axf-matrices-axis-free-integer-entries.md`.

## 12. What the Algebra Cannot Do

Twenty-three obstructions, certified, each with its locus and its remedy. The six an agent meets most often:

| Obstruction | Locus | Remedy |
|---|---|---|
| O2 no central split | the only central idempotents are $0$ and $e_t$ | adjoin a label algebra |
| O5 norm indefinite on $\mathbb{B}_{\Psi}$ | inertia $(1,3)$ | use the Hermitian form for positivity |
| O11 zero divisors | the algebra is four-complex-dimensional | none needed; the cone is where the reading stops |
| O14 the unit is forced central | norm preservation for all $\tilde H_\Psi$ | accept the complex scalar field |
| O22 multiplication is chirality-blind | one element acts identically on both chiral parts | carry the exchange by a right multiplication and a direction |
| O18 no time, no Hamiltonian | inner derivations only | import the dynamics; use a channel semigroup for thermodynamics |

The full list runs O1 to O23. **The reading of O12** is the live one for the programme: no commutator has a central value in a finite matrix algebra, so the canonical commutation relation is recovered only after the Fourier transform, where the algebra stays finite and the carrier becomes a direct integral of copies.

**Source.** `articles_physics/what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions.md`.

## 13. Six Traps for an Agent

**Trap 1 — wrong form.** A modulus $|\tilde Q|$ is not a norm of a state, and the indefinite norm is not a probability. Use $\langle\cdot,\cdot\rangle_{*}$ for anything that must be positive.

**Trap 2 — the $i$ that leaves the sector.** $i\tilde H_\Psi\in\mathbb{B}_{\Phi}$. A complex structure on the informational sector does not exist inside the algebra (O16).

**Trap 3 — the product preserves the wrong thing.** $\mathbb{B}_{\Psi}$ is not closed under multiplication (O15). A statement about a product of two states must be recast as a commutator, a trace, or an anticommutator.

**Trap 4 — a boost is not a channel.** $\tilde U_{\mathrm b}$ is not $*$-unitary. It rescales the trace and the norm by the same factor and moves the state off the slice. Only rotations are channels.

**Trap 5 — the split is not canonical.** The split of an element into the two parts is canonical, but the split of $\mathbb{B}_{\Phi}$ into temporal and spatial directions is not (O17). Any reading that singles out an axis must declare the axis and then check invariance.

**Trap 6 — no scale.** Every relation is scale-free (O20). Mass and the scales of action, speed and temperature are imported, never derived — which is why they read $1$.

## 14. The Load-Bearing Identities

| Name | Formula | Where used |
|---|---|---|
| Element | $\tilde Q=Q_t e_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ | everywhere |
| Product | $Q_{1t}Q_{2t}-\vec Q_1\!\cdot\!\vec Q_2+Q_{1t}\vec Q_2+Q_{2t}\vec Q_1+\vec Q_1\times\vec Q_2$ | everywhere |
| Conjugation | $\tilde Q^{*}=\bar Q_t e_t-\bar Q_k\vec e_k$ | sectors |
| Hermitian form | $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | states, Born weight |
| Quaternionic form | $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ | interval, mass |
| Interval | $\langle d\tilde R_\Phi\rangle_{\natural}=-(dr'_t)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$ | relativity |
| Action form | $\Gamma_{\tilde Q_1}(\tilde Q_2)=\tilde Q_1\tilde Q_2\tilde Q_1^{*}$ | Lorentz action, channels |
| Group | $\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t$ | $SL(2,\mathbb{C})$ |
| State | $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_\Psi)$ | quantum sector |
| Born weight | $p=\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})=h_t+\vec s_\Psi\!\cdot\!\vec h_\Psi$ | measurement |
| Interlock | $[\cdot,\cdot]\in\mathbb{B}_{\Phi}$, $\{\cdot,\cdot\}\in\mathbb{B}_{\Psi}$ | sector logic |
| Trace | $\operatorname{tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$ | Born denominator |
| Gibbs | $\tilde{Ϛ}_{\Psi}(\beta)=e^{-\beta\tilde H_\Psi}/\operatorname{tr}e^{-\beta\tilde H_\Psi}$ | thermality |
| Thermal radius | $|\vec s_\Psi|=\tanh\Theta$, $N=\tfrac14\operatorname{sech}^{2}\Theta$ | thermality |

**The two numbers to remember.** The radius of the read Bloch vector after a boost is $\tanh\theta_{\mathrm{rpd}}$, and the impurity along a thermal axis is $\tfrac14\operatorname{sech}^{2}\Theta$.

## 15. The Conventions Set

Nine articles fix what every other category assumes. An agent that writes outside this set produces a notation the corpus cannot read.

| Article | Fixes |
|---|---|
| Algebra and Element Conventions | the basis, the coefficients, the six subspaces, the conjugations |
| Product and Form Conventions | the twelve products and their names, the four forms |
| Norm and Pairing Conventions | the four norms, the polar word, the three pairings |
| Special Element Conventions | the central map, root, idempotent, nilpotent |
| Frame and Metric Conventions | the $\mathbb{B}$ frame against the $\mathbb{B}_{\Phi}$ frame, the Clifford map |
| Matrix Representations Conventions | the $M_2(\mathbb{C})$ and $M_4(\mathbb{C})$ images, the switch between them, the rule on Pauli and gamma |
| Operator and Calculus Conventions | the left and right derivative operators, the two first-order equations, the transposed gradient |
| Index and Notation Conventions | the upper and low marks, the caret, the labels, the subscripts |
| Physics Units and Common Elements Conventions | the units, the standard elements $\tilde R_\Phi$, $\tilde U_{\mathrm{lor}}$, $\tilde{Ϛ}_{\Psi}$ |

**The label rule that catches agents.** The subscript names a *role*, not a person or a place: $\mathrm{sp}$ on the spinor, $\mathrm{mhv}$ on the amplitude, $\mathrm{gco}$ on the locally covariant operator, $\mathrm{rpd}$ on the rapidity, $\mathrm{axr}$ on the rotation angle, $\mathrm{pha}$ on the phase, $\mathrm{fop}$ on the Fock operator.

## 16. The Price and the Empirical Status

**What is claimed.** The framework restates established physics in one algebra, and adds results of its own in both physics and mathematics. The table of established results in `ai-physics-review.md` has eighteen rows; the new results are the sector identification, the Born rule from the trace pairing, the Lorentz action on the informational sector, thermality without the Wick rotation, the Wick rotation as a change of reality condition, the local complex structure, the two clocks, the sesqualgebras, the twelve structures and the Bochner theorem.

**What is not claimed.** No prediction distinguishes the framework from standard physics today. The empirical article states the null hypothesis in the form

$$
a_{\text{framework}}=0,\qquad a_{\text{measured}}\approx1.1597\times10^{-3},
$$

and explains why agreement is not confirmation. Candidate tests are listed, and none is decisive.

**The ceiling.** No $\mathfrak{su}(3)$ from the vector units; no gravitational dynamics derived; no arrow of time; no measurement problem solved. The two-sector reading organises these programmes; it does not close them.

**Source.** `articles_physics/the-empirical-status-of-the-biquaternion-framework.md`, `articles_physics/why-biquaternions.md`.

## Summary

**The category in one block.** The element $\tilde Q=Q_te_t+\vec Q$ over $\mathbb{B}=\mathbb{C}\otimes\mathbb{H}$. The conjugation splits $\mathbb{B}$ into $\mathbb{B}_{\Phi}$ (material, anti-Hermitian) and $\mathbb{B}_{\Psi}$ (informational, Hermitian), swapped by $i$. The norm $\langle\tilde Q\rangle_{\natural}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ gives the interval $-(dr'_t)^{2}+dr_x^{2}+dr_y^{2}+dr_z^{2}$ on the material sector, and the Hermitian form $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ gives the positive pairing on the informational sector. The one action $\tilde Q_1\tilde Q_2\tilde Q_1^{*}$ is the Lorentz transformation, the quantum channel and the measurement update. Unit norm defines $SL(2,\mathbb{C})$; the state is $\tfrac12(e_t+i\vec s)$; the Born weight is $h_t+\vec s\!\cdot\!\vec h$; the boost is not $*$-unitary while the rotation is; the thermal radius is $\tanh\Theta$. The price is twenty-three certified obstructions and one admitted scale-free algebra.

**What an agent should carry away.** Four lines: the element, the product, the two forms, the one action. Everything else in the corpus is a reading of those four.

**What the category refuses.** Three refusals carry the rest. There is no complex structure on the informational sector: the only $i$ is the generator of the swap and leaves the sector (O16). There is no canonical split of the material sector into a temporal and a spatial direction: the split of an element into its two parts is canonical, the split of $\mathbb{B}_{\Phi}$ into time and space is not (O17). There is no Hamiltonian and no generator of time translation inside the algebra: the inner derivations supply none, so the dynamics is imported and only the channel semigroup gives thermodynamics (O18). The twenty-three obstructions of §12 are these three, applied twenty times.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | material (anti-Hermitian) and informational (Hermitian) sectors |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the four units, $e_t=1$ |
| $\tilde Q^{*}$ | conjugation: $\bar Q_t e_t-\bar Q_k\vec e_k$ |
| $\tilde Q^{\natural}$ | the same conjugation without the complex conjugate |
| $\langle\cdot,\cdot\rangle_{*}$ | Hermitian form $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ |
| $\langle\cdot\rangle_{\natural}$ | quaternionic norm $\tilde Q\tilde Q^{\natural}$ |
| $\Gamma_{\tilde Q_1}$ | the congruence $\tilde Q_2\mapsto\tilde Q_1\tilde Q_2\tilde Q_1^{*}$ |
| $\tilde{Ϛ}_{\Psi}$ | state, $\tfrac12(e_t+i\vec s_\Psi)$ |
| $\tilde\Pi_{\mathrm{id}}$ | idempotent, $\tfrac12(e_t\pm i\vec u)$ |
| $\theta_{\mathrm{rpd}}$, $\theta_{\mathrm{axr}}$ | rapidity, rotation angle |
| $\Theta$ | thermal rapidity, $\beta|\vec h_\Psi|$ |
| $N$ | $\langle\tilde{Ϛ}_{\Psi}\rangle_{\natural}$ |

## Further Reading

Read in this order for a working grasp: `introduction-to-the-biquaternion-universe`; `the-two-sectors-the-hermitian-split-and-the-four-bridges`; `the-unit-metric-in-the-biquaternion-universe`; `ai-physics-review`; `index-and-notation-conventions`; `what-the-biquaternion-algebra-cannot-do-a-catalogue-of-algebraic-obstructions`. Then, before writing in any other category, `product-and-form-conventions` and `physics-units-and-common-elements-conventions`.
