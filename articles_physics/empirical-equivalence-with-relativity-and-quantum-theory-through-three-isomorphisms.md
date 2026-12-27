# __The Biquaternion Framework, Relativity and Quantum Theory: Empirical Equivalence Through Three Isomorphisms on the Developed Domains__

----> <a href="../articles_physics_simplified/empirical-equivalence-with-relativity-and-quantum-theory-through-three-isomorphisms_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

**The claim.** On every domain the corpus develops — relativistic kinematics, the classical field equations of Maxwell and Dirac, the linearised gravitational dictionary, the Newtonian limit, and the one- and few-qubit sector — the framework and the standard theory it reformulates assign the same number to the same measurement. The interval, the Lorentz group, Maxwell's equations, the Dirac equation, the Newtonian limit, the Bloch ball, the Born weights, the projective update and the Bell bounds are not merely analogous in the two formulations; they are equal, term by term. This article states the reason, and defends the claim that the equality is a result and not an accident.

**The reason, in one sentence.** The framework's objects are elements of one algebra, and the standard theory's objects are the images of those elements under three isomorphisms: the algebra onto the $2\times2$ complex matrices, the material sector onto Minkowski space, and the informational sector onto the Hermitian matrices. An isomorphism preserves the operations out of which a prediction is built. Two formulations whose objects correspond under such maps predict the same numbers. What is not a choice is the preservation; what remains a modelling choice is the identification of the module and the reading of the maps as physical states, and the strength of the claim depends on keeping the two apart.

**Two equivalences, not one.** The framework is equivalent to relativistic kinematics and classical field theory on one side, and to the quantum mechanics of a two-state carrier on the other. It does not derive a single dynamics containing both, and no article in the corpus claims one. Its unification is algebraic: one space, two sectors, one product. The equivalence is therefore a conjunction of two local results, and this article keeps them separate.

**Why this needs its own article.** The empirical position is already recorded twice. *What Would Count as a Test* states the four conditions a discriminating measurement must meet and runs the ledger of candidates; it takes the equivalence as its premise and tells the reader what would break it. *The Two Sectors* shows that the second sector is not a second particle. Neither exhibits the maps, domain by domain, and neither answers the charge that a theory predicting nothing new is not a theory. The first article is the criterion; this one is the demonstration and the defence.

**What is not claimed.** Not confirmation, not truth, not completeness, not novelty. Not equivalence with the Standard Model as a whole, with quantum field theory, or with the non-linear dynamics of general relativity: the corpus does not develop those domains, and an equivalence claim about an undeveloped domain would be empty. The particle model is a case in point, and it is named here rather than only among the objections: it lives on the enlarged carrier $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$ and imports its group, its matter content and its breaking, so it lies outside the equivalence and outside the claim. The claim is exact and local, and its scope is the two tables below.

## What Empirical Equivalence Means

Equivalence is a relation between two formulations on a domain, not between two algebras in the abstract. Four requirements fix it, and they must hold together.

| requirement | content | how a candidate fails it |
|---|---|---|
| **(E1) states** | a bijection $\varphi$ from the framework's states to the standard ones | a state with no standard counterpart, or a standard state with none |
| **(E2) observables** | an isomorphism $\psi$ preserving the operations that appear in the prediction | a linear bijection that does not preserve the product and the adjoint |
| **(E3) pairing** | $p_{\mathrm{F}}(\tilde{Ϛ}_\Psi,\tilde H_\Psi)=p_{\mathrm{S}}(\varphi(\tilde{Ϛ}_\Psi),\psi(\tilde H_\Psi))$ for every state and observable | the same states with different weights |
| **(E4) dynamics and composition** | $\varphi$ intertwines the evolution and the tensor product | a theory whose composite systems are not the standard ones |

