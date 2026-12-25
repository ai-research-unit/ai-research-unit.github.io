# __Quantum Gates and Circuits in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/quantum-gates-and-circuits-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A gate is a single $*$-unitary element $\tilde Q$ of $\mathbb{B}$ acting by conjugation, $\tilde Ϛ_\Psi\mapsto\tilde Q\tilde Ϛ_\Psi\tilde Q^{*}$ with $\tilde Q\tilde Q^{*}=e_t$, a circuit is the product of such elements, and a channel is a gate exactly when its Kraus rank is one.

**Symbols:** $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$; $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi\in\mathbb{R}^{3}$; $\mathbb{B}_\Psi$ the Hermitian subspace, $\mathbb{B}_H$ the unit real quaternions, $\mathbb{B}_C$ the centre; $\mathcal U=\{\tilde Q:\tilde Q\tilde Q^{*}=e_t\}\cong\mathrm{U}(2)$; $\theta_{\mathrm{pha}}$ the central phase; $\tilde u_{\mathrm r}$ a unit real quaternion with axis $\vec u_{\mathrm r}$ and angle $\theta_{\mathrm{rot}}$; $R(\tilde Q)\in SO(3)$ the Bloch rotation; $\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})$ the complementary idempotents; $p$ a dephasing strength.

## The Load-Bearing Ideas

### 1. The gate group and the invisibility of the global phase

A gate is a $*$-unitary element, boxed as $\mathcal U=\{\tilde Q\in\mathbb{B}:\tilde Q\tilde Q^{*}=e_t\}\cong\mathrm{U}(2)$, and composition is algebra multiplication. Every $*$-unitary factorises as $\mathrm{U}(2)=\mathrm{U}(1)\cdot SU(2)$ with $\tilde Q=\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r}$, $\theta_{\mathrm{pha}}\in\mathbb{R}$, $\tilde u_{\mathrm r}\in\mathbb{B}_H$, $\tilde u_{\mathrm r}\tilde u_{\mathrm r}^{\natural}=e_t$, the unit real quaternions being exactly the image of $SU(2)$. The phase is not observable in the action: $(\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r})\tilde Ϛ_\Psi(\exp(i\theta_{\mathrm{pha}})\tilde u_{\mathrm r})^{*}=\tilde u_{\mathrm r}\tilde Ϛ_\Psi\tilde u_{\mathrm r}^{*}$, so the kernel of $\tilde Q\mapsto\Xi_{\tilde Q}$ is the unit circle $\mathrm{U}(1)\subset\mathbb{B}_C$ and the effective gate group is boxed $\mathrm{U}(2)/\mathrm{U}(1)\cong PU(2)\cong SO(3)$, acting on the Bloch ball by proper rotations that fix the scalar part and preserve $\lvert\vec s_\Psi\rvert$, hence the purity $2\mathrm{Sc}(\tilde Ϛ_\Psi^{2})=\frac12(1+\lvert\vec s_\Psi\rvert^{2})$ and the spectrum. A rotation gate is $\tilde u_{\mathrm r}(\theta_{\mathrm{rot}})=\cos\frac{\theta_{\mathrm{rot}}}{2}e_t+\sin\frac{\theta_{\mathrm{rot}}}{2}\vec u_{\mathrm r}$ with $\vec u_{\mathrm r}^{2}=-e_t$, acting as the rotation by $\theta_{\mathrm{rot}}$ about $\vec u_{\mathrm r}$, with the half-angle the double cover $\tilde u_{\mathrm r}(\theta_{\mathrm{rot}}+2\pi)=-\tilde u_{\mathrm r}(\theta_{\mathrm{rot}})$. A Hermitian $*$-unitary satisfies $\tilde Q^{2}=\tilde Q\tilde Q^{*}=e_t$, i.e. it is an involution.

### 2. The standard single-qubit gate set

