# __Quantum Teleportation in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/quantum-teleportation-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Teleportation written in the biquaternion algebra is a single identity per Bell outcome — $(\tilde\Pi_{\mathrm{id},\epsilon}^{(12)}\otimes e_t)\tilde\varpi_\Psi^{(0)}(\tilde\Pi_{\mathrm{id},\epsilon}^{(12)}\otimes e_t)=\frac14\tilde\Pi_{\mathrm{id},\epsilon}^{(12)}\otimes(\tilde Q_\epsilon\tilde\varpi_{\Psi,\mathrm{sp}}\tilde Q_\epsilon^{*})^{(3)}$ — from which the uniform probability $\frac14$, Bob's conditional state, no-signaling and the absence of a copy all follow as contractions and reductions, with the two classical bits remaining the one object the algebra does not represent.

**Symbols:** $\mathbb B$ the biquaternion algebra with units $e_t=1,\vec e_x,\vec e_y,\vec e_z$; $\mathbb B_\Psi$ its Hermitian (informational) subspace; $\tilde\varpi_{\Psi,\mathrm{sp}}=\frac12(e_t+i\vec s_\Psi)$ Alice's unknown state with Bloch vector $\vec s_\Psi=\sum_\imath r_\imath\vec e_\imath$, $\lvert\vec s_\Psi\rvert\le1$; $\tilde\Pi_{\mathrm{id},\epsilon}$ the Bell idempotents of $\mathbb B\otimes\mathbb B$ with $\epsilon_1\epsilon_2\epsilon_3=+1$; $S_1,S_3$ the stabiliser involutions; $\operatorname{Sc}$ the scalar part, $\operatorname{Sc}_{12},\operatorname{Sc}_{23}$ partial scalar parts; $\tilde Q_\epsilon\in\{e_t,i\vec e_x,i\vec e_y,i\vec e_z\}$ the Hermitian Pauli representatives; $p_\epsilon$ the outcome probability; $\Omega_{\epsilon\epsilon_2}$ a Peirce matrix unit.

## The Load-Bearing Ideas

### 1. Three qubits, and which algebra each object lives in

Qubit 1 is Alice's unknown state $\tilde\varpi_{\Psi,\mathrm{sp}}=\frac12(e_t+i\vec s_\Psi)$ with $\lvert\vec s_\Psi\rvert=1$ exactly when pure and $\vec s_\Psi=0$ when maximally mixed; qubits 2 and 3 carry the shared Bell idempotent $\tilde\Pi_{\mathrm{id},\Xi^{+}}$, qubit 2 with Alice and qubit 3 with Bob; the measurement acts on 1 and 2, the correction on 3 alone. The arena is $\mathbb B^{\otimes3}\cong M_8(\mathbb C)$ with $\operatorname{Sc}(x\otimes y\otimes z)=\operatorname{Sc}(x)\operatorname{Sc}(y)\operatorname{Sc}(z)$, so a full contraction carries $2^{3}=8$ and a contraction of two factors carries $4$; the initial state is $\tilde\varpi_\Psi^{(0)}=\tilde\varpi_{\Psi,\mathrm{sp}}^{(1)}\otimes\tilde\Pi_{\mathrm{id},\Xi^{+}}^{(23)}$ with $8\operatorname{Sc}(\tilde\varpi_\Psi^{(0)})=1$. The objects are of two algebraic types that must not be confused: the resource and the measurement projectors are idempotent and not $*$-unitary, while the corrections are $*$-unitary and not idempotent — the protocol is a controlled collision between the two classes the framework elsewhere keeps apart. The classical record is two bits and is not an element of the algebra: the algebra represents the outcome label and the conditional correction, not their transmission.

### 2. The Bell decomposition of the resource

