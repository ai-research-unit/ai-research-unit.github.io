# __Matrix Representations Conventions (simplified)__

----> <a href="../articles_physics/matrix-representations-conventions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The algebra is read in matrices in three ways that answer different questions — the axis-free representation $L_{\mathrm{axf}}(\tilde Q)$, $R_{\mathrm{axf}}(\tilde Q)$ (multiplication read in the coefficient basis, needing no frame), the Pauli representation in the Peirce frame of the standard pair (costing a direction and buying the $2\times2$ block, the five basis operators and the gamma arrays), and the $2\times2$ isomorphism $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ (the element itself as a complex matrix of the algebra's own size) — and the two $4\times4$ displays are one operator in two bases, while the $2\times2$ image is a different object that carries no frame.

The order of the article is that order, because it is the order of dependence: the axis-free display follows from the multiplication table alone; the Pauli display needs the standard pair, after which the switch between the frames is one matrix and its inverse; the isomorphism comes last because it is the algebra and not an operator on it. The algebra is $M_2(\mathbb{C})$, never $M_4(\mathbb{C})$: the ambient $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$ is the operator algebra, carries no biquaternion structure and takes no biquaternion name.

## The Load-Bearing Ideas

### 1. Three displays, two objects

The two $4\times4$ displays are one operator in two bases: the same four-dimensional subalgebra $\mathbb{B}_L$ of the ambient $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$, written twice. The $2\times2$ display is a different object, the algebra itself. A change of frame never changes the operator and never touches the $2\times2$ image, because that image carries no frame. The Peirce frame is also called the canonical frame — the word names the frame, not its position — and the axis-free frame is the coefficient basis read as a frame, labelled $\mathrm{axf}$; the physics articles print $\mathrm{axf}$, while the Peirce arrays are kept because they are what the gamma literature prints.

| object | writing | meaning |
|---|---|---|
| the algebra | $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ |
| the ambient | $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$ | operators on the algebra as a vector space |
| the left copy | $\mathbb{B}_L=\rho_L(\mathbb{B})$ | four-dimensional subalgebra |
| the right copy | $\mathbb{B}_R=\rho_R(\mathbb{B})$ | the commutant of $\mathbb{B}_L$ |
| the isomorphism | $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ | the element read as a $2\times2$ matrix |
| the axis-free matrices | $L_{\mathrm{axf}}(\tilde Q)$, $R_{\mathrm{axf}}(\tilde Q)$ | regular matrices in the coefficient basis |
| the Pauli matrices | $L_{\mathrm{pau}}(\tilde Q)$, $R_{\mathrm{pau}}(\tilde Q)$ | regular matrices in the Peirce frame |

Each of $\mathbb{B}_L$ and $\mathbb{B}_R$ is a subalgebra of $M_4(\mathbb{C})$ isomorphic to $M_2(\mathbb{C})$ and the commutant of the other; the subscript names the copy, so $M_4(\mathbb{C})_{\mathbb{B}_L}=\mathbb{B}_L$, and a subscript $L$ or $R$ alone names no algebra. A matrix carries no tilde, and the ban is absolute: the tilde marks an element, so the image is $\mathsf{M}_2(\tilde Q)$ with the tilde *inside* the argument; a tilde on the array — $\tilde I_n$, $\tilde{\mathsf{M}}_2$ — names no object and is a defect to be rewritten. An array of biquaternions carries no tilde either: $\mathsf{Q}=(\tilde Q_{pq})\in\mathbb{B}^{n\times m}$ has the tildes on the entries. The letter $M$ belongs to matrices and to nothing else; no element of the algebra is written $M$.

### 2. The rule on Pauli and gamma matrices