**Why (E4) belongs in the definition.** A map of state spaces that does not carry the evolution says nothing about a sequence of measurements, and a prediction is a sequence. Composition is the sharper half. Quaternionic quantum theory is the corpus's own example: its one-particle space corresponds to a complex Hilbert space, and its composite does not correspond to the standard tensor product, because the tensor product of two quaternion modules is not a quaternion module. That is a difference in the prediction set and not a difference of notation. A proof of equivalence that stops at (E3) has proved too little.

**Equivalence is domain-relative.** The framework does not reformulate the Standard Model, the dynamics of general relativity, or quantum field theory in general. The domains it does develop are the one-qubit sector and its tensor powers, relativistic kinematics, the classical field equations of Maxwell and Dirac, the linearised gravitational dictionary, and the Newtonian limit. Each row of the tables below names one, and the maps are those of the preceding section. Outside those rows the claim is not made.

**One consequence is stated at once.** Equivalence is a property of the maps, so it is proved by exhibiting them. A claim of equivalence without maps is a hope; with them it is a computation. The next section exhibits them.

## The Three Isomorphisms

**The word is used in the sense of structure preservation, and the structure differs by case.** The first map is an isomorphism of algebras; the second is an isometry of quadratic spaces; the third is an isomorphism of Jordan algebras and of the pairing. Each preserves what the predictions of its domain are built from, and each is a bijection, so each is invertible. Nothing weaker would carry a prediction, and nothing stronger is available: the material sector is not a subalgebra, so no algebra isomorphism can be asked of it.

### The algebra onto the matrices

The identification $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ is a theorem of the corpus and not a modelling choice. The isomorphism is written $\mathsf{M}_2$, and it preserves the sum, the product and the involution. It also carries the scalar part to half the trace,

$$
\operatorname{tr}\mathsf{M}_2(\tilde Q)=2\operatorname{Sc}(\tilde Q),
$$

so every bilinear written with the scalar part has a matrix reading with the same value up to the factor of two the carrier supplies.

**What this gives.** Every equation built from the product and the conjugations is an equation about $2\times2$ matrices, and conversely. A reader may replace the biquaternion product by matrix multiplication in any display and the display remains true. Nothing can be added or lost at this level: the algebra is the matrix algebra.

**What this does not give.** The isomorphism alone does not identify the framework with a physical theory. $M_2(\mathbb{C})$ is at once the algebra of a qubit, the algebra of the Lorentz rotors, and the algebra of one qubit's observables. The physical content is supplied by the two sectors and by the identification of the module. The three isomorphisms are needed together; no one of them suffices.

### The material sector's coefficients and norm

An element of the material sector is $\tilde Q_\Phi=i q'_t\,e_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$, with real coefficient list $(q'_t,q_x,q_y,q_z)$ attached to the element. The norm is