| Gate | Biquaternion form | Algebraic property |
| --- | --- | --- |
| Pauli $X,Y,Z$ | $\tilde Q_x=i\vec e_x$, $\tilde Q_y=i\vec e_y$, $\tilde Q_z=i\vec e_z$ | each squares to $e_t$: an involution, a $\pi$-rotation |
| Hadamard | $\tilde Q_{\mathrm{Had}}=\frac{i}{\sqrt2}(\vec e_x+\vec e_z)$ | Hermitian, $\tilde Q_{\mathrm{Had}}^{2}=e_t$ |
| phase $S$ | $\tilde Q_{\mathrm{ph}}=\frac{1}{\sqrt2}(e_t+\vec e_z)=\tilde u_{e,3}(\frac{\pi}{2})$ | $\tilde Q_{\mathrm{ph}}^{2}=\vec e_z$ |
| $T$ | $\tilde Q_T=\cos\frac{\pi}{8}e_t+\sin\frac{\pi}{8}\vec e_z=\tilde u_{e,3}(\frac{\pi}{4})$ | $\tilde Q_T^{2}=\tilde Q_{\mathrm{ph}}$, $\tilde Q_T^{8}=-e_t$, $\tilde Q_T^{16}=e_t$ |

The Pauli products are $\tilde Q_x\tilde Q_y=i\tilde Q_z$, $\tilde Q_y\tilde Q_z=i\tilde Q_x$, $\tilde Q_z\tilde Q_x=i\tilde Q_y$, $\tilde Q_x\tilde Q_z=-\tilde Q_z\tilde Q_x$ and $\tilde Q_x\tilde Q_y\tilde Q_z=ie_t$ — the central factor $ie_t$ being the price of writing the Pauli matrices in a basis of real quaternions. The Hadamard is the $\pi$-rotation about $(\vec e_x+\vec e_z)/\sqrt2$, exchanging the $\vec e_x$ and $\vec e_z$ axes and reversing $\vec e_y$: $\tilde Q_{\mathrm{Had}}\tilde Q_z\tilde Q_{\mathrm{Had}}=\tilde Q_x$, $\tilde Q_{\mathrm{Had}}\tilde Q_x\tilde Q_{\mathrm{Had}}=\tilde Q_z$, $\tilde Q_{\mathrm{Had}}\tilde Q_y\tilde Q_{\mathrm{Had}}=-\tilde Q_y$, the sign being harmless because $-e_t$ is central. The phase gate squares to $\vec e_z$, not to $Z=i\vec e_z$, which differs by the central phase $-i$, so $\tilde Q_{\mathrm{ph}}^{2}$ and $\tilde Q_z$ define the same gate; and $T$ has order eight as a gate and order sixteen as an element of $SU(2)$.

### 3. Multi-qubit gates and the controlled construction

For $n$ qubits the arena is $\mathbb{B}^{\otimes n}\cong M_{2^{n}}(\mathbb{C})$ with the trace multiplying over factors, $\mathrm{tr}_\mathbb{B}\mathsf M_2(e_t)=2$; local gates on different factors commute. A controlled gate is built from an idempotent on the control factor and a gate on the target: $\tilde Q_{\tilde Q}=\tilde\Pi_{\mathrm{id},++}(\vec u_{\mathrm r})\otimes e_t+\tilde\Pi_{\mathrm{id},--}(\vec u_{\mathrm r})\otimes\tilde Q$, a single element of $\mathbb{B}\otimes\mathbb{B}$ that is $*$-unitary because $\tilde Q_{\tilde Q}\tilde Q_{\tilde Q}^{*}=\tilde\Pi_{\mathrm{id},++}^{2}\otimes e_t+\tilde\Pi_{\mathrm{id},--}^{2}\otimes\tilde Q\tilde Q^{*}=(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})\otimes e_t=e_t\otimes e_t$, the cross terms vanishing by orthogonality. With control axis $\vec u_z$: the CNOT is $\tilde\Pi_{\mathrm{id},++}(\vec u_z)\otimes e_t+\tilde\Pi_{\mathrm{id},--}(\vec u_z)\otimes(i\vec e_x)$, the CZ the same with $i\vec e_z$, and the SWAP is $\frac12(e_t\otimes e_t-\vec e_x\otimes\vec e_x-\vec e_y\otimes\vec e_y-\vec e_z\otimes\vec e_z)$; all three were verified $*$-unitary, Hermitian and involutive. The circuit identities $\mathrm{SWAP}=\tilde Q_{12}\tilde Q_{21}\tilde Q_{12}$ (the three-CNOT decomposition) and $\tilde Q_{12}=(I_2\otimes\tilde Q_{\mathrm{Had}})\mathrm{CZ}(I_2\otimes\tilde Q_{\mathrm{Had}})$ were verified in the tensor algebra, as was $(\tilde Q_{12})\mathrm{SWAP}=\mathrm{SWAP}(\tilde Q_{21})$.

