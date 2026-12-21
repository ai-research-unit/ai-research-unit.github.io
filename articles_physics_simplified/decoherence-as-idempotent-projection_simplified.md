# __Decoherence as Idempotent Projection (simplified)__

----> <a href="../articles_physics/decoherence-as-idempotent-projection.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Decoherence destroys the idempotency of a state and is itself an idempotent projection only in the fully decohered limit: at every intermediate strength the dephasing channel is a contractive, information-losing channel, not a projection.

**Symbols:** $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi\in\mathbb{R}^{3}$ and $\lvert\vec s_\Psi\rvert\le1$; $\tilde\Pi_{\mathrm{id},++}(\vec u)=\frac12(e_t+i\vec u)$ and $\tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t-i\vec u)$ the complementary idempotents along a unit vector $\vec u$; $p\in[0,1]$ the dephasing strength; $\Xi_{\mathrm{deph},p}$ the dephasing channel; $\tilde M_{\mathrm{kraus},0,1,2}$ its Kraus operators; $\Gamma$ the decay rate; $r'_t$ the time parameter; $s_\parallel=\vec u\cdot\vec s_{\Psi,0}$ and $\vec s_\perp$ the axial and transverse parts; $\eta_\pm$ the eigenvalues; $A$ the pointer subalgebra; $\alpha=i\vec u$.

## The Load-Bearing Ideas

### 1. Purity is idempotency; mixedness is one scalar

A state is pure exactly when it is an idempotent, $\tilde Ϛ_\Psi^{2}=\tilde Ϛ_\Psi\Leftrightarrow\lvert\vec s_\Psi\rvert=1$; a direct expansion gives $\tilde Ϛ_\Psi^{2}=\frac14((1+\lvert\vec s_\Psi\rvert^{2})e_t+2i\vec s_\Psi)$, hence the central identity $\tilde Ϛ_\Psi^{2}-\tilde Ϛ_\Psi=\frac14(\lvert\vec s_\Psi\rvert^{2}-1)e_t$ — the deviation from idempotency is a pure scalar, vanishing exactly on the Bloch sphere, so all mixedness is carried by one real number, $\mathrm{Sc}(\tilde Ϛ_\Psi^{2}-\tilde Ϛ_\Psi)\le0$, and the purity is $2\mathrm{Sc}(\tilde Ϛ_\Psi^{2})=\frac12(1+\lvert\vec s_\Psi\rvert^{2})$. The biquaternion norm is $\langle\tilde Ϛ_\Psi\rangle_{\natural}=\frac14(1-\lvert\vec s_\Psi\rvert^{2})e_t$.

### 2. The dephasing channel and what it does to the Bloch vector

$\Xi_{\mathrm{deph},p}(\tilde Ϛ_\Psi)=(1-p)\tilde Ϛ_\Psi+p(\tilde\Pi_{\mathrm{id},++}\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},--})$, completely positive and trace preserving with Kraus operators $\tilde M_{\mathrm{kraus},0}=\sqrt{1-p}\,e_t$, $\tilde M_{\mathrm{kraus},1}=\sqrt{p}\,\tilde\Pi_{\mathrm{id},++}(\vec u)$, $\tilde M_{\mathrm{kraus},2}=\sqrt{p}\,\tilde\Pi_{\mathrm{id},--}(\vec u)$, whose normalisation gives $(1-p)e_t+p(\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--})=e_t$. On the Bloch vector it is boxed: $\vec s_\Psi\mapsto\vec s_{\Psi,2}=(1-p)\vec s_\Psi+p(\vec u\cdot\vec s_\Psi)\vec u$ — the component along $\vec u$ untouched, the transverse component multiplied by $1-p$; the diagonal entries in the pointer basis (the populations) survive and the off-diagonal ones shrink.

### 3. Composition: only $p=0$ and $p=1$ are idempotent