For any single-qubit vector $\lvert\tilde\Xi\rangle_1$ and the shared pair $\lvert\Xi^{+}\rangle_{23}$, $\lvert\tilde\Xi\rangle_1\lvert\Xi^{+}\rangle_{23}=\frac12[\lvert\Xi^{+}\rangle_{12}\lvert\tilde\Xi\rangle_3+\lvert\Xi^{-}\rangle_{12}Z\lvert\tilde\Xi\rangle_3+\lvert\tilde\Xi\rangle_{12}X\lvert\tilde\Xi\rangle_3+\lvert\tilde\Xi\rangle_{12}(XZ)\lvert\tilde\Xi\rangle_3]$, obtained by expanding $\frac{1}{\sqrt2}(\alpha\lvert000\rangle+\alpha\lvert011\rangle+\beta\lvert100\rangle+\beta\lvert111\rangle)$ and grouping the first two slots. The four operators are the Pauli gates with biquaternion representatives $I\leftrightarrow e_t$, $X\leftrightarrow i\vec e_x$, $Z\leftrightarrow i\vec e_z$, $XZ\leftrightarrow\vec e_y\sim i\vec e_y$; the last equivalence is a statement about gates, not elements, since $\vec e_y$ and $i\vec e_y$ differ by a central phase that cancels in every conjugation.

### 3. The teleportation identity and the uniform probabilities

Taking the outer product and projecting onto the outcome $\epsilon_0$ collapses the double sum because $\tilde\Pi_{\mathrm{id},\epsilon_0}\Omega_{\epsilon\epsilon_2}\tilde\Pi_{\mathrm{id},\epsilon_0}=\delta_{\epsilon_0\epsilon}\delta_{\epsilon_0\epsilon_2}\tilde\Pi_{\mathrm{id},\epsilon_0}$, giving the boxed identity for every outcome $\epsilon$. Contracting both sides gives $p_\epsilon=8\operatorname{Sc}[(\tilde\Pi_{\mathrm{id},\epsilon}^{(12)}\otimes e_t)\tilde\varpi_\Psi^{(0)}]=\frac14$ for each of the four outcomes — uniform and independent of $\tilde\varpi_{\Psi,\mathrm{sp}}$, so the record alone carries no information about the state. Reducing over qubits 1 and 2, since $4\operatorname{Sc}_{12}$ sends $\tilde\Pi_{\mathrm{id},\epsilon}\otimes X$ to $4\operatorname{Sc}(\tilde\Pi_{\mathrm{id},\epsilon})X=X$, leaves Bob's qubit in $\tilde Q_\epsilon\tilde\varpi_{\Psi,\mathrm{sp}}\tilde Q_\epsilon^{*}$, a $*$-unitary image of the unknown state, with the unnormalized branch of contraction $\frac14$ — the probability of that outcome. The identity was recomputed directly in $\mathbb B^{\otimes3}$ on two pure and one mixed input state, not merely on the $\Xi^{+}$ outcome that organises the labelling.

### 4. The corrections

Bob applies the inverse gate $\tilde\varpi_\Psi\mapsto\tilde Q_\epsilon^{*}\tilde\varpi_\Psi\tilde Q_\epsilon$; since each $\tilde Q_\epsilon$ is a Hermitian involution, $\tilde Q_\epsilon^{*}(\tilde Q_\epsilon\tilde\varpi_{\Psi,\mathrm{sp}}\tilde Q_\epsilon^{*})\tilde Q_\epsilon=\tilde\varpi_{\Psi,\mathrm{sp}}$, so the correction is the same Pauli element that appears in his uncorrected state:

| Bell outcome | $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)$ | stabiliser record $(s_1,s_3)$ | Bob's uncorrected state | correction $\tilde Q_\epsilon$ |
| --- | --- | --- | --- | --- |
| $\tilde\Pi_{\mathrm{id},\Xi^{+}}$ | $(-1,+1,-1)$ | $(+1,+1)$ | $\tilde\varpi_{\Psi,\mathrm{sp}}$ | $e_t$ |
| $\tilde\Pi_{\mathrm{id},\Xi^{-}}$ | $(+1,-1,-1)$ | $(-1,+1)$ | $i\vec e_z\tilde\varpi_{\Psi,\mathrm{sp}}i\vec e_z$ | $i\vec e_z$ |
| $\tilde\Pi_{\mathrm{id},\mathrm{sp}^{+}}$ | $(-1,-1,+1)$ | $(+1,-1)$ | $i\vec e_x\tilde\varpi_{\Psi,\mathrm{sp}}i\vec e_x$ | $i\vec e_x$ |
| $\tilde\Pi_{\mathrm{id},\mathrm{sp}^{-}}$ | $(+1,+1,+1)$ | $(-1,-1)$ | $i\vec e_y\tilde\varpi_{\Psi,\mathrm{sp}}i\vec e_y$ | $i\vec e_y$ |

