# __The Born Rule from the Hermitian Form — Derivation and Comparison__

----> <a href="../articles_physics_simplified/the-born-rule-from-the-hermitian-form-derivation-and-comparison_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The Born rule is the bridge between a quantum state and a number. In the Hilbert-space formulation it is a postulate attached to a state vector: for a normalised vector $\psi$ and a sharp projector $P_\phi=\lvert\phi\rangle\langle\phi\rvert$, the probability is $p=\lvert\langle\phi\vert\psi\rangle\rvert^{2}$. In the biquaternion framework the state is not a vector ray and the observable is not an operator on an auxiliary space; both are Hermitian elements of the four-real-dimensional informational sector $\mathbb B_\Psi$. This article derives the form of the weight from the normalised Hermitian pairing of those two elements, verifies that it has the properties a probability must have, and compares it point by point with the Hilbert-space Born rule.

The claim is narrow. The algebra fixes the pairing and the spectral decomposition; together they force the weight to be
$$
p=\frac{\langle\tilde\varrho_\Psi,\tilde H_\Psi\rangle_{*}}{\langle\tilde\varrho_\Psi,e_t\rangle_{*}}
 =2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\tilde H_\Psi\bigr),
$$
with the scalar convention and the trace read last. What the algebra does not do is turn a probability into an observed frequency. That last identification is empirical in this framework exactly as it is in the standard one.

**Relation to Quantum Physics.** This is the derivation companion cited by [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), [Product and Form Conventions](product-and-form-conventions.html), and [Quantum Physics in Biquaternionic Form](quantum-physics-in-biquaternionic-form.html). It uses the one-system sector, the positive cone and the Hermitian form established in those articles and in the mathematics articles [Self-Adjoint Elements and the Positive Cone](../articles_maths/self-adjoint-elements-and-the-positive-cone.html), [States and Positive Functionals on an Involutive Algebra](../articles_maths/states-and-positive-functionals-on-an-involutive-algebra.html), and [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html).

## The Objects and the Pairing

Let $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H\cong\mathsf M_2(\mathbb C)$ with the Hermitian involution $*$. The informational sector is the fixed space
$$
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=\tilde Q\}
=\bigl\{q_t\,e_t+i\vec q:\ q_t\in\mathbb R,\ \vec q\in\mathbb R^{3}\bigr\}.
$$
An observable is an element $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$; a state is the positive normalised element
$$
\tilde\varrho_\Psi=\tfrac12\bigl(e_t+i\vec s_\Psi\bigr),
\qquad \lvert\vec s_\Psi\rvert\le 1.
$$
The boundary $\lvert\vec s_\Psi\rvert=1$ is the pure-state sphere; the interior is mixed; the centre $\tfrac12e_t$ is maximally mixed. Positivity of a Hermitian element is $q_t\ge\lvert\vec q\rvert$, and the order unit is $e_t$.

The Hermitian form is positive definite on the whole algebra,
$$
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}\bigl(\tilde Q_1\tilde Q_2^{*}\bigr),
\qquad
\langle\tilde Q\rangle_{*}=\langle\tilde Q,\tilde Q\rangle_{*}=\sum_{\alpha}\lvert Q_\alpha\rvert^{2},
$$
and the unit is normalised by $\langle e_t\rangle_{*}=1$. On $\mathbb B_\Psi$ the star is inert, so the Hermitian form reduces to the plain symmetric pairing
$$
\langle\tilde A,\tilde B\rangle_{*}=\mathrm{Sc}\bigl(\tilde A\tilde B\bigr)
=a_tb_t+\vec a\cdot\vec b,
\qquad \tilde A,\tilde B\in\mathbb B_\Psi.
$$
The normalising functional is the scalar part, $\mathrm{Sc}(\tilde\varrho_\Psi)=\tfrac12$; equivalently, $\langle\tilde\varrho_\Psi,e_t\rangle_{*}=\tfrac12=\tfrac12\langle e_t\rangle_{*}$. The doubled scalar, $2\,\mathrm{Sc}$, is the matrix trace in the $2\times2$ image.

## Derivation of the Weight

