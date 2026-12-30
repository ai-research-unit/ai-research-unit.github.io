# __The Boolean Algebra of $n$ Declared Axes__

## Introduction

One declared axis gives a plane of complex dimension two and two projectors. This article takes $n$ factors and their declared contexts, forms the tensor product, and identifies the algebra it carries: $\mathbb C^{2^n}$ with $2^n$ atoms. It proves the Boolean structure, the product weights and the product projection, then contrasts the tensor product of $n$ contexts — $n$ independent factors — with the case of several axes of one and the same algebra, where the projectors do not commute and two non-parallel axes already generate the whole algebra.

**Question.** What is the algebra of $n$ declared contexts, what are its atoms, its states and its projection, and what changes when the axes belong to one algebra?

**Answer.** $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$, a finite Boolean algebra of $2^n$ atoms with a probability simplex of states, whose projection is the tensor product of the one-axis projections. For axes of a single $\mathbb{B}$ the contexts do not tensor: two non-parallel axes generate $\mathbb{B}$, their intersection is the scalars, and three axes of a frame already name all the Peirce bases of the frame.

## The Tensor Product of $n$ Contexts

**Definition.** The **$n$-fold tensor product algebra** $\mathbb{B}^{\otimes n}$ is the complex tensor product of $n$ copies of $\mathbb{B}$: the algebra with generators $X_1\otimes\cdots\otimes X_n$ and product $(X_1\otimes\cdots\otimes X_n)(Y_1\otimes\cdots\otimes Y_n)=(X_1Y_1)\otimes\cdots\otimes(X_nY_n)$; the star is $(X_1\otimes\cdots\otimes X_n)^{*}=X_1^{*}\otimes\cdots\otimes X_n^{*}$ and the trace is the product of the traces, $\tau^{\otimes n}(X_1\otimes\cdots\otimes X_n)=\prod_j\tau(X_j)$. The tensor product of subalgebras $\mathbb{A}_j\subseteq\mathbb{B}$ is the complex algebra spanned by the products $A_1\otimes\cdots\otimes A_n$ with $A_j\in\mathbb{A}_j$.

**Theorem (the product of the contexts).** For axes $\vec u_{1},\dots,\vec u_{n}$,
$$
\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}.
$$
*Proof.* Each factor is $\mathbb{C}\oplus\mathbb{C}$ by [The Reduced Biquaternion Algebra](the-reduced-biquaternion-algebra-a-commutative-two-dimensional-layer.html). The tensor product distributes over direct sums, $(A\oplus B)\otimes C\cong(A\otimes C)\oplus(B\otimes C)$, so by induction the $n$-fold tensor product is the direct sum of $2^n$ copies of $\mathbb{C}$.

**Definition.** The **atoms** are the $2^n$ product idempotents
$$
e_{\epsilon_1\cdots\epsilon_n}:=\tilde\Pi_{\mathrm{id},\epsilon_1\epsilon_1}\otimes\cdots\otimes\tilde\Pi_{\mathrm{id},\epsilon_n\epsilon_n},\qquad \epsilon_j\in\{+,-\},
$$
with $\tilde\Pi_{\mathrm{id},\pm\pm}$ the projectors of the $j$-th axis.

**Theorem (the Boolean algebra).** The atoms are Hermitian idempotents, pairwise orthogonal, and complete:
$$
e_\epsilon^{2}=e_\epsilon,\qquad e_\epsilon e_{\epsilon'}=\delta_{\epsilon\epsilon'}e_\epsilon,\qquad \sum_{\epsilon}e_\epsilon=e_t^{\otimes n} .
$$
The set of the finite sums $\sum_{\epsilon\in E}e_\epsilon$ over the subsets $E\subseteq\{+,-\}^{n}$, with the product, the sum and the complement $a\mapsto e_t^{\otimes n}-a$, is a Boolean algebra with $2^n$ atoms, isomorphic to the power set of $\{+,-\}^{n}$ (a set of $2^n$ elements) and to $\mathbb{C}^{2^n}$.
*Proof.* Idempotence and orthogonality are the one-factor facts tensored: an atom is a tensor product of idempotents, so its square is itself, and two distinct atoms differ in one index, where $P_+P_-=0$. Completeness is the expansion of $\prod_j(\tilde\Pi_{\mathrm{id},++,j}+\tilde\Pi_{\mathrm{id},--,j})=e_t^{\otimes n}$. The algebra of subsets of the $2^n$ atoms is closed and is the finite Boolean algebra; the map $e_\epsilon\mapsto$ the characteristic function of the tuple is an isomorphism onto $\mathbb{C}^{2^n}$.

