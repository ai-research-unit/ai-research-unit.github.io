# __Mutually Unbiased Bases and the Biquaternion Algebra__

----> <a href="../articles_physics_simplified/mutually-unbiased-bases-and-the-biquaternion-algebra_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

Two orthonormal bases of a $d$-dimensional complex vector space are **mutually unbiased** when every vector of one has the same squared overlap, $1/d$, with every vector of the other. In this case a measurement in one basis yields no information whatever about a measurement in the other: the outcome distributions are as far from correlated as the formalism permits. Mutually unbiased bases are the extreme case of incompatible measurements, they underpin quantum key distribution, and a complete set of them permits the reconstruction of a state from the outcome probabilities of $d+1$ measurements.

In the biquaternion framework the bases of the defining module are the idempotent bases of the Hermitian subspace. A basis of rays is a complete family of orthogonal rank-one idempotents, $\{\tilde\Pi_{\mathrm{id},i}\}$ with $\tilde\Pi_{\mathrm{id},i}\tilde\Pi_{\mathrm{id},j} = \delta_{ij}\tilde\Pi_{\mathrm{id},i}$ and $\sum_{\imath}\tilde\Pi_{\mathrm{id},i} = e_t$, and the Hilbert-space overlap between two rays is the normalised Hermitian form of their idempotents, read as the scalar pairing,

$$
\bigl|\tilde{Ξ}^{\dagger}\xi_{\mathrm{alt}}\bigr|^2 = 2\,\mathrm{Sc}\bigl(\tilde Q_{\mathrm{id}}(\tilde{Ξ})\tilde Q_{\mathrm{id}}(\xi_{\mathrm{alt}})\bigr).
$$

The mutual-unbiasedness condition therefore reads, in the algebra,

$$
\boxed{\;2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},i}^{(b)}\tilde\Pi_{\mathrm{id},j}^{(b_2)}\bigr) = \frac{1}{d}\;}
\qquad\text{for all } i,j \ \text{whenever } b\neq b_2 .
$$

For the native qubit $d=2$ the maximum number of mutually unbiased bases is $d+1=3$, and they have a clean algebraic origin: they are the eigenbases of the three imaginary units $i\vec e_x, i\vec e_y, i\vec e_z$. The three units are Hermitian involutions, pairwise anticommuting, and each defines an orthogonal pair of rank-one idempotents; the normalised Hermitian form between idempotents from different pairs, read as the scalar pairing, is exactly $\tfrac12$. The three bases are the three coordinate measurements, and their completeness is the tomographic statement that the outcome probabilities of three measurements determine the state.

This article develops the idempotent bases of the algebra, derives the unbiasedness of the three coordinate bases from the product rules of the units, gives the reconstruction formula that recovers the state from the three bases, and discusses the two-qubit case, where the maximum is five bases, where the tensor product of qubit bases supplies only three, and where the Bell basis — a natural idempotent basis of $\mathbb{B}\otimes\mathbb{B}$ — does not complete the three product bases: with respect to each of them, every Bell vector is orthogonal to half of the basis vectors. The framework supplies the qubit MUBs natively and exhibits the obstruction to obtaining a full set by naive tensor products.

## Idempotent Bases of the Algebra

### Rank-one idempotents

A **rank-one idempotent** is an element $\tilde Q_{\mathrm{id}}\in\mathbb{B}_{\Psi}$ with

$$
\tilde Q_{\mathrm{id}}^2 = \tilde Q_{\mathrm{id}}, \qquad 2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}) = 1, \qquad \tilde Q_{\mathrm{id}}\geq0 .
$$

It is $\tilde\Pi_{\mathrm{id},++}(\vec u) = \tfrac12(e_t + i\vec u)$ for a unit vector $\vec u\in\mathbb{R}^3$, and its orthogonal complement is $\tilde\Pi_{\mathrm{id},--}(\vec u) = \tfrac12(e_t-i\vec u)$. The pair satisfies

$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0, \qquad \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--} = e_t ,
$$

