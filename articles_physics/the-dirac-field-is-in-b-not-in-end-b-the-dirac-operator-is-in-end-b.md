# __The Dirac Field Is in $\mathbb{B}$, Not in $\operatorname{End}(\mathbb{B})$; the Dirac Operator Is in $\operatorname{End}(\mathbb{B})$__

## Introduction

**The sentence.** The Dirac field is not in $\operatorname{End}(\mathbb{B})$; the Dirac operator is. The field is an element of $\mathbb{B}$, the bispinor closure; the Dirac operator $\mathcal{D}$ is an element of $\operatorname{End}(\mathbb{B})$, and so is its factorised companion, the gradient $L_{\tilde\nabla_\Phi}$; the $4\times4$ gamma matrices are the matrix of $\mathcal{D}$ read in a basis; the four-component column is the coordinate column of the biquaternion, not a column in a separate $\mathbb{C}^4$ that replaces $\mathbb{B}$; and the $4\times4$ is forced by the one-sidedness of the group action, not by the field's set being $\operatorname{End}(\mathbb{B})$.

**Why the sentence is needed.** Two sentences of the corpus, read quickly, say the opposite of each other. The first: the algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$, so a biquaternion is a $2\times2$ complex matrix, and a matrix is an operator. The second: the Dirac equation is written with four $4\times4$ matrices acting on a four-component column, and $M_4(\mathbb{C})=\operatorname{End}_{\mathbb{C}}(\mathbb{B})$. Put the two together without the levels and the conclusion writes itself: the Dirac field is a $4\times4$ matrix, the gamma matrices are the algebra, and the column is a copy of $\mathbb{C}^4$ that replaces $\mathbb{B}$. Every clause of that conclusion is false, and the correction is not a quibble: it decides what object a fermion is.

**The correction, in three statements.**

1. **The field is an element.** $\tilde\Xi\in\mathbb{B}$, four complex coefficients, eight real. The bispinor is the algebra itself read as a module, not a matrix that acts on the algebra.
2. **The operator is an element of the operator algebra.** Two operators appear, and both live in $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$, sixteen complex dimensions, thirty-two real. The *Dirac operator* $\mathcal{D}$ is the symbol of $i\gamma\!\cdot\!p$, the sum $\mathcal{D}=i p_0\,R_{\vec u_{\mathrm r1}}-\sum_{\imath} i p_{\imath}\,L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$ of one right multiplication and three two-sided ones; it lies in the sixteen-dimensional span $\{L_aR_b\}$, not in the four-dimensional left image. The *gradient* $L_{\tilde\nabla_\Phi}$ is a pure left multiplication, in the left image, with symbol $L_{\tilde P}$. Each has a $4\times4$ matrix in the algebra's own basis. Strictly the derivatives put both in $\operatorname{End}(\mathbb{B})\otimes\mathbb{C}[\partial]$; $\mathcal{D}$ and $L_{\tilde P}$ are their constant symbols. §*The Differential Operator and Its Symbol* separates operator from symbol, and §*The Gammas Are Not the Regular Map* separates $\mathcal{D}$ from $L_{\tilde\nabla_\Phi}$.
3. **The column is a display.** The four-component column is the coefficient vector of $\tilde\Xi$ in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$. It is $\mathbb{B}$ written as a column, not a second space.

**The one qualification, stated at the front.** The sentence "the $4\times4$ gamma matrices are the regular representation of the Dirac operator" is right in its load-bearing part and needs one refinement. The *size* $4$ is $\dim_{\mathbb{C}}\mathbb{B}$, and that is why both the field and the matrix carry it. But the gamma family is not the image of the left regular map $a\mapsto L_a$: pure left multiplications cannot satisfy the Clifford relations in the time direction, because $L_{e_t}=\mathrm{id}$ commutes with everything. The gammas are the $4\times4$ matrices of a different family, the two-sided frame basis operators $iL_{e_\mu}R_{\vec e_{\mathrm{spt}(\mu)}}$, which live in $\operatorname{End}(\mathbb{B})$ but not in its four-dimensional left-regular subspace. §*The Gammas Are Not the Regular Map* makes this exact and shows that it strengthens rather than weakens the thesis: the gammas are a basis of the operator algebra, and the Dirac operator is one element of that algebra written in that basis.

**What the article does not claim.** No new physics, no new prediction, no change of any equation. The physics articles already write the Dirac equation as a chiral pair on an element and already refuse the gamma display in their bodies. This article supplies the level bookkeeping that makes the refusal intelligible and that answers, in one place, the question "then where do the $4\times4$ matrices come from?"

**The plan.** §*Three Kinds of Object* fixes the vocabulary. §*The Field: The Bispinor Closure* places the field. §*The Operator: The Left Regular Map* places the operator and computes the dimensions of the left and right images. §*The $4\times4$ Is the Matrix of the Operator* writes the matrix and proves the representation identity. §*The Gammas Are Not the Regular Map* states the refinement and the Clifford computation. §*The Column Is the Algebra's Column* lists what a column carries that a bare $\mathbb{C}^4$ does not. §*Why the One-Sided Action Forces the Matrix* gives the rule that fixes the matrix size for Klein–Gordon, Weyl, Proca and Dirac. §*The Differential Operator and Its Symbol* separates the constant endomorphism from the differential operator. §*Objections* answers six. §*The Count That Settles It* is the arithmetic. §*Checks* prints the residuals.

---

## Three Kinds of Object

**The error is a confusion of kinds, and the cure is to name them.** A field theory has three kinds of object that a matrix display can merge: the value the field takes, the operator that acts on it, and the array that prints the operator. The corpus keeps them apart in its own sentences, and this section gives them names that the rest of the article uses. None of the three is a level of the ontology: that has two, the arena and the flat tangent copies, and all three objects here live at the second — the value is an element of the copy, the operator an endomorphism of it, and the display a basis of that endomorphism algebra.

