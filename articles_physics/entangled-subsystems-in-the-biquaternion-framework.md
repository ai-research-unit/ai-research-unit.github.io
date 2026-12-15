# __Entangled Subsystems in the Biquaternion Framework__

----> <a href="../articles_physics_simplified/entangled-subsystems-in-the-biquaternion-framework_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Entanglement is the part of quantum physics where the conceptual debates are sharpest. The EPR argument, Bell's theorem, the measurement problem, the tension between instantaneous correlations and relativistic causality, and the dispute over whether "classical entanglement" deserves the name — all of these have been argued for decades, and none of them is settled. When a new formulation of quantum physics appears, it is natural to ask whether it brings new light to these debates.

This article asks that question for the biquaternion framework developed in the companion articles. The honest answer, stated up front, is: **the framework reframes the debates; it does not resolve them.** It is a reformulation of standard quantum physics, not a new theory, and it reproduces all of the standard predictions. It cannot settle an empirical dispute that standard quantum physics does not already settle, and it cannot supply a mechanism where standard quantum physics has none. What it does do is change the language in which the debates are stated, and in a few places the change of language makes the structure of the problem more visible.

The article is organized as follows. First, the biquaternion description of an entangled subsystem is recalled: the singlet as a single algebraic object, the reduced state as a reduction, the correlation function as a bilinear pairing, and no-signaling as an identity satisfied by the reduction. Then the five debates are revisited one by one, with a clear statement of what the framework does and does not contribute to each. Then the structural features of the framework that are genuinely new — as structure, not as physics — are collected. The article closes with the open questions that would have to be answered before the framework could be said to bring more than a change of notation.

The conventions are those of the companion articles. The biquaternion algebra is $\mathbb{B} = \mathbb{C}\otimes_\mathbb{R}\mathbb{H}$, with the Hermitian subspace $\mathbb{B}_{\Psi}$ and the anti-Hermitian subspace $\mathbb{B}_{\Phi}$. The quaternion units are $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_{\imath}^2 = -e_t$, and $i$ is the scalar imaginary. The two-qubit state space is the tensor product $\mathbb{B}\otimes\mathbb{B} \cong M_4(\mathbb{C})$, with the scalar part $\mathrm{Sc}(x\otimes y) = \mathrm{Sc}(x)\cdot\mathrm{Sc}(y)$, so that a full contraction of the two factors pays $4$ and a partial one pays $2$.

## The Entangled Subsystem in the Biquaternion Language

### The singlet as one algebraic object

In the standard formulation, the singlet state is a single vector $|\tilde{Ξ}_\rangle$ in $\mathbb{C}^2\otimes\mathbb{C}^2$. In the biquaternion formulation, it is a single idempotent of the tensor product:

$$
\boxed{\;\tilde\Pi_{\mathrm{id,singlet}} = \tfrac{1}{4}\left(e_t\otimes e_t + \vec e_x\otimes \vec e_x + \vec e_y\otimes \vec e_y + \vec e_z\otimes \vec e_z\right)\;}.
$$

This is the same object viewed in a different language, but the language matters for how the correlations are read. The singlet is not a pair of systems that then has to be correlated; it is one element of the tensor-product algebra, and its correlations are built into the tensor-product terms $\vec e_{\imath}\otimes \vec e_{\imath}$. There is no pair of "two separate things" whose correlation has to be explained; the algebraic object itself is not separable.

The same is true in Hilbert-space language, since $|\tilde{Ξ}_\rangle$ is also a single vector. But the biquaternion formulation makes the point more vivid, because the idempotents are the canonical objects of the algebra and the tensor product is the algebraic operation that carries the state. In the biquaternion interpretation, the entanglement is a fact about the *pairing structure* of the algebra, not about a dynamical influence passing between two systems.

### The singlet as one whole

The language of the preceding paragraph is not only a figure of speech, and it has a precise counterpart in a collective set theory. In classical mereology the whole is primitive and the parts are what a division of the whole produces; a whole has many divisions, and two different divisions do not give two different objects. The singlet is exactly of this kind. It is one algebraic object, the idempotent $\tilde\Pi_{\mathrm{id,singlet}}$, and the two subsystems appear only when the object is divided, whether by the reduction, by a local projector, or by a change of tensor basis. The divisions differ in their factors and agree in their whole, which is what the mereological language asserts of the parts of an object.

