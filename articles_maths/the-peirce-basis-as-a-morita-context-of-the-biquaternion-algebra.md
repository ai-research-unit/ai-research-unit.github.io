# __The Peirce Basis as a Morita Context of the Biquaternion Algebra__

## Introduction

A Peirce basis of a nondegenerate complete family in the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is a quadruple
$$
\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+},\qquad
\tilde\Pi_{\mathrm{id},--},
$$
with $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ the idempotents of the family, $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--}$, $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, and the normalisation
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}.
$$

Three structures are read off such a basis. The two idempotents span the subalgebra $\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$, which is a reduced biquaternion algebra. The two Peirce carriers $\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are each a duo-complex algebra, with basis the idempotent it carries and the one nilpotent it carries. The two products $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ are the pairings of a Morita context that ties the two carriers together.

**The claim of the article.** The Peirce basis is built from a reduced-biquaternion diagonal together with two duo-complex carriers, but the gluing is a Morita-context pairing. It is not the tensor product $\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}$ and not a direct product of algebras: the tensor product is $\mathcal{D}\times\mathcal{D}$, with vanishing products between the two factors and no left identity, while the direct product of nonzero algebras is not unital and not simple. The biquaternion algebra is the generalized matrix algebra of the Morita context, and the Peirce basis is the matrix-unit basis of that generalized matrix algebra.

The plan is as follows. The first sections fix the Peirce elements and their multiplication table, identify the diagonal with $\mathbb{B}_{\mathrm{red}}$, and identify the two carriers with the duo-complex algebra $\mathcal{D}$. The next sections build the Morita context, prove that $\mathbb{B}$ is its generalized matrix algebra, and read the frame group as the automorphism group of the context fixing the corners. The last sections show the two blocked identifications, the tensor product and the direct product.

What is cited: the four Peirce elements and their products from *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, *The Companion Nilpotents of the Biquaternion Algebra* and *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*; the carrier algebra $\mathcal{D}$ from *Duo-Complex Numbers* and *The Peirce Carrier as an Algebra*; the reduced biquaternion algebra from *Introduction to the Algebra of the Reduced Biquaternions* and *The Peirce Basis of the Reduced Biquaternion Algebra*; the general theory from *Morita Equivalence*.

**The particular-direction reading.** The chain that begins at one declared direction and ends at the objects of this article is stated once in *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences* ([link](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html)). This article reads the Peirce basis of an arbitrary nondegenerate family and needs no declared direction.

## The Peirce Elements and Their Multiplication Table

**Setting.** Let $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, and let $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ be a nondegenerate complete orthogonal family:
$$
\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t.
,\qquad 
\tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t.
$$
Let $\vec\Pi_{\mathrm{nil},+-}\in\mathbb{B}_{+-}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ and $\vec\Pi_{\mathrm{nil},-+}\in\mathbb{B}_{-+}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ be the two mixed elements of a Peirce basis, so that $\vec\Pi_{\mathrm{nil},+-}\ne0$, $\vec\Pi_{\mathrm{nil},-+}\ne0$ and
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}.
$$
The four Peirce corners are the four complex lines
$$
\mathbb{B}_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\qquad
\mathbb{B}_{+-}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-},\qquad
\mathbb{B}_{-+}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+},\qquad
\mathbb{B}_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$

**Proposition (the multiplication table).** In the order $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$ the multiplication is

| $\cdot$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |
|---|---|---|---|---|
| $\tilde\Pi_{\mathrm{id},++}$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $0$ |
| $\vec\Pi_{\mathrm{nil},+-}$ | $0$ | $0$ | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},+-}$ |
| $\vec\Pi_{\mathrm{nil},-+}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $0$ |
| $\tilde\Pi_{\mathrm{id},--}$ | $0$ | $0$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\tilde\Pi_{\mathrm{id},--}$ |

In particular
$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0,\qquad
\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}=0,\qquad
\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},--}=0,
\qquad
\vec\Pi_{\mathrm{nil},+-}^{2}=\vec\Pi_{\mathrm{nil},-+}^{2}=0.
$$

*Proof.* The corner rule $\mathbb{B}_{st}\mathbb{B}_{uv}\subseteq\delta_{tu}\mathbb{B}_{sv}$ gives every vanishing product and every product with an idempotent:
$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},+-},\qquad
\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+},
$$
while $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0$ and $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}=0$, and $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=0$ and $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},--}=0$. The products $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ are the normalisation of the basis, and they also give $\vec\Pi_{\mathrm{nil},+-}\mathbb{B}_{+-}=0$ and $\vec\Pi_{\mathrm{nil},-+}\mathbb{B}_{-+}=0$, hence the two squares. ∎

**The sign conventions.** The label $\mathrm{id}$ or $\mathrm{nil}$ records the kind of the corner, and the sign records the idempotent: $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ carries its sign, and the mixed element $\vec\Pi_{\mathrm{nil},+-},\quad \vec\Pi_{\mathrm{nil},-+}$ carries the sign of the idempotent it returns as a left factor,
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}.
$$
The convention is *Special Element and Peirce Conventions*.

**Remark (the table is the matrix-unit table).** For the standard family at the direction $\vec e_z$ and the Pauli model $\mathsf{M}_2(\tilde Q)=Q_t\mathrm I_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$, the four elements go to the four matrix units $E_{11},E_{12},E_{21},E_{22}$ in the order $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$. Under an arbitrary family they go to the four matrix units of the diagonalisation carried by its pair, as in *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*, §*The Matrix Reading of the Peirce Pair*.

## The Diagonal Subalgebra Is the Reduced Biquaternion Algebra

**Definition.** The **diagonal subalgebra** of the Peirce cut is
$$
D_{\mathrm{diag}}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$

**Theorem (the diagonal is the reduced biquaternion algebra).** The diagonal subalgebra $D_{\mathrm{diag}}$ is a commutative unital subalgebra of $\mathbb{B}$ with unit $e_t$, and the assignment
$$
1\longmapsto \tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--},\qquad
i\vec u_{\mathrm r}\longmapsto \tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}
$$
extends uniquely to a $\mathbb{C}$-algebra isomorphism
$$
\mathbb{B}_{\mathrm{red}}\xrightarrow{\ \simeq\ }D_{\mathrm{diag}}.
$$
The isomorphism carries the two reduced idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ to $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, and the involution $\varsigma(i\vec u_{\mathrm r})=-i\vec u_{\mathrm r}$ to the exchange $\tilde\Pi_{\mathrm{id},++}\leftrightarrow\tilde\Pi_{\mathrm{id},--}$.