| kind | the object | its set | $\dim_{\mathbb{R}}$ | $\dim_{\mathbb{C}}$ | what a matrix means here |
|---|---|---|---|---|---|
| value | the field $\tilde\Xi$ | $\mathbb{B}$ | $8$ | $4$ | the coefficient column, once a basis is chosen |
| operator | $\mathcal{D}$, the Dirac operator | $\operatorname{span}\{L_aR_b\}\subset\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | $32$ | $16$ | the gamma array that multiplies the column |
| operator | $L_{\tilde\nabla_\Phi}$, the gradient | $\mathbb{B}_L\subset\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | $8$ | $4$ | the array of the factorised free pair |
| display | the gamma matrices | four generators of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | $32$ | $16$ | the same array, printed entry by entry |

**The value is a $4$-column, each operator is a $4\times4$, and the reasons differ.** The value is four numbers, so its column has four entries. An operator acts on a four-dimensional space, so its matrix has four rows and four columns. The number $4$ appears in the value row and in both operator rows and it is the same number, $\dim_{\mathbb{C}}\mathbb{B}$; it is not the same object. A reader who sees "four components" and "four-by-four" and concludes "the field is a matrix" has added a row that is not in the table.

**The corpus says this once, in the free Dirac article, and the sentence is exact.** "A single element of $\mathbb{B}$ carries four complex numbers, which is the count the four-component column of the matrix formulation carries. The difference is not the count but the object: there the four numbers are entries of a column that a matrix multiplies, and here they are the coefficients of one element that the algebra multiplies." The rest of this article is the unpacking of that sentence at the operator level, where the matrix multiplies.

**The word *matrix* has two uses in the corpus and only one of them is the algebra.** A biquaternion is a $2\times2$ complex matrix under the isomorphism $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$. That is the element *as* a matrix: the algebra's own size, two by two, and the multiplication is matrix multiplication. A Dirac gamma is a $4\times4$ matrix of an operator *on* the algebra: four by four, and the multiplication is composition of maps. The two displays are different sizes because they answer different questions, and the numeral $2$ of the first is not a small version of the numeral $4$ of the second.

---

## The Field: The Bispinor Closure

**The field is a general element.** The free Dirac field of the corpus is $\tilde\Xi\in\mathbb{B}$, with no constraint beyond the equation it satisfies. In the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ it reads

$$
\tilde\Xi=\Xi_t\,e_t+\Xi_x\,\vec e_x+\Xi_y\,\vec e_y+\Xi_z\,\vec e_z,\qquad \Xi_\mu\in\mathbb{C},
$$

four complex coefficients, eight real parameters. Nothing in the object is a column; the column appears when the four coefficients are listed in order.

**The coefficients are complex in every basis, and the reality is a sector read in one.** Eight real parameters is the count in *any* $\mathbb{C}$-basis of $\mathbb{B}$, this one included, because the four coefficients are four complex numbers. If the field is restricted to the Hermitian sector $\mathbb{B}_\Psi$ — a restriction the massive equation does not obey, since the right multipliers of $\mathcal{D}$ are anti-Hermitian and carry a Hermitian $\tilde\Xi$ to an element that is neither Hermitian nor anti-Hermitian — then the same element has four *real* coefficients, but only in a basis whose four elements are all Hermitian, $e_t,i\vec e_x,i\vec e_y,i\vec e_z$. In the unit basis above, an element of $\mathbb{B}_\Psi$ has $\Xi_t$ real and $\Xi_x,\Xi_y,\Xi_z$ purely imaginary, so the sentence "the coordinates are real" is a statement about the pair (sector, basis) and not about the field.

**Why the whole algebra and not one ideal.** A Weyl field takes values in one minimal left ideal, $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$, of complex dimension two. A Dirac field takes values in the whole algebra, and the reason is the mass. On an ideal the algebra's norm vanishes — every element of a minimal left ideal is a zero divisor, $N(\tilde\Xi_+)=0$ — so a single ideal cannot carry a mass term; the mass pairs the two ideals,

$$
N(\tilde\Xi_++\tilde\Xi_-)=2B(\tilde\Xi_+,\tilde\Xi_-),
$$

and the smallest value space on which that pairing exists is $S_+\oplus S_-=\mathbb{B}$. The bispinor is therefore not a decoration of the spinor: it is the smallest carrier of a mass, and the corpus's *The Spin-Half Spaces* derives it that way.

**The two readings of the same set.** $\mathbb{B}$ is, at once, an algebra, a left module over itself, and a complex vector space of dimension four. The field uses the second and the third: the module structure is what the operator acts on, and the vector-space structure is what the coefficient column counts. It does not use the first as a field property: the field is not multiplied by itself, and no statement about a fermion is a statement about $\tilde\Xi^2$.

| reading | what it supplies to the field | used by |
|---|---|---|
| algebra | the product, the conjugations, the norm, the ideals | the mass, the bilinears, the chirality operator |
| left regular module | the carrier of $L_a$ and of $L_{\tilde\nabla_\Phi}$, and of every $R_b$ | both operators |
| complex vector space | four coordinates | the column, the dimension count |

**The field's dimension is the closure's, and the closure is under the Lorentz group.** $\dim_{\mathbb{C}}\mathbb{B}=4$. The two ideals are each complex two, and the splitting $\mathbb{B}=S_+\oplus S_-$ is the chiral splitting. A count that reports the Dirac field as two complex components has counted one ideal and not the bispinor; a count that reports it as eight real components has counted the real algebra and not the complex module. Both counts are in the corpus's tables and they agree, because the closure of the plane is $S_+$ at the first step and $\mathbb{B}$ at the second.

**The field is not a state.** The field is a value at an event; a state is a functional on the algebra of observables, and the corpus keeps the two apart in *From a Hermitian Element to a Measurement*. The Dirac field being an element of $\mathbb{B}$ does not make it an observable, and the fact that a biquaternion can be a density matrix in another context is a statement about a different space with a different action.

---

## The Operator: The Left Regular Map

**The ambient algebra.** $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ is the algebra of all $\mathbb{C}$-linear maps $\mathbb{B}\to\mathbb{B}$. Since $\dim_{\mathbb{C}}\mathbb{B}=4$, it is $M_4(\mathbb{C})$, of complex dimension sixteen and real dimension thirty-two. It is the space of operators, and it is not a space of field values. The corpus's spin-content article states the boundary in the same words: the ambient operator algebra is never the algebra of a field.

**The left regular map.** For $a\in\mathbb{B}$, $L_a$ is the map $X\mapsto aX$. It is $\mathbb{C}$-linear, so $L_a\in\operatorname{End}_{\mathbb{C}}(\mathbb{B})$, and the map