so $\{\tilde\Pi_{\mathrm{id},++}(\vec u),\tilde\Pi_{\mathrm{id},--}(\vec u)\}$ is a complete orthogonal family: an **idempotent basis** of the defining module. Every basis of the module arises this way, one basis for each direction $\vec u$ on the Bloch sphere; a basis is a pair of antipodal pure states.

### The normalised Hermitian form between idempotents

For two directions $\vec u,\vec v$ the normalised Hermitian form of the positive idempotents, read as the scalar pairing, is

$$
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},++}(\vec u)\tilde\Pi_{\mathrm{id},++}(\vec v)\bigr)
= \tfrac{1}{4}\cdot 2\,\mathrm{Sc}\bigl((e_t+i\vec u)(e_t+i\vec v)\bigr)
= \tfrac{1}{4}\bigl(2 - 2\,\vec u\cdot\vec v\bigr)
= \tfrac{1}{2}\bigl(1 - \vec u\cdot\vec v\bigr),
$$

using $2\,\mathrm{Sc}(e_t)=2$, $2\,\mathrm{Sc}(i\vec e_{\imath})=0$ and $2\,\mathrm{Sc}((i\vec e_{\imath})(i\vec e_{\jmath})) = 2\delta_{\imath\jmath}$. In Hilbert-space terms this is the squared overlap

$$
\bigl|\tilde{Ξ}(\vec u)^{\dagger}\tilde{Ξ}(\vec u_{\jmath})\bigr|^2 = \tfrac{1}{2}\bigl(1-\vec u\cdot\vec v\bigr),
$$

which vanishes for antipodal directions and equals one for coincident directions. The normalised Hermitian form, read through the scalar part, is thus a measure of the distinguishability of two rays, and it is the object that the mutual-unbiasedness condition constrains.

### The three coordinate bases

The algebra singles out three directions — the axes $\vec u_x,\vec u_y,\vec u_z$ of the imaginary units — and with them three idempotent bases:

$$
\mathcal{B}_{\imath} = \bigl\{\tilde\Pi_{\mathrm{id},++}(\vec u_{\imath}),\ \tilde\Pi_{\mathrm{id},--}(\vec u_{\imath})\bigr\}, \qquad k=1,2,3 .
$$

Explicitly, using $\tilde Q_x=i\vec e_x$, $\tilde Q_y=i\vec e_y$, $\tilde Q_z=i\vec e_z$,

$$
\mathcal{B}_1 = \Bigl\{\tfrac12(e_t+i \vec e_x),\ \tfrac12(e_t-i \vec e_x)\Bigr\}, \quad
\mathcal{B}_2 = \Bigl\{\tfrac12(e_t+i \vec e_y),\ \tfrac12(e_t-i \vec e_y)\Bigr\}, \quad
\mathcal{B}_3 = \Bigl\{\tfrac12(e_t+i \vec e_z),\ \tfrac12(e_t-i \vec e_z)\Bigr\} .
$$

Each basis is the eigenbasis of the corresponding involution: $\tilde Q_x$ takes the values $\pm1$ on $\mathcal{B}_1$, and similarly for $\tilde Q_y$ on $\mathcal{B}_2$ and $\tilde Q_z$ on $\mathcal{B}_3$. These are the three coordinate measurements of the qubit.

## Mutual Unbiasedness of the Coordinate Bases

### The overlap between different bases

Take two distinct coordinate bases, $j\neq k$. Then for any signs $s,s_2\in\{+1,-1\}$,

$$
\tilde\Pi_{\mathrm{id},s}(\vec u_j)\,\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})
= \tfrac{1}{4}\bigl(e_t + s_2 i\vec e_{\jmath} + s i\vec e_{\imath} + ss_2 (i\vec e_{\imath})(i\vec e_{\jmath})\bigr)
= \tfrac{1}{4}\bigl(e_t + s_2 i\vec e_{\jmath} + s i\vec e_{\imath} - ss_2 \vec e_{\imath} \vec e_{\jmath}\bigr),
$$

