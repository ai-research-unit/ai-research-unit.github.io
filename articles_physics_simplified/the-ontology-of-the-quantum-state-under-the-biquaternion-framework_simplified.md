# __The Ontology of the Quantum State under the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-ontology-of-the-quantum-state-under-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion framework decides with unusual precision what the quantum state *is* — a positive element of the Hermitian subspace $\mathbb{B}_{\Psi}$ of scalar part $\frac12$, equivalently a point of the Bloch ball, equivalently a positive normalised functional on the observables of that same subspace — and it decides nothing about what the state is *of*: no element and no operation of the algebra selects an outcome, a preferred basis or a provenance, so every familiar interpretation remains permitted and none is forced.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ the biquaternion algebra, split as $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ into the Hermitian (informational) and anti-Hermitian (material) sectors; $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi\in\mathbb{R}^3$, $e_t$ the unit, $i$ the scalar imaginary; $\langle\cdot,\cdot\rangle_{*}=\operatorname{Sc}(\cdot\,\cdot^{*})$ the Hermitian form and $\langle\cdot\rangle_{\natural}=\cdot\,\cdot^{\natural}$ the biquaternion norm; $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ an observable; $\tilde\Pi_{\mathrm{id},1,2}(\vec u)=\frac12(e_t\pm i\vec u)$ idempotents along the unit vector $\vec u$; $\eta_\pm=\frac12(1\pm|\vec s_\Psi|)$ the eigenvalues; $\digamma_{\mathrm{mix}}\in[0,1]$ a mixing weight; $\tilde Q$ an amplitude, $\tilde Q_H$ its Hermitian square root, $\tilde Q_{\mathrm n}$ its normalised form; $\vec u_\Psi$ a measurement direction; $\theta_{\mathrm{cen}}$ the central phase; $n$ the number of qubits.

## The Load-Bearing Ideas

### 1. The element, and the three identities that fix its geometry

A state is $\tilde{Ϛ}_\Psi=\frac12(e_t+i\vec s_\Psi)$ with positivity $|\vec s_\Psi|\le1$, and three identities carry its whole structure: the square is $\tilde{Ϛ}_\Psi^2=\frac14((1+|\vec s_\Psi|^2)e_t+2i\vec s_\Psi)$, so the deviation from idempotency is a pure scalar, $\tilde{Ϛ}_\Psi^2-\tilde{Ϛ}_\Psi=\frac14(|\vec s_\Psi|^2-1)e_t$; the biquaternion norm is $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=\frac14(1-|\vec s_\Psi|^2)e_t$; and the eigenvalues are $\eta_\pm=\frac12(1\pm|\vec s_\Psi|)$. The three agree: positivity is $|\vec s_\Psi|\le1$, which is $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}\ge0$, which is $\eta_-\ge0$ — so the state set is $\{\tilde{Ϛ}_\Psi\in\mathbb{B}_{\Psi}:\langle\tilde{Ϛ}_\Psi,e_t\rangle_{*}=\frac12\langle e_t\rangle_{*},\ \langle\tilde{Ϛ}_\Psi\rangle_{\natural}\ge0\}$, the Bloch ball of radius one. That much is established and recomputed; interpretation begins only at the next question, of what these elements are physical states of.

### 2. The state is the square of an amplitude

Every nonzero biquaternion defines a state by $\tilde{Ϛ}_{\Psi,\tilde Q}=\frac{\tilde Q\tilde Q^{*}}{2\langle\tilde Q,\tilde Q\rangle_{*}}=\tilde Q_{\mathrm n}^2$, with $\tilde Q_H=\sqrt{\tilde Q\tilde Q^{*}}$ Hermitian positive semidefinite and $\tilde Q_{\mathrm n}$ the bracket-normalised amplitude: the state is the square of the amplitude. If the operator is primitive, the state is derived — what remains after the $*$-unitary factor and the overall scale are forgotten; if the state is primitive, the amplitude is an artefact of presentation. Two consequences: the amplitude is not unique as an operator factor, since the state determines $\tilde Q_{\mathrm n}$ by uniqueness of the positive square root but determines neither the scale of $\tilde Q_H$ nor its $*$-unitary factor; and the square is not a product of two states, since $\tilde{Ϛ}_{\Psi,Q}=\tilde Q_{\mathrm n}^2$ is the square of a positive element and coincides with a product of two copies of the state only when the state is pure. The boundary: this is an algebraic identity, not an ontology.

