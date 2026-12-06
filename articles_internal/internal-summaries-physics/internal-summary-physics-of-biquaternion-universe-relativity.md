# __Internal Summary of Biquaternion Universe Relativity__

## Introduction

**What this file is.** A compressed map of the category *Biquaternion Universe Relativity*, the second largest category of the physics corpus with one hundred articles. It gives the objects, the formulas that carry the results, and the non-trivial claims. Proofs are omitted: an agent re-derives them. Every formula is copied from the source article named in the section.

**What the category does.** It rewrites special relativity in the algebra, without matrices. The Lorentz group is the group of unit-norm biquaternions. The interval is the quaternionic norm. The sign is $i^{2}=-1$. It then adds what standard relativity does not have: the same group acting on the informational sector, where the boost is not a channel, the read radius is $\tanh\theta_{\mathrm{rpd}}$, and the inverse temperature is a rapidity.

**The four menu subsections and what each settles.**

| Subsection | Settles |
|---|---|
| The Biquaternion Universe and Its Objects | the element, the four forms and norms, the partition into four regimes, the carriers, the operators, the derivative |
| The Lorentz Transformation | the rotor, the group, the generators, the decompositions, the representations, the larger groups |
| The Lorentz Transformation on the Material Sector | four-vectors, the mass shell, the null cone, the observer's frame and measurements, Wigner's classification, the mechanics and the eigenspinor |
| The Lorentz Transformation on the Informational Sector | observables and states, the Born weight, the Bloch ball and its metrics, the Wigner rotation, thermality |

**The single structural fact.** The interval is the norm of the material element, and the Lorentz group is the group of unit-norm elements:

$$
\boxed{\;N(\tilde R_\Phi)=-{r'_t}^{2}+r_x^{2}+r_y^{2}+r_z^{2},\qquad \tilde R_\Phi\mapsto\tilde U_{\mathrm{lor}}\tilde R_\Phi\tilde U_{\mathrm{lor}}^{*},\quad N(\tilde U_{\mathrm{lor}})=1\;}
$$

**The non-trivial claim.** The Lorentzian signs are $i^{2}=-1$ and not a metric convention: the norm is positive definite on $\mathbb{R}^{4}$ and turns indefinite when the temporal coordinate is the imaginary one. So the group is not imposed on the interval — it is the set of elements the norm preserves — and the four products of §2 are the four ways the same element can be read.

**The one-sentence version.** Take $\tilde Q\in\mathbb{B}$, keep the norm, and all of special relativity follows; apply the same action to the Hermitian sector, and the whole of the quantum kinematics of a spin-$\tfrac12$ state follows as a second reading of one group.

## 1. The Element, the Six Subspaces, the Two Ledgers

$$
\tilde Q=Q_t\,e_t+Q_x\,\vec e_x+Q_y\,\vec e_y+Q_z\,\vec e_z,\qquad Q_{\imath}\in\mathbb{C}.
$$

| Subspace | Condition | $\dim_{\mathbb{R}}$ | Physical role in the corpus |
|---|---|---|---|
| $\mathbb{B}_{C}$ (centre) | $\tilde Q^{\natural}=\tilde Q$ | 2 | the scalar part and the second temporal coefficient |
| $\mathbb{B}_{V}$ (vector) | $\tilde Q^{\natural}=-\tilde Q$ | 6 | the Lie algebra of the rotations and boosts |
| $\mathbb{B}_{H}$ | $\bar{\tilde Q}=\tilde Q$ | 4 | the real quaternion slice; a division algebra |
| $\mathbb{B}_{iH}$ | $\bar{\tilde Q}=-\tilde Q$ | 4 | $i\mathbb{B}_{H}$; not a subalgebra |
| $\mathbb{B}_{\Psi}$ | $\tilde Q^{*}=\tilde Q$ | 4 | informational: observables, states, spin generators |
| $\mathbb{B}_{\Phi}$ | $\tilde Q^{\flat}=\tilde Q$ | 4 | material: four-vectors, fields |

**The two ledgers.** Every element is read twice: by its scalar part, $2\,\mathrm{Sc}\,\tilde Q$, which is the matrix trace in the $2\times2$ image, and by its norm, $\langle\tilde Q\rangle_{\natural}$. The material ledger calls them energy and mass; the informational ledger calls them normalisation and information.

**The non-trivial claim.** The six subspaces are exactly six, and the three decompositions of the algebra are exactly three. An agent that invents a seventh is quoting a decomposition that does not exist.

**Source.** `articles_physics/the-algebraic-vocabulary-element-conjugations-six-subspaces-and-two-ledgers.md`, `articles_physics/the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.md` (maths side).

## 2. The Four Products, the Four Forms, the Four Norms

Four forms come from the four ways of taking the scalar part of a product against a conjugation:

$$
P(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2)=Q_{1t}Q_{2t}-(\vec Q_1,\vec Q_2),
$$

$$
N(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)=Q_{1t}Q_{2t}+(\vec Q_1,\vec Q_2),
$$

$$
H(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}+(\vec Q_1,\overline{\vec Q_2}),
$$

$$
\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})=Q_{1t}\overline{Q_{2t}}-(\vec Q_1,\overline{\vec Q_2}).
$$

**The diagonals, and the names.**

$$
P(\tilde Q)=Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2},\quad N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

$$
H(\tilde Q)=|Q_t|^{2}+|\vec Q|^{2},\quad \mathrm{Kr}(\tilde Q)=|Q_t|^{2}-|\vec Q|^{2}.
$$

| Form | Isometry group | Definiteness |
|---|---|---|
| $P$ (plain) | $O_4(\mathbb{C})$ | split on $\mathbb{B}_{\Phi}$ |
| $N$ (quaternionic) | $O_4(\mathbb{C})$ | positive definite on $\mathbb{R}^4$ of coefficients |
| $H$ (Hermitian) | $\mathrm{U}(4)$ | positive definite; $\{H=0\}=\{0\}$ |
| $\mathrm{Kr}$ (Krein) | $\mathrm{U}(1,3)$ | indefinite, inertia $(1,3)$ |