No Pauli matrix and no gamma matrix is written in the body of an article. The two formulations are legacy and appear in one place only: *$M_4(\mathbb{C})$ Axis-Free Representation*, §*Why the Pauli and the Gamma Displays Are Refused*, which exhibits them so that a comparison with the literature has somewhere to point. This article keeps the rule, not the arrays. The rule forbids the arrays $\sigma_{\imath}$ and $\gamma_{\imath}$, a symbol built on them and used as an object of the algebra (such as $\gamma_5$ or $\sigma_3$), and a sentence that reads a biquaternion off such an array by name. It allows the names of the frames — the Pauli frame and the gamma frame are bases, not arrays — and references to legacy sections. The test is mechanical: open a body section and read the symbols; a gamma with a spinor index or contracted with a momentum, and a sigma used as a spin matrix, are violations, while a photon's label, a Lorentz factor and the stress $\sigma_{\imath\jmath}$ are not.

The replacement is four names and no fifth: $\mathbf{g}_{\mu}$ for a frame basis operator, $S_{\mu\nu}$ for the antisymmetric product of two, $\mathsf{V}_{\mathrm{vol}}$ for the fifth and $\mathbf{D}$, $\mathbf{D}_{\partial}$ for the slashed derivatives; each is the legacy object with the letter changed, and the definitions are series-wide. The replacement is the basis operator: $L_aR_b$ writes an operator, $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$ a display in the axis-free frame, and $\mathsf{V}_{\mathrm{vol}}=-iL_{e_t}R_{\vec e_z}$ the chirality operator of a frame. Every forbidden array has a basis operator that says the same thing and names no axis. The reason is that an array carries a frame, a dimension and a sign pattern inside a symbol, and the sentence that prints it does not say so; a basis operator carries none of the three.

### 3. Two kinds of matrix model, and the sixteen basis operators

The isomorphism $\mathsf{M}_2$ reads the element itself as a $2\times2$ complex matrix of the algebra's own size. The regular representation reads multiplication as a linear map on the algebra taken as a complex vector space; its target is $\mathrm{End}_{\mathbb{C}}(\mathbb{B})=M_4(\mathbb{C})$ and its image is the four-dimensional subspace $\mathbb{B}_L$, not the ambient algebra. They are different representations, not two sizes of one, and only $\mathsf{M}_2$ is an isomorphism of the algebra onto matrices of its own size.

An array here is the matrix of a $\mathbb{C}$-linear operator of $\mathbb{B}$ read in a frame: the operator is the object, the array one display of it. The elementary operators are the multiplications $L_{\tilde Q}$, $R_{\tilde P,\Phi}$, and their product is the two-sided operator $L_{\tilde Q}R_{\tilde P,\Phi}(X)=\tilde Q X\tilde P_{\Phi}$, whose matrix in a frame is the product $\mathsf{M}_{4L}(\tilde Q)\mathsf{M}_{4R}(\tilde P_{\Phi})$.

The pair $(\imath,\jmath)$ names the basis two-sided operator $e_{\imath}[\,]e_{\jmath}$, $X\mapsto e_{\imath}Xe_{\jmath}$, whose matrix is $L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}$ or $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$. The sixteen basis operators are linearly independent and span the ambient $M_4(\mathbb{C})$ of complex dimension sixteen; every operator of $\mathbb{B}$ is a complex combination of them, and the sixteen coefficients are its coordinates. Those coefficients are an outer product,

$$
L_{\tilde Q}R_{\tilde P,\Phi}=\sum_{\imath,\jmath}Q_{\imath}P_{\jmath}\,L_{e_{\imath}}R_{e_{\jmath}},\qquad c\bigl(L_{\tilde Q}R_{\tilde P,\Phi}\bigr)=QP^{\mathsf T},
$$

so the coefficient array has rank one and length $\ell(T)=\operatorname{rank}c(T)=1$; a general operator has $1\le\ell\le4$; a sum of two products is one product exactly when the two outer products add to a rank-one array; and the coefficient space is the enveloping algebra $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{opp}}$. The subscript $L$ or $R$ names the action (left or right multiplication), not a tensor slot: in the Peirce frame the left copy happens to be the second tensor factor, and another frame exchanges the slots without exchanging the actions.

The sixteen axis-free products are real signed permutation matrices: four entries $\pm1$, one in each row and each column, determinant $1$, Hilbert–Schmidt norm two, mutually orthogonal. Their entries are the structure constants themselves, so the product table of the algebra and the multiplication of the arrays are one table.