*Proof.* In $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ the algebra has the complex basis $1,i\vec u_{\mathrm r}$ with $1$ the unit and $(i\vec u_{\mathrm r})^2=+1$ (the declared axis satisfies $\vec u_{\mathrm r}^2=-1$), and its idempotents $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ satisfy $\Pi_{\mathrm{id},++}^{2}=\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}^{2}=\Pi_{\mathrm{id},--}$, $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$ and $\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}=1$ (*Introduction to the Algebra of the Reduced Biquaternions*, §*The Algebra* and §*The Element*). The images $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$ and $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ satisfy $(e_t)^2=e_t$ and $(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--})^2=e_t$, so the displayed linear map is a $\mathbb{C}$-algebra homomorphism. It is injective because the two elements $1$ and $i\vec u_{\mathrm r}$ have independent images $e_t$ and $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$, and surjective because those two images span $D_{\mathrm{diag}}$; hence it is an isomorphism. The images of $\Pi_{\mathrm{id},++}=\tfrac12(1+ i\vec u_{\mathrm r}),\quad \Pi_{\mathrm{id},--}=\tfrac12(1- i\vec u_{\mathrm r})$ are $\tfrac12(e_t\pm(\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}))$, which are $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$. The involution sends $i\vec u_{\mathrm r}$ to $-i\vec u_{\mathrm r}$ and therefore $\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$ to its negative, exchanging $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$. ∎

**Theorem (the structure of the diagonal).**

1. $D_{\mathrm{diag}}$ is a **semisimple** subalgebra of $\mathbb{B}$: it is the direct sum of the two fields $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{C}\tilde\Pi_{\mathrm{id},--}$.
2. Its unit is $e_t$; the pair $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ is the unique complete orthogonal pair of idempotents of $D_{\mathrm{diag}}$ that is nontrivial.
3. As a complex algebra, $D_{\mathrm{diag}}\cong\mathbb{C}\times\mathbb{C}\cong\mathbb{B}_{\mathrm{red}}$: the two reduced idempotents are the two coordinates.

*Proof.* (1) One has $D_{\mathrm{diag}}\cdot\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ because $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0$, and similarly $D_{\mathrm{diag}}\cdot\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}$; hence $D_{\mathrm{diag}}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ is a direct sum of two copies of the field $\mathbb{C}$, hence semisimple. (2) The family $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ is orthogonal, sums to $e_t$ and is nontrivial because both members are nonzero. Any idempotent of $D_{\mathrm{diag}}$ is a pair $(c_+,c_-)\in\mathbb{C}\times\mathbb{C}$ with $c_\pm^2=c_\pm$, hence each coordinate is $0$ or $1$. (3) is the theorem above. ∎

**Remark (the diagonal is the reduced biquaternion algebra, not a field).** The diagonal $D_{\mathrm{diag}}$ has complex dimension two and carries the two nontrivial orthogonal idempotents $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$, so it is not a field and not $\mathbb{C}$. It is the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$ of *The Peirce Basis of the Reduced Biquaternion Algebra*.

**The diagonal is not a choice.** The diagonal subalgebra is spanned by the two idempotents of the family and is therefore determined by the family. The basis element $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ itself is forced by idempotence: a nonzero diagonal element is $\alpha\tilde\Pi_{\mathrm{id},++},\quad \alpha\tilde\Pi_{\mathrm{id},--}$ with $\alpha^{2}=\alpha$, hence $\alpha=1$, so the diagonal elements of a Peirce basis are canonical. The choice in a Peirce basis lies only in the two mixed lines.

## The Two Carriers Are Duo-Complex Algebras

**Definition.** The **Peirce carriers** of the family are the right ideals
$$
C_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\qquad C_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}.
$$

**Proposition (the carriers).** One has
$$
C_+=\mathbb{B}_{++}\oplus\mathbb{B}_{-+}
=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+},\qquad
C_-=\mathbb{B}_{--}\oplus\mathbb{B}_{+-}
=\mathbb{C}\tilde\Pi_{\mathrm{id},--}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+-}.
$$
Each carrier is closed under multiplication, has right identity $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, has no left identity, and its companion corner is square-zero:
$$
\tilde\Pi_{\mathrm{id},++}\bigl(\mathbb{C}\vec\Pi_{\mathrm{nil},-+}\bigr)=0,\qquad
\bigl(\mathbb{C}\vec\Pi_{\mathrm{nil},-+}\bigr)\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}
\qquad\text{(the same with $+$ and $-$ exchanged)}.
$$

*Proof.* The Peirce decomposition of an element of $C_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ keeps only the corners with right index $+$, namely $\mathbb{B}_{++}$ and $\mathbb{B}_{-+}$; the same with $-$ gives the two summands of $C_-$. For the closure, $(a\tilde\Pi_{\mathrm{id},++})(b\tilde\Pi_{\mathrm{id},++})=a(\tilde\Pi_{\mathrm{id},++}b)\tilde\Pi_{\mathrm{id},++}\in\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, and $\tilde\Pi_{\mathrm{id},++}\in C_+$ satisfies $(a\tilde\Pi_{\mathrm{id},++})\tilde\Pi_{\mathrm{id},++}=a\tilde\Pi_{\mathrm{id},++}$. The companion corner is a square-zero right ideal by the multiplication table: $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0$ and $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+}$. The absence of a left identity is proved in *The Peirce Carrier as an Algebra*, §*The Right Identity and the Nonunital Structure*: a left identity $x$ would have to satisfy $x\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++}$; writing $x=\alpha\tilde\Pi_{\mathrm{id},++}+\beta\vec\Pi_{\mathrm{nil},-+}$ gives $x=\alpha\tilde\Pi_{\mathrm{id},++}$, and $\alpha\tilde\Pi_{\mathrm{id},++}$ fails to fix $\vec\Pi_{\mathrm{nil},-+}$ because $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0$ while $\vec\Pi_{\mathrm{nil},-+}\ne0$. ∎