**The sector laws.**

$$
P=-H,\quad \mathrm{Kr}=-N\ \text{on }\mathbb{B}_{\Phi};\qquad P=H,\quad \mathrm{Kr}=N\ \text{on }\mathbb{B}_{\Psi}.
$$

**The non-trivial claims, five of them.**

The norm is multiplicative, so the interval composes:

$$
N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)\,N(\tilde Q_2),\qquad \tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)} .
$$

The multiplicativity is the *multiplicativity of the determinant*, read in the $2\times2$ image.

The only form that can be normalised is $H$-type, because $\{H=0\}=\{0\}$ while $\{N=0\}=\{0\}\cup\mathcal Z$ has the whole zero-divisor cone.

The only measure that survives a product is $N$, and that is why the interval and not the probability is what a Lorentz transformation preserves.

No function is both a mass and a probability: $N$ is indefinite on the sector where $H$ is positive.

The fundamental symmetry $i$ is invisible to all four forms up to sign: $P(i\tilde Q)=-P(\tilde Q)$, $N(i\tilde Q)=-N(\tilde Q)$, $H(i\tilde Q)=H(\tilde Q)$, $\mathrm{Kr}(i\tilde Q)=\mathrm{Kr}(\tilde Q)$.

**The members of *The Biquaternion Universe and Its Objects* without a block.** `introduction-to-the-biquaternion-algebra-physical-interpretations`, `the-axf-matrices-axis-free-integer-entries`, `the-pauli-pair-and-the-gamma-frame-which-statements-survive-conjugation`, `idempotents-ideals-and-observables`, `the-modules-what-the-algebra-acts-on`, `the-spectrum-and-the-two-modes`, `the-four-products-composition-probability-causality-and-the-indefinite-form`, `the-group-of-invertibles-the-cone-and-the-orders`, `the-two-sectors-the-hermitian-split-and-the-four-bridges`, `the-spin-zero-centre-subspace`, `the-spin-half-bispinor-spaces`, `the-spin-one-anti-hermitian-subspace`, `the-operators-of-the-algebra`, `biquaternion-physical-interpretation-of-operator-chirality`, `the-harmonic-analysis-a-change-of-description`, `wave-particle-duality-and-the-fourier-transform`, `the-quadratic-map-and-the-singular-sets`, `the-differentiable-field-one-primary-equation-and-the-linear-sector`. They contribute structure and exercises, not a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/the-four-forms-and-the-four-norms.md`, `articles_physics/the-h-norm-amplitude-and-frame.md`, `articles_physics/the-n-norm-mass-angle-and-the-cone.md`, `articles_physics/the-k-norm-and-the-indefinite-structure.md`.

## 3. The Partition: Two Invariants, Four Regimes

Two independent predicates on one element:

$$
N(\tilde Q)=Q_t^{2}+B^{2},\qquad B^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}.
$$

$$
\Sigma_{11}=\{N\neq0,\ B^{2}\neq0\},\quad \Sigma_{10}=\{N\neq0,\ B^{2}=0\},\quad \Sigma_{01}=\{N=0,\ B^{2}\neq0\},\quad \Sigma_{00}=\{N=0,\ B^{2}=0\}.
$$

Their real dimensions:

$$
\dim_{\mathbb{R}}\Sigma_{11}=8,\qquad \dim_{\mathbb{R}}\Sigma_{10}=\dim_{\mathbb{R}}\Sigma_{01}=6,\qquad \dim_{\mathbb{R}}\Sigma_{00}=4 .
$$

**The polynomial and the spectrum.** The characteristic polynomial of the left multiplication is

$$
p_{\tilde Q}(X)=X^{2}-2Q_tX+N,\qquad \operatorname{disc}p_{\tilde Q}=-4B^{2},\qquad \lambda_\pm=Q_t\pm iB .
$$

**The non-trivial claim.** The norm is blind to the defect: $N$ sees only $Q_t$ and $B^{2}$, so $\Sigma_{10}$ and $\Sigma_{01}$ have the same dimension and the same norm behaviour but opposite causal type. The two names are: *rest frame* (the spatial vector squares to zero, the exceptional point) and *light ray* (the norm vanishes with a non-zero vector part, a pure idempotent times a scalar).

$$
N(\tilde Q)=0,\ B^{2}\neq0\quad\Longrightarrow\quad \tilde Q=\kappa\tilde\Pi_{\mathrm{id}},\quad \kappa=2Q_t\neq0,\quad \tilde\Pi_{\mathrm{id}}^{2}=\tilde\Pi_{\mathrm{id}} .
$$

**The vacuum.** $\Sigma_{00}=\{0\}\cup\{\vec\Pi_{\mathrm{nil}}:\vec\Pi_{\mathrm{nil}}^{2}=0\}$, and $\tilde Q^{2}=0$ there.

**Two one-mode motions compose into a two-mode one.** For $U_i=e_t+\vec\Pi_{\mathrm{nil},i}$ with $\vec\Pi_{\mathrm{nil},i}^{2}=0$ and $s=\vec\Pi_{\mathrm{nil},1}\!\cdot\!\vec\Pi_{\mathrm{nil},2}$:

$$
T=U_1U_2,\qquad Q_t(T)=1-s,\qquad B^{2}(T)=s(2-s),\qquad N(T)=1 .
$$

**Source.** `articles_physics/the-partition-two-invariants-and-four-regimes.md`, `articles_physics/the-vacuum-and-the-nilpotent-ladder.md`.

## 4. The Carriers

**Spin zero.** The centre $\mathbb{C}e_t$: one complex coefficient, no direction, no axis to declare.

**Spin half.** The bispinor spaces, acted on by left multiplication from the spinor module.

**Spin one.** The anti-Hermitian subspace $\mathbb{B}_{\Phi}$ viewed as a bivector plane, which splits into self-dual and anti-self-dual halves:

$$
\mathbb{B}_{\Phi}=\mathbb{B}_{\Phi}^{+}\oplus\mathbb{B}_{\Phi}^{-}.
$$

**The closure block.** Rotor, spin, pair and carrier close on one another: the rotor acts on the carrier, the carrier is the module, the pair is the two-mode split, and the spin is the commutator. This is the block that makes the spin-$\tfrac12$ article and the Dirac chapter of the next category one computation.

**Source.** `articles_physics/rotor-spin-pair-and-carrier-a-survey-of-the-closure-block.md`, `articles_physics/the-self-dual-and-anti-self-dual-split-spin-1-from-the-bivector-plane.md`.

## 5. Operators, Derivative, Transform

The two derivative operators are the left and right multiplications:

$$
L_{\tilde Q}(\tilde X)=\tilde Q\tilde X,\qquad R_{\tilde Q}(\tilde X)=\tilde X\tilde Q,\qquad
\mathrm{ad}_{\tilde Q}=L_{\tilde Q}-R_{\tilde Q}.
$$

The transposition rule that makes the calculus consistent:

$$
R_D=\natural\circ L_{D^{\natural}}\circ\natural,\qquad L_D=\natural\circ R_{D^{\natural}}\circ\natural .
$$

**The gradient** on the material sector and the one boxed identity of the calculus:

$$
\tilde\nabla_\Phi=\sum_{\imath}\varepsilon_{\imath} e_{\imath}\frac{\partial}{\partial R_{\imath}},\qquad
\boxed{\;(\tilde\Xi D)^{\natural}=D^{\natural}\tilde\Xi^{\natural}\;}
$$

**The non-trivial claim.** The derivative is a multiplication, so the two first-order equations of the corpus (the left one and the right one) are two sides of one product, and the d'Alembertian is the product of the gradient with its conjugate.

**The transform.** The Fourier transform of the algebra is the change of description that makes momentum the fibre label; see the next category for its use in the commutation relation.

**Source.** `articles_physics/the-derivative-the-field-and-the-transform.md`, `articles_physics/operator-and-calculus-conventions.md`, `articles_physics/the-exponential-and-its-three-pairings.md`.

## 6. The Rotor and the Group

**The boost rotor and the rotation rotor.**

$$
\tilde U_{\Psi,\mathrm b}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}\,e_t+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\,\vec u_{\mathrm b}
=\exp\Bigl(\frac{\theta_{\mathrm{rpd}}}{2}\,i\vec u_{\mathrm b}\Bigr),
$$

$$
\tilde u_{\mathrm r}=\cos\frac{\theta_{\mathrm{axr}}}{2}\,e_t+\sin\frac{\theta_{\mathrm{axr}}}{2}\,\vec u_{\mathrm r},
\qquad \tilde U_{\mathrm{lor}}=\tilde U_{\Psi,\mathrm b}\,\tilde u_{\mathrm r}.
$$

**The action, and it is a congruence:**

$$
\tilde Q_2=\tilde U_{\Psi,\mathrm b}\,\tilde Q\,\tilde U_{\Psi,\mathrm b}^{*},\qquad
\Xi_{\tilde U_{\mathrm{lor}}}(\tilde Q)=\tilde U_{\mathrm{lor}}\,\tilde Q\,\tilde U_{\mathrm{lor}}{}^{*}.
$$

**The group.**

$$
SL(2,\mathbb{C})=\{\tilde U_{\mathrm{lor}}:\tilde U_{\mathrm{lor}}\tilde U_{\mathrm{lor}}{}^{\natural}=e_t\},\qquad
\mathbb{B}^{\times}_{1}/\{\pm e_t\}\cong SO^{+}(1,3),\qquad \mathbb{B}^{\times}_{1}\cong\mathrm{Spin}(1,3).
$$

**The rotor from the four-velocity, and the rotor from two momenta.** These two closed forms are the ones to remember, because they remove every square root that a matrix formulation carries:

$$
\tilde U_{\Psi,\mathrm b}=\sqrt{-\frac{i}{c}\tilde V_{\Phi}^{\natural}},
$$

$$
\tilde U_{\Psi,\mathrm b}\,p=\frac{p+r}{\sqrt{2\,\mathrm{Sc}\bigl((p+r)p^{-1}\bigr)}},\qquad
\tilde U_{\Psi,\mathrm b}=(r\,p^{-1})^{1/2}.
$$

**The Lorentz matrix, read off the rotor.** With the dual frame $\mathcal E_{\mathrm{du},0}=e_t$, $\mathcal E_{\mathrm{du},k}=-\vec e_k$:

$$
q_{2{\imath}}=\sum_{\jmath}\Lambda_{{\imath}{\jmath}}q_{\jmath},\qquad
\Lambda_{{\imath}{\jmath}}=\mathrm{Sc}\bigl(\mathcal E_{\mathrm{du},{\imath}}\,\tilde U_{\mathrm{lor}}\,\mathcal E_{{\jmath}}\,\tilde U_{\mathrm{lor}}{}^{*}\bigr).
$$

**Why the imaginary unit appears.** A boost is a hyperbolic rotation, and the algebra writes it with $i$ because $i^{2}=-1$ converts the circular cosine into the hyperbolic one. The Euclidean look of $(i\,dr'_t)^{2}+dr^{2}$ is therefore apparent, not fundamental.

**The members of *The Lorentz Transformation* without a block.** `introduction-to-the-lorentz-group-in-biquaternionic-form`, `the-lorentz-group-in-biquaternionic-form-structure-and-representations`, `the-two-sheeted-cover-and-the-topology-of-boosts`, `the-isomorphisms-and-their-dimensions`, `the-2x2-matrix-model`, `the-exponential-map-from-algebra-to-group`, `similitudes-between-biquaternion-rotors-and-hamiltonian-flow`, `boosts-and-rotations-commute-on-collinear-axes`, `the-wigner-angle-of-two-boosts`, `the-so4-route-to-the-euclidean-frame-an-alternative-to-the-imaginary-time-coordinate`. They contribute structure and exercises, not a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/the-lorentz-transformation-as-a-biquaternionic-rotation.md`, `articles_physics/the-group-of-unit-norm-biquaternions.md`, `articles_physics/the-lorentz-group-as-biquaternion-norm-automorphisms.md`, `articles_physics/the-two-actions-of-one-group-adjoint-and-congruence.md`.