**The two orderings of the mixed units.** This frame prints them as $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x\pm\vec e_y)$ with the $+$ member the creator. The family's representative, in a body that writes the state's own axis, is $\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec u_{\mathrm r1}\mp\vec u_{\mathrm r2})$ with the $+$ member the annihilator: the $\pm$ orders are opposite and the two prints are the same pair, at $\vec u_{\mathrm r}=\vec e_z$, $\vec u_{\mathrm r1}=\vec e_x$, $\vec u_{\mathrm r2}=\vec e_y$.

### 4. The switch between the two frames is one matrix and its inverse

The columns of the change matrix are the frame vectors' coordinates in the coefficient basis — $\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}$, $\vec\Pi_{\mathrm{nil},+-}$, $\tilde\Pi_{\mathrm{id},--}$ in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$:

$$
C_{\Pi}=\tfrac12\begin{pmatrix}1&0&0&1\\0&i&i&0\\0&1&-1&0\\i&0&0&-i\end{pmatrix},\qquad
L_{\mathrm{axf}}(\tilde Q)=C_{\Pi}L_{\mathrm{pau}}(\tilde Q)C_{\Pi}^{-1},\qquad
R_{\mathrm{axf}}(\tilde Q)=C_{\Pi}R_{\mathrm{pau}}(\tilde Q)C_{\Pi}^{-1},
$$

and inversely $L_{\mathrm{pau}}=C_{\Pi}^{-1}L_{\mathrm{axf}}C_{\Pi}$, likewise for $R$. The reason is one line: the $\jmath$-th column of a regular matrix is the coordinate column of a product, and a change of basis rewrites every coordinate column by the same matrix, so neither side changes and both displays change by the same conjugation. The inverse is

$$
C_{\Pi}^{-1}=\begin{pmatrix}1&0&0&-i\\0&-i&1&0\\0&-i&-1&0\\1&0&0&i\end{pmatrix}=2C_{\Pi}^{\dagger},
$$

so $C_{\Pi}^{\dagger}C_{\Pi}=\tfrac12\mathrm{I}_4$ and the change is a scaled unitary, not a unitary; its determinant is $-\tfrac14$, because the frame vectors are not normalised to modulus one and no normalisation is imposed — the frame is the Peirce basis, not an orthonormal basis.

### 5. The $2\times2$ isomorphism: forced, frame-free, and the source of trace and determinant

$\mathsf{M}_2$ is $\mathbb{C}$-linear, multiplicative and bijective, and it is the reading every numerical check in the corpus is performed with. The images of the invertibles are fixed once, because every article depends on their agreeing:

$$
\mathsf{M}_2(e_t)=I_2,\quad
\mathsf{M}_2(\vec e_x)=\begin{pmatrix}0&-i\\-i&0\end{pmatrix}=-i\sigma_1,\quad
\mathsf{M}_2(\vec e_y)=\begin{pmatrix}0&-1\\1&0\end{pmatrix}=-i\sigma_2,\quad
\mathsf{M}_2(\vec e_z)=\begin{pmatrix}-i&0\\0&i\end{pmatrix}=-i\sigma_3,
$$

with $\mathsf{M}_2(i)=iI_2$ and $\mathsf{M}_2(i\vec e_{\imath})=i\,\mathsf{M}_2(\vec e_{\imath})$ by $\mathbb{C}$-linearity, so a general element reads

$$
\mathsf{M}_2(\tilde Q)=\begin{pmatrix}Q_t-iQ_z&-iQ_x-Q_y\\-iQ_x+Q_y&Q_t+iQ_z\end{pmatrix}.
$$

The assignment is forced, not chosen: $\vec e_{\imath}^{2}=-e_t$ requires the factor $i$, and $\vec e_x\vec e_y=\vec e_z$ fixes the sign, so neither the factor nor the sign could have been otherwise, and a reviewer must not "correct" it by making the three images real or by negating all three. No frame is needed: the four matrices are the images of the units, not entries read in a basis, and no Peirce family enters.