**Theorem (each carrier is the duo-complex algebra).** The assignments
$$
Q_{\mathrm{id}}\longmapsto \tilde\Pi_{\mathrm{id},++},\qquad Q_{\mathrm{nil}}\longmapsto \vec\Pi_{\mathrm{nil},-+},
$$
and
$$
Q_{\mathrm{id}}\longmapsto \tilde\Pi_{\mathrm{id},--},\qquad Q_{\mathrm{nil}}\longmapsto \vec\Pi_{\mathrm{nil},+-},
$$
extend uniquely to $\mathbb{C}$-algebra isomorphisms
$$
\mathcal{D}\xrightarrow{\ \simeq\ }C_+,\qquad
\mathcal{D}\xrightarrow{\ \simeq\ }C_-.
$$

*Proof.* The duo-complex algebra $\mathcal{D}$ has the basis $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ and the four relations
$$
Q_{\mathrm{id}}^{2}=Q_{\mathrm{id}},\qquad
Q_{\mathrm{id}}Q_{\mathrm{nil}}=0,\qquad
Q_{\mathrm{nil}}Q_{\mathrm{id}}=Q_{\mathrm{nil}},\qquad
Q_{\mathrm{nil}}^{2}=0
$$
(*Duo-Complex Numbers*, §*The Algebra Axioms*). The first assignment is bijective because $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}$ is a basis of $C_+$; it is multiplicative on the basis by the multiplication table: $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++}$, $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0$, $\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},-+}^{2}=0$. The second assignment is the same with the signs exchanged. ∎

**The carrier is the column of the Peirce matrix.** Under the generalized matrix algebra of the next section, $C_+$ is the first column and $C_-$ the second, and each is a right module over its diagonal entry with right identity that entry. The isomorphism with $\mathcal{D}$ is the *matrix model* of *The Unitisation and the Matrix Model of the Duo-Complex Algebra*, read in the Peirce basis: $C_+$ is the set of matrices of $M_2(\mathbb{C})$ whose second column is zero, with basis $E_{11}$ and $E_{21}$.

**The vector-space decomposition.** Every biquaternion is uniquely $\tilde Q=\tilde Q\tilde\Pi_{\mathrm{id},++}+\tilde Q\tilde\Pi_{\mathrm{id},--}$, so
$$
\mathbb{B}=C_+\oplus C_-
\qquad\text{(as complex vector spaces),}
$$
of complex dimensions two and two. This is the split into the two Peirce carriers as spaces. It is not a decomposition into two subalgebras and not a product: the two summands do not commute, and their products land across the summands: $C_-C_+$ contains $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}\in C_+$ and $C_+C_-$ contains $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}\in C_-$.

## The Morita Context of the Four Corners

**The corner rings and the mixed bimodules.** Put
$$
A_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\qquad
A_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--},\qquad
M_{+-}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-},\qquad
M_{-+}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}.
$$
The multiplication of $\mathbb{B}$ gives the bimodule structures
$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++},
$$
so $M_{+-}$ is an $(A_{++},A_{--})$-bimodule and $M_{-+}$ an $(A_{--},A_{++})$-bimodule. The vanishing products $\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=0=\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}$ say that $A_{++}$ annihilates $M_{-+}$ according to the matching side and $A_{--}$ annihilates $M_{+-}$ likewise.

**Definition (Morita context).** A **Morita context** is a datum
$$
\bigl(A_{++},A_{--},M_{+-},M_{-+},\tau,\sigma\bigr),
$$
where $A_{++},A_{--}$ are unital rings, $M_{+-}$ is an $(A_{++},A_{--})$-bimodule, $M_{-+}$ is an $(A_{--},A_{++})$-bimodule, and
$$
\tau:M_{+-}\otimes_{A_{--}}M_{-+}\longrightarrow A_{++},\qquad
\sigma:M_{-+}\otimes_{A_{++}}M_{+-}\longrightarrow A_{--}
$$
are bimodule homomorphisms satisfying
$$
\tau(m\otimes n)\,m'=m\,\sigma(n\otimes m'),\qquad
\sigma(n\otimes m)\,n'=n\,\tau(m\otimes n')
$$
for all $m,m'\in M_{+-}$ and $n,n'\in M_{-+}$. When both $\tau$ and $\sigma$ are isomorphisms the context is an **equivalence context**.

**Definition (the pairings of the Peirce basis).** Define
$$
\tau:M_{+-}\otimes_{A_{--}}M_{-+}\longrightarrow A_{++},\qquad
\vec\Pi_{\mathrm{nil},+-}\otimes\vec\Pi_{\mathrm{nil},-+}\longmapsto \vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},
$$
$$
\sigma:M_{-+}\otimes_{A_{++}}M_{+-}\longrightarrow A_{--},\qquad
\vec\Pi_{\mathrm{nil},-+}\otimes\vec\Pi_{\mathrm{nil},+-}\longmapsto \vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}.
$$

**Theorem (the Peirce basis gives a Morita context).** The maps $\tau$ and $\sigma$ are well-defined bimodule homomorphisms, both are isomorphisms of one-dimensional complex spaces, and
$$
\bigl(A_{++},A_{--},M_{+-},M_{-+},\tau,\sigma\bigr)
$$
is an equivalence context.