**The diagonal Peirce part.** The $n$-fold Peirce decomposition at the $n$ pairs has $4^n$ corners, the tensor products of the four corners of each axis; the **diagonal part** is the tensor product of the diagonal corners,
$$
\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}
=(A_{++}\oplus A_{--})\otimes\cdots\otimes(A_{++}\oplus A_{--})
=\bigoplus_{\epsilon_1,\dots,\epsilon_n}A_{\epsilon_1\epsilon_1}\otimes\cdots\otimes A_{\epsilon_n\epsilon_n},
$$
a sum of $2^n$ complex lines, one per atom.

## The States, the Weights and the Projection

**Definition.** A **state** of $\mathbb{B}^{\otimes n}$ is a positive Hermitian element $\tilde\varrho$ with $\tau^{\otimes n}(\tilde\varrho)=1$, positivity meaning non-negativity of the spectrum; the **weight** of an atom is
$$
p_{\epsilon_1\cdots\epsilon_n}:=\tau^{\otimes n}\bigl(e_{\epsilon_1\cdots\epsilon_n}\tilde\varrho\bigr).
$$

**Theorem (the simplex).** The weights satisfy $p_\epsilon\ge0$ and $\sum_\epsilon p_\epsilon=1$, and every such family is the weight family of a state of the diagonal context. The states of $\mathbb{A}^{\otimes n}$ are the simplex with $2^n$ vertices $e_\epsilon$.
*Proof.* Positivity of $e_\epsilon\tilde\varrho$ gives the sign, completeness gives the sum; conversely $\tilde\varrho=\sum_\epsilon p_\epsilon e_\epsilon$ is positive of trace one and has the weights $p_\epsilon$.

**Theorem (the product form).** For a product state $\tilde\varrho=\tilde\rho_1\otimes\cdots\otimes\tilde\rho_n$,
$$
p_{\epsilon_1\cdots\epsilon_n}=\prod_{j=1}^{n}\tfrac12\bigl(1+\epsilon_j\,\vec u_j\cdot\vec s_j\bigr),
$$
with $\vec s_j$ the Bloch vector of the $j$-th factor.
*Proof.* The trace is a product and the atom is a tensor product; the one-factor weight is the theorem of [States and the Born Weight on a Declared Context](states-and-the-born-weight-on-a-declared-context.html).

**Definition.** The **product projection** is
$$
\Xi_{\vec u_1\cdots\vec u_n}:=\Xi_{\vec u_1}\otimes\cdots\otimes\Xi_{\vec u_n} .
$$

**Theorem (the product projection).** $\Xi_{\vec u_1\cdots\vec u_n}$ is the conditional expectation onto $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}$: linear, unital, idempotent, positive, trace preserving, of Kraus rank $2^n$ with the atoms as Kraus operators; on a state it returns $\sum_\epsilon p_\epsilon e_\epsilon$.
*Proof.* A tensor product of linear maps which are unital, idempotent, positive and trace preserving is so, with the Kraus operators the tensor products of the Kraus operators; the image is the tensor product of the images; the atom parametrisation is the idempotent display above. The weight formula is the trace of an atom with the state.

**The atom permutations.** The normaliser of each factor permutes its two projectors by the exchange of [The Nilpotent Pair](the-nilpotent-pair-and-the-orientation-bit.html); the tensor products of the exchanges permute the $2^n$ atoms, and the symmetric group of the atom set acts on the simplex by permuting its vertices. The group is a group of the frame and not a symmetry of the algebra: the context is chosen by the $n$ axes, a point of $(\mathbb{RP}^{2})^{n}$.

## Several Axes of One Algebra

**The two cases are different.** In the tensor product the $n$ factors are separate algebras and their projectors commute by construction. In a single $\mathbb{B}$ two declared axes give projectors that commute only when the axes are parallel, by the commutator of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html). The next three theorems are the single-algebra statements.

**Theorem (two non-parallel axes generate the algebra).** For axes $\vec u_1,\vec u_2$ in one $\mathbb{B}$, the smallest unital complex subalgebra containing $\mathbb{A}_{\vec u_1}$ and $\mathbb{A}_{\vec u_2}$ is
$$
\big\langle\mathbb{A}_{\vec u_1},\mathbb{A}_{\vec u_2}\big\rangle=
\begin{cases}
\mathbb{A}_{\vec u_1}, & \vec u_1\parallel\vec u_2,\\
\mathbb{B}, & \vec u_1\not\parallel\vec u_2 .
\end{cases}
$$
*Proof.* The involutions $S_j=i\vec u_j$ lie in the joint algebra, hence so does their commutator $[S_1,S_2]=-2\vec u_1\times\vec u_2$, hence the pure element $\vec w=\vec u_1\times\vec u_2$ and its multiple $i\vec w$. For non-parallel axes the three pure elements $i\vec u_1,i\vec u_2,i\vec w$ are linearly independent — dotting $a\vec u_1+b\vec u_2+c\vec w=0$ with $\vec w$ gives $c=0$, then $a=b=0$ — so together with $e_t$ they form a complex basis of $\mathbb{B}$. For parallel axes the two involutions coincide up to sign and the joint algebra is the plane.