## 7. The Generators

$$
J_k=\tfrac12\vec e_k,\qquad K_k=\tfrac12 i\vec e_k,\qquad k\in\{x,y,z\},
$$

$$
[J_i,J_j]=J_k,\qquad [J_i,K_j]=K_k,\qquad [K_i,K_j]=-J_k .
$$

**The structure constants and the inertia.**

$$
f_{ij}{}^{k}=\epsilon_{ijk},\qquad f_{i,j+3}{}^{k+3}=\epsilon_{ijk},\qquad f_{i+3,j+3}{}^{k}=-\epsilon_{ijk},
$$

$$
B(J_i,J_j)=-4\delta_{ij},\qquad B(K_i,K_j)=+4\delta_{ij},\qquad (-4)^{3}(+4)^{3}=-4096 .
$$

**The Casimir, and its value on the defining representation.**

$$
C=\tfrac12\bigl(\vec K^{2}-\vec J^{2}\bigr),\qquad C=\tfrac34 I_2 .
$$

**The non-trivial claim.** The table is the Lorentz table and no other: the boost block has the opposite sign, and that sign is the difference between $\mathfrak{so}(4)$ and $\mathfrak{so}(1,3)$. The compact form is obtained by $K\mapsto iK$, which is the Wick rotation written in the algebra.