Composing two channels along the same axis gives $\Xi_{\mathrm{deph},p}\circ\Xi_{\mathrm{deph},q}=\Xi_{\mathrm{deph},p+q-pq}$, since $1-(p+q-pq)=(1-p)(1-q)$; for equal strengths $\Xi_{\mathrm{deph},p}\circ\Xi_{\mathrm{deph},p}=\Xi_{\mathrm{deph},2p-p^{2}}$, so $\Xi_{\mathrm{deph},p}$ is idempotent if and only if $2p-p^{2}=p$, i.e. $p\in\{0,1\}$. Only the identity and full dephasing are idempotent; every intermediate strength is not — dephasing twice is dephasing harder. In continuous time, with $1-p(r'_t)=\exp(-\Gamma r'_t)$, the channels form a one-parameter semigroup, $\Xi_{\mathrm{deph},p(r'_{t,1})}\circ\Xi_{\mathrm{deph},p(r'_{t,2})}=\Xi_{\mathrm{deph},p(r'_{t,1}+r'_{t,2})}$, idempotent only at $r'_t=0$ and $r'_t=\infty$; physical decoherence sits in between.

### 4. The fully dephased limit, and the three senses of "projection"

At $p=1$ the channel is $\Xi_{\mathrm{deph},1}(\tilde Ϛ_\Psi)=\frac12(e_t+i(\vec u\cdot\vec s_\Psi)\vec u)$, whose image is the diameter of the Bloch ball along $\vec u$, i.e. the states with $\vec s_\Psi\parallel\vec u$; it is non-$*$-unitary, idempotent, and measure-and-forget, producing the classical mixture $p_+\tilde\Pi_{\mathrm{id},++}+p_-\tilde\Pi_{\mathrm{id},--}$ with $p_\pm=\frac12(1\pm\vec u\cdot\vec s_\Psi)\in[0,1]$ — a non-selective measurement recording the outcome without selecting it. The senses must be separated: the input state is a projection, and decoherence is exactly the process deforming it into a non-idempotent — the condition $\tilde Ϛ_\Psi^{2}=\tilde Ϛ_\Psi$ is $2\mathrm{Sc}(\tilde Ϛ_\Psi^{2})=1$, which decoherence makes strictly less than one; full dephasing is an idempotent channel, indeed the conditional expectation preserving the scalar part onto the pointer subalgebra $A=\{z_+\tilde\Pi_{\mathrm{id},++}+z_-\tilde\Pi_{\mathrm{id},--}\}\cong\mathbb{C}\oplus\mathbb{C}$, being idempotent, scalar-part preserving, unital, a module map over $A$, and self-adjoint for the Hermitian form; and partial dephasing is a contraction, not a projection, since its transverse eigenvalue is $1-p\ne0$, so it is mathematically invertible but its inverse is not completely positive and it is physically irreversible. Two caveats: full dephasing is a projection in the operator-algebraic sense but not a selection of an outcome; and idempotency alone does not single out dephasing, since the completely depolarizing map $\tilde Ϛ_\Psi\mapsto\frac12e_t$ is also idempotent, scalar-part preserving, and a conditional expectation onto the scalars.

### 5. The trajectory, and the singlet's partial immunity

For a pure input, $\vec s_\Psi(r'_t)=s_\parallel\vec u+\exp(-\Gamma r'_t)\vec s_\perp$: a straight line perpendicular to the pointer axis from the surface to the axial point, with $\lvert\vec s_\Psi(r'_t)\rvert^{2}=s_\parallel^{2}+\exp(-2\Gamma r'_t)s_\perp^{2}$ decreasing monotonically to $s_\parallel^{2}$. Hence purity falls from $1$ toward $\frac12(1+s_\parallel^{2})$, the deviation descends from $0$ to $\frac14(s_\parallel^{2}-1)\le0$, the spectrum $\eta_\pm=\frac12(1\pm\lvert\vec s_\Psi\rvert)$ widens from $(1,0)$, and the entropy increases strictly for any state with $s_\perp\ne0$; a generic pure state becomes mixed unless it was already in the pointer basis. Collective versus local noise: with the generator $\alpha\otimes e_t+e_t\otimes\alpha$ (the same pointer observable on both qubits), $(\alpha\otimes e_t+e_t\otimes\alpha)\lvert\tilde\Xi_-\rangle=0$, so the singlet is invariant under collective dephasing at every strength, lying in the fixed set; but the local generator $\alpha\otimes e_t$ gives $(\alpha\otimes e_t)\lvert\tilde\Xi_-\rangle=\lvert\tilde\Xi_-\rangle$ up to the sign carried by $\alpha$, and at full strength the local channel replaces the singlet by the separable mixture $\frac12\lvert01\rangle\langle01\rvert+\frac12\lvert10\rangle\langle10\rvert$ of vanishing concurrence. So a maximally entangled state can be immune to collective noise but no maximally entangled state is immune to local dephasing.