Two features of the framework acquire, in this language, the status of definitions rather than of facts. The first is that the entanglement belongs to the whole and not to either division: the reduced state $\tfrac12 e_t$ is the same for the two subsystems, and the correlations are carried by the tensor-product terms of the whole. The second is that the singlet is not a pair of systems that happen to be correlated. The pairing is the tensor product, and the tensor product is the division; the state and its divisibility are the same datum. The mathematics of this interpretation is *Mereology and Collective Set Theory*, where the whole-first construction, the division relation and the passage between a division and its factors are developed for their own sake; the interpretation itself is a **physical interpretation** and is not developed further here.

**Remark.** The mereological interpretation is a description of the tensor-product structure, in which the whole is the tensor product and the parts are its factors, and it changes nothing in the predictions. It is recorded because it makes the first entry of the list in *What the Reformulation Makes Visible* precise, and because it is the language in which a nontrivial question becomes stateable: which divisions of a given element are admissible, and what the algebra of its divisions is.

### The division rule and the admissible divisions

The question left open by the remark above is which divisions of a whole are admissible, and one interpretation of the bipartite state answers it by turning the mereology from a description of entanglement into a **generator** of it. In this interpretation the state is created by the splitting of one particle, the split is a division in the sense of *Mereology and Collective Set Theory*, and the division is further required to have integer quotients — "in nature there are no fractions during decays of particles". The quotient of the two amplitudes of the split is then restricted to the invertibles and square roots of minus one, $\{-i,i,-1\}$, and this restriction is what selects a discrete catalogue of maximally entangled states out of the continuum. The twelve patterns of *Patterns of maximally entangled states within the algebra of biquaternions* (Obojska, *Journal of Physics Communications* **4** (2020) 055018) are obtained in exactly this way, with the Bell states among them.

Two things must be kept apart in this proposal, and the corpus keeps them apart.

First, the integer-quotient rule is an **assumption**, not a consequence of the division relation. The postulates (EPT1)–(EPT3) of the companion maths article require the relation to be reflexive, transitive and non-antisymmetric; they constrain the relation and say nothing about the quotient, and in particular nothing that restricts it to the invertibles $\pm1,\pm i$ or to any finite set. The rule is a hypothesis about the physical splitting process, and it is the point at which the mereological interpretation acquires empirical content — and the point at which it can be tested.

Second, the exhaustiveness claim that comes with the rule does not survive the test. If the rule were complete, the maximally entangled states would be the twelve patterns; but the family

$$
\lvert\tilde{Ξ}_{\theta_{\mathrm{pha}}}\rangle=\tfrac{1}{\sqrt2}\left(\lvert00\rangle+\exp(i\theta_{\mathrm{pha}})\lvert11\rangle\right)
$$

is maximally entangled for every $\theta_{\mathrm{pha}}$, whereas the twelve patterns fix the relative phase to the discrete set $\{0,\pm\pi/2,\pi\}$. The rule therefore selects a proper subset, not the whole. The computation and the reason are in *The Bell Basis as the Idempotent Basis of B⊗B*, in the section *A Claimed Enumeration of the Maximally Entangled States*; the point for the present article is that the mereological interpretation of the singlet is a language, and that turning it into a selection rule requires a hypothesis that the division relation itself does not supply and that the continuum of maximally entangled states does not confirm.

### The reduced state as a reduction

The state of one subsystem is obtained by tracing out the other:

$$
\boxed{\;\rho_1 = 2\,\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id,singlet}}) = \tfrac{1}{2}e_t\;}.
$$