**The complex triples.** The two commuting complex triples are $J_k\pm iK_k$; their two Casimirs are $\tfrac12(J^{2}-K^{2})\pm iJ\!\cdot\!K$, which is what the representation labels $(\tfrac12,0)$ and $(0,\tfrac12)$ name.

**Source.** `articles_physics/the-six-generators-and-their-commutators.md`, `articles_physics/the-two-commuting-complex-triples.md`, `articles_physics/the-two-casimirs-of-the-lorentz-algebra.md`, `articles_physics/the-cartan-subalgebra-the-roots-and-the-three-real-forms.md`.

## 8. The Decompositions and the Four Kinds

**Cartan.** Every Lorentz transformation is one boost and one rotation:

$$
\boxed{\;\tilde U_{\mathrm{lor}}=\tilde U_{\Psi}\,\tilde u_{\mathrm r}\;}
$$

and the decomposition is unique up to the simultaneous sign flip $\tilde U_\Psi\tilde u_{\mathrm r}=(-\tilde U_\Psi)(-\tilde u_{\mathrm r})$. This is the polar decomposition $A=PU$ with $P=P^{*}>0$ and $U^{*}U=I$, in the algebra.

**The spectrum, and what it does not fix.** Two eigenvalues leave the axis undetermined:

$$
\operatorname{tr}\mathsf M_2(\tilde U)=2Q_t,\qquad \mu_1\mu_2=\det\mathsf M_2(\tilde U_{\mathrm{lor}})=1,
$$

$$
\lambda_\pm=\frac{\tau\pm\sqrt{\tau^{2}-4}}{2},\qquad \tau=2Q_t .
$$

The counting is the result:

$$
\underbrace{4}_{\text{normal elements}}=\underbrace{2}_{\text{spectrum}}+\underbrace{2}_{\text{axis}},\qquad
\underbrace{6}_{\text{group}}=\underbrace{2}_{\text{spectrum}}+\underbrace{4}_{\text{everything else}}.
$$

**The four conjugacy classes**, classified by the one complex number $\tau$: rotation (elliptic, $|\tau|<2$), boost (hyperbolic, $|\tau|>2$), shear (parabolic, $\tau=\pm2$), screw (loxodromic, complex $\tau$). Frames can be rotated, boosted, sheared or screwed.

**Two boosts do not add.** The BCH series gives

$$
\ln\bigl(e^{\tilde X}e^{\tilde Y}\bigr)=\tilde X+\tilde Y+\tfrac12[\tilde X,\tilde Y]+\tfrac1{12}\bigl[\tilde X,[\tilde X,\tilde Y]\bigr]-\tfrac1{12}\bigl[\tilde Y,[\tilde X,\tilde Y]\bigr]+\cdots
$$

and the Wigner angle has the closed form

$$
\cos\tfrac{\theta_{\mathrm{wgn}}}{2}=\frac{S}{\sqrt{S^{2}+|\vec v|^{2}}},\qquad
\theta_{\mathrm{wgn}}=\tfrac12\,\theta_{\mathrm{rpd},1}\theta_{\mathrm{rpd},2}\sin\theta+O(\theta^{3}),
$$

$$
\vec\theta_{\mathrm{rpd},12}\neq\vec\theta_{\mathrm{rpd},1}+\vec\theta_{\mathrm{rpd},2}.
$$

**The non-trivial limits.** The Wigner angle grows to the angle between the boost axes as both rapidities go to infinity. It vanishes both when the axes are parallel and when one rapidity vanishes.

**Source.** `articles_physics/the-cartan-decomposition-every-lorentz-transformation-as-a-boost-and-a-rotation.md`, `articles_physics/the-spectrum-of-a-lorentz-rotor-what-two-eigenvalues-leave-undetermined.md`, `articles_physics/the-four-kinds-of-frame-transformation.md`, `articles_physics/composition-of-two-boosts-the-commutator-table-and-non-additivity.md`, `articles_physics/the-wigner-angle-of-two-boosts-closed-form-axis-and-composition.md`.

## 9. The Representations

**The spinor module and the labels.** The carrier is the minimal left ideal; the representation labels are the two halves:

$$
\boxed{\;S=\left(\tfrac12,0\right)\ncong\left(0,\tfrac12\right)=\bar{S}\;},
\qquad
\boxed{\;(\tfrac12,0)\otimes(0,\tfrac12)=(\tfrac12,\tfrac12),\ \dim_{\mathbb{C}}=4\;}.
$$

