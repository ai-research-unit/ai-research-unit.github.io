# __Duo-Complex Numbers__

## Introduction

A **duo-complex number** is an element of the two-dimensional complex algebra $\mathcal{D}$ with basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$ and multiplication determined by
$$
\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}},\qquad
\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0,\qquad
\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}},\qquad
\Pi_{\mathrm{nil}}^{2}=0.
$$
The algebra is associative and noncommutative over $\mathbb{C}$. It has no two-sided unit and no left identity; its right identities form the line $\Pi_{\mathrm{id}}+\mathbb{C}\Pi_{\mathrm{nil}}$. The centre is zero, and its only nonzero proper two-sided ideal is the square-zero line $\mathbb{C}\Pi_{\mathrm{nil}}$.

The basis consists of an idempotent $\Pi_{\mathrm{id}}$ and a nilpotent $\Pi_{\mathrm{nil}}$ whose products are orthogonal in the sense $\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=\Pi_{\mathrm{nil}}^{2}=0$, while the opposite product satisfies $\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}}$. The algebra is therefore not commutative, and the order of the factors is part of the multiplication.

The **carrier** of the algebra is the complex vector space $\mathbb{C}^{2}$ with the Peirce basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$. The product-free space on the same carrier is *The Complex Two-Dimensional Space*; the two scalar structures, the complex structure $J$ and the canonical forms on that space belong there. The algebra is the Peirce carrier of the biquaternion algebra at the axis idempotent, not the whole biquaternion algebra; the line spanned by $\Pi_{\mathrm{id}}$ and the kernel line $\mathbb{C}\Pi_{\mathrm{nil}}$ are the two Peirce spaces (*The Peirce Carrier as an Algebra*).

## The Algebra and Its Basis

**The algebra is a complex vector space of dimension two with a bilinear, associative, noncommutative product and no left identity.**

**Definition.** The **duo-complex algebra** is the complex vector space
$$
\mathcal{D}=\mathbb{C}\Pi_{\mathrm{id}}\oplus\mathbb{C}\Pi_{\mathrm{nil}}
$$
with the product extended bilinearly from the four relations above.

**Multiplication table.** With the left factor in the first column and the right factor in the first row,
$$
\begin{array}{c|cc}
\cdot & \Pi_{\mathrm{id}} & \Pi_{\mathrm{nil}}\\
\hline
\Pi_{\mathrm{id}} & \Pi_{\mathrm{id}} & 0\\
\Pi_{\mathrm{nil}} & \Pi_{\mathrm{nil}} & 0
\end{array}
$$
In particular $\Pi_{\mathrm{id}}$ is an idempotent, $\Pi_{\mathrm{nil}}$ is a nonzero nilpotent with $\Pi_{\mathrm{nil}}^{2}=0$, and $\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0$ while $\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}}$; the multiplication is not commutative.

**The axioms.** Bilinearity, associativity, the failure of a two-sided unit, the right identity $\Pi_{\mathrm{id}}$ and the zero centre are verified in *The Algebra Axioms of the Duo-Complex Algebra*. The multiplication in coordinates is *The Element and the Multiplication of the Duo-Complex Algebra*.

## The Coordinates and the Product

**Every element is a unique linear combination of the two basis elements, and the product is read from the idempotent coefficient of the right factor.**

**Definition.** The **coordinates** of $Q\in\mathcal{D}$ are the unique scalars $Q_{\mathrm{id}},Q_{\mathrm{nil}}\in\mathbb{C}$ with
$$
Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}.
$$
The scalar $Q_{\mathrm{id}}$ is the **idempotent coefficient** and $Q_{\mathrm{nil}}$ the **nilpotent coefficient**.

**Proposition (the product formula).** For $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ and $P=P_{\mathrm{id}}\Pi_{\mathrm{id}}+P_{\mathrm{nil}}\Pi_{\mathrm{nil}}$,
$$
QP=Q_{\mathrm{id}}P_{\mathrm{id}}\,\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}P_{\mathrm{id}}\,\Pi_{\mathrm{nil}}
=P_{\mathrm{id}}Q.
$$
In particular the nilpotent coefficient $P_{\mathrm{nil}}$ of the right factor does not contribute to the product.

*Proof.* Expand the product and use the four basis relations; the mixed terms with $\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}$ and $\Pi_{\mathrm{nil}}^{2}$ vanish, and the remaining terms give the displayed formula. ∎

**Powers, idempotents and nilpotents.** For $n\ge1$,
$$
Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q
=Q_{\mathrm{id}}^{\,n}\Pi_{\mathrm{id}}+Q_{\mathrm{id}}^{\,n-1}Q_{\mathrm{nil}}\Pi_{\mathrm{nil}},
$$
so $Q^{2}=0$ exactly when $Q_{\mathrm{id}}=0$, that is exactly on $\mathbb{C}\Pi_{\mathrm{nil}}$; every nonzero nilpotent has square zero. A nonzero element with $Q_{\mathrm{id}}=1$ is idempotent precisely when it has the form $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$; these are the right identities. The classification of idempotents, nilpotents and zero divisors is *The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra*, and worked computations are in *Worked Examples in the Duo-Complex Algebra*.