The trace is a cyclic functional ($\tau(xy)=\tau(yx)$) and the matrix trace is its standard carrier; in this presentation it is read on the image, $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t$ (an element is read in $\mathrm{Sc}$, and $2\,\mathrm{Sc}\,\tilde Q$ is the same number), with $2\langle\tilde Q_1,\tilde Q_2\rangle_{*}=2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=\operatorname{tr}\mathsf{M}_2(\tilde Q_1\tilde Q_2^{*})$. The determinant of the image is the biquaternion norm, $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, and it is multiplicative, which is what makes the matrix model compute every norm in the series. Never conjugate the matrix entries on their own: conjugating them is not the image of any involution, since it negates the images of $\vec e_x$ and $\vec e_z$ while leaving $\mathsf{M}_2(\vec e_y)$, which has real entries, untouched, and so destroys the sector dictionary; the four involutions are evaluated through the recorded matrix formulas. The realisation is a convention of presentation: the isomorphisms preserving the subspace dictionary are the $\mathsf{M}_{2,\mathrm{S}}=S\mathsf{M}_2S^{-1}$ with $S$ $*$-unitary up to a nonzero complex scalar, and a translation mistake is repaired here, never by altering the biquaternion norm, the $ir'_t$ assignment or the sector split.

In the Pauli frame the left regular matrix is $I_2\otimes\mathsf{M}_2(\tilde Q)$ and the right one $\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2$ — the same block, transposed in the other slot — and in the axis-free frame $L_{\mathrm{axf}}(\tilde Q)=C_{\Pi}(I_2\otimes\mathsf{M}_2(\tilde Q))C_{\Pi}^{-1}$, so a change of frame conjugates the $4\times4$ displays and leaves the $2\times2$ display alone. From the block form, $\det L(\tilde Q)=\det\mathsf{M}_2(\tilde Q)^{2}=\langle\tilde Q\rangle_{\natural}^{2}$ and $\operatorname{tr}L(\tilde Q)=2\operatorname{tr}\mathsf{M}_2(\tilde Q)=4Q_t$ in either frame: the operator's two invariants are the element's, counted twice. A product of algebras is read through $\mathsf{M}_2\otimes\mathsf{M}_2:\mathbb{B}\otimes\mathbb{B}\to M_4(\mathbb{C})$, with the trace factorising, $\operatorname{tr}\mathsf{M}_2(e_t)=2$ and $\operatorname{tr}\mathsf{M}_2(\vec e_{\imath})=0$, and an unsubscripted $\operatorname{tr}$ on $\mathbb{B}\otimes\mathbb{B}$ meaning the $4\times4$ image, on which $\operatorname{tr}(\mathsf{M}_2(e_t)\otimes\mathsf{M}_2(e_t))=4$.

### 6. The Clifford structure, and the legacy gamma arrays

The sixteen basis operators' complex span is all of $M_4(\mathbb{C})$, and they multiply by multiplying the left multipliers together and the right multipliers together,

$$
L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}\,L_{\mathrm{pau},e_\rho}R_{\mathrm{pau},e_\sigma}=L_{\mathrm{pau},e_{\imath}e_\rho}R_{\mathrm{pau},e_\sigma e_{\jmath}},
$$

so $e_{\imath}\otimes e_{\mathrm{opp},\jmath}\mapsto L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$ is an algebra isomorphism $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{opp}}\to M_4(\mathbb{C})\cong\mathrm{Cl}_{1,3}(\mathbb{C})$. The sixteen products of the five frame basis operators span over $\mathbb{R}$ the algebra $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$, of real dimension $16$, and the sixteen basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$, the opposite real form. The Clifford structure is a structure of the two-sided operators themselves, not an external tool; the Dirac, Weyl and Majorana matrices are three presentations of the same complex algebra, related by a change of frame, and a change of frame is a change of basis, not of object.

The five frame basis operators, in the order timelike, three spatial, chirality, are $iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}$, $iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$, $iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$, $iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$ and $-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}$. They satisfy

$$
\{iL_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}},iL_{\mathrm{pau},e_{\jmath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\jmath)}}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad (iL_{\mathrm{pau},\vec e_k}R_{\mathrm{pau},\vec e_y})^{2}=-I_4,
$$