**Definition (Born weight).** For a state $\tilde\varrho_\Psi$ and an effect $0\le\tilde E_\Psi\le e_t$, the Born weight is
$$
p(\tilde E_\Psi)=\frac{\langle\tilde\varrho_\Psi,\tilde E_\Psi\rangle_{*}}{\langle\tilde\varrho_\Psi,e_t\rangle_{*}}
=2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\tilde E_\Psi\bigr).
$$
For an observable $\tilde H_\Psi$, the weight is evaluated on its spectral effects; its expectation is $p(\tilde H_\Psi)=2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde H_\Psi)$.

Four properties follow immediately from the algebra and are the whole derivation.

1. **Reality.** On $\mathbb B_\Psi$, $\mathrm{Sc}(\tilde\varrho_\Psi\tilde E_\Psi)$ is the scalar part of a product of Hermitian elements. Its conjugate is $\mathrm{Sc}(\tilde E_\Psi\tilde\varrho_\Psi)=\mathrm{Sc}(\tilde\varrho_\Psi\tilde E_\Psi)$ by cyclicity of the scalar part, so the weight is real.

2. **Positivity.** For the state and the effect, $2\,\mathrm{Sc}$ is the trace in the $\mathsf M_2(\mathbb C)$ image. The image of $\tilde\varrho_\Psi$ is a positive matrix and that of $\tilde E_\Psi$ is a positive matrix, so $\operatorname{tr}(\varrho E)\ge0$; the weight is non-negative.

3. **Normalisation.** At $\tilde E_\Psi=e_t$, $p(e_t)=2\,\mathrm{Sc}(\tilde\varrho_\Psi)=1$. For a POVM $\{\tilde E_{\Psi,k}\}$ with $\sum_k\tilde E_{\Psi,k}=e_t$, linearity gives $\sum_k p(\tilde E_{\Psi,k})=1$.

4. **The spectral law.** Let $\tilde H_\Psi=h_t\,e_t+i\vec h_\Psi$ and set $\vec u=\vec h_\Psi/\lvert\vec h_\Psi\rvert$. The rank-one idempotents are
$$
\widetilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12\bigl(e_t+ i\vec u\bigr),
\qquad
\tilde H_\Psi=\eta_+\widetilde\Pi_{\mathrm{id},++}(\vec u)+\eta_-\widetilde\Pi_{\mathrm{id},--}(\vec u),
\qquad
\eta_+=h_t+\lvert\vec h_\Psi\rvert.
,\qquad 
\widetilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12\bigl(e_t- i\vec u\bigr),
\qquad
\tilde H_\Psi=\eta_+\widetilde\Pi_{\mathrm{id},++}(\vec u)+\eta_-\widetilde\Pi_{\mathrm{id},--}(\vec u),
\qquad
\eta_-=h_t-\lvert\vec h_\Psi\rvert.
$$
The two weights are
$$
p_+=2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\widetilde\Pi_{\mathrm{id},++}(\vec u)\bigr)
=\tfrac12\bigl(1+\vec u\cdot\vec s_\Psi\bigr),
,\qquad 
p_-=2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\widetilde\Pi_{\mathrm{id},--}(\vec u)\bigr)
=\tfrac12\bigl(1-\vec u\cdot\vec s_\Psi\bigr),
$$
so $p_++p_-=1$ and
$$
p_+\eta_++p_-\eta_-=h_t+\vec s_\Psi\cdot\vec h_\Psi=2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\tilde H_\Psi\bigr).
$$
Thus the spectral decomposition and the pairing reproduce the expectation value.

**Pure states and the overlap law.** If $\tilde\varrho_\Psi=\widetilde Q_{\mathrm{id}}(\vec s)$ is a pure idempotent and $\widetilde Q_{\mathrm{id}}(\vec u)$ is a sharp effect, then
$$
p_+=2\,\mathrm{Sc}\bigl(\widetilde Q_{\mathrm{id}}(\vec s)\widetilde Q_{\mathrm{id}}(\vec u)\bigr)
=\tfrac12\bigl(1+\vec s\cdot\vec u\bigr).
$$
In the $2\times2$ image, with unit vectors $v_s,v_u\in\mathbb C^{2}$ representing the two idempotents, this is $\lvert\langle v_u,v_s\rangle\rvert^{2}$. The overall phase of either representative cancels between the two idempotents, so the weight depends on the rays and not on the representatives.