and taking the scalar part, the three crossed terms vanish and the last contributes $-2\,\mathrm{Sc}(\vec e_{\imath}\vec e_{\jmath}) = 0$ for ${\imath}\neq \jmath$ because distinct quaternion units are orthogonal under the scalar part. Hence

$$
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},s}(\vec u_j)\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})\bigr) = \tfrac{1}{4}\cdot 2 = \tfrac{1}{2}
\qquad (j\neq k),
$$

independently of the signs. In the Hilbert-space language,

$$
\bigl|\tilde{Ξ}_{s}(\vec u_j)^{\dagger}\tilde{Ξ}_{s_2}(\vec u_{\imath})\bigr|^2 = \tfrac{1}{2} = \frac{1}{d},
\qquad d=2 ,
$$

so **the three coordinate bases are pairwise mutually unbiased**. The derivation used only the algebra's product rules and the scalar part; unbiasedness is a property of the three imaginary units and their orthogonality, not an additional geometric input.

### Orthogonality within a basis

Within one basis, $j=k$, the same computation gives

$$
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath})\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})\bigr)
= \tfrac{1}{4}\cdot 2\,\mathrm{Sc}\bigl(e_t + (s+s_2)i\vec e_{\imath} + ss_2(i\vec e_{\imath})^2\bigr)
= \tfrac{1}{4}\bigl(2 - 2ss_2\bigr)
= \begin{cases}1 & s=s_2,\\ 0 & s=-s_2.\end{cases}
$$

The two cases are exactly the normalization and orthogonality of the basis. Thus the same formula produces orthogonality within a basis and unbiasedness across bases, the sign of the unit's square being responsible for the difference. This is the algebraic statement that the three bases are as correlated as possible internally and as uncorrelated as possible externally.

### Maximality

For the qubit the maximum number of mutually unbiased bases is $d+1 = 3$, and the three coordinate bases attain it. No fourth basis can be unbiased with all three: a fourth direction $\vec u$ would need $\vec u\cdot\vec u_{\imath} = 0$ for $k=1,2,3$, which is impossible for a unit vector in $\mathbb{R}^3$. The algebra thus supplies a **complete** set of mutually unbiased bases, and it does so through the three pairwise orthogonal directions singled out by the imaginary units. The completeness is not merely a counting statement; it is what makes the three coordinate measurements tomographically sufficient.

### The overlap matrix

Arrange the six pure states as columns in the order

$$
\bigl(\tilde\Pi_{\mathrm{id},++}(\vec u_x),\tilde\Pi_{\mathrm{id},--}(\vec u_x),\tilde\Pi_{\mathrm{id},++}(\vec u_y),\tilde\Pi_{\mathrm{id},--}(\vec u_y),\tilde\Pi_{\mathrm{id},++}(\vec u_z),\tilde\Pi_{\mathrm{id},--}(\vec u_z)\bigr).
$$

The matrix of overlaps read from the plain form $M_{ab} = 2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},a}\tilde\Pi_{\mathrm{id},b})$ has block structure in $2\times2$ blocks: the diagonal blocks are the identity (orthonormal within a basis), and the off-diagonal blocks are $\tfrac12 J$, where $J$ is the all-ones $2\times2$ matrix (unbiased across bases). Thus

$$
M = \begin{pmatrix} I_2 & \tfrac12 J_2 & \tfrac12 J_2\\[2pt] \tfrac12 J_2 & I_2 & \tfrac12 J_2\\[2pt] \tfrac12 J_2 & \tfrac12 J_2 & I_2 \end{pmatrix},
\qquad J_2 = \begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

The pattern — identity blocks on the diagonal, constant blocks off it — is the matrix form of mutual unbiasedness. It was verified by explicit computation of all thirty-six entries; the off-diagonal constant is exactly $\tfrac12$.

## Reconstruction from Mutually Unbiased Measurements

### The reconstruction formula