$$
\rho:\mathbb{B}\longrightarrow\operatorname{End}_{\mathbb{C}}(\mathbb{B}),\qquad \rho(a)=L_a
$$

is an injective algebra homomorphism: $\rho(ab)=\rho(a)\rho(b)$ because multiplication in $\mathbb{B}$ is associative, and $\rho$ is injective because $\mathbb{B}$ has a unit, $L_a=\mathrm{id}$ only if $a=e_t$. This is the regular representation, and its image is a four-complex-dimensional subspace of the sixteen-complex-dimensional ambient.

**The right regular map and the double centraliser.** For $b\in\mathbb{B}$, $R_b$ is $X\mapsto Xb$. It is also $\mathbb{C}$-linear and injective, and its image is another four-dimensional subspace. The two images are not disjoint: they meet in the scalars,

$$
\mathbb{B}_L\cap\mathbb{B}_R=\mathbb{C}e_t ,
$$

of complex dimension one, because $L_a=R_b$ forces $a=b$ and then $a$ central. Their sum has dimension $4+4-1=7$, and it is not the whole ambient. The whole ambient is reached only by products: the sixteen operators $L_{e_a}R_{e_b}$ are linearly independent and span $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$.

| subspace of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | definition | $\dim_{\mathbb{C}}$ | $\dim_{\mathbb{R}}$ |
|---|---|---|---|
| left image $\mathbb{B}_L$ | $\{L_a\}$ | $4$ | $8$ |
| right image $\mathbb{B}_R$ | $\{R_b\}$ | $4$ | $8$ |
| intersection | $\mathbb{C}e_t$ | $1$ | $2$ |
| sum | $\mathbb{B}_L+\mathbb{B}_R$ | $7$ | $14$ |
| products | $\operatorname{span}\{L_aR_b\}$ | $16$ | $32$ |

**The corpus's module-theoretic form of the same statement.** The modules article writes $\operatorname{End}_{\mathbb{B}}(\mathbb{B}_{\mathbb{B}})\cong\mathbb{B}$ and $\operatorname{End}_{\mathbb{B}\text{-}\mathbb{B}}(\mathbb{B})\cong\mathbb{C}e_t$. The first says that the endomorphisms of the left regular module are the left multiplications; the second says that the endomorphisms of the bimodule are the scalars. Read in operators, the first is the statement that $\rho$ is onto its image and the second is the statement that the intersection above is one-dimensional. The same two facts, stated once as modules and once as operators.

**The double centraliser, computed.** The commutant of $\mathbb{B}_L$ is exactly $\mathbb{B}_R$, and its dimension is four. This is the strongest single check that the left image is the right size: if $\rho$ were onto, the commutant would be the scalars; if the image were smaller, the commutant would be larger. It is four, which is the dimension of the algebra, and it is the right image.

**The operator is not a field value, but it is an element of the algebra.** $L_a$ is determined by $a$, so the four-dimensional left image is a copy of $\mathbb{B}$ inside the sixteen-dimensional ambient. This is the precise sense in which *the algebra is the algebra of operators*: the algebra is the algebra of *left multiplication* operators, a four-dimensional subspace of the full operator algebra, not the full operator algebra. The distinction costs one sentence and saves the whole level bookkeeping.

**One warning about the word "the".** This section has computed the left regular image, and it is the carrier of the gradient $L_{\tilde\nabla_\Phi}$. The Dirac operator $\mathcal{D}$ is *not* in this image: it needs the right multiplications, so it lives in the sixteen-dimensional $\operatorname{span}\{L_aR_b\}$ of the table above. Both are operators in $\operatorname{End}(\mathbb{B})$, which is all the thesis needs; the next section shows why the gammas that display $\mathcal{D}$ cannot be left multiplications, and §*The Differential Operator and Its Symbol* fixes the notation.

---

## The $4\times4$ Is the Matrix of the Operator

**The matrix is the operator in a basis.** Fix the coefficient basis $e_0=e_t$, $e_1=\vec e_x$, $e_2=\vec e_y$, $e_3=\vec e_z$. Every $X\in\mathbb{B}$ is $\sum_j X_j e_j$, and the coefficient vector $\xi(X)=(X_0,X_1,X_2,X_3)^{\mathsf T}\in\mathbb{C}^4$ is a bijection. Left multiplication by $a$ is a linear map on that vector, so there is a unique $4\times4$ complex matrix $M(a)$ with

$$
\xi(aX)=M(a)\,\xi(X)\qquad\text{for every }X\in\mathbb{B}.
$$

The entries of $M(a)$ are the structure constants of the algebra contracted with $a$: the $j$-th column is the coefficient vector of $ae_j$. The map $a\mapsto M(a)$ is itself a representation, $M(ab)=M(a)M(b)$, and it is faithful. It is $\rho$ composed with the coordinate isomorphism, and the matrix is the operator.

**The size is $\dim_{\mathbb{C}}\mathbb{B}$, and nothing else.** The matrix has four rows because the carrier has four coordinates; it has four columns for the same reason. The numeral is not the number of gamma matrices, not the number of spin states, and not the size of any external space. It is the dimension of the space on which the left multiplication acts, which is the algebra.

**The regular representation is two copies of the defining one.** In the ideal basis $\mathbb{B}=S_+\oplus S_-$ the matrix of $L_a$ is block diagonal, and each $2\times2$ block is the image of $a$ under $\mathbb{B}\cong M_2(\mathbb{C})$, up to the choice of basis inside each summand:

$$
M(a)\ \sim\ \begin{pmatrix} A(a)&0\\ 0&A(a)\end{pmatrix},\qquad A(a)=\mathsf{M}_2(a).
$$

The eigenvalues of $M(a)$ are the eigenvalues of $A(a)$, each twice; the determinant is $\det(A)^2$; the trace is $2\operatorname{tr}A$. A direct computation in an arbitrary basis adapted to the splitting returns off-diagonal blocks of size $10^{-16}$ and two blocks with the spectrum of $A(a)$, which is the content of the similarity above; the blocks are literally equal only when the two coordinate maps are matched, and that matching is a choice of basis inside each summand. This is the precise content of "the four dimensions carry $V_{1/2}\oplus V_{1/2}$" in the spin-content article, and it is the reason the Dirac $4\times4$ contains the Weyl $2\times2$ twice. It also says what the chiral basis does and does not do: the splitting into two ideals is a splitting of the *matrix* into two identical blocks, and the off-diagonal blocks appear only when the basis mixes the ideals.