This is the maximally mixed state of a qubit, at the centre of the Bloch ball. Its purity is $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi,1}^2) = \tfrac{1}{2}$ and its von Neumann entropy is $\log 2$. In the biquaternion formulation, this mixedness is read off directly. The singlet contains no terms of the form $\vec e_{\imath}\otimes e_t$ with $\mu \in \{x,y,z\}$, and the entangled terms $\vec e_{\imath}\otimes \vec e_{\imath}$ with $\mu \in \{x,y,z\}$ have vanishing scalar part in the second factor: $2\,\mathrm{Sc}_2(\vec e_{\imath}\otimes \vec e_{\imath}) = \vec e_{\imath}\,2\,\mathrm{Sc}(\vec e_{\imath}) = 0$. So the reduction keeps only the $e_t\otimes e_t$ term and produces the scalar-only element $\tfrac{1}{2}e_t$, which is not idempotent. The mixedness of the reduced state is the algebraic shadow of the entanglement of the joint state.

### The correlation function as a bilinear pairing

The spin correlation function, computed in full in [The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$](the-bell-basis-as-the-idempotent-basis-of-b-tensor-b.html), is

$$
\boxed{\;E(\vec u_a, \vec u_b) = \frac{\langle\tilde\Pi_{\mathrm{id,singlet}},(i\vec u_a)\otimes(i\vec u_b)\rangle_{*}}{\langle\tilde\Pi_{\mathrm{id,singlet}},e_t\otimes e_t\rangle_{*}} = \frac{\mathrm{Sc}\!\left(\tilde\Pi_{\mathrm{id,singlet}}\circ((i\vec u_a)\otimes(i\vec u_b))\right)}{\mathrm{Sc}(\tilde\Pi_{\mathrm{id,singlet}})} = -\vec u_a\cdot\vec u_b\;}.
$$

Here $\circ$ denotes the product in $\mathbb{B}\otimes\mathbb{B}$. This is the tensor-product Hermitian form between the state idempotent and the correlation observable, whose scalar-part reading is the last step, the two factors of $4$ cancelling at normalisation. It is the same algebraic operation — the Hermitian form, with the scalar part read last — that gives the Born rule for a single qubit. The correlation function is not a separate postulate; it is the natural pairing between two elements of the tensor-product algebra.

### Steering as a conditional idempotent

The phenomenon of EPR steering — that measuring one particle's spin determines the conditional state of the other — has a particularly clean form in the biquaternion language. Suppose Alice measures particle 1 along $\vec u_a$ and obtains the outcome $+$. The unnormalized post-measurement joint state is

$$
\bigl(\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes e_t\bigr)\circ \tilde\Pi_{\mathrm{id,singlet}}\circ\bigl(\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes e_t\bigr),
$$

where $\tilde\Pi_{\mathrm{id}}(\vec u_a) = \tfrac{1}{2}(e_t + i\vec u_a)$. Computing directly, using $\tilde\Pi_{\mathrm{id}}(\vec u_a)\,\vec e_{\imath}\,\tilde\Pi_{\mathrm{id}}(\vec u_a) = \tfrac{1}{2}a_{\imath}(\vec u_a - ie_t)$ for $\mu\in\{x,y,z\}$ and $\vec u_a - ie_t = -2i\tilde\Pi_{\mathrm{id}}(\vec u_a)$, gives

$$
\boxed{\;\bigl(\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes e_t\bigr)\circ \tilde\Pi_{\mathrm{id,singlet}}\circ\bigl(\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes e_t\bigr) = \tfrac{1}{2}\,\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes \tilde\Pi_{\mathrm{id}}(-\vec u_a)\;},
$$

where $\tilde\Pi_{\mathrm{id}}(-\vec u_a) = \tfrac{1}{2}(e_t - i\vec u_a)$. The normalized post-measurement state is therefore the product state

$$
\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes \tilde\Pi_{\mathrm{id}}(-\vec u_a).
$$

The joint state is now a product: particle 1 is in the pure idempotent $\tilde\Pi_{\mathrm{id}}(\vec u_a)$, and particle 2 is in the pure idempotent $\tilde\Pi_{\mathrm{id}}(-\vec u_a)$ — spin-down along the direction Alice chose to measure, irrespective of any distance between the particles.