Let $\mathcal{B}_1,\dots,\mathcal{B}_{d+1}$ be a complete set of mutually unbiased bases of a state space of dimension $d$, with idempotents $\tilde\Pi_{\mathrm{id},i}^{(b)}$ and outcome probabilities $p_i^{(b)}=\langle\tilde{Ϛ}_{\Psi},\tilde\Pi_{\mathrm{id},i}^{(b)}\rangle_{*}/\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\mathrm{Sc}(\tilde{Ϛ}_{\Psi}{\tilde\Pi_{\mathrm{id},i}^{(b)}}^{*})/\mathrm{Sc}(\tilde{Ϛ}_{\Psi})$, whose reading at normalisation is $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}{\tilde\Pi_{\mathrm{id},i}^{(b)}}^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}{\tilde\Pi_{\mathrm{id},i}^{(b)}})$, the star being inert on $\mathbb{B}_{\Psi}$ and the unstarred value real and non-negative. Then

$$
\boxed{\;\tilde{Ϛ}_{\Psi} = \sum_{b=1}^{d+1}\sum_{\imath=1}^{d} p_i^{(b)}\,\tilde\Pi_{\mathrm{id},i}^{(b)} - e_t\;},
$$

for a state of unit trace (the matrix normalisation; for the qubit this is $\langle\tilde{Ϛ}_{\Psi},e_t\rangle_{*}=\tfrac12$), so the $d(d+1)$ probabilities determine the state linearly. For the qubit this is the statement that three measurements, each with two outcomes, fix the three Bloch components: the six probabilities determine $\tilde{Ϛ}_{\Psi}$, and the formula above reconstructs it.

### Verification for the qubit

Let $\tilde{Ϛ}_{\Psi} = \tfrac12(e_t+i\vec s_{\Psi})$ and let $r_{\imath} = \vec s_{\Psi}\cdot\vec u_{\imath}$. In basis $\mathcal{B}_{\imath}$ the two outcome probabilities are $p_\pm^{(k)} = \tfrac12(1\pm r_{\imath})$. The contribution of basis $k$ to the sum is

$$
p_+^{(k)}\tilde\Pi_{\mathrm{id},++}(\vec u_{\imath}) + p_-^{(k)}\tilde\Pi_{\mathrm{id},--}(\vec u_{\imath})
= \tfrac12\bigl(e_t + i r_{\imath}\vec u_{\imath}\bigr),
$$

as follows by expanding the two terms. Summing over the three bases gives

$$
\sum_{\imath\in\{x,y,z\}}\tfrac12\bigl(e_t + i r_{\imath}\vec u_{\imath}\bigr)
= \tfrac{3}{2}e_t + \tfrac12 i\vec s_{\Psi}
= e_t + \tfrac12\bigl(e_t + i\vec s_{\Psi}\bigr)
= e_t + \tilde{Ϛ}_{\Psi} ,
$$

which rearranges to the reconstruction formula. Every step was verified numerically on a generic state with all three Bloch components non-zero; the reconstruction returned the input state to machine precision. The identity is the tomographic statement anticipated in the article on the native qubit: the three coordinate measurements determine the state, and no fourth measurement is needed.

### Complementarity and information

The information content of the MUB structure is that the three bases are **maximally complementary**: certainty in one is total ignorance in the others. If the state is one of the two idempotents of $\mathcal{B}_{\imath}$, the outcome in that basis is certain, while in either other basis it is $\tfrac12$ for each outcome. The mutual information between the outcomes of measurements in two different bases is therefore zero for every state, which is the operational content of unbiasedness. The three bases are the measurements that reveal the three independent components of the state, and none of them reveals anything about the others' outcomes.

### Entropic uncertainty

Complementarity can be quantified. For two bases with maximum overlap $c = \max_{a,b}|v_a^{\dagger}v_b|^2 = 1/2$, the Maassen–Uffink inequality bounds the sum of the Shannon entropies of the two outcome distributions:

$$
H(A) + H(B) \ \geq\ \log_2\frac{1}{c} = \log_2 2 = 1 \ \text{bit} .
$$