**The Dirac pair and the field strength.** The bivector plane splits as $(1,0)\oplus(0,1)$, which is the self-dual and anti-self-dual pair; the electromagnetic field is a bivector, so $E$ and $B$ are its two self-dual halves and the field strength needs no antisymmetric array.

**The unitarity defect.** A finite-dimensional representation of $SL(2,\mathbb{C})$ other than the trivial one is not unitary; the boost generators are Hermitian in the algebra and anti-Hermitian in the group, and the defect is exactly the non-compactness. The principal and complementary series are the unitary infinite-dimensional repair.

**$P$ and $T$.** Parity and time reversal are the two conjugations combined with the reality condition, and they fix which labels are realised.

**Source.** `articles_physics/the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form.md`, `articles_physics/the-spinor-module-in-biquaternionic-form-and-its-lorentz-action.md`, `articles_physics/the-field-strength-as-1-0-oplus-0-1.md`, `articles_physics/the-finite-dimensional-representations-and-their-unitarity-defect.md`, `articles_physics/the-principal-series-and-the-complementary-series.md`, `articles_physics/p-t-and-the-representation-labels.md`.

## 10. The Larger Groups

**Conformal.** The algebra carries the conformal *structure* and not the conformal group. The invariant object is native: the zero set of $\langle\tilde Q\rangle_{\natural}$ is the light cone of each sector, and the algebra inverse composed with parity is the conformal inversion, from which the special conformal transformations are built by composition. The fifteen-parameter group itself is not inner: the dilation is $\lambda$ times the identity, of trace $8\lambda$, and no element of $\mathbb{B}$ generates it, because every inner derivation $\mathrm{ad}_{\tilde Q}$ is scalar-free. What the algebra does build is the space on which the conformal group acts globally, the compact $\mathrm{U}(2)=\{\tilde Q:\tilde Q\tilde Q^{*}=e_t\}$ of real dimension four, with the two sectors as its Cayley charts.

**Twistors.** The twistor is a pair of two-component spinors, so it lives in the same module as the biquaternion spinor. It carries **no product**: the shared object is the module, not an algebra. The article separates the several four-complex-dimensional objects that are easily confused.

**The $SO(4)$ route.** The Euclidean frame is reached by changing the reality condition rather than by an imaginary time coordinate; this is the alternative to $t\mapsto it$ that the corpus prefers, and it is the same move that produces the Wick rotation as a change of reality condition.

**Source.** `articles_physics/the-conformal-group-in-biquaternionic-form.md`, `articles_physics/twistor-theory-and-biquaternions.md`, `articles_physics/the-so-4-route-to-the-euclidean-frame-an-alternative-to-the-imaginary-time-coordinate.md`.

## 11. The Material Sector: Four-Vectors and the Interval

$$
\tilde R_{\Phi}=i\,r'_t\,e_t+r_x\vec e_x+r_y\vec e_y+r_z\vec e_z,\qquad N(\tilde R_\Phi)=-{r'_t}^{2}+r_x^{2}+r_y^{2}+r_z^{2}.
$$

**The commutator, the anticommutator, the product.**

$$
[\tilde R_{\Phi,1},\tilde R_{\Phi,2}]=2\,\vec r_1\times\vec r_2,
$$

$$
\{\tilde R_{\Phi,1},\tilde R_{\Phi,2}\}=-2\bigl(r'_{1t}r'_{2t}+\vec r_1\!\cdot\!\vec r_2\bigr)e_t+2i\bigl(r'_{1t}\vec r_2+r'_{2t}\vec r_1\bigr),
$$

$$
\tilde R_{\Phi,1}\tilde R_{\Phi,2}=-\bigl(r'_{1t}r'_{2t}+\vec r_1\!\cdot\!\vec r_2\bigr)e_t+i\bigl(r'_{1t}\vec r_2+r'_{2t}\vec r_1\bigr)+\vec r_1\times\vec r_2 .
$$

**The Lie algebra, read in one line:**

$$
\mathfrak{so}(1,3)=\mathfrak{su}(2)_{J}\oplus i\,\mathfrak{su}(2)_{K},\qquad J\in\mathbb{B}_{\Phi},\quad K\in\mathbb{B}_{\Psi}.
$$

**The proper time.**

$$
d\tau=\frac{1}{c}\sqrt{-N(d\tilde R_{\Phi})}=\sqrt{dr_t'{}^{2}-\frac{dr_x^{2}+dr_y^{2}+dr_z^{2}}{c^{2}}}.
$$

**The seven four-vectors.** Position, velocity, momentum, potential, current, force and spin are seven costumes of one object; the reason is that the sector has one shape and the group acts on it once.

**The null cone.** $N(\tilde R_\Phi)=0$ with $\tilde R_\Phi\neq0$ is exactly the set of elements that annihilate a non-zero element on the left and on the right: the light cone *is* the zero-divisor cone.

**The mass shell as a level set**, and the two modes:

$$
\lambda_\pm=i\left(\frac{E}{c}\pm B\right),\qquad \nu_\pm=\frac{E}{c}\pm|\vec p|=mc\,e^{\pm\theta_{\mathrm{rpd}}},
$$

$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12\bigl(e_t\mp i\vec u_p\bigr),\qquad \tilde\Pi_{\mathrm{id},\pm}^{2}=\tilde\Pi_{\mathrm{id},\pm},\qquad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},-}=e_t,\qquad \tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0 .
$$

**The non-trivial claim.** The two eigenvalues of a four-momentum are a Doppler pair, and their ratio is $e^{2\theta_{\mathrm{rpd}}}$. The frame transformation is the spectral decomposition into the two null directions of the momentum.

**The rest frame and the exceptional point.** At the rest frame $B^{2}=0$ while $N=-m^{2}c^{2}\neq0$: the element is non-null and its spatial part is nilpotent. The two descriptions fail there in opposite ways, and the polar decomposition degenerates.