This is the biquaternion expression of EPR steering. The collapse of the joint state under a local projector factorizes the joint idempotent into a product of idempotents, one on each factor. The "spooky" character is that the direction $\vec u_a$ chosen by Alice appears in the conditional state of particle 2; the "non-spooky" character is that this is a *conditional* statement, not a signal, because the unconditional reduced state of particle 2 is unchanged.

### No-signaling as a reduction identity

The last observation is the algebraic content of the no-communication theorem. If Alice applies a local $*$-unitary operation $\tilde Q\otimes e_t$ to the joint state, the reduced state of particle 2 is unchanged:

$$
2\,\mathrm{Sc}_1\!\left((\tilde{U}\otimes e_t)\,\tilde{Ϛ}_{\Psi}\,(\tilde{U}^{*}\otimes e_t)\right) = 2\,\mathrm{Sc}_1(\tilde{Ϛ}_{\Psi}),
$$

where $2\,\mathrm{Sc}_1$ denotes the reduction over particle 1. This is a direct consequence of the cyclicity of $\mathrm{Sc}$: for any element $\tilde{Ϛ}_{\Psi} = \sum_i a_i\otimes b_i$ of the tensor product,

$$
2\,\mathrm{Sc}_1\!\left((\tilde{U}\otimes e_t)\,\tilde{Ϛ}_{\Psi}\,(\tilde{U}^{*}\otimes e_t)\right) = \sum_i 2\,\mathrm{Sc}(\tilde{U}a_i\tilde{U}^{*})\,b_i = \sum_i 2\,\mathrm{Sc}(a_i)\,b_i = 2\,\mathrm{Sc}_1(\tilde{Ϛ}_{\Psi}).
$$

No-signaling is not a dynamical theorem in this interpretation; it is the cyclicity of the scalar part, applied to the reduction. It says that correlations are real, that they are a property of the joint state, and that no local operation on one factor can be detected by measurements on the other.

## The Five Debates, Revisited

With the algebraic structure of the entangled subsystem in place, we can ask what the framework contributes to each of the five debates.

### Local realism and "spooky action at a distance"

The EPR argument asks whether quantum physics is *complete*: whether the state description exhausts physical reality, or whether there are additional "elements of reality" that the formalism does not represent. The argument proceeds by assuming local realism — that physical properties are localized and that no influence propagates faster than light — and concludes that either quantum physics is incomplete or the assumption of local realism is wrong.

The biquaternion framework does not answer this question. What it does is state the entangled state in a language in which the correlations are visibly *structural* rather than visibly *dynamical*. The singlet is not two systems that then have to be correlated; it is one element of the tensor-product algebra, and the correlation function is a bilinear pairing between that element and a tensor-product observable. Nothing propagates between the particles; there is a pairing rule.

Whether this structural interpretation satisfies a local realist depends on what "local realism" is taken to require. If local realism requires that all correlations be traceable to dynamical influences propagating through space, then the framework's interpretation of entanglement is incompatible with it — as is standard quantum physics. If local realism can be rephrased as a requirement on the *structure* of physical states, then the framework offers a language in which the requirement can be more sharply stated. The framework does not legislate which of these interpretations is correct; it merely makes the structural character of the correlations more explicit.

### Violation of Bell's inequalities

Bell's theorem says that no local hidden-variable model can reproduce the quantum correlations of the singlet. The framework reproduces the standard correlation function $E(\vec u_a, \vec u_b) = -\vec u_a\cdot\vec u_b$ and the standard Tsirelson bound $2\sqrt{2}$ for the CHSH combination. Bell's theorem is untouched.

What the framework changes is the *location* of the non-classicality. In the Hilbert-space formalism, the Born rule is a postulate, and the violation of Bell's inequality is a fact about joint probabilities that follows from that postulate. In the biquaternion framework, the Born rule is the normalised Hermitian form on $\mathbb{B}_{\Psi}$, read as the Hermitian pairing, and the correlation function is a bilinear pairing between a state idempotent and a tensor-product observable. The non-classicality is then a fact about the *pairing rule* of the algebra, not about an independent probabilistic postulate.

This is a clarification of where the quantum character sits, not a resolution of the tension. Bell's theorem stands: the algebra is not a local hidden-variable model, and its correlations cannot be simulated by any local classical model.