In stabiliser terms the correction is $\tilde U_{(s_1,s_3)}=(i\vec e_z)^{(1-s_1)/2}(i\vec e_x)^{(1-s_3)/2}$ up to the central phase, the four corrections being the Pauli gates modulo phase and hence in the Clifford group. The fourth row is where the naive correspondence slips: the standard decomposition gives $XZ=-i\sigma_y$, which is not $\tilde Q_y=i\vec e_y$ but differs by $-i$; as a gate the two agree.

### 5. No-signaling, no copy, and the three channel readings

Summing the four branches weighted by their probabilities gives $\frac14\sum_\epsilon\tilde Q_\epsilon\tilde\varpi_{\Psi,\mathrm{sp}}\tilde Q_\epsilon^{*}=\frac12e_t$: on the Bloch vector the four rotations by $\pi$ about the three axes send $(r_1,r_2,r_3)+(r_1,-r_2,-r_3)+(-r_1,r_2,-r_3)+(-r_1,-r_2,r_3)=(0,0,0)$, so the unconditional state is maximally mixed and Alice's measurement has not changed Bob's marginal statistics. The same computation shows no cloning: Alice's own qubit is left in $4\operatorname{Sc}_{23}[\text{post}_\epsilon]=2\operatorname{Sc}_2(\tilde\Pi_{\mathrm{id},\epsilon})2\operatorname{Sc}(\tilde Q_\epsilon\tilde\varpi_{\Psi,\mathrm{sp}}\tilde Q_\epsilon^{*})=\frac12e_t$, maximally mixed for every outcome, so the state is destroyed locally and the single surviving copy is reconstructed at Bob's qubit. Read as a channel, the protocol has three readings: without the record, the replacement channel to $\frac12e_t$, with Kraus operators $\tilde M_{\mathrm{kraus},\epsilon}=\frac12\tilde Q_\epsilon$ of rank four; with the record, a selective rank-one reversible gate $\tilde\varpi_\Psi\mapsto\tilde Q_\epsilon\tilde\varpi_\Psi\tilde Q_\epsilon^{*}$ on each branch; with record and correction, the identity channel, whose Kraus operators satisfy $\sum_\epsilon\tilde M_{\mathrm{kraus},\epsilon}^{*}\tilde M_{\mathrm{kraus},\epsilon}=4\cdot\frac14e_t=e_t$. Not claimed: no new theory of teleportation — this is Bennett et al.'s protocol in biquaternion notation and the reformulation is empirically empty by itself; no algebraic representation of the classical channel; no resolution of the measurement problem, since the framework does not supply which branch occurred; no justification of the tensor-product arena, which is granted rather than derived; and no derivation of dense coding or entanglement swapping.

## Five-Sentence Summary

1. The protocol puts an unknown state, a Bell idempotent, a Bell measurement and Pauli corrections side by side in $\mathbb B^{\otimes3}\cong M_8(\mathbb C)$, the first three idempotent and the last $*$-unitary.
2. The Bell decomposition splits the shared resource into four branches carrying the Pauli images of the unknown state.
3. The teleportation identity holds per outcome, giving uniform probabilities $\frac14$ and the conditional state $\tilde Q_\epsilon\tilde\varpi_{\Psi,\mathrm{sp}}\tilde Q_\epsilon^{*}$.
4. No-signaling is the Pauli twirl to $\frac12e_t$, and no cloning is the same reduction leaving Alice's qubit maximally mixed.
5. The protocol reads as a rank-four instrument, its rank-one branches, and its rank-one completion, with the two classical bits outside the algebra.

## One-Sentence Version

Teleportation is the biquaternion identity that a Bell projection on two factors factors into a Bell idempotent times a Pauli-conjugated copy of the unknown state on the third, whose contractions give uniform $\frac14$ probabilities, no-signaling and no cloning, while the two classical bits remain outside the algebra.

## What This Simplification Omits

- The introduction's framing; the proof of the Bell decomposition in full computational-basis detail; the derivation of the projected identity from the Peirce components; the discussion of general Bell resources; the open-questions list; the notation table and further reading.

Kept: the claim; the symbol list; the arena and object table's distinctions; the Bell decomposition; the teleportation identity with probabilities and conditional state; the correction table; no-signaling, no copy and the three channel readings; and the not-claimed list.
