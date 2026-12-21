# __Mutually Unbiased Bases and the Biquaternion Algebra (simplified)__

----> <a href="../articles_physics/mutually-unbiased-bases-and-the-biquaternion-algebra.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A basis of the defining module is an idempotent basis, and the overlap between two of them is the algebraic pairing $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},i}^{(b)}\tilde\Pi_{\mathrm{id},j}^{(b_2)})$, so mutual unbiasedness reads $2\mathrm{Sc}(\cdots)=1/d$ — and for the qubit the three coordinate bases are pairwise mutually unbiased, maximally so, with the unbiasedness following from the orthogonality of the three imaginary units.

**Symbols:** $\tilde Q_{\mathrm{id}}=\frac12(e_t+i\vec u)$ a rank-one idempotent with $\vec u$ a unit real vector; $\tilde\Pi_{\mathrm{id},--}(\vec u)=\frac12(e_t-i\vec u)$ its complement; $\mathcal{B}_{\imath}$ the coordinate basis along $\vec u_{\imath}$; $\tilde Q_x=i\vec e_x,\tilde Q_y=i\vec e_y,\tilde Q_z=i\vec e_z$ the involutions; $d$ the module dimension; $\tilde Ϛ_\Psi=\frac12(e_t+i\vec s_\Psi)$ a state with Bloch vector $\vec s_\Psi$ and $r_{\imath}=\vec s_\Psi\cdot\vec u_{\imath}$; $p_\pm^{(k)}$ outcome probabilities; $J_2$ the all-ones $2\times2$ matrix; $c$ the maximum overlap; $H(A)$, $H(B)$ Shannon entropies.

## The Load-Bearing Ideas

### 1. Bases are complete families of rank-one idempotents

A rank-one idempotent is $\tilde Q_{\mathrm{id}}\in\mathbb{B}_\Psi$ with $\tilde Q_{\mathrm{id}}^{2}=\tilde Q_{\mathrm{id}}$, $2\mathrm{Sc}(\tilde Q_{\mathrm{id}})=1$, $\tilde Q_{\mathrm{id}}\ge0$; it is $\frac12(e_t+i\vec u)$ and its complement $\frac12(e_t-i\vec u)$ satisfies $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=0$ and $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$, so the pair is an idempotent basis; every basis of the module arises this way, one per direction on the Bloch sphere. The overlap of two pure states is $|\langle\tilde\Xi|\xi_{\mathrm{alt}}\rangle|^{2}=2\mathrm{Sc}(\tilde Q_{\mathrm{id}}(\tilde\Xi)\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}}))$, so the unbiasedness condition is boxed: $2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},i}^{(b)}\tilde\Pi_{\mathrm{id},j}^{(b_2)})=1/d$ for all $i,j$ whenever $b\ne b_2$.

### 2. The three coordinate bases, and why they are unbiased

The algebra singles out three directions, giving $\mathcal{B}_1=\{\frac12(e_t+i\vec e_x),\frac12(e_t-i\vec e_x)\}$, $\mathcal{B}_2=\{\frac12(e_t+i\vec e_y),\frac12(e_t-i\vec e_y)\}$, $\mathcal{B}_3=\{\frac12(e_t+i\vec e_z),\frac12(e_t-i\vec e_z)\}$, each the eigenbasis of the corresponding involution. For $j\ne k$ and any signs, $\tilde\Pi_{\mathrm{id},s}(\vec u_j)\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})=\frac14(e_t+s_2i\vec e_{\jmath}+si\vec e_{\imath}-ss_2\vec e_{\imath}\vec e_{\jmath})$, and the crossed terms vanish under the scalar part while the last contributes $-2\mathrm{Sc}(\vec e_{\imath}\vec e_{\jmath})=0$ because distinct units are orthogonal — so $2\mathrm{Sc}(\cdots)=\frac14\cdot2=\frac12=1/d$ with $d=2$, independently of the signs. Within a basis the same computation gives $\frac14(2-2ss_2)$, which is $1$ for $s=s_2$ and $0$ otherwise: normalization and orthogonality. So one formula produces orthogonality within a basis and unbiasedness across bases, the sign of the unit's square making the difference — unbiasedness is a property of the three imaginary units and their orthogonality, not an added assumption.

### 3. Maximality, and the overlap matrix

For the qubit the maximum is $d+1=3$, attained by the coordinate bases; no fourth basis can be unbiased with all three, since a fourth direction would need $\vec u\cdot\vec u_{\imath}=0$ for all three axes. Arranged in the order $\tilde\Pi_{\mathrm{id},++}(\vec u_x),\tilde\Pi_{\mathrm{id},--}(\vec u_x),\tilde\Pi_{\mathrm{id},++}(\vec u_y),\tilde\Pi_{\mathrm{id},--}(\vec u_y),\tilde\Pi_{\mathrm{id},++}(\vec u_z),\tilde\Pi_{\mathrm{id},--}(\vec u_z)$, the overlap matrix $M_{ab}=2\mathrm{Sc}(\tilde\Pi_{\mathrm{id},a}\tilde\Pi_{\mathrm{id},b})$ has identity blocks on the diagonal and constant blocks $\frac12J_2$ off it. Verified by explicit computation of all thirty-six entries, the off-diagonal constant is exactly $\frac12$.