with $\varepsilon=(1,-1,-1,-1)$ the plain weight and the sign carried inside the product, no index raised or lowered. The legacy gammas are these five written as arrays — $\gamma_0=iR_{\mathrm{pau},\vec e_x}$, $\gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$, $\gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$, $\gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$, $\gamma_5=-iR_{\mathrm{pau},\vec e_z}$ — satisfying $\gamma_0^{2}=I_4$, $\gamma_{\imath}^{2}=-I_4$ and $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$; the arrays carry no frame label, and in the Pauli form they read $\gamma_0=\sigma_1\otimes I_2$, $\gamma_{\imath}=i\sigma_2\otimes\sigma_{\imath}$, $\gamma_5=-\sigma_3\otimes I_2$, which is what a textbook prints. In the axis-free frame the same five are $i$ times real signed permutation matrices, and the conjugation by $C_{\Pi}$ carries the whole basis-operator algebra with it.

## Five-Sentence Summary

1. There are three matrix readings: the axis-free regular representation in the coefficient basis, the Pauli regular representation in the Peirce frame, and the $2\times2$ isomorphism $\mathsf{M}_2$, of which the first two display one operator in two bases and the third displays the algebra itself.
2. Matrices of operators live in the ambient $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$, spanned by sixteen basis operators $L_{e_{\imath}}R_{e_{\jmath}}$ whose coefficient array for a two-sided operator is the rank-one outer product $QP^{\mathsf T}$.
3. The two $4\times4$ frames are related by conjugation with $C_{\Pi}$ and $C_{\Pi}^{-1}=2C_{\Pi}^{\dagger}$, a scaled unitary of determinant $-\tfrac14$ because the Peirce frame is not orthonormal.
4. The $2\times2$ isomorphism is forced ($\vec e_{\imath}^{2}=-e_t$ needs the factor $i$, and $\vec e_x\vec e_y=\vec e_z$ fixes the sign), frame-free, has $\operatorname{tr}\mathsf{M}_2(\tilde Q)=2Q_t$ and $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, and gives the block of the $4\times4$ display with $\det L=\langle\tilde Q\rangle_{\natural}^{2}$ and $\operatorname{tr}L=4Q_t$.
5. The basis-operator algebra is $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{opp}}\cong M_4(\mathbb{C})\cong\mathrm{Cl}_{1,3}(\mathbb{C})$, the legacy gammas are its five frame operators written as arrays, and no sigma or gamma array is written in a body section.

## One-Sentence Version

Three readings of one algebra — axis-free and Pauli regular representations of the same operator in two bases, switched by $C_{\Pi}$, plus the frame-free $2\times2$ isomorphism that carries the trace $2Q_t$ and the determinant $\langle\tilde Q\rangle_{\natural}$ — with the sixteen basis operators spanning $M_4(\mathbb{C})$ and all Pauli and gamma arrays confined to legacy sections.

## What This Simplification Omits

- The full sixteen-array displays in both frames, the left and right families in detail, the stitch between them, and the Peirce-frame and Pauli-form tables.
- The $2\times2$ Pauli block decompositions, the complete array lists of the refusal article in the parent corpus, the Summary of Notation and the Further Reading.

Kept: the three-display, two-object distinction; the object table; the no-tilde and $M$-to-matrices rules; the Pauli-and-gamma prohibition with its test and replacement; isomorphism versus regular representation; the sixteen basis operators with the outer-product rank-one coefficient array and $\mathbb{B}\otimes\mathbb{B}_{\mathrm{opp}}$; the real signed permutation property; $C_{\Pi}$ with its inverse, scaled-unitarity and determinant $-\tfrac14$; the forced $2\times2$ images, never conjugating entries, the dictionary-preserving $S\mathsf{M}_2S^{-1}$; the trace and determinant identities with $4Q_t$ and $\langle\tilde Q\rangle_{\natural}^{2}$; and the Clifford isomorphism with the five frame operators, the anticommutator and the legacy gammas.

*The residual names printed above — the Peirce basis, the minimal left ideals, the bispinor and the $2+2$ — are a reading of these results in the older coordinates: they are an example of a basis and not part of the argument, and nothing above depends on them.*