### The measurement problem

The measurement problem is the fact that standard quantum physics has two kinds of time evolution — $*$-unitary and projective — and the formalism does not say when each applies. Various solutions have been proposed (many-worlds, decoherence, collapse models, relational quantum physics), but there is no consensus.

The biquaternion framework has something structural to offer here. In standard quantum physics, $*$-unitary evolution and projective collapse are different postulates, governing different types of process. In the biquaternion framework, both are properties of *acting elements* of the algebra:

- **$*$-Unitary elements** $\tilde Q$ satisfy $\tilde Q\tilde Q^{*} = e_t$ and generate reversible evolution by rotor conjugation.
- **Idempotent elements** $\tilde\Pi_{\mathrm{id}}$ satisfy $\tilde\Pi_{\mathrm{id}}^2 = \tilde\Pi_{\mathrm{id}}$ and generate irreversible projection by the two-sided operation.

The reversible/irreversible dichotomy is not an additional postulate; it is the algebraic dichotomy between two classes of elements of one algebra. This is a genuine reframing: the measurement problem is no longer "two incompatible dynamics glued together" but "one algebra with two classes of elements."

But the reframing does not solve the problem. The framework does not say which idempotent is selected in a given measurement, or why the transition from $*$-unitary to idempotent action occurs. The selection problem persists. What the framework offers is a cleaner *statement* of the problem, not a solution.

### Instantaneous correlation versus no-communication

The conceptual tension is that measurements on one particle seem to instantaneously affect the state of a distant particle, while relativity forbids faster-than-light communication. The resolution is that the "effect" is conditional — the conditional state of particle 2 depends on Alice's choice, but the unconditional state does not — and the no-communication theorem shows that no signal can be transmitted.

In the biquaternion framework, this resolution has a clean algebraic form. The conditional statement (steering) is the factorization of the joint idempotent into a product under a local projector, as computed above. The unconditional statement (no-signaling) is the cyclicity of the reduction. The two statements together show that the correlations are real but that the marginal statistics of each subsystem are invariant under local operations on the other.

This is not a new resolution; it is the standard resolution stated in algebraic language. But the algebraic form makes vivid *why* the tension is conceptual and not physical: the correlations live in the joint state, the joint state is not accessible from either factor alone, and the reduction that gives the reduced state of either factor is invariant under local operations on the other.

### Quantum versus classical entanglement

The most contested debate in the list is whether "entanglement" is a strictly quantum phenomenon or whether analogous non-separable structures in classical wave optics and classical vector spaces deserve the name. The dispute is partly terminological and partly substantive, and the two are not always clearly separated.

The framework has something to say here, and the development is extensive enough to require a separate article. In brief, the framework contributes at two levels.

**Structurally**, the split $\mathbb{B} = \mathbb{B}_{\Phi} \oplus \mathbb{B}_{\Psi}$ suggests a candidate home for the distinction. Quantum entanglement is a property of states in the informational sector $\mathbb{B}_{\Psi}$; classical non-separability is a property of classical field configurations, which live in the material sector $\mathbb{B}_{\Phi}$ or in its complexification. Under this interpretation, the quantum state is a *fundamental* element of $\mathbb{B}_{\Psi}^{\otimes n}$, while the classical coherence matrix is a *derived* element of the same space, obtained as a second-order correlation of a deeper classical field configuration.

**Operationally**, the framework has a natural algebraic home for the criterion recently proposed by Korolkova, Sánchez-Soto, and Leuchs (arXiv:2405.15692, 2024): the distinction between quantum and classical non-separability is the **number of idempotent operations** applied to the two partitions of the state.

- **Quantum entanglement** requires **two idempotents** — two projective measurements, one on each partition — and produces **statistical correlations** between the outcomes.
- **Classical non-separability** requires **one idempotent and one $*$-unitary** — one measurement and one filter, sorter, or basis choice — and produces **deterministic correlations** between the filter setting and the single measurement outcome.

In the framework's language, this is the algebraic dichotomy between