**Theorem (the intersection of two contexts).** For $\vec u_1\not\parallel\vec u_2$, $\mathbb{A}_{\vec u_1}\cap\mathbb{A}_{\vec u_2}=\mathbb{C}e_t$.
*Proof.* An element of the intersection commutes with both involutions; the centralisers are $\mathbb{C}e_t\oplus\mathbb{C}\vec u_1$ and $\mathbb{C}e_t\oplus\mathbb{C}\vec u_2$ by [The Centraliser of a Hermitian Root](the-centraliser-of-a-hermitian-root-the-copy-of-the-reduced-algebra.html), and their spans intersect in the scalars for non-parallel axes.

**Theorem (the rank of the joint weight reading).** The map $\vec s\mapsto(\vec u_i\cdot\vec s)_{i=1}^{k}$ of a state of one $\mathbb B$ has rank equal to the dimension of the real span of the axes; its kernel is the orthogonal complement of that span. Hence one axis leaves a plane undetermined, two non-parallel axes leave a line, three axes spanning $\mathbb{R}^{3}$ determine the state.
*Proof.* A matrix of scalar products with rows $\vec u_i^{\mathsf T}$ has the rank of the row family; the kernel is the orthogonal complement.

**The rank and the generation are not the same count.** Three axes are needed to determine a state by weights, and two non-parallel axes already generate the algebra. The first is a statement about the linear functionals, the second about the products; the arithmetic of the two counts is the reason the section keeps them apart.

## The Declared Frame

**Definition.** A **declared frame** is an ordered triple of real unit pure elements $\vec e_1,\vec e_2,\vec e_3$ of one $\mathbb B$ with $\vec e_1\vec e_2=\vec e_3$; the three axes are the lines they span. The third relation forces the cyclic and the anticyclic list and fixes the orientation, which the axis lines alone do not.

**Theorem (the frame).** The frame is a complex basis of the pure space, it generates $\mathbb B$, and its involutions $S_k=i\vec e_k$ satisfy
$$
S_k^{2}=e_t,\qquad S_jS_k+S_kS_j=2\delta_{jk}e_t,\qquad S_1S_2S_3=\pm i\,e_t .
$$
The sign is $+$ for a right-handed frame and $-$ for a left-handed one and is the one discrete datum the unordered triple of axes does not fix. The frames form $SO(3)$; the axes form $\mathbb{RP}^{2}$.
*Proof.* Independence: dotting $a\vec e_1+b\vec e_2+c\vec e_3=0$ with $\vec e_k$ kills the other two terms. Generation: two of the axes are non-parallel. The relations: $S_jS_k+S_kS_j=i^{2}(\vec e_j\vec e_k+\vec e_k\vec e_j)$, the anticommutator of pure vectors being $2\delta_{jk}e_t$; and $S_1S_2=i^{2}\vec e_3=iS_3$, so $S_1S_2S_3=iS_3^{2}=ie_t$, with a sign reversal for the left-handed frame. The counts: frames are the rotation matrices; axes are the lines.

**Theorem (the Dirac pairs).** For the frame the pairs $\tilde\Pi_{\mathrm{id},\pm\pm}^{(k)}=\tfrac12(e_t\pm S_k)$ are rank-one projectors and, for $j\neq k$,
$$
\tilde\Pi_{\mathrm{id},++}^{(j)}\tilde\Pi_{\mathrm{id},++}^{(k)}\tilde\Pi_{\mathrm{id},++}^{(j)}=\tfrac12\tilde\Pi_{\mathrm{id},++}^{(j)},\qquad
\bigl[\tilde\Pi_{\mathrm{id},++}^{(j)},\tilde\Pi_{\mathrm{id},++}^{(k)}\bigr]=-\tfrac12\,\epsilon_{jkl}\,\vec e_l .
$$
The triple product of three of them has complex trace $\tau\bigl(\tilde\Pi_{\mathrm{id},++}^{(1)}\tilde\Pi_{\mathrm{id},++}^{(2)}\tilde\Pi_{\mathrm{id},++}^{(3)}\bigr)=\tfrac14(1+i)$, which is not real and not a probability.
*Proof.* The sandwich: $\tilde\Pi_jS_k\tilde\Pi_j=\tfrac14(S_k+S_jS_k+S_kS_j+S_jS_kS_j)$ and $S_jS_kS_j=-S_k$ because the two anticommute, so the sandwich vanishes and the product is $\tfrac12\tilde\Pi_j$. The commutator is the theorem of [The Diagonal Projection](the-diagonal-projection-of-a-state-dephasing-as-conditional-expectation.html). The product of the three expands over the four-by-four combinations, the trace killing the single and the pairwise terms and giving $\tau(e_t+S_1S_2S_3)=2+2i$.