**The identity that makes the column work.** $M(a)M(b)=M(ab)$ and $M(a)\xi(X)=\xi(aX)$ are the two halves of one statement: the column with matrix multiplication reproduces the algebra with its product. A reader who keeps only the column and the matrices has kept an algebra *representation*; a reader who keeps the algebra has kept the algebra itself, and the representation is derivable from it. This is the sense in which the column does not replace $\mathbb{B}$: it is $\mathbb{B}$ in coordinates.

**A first table of the numerals.**

| the object | the numeral | what it counts |
|---|---|---|
| the field $\tilde\Xi$ | $4$ | complex coefficients of one element |
| the field $\tilde\Xi$ | $8$ | real parameters of the same element |
| the operator $L_a$ | $4\times4$ | the carrier's complex dimension |
| the operator algebra | $16$ | complex dimension of $\operatorname{End}(\mathbb{B})$ |
| the left image | $4$ | complex dimension of the left multiplications |

---

## The Gammas Are Not the Regular Map

**The corpus's dictionary.** The gamma matrices enter the corpus as five basis operators, not as five arrays:

$$
\gamma_{\mu}\ \mapsto\ i\,L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}},\qquad
\gamma_5\ \mapsto\ -i\,R_{\vec e_z},\qquad
\mathrm{spt}(t)=x,\quad \mathrm{spt}(k)=y\ \ (k=x,y,z).
$$

The map is stated once in *Matrix Representations Conventions* and the physics bodies use the right-hand side. Each gamma is a left multiplication composed with a right multiplication by a spatial unit, and the right multiplier is what supplies the weight: $(iL_{e_\mu}R_{\mathrm{spt}(\mu)})^2=-(e_\mu^2)(\vec e_{\mathrm{spt}(\mu)}^2)=\varepsilon_\mu I$, because the time unit squares to $+1$ and the spatial one to $-1$.

**The gammas are not left multiplications, and the computation that shows it is one line.** Suppose one tried $\gamma_\mu=L_{e_\mu}$. The squares are right, because $L_{e_\mu}^2=L_{e_\mu^2}$ and $e_\mu^2=\varepsilon_\mu$. The cross terms are not:

$$
\{L_{e_t},L_{e_x}\}=L_{e_te_x+e_xe_t}=2L_{e_x}\neq 0,
$$

of Frobenius norm four, while the Clifford relation demands zero. The failure is structural and not a convention: $L_{e_t}$ is the identity operator, and the identity anticommutes with nothing. No choice of signs repairs it. The two-sided form repairs it because the right multipliers anticommute with each other where the left ones commute.

**So the gammas are the matrices of the frame basis operators.** With the dictionary above and the same basis, the computation is exact:

$$
\{\gamma_\mu,\gamma_\nu\}=2\eta_{\mu\nu}I_4,\qquad \eta=\operatorname{diag}(1,-1,-1,-1),
$$

with residual zero on all sixteen pairs; $\gamma_5^2=I_4$ and $\{\gamma_5,\gamma_\mu\}=0$; $\gamma_0\gamma_1\gamma_2\gamma_3=-i\gamma_5$; $\operatorname{tr}\gamma_\mu=0$ and $\operatorname{tr}\gamma_\mu\gamma_\nu=4\eta_{\mu\nu}$. The four gammas generate the whole sixteen-dimensional algebra, not a four-dimensional part of it, and the product of all four is a multiple of the chirality operator, so it introduces nothing beyond $\gamma_5$ and the identity.

**What this does to the sentence.** The sentence to keep is: *the $4\times4$ is the matrix of an operator on $\mathbb{B}$, and the $4$ is $\dim_{\mathbb{C}}\mathbb{B}$*. The clause to refine is: *the gamma family is the regular representation of the Dirac operator*. Precisely:

- The Dirac operator is $\mathcal{D}=i p_0\,R_{\vec u_{\mathrm r1}}-\sum_{\imath} i p_{\imath}\,L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$, the symbol of $i\gamma\!\cdot\!p$; it lies in $\operatorname{span}\{L_aR_b\}$ and not in the left image, and its $4\times4$ matrix is the gamma display.
- The gradient $L_{\tilde\nabla_\Phi}$ is a *different* operator: a pure left multiplication, in the left image, and its $4\times4$ matrix is the block-diagonal one of the factorised free pair, not the gamma display.
- The gamma matrices are the matrices of a four-element subset of $\operatorname{End}(\mathbb{B})$ that generates the whole algebra. They are not in the left image; each of them is off it by a right multiplication, and the distance is computable: the residual of the best left-multiplication approximation to $\gamma_t$ is $2$ in Frobenius norm.
- Both statements are statements about the same sixteen-dimensional ambient and the same four-dimensional carrier, which is why both say $4\times4$. The regular *map* is smaller than the gammas; the *space* the matrices act on is the same.

**How the two displays are related.** The relation is a change of the column's basis *inside each $2\times2$ block*, and it is visible in the ideal basis. There the matrix of the gradient's symbol, $M(L_{\tilde P})$, is block diagonal, with the same $2\times2$ matrix on each ideal, while the matrix of the Dirac symbol $\mathcal{D}=\gamma\cdot p$ is purely off-diagonal, with one $2\times2$ block per off-diagonal corner. The matrix $i\gamma\cdot p-m$ and the chiral pair's matrix are the same matrix up to a change of basis inside each $2\times2$ block; the right multipliers of the gamma dictionary are that change, and they move the two diagonal blocks into the two off-diagonal corners while leaving the mass on the diagonal, which is exactly the block shape

$$
\begin{pmatrix}-m&L_{\tilde P}\\ L_{\tilde P^{\natural}}&-m\end{pmatrix}
$$