$$
\tilde\Pi_{\mathrm{id},A} \otimes \tilde\Pi_{\mathrm{id},B} \quad (\text{quantum}) \qquad \text{and} \qquad \tilde Q_A \otimes \tilde\Pi_{\mathrm{id},B} \quad (\text{classical}),
$$

which is the same reversible/irreversible dichotomy that the framework already uses to distinguish evolution from measurement (see *The measurement problem* of this list).

The companion article, *The Quantum–Classical Divide in the Biquaternion Framework: An Operational Criterion*, develops this in detail. It engages with the Korolkova–Sánchez-Soto–Leuchs paper, maps the paper's four subsets (two objects; non-local; two measurements; non-separable) to the framework's algebra, distinguishes fundamental from derived elements of the tensor-product space, and states what the framework adds — a natural algebraic home for the criterion, and a structural reason for it — and what remains open — a dynamics of the cross-sector coupling, and an empirical prediction the operational criterion does not already have.

## What the Reformulation Makes Visible

Collecting the observations above, the biquaternion framework makes the following structural features of entanglement more visible than they are in the Hilbert-space formalism.

**1. The singlet is one algebraic object.** The entangled state is not a pair of systems whose correlation must be explained; it is one element of the tensor-product algebra, and its correlations are built into the tensor-product structure from the start.

**2. The correlation function is a bilinear pairing.** The correlation $E(\vec u_a, \vec u_b)$ is the tensor-product Hermitian form between the state idempotent and the correlation observable, read as the Hermitian pairing. It is the same algebraic operation that gives the Born rule for a single qubit. There is no additional probabilistic postulate.

**3. The reduced state's mixedness is the algebraic shadow of entanglement.** The reduction of the singlet produces $\tfrac{1}{2}e_t$, which is not idempotent. The mixedness of the reduced state is the algebraic residue of the entanglement of the joint state.

**4. Steering is a factorization of the joint idempotent.** A local projector applied to the singlet produces a product state $\tilde\Pi_{\mathrm{id}}(\vec u_a)\otimes \tilde\Pi_{\mathrm{id}}(-\vec u_a)$, with the second factor determined by Alice's choice of direction. This is the biquaternion form of EPR steering.

**5. No-signaling is cyclicity of the scalar part.** The invariance of the reduced state under local unitaries is the cyclicity of the scalar part applied to the reduction.

**6. The reversible/irreversible dichotomy is algebraic.** $*$-Unitary and idempotent elements are two classes of elements of one algebra, not two separate postulates.

**7. The quantum/classical divide has a candidate structural home.** The split $\mathbb{B} = \mathbb{B}_{\Phi} \oplus \mathbb{B}_{\Psi}$ suggests a structural criterion for where entanglement lives, and the reversible/irreversible dichotomy gives the operational criterion an algebraic home. The development of this criterion is treated in the companion article.

## What the Reformulation Does Not Claim

It is equally important to state what the framework does **not** do, since the temptation to over-read a reformulation is strong.

It does **not**:

1. **Resolve the EPR completeness question.** The framework does not say whether the state description is complete. It only states the state in a language in which the correlations are visibly structural.

2. **Change any Bell-inequality prediction.** The framework reproduces the standard correlation function and the standard Tsirelson bound. Bell's theorem stands.

3. **Solve the measurement problem.** The framework relocates the $*$-unitary/projective dichotomy into the algebra, but it does not say which idempotent is selected, or why the transition from $*$-unitary to idempotent action occurs. The selection problem persists.

4. **Provide a mechanism for the correlations, or a way to send signals.** There is no dynamical channel in the framework. The correlations are a pairing, and the pairing is invariant under local operations on one factor.

5. **Settle whether "classical entanglement" is genuine entanglement.** The framework offers a natural home for the operational criterion of Korolkova, Sánchez-Soto, and Leuchs, and a structural reason for it, but it does not yet predict anything the operational criterion does not already predict.

6. **Make an empirical prediction that distinguishes it from standard quantum physics.** As the companion articles emphasize, empirical contact is the central open problem. Until the framework predicts something that standard quantum physics does not, the debates are reframed, not resolved.

## Open Questions

The questions raised by this article are open, and they constitute an article.