**The members of *The Lorentz Transformation on the Material Sector* without a block.** `the-region-of-mass-in-motion`, `the-massless-regime`, `the-field-strength-as-the-sum-of-two-self-dual-halves`, `the-dirac-pair-and-the-mass-term`, `the-celestial-sphere-of-the-null-cone-null-directions-chirality-and-the-phase`, `the-little-group-of-a-massive-particle-su2`, `the-little-group-of-a-null-momentum-e2`, `the-non-relativistic-limit-of-relativistic-mechanics-in-biquaternionic-form`, `the-relativistic-two-body-problem-in-biquaternionic-form`, `exercise-boosting-a-four-velocity-and-rapidity-composition`, `exercise-the-thomas-precession`, `exercise-the-relativistic-doppler-effect`, `exercise-four-momentum-conservation-in-a-collision`, `exercise-the-relativistic-kinematics-of-a-two-body-decay`. They contribute structure and exercises, not a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/four-vectors-and-the-interval.md`, `articles_physics/mass-in-motion-the-region-of-both-invariants.md`, `articles_physics/the-null-cone-the-massless-boundary.md`, `articles_physics/the-rest-frame-and-the-exceptional-point.md`, `articles_physics/the-invariant-measure-on-the-mass-shell.md`, `articles_physics/paravectors-and-the-geometry-of-spacetime.md`.

## 12. The Observer

**Velocity space is hyperbolic** and its distance is the Klein metric:

$$
d_K(\vec s,\vec s')=\operatorname{arccosh}\frac{1-\vec s\!\cdot\!\vec s'}{\sqrt{(1-|\vec s|^{2})(1-|\vec s'|^{2})}} .
$$

**Aberration is a Möbius flow on the celestial sphere**, and the null cone's sphere of directions is the sphere on which the boost acts by the fractional linear map. Chirality of the null directions is a phase.

**Length contraction and time dilation are projections, not deformations.** The object does not shrink; the observer's simultaneity slice cuts it differently. This is the sentence the category insists on.

**Clock synchronisation** is the statement that the two temporal coefficients, $r'_t$ and $h_t$, are one coordinate read in two sectors.

**Source.** `articles_physics/velocity-space-as-hyperbolic-geometry-in-biquaternionic-form.md`, `articles_physics/aberration-and-the-sky-the-boost-as-a-mobius-flow.md`, `articles_physics/length-contraction-and-time-dilation-projections-not-deformations.md`, `articles_physics/the-relativistic-exchange-of-information-and-clock-synchronisation-in-biquaternionic-form.md`.

## 13. What the Group Classifies

**Wigner's classification.** The two Casimirs are the norm and the sign of the energy:

$$
(N,\ \operatorname{sign}p_0),\qquad
\mathcal{O}_{m}=\{p:N=-m^{2}c^{2},p_0>0\}\cong\mathbb{H}^{3},\qquad
\mathcal{O}_{0}=\{p:N=0,p_0>0\}\cong\mathbb{R}_{>0}\times S^{2},
$$

$$
\mathcal{O}_{{\imath}}=\{p:N=\mu^{2}\}\cong S^{2}\times\mathbb{R}.
$$

**The little groups.**

$$
G_p=\{\Lambda:\Lambda p=p\},\qquad
\text{massive: } G_p=\mathrm{SU}(2),\qquad \text{null: } G_p=E(2).
$$

**The induction, stated once:**

$$
U(\Lambda)|p,\sigma\rangle=\sum_{\sigma'}D_{\sigma\sigma'}\bigl(W(\Lambda,p)\bigr)|\Lambda p,\sigma'\rangle .
$$

**The Poincaré group** adds the translations; in the algebra the translation is the exponential of a nilpotent element, and the commutator of two such translations is a rotation of the little group.

**Source.** `articles_physics/wigners-classification-two-casimirs-three-orbits.md`, `articles_physics/the-little-group-of-a-massive-particle-su-2.md`, `articles_physics/the-little-group-of-a-null-momentum-e-2.md`, `articles_physics/the-poincare-group-and-the-biquaternion-frame.md`.

## 14. Mechanics

**Velocity, momentum, mass shell.**

$$
\tilde V_{\Phi}=\gamma\bigl(ic\,e_t+\vec v\bigr),\qquad \tilde V_{\Phi}\tilde V_{\Phi}^{\natural}=-c^{2},
$$

$$
\tilde P_{\Phi}=m\tilde V_{\Phi}=i\frac{E}{c}e_t+\vec p,\qquad \tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2}c^{2}.
$$

**The eigenspinor.** The Lorentz rotor of a particle is a function of proper time, and it obeys

$$
\tilde U_{\Psi,\mathrm b}=\sqrt{-\frac{i}{c}\tilde V_{\Phi}^{\natural}},\qquad \tilde U_{\Psi,\mathrm b}^{2}=\gamma+i\gamma\frac{\vec v}{c}.
$$

**The action, named and not derived.** The two displays below are the formulas this category lists at the end of *Relativistic Mechanics*; their variation, and the Euler–Lagrange machinery behind it, are in the Apparatus module, §*The Action and the Variation*. **This category states the objects and their motion and derives no variation.**

$$
S=-mc\int\sqrt{-d\tilde R_\Phi\,d\tilde R_\Phi^{\natural}},\qquad
\mathcal L=+\mathrm{Sc}\bigl[((\tilde\nabla_\Phi)^{\natural}\tilde\Xi^{*})(\tilde\nabla_\Phi\tilde\Xi)\bigr]+4\pi^{2}\nu_m^{2}\mathrm{Sc}\bigl[\tilde\Xi^{*}\tilde\Xi\bigr].
$$

**Noether, in the algebra, and filed in Apparatus.**

$$
\delta S=0\ \forall\text{ fields}\quad\Longrightarrow\quad \mathrm{Sc}\bigl((\tilde\nabla_\Phi)^{\natural}\tilde J_{\Phi}\bigr)=0\ \text{on shell},\qquad
\tilde J_{\Phi}=i\bigl[(\tilde\nabla_\Phi\tilde\Xi^{*})\tilde\Xi-\tilde\Xi^{*}(\tilde\nabla_\Phi\tilde\Xi)\bigr].
$$

**The non-trivial claim.** The conserved current is one biquaternion, and its scalar part is the continuity equation while its vector part is the spatial flux. The centre phase $\tilde\Xi\mapsto e^{i\theta_{\mathrm{cen}}}\tilde\Xi$ generates the charge.

**Source.** `articles_physics/relativistic-mechanics-in-biquaternionic-form.md`, `articles_physics/the-eigenspinor-the-lorentz-rotor-as-a-function-of-proper-time.md`, `articles_physics/the-relativistic-particle-in-an-external-field-in-biquaternionic-form.md`. **The two that left:** `noethers-theorem-in-biquaternionic-form` and `the-lagrangian-of-a-model-four-declarations-fix-one-density` moved to the Apparatus module, whose summary carries the theorem and the stationary-action principle; the second is the article that §*The Action* of the mechanics article now points to.

## 15. The Informational Sector

**The state and the Born weight.**

$$
\tilde{Ϛ}_{\Psi}=\tfrac12\bigl(e_t+i\vec s_{\Psi}\bigr),\qquad |\vec s_\Psi|\le1,\qquad
p=\frac{\mathrm{Sc}\bigl(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*}\bigr)}{\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}}=h_t+\vec s_\Psi\!\cdot\!\vec h_\Psi .
$$

**The carrier and the collision with the norm.** The state is a positive element of the sector, and the sector's own norm is

$$
N(\tilde{Ϛ}_{\Psi})=\tfrac14\bigl(1-|\vec s_\Psi|^{2}\bigr),
$$

which vanishes on the boundary. This is obstruction O6, and it is why the metric of the state space is not the algebra's norm but the Hermitian form.

**The action on the ball, and the read radius.**

$$
\mathrm{Cg}_{\tilde U}(\tilde{Ϛ}_{\Psi})=\tfrac12\Bigl[\bigl(\cosh\theta_{\mathrm{rpd}}+s_{\parallel}\sinh\theta_{\mathrm{rpd}}\bigr)e_t+i\bigl(s_{\parallel}\cosh\theta_{\mathrm{rpd}}+\sinh\theta_{\mathrm{rpd}}\bigr)\vec u\Bigr],
$$

$$
2\,\mathrm{Sc}\,\mathrm{Cg}_{\tilde U}(\tilde{Ϛ}_{\Psi})=\cosh\theta_{\mathrm{rpd}},\qquad |\vec s_\Psi'|=\tanh\theta_{\mathrm{rpd}},\qquad N(\tilde{Ϛ}_{\Psi}')=\frac{1}{4\cosh^{2}\theta_{\mathrm{rpd}}} .
$$

**This is the signature result of the category.** A boost is not a channel: it rescales the trace by $\cosh\theta_{\mathrm{rpd}}$, so the state leaves the normalisation slice. On the maximally mixed state the radius read after renormalisation is $\tanh\theta_{\mathrm{rpd}}$, independent of the rapidity sign and monotone in its modulus.

**The two metrics on the ball.**

$$
d_{\mathrm{FS}}=\arccos\sqrt{2\langle\tilde\Pi_{\mathrm{id},1},\tilde\Pi_{\mathrm{id},2}\rangle_{*}}=\arcsin D,\qquad
d_B(\vec 0,\vec s_\Psi)=\tfrac12\arcsin r,\qquad d_B=\tfrac12\arccos\bigl(\tanh\theta_{\mathrm{rpd}}\bigr).
$$

The Fubini–Study metric is the boundary metric of the pure states; the Bures metric is the interior metric; the algebra's flat quadratic form gives the boundary exactly and the flat geometry everywhere, but not the distinguished interior. That is obstruction O8.

**The Wigner rotation, informational reading.** Two boosts compose to a boost and a rotation, and the rotation is exactly the part that no single boost can remove:

$$
\tilde U_{\Psi,\mathrm b,2}\tilde U_{\Psi,\mathrm b,1}=\tilde U_{\Psi,\mathrm b}\,\tilde U_{\mathrm{Wig}},\qquad \tilde U_{\mathrm{Wig}}\in SU(2),\qquad \tilde U_{\mathrm{Wig}}=\cos\frac{\theta_{\mathrm{wgn}}}{2}e_t+\sin\frac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r} .
$$

The information content of a boost is the pair (rapidity, axis) together with the Wigner rotation it induces on the next boost; the *informational reading* of the Wigner angle is that the rotation is the only part of the composition that acts on the state as a channel.

**The exceptional point of a boosted state** is the centre of the ball, the one state whose two eigenvalues coincide and whose axis is undefined; it is where every thermal path starts. The flow itself has its own exceptional point on the boundary, which no finite boost reaches.

**Thermality, in four formulas.**

$$
\tilde{Ϛ}_{\Psi}(\beta)=\frac{e^{-\beta\tilde H_\Psi}}{\operatorname{tr}e^{-\beta\tilde H_\Psi}},\qquad
|\vec s_\Psi|=\tanh\Theta,\qquad N=\tfrac14\operatorname{sech}^{2}\Theta,\qquad
\Theta\mapsto\Theta-\theta_{\mathrm{rpd}} .
$$

The Gibbs path is a transversal to the unitary orbits, not one of them: this is the sentence that separates the corpus's thermality from the usual one, where $\beta$ multiplies a Hamiltonian and nothing moves the state geometrically.

The Curie law for the radius is recovered with an error of order $\Theta^{2}/3$, and it saturates at one, which is the boundary of the ball.

**The members of *The Lorentz Transformation on the Informational Sector* without a block.** `the-lorentz-group-on-the-bloch-ball`, `bures-isometries-of-the-bloch-ball`, `the-exceptional-point-of-a-boosted-state`, `the-wigner-rotation-in-a-single-state-and-in-a-traced-pair`, `the-informational-reading-of-the-wigner-angle`, `impurity-in-a-boosted-frame`, `inverse-temperature-as-a-rapidity`, `curies-law-for-the-bloch-radius-expansion-error-and-saturation`, `the-thermal-circle-inverse-temperature-is-an-inverse-time`. They contribute structure and exercises, not a claim this file states separately, so they are listed rather than blocked.

**Source.** `articles_physics/states-observables-and-the-born-weight.md`, `articles_physics/the-lorentz-group-on-the-bloch-ball-projective-action-and-two-metrics.md`, `articles_physics/the-fubini-study-geometry-and-the-biquaternion-norm.md`, `articles_physics/the-wigner-rotation-and-the-information-content-of-a-boost-in-biquaternionic-form.md`, `articles_physics/inverse-temperature-as-a-rapidity-translation-addition-and-the-common-bound.md`, `articles_physics/the-gibbs-path-is-not-a-group-orbit.md`, `articles_physics/curies-law-for-the-bloch-radius-expansion-error-and-saturation-expansion-error-and-saturation.md`.

## 16. The Comparison of the Two Readings

**One transformation, two readings.** The same $i\vec u$ in the exponent is a boost of a four-velocity on $\mathbb{B}_{\Phi}$ and a rescaling of a density matrix on $\mathbb{B}_{\Psi}$.

| Quantity | Material reading | Informational reading |
|---|---|---|
| rotor | boost of the frame | not a channel; rescales the trace |
| angle | rapidity | rapidity of the thermal axis |
| preserved | interval $N$ | Hermitian form only up to scale |
| spectrum | Doppler pair | radii $\tanh\Theta$ |
| group element of unit norm | Lorentz transformation | rotation only |
| $\tau=2Q_t$ | $2iE/c$ | $\cosh\theta_{\mathrm{rpd}}$ on the slice |

**The sector map and its exact parts.** The map that carries a material element to its Hermitian representative is exact on the two parts separately; it does not commute with the product, and the defect is the commutator, which lands in the other sector. An agent that assumes the map is an algebra homomorphism produces a wrong conservation law.

**Source.** `articles_physics/two-readings-of-one-transformation-a-comparison.md`, `articles_physics/the-sector-map-and-its-exact-parts.md`.

## Summary

**Ten formulas carry the category.**

$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2};\qquad N(\tilde R_\Phi)=-{r'_t}^{2}+r_x^{2}+r_y^{2}+r_z^{2};
$$

$$
P=-H,\ \mathrm{Kr}=-N\ \text{on }\mathbb{B}_{\Phi};\qquad P=H,\ \mathrm{Kr}=N\ \text{on }\mathbb{B}_{\Psi};
$$

$$
\tilde U_{\Psi,\mathrm b}=\exp\Bigl(\frac{\theta_{\mathrm{rpd}}}{2}i\vec u_{\mathrm b}\Bigr),\qquad \tilde Q_2=\tilde U\,\tilde Q\,\tilde U^{*},\qquad \tilde U_{\Psi,\mathrm b}=\sqrt{-\frac{i}{c}\tilde V_{\Phi}^{\natural}};
$$

$$
[J_i,J_j]=J_k,\quad [J_i,K_j]=K_k,\quad [K_i,K_j]=-J_k,\qquad C=\tfrac12(\vec K^{2}-\vec J^{2})=\tfrac34 I_2;
$$

$$
\tilde V_{\Phi}=\gamma(ic\,e_t+\vec v),\quad \tilde P_{\Phi}=m\tilde V_{\Phi},\quad \tilde P_{\Phi}\tilde P_{\Phi}^{\natural}=-m^{2}c^{2};
$$

$$
p=h_t+\vec s_\Psi\!\cdot\!\vec h_\Psi,\qquad |\vec s_\Psi|'=\tanh\theta_{\mathrm{rpd}},\qquad |\vec s_\Psi|=\tanh\Theta .
$$

**Three results are not in the standard textbook.** The light cone is the zero-divisor cone. The two eigenvalues of a four-momentum are a Doppler pair. A boost acts on the state as a rescaling and not as a channel, so the quantum operations are exactly the rotations.

**Two things the category refuses.** It does not derive the dynamics; $H_\Psi$ is imported. It does not pick a spatial axis; the split of $\mathbb{B}_{\Phi}$ into temporal and spatial is not canonical (O17), so every axis is declared.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde R_\Phi$ | material element, $i r'_t e_t+\vec r$ |
| $\tilde{Ϛ}_\Psi$ | state, $\tfrac12(e_t+i\vec s_\Psi)$ |
| $\tilde U_{\Psi,\mathrm b}$, $\tilde u_{\mathrm r}$ | boost rotor, rotation rotor |
| $\theta_{\mathrm{rpd}}$, $\theta_{\mathrm{axr}}$, $\theta_{\mathrm{wgn}}$ | rapidity, rotation angle, Wigner angle |
| $P$, $N$, $H$, $\mathrm{Kr}$ | plain, quaternionic, Hermitian, Krein forms |
| $B^{2}$ | $Q_x^{2}+Q_y^{2}+Q_z^{2}$ |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | generic, rest frame, light ray, vacuum |
| $\tau$ | $2Q_t$, the trace classifier |
| $d_{\mathrm{FS}}$, $d_B$, $d_K$ | Fubini–Study, Bures, Klein distances |
| $\Theta$ | thermal rapidity |

## Further Reading

For an agent writing in another category: `the-four-forms-and-the-four-norms`, `the-partition-two-invariants-and-four-regimes`, `the-six-generators-and-their-commutators`, `four-vectors-and-the-interval`, `states-observables-and-the-born-weight`. For the traps: `the-four-kinds-of-frame-transformation`, `the-rest-frame-and-the-exceptional-point`, `the-spectrum-of-a-lorentz-rotor-what-two-eigenvalues-leave-undetermined`.
