# __The Quantum–Relativity Tension and the Biquaternion Framework (simplified)__

----> <a href="../articles_physics/the-quantum-relativity-tension-and-the-biquaternion-framework.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ (the complexification of the quaternions over the reals) offers one common language for quantum mechanics and relativity, in which several of the structural difficulties between them turn from compromises between two formalisms into properties of a single biquaternion space — a smaller claim than a solution, and a larger one than a restatement.

## The Tension

Seven structural difficulties are usually distinguished, each stated with what an answer would have to deliver. Time is a parameter in quantum mechanics (in the Schrödinger equation the time $r'_t$ is external, with no spectral decomposition) and a coordinate in relativity (one of four, mixed by the Lorentz transformation); an answer must deliver a structure in which time is not an external parameter. The Born rule is an axiom, and an answer must deliver the probability pairing from the structure rather than beside it. Spin–statistics is a theorem that needs quantum field theory, and an answer must deliver one framework containing the relativistic field and the spin representation at once. Measurement lies outside the formalism, and an answer must deliver one operation containing the reversible and the irreversible process. Quantisation is a recipe, not a derivation, and an answer must deliver a canonical passage or show that none exists. The oscillatory path integral needs a trick — the Wick rotation — and an answer must deliver a weight or measure natural to the framework. Non-locality and causality are in tension, and an answer must deliver a common structure for the light cone and for the correlation.

## The Common Ground

The reason one space can speak to both theories is a small lattice of conjugations, each with its own fixed space and its own form. Two are genuine involutions of the ring: the Hermitian conjugation ${}^{*}$ and the quaternion conjugation ${}^{\natural}$; they commute, and their composition is the coefficient conjugation. A third order-two map, the anti-Hermitian conjugation $\flat=-{}^{*}$, is an order-two map of the underlying real space, and it singles out the material sector: $\mathbb{B}_{\Phi}$ (the material sector, carrying the four-vectors and the interval) is its fixed space and $\mathbb{B}_{\Psi}$ (the informational sector) its anti-fixed space. The sector split is a split of content, not of theory: the same Lorentz congruence acts on both sectors.

From ${}^{*}$ and ${}^{\natural}$ come two forms on the same complex space: the sesquilinear form, real and positive definite, which is the Hilbert structure the Born pairing and the $*$-unitary evolution use; and the quaternionic bilinear form, complex in general and indefinite, whose zero set is the zero-divisor cone and whose value on the material sector is the interval $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ (with $r'_t$ the temporal coordinate and $r_x,r_y,r_z$ the spatial ones). Because a coefficient is complex it carries its own sign: no direction of the basis has to be labelled timelike in advance, and the signs appear only when the form is read on a real form.

One element has one scalar coefficient, and the two theories read it two ways: the relativistic interpretation makes the temporal coefficient $i r'_t$ with $c$ a constant outside it, the quantum interpretation makes it $iQ$ with $Q$ an operator inside the element. Both are the same move of the one central imaginary unit $i$ ($i^{2}=-1$), and that same move produces the two opposite signs of the interval: $\langle\tilde Q\rangle_{\natural}$ on the material sector and $-\langle\tilde Q\rangle_{\natural}$ after multiplication by $i$. The second half of the common ground is that one action form serves both groups,

$$
\Gamma_{\tilde Q_2}(\tilde Q_1)=\tilde Q_2\tilde Q_1\tilde Q_2^{*},
$$

with the three cases differing only in which class of element acts.

| Object | Relativistic face | Quantum face |
|---|---|---|
| Involution | ${}^{\natural}$ (quaternion): the metric | ${}^{*}$ (Hermitian): the Hilbert structure |
| Form on an element | general quaternionic bilinear $\sum_{\imath}Q_{1,\imath}^{2}$, indefinite | sesquilinear $\sum_{\imath}\lvert Q_{1,\imath}\rvert^{2}$, positive definite |
| Distinguished group | unit norm $\tilde U\tilde U^{\natural}=e_t$: $SL(2,\mathbb{C})$ | $*$-unitary $\tilde Q_2\tilde Q_2^{*}=e_t$: the quantum operations |
| Distinguished real form | $\mathbb{B}_{\Phi}$: four-vectors, interval $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$ | $\mathbb{B}_{\Psi}$: Bloch ball, $2\,\mathrm{Sc}\,\tilde{Ϛ}_{\Psi}=1$, $\tilde{Ϛ}_{\Psi}\ge0$ |
| Action | $\Gamma_{\tilde U}$ on $\mathbb{B}_{\Phi}$ | $\Gamma_{\tilde Q_2}$ on $\mathbb{B}_{\Psi}$ and on the spinor module |

The two real forms are related by the central imaginary unit, but they are not isomorphic as algebras: multiplication by $i$ is not a homomorphism, since $(i\tilde Q_1)(i\tilde Q_3)=-\tilde Q_1\tilde Q_3\neq i(\tilde Q_1\tilde Q_3)$, and neither sector is a subalgebra. The identity between the two faces is an identity of quadratic spaces, with $\langle i\tilde Q_1\rangle_{\natural}=-\langle\tilde Q_1\rangle_{\natural}$, and the commutator does return: $[\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi},\mathbb{B}_{\Psi}\cup\mathbb{B}_{\Phi}]\subseteq\mathbb{B}_{\Phi}$. This common ground is established mathematics, not a proposal.

## The Seven Ideas

### 1. Put states and observables in one subspace

Idea: make the objects of the quantum description elements of one four-dimensional real space. Mechanism: both are elements of $\mathbb{B}_{\Psi}$ — a state is a positive element $\tilde{Ϛ}_{\Psi}$ normalised by $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$ (with $\mathrm{Sc}$ the scalar part, the coefficient of $e_t$), an observable a general Hermitian element $\tilde H_{\Psi}$, and the pairing the normalised Hermitian form $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_{\Psi}^{*})$. A pure state is an idempotent $\tilde Q_{\mathrm{id}}=\tfrac12(e_t\pm i\vec u)$ along a unit axis $\vec u$; a mixed state is $\tilde{Ϛ}_{\Psi}=\tfrac12(e_t+i\vec s_{\Psi})$, filling the interior of the Bloch ball. Both are read on the spinor module $S=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}^{2}$, spanned by one idempotent and one nilpotent, whose Born pairing has Gram matrix $\tfrac12I_2$. Edge: the form gives the probability formula, $p_\pm=\tfrac12(1\pm\vec u\cdot\vec s_{\Psi})$, and not the identification of those numbers with physical frequencies. The Born rule is relocated from a postulate to a property of the pairing, not removed.