*Proof.* The tensor products $M_{+-}\otimes_{A_{--}}M_{-+}$ and $M_{-+}\otimes_{A_{++}}M_{+-}$ are one-dimensional over $\mathbb{C}$, because $A_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\quad A_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ and the modules are complex lines: the balanced product of two complex lines over $\mathbb{C}$ is one line. The assignments on the generators are bilinear and balanced: $(\mu\vec\Pi_{\mathrm{nil},+-})\tilde\Pi_{\mathrm{id},--}\otimes\nu\vec\Pi_{\mathrm{nil},-+}=\mu\nu(\vec\Pi_{\mathrm{nil},+-}\otimes\vec\Pi_{\mathrm{nil},-+})$ and $\mu\vec\Pi_{\mathrm{nil},+-}\otimes\tilde\Pi_{\mathrm{id},--}\nu\vec\Pi_{\mathrm{nil},-+}=\mu\nu(\vec\Pi_{\mathrm{nil},+-}\otimes\vec\Pi_{\mathrm{nil},-+})$ both go to $\mu\nu\tilde\Pi_{\mathrm{id},++}$, and similarly on the other side. The values $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ are nonzero, so the maps are nonzero linear maps between one-dimensional spaces and therefore isomorphisms. The associativity conditions are the associativity of the multiplication in $\mathbb{B}$:
$$
\tau(\vec\Pi_{\mathrm{nil},+-}\otimes\vec\Pi_{\mathrm{nil},-+})\,\vec\Pi_{\mathrm{nil},+-}
=\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}
=\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}
=\vec\Pi_{\mathrm{nil},+-}\,\sigma(\vec\Pi_{\mathrm{nil},-+}\otimes\vec\Pi_{\mathrm{nil},+-}),
$$
$$
\sigma(\vec\Pi_{\mathrm{nil},-+}\otimes\vec\Pi_{\mathrm{nil},+-})\,\vec\Pi_{\mathrm{nil},-+}
=\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}
=\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}
=\vec\Pi_{\mathrm{nil},-+}\,\tau(\vec\Pi_{\mathrm{nil},+-}\otimes\vec\Pi_{\mathrm{nil},-+}). ∎
$$

**Remark (the names).** The two pairings $\tau$ and $\sigma$ are the two products $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}$; they are not independent data, being the multiplication of the algebra, but as maps between the corner rings and the mixed bimodules they are the data the Morita context is built from. The context is the *ring-theoretic* form of the pair of nilpotent products. The general theory of contexts and their Morita equivalences is *Morita Equivalence*.

**Corollary (the context is the corner context of the idempotent $\tilde\Pi_{\mathrm{id},++}$).** For an idempotent $e=\tilde\Pi_{\mathrm{id},++}$ of a unital ring $R=\mathbb{B}$ with $f=\tilde\Pi_{\mathrm{id},--}$, the corners $A_{++}=eRe$, $A_{--}=fRf$, the mixed spaces $M_{+-}=eRf$, $M_{-+}=fRe$, and the two multiplication maps are a Morita context. The context above is the corner context of the idempotent $\tilde\Pi_{\mathrm{id},++}$.

*Proof.* The corner decomposition $\mathbb{B}=e\mathbb{B}e\oplus e\mathbb{B}f\oplus f\mathbb{B}e\oplus f\mathbb{B}f$ is the Peirce decomposition, with the four summands $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$, $\mathbb{C}\vec\Pi_{\mathrm{nil},+-}$, $\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$, $\mathbb{C}\tilde\Pi_{\mathrm{id},--}$; the multiplication maps $M_{+-}\otimes_{A_{--}}M_{-+}\to A_{++}$ and $M_{-+}\otimes_{A_{++}}M_{+-}\to A_{--}$ are those of the theorem. ∎

## The Generalized Matrix Algebra

**Definition (generalized matrix algebra).** For a Morita context $(A_{++},A_{--},M_{+-},M_{-+},\tau,\sigma)$ the **generalized matrix algebra** is the direct sum
$$
\mathcal{G}=\begin{pmatrix}A_{++} & M_{+-}\\ M_{-+} & A_{--}\end{pmatrix}
=A_{++}\oplus M_{+-}\oplus M_{-+}\oplus A_{--}
$$
with the multiplication determined by the pairings: the diagonal entries multiply in $A_{\mathrm{id},\pm}$, the mixed entries carry the bimodule actions of the corners, and the two cross products are
$$
(\mu\vec\Pi_{\mathrm{nil},+-})(\nu\vec\Pi_{\mathrm{nil},-+})
=\mu\nu\,\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\mu\nu\,\tilde\Pi_{\mathrm{id},++},\qquad
(\nu\vec\Pi_{\mathrm{nil},-+})(\mu\vec\Pi_{\mathrm{nil},+-})
=\nu\mu\,\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\nu\mu\,\tilde\Pi_{\mathrm{id},--}.
$$

**Theorem (the biquaternion algebra is the generalized matrix algebra).** The map
$$
\Phi:\begin{pmatrix}
\alpha\tilde\Pi_{\mathrm{id},++} & \mu\vec\Pi_{\mathrm{nil},+-}\\
\nu\vec\Pi_{\mathrm{nil},-+} & \beta\tilde\Pi_{\mathrm{id},--}
\end{pmatrix}
\longmapsto
\alpha\tilde\Pi_{\mathrm{id},++}+\mu\vec\Pi_{\mathrm{nil},+-}+\nu\vec\Pi_{\mathrm{nil},-+}+\beta\tilde\Pi_{\mathrm{id},--},
\qquad \alpha,\beta,\mu,\nu\in\mathbb{C},
$$
is an isomorphism of unital $\mathbb{C}$-algebras from the generalized matrix algebra of the Morita context onto $\mathbb{B}$. The unit $\mathrm I$ of the generalized matrix algebra is $\begin{pmatrix}\tilde\Pi_{\mathrm{id},++}&0\\0&\tilde\Pi_{\mathrm{id},--}\end{pmatrix}$, and $\Phi(\mathrm I)=e_t$. The multiplication is
$$
\begin{pmatrix}
\alpha\tilde\Pi_{\mathrm{id},++} & \mu\vec\Pi_{\mathrm{nil},+-}\\
\nu\vec\Pi_{\mathrm{nil},-+} & \beta\tilde\Pi_{\mathrm{id},--}
\end{pmatrix}
\begin{pmatrix}
\alpha'\tilde\Pi_{\mathrm{id},++} & \mu'\vec\Pi_{\mathrm{nil},+-}\\
\nu'\vec\Pi_{\mathrm{nil},-+} & \beta'\tilde\Pi_{\mathrm{id},--}
\end{pmatrix}
=
\begin{pmatrix}
(\alpha\alpha'+\mu\nu')\tilde\Pi_{\mathrm{id},++} & (\alpha\mu'+\mu\beta')\vec\Pi_{\mathrm{nil},+-}\\
(\nu\alpha'+\beta\nu')\vec\Pi_{\mathrm{nil},-+} & (\beta\beta'+\nu\mu')\tilde\Pi_{\mathrm{id},--}
\end{pmatrix}.
$$