**1. Empirical contact.** What quantitative prediction distinguishes the biquaternion framework from standard quantum physics? This is the central question, and the one on which the eventual evaluation of the framework depends. Without it, the framework remains a reformulation.

**2. The dynamics of the two sectors.** The framework describes the algebraic structure of $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$, but it does not specify a dynamics that couples them beyond the standard Lorentz coupling via rotor conjugation. A genuinely new coupling would be where new physical content could reside.

**3. The quantum/classical criterion.** Can the operational criterion of Korolkova, Sánchez-Soto, and Leuchs — two idempotents is quantum, one idempotent and one $*$-unitary is classical — be turned into a criterion with dynamical content, rather than a criterion about which operations are available? The companion article discusses this and the open questions it raises. The central open problem is whether the *number of available idempotents* can itself become a dynamical variable, and whether a state can transition from quantum to classical through the loss of an idempotent measurement channel.

**4. The measurement problem in the framework.** Does the algebraic dichotomy between $*$-unitary and idempotent elements suggest a resolution of the selection problem, or does it merely restate it?

**5. The status of the informational sector.** Is $\mathbb{B}_{\Psi}$ physically realised as a distinct sector, or is it only a mathematical structure that happens to describe the operator algebra of a qubit? This is the question on which the interpretive content of the framework depends.

**6. Extension to many qubits and quantum field theory.** The framework is developed for a single qubit and for two-qubit systems. The extension to $n$ qubits, to second quantization, and to quantum field theory is the natural continuation, and it is the setting in which questions about entanglement, locality, and information acquire their full content.

## Summary

The biquaternion framework is a reformulation of quantum physics, not a new theory, and its contribution to the entanglement debates is a reframing, not a resolution.

It reformulates:

- The singlet as one element of the tensor-product algebra, with correlations built into the tensor-product structure.
- The division rule that a mereological interpretation of the split may impose, and the reason it selects a proper subset rather than the whole of the continuum of maximally entangled states.
- The correlation function as a bilinear pairing, the same Hermitian form, read through the scalar part, that gives the Born rule.
- The reduced state's mixedness as the algebraic residue of the entanglement of the joint state.
- Steering as a factorization of the joint idempotent under a local projector.
- No-signaling as the cyclicity of the reduction.
- The reversible/irreversible dichotomy as the algebraic dichotomy between $*$-unitary and idempotent elements.
- The quantum/classical divide as a candidate structural distinction between $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$, and as a natural algebraic home for the operational criterion of Korolkova, Sánchez-Soto, and Leuchs, as developed in the companion article.

It does not:

- Resolve the EPR completeness question.
- Change any Bell-inequality prediction.
- Solve the measurement problem.
- Provide a mechanism for the correlations.
- Settle the classical-entanglement dispute.
- Make an empirical prediction that distinguishes it from standard quantum physics.