The bound is attained at the eigenstates of one of the two bases: for the eigenstate $\tilde\Pi_{\mathrm{id},++}(\vec u_x)$ of the first basis, the first measurement is certain, $H(A) = 0$, while the second measurement is uniform, $H(B) = h_2(\tfrac12) = 1$ bit, so the sum is exactly one bit. The algebra supplies the interpretation: the overlap of an idempotent of one basis with an idempotent of another is the normalised Hermitian form, read through the scalar part, $\tfrac12$, and a uniform two-outcome distribution carries exactly one bit. Two complementary bases therefore cannot both be known, and the minimum ignorance is one bit — the qubit cannot carry the information of two complementary observables at once. This is the entropic restatement of the algebraic fact that $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},s}(\vec u_j)\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})^{*}) = \tfrac12$ across bases.

### The frame identity

Summing the idempotents of a complete set of bases gives a resolution of the identity that underlies the reconstruction formula below. Each basis resolves the identity on its own, $\sum_{s}\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath}) = e_t$, so summing over the three bases gives

$$
\sum_{\imath\in\{x,y,z\}}\sum_{s=\pm}\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath}) = 3\,e_t ,
\qquad\text{equivalently}\qquad
\sum_{\imath\in\{x,y,z\}}\sum_{s=\pm}\frac{1}{3}\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath}) = e_t ,
$$

and in general a complete set of $d+1$ mutually unbiased bases satisfies $\sum_{b=1}^{d+1}\sum_{\imath=1}^{d}\tilde\Pi_{\mathrm{id},i}^{(b)} = (d+1)e_t$, with uniform weight $1/(d+1)$. The identity was verified by explicit computation for the qubit. It is the operator statement that the six coordinate idempotents form a tight frame; the weight $1/(d+1)$ is not the same as the overlap $1/d$, and the difference between the two numbers is the reason the reconstruction formula above is an affine rather than a linear combination of the outcome probabilities.

## The Two-Qubit Case

### The maximum is five

For the tensor-product module of two qubits the dimension is $d=4$, and the maximum number of mutually unbiased bases is $d+1 = 5$ (this requires the existence of $d+1$ MUBs in dimension four, which holds because four is a prime power). The standard constructions exhibit the full set; the framework's statements about $\mathbb{B}\otimes\mathbb{B}$ inherit them, since $\mathbb{B}\otimes\mathbb{B}\cong M_4(\mathbb{C})$.

### What naive tensor products supply

If one takes the three qubit bases and forms tensor products, one obtains the three product bases

$$
\mathcal{B}_1\otimes\mathcal{B}_1,\qquad \mathcal{B}_2\otimes\mathcal{B}_2,\qquad \mathcal{B}_3\otimes\mathcal{B}_3,
$$

and these are mutually unbiased: their overlaps are products of the single-qubit overlaps, $\tfrac12\cdot\tfrac12 = \tfrac14$, which is $1/d$ with $d=4$. But three is not five. Other tensor products, such as the mixed basis $\mathcal{B}_1\otimes\mathcal{B}_2$, have overlaps $\tfrac14$ with some of these and not with others, and do not complete the set. The tensor product of maximal qubit MUB sets is therefore **not** a maximal set for the composite: the MUB structure of $\mathbb{B}\otimes\mathbb{B}$ is not obtained by tensoring the MUB structure of $\mathbb{B}$.

### The Bell basis is not unbiased with respect to the product basis

The Bell idempotents $\tilde\Pi_{\mathrm{id},\epsilon}$ of the companion article *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$* form an idempotent basis of the two-qubit algebra. Their squared overlap with a product (computational) idempotent takes one of two values,

$$
4\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},\epsilon}\,\tilde\Pi_{\mathrm{id,prod}}\bigr) \in \{0,\tfrac{1}{2}\},
$$