### 2. Let the symmetries and the operators live in the same space

Idea: do not build a quantum theory and then extend it relativistically; start from an algebra whose own transformations already are the relativistic ones. Mechanism: the Lorentz group is realised inside the algebra as the unit-norm biquaternions, and the quantum operations act by the same conjugation with the other normalisation; the spinor module of the Dirac field is the module of the qubit's spin. The compact rotations and the non-compact boosts are separated by the sign of the algebra's own invariant form, negative on the three real vector units and positive on the three imaginary units. Edge: the algebra is relativistic from the start, but the single-qubit formalism is not, since its state space is a fixed Bloch ball and a boost moves a state off the unit-weight slice; making the state space relativistic is the open work.

### 3. Derive the signs from the imaginary unit

Idea: make the Lorentzian sign pattern a consequence of the algebra. Mechanism: in the material sector the time coordinate is $i r'_t$, and the interval is the quaternion norm $\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}=\sum_{\imath}Q_{\imath}^{2}$; the single relation $i^{2}=-1$ turns it into $-{r'_{t}}^{2}+r_x^{2}+r_y^{2}+r_z^{2}$. Edge: the derived signs fix the arena; they do not settle the problem of time, which is a statement about dynamics and constraints, and the Hamiltonian constraint of canonical quantum gravity is not addressed.

### 4. Make the time a coordinate of the algebra

Idea: treat the imaginary character of time as structural, so the asymmetry between parameter and coordinate has no room to arise. Mechanism: the sectors are exchanged by multiplication by the central $i$, $i\mathbb{B}_{\Psi}=\mathbb{B}_{\Phi}$, so time is one of four coordinates and there is no slot outside the algebra for a parametric time. A relational interpretation sharpens it: the two times are the real and imaginary parts of one central coordinate $z=h_t+i r'_t$, and multiplication by $i$ is the quarter turn of that plane, so each sector is in this kinematic sense the other's clock. Edge: the exchange is invertible and of order four, so it fixes the reference and the period and not the arrow, and the constraint structure is not written.

### 5. Read the two evolutions as two classes of acting element

Idea: stop treating $*$-unitary evolution and measurement update as two kinds of process. Mechanism: both are $\Gamma$; for evolution the actor is $*$-unitary, for measurement a Hermitian idempotent. They are distinguished algebraically, since a $*$-unitary element preserves the biquaternion norm while an idempotent does not: $\langle\tilde Q_{\mathrm{id}}\rangle_{\natural}=\tilde Q_{\mathrm{id}}(e_t-\tilde Q_{\mathrm{id}})=0$, so the idempotents lie on the zero-divisor cone. The dagger product separates them as a drop of rank: a $*$-unitary actor gives $\tilde Q\tilde Q^{*}=e_t$, of rank two, an idempotent gives $\tilde Q_{\mathrm{id}}\tilde Q_{\mathrm{id}}^{*}=\tilde Q_{\mathrm{id}}$, of rank one. Edge: the algebra supplies the operation and the classes, not which element acts; the selection of the idempotent is the measurement problem restated exactly, not solved.

### 6. Read the two statistics from two classes of representation