The honest position is this. The framework makes certain structural features of entanglement more visible, and it gives a natural algebraic home to an operational criterion that the literature has already identified as decisive. Whether that visibility and that home constitute new light on the debates, or merely a more elegant notation for the same unresolved questions, is exactly the question that the framework's own "empirical contact" open problem poses. Until the framework predicts something that standard quantum physics does not, the debates are reframed, not resolved.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$ | Material sector (anti-Hermitian): four-vectors of relativity |
| $\mathbb{B}_{\Psi}$ | Informational sector (Hermitian): states and observables |
| $\mathbb{B}\otimes\mathbb{B}$ | Two-qubit tensor product, $\cong M_4(\mathbb{C})$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Scalar imaginary, $i^2 = -1$ |
| $\tilde\Pi_{\mathrm{id,singlet}} = \tfrac{1}{4}(e_t\otimes e_t + \sum_{\imath} \vec e_{\imath}\otimes \vec e_{\imath})$ | Singlet idempotent |
| $\tilde\Pi_{\mathrm{id}}(\pm\vec u_a) = \tfrac{1}{2}(e_t \pm i\vec u_a)$ | Single-qubit idempotents along $\vec u_a$ |
| $\mathrm{Sc}_2(a\otimes b) = a\,\mathrm{Sc}(b)$ | Partial scalar part over the second factor; the reduction is $2\,\mathrm{Sc}_2$ |
| $\tilde{Ϛ}_{\Psi,1} = 2\,\mathrm{Sc}_2(\tilde\Pi_{\mathrm{id,singlet}}) = \tfrac{1}{2}e_t$ | Reduced state of particle 1 |
| $E(\vec u_a, \vec u_b) = \langle\tilde\Pi_{\mathrm{id,singlet}},(i\vec u_a)\otimes(i\vec u_b)\rangle_{*}/\langle\tilde\Pi_{\mathrm{id,singlet}},e_t\otimes e_t\rangle_{*} = 4\,\mathrm{Sc}(\cdots)$ | Correlation function (scalar part at normalisation) |
| $\tilde Q\tilde Q^{*} = e_t$ | $*$-Unitary element (reversible evolution) |
| $\tilde\Pi_{\mathrm{id}}^2 = \tilde\Pi_{\mathrm{id}}$ | Idempotent element (irreversible projection) |
| $\mathrm{Sc}(x\otimes y) = \mathrm{Sc}(x)\cdot\mathrm{Sc}(y)$ | Tensor-product scalar part; a contraction pays $4$ |
| $2\sqrt{2}$ | Tsirelson bound for the CHSH combination |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |

## Further Reading

- A. Einstein, B. Podolsky, N. Rosen, "Can quantum-mechanical description of physical reality be considered complete?" *Physical Review* **47** (1935) 777–780, for the original EPR argument.
- J. S. Bell, "On the Einstein–Podolsky–Rosen paradox," *Physics* **1** (1964) 195–200, for Bell's theorem.
- E. Schrödinger, "Discussion of probability relations between separated systems," *Mathematical Proceedings of the Cambridge Philosophical Society* **31** (1935) 555–563, for the original discussion of the reduced density matrix and steering.
- A. Aspect, P. Grangier, G. Roger, "Experimental tests of realistic local theories via Bell's theorem," *Physical Review Letters* **47** (1981) 460–463, and subsequent experiments, for the experimental violation of Bell's inequalities.
- N. Korolkova, L. Sánchez-Soto, and G. Leuchs, "An operational distinction between quantum entanglement and classical non-separability," arXiv:2405.15692 (2024), for the operational criterion discussed in *Quantum versus classical entanglement* and developed in the companion article.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the standard treatment of entanglement, Bell states, and the no-communication theorem.
- Wojciech H. Zurek, "Decoherence, einselection, and the quantum origins of the classical," *Reviews of Modern Physics* **75** (2003) 715–775, for the modern understanding of the quantum/classical transition.
- Robert F. Spekkens, "Evidence for the epistemic view of quantum states: A toy theory," *Physical Review A* **75** (2007) 032110, and subsequent work, for a careful treatment of the quantum/classical divide.
- Lidia Obojska, "Bi-particle entanglement and its quaternion representation," *Journal of Physics Communications* **2** (2018) 085021, and "Patterns of maximally entangled states within the algebra of biquaternions," *Journal of Physics Communications* **4** (2020) 055018, for the division-relation interpretation of the bipartite state and the integer-quotient rule discussed in *The division rule and the admissible divisions*.
- The companion articles of this series: [Introduction to the Biquaternion Universe](../../../articles_physics/introduction-to-the-biquaternion-universe.html), [Why Complexify Spacetime?](../../../articles_physics/why-complexify-spacetime.html), [Four-Vectors and the Interval](../../../articles_physics/four-vectors-and-the-interval.html), [States, Observables and the Born Weight](../../../articles_physics/states-observables-and-the-born-weight.html), [Quantum Physics in Biquaternionic Form](quantum-physics-in-biquaternionic-form.html), *The Exercise Articles of This Series*, and *The Quantum–Classical Divide in the Biquaternion Framework: An Operational Criterion*.
- [Mereology and Collective Set Theory](../../../articles_maths/mereology-and-collective-set-theory.html), for the whole-first construction, the division relation as a pre-order, and the language used in *The singlet as one whole*.