so it is $\tfrac12$ for aligned products and $0$ for orthogonal ones, and is not uniformly $\tfrac14$. Hence **the Bell basis is not mutually unbiased with respect to the product basis**, and the two cannot belong to one complete set of MUBs. This is an instructive negative statement: the idempotent basis that the algebra singles out as maximally entangled is also the basis that is maximally *biased* with respect to the product bases. The two natural structures of $\mathbb{B}\otimes\mathbb{B}$ — maximal entanglement and mutual unbiasedness — do not coincide, and the framework exhibits both without identifying them.

## What the Framework Does and Does Not Add

**What it does.**

- It identifies a basis of the defining module with an idempotent basis $\{\tilde\Pi_{\mathrm{id},i}\}$, $\tilde\Pi_{\mathrm{id},i}\tilde\Pi_{\mathrm{id},j} = \delta_{ij}\tilde\Pi_{\mathrm{id},i}$, $\sum_{\imath}\tilde\Pi_{\mathrm{id},i} = e_t$, and the overlap between rays with the normalised Hermitian form of idempotents, read as the scalar pairing.
- It derives mutual unbiasedness of the three qubit bases directly from the pairwise orthogonality of the imaginary units, giving $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},s}(\vec u_j)\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})^{*}) = \tfrac12$ for $j\neq k$.
- It exhibits the maximal set: three bases for the qubit, with the explicit block-form overlap matrix.
- It gives the reconstruction formula $\tilde{Ϛ}_{\Psi} = \sum_b\sum_i p_i^{(b)}\tilde\Pi_{\mathrm{id},i}^{(b)} - e_t$ and verifies it for the qubit.
- It shows that the tensor product does not preserve maximality of MUB sets, and that the Bell basis is not unbiased with respect to the product basis.

**What it does not.**

- It does not compute the full set of five MUBs for two qubits; the existence of $d+1$ MUBs in prime-power dimensions is standard and is cited, not derived.
- It does not address the open problem of the maximum number of MUBs in dimensions that are not prime powers.
- It does not extend the derivation to arbitrary dimensions; the algebraic derivation given here is special to the qubit, where the three bases come from the three imaginary units.
- It does not make new predictions; the MUB structure is the standard one transcribed in the algebra's elements.

## Open Questions

**1. MUBs from the algebra in higher dimensions.** The qubit's three MUBs come from the three imaginary units of $\mathbb{H}$. Is there an algebraic construction of the five MUBs of $\mathbb{B}\otimes\mathbb{B}$ from the idempotent structure of the tensor-product algebra, rather than from the general theory of complex Hadamard matrices?

**2. Unbiasedness and the biquaternion norm.** The mutual-unbiasedness condition is a condition on the normalised Hermitian form, read through the scalar part, not on the biquaternion norm. Is there a biquaternion-norm criterion for unbiasedness, and does it select the same bases?

**3. Maximal entanglement versus unbiasedness.** The Bell basis is maximally entangled and maximally biased relative to the product basis. Is there a general trade-off, in the algebra, between the entanglement of a basis and its unbiasedness relative to a product basis?

**4. Tomography with incomplete MUB sets.** The reconstruction formula requires a complete set of $d+1$ bases. What is the algebraic characterization of the states recoverable from a smaller set, and how does the framework's cone geometry constrain the reconstruction?

**5. Empirical content.** The MUB structure in biquaternion form is the standard structure; it predicts nothing new.

## Situation in Case of a Particular Spatial Direction

**This section is conditional.** A particular spatial direction is supplied once for the reading below, and by nothing in the algebra. Where the article above names a projector or a nilpotent, that name is read here, in the coordinates of the declared direction; the law itself is the one stated above, and it names no basis. The direction is one declared real unit pure element $\vec u_{\mathrm r}$, carried with one ordered completion $\vec u_{\mathrm r1},\vec u_{\mathrm r2}$, $\vec u_{\mathrm r1}\vec u_{\mathrm r2}=\vec u_{\mathrm r}$; the axis is the direction and the ordered pair is the orientation bit, and reversing the pair is the only discrete freedom. Here the declared axis is the axis of the first basis, and the projection read is the mutually unbiased weight.

### The Oriented Orthonormal Basis