### 4. The state is reconstructed linearly from the three bases

With outcome probabilities $p_i^{(b)}$ the reconstruction is $\tilde Ϛ_\Psi=\sum_{b=1}^{d+1}\sum_{i=1}^{d}p_i^{(b)}\tilde\Pi_{\mathrm{id},i}^{(b)}-e_t$, so the $d(d+1)$ probabilities determine the state linearly. For the qubit, $p_\pm^{(k)}=\frac12(1\pm r_{\imath})$ and $p_+^{(k)}\tilde\Pi_{\mathrm{id},++}(\vec u_{\imath})+p_-^{(k)}\tilde\Pi_{\mathrm{id},--}(\vec u_{\imath})=\frac12(e_t+ir_{\imath}\vec u_{\imath})$; summing over the three bases gives $\frac32e_t+\frac12i\vec s_\Psi=e_t+\tilde Ϛ_\Psi$, which rearranges to the formula — verified numerically on a generic state with all three Bloch components non-zero, returning the input to machine precision. The frame identity underlies it: $\sum_{\imath}\sum_{s=\pm}\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath})=3e_t$, and in general a complete set of $d+1$ mutually unbiased bases sums to $(d+1)e_t$ with uniform weight $1/(d+1)$.

### 5. Complementarity and entropic uncertainty

The three bases are maximally complementary: certainty in one is total ignorance in the others, since a state that is an idempotent of $\mathcal{B}_{\imath}$ gives uniform outcomes in the other two. Quantitatively, with maximum overlap $c=\frac12$ the Maassen–Uffink inequality bounds the sum of the two outcome entropies by $H(A)+H(B)\ge\log_2\frac1c=\log_22=1$ bit, attained at the eigenstates of one of the bases, where the first measurement is certain, $H(A)=0$, and the second is uniform.

### 6. Two qubits: the tensor product does not preserve maximality

For two qubits $d=4$ and the maximum is $d+1=5$, which exists because four is a prime power (cited, not derived). Naive tensor products give only three bases, $\mathcal{B}_1\otimes\mathcal{B}_1$, $\mathcal{B}_2\otimes\mathcal{B}_2$, $\mathcal{B}_3\otimes\mathcal{B}_3$, which are mutually unbiased since overlaps multiply, $\frac12\cdot\frac12=\frac14=1/d$; but three is not five. And the Bell basis is not unbiased with respect to the product basis: the overlap is $\frac12$, not $\frac14$, since $|\langle\Xi_{+}|\tilde\Xi\rangle\otimes|\tilde\Xi\rangle|^{2}=\frac12$ for any product state, so the two cannot belong to one complete set.

## What the Article Does Not Claim

It does not compute the full set of five two-qubit MUBs: the existence of $d+1$ MUBs in prime-power dimensions is standard and cited. It does not address the open problem of the maximum number of MUBs in dimensions that are not prime powers. It does not extend the derivation to arbitrary dimensions: the algebraic derivation is special to the qubit, where the three bases come from the three imaginary units. And it makes no new predictions; the MUB structure is the standard one transcribed in the algebra's elements.

## Five-Sentence Summary

1. Bases of the module are complete families of rank-one idempotents, and overlaps are the algebraic pairing.
2. The three coordinate bases are pairwise mutually unbiased, with overlap $\frac12$, by orthogonality of the imaginary units.
3. Three is maximal for the qubit, and the overlap matrix has identity diagonal blocks and constant $\frac12$ off-diagonal blocks.
4. The state is reconstructed linearly from the three bases' probabilities, verified to machine precision.
5. For two qubits the tensor product gives three of five bases, and the Bell basis is not unbiased with the product basis.

## One-Sentence Version

In the biquaternion algebra the qubit's three coordinate bases are mutually unbiased because the imaginary units are orthogonal, they are maximal, and they reconstruct the state linearly — while tensor products do not preserve maximality.

## What This Simplification Omits

- The explicit eigenbasis statements for each involution; the two-qubit section's framing remarks; the open questions; the notation table and further reading.

Kept: the claim; the symbol list; idempotent bases and the overlap formula; the derivation of unbiasedness and of in-basis orthogonality; maximality and the block overlap matrix with its thirty-six-entry check; the reconstruction formula with its numerical verification and the frame identity; complementarity and the one-bit bound; the two-qubit maximality and Bell-basis statements; all four disclaimers.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. It is one axis $\vec u_{\mathrm r}$ with one ordered completion, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ give the operator array in which the statements are read; the mass is the off-diagonal entry coupling the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ are a basis: squares zero, mixed products the two projectors, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=e_t$ their sum. They give the ideals, the $2+2$, the spinor plane and the creation/annihilation pair. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the basis of the two projectors and the two nilpotents, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction_simplified.html); this section is its instance in the present article and cites it rather than re-deriving it.