**Why the form is this one.** The positive normalised functional on the finite-dimensional algebra is the trace against a density element; in the biquaternion conventions that element is $\tilde\varrho_\Psi$ and the trace is $2\,\mathrm{Sc}$. The Hermitian form is the positive definite pairing available on the whole algebra; the quaternionic norm $N(\tilde Q)=\tilde Q\tilde Q^\natural$ is indefinite of inertia $(1,3)$ and cannot supply probabilities. The normalisation by $2\,\mathrm{Sc}(\tilde\varrho_\Psi)=1$ removes the scale, and the scalar convention $2\,\mathrm{Sc}$ is the matrix trace, read once at the end.

## Worked Numerical Check

Take the mixed state
$$
\tilde\varrho_\Psi=\tfrac12\bigl(e_t+i(0.3\,e_x+0.4\,e_z)\bigr),
\qquad \vec s_\Psi=(0.3,0,0.4),\quad r=0.5.
$$
For the sharp measurement along $\vec u=e_z$, the weights are
$$
p_+=\tfrac12(1+0.4)=0.7,\qquad p_-=\tfrac12(1-0.4)=0.3,
\qquad p_++p_-=1.
$$
For the observable $\tilde H_\Psi=\tfrac{\omega}{2}i e_z$, the eigenvalues are $\eta_\pm=\pm\tfrac{\omega}{2}$ and the expectation is
$$
2\,\mathrm{Sc}\bigl(\tilde\varrho_\Psi\tilde H_\Psi\bigr)=\vec s_\Psi\cdot\vec h_\Psi=0.4\cdot\tfrac{\omega}{2}=0.2\,\omega,
$$
while the spectral sum gives $0.7(\omega/2)+0.3(-\omega/2)=0.2\,\omega$. The same number is obtained from the matrix trace $\operatorname{tr}(\varrho H)$ in the $\mathsf M_2(\mathbb C)$ image. The check is exact arithmetic, not a fit.

## Comparison with the Hilbert-Space Born Rule

The Hilbert-space rule states that for a density operator $\varrho$ and a projector $P_\phi$, $p=\operatorname{tr}(\varrho P_\phi)$. The biquaternion formula has the same numerical content under the *-isomorphism $\mathbb B\cong\mathsf M_2(\mathbb C)$:
$$
p=2\,\mathrm{Sc}\bigl(\tilde\varrho\,\tilde E\bigr)
\;\longleftrightarrow\;
p=\operatorname{tr}\bigl(\varrho E\bigr).
$$
The differences are structural, not numerical.

| question | Hilbert-space postulate | biquaternion derivation |
|---|---|---|
| what carries the state | a ray, or a density operator on an auxiliary space | a Hermitian element $\tilde\varrho_\Psi$ in $\mathbb B_\Psi$ |
| what carries the observable | a self-adjoint operator on the auxiliary space | a Hermitian element $\tilde H_\Psi$ in the same sector |
| what selects the pairing | an inner product on the Hilbert space | the Hermitian form on the algebra, positive definite of inertia $(4,0)$ |
| where the phase sits | a global phase of the vector, unobservable | the central phase is absent from the element; the idempotent is unchanged by it |
| how the rule is justified | a postulate attached to the formalism | positivity, normalisation and spectral decomposition of the algebra's own elements |
| what remains empirical | that the numbers are frequencies | that the numbers are frequencies |

Three points of the comparison are worth separating.

**The phase.** A Hilbert-space pure state is a ray because $\lvert\psi\rangle$ and $e^{i\varphi}\lvert\psi\rangle$ give the same projector. In the biquaternion framework the pure state is already the idempotent $\widetilde Q_{\mathrm{id}}$; the central phase has already been quotiented out, and no representative is needed for the weight. The idempotent is an element of the algebra, not a vector in a module.

**The trace.** The number $2\,\mathrm{Sc}(\tilde\varrho\tilde E)$ is the matrix trace of the images, but it is computed without choosing a matrix representation: the Hermitian form with star and the scalar part are defined in the algebra. The factor $2$ is the dimension of the image, not a free normalisation; the conventions of [Product and Form Conventions](product-and-form-conventions.html) fix the order in which the form, the star, the scalar part and the trace are read.