The four Hermitian units $e_t,i\vec u_{\mathrm r},i\vec u_{\mathrm r1},i\vec u_{\mathrm r2}$ are a complex basis of $\mathbb{B}$ and a real basis of its Hermitian sector; in them the statements above are read as an operator array in four complex coordinates, and the mass is the off-diagonal entry that couples the two values.

### The Peirce Basis

**This subsection is a reading of the results above in one declared basis; it is an example of a basis, and it is not part of the law.**

The two projectors $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec u_{\mathrm r}),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec u_{\mathrm r})$ and the two nilpotents $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec u_{\mathrm r1}-\vec u_{\mathrm r2}),\quad \vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}+\vec u_{\mathrm r2})$ satisfy $\vec\Pi_{\mathrm{nil},+-}^{2}=0,\quad \vec\Pi_{\mathrm{nil},-+}^{2}=0$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\quad \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\{\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}\}=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ is the sum of the two products; they cut the ideals $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and the $2+2$, the plane $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ is the spinor space, and the nilpotent pair is the creation/annihilation pair, capped at one particle. The four identities are the whole content of the basis, and no array is written here.

**Where the chain is stated.** The passage from the one declared direction to the oriented orthonormal basis and then to the Peirce basis, with its four identities, is stated once and in order in [the Dirac field in a particular spatial direction](the-dirac-field-in-a-particular-spatial-direction.html); this section is its instance in the present article and cites it rather than re-deriving it.

## Summary

A basis of the defining module is an idempotent basis of $\mathbb{B}_{\Psi}$: a complete orthogonal family of rank-one idempotents, $\tilde\Pi_{\mathrm{id},i}\tilde\Pi_{\mathrm{id},j} = \delta_{ij}\tilde\Pi_{\mathrm{id},i}$ and $\sum_{\imath}\tilde\Pi_{\mathrm{id},i} = e_t$. Two bases are mutually unbiased when the normalised Hermitian form of any idempotent of one with any idempotent of the other equals $1/d$; equivalently, when every ray of one has squared overlap $1/d$ with every ray of the other. For the native qubit the maximum number of mutually unbiased bases is $d+1 = 3$, and they are the eigenbases of the three imaginary units:

$$
\mathcal{B}_{\imath} = \bigl\{\tfrac12(e_t+i\vec u_{\imath}),\ \tfrac12(e_t-i\vec u_{\imath})\bigr\}, \qquad k=1,2,3 .
$$

The unbiasedness is derived from the algebra alone: for $j\neq k$ the crossed terms vanish and the invertibles' orthogonality gives

$$
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},s}(\vec u_j)\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})\bigr) = \tfrac12 , \qquad
2\,\mathrm{Sc}\bigl(\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath})\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})\bigr) = \delta_{ss_2} .
$$