## The Subspaces, the Radical and the Centre

**The two coordinate lines are the distinguished subspaces: the idempotent line is a diagonal corner, the nilpotent line is the radical and the unique proper nonzero ideal.**

**The two coordinate lines.** The line $\mathbb{C}\Pi_{\mathrm{id}}$ is a unital subalgebra with unit $\Pi_{\mathrm{id}}$ and is isomorphic to $\mathbb{C}$ as a complex algebra. The line $\mathbb{C}\Pi_{\mathrm{nil}}$ is a two-sided ideal with zero multiplication; it is the nilradical of $\mathcal{D}$. The quotient $\mathcal{D}/\mathbb{C}\Pi_{\mathrm{nil}}$ is $\mathbb{C}\Pi_{\mathrm{id}}\cong\mathbb{C}$.

**Ideals and centre.** Every nonzero element with $Q_{\mathrm{id}}\neq0$ generates the whole algebra as a two-sided ideal: left multiplication by $\Pi_{\mathrm{id}}$ produces $\Pi_{\mathrm{id}}$, and then $\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}}$. Hence the ideals are $0$, $\mathbb{C}\Pi_{\mathrm{nil}}$ and $\mathcal{D}$. An element commuting with both basis elements has $Q_{\mathrm{nil}}=0$ and then $Q_{\mathrm{id}}=0$, so the centre is zero. The ideal structure and the radical are treated in *The Ideals and the Nilradical of the Duo-Complex Algebra*.

## The Peirce Carrier and the Place in the Corpus

**The algebra is a Peirce carrier: its carrier is the corner $A\Pi_{\mathrm{id}}$ of a unital algebra, its diagonal corner is $\mathbb{C}\Pi_{\mathrm{id}}$ and its companion corner is $\mathbb{C}\Pi_{\mathrm{nil}}$.**

**Peirce carrier.** Let $A$ be a unital associative algebra and let $\Pi_{\mathrm{id}}\in A$ be an idempotent. The **Peirce carrier** is the corner $C(\Pi_{\mathrm{id}})=A\Pi_{\mathrm{id}}$, with right identity $\Pi_{\mathrm{id}}$. Its Peirce decomposition is
$$
C(\Pi_{\mathrm{id}})=\Pi_{\mathrm{id}}A\Pi_{\mathrm{id}}\oplus\Pi'_{\mathrm{id}}A\Pi_{\mathrm{id}},
\qquad \Pi'_{\mathrm{id}}=1_A-\Pi_{\mathrm{id}}.
$$
The first summand is the diagonal corner, a unital subalgebra; the second is the companion corner, killed on the left by $\Pi_{\mathrm{id}}$, fixed on the right by it, and square-zero. For $A=M_2(\mathbb{C})\cong\mathbb{B}$ and a primitive idempotent, the two summands are one-dimensional, and the carrier is the duo-complex algebra with $\Pi_{\mathrm{id}}$ the diagonal idempotent and $\Pi_{\mathrm{nil}}$ the companion generator. The construction and the identification are proved in *The Peirce Carrier as an Algebra*, with related coordinate and conjugation statements in *Peirce Coordinates and Companion Nilpotents*, *Peirce Carriers and Inner Conjugation*, *Peirce Carriers and Signed Hermitian Adjoint* and *Peirce Carriers and Signed Inner Conjugation*.

**Place in the corpus.** The duo-complex algebra is not the product-free complex two-dimensional space: it is a product on the same carrier, with the two-element Peirce basis and no unit. It is not the reduced biquaternion algebra either: the reduced biquaternion algebra is unital and commutative, while $\mathcal{D}$ is nonunital and noncommutative. The space, its bases and the three canonical forms $H,B,\omega$ are *The Complex Two-Dimensional Space* and *The Three Canonical Forms on $\mathbb{C}^{2}$*. The algebra's unitisation and matrix model are *The Unitisation and the Matrix Model of the Duo-Complex Algebra*; its operators are *The Operators of the Duo-Complex Algebra*; its modules are *The Representations and Modules of the Duo-Complex Algebra*; its dual and associative forms are *The Associative Bilinear Forms and the Dual of the Duo-Complex Algebra*. The automorphisms, derivations, exponential, Lie group, topology and analysis of the algebra are treated in the corresponding duo-complex articles.

## Summary