of the chiral gamma equation. The computation in §*Checks* confirms the shapes: $\gamma_\mu$ has zero diagonal blocks and nonzero off-diagonal blocks in the ideal basis, $\gamma_5$ is diagonal there, and $M(a)$ is block diagonal with the spectrum of $A(a)$ doubled. What differs between the two formulations is not the space but which operator is written: $\mathcal{D}$ in the gamma form, $L_{\tilde\nabla_\Phi}$ in the factorised free pair. The price of the free pair is the one the corpus records in *The Dirac Transition*: on the whole algebra it has twice the solutions of the gamma equation, and it reproduces the gamma equation's solution space only when the field is confined to an ideal.

**A sentence for the body of an article.** "The gammas are the $4\times4$ matrices of the frame basis operators; the Dirac operator is the two-sided contraction $\mathcal{D}=i p_0R_{\vec u_{\mathrm r1}}-\sum_{\imath} ip_{\imath} L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$ of them with the momentum; the gradient $L_{\tilde\nabla_\Phi}$ is left multiplication; all three act on the same four-dimensional carrier, which is the algebra." That sentence is true, short, and contains no array.

---

## The Column Is the Algebra's Column

**What the column is.** Choose the basis, list the coefficients, get a column. The operation is a coordinate map, and it is a bijection. The question is what the column *carries*: a bare $\mathbb{C}^4$ carries linear structure only, and the algebra's column carries the algebra's structure with it.

| structure | on $\mathbb{B}$ | on the column | on a bare $\mathbb{C}^4$ |
|---|---|---|---|
| addition, scaling | yes | entrywise | yes |
| product | $XY$ | $M(X)\,\xi(Y)$ | absent |
| unit | $e_t$ | $\xi(e_t)$ | absent |
| conjugation ${}^{*}$ | anti-automorphism | a matrix operation | absent |
| natural conjugation ${}^{\natural}$ | reverses the vector part | a matrix operation | absent |
| norm $N$ | quadratic form | $\xi^{\mathsf T}\mathcal N\,\xi$ | absent |
| operator chirality | $R_{\vec e_z}$ eigenspaces | $\gamma_5$ diagonal | absent |
| real structure | $\mathbb{B}_\Psi$ | a real four-dimensional subspace | absent |
| mass | central scalar | $mI_4$ | a number only |

**The column's product is the algebra's product.** The entry that matters is the product. Two columns multiply only through the matrix $M(X)$, and the matrix is determined by the element $X$. A reader who forgets the algebra keeps the matrices and loses the reason the matrices are those matrices; a reader who keeps the algebra can regenerate every matrix. The corpus's test applies: if a construction needs an object that the equation does not otherwise use, the object belongs to the display.

**The textbook labels are a basis change, not a different space.** The matrix literature labels the four entries by spin projection and by particle/antiparticle, or by value and by spin. The algebra labels them by the coordinate basis $t,x,y,z$. The two labellings are two bases of the same four-dimensional complex space, related by a fixed invertible matrix. The physics is in the product and in the action, not in the labels; a change of labels is a change of the display.

**The mass term is the simplest witness.** The mass is central, so it is $mI_4$ in the coordinate basis; the corpus calls it the one term with no side. Being a multiple of the identity, it is diagonal in every basis, and the off-diagonal corners of the chiral-pair matrix belong to the gradient, not to the mass. What the mass does is make the determinant non-trivial: at $m=0$ the two ideals decouple and the matrix carries no entry joining them, and at $m\neq0$ the pair is one massive system. A reader who takes "the mass couples the two ideals" as a statement about the block shape of an array has mistaken a statement about the equation for a statement about the display.

**The operator chirality is a right multiplication, and that is why the column shows it as a matrix.** $\gamma_5=-iR_{\vec e_z}$ acts on the right, so its matrix is diagonal in the ideal basis with the two signs. In the coordinate basis it is a different matrix, and the two are similar. The operator chirality is not an extra structure on the column; it is a multiplication by an element, and every multiplication by an element has a matrix.

---

## Why the One-Sided Action Forces the Matrix

**The rule.** The size of the matrix is the complex dimension of the carrier on which the group acts one-sidedly. That is the whole rule, and it produces the whole table.

| field | value space | the action | carrier of the action | $\dim_{\mathbb{C}}$ of the carrier | matrix | gammas? |
|---|---|---|---|---|---|---|
| Klein–Gordon | $\mathbb{B}_C=\mathbb{C}e_t$ | trivial | $\mathbb{B}_C$ | $1$ | $1\times1$ | no |
| Proca | $\mathbb{B}_{\Phi}$ | congruence, two-sided | $\mathbb{B}_{\Phi}$ | $4$ real, not a complex space | none needed | no |
| Weyl | $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}$ | left multiplication | $S_+$ | $2$ | $2\times2$ | Pauli |
| Dirac | $\mathbb{B}=S_+\oplus S_-$ | left multiplication (group); two-sided (equation) | $\mathbb{B}$ | $4$ | $4\times4$ | gamma |

**The scalar.** The Klein–Gordon field takes values in the centre, and the Lorentz group acts trivially on a scalar. A trivial action on a one-dimensional space is the $1\times1$ identity, and a $1\times1$ matrix is not a matrix in any useful sense. No gamma can appear, because there is no carrier to display.

**The vector.** The Proca field takes values in the material sector, and the group acts by congruence, $\tilde Q\mapsto\tilde U\tilde Q\tilde U^{*}$. That is a two-sided action on an element, and it needs no regular representation: the element transforms, and the display of the transformation is the pair of multipliers. The equation is second order in the gradient, so no square root of the wave operator is extracted, and no Clifford set is introduced. This is why Proca is a four-vector and not a spinor even though its value space has four real components, the same count as one ideal's two complex ones.

**The spinor.** The Weyl field takes values in an ideal, and the group acts by left multiplication, $\tilde\Xi\mapsto\tilde U\tilde\Xi$. A one-sided action cannot be displayed as a transformation of the coefficients alone: the multiplier is an element of the algebra on the left, and its action on the four coefficients is a matrix. On the ideal the matrix is $2\times2$, which is the Pauli display. On the whole algebra it is $4\times4$, which is the gamma display. The step from the first to the second is the step from one ideal to the sum of two, and it is forced by the mass.