*Proof.* The map is $\mathbb{C}$-linear and bijective because $\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}$ is a complex basis of $\mathbb{B}$. For the multiplicativity, expand the product of two matrices using the corner rules and the two pairings. The $(+,+)$ entry is the sum of $(\alpha\tilde\Pi_{\mathrm{id},++})(\alpha'\tilde\Pi_{\mathrm{id},++})=\alpha\alpha'\tilde\Pi_{\mathrm{id},++}$ and $(\mu\vec\Pi_{\mathrm{nil},+-})(\nu'\vec\Pi_{\mathrm{nil},-+})=\mu\nu'\tilde\Pi_{\mathrm{id},++}$. The $(+,-)$ entry is the sum of $(\alpha\tilde\Pi_{\mathrm{id},++})(\mu'\vec\Pi_{\mathrm{nil},+-})=\alpha\mu'\vec\Pi_{\mathrm{nil},+-}$ and $(\mu\vec\Pi_{\mathrm{nil},+-})(\beta'\tilde\Pi_{\mathrm{id},--})=\mu\beta'\vec\Pi_{\mathrm{nil},+-}$. The two other entries are the same with the signs exchanged. The unit is fixed by $\tilde\Pi_{\mathrm{id},++}^{2}=\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}^{2}=\tilde\Pi_{\mathrm{id},--}$, $\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},+-}$, $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+}$ and the vanishing of the remaining products; its image is $\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t$. ∎

**Corollary (the four corners are the four blocks).** The four blocks of the generalized matrix algebra are the four Peirce corners, and the Peirce basis is the matrix-unit basis of the generalized matrix algebra:
$$
\tilde\Pi_{\mathrm{id},++}=E_{11},\qquad \vec\Pi_{\mathrm{nil},+-}=E_{12},\qquad
\vec\Pi_{\mathrm{nil},-+}=E_{21},\qquad \tilde\Pi_{\mathrm{id},--}=E_{22}.
$$

*Proof.* The identification is the definition of the generalized matrix algebra and the product table of the theorem: $\Phi$ carries the matrix units to the four Peirce elements. ∎

**Remark (why this is the gluing).** The reduced biquaternion diagonal $D_{\mathrm{diag}}=A_{++}\oplus A_{--}$ supplies the two diagonal blocks, and the two duo-complex carriers $C_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ and $C_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are the two column blocks $A_{++}\oplus M_{-+}$ and $A_{--}\oplus M_{+-}$. The gluing of the diagonal and the carriers is the two off-diagonal blocks $M_{+-}$ and $M_{-+}$ together with the pairings $\tau,\sigma$, that is the products $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$. Without the pairings one has two diagonal blocks and two mixed lines but no multiplication between them; with the pairings one has the whole biquaternion algebra. The pairings are exactly the part a tensor product would set to zero, and the pairings are why the biquaternion algebra is a simple unital algebra.

## The Frame Group as the Group of Context Automorphisms

**Proposition (the frame group).** Let $\tilde\Pi_{\mathrm{id},++},\tilde\Pi_{\mathrm{id},--}$ be a fixed nondegenerate family. For $\lambda\in\mathbb{C}^{\times}$, define
$$
g_\lambda:\mathbb{B}\longrightarrow\mathbb{B},\qquad
g_\lambda(\tilde\Pi_{\mathrm{id},++})=\tilde\Pi_{\mathrm{id},++},\qquad
g_\lambda(\vec\Pi_{\mathrm{nil},+-})=\lambda\vec\Pi_{\mathrm{nil},+-},\qquad
g_\lambda(\vec\Pi_{\mathrm{nil},-+})=\lambda^{-1}\vec\Pi_{\mathrm{nil},-+},
,\qquad 
g_\lambda:\mathbb{B}\longrightarrow\mathbb{B},\qquad
g_\lambda(\tilde\Pi_{\mathrm{id},--})=\tilde\Pi_{\mathrm{id},--},\qquad
g_\lambda(\vec\Pi_{\mathrm{nil},+-})=\lambda\vec\Pi_{\mathrm{nil},+-},\qquad
g_\lambda(\vec\Pi_{\mathrm{nil},-+})=\lambda^{-1}\vec\Pi_{\mathrm{nil},-+},
$$
and extend by $\mathbb{C}$-linearity. Then $g_\lambda$ is an algebra automorphism of $\mathbb{B}$ fixing $\tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},--}$ and acting by the identity on the diagonal $D_{\mathrm{diag}}$. The Peirce bases of the fixed family are the orbit of one basis under the group $\{g_\lambda:\lambda\in\mathbb{C}^{\times}\}\cong\mathbb{C}^{\times}$, and the action is free and transitive. Moreover, an algebra automorphism of $\mathbb{B}$ that fixes each corner and acts trivially on the diagonal has this form, and its parameter is determined by its values on either mixed line.

*Proof.* That $g_\lambda$ is an algebra homomorphism is the preservation of the multiplication table: the only products to check are the two pairings, and
$$
g_\lambda(\vec\Pi_{\mathrm{nil},+-})g_\lambda(\vec\Pi_{\mathrm{nil},-+})
=(\lambda\vec\Pi_{\mathrm{nil},+-})(\lambda^{-1}\vec\Pi_{\mathrm{nil},-+})=\tilde\Pi_{\mathrm{id},++},
\qquad
g_\lambda(\vec\Pi_{\mathrm{nil},-+})g_\lambda(\vec\Pi_{\mathrm{nil},+-})
=(\lambda^{-1}\vec\Pi_{\mathrm{nil},-+})(\lambda\vec\Pi_{\mathrm{nil},+-})=\tilde\Pi_{\mathrm{id},--},
$$
while the diagonal and vanishing products are fixed. It is invertible with inverse $g_{\lambda^{-1}}$. The frame group of *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*, §*The Indefinite Form*, says that the bases of the fixed family are related by $\vec\Pi_{\mathrm{nil},+-}\mapsto\mu\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\mapsto\mu^{-1}\vec\Pi_{\mathrm{nil},-+}$, which is exactly $g_\mu$; freeness and transitivity are the statement that the bases are in bijection with the nonzero elements of the first mixed line, that is with $\mathbb{C}^{\times}$. For the last claim, an automorphism fixing the corners and the diagonal sends $\vec\Pi_{\mathrm{nil},+-}$ to $\mu\vec\Pi_{\mathrm{nil},+-}$ and $\vec\Pi_{\mathrm{nil},-+}$ to $\nu\vec\Pi_{\mathrm{nil},-+}$ for some $\mu,\nu\in\mathbb{C}^{\times}$; the relation $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ gives $\mu\nu=1$, hence $\nu=\mu^{-1}$, and the value on $\vec\Pi_{\mathrm{nil},+-}$ determines $\mu$. ∎