$$
\langle\tilde Q_\Phi\rangle_{\natural}=-{q'_t}^{2}+q_x^{2}+q_y^{2}+q_z^{2},
$$

a nondegenerate form of signature $(3,1)$ on $\mathbb{B}_\Phi$. The inertia $(3,1)$ is a consequence of the square of the imaginary unit and not a choice of signature: the one minus is $i^{2}=-1$ placed on the time slot.

**The group is the same group.** The automorphisms of the norm that preserve the material sector form the Lorentz group, and the identity component is generated by the unit-norm elements, the rotors, with the double cover $SL(2,\mathbb{C})$. The derivation is *The Lorentz Group as Biquaternion Norm Automorphisms*. On the standard side the same group is a postulate. On this side it is forced by the form. The equality of the groups is therefore not an assumption of the comparison; it is one of its results.

**What this buys.** The standard kinematics is not matched by a similar-looking kinematics. It is the same quadratic form and the same group, transported. Every statement that uses only the form and the group — the interval, the light cone, the four-velocity and its norm, the mass shell, time dilation, length contraction, aberration — is carried without remainder.

### The informational sector onto the state space

The map is again the restriction of $\mathsf{M}_2$, now to the Hermitian sector. It is a linear bijection of $\mathbb{B}_\Psi$ onto the Hermitian $2\times2$ matrices, and it is an isomorphism of Jordan algebras, because the anticommutator closes on $\mathbb{B}_\Psi$ and on the Hermitian matrices alike. The four objects of the quantum formalism are its images.

| framework object | definition | standard image |
|---|---|---|
| observable | Hermitian element $\tilde H_\Psi=h_t e_t+i\vec h_\Psi$ | Hermitian matrix $\mathsf{M}_2(\tilde H_\Psi)$, eigenvalues $h_t\pm\lvert\vec h_\Psi\rvert$ |
| state | positive element $\tilde{Ϛ}_\Psi=\tfrac12(e_t+i\vec s_\Psi)$, $\lvert\vec s_\Psi\rvert\le1$ | density matrix, $\operatorname{tr}\varrho=1$ |
| pure state | idempotent $\tfrac12(e_t\pm i\vec u)$, $\lvert\vec u\rvert=1$ | rank-one projector |
| Born weight | $\dfrac{\langle\tilde{Ϛ}_\Psi,\tilde H_\Psi\rangle_{*}}{\langle\tilde{Ϛ}_\Psi,e_t\rangle_{*}}$ | $\dfrac{\operatorname{tr}(\varrho\mathsf M)}{\operatorname{tr}\varrho}$ |
| evolution | $\tilde{Ϛ}_\Psi\mapsto\tilde U\tilde{Ϛ}_\Psi\tilde U^{*}$, $\tilde U$ $*$-unitary | $\varrho\mapsto U\varrho U^{\dagger}$ |
| measurement | $\tilde{Ϛ}_\Psi\mapsto\dfrac{\tilde Q_{\mathrm{id}}\tilde{Ϛ}_\Psi\tilde Q_{\mathrm{id}}}{2\langle\tilde Q_{\mathrm{id}}\tilde{Ϛ}_\Psi\tilde Q_{\mathrm{id}},e_t\rangle_{*}}$ | $\varrho\mapsto\dfrac{P\varrho P}{\operatorname{tr}(P\varrho)}$ |

**The one point of care.** The Hermitian sector is not a subalgebra. The product of two Hermitian elements is Hermitian exactly when they commute, so the standard operator product is not the algebra's product taken inside the sector; it is the product with one conjugation on a factor. The isomorphism $\mathsf{M}_2$ carries that product because it is an algebra map and preserves the adjoint. A map that preserved only the real vector-space structure would fail (E2) here. This is the exact place where a careless proof of equivalence breaks, and it is why the table names the pairing and not only the objects. The factor two in the measurement row is the unit's trace: $\langle e_t,e_t\rangle_{*}=1$ while $\operatorname{tr}e_t=2$, so the normalisation is by twice the pairing, which is the trace in the matrix image.

**The Born rule.** The *form* of the rule is derived from the normalised Hermitian form, not postulated; its identification with empirical frequency is an interpretation. Both formulations carry the same interpretation, so it does not enter the comparison. What enters is the number, and the number is the same on both sides of the table.

## Relativity, Domain by Domain

| domain | framework | standard theory | status |
|---|---|---|---|
| interval and causal structure | norm on $\mathbb{B}_\Phi$ | Minkowski quadratic form | exact, same form |
| Lorentz group | unit-norm elements, two-to-one | $SO_{+}(1,3)$ | exact, same group |
| relativistic mechanics | four-vectors and the mass shell | four-vectors and the mass shell | exact |
| Maxwell | one product of the gradient with the field | four equations | exact transcription |
| Dirac | one element, one derivative, one carrier | four-component equation | exact transcription |
| linearised gravity | carried metric and transcribed equation | linearised Einstein equation | exact where transcribed |
| Newtonian limit | $\gamma=1$ computed from the trace reversal | $\gamma=1$ measured | exact, no deviation |

### Kinematics

The interval, the light cone, the four-velocity, the mass shell and the proper time are read on the material sector with no addition. The rotor action reproduces boosts and rotations, and the composition of two boosts is the standard one, including the Thomas–Wigner rotation. The companion articles compute each case; the table records that they are computations of the standard object and not analogues of it.

### Field equations

Maxwell's four equations are one equation in the algebra, the gradient multiplied with the field equal to the source; the scalar part carries the two divergences and the vector part the two curls, and the continuity of the current is the scalar part of the same product. The Dirac field is one element and one derivative: the chiral pair is a factorisation and not two fields, the mass is a multiplication on the other side, and the Gordon split gives $g=2$. Both are transcriptions, and the word is exact: the substitution table of the matrix conventions maps every standard display to the algebra's display term by term.

**Transcription is not a weakness here.** The article's claim is equivalence, and a faithful transcription *is* the proof of equivalence. Whether the framework adds something beyond transcription is a different question, answered in the negative for the developed domains by the test article.

### Gravity, and where the claim stops

A general Lorentzian metric is carried by a frame field, and the linearised dictionary is exact. The Newtonian limit closes: a static density gives the potential, the trace reversal gives $\gamma=1$ without being asked to, and the geodesic of the interval gives Newton's acceleration. The coefficient $16\pi$ is calibrated by the measured strength and not fixed by the algebra.

Beyond that the corpus stops, and the claim stops with it. The non-linear Einstein equation is not reached; no action for the frame exists; the frame field is inserted by hand, and every Lorentzian metric is representable, so the algebra excludes nothing. The equivalence asserted here is therefore exact on the kinematical fibre, on the linearised sector and on the Newtonian limit, and it is not asserted for the dynamics of general relativity.

### External context: the room left for a deviation

This subsection stands outside the claim. The only framework-adjacent deviation on record is itself external: a spatially varying speed of light screens the static field by a term of order $(r_s/r)^{2}$, which at the solar surface is $1.8\times10^{-11}$ and lies below the precision of the classical tests. It is not this framework's prediction. It marks how much room a deviation of this kind would have, and the answer is: very little.

## Quantum Theory, Domain by Domain

| domain | framework | standard theory | status |
|---|---|---|---|
| one qubit: states and observables | positive and Hermitian elements | density matrices and Hermitian matrices | bijection |
| Born weights | normalised Hermitian pairing | trace rule | same number |
| pure states | idempotents | rank-one projectors | same set |
| evolution | $*$-unitary congruence | unitary conjugation | same map |
| measurement | two-sided idempotent map | projection postulate | same map |
| spin | action of the units on the module | spin-$\tfrac12$ representation | same representation |
| composite systems | tensor powers of the module, $\mathbb{C}^{2^{n}}$ | tensor product $\mathbb{C}^{2}\otimes\cdots\otimes\mathbb{C}^{2}$ | same space |
| Bell and CHSH | the standard bound | the standard bound | same number |

### One carrier

The Bloch ball, the Born weights, the expectation value, the transition probability and the projective update are computed in the algebra and agree with the Hilbert-space formulas exactly. The agreement is now a theorem about the algebra, not a coincidence of two calculations: both sides are the same $2\times2$ matrices read under $\mathsf{M}_2$.

### Spin and the module

The quaternion units act on the state module and generate the spin-$\tfrac12$ representation; the double cover is the sign the field acquires on a full turn; the two chiralities are the two sides of the multiplication. These are the standard objects in the standard representation, and the carrier is the one simple module $S\cong\mathbb{C}^{2}$.

### Composition

Composite systems are tensor powers of the module, $S^{\otimes n}=\mathbb{C}^{2^{n}}$, and the alternating form of one carrier tensors to the concurrence; the monogamy inequality and the Bell bound are the standard ones. The sector split does not descend to the tensor power: no per-subsystem sector label exists. That is a limit of the framework's interpretation and not a difference in prediction, because the standard theory carries no such label either.

### The limits that matter here

The Hamiltonian is imported; the algebra selects none. The element algebra is a one-carrier algebra, and the extension is by tensor powers. There is no canonical commutation relation in the internal algebra: the commutator of two Hermitian elements has no scalar part, so no pair in $\mathbb{B}_\Psi$ can satisfy one, and the relation is independent of the framework. The measurement problem is not solved: the algebra carries no element that holds the outcome index, and that absence is stated exactly, but the Born weights, the dephasing channel and every cross section are functions of the state alone, so nothing predictive is lost. Quantum field theory is not developed.

**Each of these limits is a place where the framework assigns no prediction.** Equivalence is not claimed there, and the honesty of the claim depends on saying so. Where a Hamiltonian is inserted, it is the standard Hamiltonian; the predictions remain equal, and the framework's contribution is the language of the insertion.

## The Equivalence Statement

**Statement.** Let $D$ be one of the domains listed in the two tables. On $D$ the framework and the standard formulation are empirically equivalent: there are maps $\varphi$ on states and $\psi$ on observables satisfying (E1) to (E4), and every prediction of the framework on $D$ equals the corresponding prediction of the standard theory.

**Warrant.** On the informational side $\varphi$ and $\psi$ are the restrictions of $\mathsf{M}_2$; on the material side they are the coordinate map of the material sector composed with the relevant restriction. $\mathsf{M}_2$ is an algebra isomorphism and preserves the adjoint, hence the pairing, the unitary congruence, the idempotent update and every equation written with these operations. A prediction on $D$ is a composition of these operations, so the map carries it to the identical number. Each row is computed in a companion article, and this article collects the rows.

### The preservation lemma

**Lemma.** On a developed domain every prediction is the value of a finite expression built from six operations: the sum and the scalar multiple, the product, the adjoint, the Hermitian pairing $\langle\cdot,\cdot\rangle_{*}$, the $*$-unitary congruence and the two-sided idempotent update. Each of the three maps carries its operation to the standard operation of the same name.

| operation | framework | standard theory | carried by |
|---|---|---|---|
| linear structure | sum, scalar multiple | sum, scalar multiple | $\mathsf{M}_2$; the coordinate map |
| product | the algebra product, with one conjugation on a factor on $\mathbb{B}_\Psi$ | the matrix and operator product | $\mathsf{M}_2$ |
| adjoint | $\tilde Q^{*}$ | $M^{\dagger}$ | $\mathsf{M}_2$ |
| pairing | $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\operatorname{Sc}(\tilde Q_1\tilde Q_2^{*})$ | $\tfrac12\operatorname{tr}(M_1M_2^{\dagger})$ | $\mathsf{M}_2$ |
| form | $\langle\tilde Q\rangle_{\natural}$ | $\det M$; the Minkowski form on $\mathbb{B}_\Phi$ | $\mathsf{M}_2$; the coordinate map |
| evolution | $\tilde{Ϛ}_\Psi\mapsto\tilde U\tilde{Ϛ}_\Psi\tilde U^{*}$ | $\varrho\mapsto U\varrho U^{\dagger}$ | $\mathsf{M}_2$ |
| measurement | the update normalised by $2\langle\cdot,e_t\rangle_{*}$ | the update normalised by $\operatorname{tr}$ | $\mathsf{M}_2$ and $2\operatorname{Sc}=\operatorname{tr}$ |

*Proof.* Each row is an identity between finite matrix expressions, and each follows from the multiplicativity of $\mathsf{M}_2$ together with four scalar identities: $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2\operatorname{Sc}(\tilde Q)$, $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, $\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\tfrac12\operatorname{tr}\bigl(\mathsf{M}_2(\tilde Q_1)\mathsf{M}_2(\tilde Q_2)^{\dagger}\bigr)$ and $\mathsf{M}_2(\tilde Q^{*})=\mathsf{M}_2(\tilde Q)^{\dagger}$. A prediction is a finite composition of the six operations, so an induction on the number of operations in its expression carries it row by row to the standard expression, and no step of the induction uses a property of a particular state or observable.

**What the lemma covers and what it does not.** It yields (E2), (E3) and (E4) on the developed domains in one step, because composition is the only structure a prediction uses. It does not yield (E1). Bijectivity of the state space is a separate statement, and on the informational sector it is the statement that the positive elements at unit weight are the density matrices, which the spectral theorem supplies. On the material side (E1) is the coordinate map, which is a bijection by construction.

**Why the lemma is stated here and not delegated.** The companion articles compute the rows; this article needs the induction, because the equivalence claim is about all predictions at once and not about a list of them. A reader who accepts the six rows accepts the theorem.

**Three remarks.**

1. The equality is exact on the domains claimed, not an approximation. Where the domain is itself a limit — the Newtonian limit, the non-relativistic limit of the Dirac equation — the limit is taken on both sides.
2. The statement is not a theorem about a completed theory. It is a theorem about the maps on the developed domains, and it is silent where the framework is silent.
3. "Same predictions" is weaker than "same theory". The framework carries structure the standard formulation does not — eight real dimensions, two sectors, four conjugations — and the equivalence is a statement about the prediction map, not about the objects.

## The Objections

### The charge that the framework adds nothing

It adds three kinds of content, and the sentence confuses them. *Empirical* content is a number a measurement can separate; the framework adds none, and this article says so. *Mathematical* content is a theorem, and the corpus proves several: the algebra is $M_2(\mathbb{C})$, the norm's automorphisms are the Lorentz group, the norm square is the interval, and the positivity cone of the states and the causal cone share their boundary. *Interpretive* content is an ordering of the objects, and the framework adds one: the two sectors, the complex time, the state as an element and not a vector.

**What the defence is and is not.** It is not a claim that equivalence is a virtue in itself. It is the claim that equivalence is the correct relation between a reformulation and its target, and that here it is earned rather than assumed. Whether the earned equivalence is worth the price of discriminability is a judgement about the programme, not a theorem, and the test article states the price plainly.

### The charge that the equivalence is assumed

It is shown by the maps. Each row of the two tables names the framework object, the standard object and the operation that carries one to the other, and each row's computation is in a companion article. The maps are isomorphisms proved in the corpus, not fit to the data.

### The charge that a larger algebra must predict more

A larger algebra can change a prediction in two ways: by adding a term with a coefficient, or by restricting the states, observables and composites the theory admits. The second way is closed by the lemma and not by the coefficient: the maps are bijections that preserve the operations, so the developed domains admit exactly the standard states, observables and composites, and the framework excludes nothing. The first way is closed by inspection: the corpus writes no action joining the sectors beyond the rotor, and the rotor *is* the Lorentz action, so the second sector enters the developed predictions in exactly two ways, as the rotor and as the maps of *The Two Sectors*, and neither carries a constant. *Reading an Extra Component* states the general form: a surplus component is a prediction when it enters an action, a restriction when it removes states, and a reading when it does neither.

### The triplet, the particle model and the field theory

The objection is correct about the whole of quantum theory and wrong about the domains claimed. The element algebra is single-carrier: its own continuous group is $U(2)$, no three-dimensional module of $\mathbb{B}$ exists, and a three-level ladder has no element. The corpus's particle model lives on the enlarged carrier $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$, where $SU(3)$ exists; but the group, the matter content and the breaking are imported from the standard theory there, and an imported structure reproduces the standard predictions while adding none. A quantum field theory needs a continuum carrier and a dynamics; the corpus supplies neither. On the one-qubit and few-qubit domains the equivalence is exact, and those are the domains in the table.

### The charge of unfalsifiability

This is the strongest objection and the one worth answering with care, because it confuses two properties.

- **Falsifiable** means: there is an observation that would refute the theory.
- **Discriminable** means: there is an observation that would separate the theory from a rival.

Empirical equivalence destroys discriminability and leaves falsifiability intact. If the framework's prediction set on $D$ equals the standard theory's, then any observation that refutes the standard theory refutes the framework through the same map. A theory that predicts exactly what a falsifiable theory predicts is falsifiable. It cannot be *selected* over that theory by experiment, and that is the real cost — a cost in confirmation, not in content.

**One qualification.** The inheritance is exact only where the prediction sets coincide. Where the framework assigns no prediction, it is not falsified by a measurement that the standard theory survives, because it made no claim. The claim of equivalence is therefore also a claim of falsifiability, domain by domain, and the two stand or fall together.

### The charge that different axioms make a different theory

The axiom sets differ: the framework derives the Lorentz group from the norm and the Born form from positivity, while the standard formulation postulates both. Prediction sets are not axiom sets. Two axiomatisations of one prediction set are the normal situation in physics, and the derivation is what makes the equality exact rather than approximate: a derived Born form cannot differ from the standard one, because it is the same form.

## What Would Break the Equivalence

Three routes, and the article that owns each.

1. **A map that fails.** A domain on which no bijection preserves the pairing. The known near-case is quaternionic quantum theory, whose composition fails; the corpus's improvement article records it, and the framework avoids it by taking the complex numbers as scalars.
2. **A derived deviation.** A quantity the algebra fixes and the standard theory does not. None derived from the algebra is on record. The nearest case is the particle model's extra states — six leptoquarks, $W_{R,\pm}$, $Z_R$ and heavier scalars — which sit above a strong-breaking scale bounded only from below. With no fixed scale the states are not yet a test, and the model imports its group and content.
3. **A coupling with a coefficient.** An action joining the two sectors beyond the Lorentz rotor. None exists, and the test article names it as the framework's largest gap and its most natural completion. The corpus also gives the structural reason: the material sector is where the forces and the Lagrangian live — the connections live in the anti-Hermitian subspace, the fields are read at the material point, the action integrates the four material coordinates — and the informational sector is where the states, observables and the Born weight live, not a second set of fields to couple to (*the second sector is not a second particle*). A cross-sector dynamics would be a force between the sector of fields and the sector of states, and there is no such second thing to act on; what crosses the split is shared algebraic structure (the Lorentz group acting on both, the N-null cone read twice, the conjugations, the four conservation laws), not a force. An inserted coupling would carry an undetermined strength and would test the insertion, not the algebra.

**What a break would look like.** A number, an experiment and a bound, in that order. A structure that merely differs is a reading; a structure that shifts a measured number is a test. The test article's four conditions are the filter, and this article does not repeat them.

## What the Equivalence Buys

Equivalence is not only a constraint; it is the ground on which the framework's explanatory claim stands. Because the standard structures are derived here, the framework can say *why* they are what they are, and that statement is not available to a formulation that postulates them. The Lorentz group is the automorphism group of the norm, so the group is not an independent fact about nature but a fact about the form the interval already carries. The Born weights are the Hermitian pairing of two elements of one sector, so the rule is a pairing and not an extra axiom about probabilities. The complex structure is a theorem with an explicit hypothesis: an invertible element $\tilde X$ with $\tilde X\tilde H\tilde X^{*}=\tilde H$ for every Hermitian $\tilde H$ lies in $\mathbb{C}e_t$, so a transformation that preserves the spectrum of every observable is a phase, and the structure of quantum theory is the same structure that puts the minus in the interval. The claim is about the algebra under that hypothesis, not a claim that no other structure was available to nature. The two sectors are the two eigenspaces of one conjugation, so the division of physics into a material and an informational half is one algebraic split.

**The honest form of the claim.** These are gains in the order of explanation. They are not gains in empirical content, and no experiment can confirm them. A reader who wants a new number will not find one here; a reader who wants to know what the standard structures have in common will.

## Summary

- Empirical equivalence is a relation between formulations on a domain, fixed by four requirements: states, observables, the prediction pairing, and the dynamics with composition.
- The framework's equivalence rests on three structural identifications: $\mathbb{B}\cong M_2(\mathbb{C})$, the material sector with its norm of signature $(3,1)$, and the informational sector onto the Hermitian matrices.
- Each isomorphism preserves the operations a prediction is made of, and the preservation lemma turns that into an induction over the operations any prediction uses.
- The claim is exact and local. It is not made for the Standard Model, for quantum field theory, or for the non-linear dynamics of general relativity, which the corpus does not develop.
- Equivalence destroys discriminability and leaves falsifiability intact: the framework is refuted by whatever refutes the standard theory on the same domain.
- The gain is an order of explanation — the Lorentz group from the norm, the Born form from positivity, the imaginary unit from the centre, the two sectors from one conjugation — and not a new prediction.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ |
| $e_t$ | the unit of the basis, the scalar axis, and the order unit of the positive cone |
| $e_x,e_y,e_z$ | the three vector units, with $e_{\imath}^{2}=-1$ |
| $\operatorname{Sc}\tilde Q$ | the scalar part, the coefficient of $e_t$ |
| $\mathbb{B}_\Phi$ | the material sector, anti-Hermitian, the four-vectors |
| $\mathbb{B}_\Psi$ | the informational sector, Hermitian, states and observables |
| $\mathsf{M}_2$ | the $2\times2$ algebra isomorphism |
| $\tilde Q^{\natural}$ | the reversion, which fixes $e_t$ and negates the vector units |
| $\tilde Q^{*}$ | the adjoint, the complex conjugate of the reversion |
| $\langle\tilde Q\rangle_{\natural}$ | the quaternionic norm, $\tilde Q\tilde Q^{\natural}=\sum_{\imath}Q_{\imath}^{2}$ |
| $\langle\tilde Q_1,\tilde Q_2\rangle_{*}$ | the Hermitian form, $\operatorname{Sc}(\tilde Q_1\tilde Q_2^{*})$ |
| $\tilde H_\Psi$ | an observable, a Hermitian element |
| $\tilde{Ϛ}_\Psi$ | a state, a positive element normalised by $\langle\tilde{Ϛ}_\Psi,e_t\rangle_{*}=\tfrac12$ |
| $\tilde Q_{\mathrm{id}}$ | an idempotent, the analyser of a measurement |
| $\mathsf M$ | the matrix of an observable, $\mathsf M=\mathsf M_2(\tilde H_\Psi)$ |
| $\varphi,\psi$ | the maps on states and on observables |
| $D$ | a developed domain of standard physics |

The state is written $\tilde{Ϛ}_\Psi$ because the corpus reserves the glyph (*Reserved Letters Conventions*); $\varrho$ appears only in the matrix image, where it is the standard letter.

## Further Reading

- [What Would Count as a Test: The Four Conditions and the Barrier of Empirical Equivalence](what-would-count-as-a-test-the-four-conditions-and-the-barrier-of-empirical-equivalence.html). The criterion and the ledger: what would break this equivalence, and why no candidate has.
- [The Two Sectors: The Hermitian Split and the Four Bridges](the-two-sectors-the-hermitian-split-and-the-four-bridges.html). The four operations that couple the sectors, and why none of them carries a constant.
- [The Lorentz Group as Biquaternion Norm Automorphisms](the-lorentz-group-as-biquaternion-norm-automorphisms.html). The group derived from the form rather than postulated.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html). The state space, the weights and the update, with the limits of each.
- [The Newtonian Limit: Closing the Chain](the-newtonian-limit-closing-the-chain.html). The gravitational equivalence, and the exact place where it stops.
- [The Einstein Field Equations in the Biquaternion Framework: The Linearised Dictionary and the Non-Linear Gap](the-einstein-field-equations-in-the-biquaternion-framework-the-linearised-dictionary-and-the-non-linear-gap.html). What the dictionary carries and what it does not.
- [Reading an Extra Component: The Gürsey Default, the Reversion Test, and the Prior-Art Warning](reading-an-extra-component-the-gursey-default-the-reversion-test-and-the-prior-art-warning.html). Why a surplus structure is not a prediction.
- [The Biquaternion Universe as an Improvement of the Quaternionic Quantum Theory](the-biquaternion-universe-as-an-improvement-of-the-quaternionic-quantum-theory.html). The comparison whose failure mode — composition — fixes the fourth requirement.