**The empirical step.** Neither framework derives observed frequencies from a formula alone. What the biquaternion derivation removes is the need to postulate a separate Hilbert-space vector and a separate inner product before the probability can be written; the state element and the observable element are paired by the algebra's Hermitian form. The statement that repeated measurements realise these weights is the interpretive bridge. It is stated as an empirical premise here, not hidden as a theorem.

## What Is Derived and What Is Not

**Derived.** The reality, positivity, normalisation and spectral law of the weight follow from the positive cone, the Hermitian form, the scalar convention and the idempotent spectral decomposition. The pure-state overlap law $p=\tfrac12(1+\vec s\cdot\vec u)$ follows algebraically, and its matrix image is the squared modulus of the Hilbert-space overlap. The linearity over effects and the POVM sum rule follow from the same pairing.

**Imported.** The identification of the computed weights with long-run frequencies is an empirical postulate. The choice of which physical procedure realises a given effect is an operational premise. The framework does not derive the probabilities of a particular experiment from the algebra alone; it supplies the form of the assignment and the objects between which the assignment is made.

**Not claimed.** The Born rule is not derived from a dynamical law, and the weight is not a consequence of unitarity alone. The Hermitian form does not select a preferred observable or a preferred basis. The double scalar $2\,\mathrm{Sc}$ is not an additional field; it is the matrix trace read in the image. An additional theory in the corpus, [Ocean-Particle Theory](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), reads the localization basis as the medium's local mode structure and a record as an excitation fixed by the dephasing channel; the weight remains the Hermitian form, and no frequency reading is derived from it.

**The probability fluid.** The flow of the polar word states the same assignment in a second language: the pair of density and current, with the equivariance of the density along the flow. The identification of a weight with a typical initial beable is the same imported postulate and not a derivation. The conditional theorems of the quantum-equilibrium programme — equivariance, and the absolute-uncertainty theorem of Dürr, Goldstein and Zanghì, that a typical ensemble in equilibrium never has a smaller spread of a quantum observable than the quantum variance — are theorems about a distribution of initial beables and are stated with their premise in the fluid reading's §*The Probability Fluid and the Pilot Wave*; a relaxation theorem that would remove the premise (Valentini's programme) is a programme and not a proved result. **What would close the frequency gap** is therefore a typicality measure together with such a relaxation theorem, and neither is supplied by the algebra. The reading is optional: The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. It is stated in [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## The Main Objections

**"This is only the matrix trace in new notation."** In the $\mathsf M_2(\mathbb C)$ image the formula is the standard trace rule, and that is not denied. What the derivation adds is that the state and the observable are two elements of one sector, that the positive cone and the unit weight are fixed by the involution, and that the pairing is the Hermitian form of the algebra rather than an independently postulated inner product. The numerical equivalence is the price of an empirically equivalent reformulation; the structural difference is that the state space is the sector's own cone rather than an auxiliary state space.

**"Positivity of the form does not derive the Born rule."** It does not derive the frequency interpretation. It derives the form of a positive normalised assignment on the effect interval. The distinction is stated in the table: the algebra supplies the assignment, and observation supplies the realisation.

**"Gleason's theorem is missing."** For a single qubit the dimension is two, where Gleason's theorem has no room to constrain a probability measure in the way it does for dimension at least three. The biquaternion derivation is not a replacement for Gleason's theorem in higher dimensions; it is the finite-dimensional algebraic derivation for the stratum $\mathbb B_\Psi$. The quantum-information articles of Informational Quantum Physics extend the state space to tensor powers and to higher matrix degrees in their own articles.

## The Source Table

| mathematical content | source article |
|---|---|
| the Hermitian sector, its basis and the star | [The Hermitian Subspace and the Anti-Hermitian Subspace](../articles_maths/the-hermitian-subspace-and-the-anti-hermitian-subspace.html) |
| positivity, order and the order unit | [Self-Adjoint Elements and the Positive Cone](../articles_maths/self-adjoint-elements-and-the-positive-cone.html) |
| states as positive functionals | [States and Positive Functionals on an Involutive Algebra](../articles_maths/states-and-positive-functionals-on-an-involutive-algebra.html) |
| the four forms and their inertias | [Comparison of the Four Products, Their Forms and Their Halves](../articles_maths/comparison-of-the-four-products-their-forms-and-their-halves.html) |
| the effect interval and the spectral idempotents | [Effect Algebras and Orthomodular Lattices](../articles_maths/effect-algebras-and-orthomodular-lattices.html) |
| the spectral decomposition and the idempotents | [The Biquaternion Eigenvalue Decomposition](../articles_maths/the-biquaternion-eigenvalue-decomposition.html) |

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Psi$ | Hermitian sector, real dimension four |
| $\tilde H_\Psi=h_t e_t+i\vec h_\Psi$ | observable |
| $\tilde\varrho_\Psi=\tfrac12(e_t+i\vec s_\Psi)$ | state, $\lvert\vec s_\Psi\rvert\le1$ |
| $\widetilde\Pi_{\mathrm{id},++}(\vec u)=\tfrac12(e_t+ i\vec u),\quad \widetilde\Pi_{\mathrm{id},--}(\vec u)=\tfrac12(e_t- i\vec u)$ | rank-one idempotents along $\vec u$ |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | Hermitian form |
| $p=2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde E_\Psi)$ | Born weight |
| $p_\pm=\tfrac12(1\pm\vec u\cdot\vec s_\Psi)$ | sharp-outcome weights |
| $2\,\mathrm{Sc}(\tilde\varrho_\Psi\tilde H_\Psi)=h_t+\vec s_\Psi\cdot\vec h_\Psi$ | expectation value |
| $2\,\mathrm{Sc}$ | matrix trace in the $\mathsf M_2(\mathbb C)$ image |
| $N(\tilde Q)=\tilde Q\tilde Q^\natural$ | quaternionic norm, indefinite $(1,3)$, not the probability norm |