### 4. Circuits are gates; channels are sums

The reversible/irreversible split reads: boxed, reversible $\Leftrightarrow$ Kraus rank one $\Leftrightarrow$ $\Xi=\Xi_{\tilde Q}$ for a $*$-unitary $\tilde Q$ $\Leftrightarrow$ $\Xi$ is a gate. Closure: the composition of two gates is a gate, since the product of two unitaries is $*$-unitary — so a circuit built only from gates is one element, of Kraus rank one and invertible, with the inverse circuit the reversed product of inverses. Irreversibility is a sum: a channel is irreversible precisely when its Kraus rank is at least two, i.e. a sum of conjugations — dephasing is the canonical example, $\Xi_{\mathrm{deph},p}(\tilde Ϛ_\Psi)=(1-p)\tilde Ϛ_\Psi+p(\tilde\Pi_{\mathrm{id},++}\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},--})$, acting as $\vec s_\Psi\mapsto(1-p)\vec s_\Psi+p(\vec u_{\mathrm r}\cdot\vec s_\Psi)\vec u_{\mathrm r}$ with Bloch matrix $\operatorname{diag}(1-p,1-p,1)$, of determinant $(1-p)^{2}$. The same complementary idempotents appear in both: inside a single $*$-unitary element they give the controlled gate, both branches surviving with their coherence retained, while applied to the state they replace it by a mixture — the sharpest statement of coherent versus incoherent use. The channel set is convex with the gates among its extreme points.

### 5. The classical control and the Clifford group

Composition of gates is algebra multiplication, so identities among gates are identities among products — e.g. the Hadamard conjugations above — and the Clifford group is the normaliser of the Pauli group in the gate group, with an octahedral rotation image. The whole formalism is standard quantum information theory in biquaternion notation, and the gate-versus-channel contrast is the algebra's own dichotomy rather than an added postulate.

## What the Reformulation Does Not Claim

No new theory of quantum computation: the formalism is standard quantum information theory in biquaternion notation and is empirically empty by itself. No re-derivation of the universality theorems — the statement that $\{H,T\}$ generates a dense subgroup is inherited; the article records the generators but proves no approximation theorem. No claim about fault tolerance, error correction or resource theories. No resolution of the measurement problem: the controlled-gate-versus-channel contrast states the algebraic difference precisely but does not say why a physical circuit contains one rather than the other. And no justification of the tensor-product arena, whose status is an inherited open question; everything holds inside $\mathbb{B}^{\otimes n}$ once that algebra is granted. The word "rotor conjugation" for gates must also be distinguished from the Lorentz rotor of the material sector: both are conjugations, but the condition on the acting element differs.

## Five-Sentence Summary

1. A gate is a $*$-unitary element acting by conjugation, and gates form $\mathrm{U}(2)$ with the centre invisible, leaving $SO(3)$ on the Bloch ball.
2. The standard gates appear as unit quaternions: Pauli as involutions, Hadamard as the diagonal involution, phase and $T$ as rotations, with $T$ of order eight as a gate.
3. Controlled gates are single $*$-unitary elements built from complementary idempotents, giving CNOT, CZ and SWAP with their circuit identities.
4. A circuit of gates is one gate of Kraus rank one, while any channel of higher rank is a sum of conjugations.
5. The same idempotents give a reversible gate when used coherently and an irreversible channel when used incoherently.

## One-Sentence Version

Gates are $*$-unitary biquaternions acting by conjugation, circuits are their products, and the reversible/irreversible split is exactly Kraus rank one versus a sum of conjugations.

## What This Simplification Omits

- The Bell-state circuit worked in full; the comparison with the chiral-algebra Hadamard; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the gate group, its factorisation and the phase kernel; the four-row gate table with the product laws; the multi-qubit arena, controlled construction and CNOT/CZ/SWAP with identities; the closure and dephasing statements with its Bloch matrix; all five disclaimers plus the rotor warning.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** The direction is the article's own: it is named above, supplied by nothing in the algebra, and this section reads that same direction and introduces no second axis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