A duo-complex number is an element of the two-dimensional complex algebra $\mathcal{D}$ with basis $\Pi_{\mathrm{id}},\Pi_{\mathrm{nil}}$ and relations
$$
\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}},\qquad
\Pi_{\mathrm{id}}\Pi_{\mathrm{nil}}=0,\qquad
\Pi_{\mathrm{nil}}\Pi_{\mathrm{id}}=\Pi_{\mathrm{nil}},\qquad
\Pi_{\mathrm{nil}}^{2}=0.
$$
The algebra is associative and noncommutative, has no two-sided unit and no left identity, has right identity $\Pi_{\mathrm{id}}$, has zero centre, and has the square-zero line $\mathbb{C}\Pi_{\mathrm{nil}}$ as its unique nonzero proper two-sided ideal and nilradical. A generic element is $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$, with product $Q_1Q_2=Q_{1\mathrm{id}}Q_{2\mathrm{id}}\Pi_{\mathrm{id}}+Q_{1\mathrm{nil}}Q_{2\mathrm{id}}\Pi_{\mathrm{nil}}$; $Q^2=0$ exactly when $Q_{\mathrm{id}}=0$, and the right identities are $\Pi_{\mathrm{id}}+\lambda\Pi_{\mathrm{nil}}$. The algebra is the Peirce carrier $A\Pi_{\mathrm{id}}$ of a primitive idempotent of $M_2(\mathbb{C})\cong\mathbb{B}$; the product-free space on the same carrier is *The Complex Two-Dimensional Space*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal{D}$ | the duo-complex algebra, a nonunital associative algebra over $\mathbb{C}$ |
| $\Pi_{\mathrm{id}}$ | the idempotent basis element, $\Pi_{\mathrm{id}}^{2}=\Pi_{\mathrm{id}}$ |
| $\Pi_{\mathrm{nil}}$ | the nilpotent basis element, $\Pi_{\mathrm{nil}}^{2}=0$ |
| $Q=Q_{\mathrm{id}}\Pi_{\mathrm{id}}+Q_{\mathrm{nil}}\Pi_{\mathrm{nil}}$ | the generic element with complex coordinates $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ |
| $QP=P_{\mathrm{id}}Q$ | the product formula |
| $Q^{n}=Q_{\mathrm{id}}^{\,n-1}Q$ | positive powers, $n\ge1$ |
| $\mathbb{C}\Pi_{\mathrm{nil}}$ | the nilradical and the unique nonzero proper two-sided ideal |
| $\mathcal{D}/\mathbb{C}\Pi_{\mathrm{nil}}\cong\mathbb{C}$ | the quotient by the nilradical |
| $\Pi_{\mathrm{id}}+\mathbb{C}\Pi_{\mathrm{nil}}$ | the line of right identities |

## Further Reading

- [The Algebra Axioms of the Duo-Complex Algebra](the-algebra-axioms-of-the-duo-complex-algebra.html), for the verification of the axioms.
- [The Element and the Multiplication of the Duo-Complex Algebra](the-element-and-the-multiplication-of-the-duo-complex-algebra.html), for coordinates, powers and the product formula.
- [The Idempotents, the Nilpotents and the Zero Divisors of the Duo-Complex Algebra](the-idempotents-the-nilpotents-and-the-zero-divisors-of-the-duo-complex-algebra.html), for the classification of special elements.
- [The Ideals and the Nilradical of the Duo-Complex Algebra](the-ideals-and-the-nilradical-of-the-duo-complex-algebra.html), for the ideal lattice and the radical.
- [The Associative Bilinear Forms and the Dual of the Duo-Complex Algebra](the-associative-bilinear-forms-and-the-dual-of-the-duo-complex-algebra.html), for the bilinear forms and the dual.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for the unitisation and the matrix representation.
- [The Operators of the Duo-Complex Algebra](the-operators-of-the-duo-complex-algebra.html), for the one-sided and two-sided operators.
- [The Representations and Modules of the Duo-Complex Algebra](the-representations-and-modules-of-the-duo-complex-algebra.html), for the modules of the algebra.
- [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html), for the corner construction and the Peirce decomposition.
- [Duo-Complex Automorphisms and Derivations](duo-complex-automorphisms-and-derivations.html), for the automorphism group and the derivations.
- [Duo-Complex Exponential and Lie Group Structure](duo-complex-exponential-and-lie-group-structure.html), for the exponential and the Lie structure.
- [Duo-Complex Topology](duo-complex-topology.html), for the topology of the algebra.
- [Duo-Complex Analysis](duo-complex-analysis.html), for analysis on the algebra.
- [The Duo-Complex Quadratic Family and Its Filled Julia Sets](the-duo-complex-quadratic-family-and-its-filled-julia-sets.html), for the quadratic dynamics.
- [Worked Examples in the Duo-Complex Algebra](worked-examples-in-the-duo-complex-algebra.html), for explicit computations.
- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the product-free carrier, its two scalar structures and the complex structure $J$.
- [The Three Canonical Forms on $\mathbb{C}^{2}$](the-three-canonical-forms-on-c2.html), for $H$, $B$ and $\omega$ on the carrier.