**So the matrix is forced by two things, and neither is "the field is an operator".** The first is the one-sidedness of the action: a two-sided action has no regular representation to display. The second is the first-order form: a second-order equation needs no square root and therefore no Clifford set. The Dirac field has both properties, and that is why it alone carries the $4\times4$ gammas among the three free fields. The field's *set* being $\mathbb{B}$ is not the reason; the field could be an element of a two-dimensional ideal and still need a $2\times2$ matrix. The reason is the carrier of the action and the order of the equation.

**A corollary that the corpus uses.** If the field is confined to an ideal, the matrix drops to $2\times2$ and the gamma display reduces to the Pauli display. The reduction is not a truncation of the physics: it is the statement that a massless field needs one ideal, and the mass is what forces the second. The pattern $2\times2$ inside $4\times4$ is visible in the block structure of $M(a)$ and it is the same pattern in the fields.

---

## The Differential Operator and Its Symbol

**One honest qualification.** Neither operator is a constant element of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$. Both carry derivative coefficients and map $\mathbb{B}$-valued functions to $\mathbb{B}$-valued functions, so both live in $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\otimes_{\mathbb{C}}\mathbb{C}[\partial]$, of infinite dimension over $\mathbb{C}$ if the derivatives are unrestricted. The constant endomorphism is the *symbol*: at fixed momentum $p$ the leading part is an element of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$. For the gradient it is $L_{\tilde P}$, with $\tilde P$ the four-momentum element, in the left image; for the Dirac operator it is $\mathcal{D}=i p_0\,R_{\vec u_{\mathrm r1}}-\sum_{\imath} i p_{\imath}\,L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$, in $\operatorname{span}\{L_aR_b\}$ and off the left image.

| object | where it lives | dimension | what it is |
|---|---|---|---|
| $L_{\tilde\nabla_\Phi}$ | $\operatorname{End}(\mathbb{B})\otimes\mathbb{C}[\partial]$ | infinite | the gradient differential operator |
| $\mathcal{D}$ (differential) | $\operatorname{End}(\mathbb{B})\otimes\mathbb{C}[\partial]$ | infinite | the Dirac differential operator |
| $L_{\tilde P}$ | $\mathbb{B}_L\subset\operatorname{End}(\mathbb{B})$ | $4$ complex | the gradient's symbol at momentum $p$ |
| $\mathcal{D}$ (symbol) | $\operatorname{span}\{L_aR_b\}\subset\operatorname{End}(\mathbb{B})$ | one of $16$ complex | the Dirac symbol, the gamma contraction |
| the matrix $M(\mathcal{D})$ | $M_4(\mathbb{C})$ | $4\times4$ | the symbol as an array |

**Why the distinction matters, and why it does not weaken the thesis.** The thesis is about which object is the field and which is the operator, and the symbol is an operator in the same sense as the differential operator: both act on the field, both are elements of the operator algebra once the momentum is fixed, and neither is a field. The distinction matters only for a claim of the form "the Dirac operator *is* an element of $\mathbb{B}$", which would be false for the differential operator and true only for its symbol. The corpus's own writing is careful here: the momentum contraction is called a two-sided operator, and the gradient is an element with derivative coefficients. In the notation of this article the momentum contraction is $\mathcal{D}$ and the gradient is $L_{\tilde\nabla_\Phi}$; they are different operators, and only the first is the Dirac operator.

**The on-shell test.** The chiral pair in matrix form, in the ideal basis, is

$$
\begin{pmatrix}-m&L_{\tilde P}\\ L_{\tilde P^{\natural}}&-m\end{pmatrix}
\begin{pmatrix}\tilde\Xi_L\\ \tilde\Xi_R\end{pmatrix}=0,
$$

and its determinant is $\det(m^2-L_{\tilde P}L_{\tilde P^{\natural}})=(p^2-m^2)^2$, because $L_{\tilde P}L_{\tilde P^{\natural}}=L_{\tilde P\tilde P^{\natural}}=p^2I$. On shell the matrix has rank two and kernel of complex dimension two, which is the two spin states of a Dirac fermion at fixed momentum. The same count comes out of the $4\times4$ gamma equation, as it must, because the two displays are the same operator. This is the corpus's *value* pair — one element, two values, coupled by the mass — and not the factorised free pair of §*The Gammas Are Not the Regular Map*; that pair is the Klein–Gordon equation on the whole algebra and doubles the count, which is the price the corpus records.

**The mass shell is where the two kinds meet.** The determinant is a statement about the matrix, the kernel is a statement about the field, and the equality of the two counts is the statement that the matrix is the operator of the field. Nothing in the passage needs a separate $\mathbb{C}^4$.

---

## Objections

**1. "The field has four components, so it is a column in $\mathbb{C}^4$."** The field has four *coefficients* in a chosen basis. A coefficient list is a column, and a column is a display of an element. The space is $\mathbb{B}$; the column is $\mathbb{B}$ in coordinates. The test is the product: a bare $\mathbb{C}^4$ has no product, and every mass term, every bilinear and every value statement uses the product.

**2. "The operator is $4\times4$, so the field must be $4\times4$ too."** The operator is $4\times4$ because it acts on a four-dimensional space. The field is an element of that space, so it is a vector of that dimension, not a matrix. The confusion is between the dimension of the carrier and the dimension of its endomorphism algebra; they are $4$ and $16$.

**3. "But a biquaternion is a $2\times2$ matrix, so the algebra already consists of operators."** It does, under the isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$: the element *is* a matrix of the algebra's own size. That is a different statement from "the element is an operator on the algebra". The first is the algebra's multiplication table read as matrix multiplication; the second is the regular representation. The numeral $2$ belongs to the first and the numeral $4$ to the second.

**4. "The gammas are the algebra, so the algebra is $M_4(\mathbb{C})$."** The gammas are four generators of $\operatorname{End}(\mathbb{B})$, and $\operatorname{End}(\mathbb{B})\cong M_4(\mathbb{C})$. The algebra $\mathbb{B}$ is $M_2(\mathbb{C})$. The two algebras have different dimensions and different roles: $\mathbb{B}$ holds the values, $\operatorname{End}(\mathbb{B})$ holds the operators. The error is to identify the algebra of values with the algebra of operators because both are matrix algebras.

**5. "Then why does Dirac need gammas and Klein–Gordon does not, if both are biquaternions?"** Because the gamma display is a display of a one-sided action on a four-dimensional carrier, and the Klein–Gordon field has a trivial action on a one-dimensional carrier. The biquaternion-valuedness of the field is not the relevant property in either case; the carrier and the order of the equation are.