Idea: look for spin–statistics in the representation theory of the one algebra. Mechanism: the spin half is exact and algebraic — the rotor through $2\pi$ about any axis is $-e_t$, the half-integer representations live on the spinor module where $-e_t$ acts as $-\mathrm{id}$, and the integer representations live on the material sector where it acts as $+\mathrm{id}$. In the single-mode truncation the algebra carries exactly one fermionic mode, whose ladder operators are the spin ladder operators, and no bosonic mode, since a canonical commutator would have to be central and a central scalar-free element is zero. Edge: the statistics half — which bracket is imposed — is transcribed from field theory and not forced by the algebra; the one-mode statement is finite-dimensional and suggestive, not a derivation.

### 7. Let the correlation and the light cone share one cone

Idea: give entanglement and causality one space. Mechanism: the light cone is the zero-divisor cone — the nonzero elements with $\tilde Q\tilde Q^{\natural}=0$ are the null directions of the quaternionic bilinear form, forming a complex cone closed under multiplication and invariant under the Lorentz rotors. Its material real slice is the light cone; the unit-weight slice of its informational real slice is the Bloch sphere. Edge: sharing a cone is not deriving the bound; the framework does not give the Tsirelson bound or a principle fixing where quantum correlations stop.

## The Programmes and Their Blocking Objects

Each idea opens a programme, and each programme has an object that blocks it: the idempotent formalism is built for one qubit and is blocked by the tensor product and composition rule; spin–statistics proves the spin half and is blocked by a structure forcing the bracket pairing; quantisation has faithful transcriptions of six fields and is blocked by an algebraically preferred bracket or measure; tensor products have the two-qubit algebra $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ and the Bell basis and are blocked by the question whether the framework adds to the standard product; the path integral has the phase and the Wick rotation and is blocked by the measure, the action and the space of paths; measurement has an exact restatement and is blocked by the selection rule and the classical limit; time has the kinematic pieces and is blocked by the constraint structure. What bounds all of them is that the centre of $\mathbb{B}$ is one complex dimension, so the continuous symmetry the algebra carries is the central phase and no larger: the group is $\mathrm{U}(2)$, and a group such as $SU(3)$ would need new non-central generators, which is an enlarged carrier and not a new interpretation.

## What Is Not Claimed

- The framework is not yet a complete quantum theory: for one qubit it is a reformulation, for two qubits partly so, and the many-body structure, the general dynamics of open systems and the measurement theory are incomplete.
- It does not yet give a new prediction: if it reproduces standard quantum mechanics, no experiment distinguishes it.
- The developed relativistic parts are largely classical or transcribed; the relativistic quantum theory is not yet built from the framework's own algebra.
- It does not claim a unique place among existing reformulations (geometric algebra, algebraic quantum field theory, operational quantum mechanics, quantum information).

## Object and Reading

The invariant is the algebra and its two forms; the reading is which sector is called material, which direction is called time, and which element is identified with a physical quantity. The article's own interpretation of the tension — that the parameter-versus-operator time and the indefinite-versus-definite form are the shape of one lattice of two commuting involutions read on one central number — is offered as an interpretation of the structure, not as a solution of the problem of time.

## Five-Sentence Summary

1. Quantum mechanics and relativity do not sit comfortably together, and the seven difficulties — parameter time, the axiomatic Born rule, spin–statistics, measurement, quantisation, the path-integral weight and non-locality against causality — are structural.
2. One biquaternion space carries both an indefinite Lorentzian form and a positive-definite Hilbert form, through a lattice of conjugations that assigns each its role, with the two opposite signs coming from the square of the one central imaginary unit.
3. One action form $\Gamma_{\tilde Q_2}(\tilde Q_1)=\tilde Q_2\tilde Q_1\tilde Q_2^{*}$ serves the Lorentz rotors, the quantum operations and the measurement update, the three differing only in the class of the acting element.
4. Seven ideas follow — one subspace for states and observables, symmetries and operators in one space, signs from $i^{2}=-1$, time as a coordinate, two classes of acting element, two classes of representation, one cone for correlation and light cone — and each is stated with the edge at which it stops short of a resolution.
5. The programmes have named blocking objects, the framework is not a complete quantum theory, gives no new prediction and does not claim a unique place among existing reformulations.

## One-Sentence Version

The biquaternion algebra gives quantum mechanics and relativity one common language — an indefinite metric and a positive-definite state space as two faces of one element, and one action form for Lorentz transformations, evolution and measurement — which relocates several structural difficulties into properties of a single space without resolving them.

## What This Simplification Omits

- The detailed derivation of the conjugation lattice and the comparison of the two real forms with the Wick rotation.
- The programme-by-programme inventory of built results, with the companion article for each.
- The reality-condition taxonomy (real, complex and quaternionic particles, and why a Majorana neutrino would need a different module).
- The interpretation of charge quantisation as the compactness of the internal group, and the monoid argument for the arrow of process.
- The ten further physical readings with their boundaries, including "quantisation is a choice of slot", "the path weight is the generator" and "mass is a breaking, not a product".
- The Summary of Notation and the Further Reading.

The qualifications that bear on the retained argument are kept above. What the reader does not get is the full inventory of results, the interpretive readings and the bibliographic pointers.

## Situation in Case of a Chosen Axis

**This section is conditional.** One axis is chosen for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field for a chosen axis](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