**Corollary (the context automorphisms).** The group above is the group of automorphisms of the Morita context $(A_{++},A_{--},M_{+-},M_{-+},\tau,\sigma)$ that fix $A_{++}$ and $A_{--}$ pointwise: a pair of linear automorphisms of $M_{+-}$ and $M_{-+}$ preserving the two pairings is exactly a pair $(\mu,\nu)$ with $\mu\nu=1$.

*Proof.* An automorphism of the context fixing the corner rings is $m\mapsto\mu m$ on $M_{+-}$ and $n\mapsto\nu n$ on $M_{-+}$ with $\mu,\nu\in\mathbb{C}^{\times}$, and it preserves $\tau$ and $\sigma$ exactly when $\mu\nu=1$. ∎

**The frame parameter is a context parameter.** The scalar $\mu$ is not a diagonal scalar: it commutes with $D_{\mathrm{diag}}$, so it is invisible on the diagonal and on the algebra's structure, but it is read on the mixed blocks and it is the freedom of choosing the two mixed elements. The context shows why the freedom is one-dimensional and why no other freedom exists: the diagonal is fixed, the two mixed lines are dual, and a change in one forces the reciprocal change in the other by the two pairings.

## The Tensor Product Is Not the Biquaternion Algebra

The tensor product of the two pieces of the basis is the first candidate for the word *product*. It fails.

**Theorem (the tensor product).** Let $p=\Pi_{\mathrm{id},++}$ and $q=\Pi_{\mathrm{id},--}$ be the two idempotents of $\mathbb{B}_{\mathrm{red}}$. Then, as algebras over $\mathbb{C}$,
$$
\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}\cong\mathcal{D}\times\mathcal{D},
$$
by $p\otimes d_1+q\otimes d_2\mapsto(d_1,d_2)$. The product is componentwise, so $(p\otimes\mathcal{D})(q\otimes\mathcal{D})=0$. The algebra $\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}$ has no left identity and is not isomorphic to $\mathbb{B}$.

*Proof.* The decomposition $\mathbb{B}_{\mathrm{red}}=\mathbb{C}p\oplus\mathbb{C}q$ gives $\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}\cong\mathcal{D}\oplus\mathcal{D}$ as vector spaces, with the first summand $\mathbb{C}p\otimes\mathcal{D}$ and the second $\mathbb{C}q\otimes\mathcal{D}$. Since $pq=0$ and $p+q=1$, every element is uniquely $p\otimes d_1+q\otimes d_2$ and the multiplication is componentwise. A left identity would have to be of that form and act as a left identity on both summands:
$$
(p\otimes d_1+q\otimes d_2)(p\otimes d)=p\otimes d_1d=p\otimes d\quad\text{for all }d\in\mathcal{D},
$$
so $d_1$ would be a left identity of $\mathcal{D}$. None exists: $d_1Q_{\mathrm{nil}}=0$ for every $d_1\in\mathcal{D}$, since $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$ and $Q_{\mathrm{nil}}^{2}=0$ (*The Element and the Multiplication of the Duo-Complex Algebra*). Hence the tensor product has no left identity, while $\mathbb{B}$ has unit $e_t$; it is not isomorphic to $\mathbb{B}$. ∎

**Why the two nilpotents cannot be placed in the two tensor factors.** The product of the two nilpotents is the obstruction. Suppose
$$
\vec\Pi_{\mathrm{nil},+-}\longmapsto q\otimes Q_{\mathrm{nil}},\qquad
\vec\Pi_{\mathrm{nil},-+}\longmapsto p\otimes Q_{\mathrm{nil}}
$$
for a candidate isomorphism of the algebra with the tensor product, where the only nilpotent lines are $\mathbb{C}(p\otimes Q_{\mathrm{nil}})$ and $\mathbb{C}(q\otimes Q_{\mathrm{nil}})$. Then
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}\longmapsto (q\otimes Q_{\mathrm{nil}})(p\otimes Q_{\mathrm{nil}})=0,
$$
whereas $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}\ne0$. The tensor product has the mixed products between the two summands equal to zero, and the product of the two nilpotents is precisely what the tensor product cannot carry. The diagonal terms are carried correctly by $p\otimes Q_{\mathrm{id}}\mapsto\tilde\Pi_{\mathrm{id},++}$ and $q\otimes Q_{\mathrm{id}}\mapsto\tilde\Pi_{\mathrm{id},--}$, and the two nilpotents are carried correctly separately; only their products fail.

**The dimension count does not save it.** Both algebras have complex dimension four, and the tensor product has a four-element basis $p\otimes Q_{\mathrm{id}}$, $p\otimes Q_{\mathrm{nil}}$, $q\otimes Q_{\mathrm{id}}$, $q\otimes Q_{\mathrm{nil}}$ that looks like a Peirce basis. But this is not a matrix-unit basis: the matrix-unit table requires $(p\otimes Q_{\mathrm{id}})(p\otimes Q_{\mathrm{nil}})=p\otimes Q_{\mathrm{nil}}$, and the tensor product gives $p\otimes Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$; the diagonal algebra annihilates one of the mixed elements on the wrong side, as it does in $\mathcal{D}$ where $Q_{\mathrm{id}}Q_{\mathrm{nil}}=0$. In the biquaternion algebra the corresponding product is $\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-}$, opposite in sign and in side. The tensor product keeps the left-annihilation of the duo-complex algebra on both summands; the biquaternion algebra has the two summands carrying opposite sides of the action. The two objects coincide only as complexes of vector spaces with a multiplication on each, and the multiplication fails on the mixed products.

## The Direct Product and the Direct Sum Are Not the Biquaternion Algebra

**Theorem (the direct product).** Let $A$ and $B$ be nonzero associative algebras over $\mathbb{C}$.