**6. "If the gamma family is not the regular map, is the sentence wrong?"** The sentence's load-bearing part is right: the $4\times4$ is the matrix of an operator on $\mathbb{B}$, and the $4$ is $\dim_{\mathbb{C}}\mathbb{B}$. The refinement is that the gammas are the matrices of a generating set of the full operator algebra, not of the four-dimensional left image. The refinement strengthens the thesis, because it shows that the gammas belong to the operator level and not to the field level: they are operators *on* $\mathbb{B}$ that are not even elements of $\mathbb{B}$'s left-regular copy.

---

## The Count That Settles It

**The arithmetic of the four numbers.** Every number below appears in the article or in the corpus's tables, and the table says what each one counts.

| number | where it appears | what it counts | real or complex |
|---|---|---|---|
| $2$ | $\mathbb{B}\cong M_2(\mathbb{C})$ | the algebra's own matrix size | complex |
| $4$ | the field's coefficients | $\dim_{\mathbb{C}}\mathbb{B}$ | complex |
| $4$ | the operator's matrix | the carrier's dimension | complex |
| $8$ | the field's parameters | $\dim_{\mathbb{R}}\mathbb{B}$ | real |
| $16$ | $\operatorname{End}(\mathbb{B})$ | $\dim_{\mathbb{C}}M_4(\mathbb{C})$ | complex |
| $32$ | $\operatorname{End}(\mathbb{B})$ | $\dim_{\mathbb{R}}M_4(\mathbb{C})$ | real |
| $4$ | $\mathbb{B}_L$, $\mathbb{B}_R$ | the left and right images | complex |
| $7$ | $\mathbb{B}_L+\mathbb{B}_R$ | the two-sided span | complex |
| $1$ | $\mathbb{B}_L\cap\mathbb{B}_R$ | the scalars | complex |

**The three sentences the table proves.** The field's $4$ and the operator's $4$ are the same number, because the operator acts on the field's space. The operator algebra's $16$ is the field's $4$ multiplied by itself, $4\times4=16$. The left image's $4$ is the field's $4$, because $L_a$ is determined by $a$: the algebra of left multiplications is a copy of the algebra of values. Nothing in the table is a coincidence of notation, and no entry requires a space outside $\mathbb{B}$.

**The check that would fail if the thesis were wrong.** If the field were in $\operatorname{End}(\mathbb{B})$, its dimension would be $16$ and the equation would be a $16$-component system; if the column were an independent $\mathbb{C}^4$, the product would be lost and the mass term could not be written as a central scalar; if the gammas were the regular map, the time gamma would commute rather than anticommute. Each of the three wrong readings has a computable consequence, and each consequence is absent.

---

## Checks

All computations were done in the coefficient basis over $\mathbb{C}$, with the units represented by $2\times2$ matrices, $e_t=I_2$, $\vec e_x=-i\sigma_x$, $\vec e_y=-i\sigma_y$, $\vec e_z=-i\sigma_z$, and left and right multiplication built as $4\times4$ matrices on the coefficient vector.

| check | result |
|---|---|
| $\xi(aX)=M(a)\xi(X)$ for random $a,X$ | exact |
| $\xi(Xb)=R(b)\xi(X)$ for random $b,X$ | exact |
| linear independence of the four $M(e_\mu)$ | rank $4$ (faithful) |
| $\dim\operatorname{span}\{L_a\}$ | $4$ |
| $\dim\operatorname{span}\{R_b\}$ | $4$ |
| $\dim\operatorname{span}\{L_aR_b\}$ | $16$ |
| $\dim(\mathbb{B}_L\cap\mathbb{B}_R)$ | $1$, the scalars |
| commutant of $\mathbb{B}_L$ | $\mathbb{B}_R$; every element a right multiplication, residual $3\times10^{-16}$ |
| $\{L_{e_t},L_{e_x}\}$ (the Clifford cross term) | $2L_{e_x}$, Frobenius norm $4$, not zero |
| $\{L_{e_x},L_{e_y}\}$ | $0$ |
| $\{\gamma_\mu,\gamma_\nu\}-2\eta_{\mu\nu}I$ | $0$ on all sixteen pairs |
| $\gamma_5^2-I$ | $0$ |
| $\{\gamma_5,\gamma_\mu\}$ | $0$ |
| $\gamma_0\gamma_1\gamma_2\gamma_3$ | $-i\gamma_5$ |
| $\operatorname{tr}\gamma_\mu$, $\operatorname{tr}\gamma_\mu\gamma_\nu-4\eta_{\mu\nu}$ | $0$ |
| algebra generated by the four gammas | $16$ |
| algebra generated by the four $L_{e_\mu}$ | $4$ |
| residual of $\gamma_t$ in $\mathbb{B}_L$ | $2$ |
| residual of the Dirac symbol $\mathcal{D}$ in $\mathbb{B}_L$ | $\lVert\mathcal{D}\rVert$ (relative $1$; it is two-sided) |
| residual of $\mathcal{D}$ in $\operatorname{span}\{L_aR_b\}$ | $10^{-15}$ |
| $M(a)$ in the ideal basis | block diagonal, residual $10^{-16}$; the two blocks have the spectrum of $A(a)$; $\det M(a)=\det(A)^2$ |
| $\gamma_\mu$ in the ideal basis | diagonal blocks zero, off-diagonal nonzero |
| $\gamma_5$ in the ideal basis | diagonal, two signs |
| $\det(m^2-L_{\tilde P}L_{\tilde P^{\natural}})$ on shell | $0$; rank $2$; kernel dimension $2$ |

**The two rows that decide the article.** The algebra generated by the four gammas is sixteen-dimensional and the algebra generated by the four left multiplications is four-dimensional. The gammas and the left multiplications are not the same family, and only the second is the field's own action. The article's sentence is true at the level of the carrier and needs the refinement at the level of the operator family; the two rows are the whole of the refinement.

---

## Summary

**The field is an element of $\mathbb{B}$.** Four complex coefficients, eight real parameters, the bispinor closure. It is not a matrix, and it is not a column in an external space.

