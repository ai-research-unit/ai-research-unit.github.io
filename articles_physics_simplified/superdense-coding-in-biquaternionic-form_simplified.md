# __Superdense Coding in Biquaternionic Form (simplified)__

----> <a href="../articles_physics/superdense-coding-in-biquaternionic-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** One qubit sent from Alice to Bob carries two classical bits if the two share a Bell idempotent beforehand — the encoding is conjugation of Alice's factor by the four coset representatives $e_t,\vec e_x,\vec e_y,\vec e_z$ of $Q_8/\{\pm e_t\}$, which is the regular action of the Klein four-group on the Bell basis, and the four resulting codewords are mutually orthogonal so Bob's joint stabilizer measurement identifies them with certainty.

**Symbols:** $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$ the two-qubit algebra; $\tilde\Pi_{\mathrm{id},\epsilon}$ the Bell idempotents with sign pattern $\epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)$, $\epsilon_j=\pm1$, $\epsilon_1\epsilon_2\epsilon_3=+1$; $S_1=-\vec e_x\otimes\vec e_x$ and $S_3=-\vec e_z\otimes\vec e_z$ the commuting stabilizers; $\tilde Ϛ_\Psi$ a state; $2\mathrm{Sc}(\cdot)$ the trace in the matrix model; $\mathrm{Tr}_{A,B}$ the partial traces; $p_\epsilon$ an outcome probability; $S$ the von Neumann entropy; $\xi$ the Holevo quantity; $C_E$ the entanglement-assisted capacity.

## The Load-Bearing Ideas

### 1. The resource is a Bell idempotent

The four $\tilde\Pi_{\mathrm{id},\epsilon}=\frac14(e_t\otimes e_t+\epsilon_1\vec e_x\otimes\vec e_x+\epsilon_2\vec e_y\otimes\vec e_y+\epsilon_3\vec e_z\otimes\vec e_z)$ satisfy $\tilde\Pi_{\mathrm{id},\epsilon}\tilde\Pi_{\mathrm{id},\epsilon_{\mathrm{alt}}}=\delta_{\epsilon,\epsilon_{\mathrm{alt}}}\tilde\Pi_{\mathrm{id},\epsilon}$ and $\sum_\epsilon\tilde\Pi_{\mathrm{id},\epsilon}=e_t\otimes e_t$, and are the joint spectral idempotents of $S_1$ and $S_3$ with $S_1\tilde\Pi_{\mathrm{id},\epsilon}=-\epsilon_1\tilde\Pi_{\mathrm{id},\epsilon}$ and $S_3\tilde\Pi_{\mathrm{id},\epsilon}=-\epsilon_3\tilde\Pi_{\mathrm{id},\epsilon}$. The shared resource, conventionally $\tilde\Pi_{\mathrm{id},Ξ_{+}}$, is pure and positive with trace one, maximally entangled since both partial traces are maximally mixed, $\mathrm{Tr}_B\tilde\Pi_{\mathrm{id},Ξ_{+}}=\mathrm{Tr}_A\tilde\Pi_{\mathrm{id},Ξ_{+}}=\frac12e_t$, and maximal-uncertainty with respect to every local basis, $2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\vec u)\mathrm{Tr}_B\tilde\Pi_{\mathrm{id},Ξ_{+}})=\frac12$. Alice's half on its own therefore contains no information about anything: all the transmitted information must be created by her local operation and revealed only by Bob's joint measurement.

### 2. Encoding is local conjugation by the four unit quaternions

Since a central phase cancels in conjugation, the distinct operations are the four coset representatives $e_t,\vec e_x,\vec e_y,\vec e_z\in Q_8/\{\pm e_t\}\cong\mathbb{Z}_2\times\mathbb{Z}_2$, mapping to $I,-i\sigma_1,-i\sigma_2,-i\sigma_3$; each is $*$-unitary, $\vec e_{\imath}\vec e_{\imath}^{*}=\vec e_{\imath}(-\vec e_{\imath})=e_t$, and acts by the boxed $\tilde Ϛ_\Psi=\tilde\Pi_{\mathrm{id},Ξ_{+}}\mapsto(\vec e_{\imath}\otimes e_t)\tilde Ϛ_\Psi(\vec e_{\imath}\otimes e_t)^{*}$. This is an inner automorphism of the first factor tensored with the identity on the second — a local $*$-unitary preserving spectrum, trace and idempotency: $(U\tilde Q_{\mathrm{id}}U^{*})^{2}=U\tilde Q_{\mathrm{id}}U^{*}U\tilde Q_{\mathrm{id}}U^{*}=U\tilde Q_{\mathrm{id}}^{2}U^{*}$ and $4\mathrm{Sc}(U\tilde Q_{\mathrm{id}}U^{*})=4\mathrm{Sc}(\tilde Q_{\mathrm{id}})=1$, so the image is again a rank-one idempotent. Hence the permutation of the Bell basis:

| Operation | State received by Bob |
| --- | --- |
| $e_t$ $(I)$ | $\tilde\Pi_{\mathrm{id},Ξ_{+}}$ |
| $\vec e_x$ $(\sigma_1)$ | $\tilde\Pi_{\mathrm{id},\mathrm{sp}_{+}}$ |
| $\vec e_y$ $(\sigma_2)$ | $\tilde\Pi_{\mathrm{id},\mathrm{sp}_{-}}$ |
| $\vec e_z$ $(\sigma_3)$ | $\tilde\Pi_{\mathrm{id},Ξ_{-}}$ |