**Theorem (the frame names the Peirce bases).** At the axis $\vec e_k$ the other two axes in the cyclic order complete it, and the frame therefore names the two mixed units at each of its three axes; the orientation reversal exchanges them.
*Proof.* $\vec e_2\vec e_3=\vec e_1$ is the completion condition of [The Nilpotent Pair](the-nilpotent-pair-and-the-orientation-bit.html) at $\vec e_1$, and cyclically.

## What the Boolean Algebra Is Not

**Finite.** $\mathbb{C}^{2^n}$ has finitely many atoms and its spectrum is a finite set of $2^n$ points; it is the finite Boolean skeleton of a record and not a continuous record space. A continuum of outcomes would require a limit, a local algebra or an adjoined classical factor.

**Without outcome and without scale.** The Boolean algebra is a lattice of idempotents; it carries no rule that selects one atom, no scale, no dynamics and no time. The weights are computed from a state by the trace, and no further postulate is introduced here.

**Not a second sector.** The atoms live in the Hermitian sector $\mathbb{B}_\Psi^{\otimes n}$; their images under $i\cdot$ are not idempotents and carry no weight. The next article states the sector question.

## Summary

- $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}\cong\mathbb{C}^{2^n}$: a finite Boolean algebra with $2^n$ atoms $e_{\epsilon_1\cdots\epsilon_n}$; its diagonal Peirce part is the sum of the $2^n$ diagonal corner lines among the $4^n$ corners of the $n$-fold Peirce basis.
- The weights $p_\epsilon=\tau^{\otimes n}(e_\epsilon\tilde\varrho)$ form the simplex with $2^n$ vertices; for a product state they factor; the product projection $\Xi^{\otimes n}$ is the conditional expectation onto the diagonal context.
- For axes of one and the same $\mathbb B$: two non-parallel axes generate $\mathbb B$, their contexts intersect in the scalars, and three spanning axes determine a state by weights; the two counts differ.
- A declared frame is a basis of the pure space, satisfies the Clifford relations with $S_1S_2S_3=\pm ie_t$ (the orientation bit), forms $SO(3)$, names the three Peirce bases, and has cross weights $\tfrac12$ and complex triple trace $\tfrac14(1+i)$.
- The Boolean algebra is finite and carries no outcome, scale, dynamics or time.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{A}_{\vec u_1}\otimes\cdots\otimes\mathbb{A}_{\vec u_n}$ | the diagonal context of the $n$ axes |
| $e_{\epsilon_1\cdots\epsilon_n}$ | the $2^n$ atoms |
| $p_{\epsilon_1\cdots\epsilon_n}$ | the weight of an atom |
| $\Xi_{\vec u_1}\otimes\cdots\otimes\Xi_{\vec u_n}$ | the product projection |
| $\vec e_1,\vec e_2,\vec e_3$ | a declared frame, $\vec e_1\vec e_2=\vec e_3$ |
| $S_k=i\vec e_k$ | the involutions of the frame |
| $S_1S_2S_3=\pm ie_t$ | the volume element and the orientation |

## Further Reading

- [The Boolean Algebra of $n$ Declared Axes: The Classical Record of $n$ Qubits](../articles_physics/the-boolean-algebra-of-n-declared-axes-the-classical-record-of-n-qubits.html), the same construction in the physics corpus.
- [The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation](the-peirce-basis-at-the-direction-ez-and-the-pauli-matrix-representation.html), the frame at the standard axes.
- [The Rotation Group and Orientation](the-rotation-group-and-orientation.html), for the frames and the orientation in the corpus.
- [The Orientation Bit: The One Discrete Datum of a Frame](../articles_physics/the-orientation-bit-the-one-discrete-datum-of-a-frame.html), for the discrete datum of a frame.
- [Tensor Products of Reduced Biquaternion Algebras: the Real Splitting, the Algebras C^{2^n} and the Subsystem Cuts](tensor-products-of-reduced-biquaternion-algebras-the-real-splitting-the-algebras-c-2n-and-the-subsystem-cuts.html). The reduced counterpart in the prior category *Reduced Biquaternions*.