## Further Reading

- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html). The one-system sector and the operational dictionary.
- [Product and Form Conventions](product-and-form-conventions.html). The four forms, the star, the scalar part and the order of the readings.
- [Quantum Physics in Biquaternionic Form](quantum-physics-in-biquaternionic-form.html). The density-element formalism and the measurement rule.
- [Unitarity from Centrality: The Biquaternion Norm-Preservation Theorem](unitarity-from-centrality-the-biquaternion-norm-preservation-theorem.html). The norm-preserving side of the formalism.
- [The Biquaternion Universe as an Improvement of the Quaternionic Quantum Theory](the-biquaternion-universe-as-an-improvement-of-the-quaternionic-quantum-theory.html). The comparison with the earlier quaternionic programme.
- [The Quantum–Relativity Tension and the Biquaternion Framework](the-quantum-relativity-tension-and-the-biquaternion-framework.html). The interpretive status of the Born rule and its difficulty.
- [The Relativistic Quantum Space as a Fluid](the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*, for the equivariance statement and the conditional quantum-equilibrium theorems stated as what they are.
- The mathematics: [Self-Adjoint Elements and the Positive Cone](../articles_maths/self-adjoint-elements-and-the-positive-cone.html), [States and Positive Functionals on an Involutive Algebra](../articles_maths/states-and-positive-functionals-on-an-involutive-algebra.html), and [The Plain Bilinear Product, §The Biquaternion Algebra as a JB-Algebra](../articles_maths/the-plain-bilinear-product.html#the-biquaternion-algebra-as-a-jb-algebra).

The standard background. A. Peres, *Quantum Theory: Concepts and Methods* (Kluwer, 1993), for the Hilbert-space postulate and its interpretation; M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for density operators, POVMs and the trace rule; P. Busch, M. Grabowski and P. Lahti, *Operational Quantum Physics* (Springer, 1995), for effects and the operational formulation of probability. D. Dürr, S. Goldstein and N. Zanghì, "Quantum equilibrium and the origin of absolute uncertainty," *Journal of Statistical Physics* **67** (1992) 843–907, for the typicality premise and the absolute-uncertainty theorem; A. Valentini, "Signal-locality, uncertainty, and the subquantum H-theorem. I," *Physics Letters A* **156** (1991) 5–11, for the relaxation programme.
- [Ocean-Particle Theory: Transient Excitations, Records and the Selection Gap](ocean-particle-theory-transient-excitations-records-and-the-selection-gap.html), for the additional theory that reads the localization basis and proposes a record criterion, with the weight unchanged.