The four operations produce the four distinct Bell states, one each: the map from the encoding set to the Bell basis is a bijection, the encoding being the regular action of the Klein four-group on the idempotent basis.

### 3. The codewords are orthogonal, so decoding is a joint measurement

The crucial property is the boxed orthogonality $4\mathrm{Sc}(\tilde\Pi_{\mathrm{id},Ξ_{+}}\tilde\Pi_{\mathrm{id},\mathrm{sp}_{+}})=4\mathrm{Sc}(\tilde\Pi_{\mathrm{id},Ξ_{+}}\tilde\Pi_{\mathrm{id},\mathrm{sp}_{-}})=0$ and likewise for all pairs, with the diagonal equal to one; orthogonal states are perfectly distinguishable, so one measurement on Bob's two qubits identifies the codeword with certainty. Bob measures the commuting stabilizers $S_1$ and $S_3$, a complete set with the four Bell idempotents as joint eigenbasis, so there are four outcomes with $p_\epsilon=\langle\tilde Ϛ_\Psi,\tilde\Pi_{\mathrm{id},\epsilon}\rangle_{*}/\langle\tilde Ϛ_\Psi,e_t\rangle_{*}=\mathrm{Sc}(\tilde Ϛ_\Psi\tilde\Pi_{\mathrm{id},\epsilon}^{*})/\mathrm{Sc}(\tilde Ϛ_\Psi)$, and if Alice applied $\vec e_{\imath}$ then $\tilde Ϛ_\Psi=\tilde\Pi_{\mathrm{id},\epsilon(k)}$ and boxed $p_\epsilon=\delta_{\epsilon,\epsilon(k)}$. The measurement must be joint: it is not a pair of local measurements, and no local measurement on either qubit alone can distinguish Bell states, because the reduced states are all maximally mixed.

### 4. Why entanglement helps: the one-bit ceiling and the doubling

Without shared entanglement the classical information one qubit can carry is bounded by the Holevo quantity, at most $\log_2 2=1$ bit: for an ensemble $\{p_x,\tilde Ϛ_{\Psi,x}\}$ the accessible information is $\xi=S(\sum_xp_x\tilde Ϛ_{\Psi,x})-\sum_xp_xS(\tilde Ϛ_{\Psi,x})\le S(\sum_xp_x\tilde Ϛ_{\Psi,x})\le\log_2 2=1$ bit, since a qubit's entropy is at most one bit, and for pure ensembles the first inequality is an equality. The entanglement-assisted classical capacity of a noiseless qubit channel is $C_E=2\log_2 2=2$ bits per channel use, attained by this protocol, so the shared pair has doubled the capacity: $2$ bits $-$ $1$ bit $=\log_2 4-\log_2 2=1$ bit. Two features matter: the resource is the maximally entangled idempotent, a less entangled one gives less and a product state gives no advantage at all, and the resource is consumed — after one use Alice's qubit is transmitted and both halves are with Bob, so a fresh pair must be shared.

### 5. The protocol verified, and its duality

Verified by direct computation: the four conjugated states are the four Bell idempotents, their pairwise overlaps are $\delta_{\epsilon,\epsilon_{\mathrm{alt}}}$, each has the idempotent spectrum $(1,0,0,0)$ and partial trace $\frac12e_t$ on both factors, confirming that purity and maximal entanglement are preserved and that no local measurement can see the message. The capacity arithmetic is the algebraic statement that four codewords span a four-dimensional message space against the two-dimensional one-qubit module. Superdense coding and teleportation are exact duals, exchanging which resource is spent and which is sent.

## What the Article Does Not Claim

It does not derive the entanglement-assisted capacity formula: the values $1$ bit and $2$ bits are the standard Holevo and Bennett–Shor–Smolin–Thapliyal results, cited; the framework transcribes the protocol and does not change the numbers. It does not treat noisy channels, channel coding, or multiple uses: only the single-use noiseless protocol is developed. It does not construct the physical Bell measurement or an experimental realisation; the measurement is specified algebraically as the joint stabilizer measurement. And it predicts nothing beyond standard quantum information theory.

## Five-Sentence Summary

1. The resource is a Bell idempotent, maximally entangled because both partial traces are maximally mixed.
2. Encoding is conjugation of Alice's factor by one of four unit quaternions, the regular action of the Klein group on the Bell basis.
3. The four codewords are mutually orthogonal, so Bob's joint stabilizer measurement distinguishes them with probability one.
4. Without entanglement a qubit carries at most $1$ bit, while the protocol carries $2$, the capacity $C_E=2\log_2 2$.
5. The protocol is verified explicitly in the tensor-product algebra and is the exact dual of teleportation.

## One-Sentence Version

One qubit plus a shared Bell idempotent carries two bits, because four local conjugations generate four orthogonal codewords that a single joint measurement separates.

## What This Simplification Omits

- The open questions on higher-dimensional encoding groups and on the biquaternion norm of the resource; the detailed teleportation duality; the notation table and further reading.

Kept: the claim; the symbol list; the resource and its four properties; the encoding, the local-unitary proof and the permutation table; the orthogonality, the outcome probabilities and the jointness; the Holevo ceiling, the capacity and the resource accounting; the verification; all four disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit. Here the declared axis is the axis of the encoding's unitary, and the projection read is the two-bit value.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