1. If their direct product $A\times B$ is unital, its unit is the pair of units; in particular a direct product with $\mathcal{D}$ is not unital, because $\mathcal{D}$ has no two-sided unit.
2. The direct product has the two proper nonzero two-sided ideals $A\times0$ and $0\times B$, so it is not simple.
3. If the direct product is a product of algebras with pairwise vanishing products, as in the tensor product $\mathcal{D}\times\mathcal{D}$, its Peirce-like basis cannot satisfy the matrix-unit products.

*Proof.* (1) The unit of $A\times B$ is the pair of the units if they exist; $\mathcal{D}$ has none: $Q_{\mathrm{id}}$ is a right identity but not a left identity, and no element is a left identity because $dQ_{\mathrm{nil}}=0$ for every $d$ (*The Peirce Carrier as an Algebra*, §*The Right Identity and the Nonunital Structure*). (2) $A\times0$ is a two-sided ideal, is nonzero since $A\ne0$, and is proper since $B\ne0$. (3) is the computation of the tensor product section. ∎

**The direct sum of the two carriers.** The decomposition
$$
\mathbb{B}=C_+\oplus C_-
$$
of the vector-space sense is not a direct product of algebras. In the algebra the two summands do not annihilate each other: the two products
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}\in C_+,\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}\in C_-
$$
are nonzero, and they carry the two nilpotent lines back into the diagonal. The summands interact through exactly these two pairings, which is the content of the Morita context. Hence $\mathbb{B}$ is not one of the two products.

**The positive statement.** The Peirce basis is the basis of the generalized matrix algebra of the Morita context, not of a product of the diagonal and a duo-complex factor. The algebra is simple and unital; the tensor product of the two pieces is neither, and the direct product of nonzero algebras is never simple. The two pairings $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ are the glue.

## The Morita Equivalence Read on the Basis

**Theorem (the morphism of the context onto the Peirce corners).** The four maps
$$
\tau(-,\vec\Pi_{\mathrm{nil},-+}):M_{+-}\longrightarrow A_{++},\quad
\vec\Pi_{\mathrm{nil},+-}\longmapsto\tilde\Pi_{\mathrm{id},++},
\qquad
\sigma(\vec\Pi_{\mathrm{nil},-+},-):M_{+-}\longrightarrow A_{--},\quad
\vec\Pi_{\mathrm{nil},+-}\longmapsto\tilde\Pi_{\mathrm{id},--},
$$
and the two analogous maps on $M_{-+}$, are isomorphisms of one-dimensional complex spaces. Consequently the context is an equivalence context and $\mathbb{B}$ is Morita equivalent to $\mathbb{C}$.

*Proof.* Each map is the composition of a bilinear pairing with a nonzero element, so it is linear and nonzero; the domain and the codomain are one-dimensional over $\mathbb{C}$, so it is an isomorphism. The context is an equivalence context in the sense of *Morita Equivalence*, and the generalized matrix algebra of an equivalence context is Morita equivalent to each of its corner rings. Here the corner rings are $\mathbb{C}\tilde\Pi_{\mathrm{id},++}\cong\mathbb{C},\quad \mathbb{C}\tilde\Pi_{\mathrm{id},--}\cong\mathbb{C}$, and $\mathbb{B}\cong M_2(\mathbb{C})$ is Morita equivalent to $\mathbb{C}$. ∎

**The Morita reading of the three pieces.** The module theory sees the diagonal ring $\mathbb{C}$ (the common Morita class of both $A_{\mathrm{id},\pm}$ and of $\mathbb{B}$); the Peirce basis sees the reduction data: the idempotent $p$ splits the two reduced-idempotent lines, the two duo-complex carriers are the two corners' columns, and the pairings $\tau,\sigma$ are the two entries of the Morita equivalence. The algebra is rebuilt from a diagonal reduced-biquaternion piece and two duo-complex carriers by the two pairings; the general reconstruction is *Morita Equivalence*, §*The Fundamental Example: Matrix Algebras*, and the present article is the biquaternion instance with the four corners explicitly.

## Example: The Standard Family

**The model.** Let $\vec u=\vec e_z$, let $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ be the two idempotents of the root $i\vec e_z$, and let $\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$, $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y)$ be the Peirce basis of *The Companion Nilpotents of the Biquaternion Algebra*, §*The Two Nilpotents at an Axis*. Under the Pauli model $\mathsf{M}_2(\tilde Q)=Q_t\mathrm I_2-i(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3)$ these elements are
$$
\tilde\Pi_{\mathrm{id},++}=E_{11},\qquad \vec\Pi_{\mathrm{nil},+-}=E_{12},\qquad
\vec\Pi_{\mathrm{nil},-+}=E_{21},\qquad \tilde\Pi_{\mathrm{id},--}=E_{22}.
$$
The reduced-biquaternion diagonal is
$$
D_{\mathrm{diag}}=\mathbb{C}E_{11}\oplus\mathbb{C}E_{22}
\cong\mathbb{C}\times\mathbb{C}\cong\mathbb{B}_{\mathrm{red}},
$$
and the two duo-complex carriers are
$$
C_+=\mathbb{C}E_{11}\oplus\mathbb{C}E_{21}\cong\mathcal{D},\qquad
C_-=\mathbb{C}E_{22}\oplus\mathbb{C}E_{12}\cong\mathcal{D},
$$
the matrices with only the first column and the matrices with only the second column, respectively. The Morita context is
$$
A_{++}=\mathbb{C}E_{11},\quad A_{--}=\mathbb{C}E_{22},\quad
M_{+-}=\mathbb{C}E_{12},\quad M_{-+}=\mathbb{C}E_{21},
$$
with pairings $E_{12}E_{21}=E_{11}$ and $E_{21}E_{12}=E_{22}$. The generalized matrix algebra is $M_2(\mathbb{C})$, with the four blocks the four entries. The frame parameter $\lambda\in\mathbb{C}^{\times}$ sends $E_{12}\mapsto\lambda E_{12}$ and $E_{21}\mapsto\lambda^{-1}E_{21}$; this is conjugation by the diagonal matrix $\operatorname{diag}(\lambda,1)$, and it is the group of diagonal automorphisms of the matrix algebra fixing the two diagonal entries.