### 6. The measurement problem as an element count

Two conditions on the post-measurement element — **diagonal in the pointer basis** and **correct weights** $p_\pm=\tfrac12(1\pm\vec u\cdot\vec s)$ — give a **unique** element, $\tilde\varrho_{\Psi,d}=\tfrac12(1+\vec u\cdot\vec s)\tilde\Pi_{\mathrm{id},++}+\tfrac12(1-\vec u\cdot\vec s)\tilde\Pi_{\mathrm{id},--}$. Geometrically the diagonal states are the **diameter** of the Bloch ball, the outcomes are its **endpoints**, and the weights put the element at $\tfrac12(1+\vec u\cdot\vec s)$ — **strictly inside whenever $0<|\vec u\cdot\vec s|<1$**. The conditions determine the segment, never an endpoint.

**The difference vanishes only for an eigenstate** ($|\vec u\cdot\vec s|=1$), where the mixture *is* an endpoint — which is every textbook collapse example. **Collapse looks harmless exactly where it is vacuous.**

The algebra holds the reversible map, the two conditional updates, and their average. It holds **no element and no operation carrying the index $\pm$**: the state gives the numbers, not *which*. So the reformulation relocates the problem rather than solving it — from "when does a superposition collapse" to "does any element carry the outcome index", answered no. **No prediction ever used the index**, so nothing predictive is lost; what remains is the honest residue that a negative statement is not an explanation of why one outcome occurs.

## What the Article Does Not Explain

It does not supply which pointer basis: the direction $\vec u$ is an input, because the system–environment interaction that selects it is outside the algebra. It gives no equation of motion for the rate $\Gamma$ or the parameter $p$; the environment of the Stinespring dilation is formal. It does not select an outcome: decoherence is non-selective and does not solve the measurement problem. It does not explain why irreversibility is physical rather than merely mathematical. It has no empirical content beyond standard open-systems theory transcribed, and it is single-qubit: many-qubit decoherence and the field-theoretic setting are not developed. The channel itself is taken from the companion article, not re-derived.

## Five-Sentence Summary

1. Purity is idempotency, and the deviation $\tilde Ϛ_\Psi^{2}-\tilde Ϛ_\Psi=\frac14(\lvert\vec s_\Psi\rvert^{2}-1)e_t$ is a single scalar measuring all mixedness.
2. Dephasing scales the transverse Bloch component by $1-p$ and leaves the axial one alone.
3. Composition gives $\Xi_p\circ\Xi_q=\Xi_{p+q-pq}$, so only $p=0$ and $p=1$ are idempotent.
4. Full dephasing is an idempotent conditional expectation onto the pointer algebra, while partial dephasing is a contraction with non-completely-positive inverse.
5. The singlet is immune to collective dephasing but not to local dephasing, which leaves a separable mixture.

## One-Sentence Version

Decoherence is an idempotent projection only at full strength — where it is a conditional expectation onto the pointer subalgebra — and at every intermediate strength it merely contracts the Bloch ball toward the pointer diameter.

## What This Simplification Omits

- The full operator-algebraic verification of the five conditional-expectation properties; the pointer-basis and einselection discussion; the reversible/irreversible Kraus-rank discussion; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; the idempotency identity and purity; the channel, its Kraus form and Bloch action; composition and the $p\in\{0,1\}$ verdict plus the continuous-time semigroup; the full-dephasing limit, the three senses with the two caveats; the trajectory with all numbers; the collective-versus-local singlet comparison; all disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra; the law above names none. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