### 3. State and observable live in one space

A general observable $\tilde H_\Psi=h_te_t+i\vec h_\Psi$ lies in the same subspace, and the state is the particular case $h_t=\frac12$, $\vec h_\Psi=\frac12\vec s_\Psi$; the pairing is the positive-definite symmetric Hermitian form, giving $\frac{\langle\tilde{Ϛ}_\Psi,\tilde H_\Psi\rangle_{*}}{\langle\tilde{Ϛ}_\Psi,e_t\rangle_{*}}=h_t+\vec s_\Psi\cdot\vec h_\Psi$. Because that form is positive definite, the map $\tilde{Ϛ}_\Psi\mapsto(\tilde H_\Psi\mapsto$ that ratio$)$ is injective: an element of $\mathbb{B}_{\Psi}$ is determined by its pairings with observables, so the state regarded as a functional on observables is an element of the very space it is a functional on. Positivity of the functional is not extra: if $\tilde H_\Psi\ge0$, i.e. $h_t\ge|\vec h_\Psi|$, then $2\operatorname{Sc}(\tilde{Ϛ}_\Psi\tilde H_\Psi^{*})=h_t+\vec s_\Psi\cdot\vec h_\Psi\ge(1-|\vec s_\Psi|)|\vec h_\Psi|\ge0$, which is the state's own positivity condition seen from the dual side.

### 4. Convexity, purity, and the two blind spots

The states form a convex set, but a convex body and not a vector space: the sum of two states is not a state, and a scalar multiple is not either; the spectral decomposition $\tilde{Ϛ}_\Psi=\eta_+\tilde\Pi_{\mathrm{id},1}(\vec u_s)+\eta_-\tilde\Pi_{\mathrm{id},2}(\vec u_s)$ is one convex decomposition, unique for $\vec s_\Psi\neq0$. A state is pure exactly when $\tilde{Ϛ}_\Psi^2=\tilde{Ϛ}_\Psi$, exactly when $|\vec s_\Psi|=1$, exactly when $\langle\tilde{Ϛ}_\Psi\rangle_{\natural}=0$ — so a pure state is a zero divisor of the algebra, with $\tilde\Pi_{\mathrm{id},1}(\vec u)\tilde\Pi_{\mathrm{id},2}(\vec u)=0$ and $\tilde\Pi_{\mathrm{id},1}+\tilde\Pi_{\mathrm{id},2}=e_t$, a rank-one projector in $M_2(\mathbb{C})$ with vanishing determinant. Two negative facts are as structural as the positive ones: provenance-blindness, since a mixed state has many ensemble decompositions — for example $\tilde{Ϛ}_\Psi=\frac12\tilde\Pi_{\mathrm{id},1}(\vec r_+)+\frac12\tilde\Pi_{\mathrm{id},1}(\vec r_-)$ with two pure states of the same type, distinct from the spectral decomposition — and absence of an outcome index, since the state determines $p_\pm$ for a measurement along $\vec u_\Psi$ and nothing about which outcome occurs; no element and no operation carries the index $\pm$, which is the selection problem in algebraic form.

### 5. Not a spacetime object, not a spinor ray

