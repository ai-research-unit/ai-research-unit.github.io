# __Quantum Physics: Foundations and Structure (simplified)__

----> <a href="../articles_physics/quantum-physics-foundations-and-structure.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Standard quantum physics rests on four postulates — states are density matrices, observables are Hermitian operators, closed-system dynamics is $*$-unitary, and measurement is projective — and everything else, including the Born rule, entanglement and decoherence, is a consequence or an application of them.

**Symbols:** $\mathcal H$ the complex Hilbert space; $\rho$ the state operator (density matrix) with $\rho\ge0$ and $\operatorname{Tr}\rho=1$; $A$ an observable, self-adjoint, $A=A^\dagger$, with spectral decomposition $A=\sum_a aP_a$ over orthogonal projectors $P_a$ summing to the identity; $r_t^{\prime}$ the time coordinate; $U(r_t^{\prime},r_{t,0}^{\prime})$ the $*$-unitary evolution operator; $H$ the Hamiltonian; $h$ the action quantum, $c$ the speed of light; $p(a)$ the probability of outcome $a$; $|\tilde\Xi(r_t^{\prime})\rangle$ a pure state vector, $\theta_{\mathrm{prp}}=(r_t^{\prime}-r_{t,0}^{\prime})\frac{2\pi}{hc}$ the propagation angle; $A_H$ a Heisenberg-picture observable; $\mathcal H_A\otimes\mathcal H_B$ a composite space; $\rho_A=\operatorname{Tr}_B\rho$ a reduced state; $a_{ij}$ the coefficients of a composite observable.

## The Load-Bearing Ideas

### 1. The four postulates, and what each supplies

| postulate | object | rule |
| --- | --- | --- |
| 1, states | density matrix $\rho$ on $\mathcal H$ | $\rho\ge0$, $\operatorname{Tr}\rho=1$; rank-one projectors are pure, the rest mixed |
| 2, observables | self-adjoint $A=A^\dagger$ | the possible results of measuring $A$ are its eigenvalues |
| 3, dynamics | $U(r_t^{\prime},r_{t,0}^{\prime})$ | $\rho(r_t^{\prime})=U\rho(r_{t,0}^{\prime})U^\dagger$ with $i\frac{h}{2\pi}c\frac{d}{dr_t^{\prime}}U=HU$ and $U(r_{t,0}^{\prime},r_{t,0}^{\prime})=I$ |
| 4, measurement | projectors $P_a$ of $A=\sum_aaP_a$ | $p(a)=\operatorname{Tr}(P_a\rho)$ and post-measurement $\rho_2=\frac{P_a\rho P_a}{\operatorname{Tr}(P_a\rho)}$ |

These four are the foundation; the uncertainty principle, the no-cloning theorem, entanglement and decoherence are consequences or applications of them. An observable's spectral decomposition has $P_aP_b=\delta_{ab}P_a$ and $\sum_aP_a=I$, and its trace is $\operatorname{Tr}A=\sum_aa\dim P_a$; only the traceless part determines measurement properties, up to a shift of all eigenvalues by a constant. Two observables are compatible — simultaneously measurable — if and only if they commute, $[A,B]=AB-BA=0$; if they do not, they cannot be measured simultaneously with arbitrary precision. Dynamics is reversible because $U^\dagger U=UU^\dagger=I$, whereas the projection $P_a$ of measurement is not, and that asymmetry is one of the structural features of the theory.

### 2. The Born rule is the bridge, and it is a postulate

For $A=\sum_aaP_a$ in state $\rho$ the probability of outcome $a$ is $p(a)=\operatorname{Tr}(P_a\rho)$, and the expectation value is $\langle A\rangle_\rho=\sum_aap(a)=\operatorname{Tr}(A\rho)$, a real number since both operators are Hermitian. The rule is the bridge between the formalism and the empirical content, and its status is axiomatic: it is a postulate, not a theorem, of standard quantum physics. It can be motivated by Gleason's theorem, by decision-theoretic arguments or by envariance, but it is not derived from the other postulates in a universally accepted way.

### 3. Two pictures, one prediction

In the Schrödinger picture the state evolves and the observables are fixed, for a pure state by $i\frac{h}{2\pi}c\frac{\partial}{\partial r_t^{\prime}}|\tilde\Xi\rangle=H|\tilde\Xi\rangle$ with solution $|\tilde\Xi(r_t^{\prime})\rangle=U|\tilde\Xi(r_{t,0}^{\prime})\rangle$, $U=\exp(-i\theta_{\mathrm{prp}}H)$ for a time-independent $H$, and for a density matrix by the von Neumann equation $i\frac{h}{2\pi}c\frac{\partial\rho}{\partial r_t^{\prime}}=[H,\rho]$. In the Heisenberg picture the state is fixed and $A_H(r_t^{\prime})=U^\dagger AU$, obeying $i\frac{h}{2\pi}c\frac{dA_H}{dr_t^{\prime}}=[A_H,H]$. The two pictures are related by a $*$-unitary transformation and give the same predictions.