**The operator is an element of $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$.** The Dirac operator is $\mathcal{D}$, the two-sided symbol $i p_0\,R_{\vec u_{\mathrm r1}}-\sum_{\imath} i p_{\imath}\,L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$ of $i\gamma\!\cdot\!p$, an element of the sixteen-dimensional span $\{L_aR_b\}$ and not of the four-dimensional left image; its matrix in the algebra's basis is the $4\times4$ gamma display. The gradient $L_{\tilde\nabla_\Phi}$ — a pure left multiplication, with symbol $L_{\tilde P}$ in the left image — is the operator of the factorised free pair, a different operator on the same field.

**The column is the algebra in coordinates.** The four entries are the coefficients of one element; the matrix that multiplies them is the regular representation of the algebra; the product, the conjugations, the norm, the chirality operator and the mass all come from the algebra and are lost in a bare $\mathbb{C}^4$.

**The $4$ is forced by the one-sided action.** A one-sided action is displayed by the regular representation, whose matrix size is the complex dimension of the carrier. The scalar has a one-dimensional carrier and no gammas; the Weyl field has a two-dimensional carrier and Pauli matrices; the Dirac field has a four-dimensional carrier and gamma matrices. The Proca field has a two-sided action and needs none.

**The gammas are not the regular map.** They are the matrices of the frame basis operators $iL_{e_\mu}R_{\vec e_{\mathrm{spt}(\mu)}}$, which generate the whole operator algebra; the pure left multiplications fail the Clifford relation in the time direction. The refinement leaves the thesis intact and places the gammas where they belong: at the operator level.

---

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}$ | the biquaternion algebra, $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the coefficient basis; $e_t$ the unit, $\vec e_{\imath}^2=-e_t$ |
| $i$ | the central imaginary, $i^2=-e_t$, commuting with the units |
| $\tilde\Xi$ | the Dirac field, an element of $\mathbb{B}$ |
| $L_a$, $R_b$ | left and right multiplication by $a$, $b$ |
| $\mathbb{B}_L$, $\mathbb{B}_R$ | the images of $L$ and $R$ in $\operatorname{End}(\mathbb{B})$ |
| $\operatorname{End}_{\mathbb{C}}(\mathbb{B})$ | the operator algebra, $\cong M_4(\mathbb{C})$ |
| $M(a)$ | the $4\times4$ matrix of $L_a$ in the coefficient basis |
| $\xi(X)$ | the coefficient column of $X$ in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$ |
| $\mathsf{M}_2$ | the isomorphism $\mathbb{B}\to M_2(\mathbb{C})$, the element's own matrix |
| $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ | the idempotents $(e_t\pm i\vec e_z)/2$ |
| $S_\pm$ | the minimal left ideals $\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad \mathbb{B}\tilde\Pi_{\mathrm{id},--}$ |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | the material and informational sectors |
| $\mathcal{D}$ | the Dirac operator, the two-sided symbol $i p_0R_{\vec u_{\mathrm r1}}-\sum_{\imath} ip_{\imath} L_{\vec e_{\imath}}R_{\vec u_{\mathrm r2}}$; its matrix is the gamma display |
| $L_{\tilde\nabla_\Phi}$ | the gradient, a pure left multiplication; its symbol is $L_{\tilde P}$; the operator of the factorised free pair |
| $\gamma_\mu$, $\gamma_5$ | the legacy names of the frame basis operators and the chirality |
| $\mathsf{V}_{\mathrm{vol}}$ | the corpus's name for the chirality basis operator |
| $\mathbf{D}$ | the corpus's name for $iD\!\!\!/\,$ |
| $\eta_{\mu\nu}$ | $\operatorname{diag}(1,-1,-1,-1)$ |
| $\mathrm{spt}$ | the map $\mathrm{spt}(t)=x$ and $\mathrm{spt}(k)=y$ for $k\in\{x,y,z\}$ |
| $N$ | the quaternionic norm, $N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\tilde Q\tilde Q^{\natural}$ |
| $B$ | the polar form of $N$, $N(X+Y)-N(X)-N(Y)=2B(X,Y)$ |

---

## Further Reading

- [The Free Dirac Equation in Biquaternionic Form](the-free-dirac-equation-in-biquaternionic-form.html), for the chiral pair, the bispinor closure, and the sentence that the four coefficients are coefficients and not entries.
- [The Dirac Transition: From the Gamma Matrices to the Free Biquaternionic Equation](the-dirac-transition-from-the-gamma-matrices-to-the-free-biquaternionic-equation.html), for the step-by-step passage from the gamma display to the element equation, the value pair, and the solution count.
- [Matrix Representations Conventions](matrix-representations-conventions.html), §*The Rule on Pauli and Gamma Matrices*, §*The Switch Between the Two Frames* and §*The Sixteen Basis Operators in the Peirce Frame*, for the gamma dictionary and the two families of arrays.
- [The Regular Module in the Biquaternion Algebra](the-regular-module-in-the-biquaternion-algebra.html), for $\operatorname{End}_{\mathbb{B}}(\mathbb{B}_{\mathbb{B}})\cong\mathbb{B}$, the regular module, and the double centraliser.
- [The Spin Content of $M_4(\mathbb{C})$ Under Its Two $\mathrm{SU}(2)$ Copies and $\mathrm{SU}(4)$](spin-content-of-m4c-under-its-two-su2-copies-and-su4.html), for the carrier and closure dimensions and the four dimensions as $V_{1/2}\oplus V_{1/2}$.
- [The Spin-Half Spaces](the-spin-half-spaces.html), for why a massive spin-half field cannot be confined to an ideal.
- [The Carrier Roster: Three Spins and No Fourth](the-carrier-roster-three-spins-and-no-fourth.html), for the carrier/closure distinction and the $1,2,3$ list.
- [Introduction to the Spin-One Anti-Hermitian Subspace](the-spin-one-anti-hermitian-subspace.html), for the vector carrier and the closure that adds the temporal slot.
- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html), §*Why the Pauli and the Gamma Displays Are Refused*, for the corpus's reason for writing operators rather than arrays.
- [Worked Case: The Two Components, the Two Ideals and the Norm](worked-case-the-two-components-the-two-ideals-and-the-norm.html), for the coefficient-level examples of the two ideals.
- Abstract Spaces, for the element-level and operator-level inventory in which this article's three kinds sit.