The complementarity $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ puts the state on the informational side, while position, velocity, momentum, potential and current — the four-vectors of relativistic physics — lie in $\mathbb{B}_{\Phi}$. Nor is the state a spinor ray: in the correspondence, the spinor module corresponds to $\mathbb{C}^2$ and the pure states to the rays of $\mathbb{C}^2$, so the framework's pure state is the ray up to the central phase $\theta_{\mathrm{cen}}$, the real argument of a unit complex number. The interpretive consequence — that a "wavefunction ontology" and a "density-operator ontology" are the same object seen from two sides — is exactly an interpretation; the placement in the subspaces is established.

### 6. What is settled, what is permitted, and what is not decided

| settled by the algebra | not decided by the algebra |
| --- | --- |
| identity: a positive normalised element of $\mathbb{B}_{\Psi}$, a point of the Bloch ball, a normalised functional | which interpretation holds among state realism, epistemic, relational, structural |
| determinacy: the element determines every statistic and is determined by them | selection of an outcome |
| convex structure: extremes are the pure states, mixedness is a combination in the same space, purity is idempotence and zero-divisorhood, mixedness is the norm $\frac14(1-\lvert\vec s_\Psi\rvert^2)$ | a preferred basis: the pointer direction is an input to decoherence, not an output of the algebra |
| blindness: no provenance, no outcome index | provenance and the proper/improper distinction |
| subspace placement: $\mathbb{B}_{\Psi}$, not $\mathbb{B}_{\Phi}$; a ray up to $\theta_{\mathrm{cen}}$, not a spinor vector | many-qubit and field-theoretic ontology; empirical content distinguishing it from standard quantum physics |

Four readings are permitted because the element is canonical, observer-independent, provenance-blind, statistics-determining and exhausted by its pairings with observables; the framework's own hypothesis — that $\mathbb{B}_{\Psi}$ is a physically real informational sector — is an added commitment, not a consequence, and if granted it makes the state a physical element of that sector in one step. But sectorial realism is not a solution: the hypothesis supplies no outcome, no preferred basis and no dynamics of the sector, and the same equations serve under either reading. The many-qubit case fixes only the normalisation, $\operatorname{Sc}(\tilde{Ϛ}_\Psi)=2^{-n}$ for a state of $n$ qubits in $\mathbb{B}_\Psi^{\otimes n}$, and the state is not a Lorentz-covariant object in the same sense as the material four-vectors, the Lorentz action being on $\mathbb{B}_{\Phi}$.

## Five-Sentence Summary

1. A state is a positive element of $\mathbb{B}_{\Psi}$ of scalar part $\frac12$, and three identities — square deviation, norm and eigenvalues — all reduce positivity to $|\vec s_\Psi|\le1$, giving the Bloch ball.
2. The state is the square of a positive amplitude, with the amplitude not unique as an operator factor and the square not a product of two states except when pure.
3. State and observable share one space, so the state is an injective, automatically positive functional on observables.
4. States form a convex body whose extreme points are the idempotent zero divisors, and the element is blind both to provenance and to outcome.
5. The algebra settles identity, statistics, convex structure and blindness while leaving interpretation, outcome selection, preferred basis, provenance, higher-qubit ontology and empirical content undecided.

## One-Sentence Version

The biquaternion framework fixes the quantum state as a positive normalised element of $\mathbb{B}_{\Psi}$ — a Bloch-ball point that is also a positive functional on the observables of the same space and a zero divisor when pure — and thereby settles what the state is and does while leaving what it is *of* entirely to interpretation.

## What This Simplification Omits

- The recomputation notes for random pure and mixed states, the full ensemble-decomposition construction, the detailed matrix-image determinant argument, the survey of the four interpretations in full, and the notation table.

Kept: the claim; the symbol list; the three identities and the state set; the amplitude square with both readings and both consequences; the one-space cohabitation with injectivity and functional positivity; convexity, the spectral decomposition, purity as idempotence and zero divisor, and both blind spots; the subspace and spinor-ray placements with the central phase; the settled/not-decided table; the informational-sector hypothesis with its caution; and the many-qubit normalisation.