### 4. Qubits, and the generalised measurement

A two-state system has $\mathcal H\cong\mathbb{C}^2$; its pure states are rays on the Bloch sphere, its observables are built from the Pauli matrices, and the Born rule specialises to the Bloch-vector formula. The projective measurement of Postulate 4 is the sharp case of a wider class: POVMs replace orthogonal projectors by positive operators summing to the identity, and Kraus operators describe the state update of an open system, i.e. a quantum channel. This generality is what makes the formalism applicable to noisy and open systems without changing the postulates.

### 5. Composite systems, and what entanglement is

A composite system has $\mathcal H=\mathcal H_A\otimes\mathcal H_B$, of dimension the product of the two, with observables $A=\sum_{ij}a_{ij}A_i\otimes B_j$; two qubits give $\mathbb{C}^2\otimes\mathbb{C}^2\cong\mathbb{C}^4$. A product state is $\rho=\rho_A\otimes\rho_B$; a pure state that is not a product state is entangled, while for mixed states the criterion is separability — a convex combination of product states — and entanglement is its failure. The canonical examples are the Bell states $|\Xi_\pm\rangle=\frac{1}{\sqrt2}(|00\rangle\pm|11\rangle)$ and $|\tilde\Xi_\pm\rangle=\frac{1}{\sqrt2}(|01\rangle\pm|10\rangle)$, maximally entangled, violating Bell inequalities and not writable as convex combinations of product states. Reducing by the partial trace, $\rho_A=\operatorname{Tr}_B\rho$, gives $\rho_A$ and $\rho_B$ for a product state, but for an entangled state the reduced states are mixed even when the composite is pure — and that mixedness is what makes entanglement a resource rather than a correlation.

### 6. The checklist, and the open issues

A comprehensive quantum theory must contain ten items: a state space; a description of observables; a Born rule; a dynamics; a measurement rule; a composition rule with tensor product and partial trace; a symmetry group; a relativistic extension with the Lorentz group; a classical limit; and an interpretation. The first six are the mathematical skeleton, items 7–9 structural constraints, and item 10 interpretive; any reformulation must reproduce all ten, explain why one is not needed, or replace it with something structurally better. Five open issues remain: the measurement problem, since the theory has two kinds of time evolution and does not say when each applies; the Born rule, a postulate rather than a theorem; quantisation, since canonical, path-integral and deformation quantisation can give different results and the right one is not always known; quantum gravity, where the problem of time, non-renormalisability and the role of the observer all appear; and interpretation, where the meaning of the state, the role of measurement and the status of probabilities remain debated.

## Five-Sentence Summary

1. Four postulates — states as density matrices, observables as Hermitian operators, dynamics as $*$-unitary, measurement as projective — generate the whole theory.
2. The Born rule $p(a)=\operatorname{Tr}(P_a\rho)$ is the bridge to experiment and is itself a postulate.
3. The Schrödinger and Heisenberg pictures are $*$-unitary-equivalent descriptions with identical predictions, and the projective rule generalises to POVMs and Kraus operators.
4. Composite systems use tensor products, and entanglement is the failure of separability, with the Bell states as the maximal examples and mixed reduced states as the signature.
5. Ten items define a comprehensive theory, and five open issues — measurement, the Born rule, quantisation, quantum gravity, interpretation — motivate reformulation.

## One-Sentence Version

Standard quantum physics is four postulates — density matrices, Hermitian observables, $*$-unitary dynamics and projective measurement — from which the Born rule, the two pictures, generalised measurements, entanglement and the ten-item checklist all follow, while the measurement problem, the axiomatic Born rule, quantisation ambiguity, quantum gravity and interpretation remain open.

## What This Simplification Omits

- The Bloch-sphere parametrisation and Pauli-matrix algebra, the spectral-decomposition and purity proofs, the POVM and Kraus constructions in detail, the Bell-inequality discussion, the notation table, and the further-reading list.

Kept: the claim; the symbol list; the four postulates as a table with their exact rules; compatibility, tracelessness and reversibility; the Born rule with its axiomatic status and the three motivations; both pictures with their equations and the propagation angle; qubits, POVMs and channels; tensor products, separability, the Bell states and the partial trace; the ten-item checklist with its three-part division; and all five open issues.