**The comparison with the tensor product.** In the tensor product $\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}$ the corresponding four elements would be $p\otimes Q_{\mathrm{id}}$, $p\otimes Q_{\mathrm{nil}}$, $q\otimes Q_{\mathrm{id}}$, $q\otimes Q_{\mathrm{nil}}$, and the product of the two middle elements would be zero. In the matrix model the product $E_{12}E_{21}$ is $E_{11}$, not zero. The discrepancy is the pairing $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$.

## Summary

A Peirce basis of a nondegenerate family of the biquaternion algebra carries three structures and one gluing.

1. **The diagonal.** The subalgebra $D_{\mathrm{diag}}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ is the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$; the isomorphism carries the two reduced idempotents $\Pi_{\mathrm{id},++},\quad \Pi_{\mathrm{id},--}$ to $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ and the basis $1,i\vec u_{\mathrm r}$ to $e_t,\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}$.
2. **The carriers.** The two Peirce carriers $C_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad C_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ are duo-complex algebras: $C_+=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+}\cong\mathcal{D}$ and $C_-=\mathbb{C}\tilde\Pi_{\mathrm{id},--}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+-}\cong\mathcal{D}$, by the assignments $Q_{\mathrm{id}}\mapsto\tilde\Pi_{\mathrm{id},++},\quad Q_{\mathrm{id}}\mapsto\tilde\Pi_{\mathrm{id},--}$, $Q_{\mathrm{nil}}\mapsto\vec\Pi_{\mathrm{nil},-+},\quad Q_{\mathrm{nil}}\mapsto\vec\Pi_{\mathrm{nil},+-}$.
3. **The pairing.** The two products $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ are the pairings $\tau$ and $\sigma$ of a Morita context with corner rings $A_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\quad A_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ and mixed bimodules $M_{+-}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-}$, $M_{-+}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$. Both pairings are isomorphisms, so the context is an equivalence context.
4. **The generalized matrix algebra.** The biquaternion algebra is the generalized matrix algebra of the context,
$$
\mathbb{B}\cong\begin{pmatrix}A_{++}&M_{+-}\\ M_{-+}&A_{--}\end{pmatrix},
$$
and the Peirce basis is its matrix-unit basis.
5. **The failures.** The tensor product $\mathbb{B}_{\mathrm{red}}\otimes_{\mathbb{C}}\mathcal{D}\cong\mathcal{D}\times\mathcal{D}$ has componentwise multiplication, no left identity and vanishing products between the two factors, so the two nilpotents in it multiply to zero; the direct product of nonzero algebras is not unital (with $\mathcal{D}$) and not simple; the direct sum $\mathbb{B}=C_+\oplus C_-$ is a vector-space decomposition and not a product of algebras, because the two pairings $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ link the summands.

The Peirce basis is therefore built from a reduced-biquaternion diagonal together with two duo-complex carriers, and the gluing is the Morita-context pairing. The frame group $\mathbb{C}^{\times}$ of the basis is the group of automorphisms of the context that fix the diagonal pointwise.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\mathbb{B}_{\mathrm{red}}$ | the reduced biquaternion algebra, basis $1,i\vec u_{\mathrm r}$ |
| $\mathcal{D}$ | the duo-complex algebra, basis $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the two idempotents of a nondegenerate family |
| $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}$ | the two mixed Peirce elements |
| $\mathbb{B}_{\mathrm{id},\pm},\mathbb{B}_{\mathrm{nil},\pm}$ | the four Peirce corners |
| $D_{\mathrm{diag}}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}\cong\mathbb{B}_{\mathrm{red}}$ | the reduced-biquaternion diagonal |
| $C_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+}\cong\mathcal{D}$ | the first Peirce carrier |
| $C_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+-}\cong\mathcal{D}$ | the second Peirce carrier |
| $A_{++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\quad A_{--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}$ | the two corner rings |
| $M_{+-}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-}$, $M_{-+}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$ | the mixed bimodules |
| $\tau(\vec\Pi_{\mathrm{nil},+-}\otimes\vec\Pi_{\mathrm{nil},-+})=\tilde\Pi_{\mathrm{id},++}$, $\sigma(\vec\Pi_{\mathrm{nil},-+}\otimes\vec\Pi_{\mathrm{nil},+-})=\tilde\Pi_{\mathrm{id},--}$ | the two Morita-context pairings |
| $\lambda\in\mathbb{C}^{\times}$ | the frame parameter, $\vec\Pi_{\mathrm{nil},+-}\mapsto\lambda\vec\Pi_{\mathrm{nil},+-}$, $\vec\Pi_{\mathrm{nil},-+}\mapsto\lambda^{-1}\vec\Pi_{\mathrm{nil},-+}$ |

## Further Reading

- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the definition of a Peirce basis, the existence theorem and the frame group.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the four Peirce elements at a root of $+1$, the two closed forms and the frame group.
- [The Companion Nilpotents of the Biquaternion Algebra](the-companion-nilpotents-of-the-biquaternion-algebra.html), for the companion corners, the multiplication table and the Peirce coordinates.
- [The Peirce Carrier as an Algebra](the-peirce-carrier-as-an-algebra.html), for the carrier $AQ_{\mathrm{id}}$, its right identity and the identification with $\mathcal{D}$.
- [Duo-Complex Numbers](duo-complex-numbers.html), for the algebra $\mathcal{D}$ with basis $Q_{\mathrm{id}},Q_{\mathrm{nil}}$ and the four relations.
- [The Unitisation and the Matrix Model of the Duo-Complex Algebra](the-unitisation-and-the-matrix-model-of-the-duo-complex-algebra.html), for the matrix model of $\mathcal{D}$ as a column of $M_2(\mathbb{C})$.
- [Introduction to the Algebra of the Reduced Biquaternions](introduction-to-the-algebra-of-the-reduced-biquaternions.html), for the reduced biquaternion algebra and its idempotents.
- [The Peirce Basis of the Reduced Biquaternion Algebra](the-peirce-basis-of-the-reduced-biquaternion-algebra.html), for the reduced-biquaternion idempotent basis.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the family, the four corners and the corner rule.
- [Morita Equivalence](morita-equivalence.html), for the Morita context, the generalized matrix algebra and the corner rings.