The overlap matrix of the six pure states has identity blocks on the diagonal and constant blocks $\tfrac12 J_2$ off it. The three measurements are tomographically complete: $\tilde{Ϛ}_{\Psi} = \sum_{\imath\in\{x,y,z\}}\sum_{s=\pm} p_s^{(k)}\tilde\Pi_{\mathrm{id},s}(\vec u_{\imath}) - e_t$, verified on a generic state. For two qubits the maximum is $d+1=5$ bases; the tensor product of qubit MUB sets supplies only three, and the Bell basis is not unbiased with respect to the product basis, its overlap being $\tfrac12$ rather than $\tfrac14$. The framework thus supplies the qubit's complete MUB set natively, from the three imaginary units, and exhibits the failure of naive tensoring.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\Psi}$ | Hermitian subspace (states and observables) |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion units, $\vec e_{\imath}^2 = -e_t$ |
| $i$ | Central scalar imaginary |
| the two value projectors $\tfrac12(e_t\pm i\vec u)$ | Rank-one idempotents along $\vec u$ |
| $\tilde\Pi_{\mathrm{id},i}\tilde\Pi_{\mathrm{id},j} = \delta_{ij}\tilde\Pi_{\mathrm{id},i}$, $\sum_{\imath}\tilde\Pi_{\mathrm{id},i} = e_t$ | Idempotent basis |
| $2\,\mathrm{Sc}(\tilde Q_{\mathrm{id}}\tilde\Pi_{\mathrm{id},--}^{*})$ | Overlap of two idempotents, read in the Hermitian form |
| $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},i}^{(b)}\tilde\Pi_{\mathrm{id},j}^{(b_2)}) = 1/d$ for $b\neq b_2$ | Mutual unbiasedness |
| $\mathcal{B}_{\imath} = \{\tilde\Pi_{\mathrm{id},++}(\vec u_{\imath})\},\quad \mathcal{B}_{\imath} = \{\tilde\Pi_{\mathrm{id},--}(\vec u_{\imath})\}$ | The three coordinate bases |
| $\tilde Q_x=i\vec e_x,\ \tilde Q_y=i\vec e_y,\ \tilde Q_z=i\vec e_z$ | Hermitian involutions defining the bases |
| $2\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},s}(\vec u_j)\tilde\Pi_{\mathrm{id},s_2}(\vec u_{\imath})^{*}) = \tfrac12$ ($j\neq k$) | Unbiasedness of the coordinate bases |
| $\tilde{Ϛ}_{\Psi} = \sum_b\sum_i p_i^{(b)}\tilde\Pi_{\mathrm{id},i}^{(b)} - e_t$ | Reconstruction from a complete MUB set |
| $\tilde\Pi_{\mathrm{id},\epsilon}$ | Bell idempotents (maximally entangled basis) |
| $4\,\mathrm{Sc}(\tilde\Pi_{\mathrm{id},\epsilon} \tilde\Pi_{\mathrm{id,prod}}) = \tfrac12$ | Bell basis is biased relative to the product basis |

## Further Reading

- I. D. Ivanović, "Geometrical description of quantal state determination," *Journal of Physics A* **14** (1981) 3241–3245, for the first systematic treatment of mutually unbiased bases.
- W. K. Wootters and B. D. Fields, "Optimal state determination by mutually unbiased measurements," *Annals of Physics* **191** (1989) 363–381, for the reconstruction of a state from $d+1$ mutually unbiased measurements.
- A. Klappenecker and M. Rötteler, "Constructions of mutually unbiased bases," in *Finite Fields and Applications* (Springer, 2004), for the construction of $d+1$ MUBs in prime-power dimensions.
- T. Durt, B.-G. Englert, I. Bengtsson, and K. Życzkowski, "On mutually unbiased bases," *International Journal of Quantum Information* **8** (2010) 535–640, for the comprehensive review, including the open problem in non-prime-power dimensions.
- S. Bandyopadhyay, P. O. Boykin, V. Roychowdhury, and F. Vatan, "A new proof of the existence of mutually unbiased bases," *Algorithmica* **34** (2002) 512–528, for the Pauli-group construction in prime-power dimensions.
- I. Bengtsson and K. Życzkowski, *Geometry of Quantum States* (Cambridge, 2006), for the geometry of bases, complementarity, and unbiasedness.
- Michael A. Nielsen and Isaac L. Chuang, *Quantum Computation and Quantum Information* (Cambridge, 2000), for the Pauli bases and the cryptographic use of complementary bases.
- The companion articles of this series: [Quantum Physics in Biquaternionic Form](states-observables-and-the-born-weight.html), [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), and *The Bell Basis as the Idempotent Basis of $\mathbb{B}\otimes\mathbb{B}$*.
- [Biquaternion Measurements: POVMs, Effects and the Positive Cone](../articles_maths/biquaternion-measurements-povms-effects-and-the-positive-cone.html). The proof-level algebraic statement in Part VIII; this physics article is its adaptation and numerical check.
- [Mutually Unbiased Bases and the Kochen–Specker Obstruction](mutually-unbiased-bases-and-the-kochen-specker-obstruction.html). The general finite-dimensional linear algebra of the $d+1$ bound and the prime-power construction, with the non-prime-power case left open.
