# __Matrix Representations Conventions__

----> <a href="../articles_physics_simplified/matrix-representations-conventions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The algebra is read in matrices in three ways, and the three answer different questions. The **axis-free representation** reads multiplication in the basis the algebra already carries, and writes the two operators $L_{\mathrm{axf}}(\tilde Q)$ and $R_{\mathrm{axf}}(\tilde Q)$; it needs no frame, its entries are the structure constants, and it is the display the body of the physics articles prints. The **Pauli representation** reads the same two operators in the Peirce frame of the standard pair; it costs the choice of a direction and buys the $2\times2$ block, the five-basis operator Clifford frame and the gamma matrices. The **$2\times2$ isomorphism** $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ reads the element itself as a complex matrix of the algebra's own size; it is not a regular representation at all, and it is the block from which the Pauli display is built.

The order of the article is that order, and it is the order of the mathematical article of the same name. The axis-free display comes first because it follows from the multiplication table alone, with nothing chosen. The Pauli display comes second because it needs the standard pair, and once it is written the switch between the two frames is one matrix and its inverse, §*The Switch Between the Two Frames*. The $2\times2$ isomorphism comes last because it is the algebra and not an operator on it, and it is read best after both $4\times4$ displays have shown what a matrix of an operator is. The rule that keeps the two legacy formulations out of every body section is stated before all three, in §*The Rule on Pauli and Gamma Matrices*.

**Three displays, two objects.** The two $4\times4$ displays are one operator in two bases: the same four-dimensional subalgebra $\mathbb{B}_L$ of the ambient $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$, written twice. The $2\times2$ display is a different object, the algebra itself. A change of frame never changes the operator, and it never touches the $2\times2$ image, because that image carries no frame.

**The order renames nothing.** The corpus calls the Peirce frame the canonical frame, and this article keeps the name: the word names the frame, not its position here. The axis-free frame is the coefficient basis read as a frame, and its label is $\mathrm{axf}$. The physics articles of the series print $\mathrm{axf}$; the Peirce arrays are kept because they are the ones the gamma literature prints, and they are the second display, not the first.

**The algebra is $M_2(\mathbb{C})$, and it is never $M_4(\mathbb{C})$.** The ambient $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$ is the operator algebra, it carries no biquaternion structure and takes no biquaternion name; the left and right copies are named $\mathbb{B}_L$ and $\mathbb{B}_R$, and a matrix of the left copy is a matrix of $\mathbb{B}_L$.

The article assumes the base of *Algebra and Element Conventions*, the products of *Product and Form Conventions*, and the two coordinate frames of *Frame and Metric Conventions*, whose $\mathbb{B}$ and $\mathbb{B}_{\Phi}$ readings the contractions below use. The Peirce convention is that of *Special Element and Peirce Conventions*, whose standard pair fixes the Pauli frame.

## The Rule on Pauli and Gamma Matrices

**The rule.** No Pauli matrix and no gamma matrix is written in the body of an article. The two formulations are legacy, and they appear in two places only: in a legacy section of an article, and in this article, which states them once so that a legacy section has something to refer to.

**What the rule forbids.** The arrays $\sigma_{\imath}$ and $\gamma_{\imath}$. A symbol built on them and used as an object of the algebra, such as $\gamma_5$ or $\sigma_3$. A sentence that reads a biquaternion off such an array by name.

**What the rule allows.** The names of the frames. The Pauli frame and the gamma frame are bases and not arrays, and the names stay. A reference to a legacy section stays, and so does a historical remark inside one.

**The replacement.** The basis operators. $L_aR_b$ writes an operator, $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$ write a display in the axis-free frame, and $\mathsf{V}_{\mathrm{vol}}=-iL_{e_t}R_{\vec e_z}$ writes the chirality operator of a frame. Every array the rule forbids has a basis operator that says the same thing and names no axis.

**The five substitutions, written out.** The four images are the four frame basis operators of the coordinate, and the fifth is their product:
$$
\gamma_{\imath}\mapsto i\,L_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}},\qquad
\gamma_5\mapsto-iR_{\vec e_z},\qquad
\mathrm{spt}(t)=x,\quad \mathrm{spt}(k)=y\ \ (k=x,y,z).
$$
The right multiplier is a spatial unit for every one of the four, because it is the unit whose square supplies the weight: $(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}})^2=-e_{\imath}^2\vec e_{\mathrm{spt}(\imath)}^2=\varepsilon_{\imath}I$. The weight is therefore not an extra datum of the substitution; it follows from the two squares of the units, as $\varepsilon=(1,-1,-1,-1)$ does. The fifth is a single right multiplication because its left factor is $e_t$. The frame label is dropped because a frame basis operator is one operator, and the label belongs to the display that prints its array.

**What a body formula then is.** Substituting the five into a legacy display translates it term by term, and the translation is what the body prints:

| legacy | body |
|---|---|
| $\bar S\gamma_{\imath}S'$ | $i\bar S\,e_{\imath}S'\,\vec e_{\mathrm{spt}(\imath)}$ |
| $\bar S\gamma_5S'$ | $-i\bar S\,S'\vec e_z$ |
| $\bar S\gamma_{\imath}\gamma_5S'$ | $\bar S\,e_{\imath}S'\,\vec e_z\vec e_{\mathrm{spt}(\imath)}$ |
| $\bar S\gamma_5\gamma_{\imath}S'$ | $\bar S\,e_{\imath}S'\,\vec e_{\mathrm{spt}(\imath)}\vec e_z$ |
| $\bar S\gamma_{\imath}(1-\gamma_5)S'$ | $\bar S\bigl(i\,e_{\imath}S'\vec e_{\mathrm{spt}(\imath)}-e_{\imath}S'\vec e_z\vec e_{\mathrm{spt}(\imath)}\bigr)$ |
| $\sum_{\imath}\varepsilon_{\imath}\bar S\gamma_{\imath}V_{\imath}S$ | $\sum_{\imath}\varepsilon_{\imath}i\bar S\,e_{\imath}S\,\vec e_{\mathrm{spt}(\imath)}V_{\imath}$ |

Each row is the operator identity read on the element that follows the bar: $\gamma_{\imath}$ acts from the left on the right factor, $S'\mapsto i e_{\imath}S'\vec e_{\mathrm{spt}(\imath)}$, and $\bar S$ multiplies the result from the left. A massless row is the same substitution once more, $i\bar S\gamma_{\imath}\partial_{\imath}S\mapsto-\sum_{\imath}\bar S\,e_{\imath}(\partial_{\imath}S)\,\vec e_{\mathrm{spt}(\imath)}$, because the $i$ of the operator and the $i$ of the substitution reduce to $-1$.

**The test.** Open the article at a body section and read the symbols. A gamma carrying a spinor index, a gamma contracted with a momentum or a derivative, and a sigma or tau used as a spin matrix are violations; the photon's label $\gamma$ in a process ($\gamma e^{-}\to\gamma e^{-}$), a Lorentz factor $\gamma=(1-\beta^{2})^{-1/2}$, an anomalous dimension $\gamma_m$ and the stress $\sigma_{\imath\jmath}$ are none of them, and the letter alone is not the test. The display is replaced by its basis operators before the article is published, and the array moves to the legacy section if it is worth keeping.

**The four names a body writes.** After the substitution a body formula contains no array and no legacy letter. It contains four names, and no fifth is needed: $\mathbf{g}_{\mu}$ for a frame basis operator, $S_{\mu\nu}$ for the antisymmetric product of two of them, $\mathsf{V}_{\mathrm{vol}}$ for the fifth, and $\mathbf{D}$ or $\mathbf{D}_{\partial}$ for a slashed derivative. Each is the legacy object it replaces, $\gamma_{\mu}=\mathbf{g}_{\mu}$, $\sigma_{\mu\nu}=S_{\mu\nu}$, $\gamma_5=\mathsf{V}_{\mathrm{vol}}$ and $iD\!\!\!/\,=\mathbf{D}$, so a body display is the legacy display with four letters changed and nothing else, and a reader who knows the legacy writing reads the body at sight. The definitions are series-wide and are the three paragraphs below; a body section that introduces one glosses it in a clause and does not restate it. A simplified mirror carries the same four names, because it copies the displays, and it carries the gloss only where it repeats the sentence that introduces them.

**The operator level, not only the bilinear.** The six rows above decide a bilinear at once, because the right factor is the element that follows the bar. The same five substitutions decide an *operator*, and the operators are where a body section used to print a contraction: a momentum, a derivative, a propagator, a trace. A contraction is written with the index repeated low, so no metric enters and the weight sits inside the product:
$$
\gamma\cdot p=\sum_{\mu}\gamma_{\mu}p_{\mu}\mapsto i\sum_{\mu}p_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}},\qquad
i\gamma\cdot\partial\mapsto-\sum_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}\partial_{\mu},
\qquad
i\gamma\cdot D\mapsto-\sum_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}D_{\mu},
$$
with $p$ any four-vector. The second and third rows are the first with the $i$ of the operator folded into the $i$ of the substitution, $i\cdot i=-1$; the same folding gives the massless bilinear of the last row above, $i\bar S\gamma_{\mu}\partial_{\mu}S\mapsto-\sum_{\mu}\bar S\,e_{\mu}(\partial_{\mu}S)\,\vec e_{\mathrm{spt}(\mu)}$. The square of the contraction is the metric,
$$
\bigl(\gamma\cdot p\bigr)^2=p^{2}I,\qquad p^{2}=p_t^{2}-\lvert\vec p\rvert^{2},
$$
and it is what makes the free propagator the difference of two squares and the spin sums close:
$$
S(p)=\frac{i}{i\sum_{\mu}p_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}-m+i\epsilon},\qquad
\sum_s u_s(p)\bar u_s(p)=i\sum_{\mu}p_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}+m,\qquad
\sum_s v_s(p)\bar v_s(p)=i\sum_{\mu}p_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}-m .
$$
The pole is $p^{2}=m^{2}$, the determinant follows from the square, $\det(\gamma\cdot p-m)=(p^{2}-m^{2})^{2}$, and the vector Ward identity follows from the linearity of the contraction. The last is the one place where a single $i$ is carried along the whole line, because both sides are the same contraction:
$$
\sum_{\mu}k_{\mu}\gamma_{\mu}=\gamma\cdot k=\bigl(\gamma\cdot p-m\bigr)-\bigl(\gamma\cdot(p-k)-m\bigr)
\ \mapsto\
i\sum_{\mu}k_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}
=\bigl(\gamma\cdot p-m\bigr)-\bigl(\gamma\cdot(p-k)-m\bigr)
$$
with the two bracketed differences read through the first row of this paragraph. *The slash is not used*: $\not p$ and $\slashed p$ are not part of the notation, and a slashed momentum is the contraction above, written out.

**The slashed derivative, named once.** A slashed derivative is a contraction and is written with the same long form, but it recurs often enough to deserve a name. Write
$$
\mathbf{D}\equiv i\not D=i\sum_{\mu}\gamma_{\mu}D_{\mu}=-\sum_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}D_{\mu},\qquad
\mathbf{D}_{\partial}\equiv i\not\partial=-\sum_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}\partial_{\mu},
$$
so that $\mathbf{D}$ is the covariant one and $\mathbf{D}_{\partial}$ its free field. The symbol is $\mathbf{D}$, upright and bold, and not $\mathcal{D}$: the calligraphic $\mathcal{D}$ is the path-integral measure $\int\mathcal{D}A$ throughout the corpus, and it is also the older name of the first-order operator whose square is the box in *The Dirac Equation in Biquaternionic Form*, *The Spin–Statistics Theorem* and *The Chiral Condensate*, and of the duality involution of *The Electric Dipole Moment*. The glyph therefore already carries two meanings — a measure and an operator — and a third would make it unusable. New writing uses $\mathbf{D}$; the four older articles keep $\mathcal{D}$, and this paragraph is what a reader consults when the two glyphs meet. The definitions are series-wide and live here, as the measure's does. With them the legacy shorthands translate in one step: $iD\!\!\!/\,\mapsto\mathbf{D}$, $i\partial\!\!\!/\,\mapsto\mathbf{D}_{\partial}$, and the un-dotted ones carry the reciprocal $i$, $D\!\!\!/\,\mapsto-i\mathbf{D}$ and $\partial\!\!\!/\,\mapsto-i\mathbf{D}_{\partial}$; a slashed momentum stays a plain contraction, $\not p=\gamma\cdot p\mapsto i\sum_{\mu}p_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}$, and a slashed unit of the frame, $\slashed v$, is the same contraction with $v$ in place of $p$.

**The spin tensor, and the name that is not the Pauli one.** The antisymmetric product of two frame basis operators recurs wherever a field strength meets a fermion: the anomalous-moment operator, the spin term of the Gordon split, the vertex form factor, the proper-time trace. It is written
$$
S_{\mu\nu}\equiv\tfrac{i}{2}\bigl[\mathbf{g}_{\mu},\mathbf{g}_{\nu}\bigr]=\tfrac{i}{2}\bigl[iL_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}},\,iL_{e_{\nu}}R_{\vec e_{\mathrm{spt}(\nu)}}\bigr],
$$
and the body prints $S_{\mu\nu}$ where the legacy writing prints $\sigma_{\mu\nu}$; the operator is $\tfrac{i}{2}[\gamma_{\mu},\gamma_{\nu}]$ with the substitution of the paragraph above applied to each factor. The same reasoning gives the three-index and higher antisymmetric products, and the same letter with the same indices.

**The letter $\sigma$ is the stress, and it stays.** The corpus also writes $\sigma_{\imath\jmath}$ — in the elastic and fluid articles, in the Maxwell stress, in the Korteweg stress and in the Proca symbol — and that $\sigma$ is a *different* object: a symmetric second-rank coefficient of the density, either the stress or a symbol of a differential operator, never an operator on a spinor. The two are kept apart by the letter, the spin tensor is $S$ and the stress is $\sigma$, and an article that carries both says in the sentence that introduces them which is which. The distinction is not cosmetic: $S_{\imath\jmath}$ is antisymmetric and squares to minus a number, $\sigma_{\imath\jmath}$ is symmetric and carries the metric's sign.

**The representative, when an array is unavoidable.** One body section prints a $4\times4$ array, the chiral-basis display of the Dirac pair, and it prints it as the representative of the frame basis operator: $\mathbf{g}_{\mu}$ in that basis, with the section saying so in its first sentence and calling itself the definitional display. The array is a display of the operator and never a new object, and no body formula multiplies two of them; a product of arrays is a product of the operators, translated back through $\mathbf{g}_{\mu}$ before it is written.

**The trace, in the same frame.** A trace of a string of frame basis operators is read in absolute value from the same table, with one sign per factor of $i$ and the weight $\varepsilon$ on each diagonal entry. The four-component trace is the one of the $2\times2$ image doubled, $4\,\mathrm{Sc}$, so it is real on the frame basis operators and the identities are the ones the QED and QCD body sections cite:

| legacy | body |
|---|---|
| $\mathrm{tr}\,\gamma_{\mu}\gamma_{\nu}$ | $\mathrm{tr}\,\bigl(iL_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}\,iL_{e_{\nu}}R_{\vec e_{\mathrm{spt}(\nu)}}\bigr)=4\varepsilon_{\mu}\delta_{\mu\nu}$ |
| $\mathrm{tr}\,\gamma_{\mu}\gamma_{\nu}\gamma_{\alpha}\gamma_{\beta}$ | $\mathrm{tr}\,\bigl(iL_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}\,iL_{e_{\nu}}R_{\vec e_{\mathrm{spt}(\nu)}}\,iL_{e_{\alpha}}R_{\vec e_{\mathrm{spt}(\alpha)}}\,iL_{e_{\beta}}R_{\vec e_{\mathrm{spt}(\beta)}}\bigr)=4\bigl(\varepsilon_{\mu}\delta_{\mu\alpha}\varepsilon_{\nu}\delta_{\nu\beta}-\varepsilon_{\mu}\delta_{\mu\nu}\varepsilon_{\alpha}\delta_{\alpha\beta}+\varepsilon_{\mu}\delta_{\mu\beta}\varepsilon_{\nu}\delta_{\nu\alpha}\bigr)$ |
| $\mathrm{tr}\,\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_{\rho}\gamma_{\sigma}$ | $\mathrm{tr}\,\bigl(-iR_{\vec e_z}\,iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}\,iL_{e_{\jmath}}R_{\vec e_{\mathrm{spt}(\jmath)}}\,iL_{e_{\rho}}R_{\vec e_{\mathrm{spt}(\rho)}}\,iL_{e_{\sigma}}R_{\vec e_{\mathrm{spt}(\sigma)}}\bigr)=-4i\,\epsilon_{\imath\jmath\rho\sigma}$ |
| $\mathrm{tr}\,\gamma\cdot a\,\gamma\cdot b$ | $\mathrm{tr}\,\bigl(i\sum_{\mu}a_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}\,i\sum_{\nu}b_{\nu}L_{e_{\nu}}R_{\vec e_{\mathrm{spt}(\nu)}}\bigr)=4\,a\cdot b$ |
| odd string | $0$ |

**The chirality operator in a projector.** The fifth enters a body formula as $-iR_{\vec e_z}$, so the left-handed projector is $\tfrac12(1-\gamma_5)\mapsto\tfrac12(1+iR_{\vec e_z})$, and a product with a frame basis operator folds the two $i$'s, $\gamma_{\mu}\gamma_5\mapsto L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}\vec e_z}$ and $\gamma_5\gamma_{\mu}\mapsto L_{e_{\mu}}R_{\vec e_z\vec e_{\mathrm{spt}(\mu)}}$. Both are the two-sided operator of the frame, with the two right multipliers composed in the order of the product. The fifth has a name, $\mathsf{V}_{\mathrm{vol}}\equiv-iL_{e_t}R_{\vec e_z}$, and where a body section needs the chirality operator as an object — a rotation, a projector, a current — it writes $\mathsf{V}_{\mathrm{vol}}$ and says in the same sentence that this is the chirality operator. The name is series-wide, like $\mathbf{g}_{\mu}$, and the mirror carries it without restatement. The rotation that the legacy writing calls $e^{i\alpha\gamma_5}$ is then $e^{i\alpha\mathsf{V}_{\mathrm{vol}}}$, a right multiplication by the unit of the frame's $z$ axis and the operator that flips the sign of a mass term without touching the kinetic row.

**The short name, for a long string.** A trace, a product of four contractions or a table cell repeats $iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ often enough that the repetition hides the structure. The frame basis operator is therefore also written $\mathbf{g}_{\imath}\equiv iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$, and the abbreviation is a name and not a new object: $\mathbf{g}_{\imath}\mathbf{g}_{\jmath}+\mathbf{g}_{\jmath}\mathbf{g}_{\imath}=2\varepsilon_{\imath}\delta_{\imath\jmath}$, $\mathbf{g}_{t}^{2}=1$ and $\mathbf{g}_{\imath}^{2}=-1$ for a spatial index. The name is series-wide and is defined here, like $\mathbf{D}$; a body section that introduces it glosses it in a clause, the simplified mirror carries it without a gloss, and an article that writes the operator once writes it in full. The rescaled generator that the absorbed-metric scheme puts inside each array is $\mathbf{g}'_{\imath}=i\mathbf{g}_{\imath}$, and it is the same operator with the $i$ moved.

**Where the weight sits, and where it does not.** The weight $\varepsilon_{\imath}$ belongs to a **contraction** and to nothing else. A contraction — of a derivative, of a momentum, of a connection — is $\sum_{\imath}\varepsilon_{\imath}\mathbf{g}_{\imath}X_{\imath}$, and the $\varepsilon_{\imath}$ is the weight of the contracted coordinate, carried once:

| object | written | weight |
|---|---|---|
| kinetic row | $\sum_{\mu}\varepsilon_{\mu}\bar\psi\,\vec e_{\mu}(D_{\mu}\psi)\,\vec e_{\mathrm{spt}(\mu)}$ and $\sum_{\mu}\varepsilon_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}D_{\mu}$, the overall sign taken from the article's own Dirac equation | one, on the contracted index |
| free propagator | $i\sum_{\mu}p_{\mu}L_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}-m$ | none, $p$ is not a derivative |
| single bilinear | $i\bar\psi\,\vec e_{\imath}t_{a}\psi\,\vec e_{\mathrm{spt}(\imath)}$ | none |
| bilinear contracted with a derivative | $\sum_{\jmath}\varepsilon_{\jmath}\,i\bar\psi\,\vec e_{\jmath}t_{a}\psi\,\vec e_{\mathrm{spt}(\jmath)}$ | one, from the contraction |

A bilinear carries no $\varepsilon$ of its own; the weight appears when the bilinear is contracted, and it appears once. Carrying the weight on both the bilinear and its contraction applies the sign twice, and the error is invisible in the temporal component, where $\varepsilon_t=+1$, so it survives every check of the Gauss law and shows only in the spatial part of the current. The rule is stated where the corpus derives it, in *The Lagrangian and the Primordial Model*, §*One $\varepsilon$ per contraction*.

**Checked on the corpus's own operators.** The five identities above were verified numerically on the $4\times4$ operators $iL_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}}$ and $-iR_{\vec e_z}$ at random momenta: the Clifford relation $\{iL_{e_{\mu}}R_{\vec e_{\mathrm{spt}(\mu)}},iL_{e_{\nu}}R_{\vec e_{\mathrm{spt}(\nu)}}\}=2\varepsilon_{\mu}\delta_{\mu\nu}I_4$, the square $(\gamma\cdot p)^2=p^2I$, the determinant $\det(\gamma\cdot p-m)=(p^{2}-m^{2})^{2}$, the anticommutator $\{\gamma\cdot p,\gamma_5\}=0$, the two- and four-index traces, and $\mathrm{tr}\,\gamma_5\gamma_0\gamma_1\gamma_2\gamma_3=-4i$. The sign of every entry is the one the substitution fixes; none is chosen to fit.

**Why this is a rule and not a taste.** An array carries a frame, a dimension and a sign pattern inside a symbol, and the sentence that prints it does not say so. A basis operator carries none of the three. That is the defect stated in full in *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*, and it is the reason the two formulations are kept as a record and not used as a language.

## The Matrix Models

**Two kinds of matrix model read the algebra.** The **isomorphism** $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ reads the element itself as a $2\times2$ complex matrix, of the algebra's own size. The **regular representation** reads multiplication as a linear map on the algebra taken as a complex vector space; its target is $\mathrm{End}_{\mathbb{C}}(\mathbb{B})=M_4(\mathbb{C})$, and its image is a four-dimensional subspace $\mathbb{B}_L$ of that ambient algebra, not the ambient algebra. The two are different representations, not two sizes of one, and only $\mathsf{M}_2$ is an isomorphism of the algebra onto matrices of its own size.

**The matrices are the matrices of operators.** An array of this article is the matrix of a $\mathbb{C}$-linear operator of $\mathbb{B}$ read in a frame; the operator is the object, and the array is one display of it. The two elementary operators are the multiplications $L_{\tilde Q}$ and $R_{\tilde P,\Phi}$ of *Operator and Calculus Conventions*, and their product is the **two-sided operator** of *Operators Acting on Two Sides*,
$$
L_{\tilde Q}R_{\tilde P,\Phi}:\mathbb{B}\longrightarrow\mathbb{B},
\qquad
L_{\tilde Q}R_{\tilde P,\Phi}(X)=\tilde Q\,X\,\tilde P_{\Phi},
$$
whose matrix in a frame is the product of the two regular matrices of that frame,
$$
\mathsf{M}_{4L}(\tilde Q)\,\mathsf{M}_{4R}(\tilde P_{\Phi}).
$$
Both families and their products are written here because the object displayed is an operator of that family, and the matrix is what a computation multiplies.

**The sixteen basis operators are the sixteen two-sided products.** The pair $(\imath,\jmath)$ names the basis two-sided operator $e_{\imath}[\,]e_{\jmath}$, $X\mapsto e_{\imath} Xe_{\jmath}$, and its matrix is the basis operator $L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}$ in the axis-free frame and $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$ in the Peirce one. The sixteen basis operators are the matrices of a basis: by the generation theorem of that article, §*The Sixteen Products as a Basis*, they are linearly independent and they span the ambient $\operatorname{End}_{\mathbb{C}}(\mathbb{B})=M_4(\mathbb{C})$, of complex dimension sixteen. Every operator of $\mathbb{B}$ is a complex combination of the sixteen basis operators, and the sixteen coefficients are its coordinates in that basis.

**The coefficients of a two-sided operator are an outer product.** Expanding in the basis operators,
$$
L_{\tilde Q}R_{\tilde P,\Phi}=\sum_{\imath,\jmath}Q_{\imath} P_{\jmath}\,L_{e_{\imath}}R_{e_{\jmath}},
\qquad
c\bigl(L_{\tilde Q}R_{\tilde P,\Phi}\bigr)=QP^{\mathsf T},
$$
so the coefficient array $c(T)$ of the operator, in the basis of the sixteen basis operators, has rank one and its length is $\ell(T)=\operatorname{rank}c(T)=1$. A general operator has $1\le\ell\le4$; a sum of two products is one product exactly when the two outer products add to a rank-one array; and the linear space of the sixteen coefficients is the enveloping algebra $\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{opp}}$, the basis operator $L_{e_{\imath}}R_{e_{\jmath}}$ being the image of $e_{\imath}\otimes e_{\mathrm{opp},\jmath}$.

| object | writing | meaning |
|---|---|---|
| the algebra | $\mathbb{B}$ | $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}\cong M_2(\mathbb{C})$ |
| the ambient | $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$ | operators on the algebra as a vector space |
| the left copy | $\mathbb{B}_L=M_4(\mathbb{C})_{\mathbb{B}_L}=\rho_L(\mathbb{B})$ | four-dimensional subalgebra |
| the right copy | $\mathbb{B}_R=M_4(\mathbb{C})_{\mathbb{B}_R}=\rho_R(\mathbb{B})$ | the commutant of $\mathbb{B}_L$ |
| the isomorphism | $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ | the element read as a $2\times2$ matrix |
| the axis-free matrix | $\mathsf{M}_{\mathrm{axf},4L}(\tilde Q)$, $\mathsf{M}_{\mathrm{axf},4R}(\tilde Q)$ | the regular matrices in the coefficient basis, written $L_{\mathrm{axf}}(\tilde Q)$, $R_{\mathrm{axf}}(\tilde Q)$ |
| the Pauli matrix | $\mathsf{M}_{\mathrm{pau},4L}(\tilde Q)$, $\mathsf{M}_{\mathrm{pau},4R}(\tilde Q)$ | the regular matrices in the Peirce frame, written $L_{\mathrm{pau}}(\tilde Q)$, $R_{\mathrm{pau}}(\tilde Q)$ |

The subscript names the copy: $M_4(\mathbb{C})_{\mathbb{B}_L}$ is the left copy, $M_4(\mathbb{C})_{\mathbb{B}_R}$ the right, and $M_4(\mathbb{C})_{\mathbb{B}_L,\mathbb{B}_R}$ both. A bare $M_4(\mathbb{C})$ is the ambient. The two cones are written $M_4(\mathbb{C})_{\mathcal{T}}$ for the two-sided operators and $M_4(\mathbb{C})_{\Theta}$ for the two-sided operators, whose names are in *Operator Family Conventions*.

**The subscript names the action, not a tensor slot.** $L$ is left multiplication and $R$ is right multiplication, read as on $L_{\tilde Q}$ and $R_{\tilde Q}$ in *Operator and Calculus Conventions*, §*The Operators*. In the Peirce frame the left copy happens to be the second tensor factor and the right copy the first, and another frame exchanges the two slots without exchanging the two actions. A subscript naming a slot would therefore change meaning with the frame, and the action does not.

### General Matrix Conventions

**A matrix carries no tilde, and the ban is absolute.** The tilde marks an element of the algebra, not its image. The identity is $I_n$, with $\mathsf{M}_2(e_t)=I_2$ and $\mathsf{M}_{4L}(e_t)=I_4$, and the image of an element is written $\mathsf{M}_2(\tilde Q)$ or $\mathsf{M}_{4L}(\tilde Q)$, with the tilde inside the argument. **An array of biquaternions carries no tilde either.** A matrix whose entries are biquaternions is written $\mathsf{Q}=(\tilde Q_{pq})\in\mathbb{B}^{n\times m}$: the tildes sit on the entries, and the array that holds them has none, whatever its size and whatever its entries. The identity matrix never takes a tilde; nor do the regular matrices $\mathsf{M}_{4L}$ and $\mathsf{M}_{4R}$, whose subscript gives the size first and the side of the multiplication second. The same ban covers a matrix of biquaternions and a matrix acting on the triplet.

**The ban is on the array, not on its argument.** The writings $\mathsf{M}_2(\tilde Q)$ and $\mathsf{M}_{4L}(\tilde Q)$ are correct because the tilde stays inside the argument. A tilde on the array — $\tilde I_n$, $\tilde{\mathsf{M}}_2$, $\tilde{\mathcal Q}$, or $\tilde Q$ where the matrix $\mathsf{M}_2(\tilde Q)$ is meant — is forbidden and is a defect to be rewritten, not a variant to be read: no object is behind it, and the element it would name is already named by the argument.

**The letter $M$ belongs to matrices.** It names a matrix and nothing else: the images $\mathsf{M}_2(\tilde Q)$ and $\mathsf{M}_{4L}(\tilde Q)$, the matrix algebras $M_2(\mathbb{C})$ and $M_4(\mathbb{C})$, and an entrywise matrix in a proof. No element of the algebra is written $M$, with or without a tilde.

**The copy is named, the ambient is not.** The left copy is $\mathbb{B}_L=\rho_L(\mathbb{B})$, also written $M_4(\mathbb{C})_{\mathbb{B}_L}$, and the right copy is $\mathbb{B}_R=\rho_R(\mathbb{B})$, also written $M_4(\mathbb{C})_{\mathbb{B}_R}$. Each is a subalgebra of $M_4(\mathbb{C})$ isomorphic to $M_2(\mathbb{C})$, and each is the commutant of the other. $M_4(\mathbb{C})=\mathrm{End}_{\mathbb{C}}(\mathbb{B})$ is the ambient operator algebra and is never called a biquaternion algebra. The subscript names the copy, so $M_4(\mathbb{C})_{\mathbb{B}_L}$ is $\mathbb{B}_L$ and $M_4(\mathbb{C})_{\mathbb{B}_R}$ is $\mathbb{B}_R$; a subscript $L$ or $R$ alone names no algebra.

**The frame label names the display.** $\mathsf{M}_{4L}$ names the operator and carries no frame. The array of that operator is written with the frame low, $L_{\mathrm{axf}}(\tilde Q)$ and $L_{\mathrm{pau}}(\tilde Q)$, or with the frame named in the sentence; an array of no named frame is not written. A bare $\mathsf{M}_4$ is written for neither the operator's family nor the frame. The two symbols $L_{e_{\imath}}$ and $L_{\mathrm{axf},e_{\imath}}$ are the multiplication and its matrix, and they are separated by the frame label alone.

## The $M_4(\mathbb{C})$ Axis-Free Representation

**The reading.** The $4\times4$ reading is the regular representation, and it answers a different question from the $2\times2$ isomorphism: it reads an element as the operator of multiplication on the algebra taken as a complex vector space. Left multiplication is $\rho_L:\mathbb{B}\to\mathrm{End}_{\mathbb{C}}(\mathbb{B})=M_4(\mathbb{C})$,
$$
\rho_L(\tilde Q_1)(\tilde Q_2)=\tilde Q_1\tilde Q_2,
$$
and right multiplication is $\rho_R(\tilde Q_1)(\tilde Q_2)=\tilde Q_2\tilde Q_1$. The image is the four-dimensional subspace $\mathbb{B}_L=\rho_L(\mathbb{B})$ of the ambient $M_4(\mathbb{C})$, not the ambient algebra, and likewise $\mathbb{B}_R$ on the right. Each copy is a subalgebra isomorphic to $M_2(\mathbb{C})$, and each is the commutant of the other.

**The basis is the one the algebra carries.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$, and its basis is the tensor basis of *Algebra and Element Conventions*, §*The Algebra and Its Basis*,
$$
e_t=1\otimes1,\qquad \vec e_x=1\otimes\vec e_x,\qquad \vec e_y=1\otimes\vec e_y,\qquad \vec e_z=1\otimes\vec e_z,
$$
the vector units on the right being those of $\mathbb{H}$, and the scalar imaginary $i=i\otimes1$ being central and occurring only as a coefficient. The four are a $\mathbb{C}$-basis, and the element is
$$
\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z,\qquad Q_{\imath}=q_{\imath}+iq'_{\imath},
$$
the developed form of *Algebra and Element Conventions*, §*The Elements and their Coefficients*. This basis is called the **coefficient basis**, because its four coordinates are the coefficients of the developed form, and it is called **axis-free**, because no one of the three vector directions enters by a rule of its own.

**The multiplication table.** Every matrix below is read from this table and from nothing else:

| $e_{\imath} e_{\jmath}$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $e_t$ | $e_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
| $\vec e_x$ | $\vec e_x$ | $-e_t$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $\vec e_y$ | $-\vec e_z$ | $-e_t$ | $\vec e_x$ |
| $\vec e_z$ | $\vec e_z$ | $\vec e_y$ | $-\vec e_x$ | $-e_t$ |

Each of the sixteen products is $\pm$ one of the four basis elements, and the signs are those of the quaternion algebra, $\vec e_{\imath}^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, $\vec e_y\vec e_z=\vec e_x$, $\vec e_z\vec e_x=\vec e_y$. No complex number appears in the table, because $i$ is central and is carried by the coefficients. In the compact form,
$$
e_{\imath} e_{\jmath}=\sum_\rho\varepsilon_{\imath\jmath\rho}\,e_\rho,\qquad
\varepsilon_{\imath\jmath\rho}\in\{0,+1,-1\},
$$
and the array $\varepsilon$ is the algebra: the table is that array written out.

**Why this frame is first, and why the physics articles print it.** The construction uses the multiplication of the algebra and nothing else: no idempotent is chosen, no direction is singled out, no root is fixed. The display is therefore unique once the basis is, and the basis is the one the algebra comes with. That is why it is the first display of the article, and why a computation that must not favour an axis starts here. The physics articles of the series print it for the same reason: a formula of general physics distinguishes no spatial direction, and a display that distinguishes one would carry a datum the formula does not contain. *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused* makes that argument in full.

**The label.** Write $L_{\mathrm{axf}}(\tilde Q)$ and $L_{\mathrm{axf},e_{\imath}}$, and $R_{\mathrm{axf}}(\tilde Q)$ and $R_{\mathrm{axf},e_{\imath}}$. The label is a name in lowercase roman letters, like $\mathrm{opp}$ and $\mathrm{fop}$, not an exponent: $L_{\mathrm{axf},\vec e_x}$ is the left matrix of $\vec e_x$, and its square is written $(L_{\mathrm{axf},\vec e_x})^2$. The label is carried by the family and not by the entry, because the frame is a property of the carrier and the side is a property of the action.

### The Left Family

**The definition.** The ${\jmath}$-th column of the left matrix is the coordinate column of the product $\tilde Qe_{\jmath}$,
$$
L_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=\bigl[\tilde Qe_{\jmath}\bigr]_{\imath},\qquad
L_{\mathrm{axf}}(\tilde Q):=\bigl(\bigl[\tilde Qe_t\bigr]\;\bigl[\tilde Q\vec e_x\bigr]\;\bigl[\tilde Q\vec e_y\bigr]\;\bigl[\tilde Q\vec e_z\bigr]\bigr),
$$
which is the definition of *Element and Operator Representations: The Three Actions*, §*The Two Sides*, read in the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$. The four matrices of the units are $L_{\mathrm{axf},e_{\imath}}:=L_{\mathrm{axf}}(e_{\imath})$.

**The display.** For $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$,
$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix}.
$$
The first column is $(Q_t,Q_x,Q_y,Q_z)^{\mathsf T}$, the coordinate column of $\tilde Q$ itself, because $\tilde Qe_t=\tilde Q$. The other three columns are the products of $\tilde Q$ with the three vector units, one rule applied to the other three columns of the table.

**The four left matrices.** On the units,
$$
L_{\mathrm{axf},e_t}=\mathrm I_4,\qquad
L_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},
$$
$$
L_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix}.
$$
Each is a column of the multiplication table written as an array: the $z$ matrix has $-1$ where the table sends $e_t\mapsto\vec e_z$, $\vec e_y\mapsto-\vec e_x$, $\vec e_z\mapsto-e_t$ and $\vec e_x\mapsto\vec e_y$.

**Signed permutations.** Each of the four is a signed permutation matrix: exactly one nonzero entry in each row and in each column, of modulus one, hence orthogonal with entries in $\{0,+1,-1\}$. Each has determinant $1$; the identity has trace $4$ and the three vector matrices have trace $0$. The four are linearly independent, since the assignment is injective and the four units are a basis, so they are a basis of $\mathbb{B}_L$.

**The group.** The four matrices together with their negatives are eight distinct signed permutation matrices forming a group isomorphic to the quaternion group $Q_8$: the vector matrices square to $-\mathrm I_4$, distinct ones anticommute up to sign, and the identity is the unit. The left family of this frame is a copy of $Q_8$ inside $O(4)\subset M_4(\mathbb{R})$.

**The law.** For all $\tilde Q_1,\tilde Q_2$,
$$
L_{\mathrm{axf}}(\tilde Q_1\tilde Q_2)=L_{\mathrm{axf}}(\tilde Q_1)L_{\mathrm{axf}}(\tilde Q_2),
$$
which is associativity and nothing else: the ${\jmath}$-th column of the left side is the coordinate column of $(\tilde Q_1\tilde Q_2)e_{\jmath}=\tilde Q_1(\tilde Q_2e_{\jmath})$, and the ${\jmath}$-th column of the right side is $\tilde Q_1$ applied to the coordinate column of $\tilde Q_2e_{\jmath}$. The first column recovers $\tilde Q$, so the assignment is injective, and its image is the four-dimensional complex subalgebra $\mathbb{B}_L$ of $M_4(\mathbb{C})$ whose unit is $\mathrm I_4$.

**The transpose is the conjugation.** In this frame,
$$
L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural}),\qquad
\tilde Q^{\natural}=Q_te_t-Q_x\vec e_x-Q_y\vec e_y-Q_z\vec e_z,
$$
because transposing swaps the $(\imath,\jmath)$ and the $(\jmath,\imath)$ entries, and those two carry opposite signs exactly when $s_{\imath} s_{\jmath}=-1$, with $s_t=1$ and $s_x=s_y=s_z=-1$; multiplying the three vector coefficients by $-1$ produces that sign pattern. The dagger gives the star conjugate, $L_{\mathrm{axf}}(\tilde Q)^{\dagger}=L_{\mathrm{axf}}(\tilde Q^{*})$, because the entrywise conjugate of the display is the display of the element with $\overline{Q_{\imath}}$ in place of $Q_{\imath}$. Both identities are properties of this frame and not of the operator: the Peirce frame has neither, §*The Two Tensor Factors*.

### The Right Family

**The definition.** The ${\jmath}$-th column of the right matrix is the coordinate column of $\vec e_{\jmath}\tilde Q$,
$$
R_{\mathrm{axf}}(\tilde Q)_{\imath\jmath}=\bigl[\vec e_{\jmath}\tilde Q\bigr]_{\imath},\qquad
R_{\mathrm{axf}}(\tilde Q):=\bigl(\bigl[e_t\tilde Q\bigr]\;\bigl[\vec e_x\tilde Q\bigr]\;\bigl[\vec e_y\tilde Q\bigr]\;\bigl[\vec e_z\tilde Q\bigr]\bigr),
$$
the same construction with the order of the two factors exchanged.

**The display.**
$$
R_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&Q_z&-Q_y\\
Q_y&-Q_z&Q_t&Q_x\\
Q_z&Q_y&-Q_x&Q_t
\end{pmatrix}.
$$
The two displays agree on the diagonal, in the first row and in the first column, and differ in the sign of the six entries whose two indices are both vector. That is the difference between a left and a right multiplication, and it is a difference of six signs.

**The four right matrices.** On the units,
$$
R_{\mathrm{axf},e_t}=\mathrm I_4,\qquad
R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
$$
$$
R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},\qquad
R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}.
$$
Each is a signed permutation matrix of determinant $1$ and trace $4\delta_{\imath t}$, and the four are a basis of $\mathbb{B}_R$.

**The law is reversed.** For all $\tilde Q_1,\tilde Q_2$,
$$
R_{\mathrm{axf}}(\tilde Q_1\tilde Q_2)=R_{\mathrm{axf}}(\tilde Q_2)R_{\mathrm{axf}}(\tilde Q_1),
$$
because associativity turns $\vec e_{\jmath}(\tilde Q_1\tilde Q_2)$ into $(\vec e_{\jmath}\tilde Q_1)\tilde Q_2$, so the columns compose in the reverse order. Powers and inverses are not reversed, since they involve one element only: $R_{\mathrm{axf}}(\tilde Q^n)=R_{\mathrm{axf}}(\tilde Q)^n$ and $R_{\mathrm{axf}}(\tilde Q^{-1})=R_{\mathrm{axf}}(\tilde Q)^{-1}$. The products of the unit matrices follow the reverse order too, $R_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}=R_{\mathrm{axf},e_{\jmath} e_{\imath}}$, so $R_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}=-R_{\mathrm{axf},\vec e_z}$, the opposite sign to the left family.

**The two families commute.** For all $\tilde Q_1,\tilde Q_2$,
$$
L_{\mathrm{axf}}(\tilde Q_1)R_{\mathrm{axf}}(\tilde Q_2)=R_{\mathrm{axf}}(\tilde Q_2)L_{\mathrm{axf}}(\tilde Q_1),
$$
because the two factors sit on opposite sides of the argument and never meet. The two families meet in the scalars: $L_{\mathrm{axf}}(\tilde Q)=R_{\mathrm{axf}}(\tilde Q)$ says that $\tilde Q$ commutes with every element, that is $\tilde Q\in\mathbb{C}e_t$, and then the common matrix is $\digamma_{\mathrm{scl}}\mathrm I_4$.

### The Stitch Between the Two Families

**The general rule.** In any frame the right matrix is the transpose of the left one between the switch matrix and its inverse,
$$
R(\tilde Q)=\mathsf W^{-1}L(\tilde Q)^{\mathsf T}\mathsf W,
$$
where $\mathsf W$ is the Gram matrix of the symmetric form $\beta(\tilde X,\tilde Y)=\operatorname{Sc}(\tilde X\tilde Y)$ on the frame (*Element and Operator Representations: The Three Actions*, §*The Two Sides*).

**The switch of this frame.** On the four units, $\beta(e_{\imath},e_{\jmath})=\operatorname{Sc}(e_{\imath} e_{\jmath})$ is $+1$ on $e_t$, $-1$ on the three vector units and $0$ off the diagonal, so
$$
\mathsf W=D=\operatorname{diag}(1,-1,-1,-1),
\qquad
R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D,
\qquad
D=D^{\mathsf T}=D^{-1}.
$$
The same array $D$ is the sign vector $\varepsilon$ of the products: the transpose dictionary and the plain weight are one object here. This is the cheapest stitch in the corpus, and it is the reason the transpose is the conjugation above. It is also the reason the metric sign vector of the $\mathbb{B}_{\Phi}$ frame appears in a statement about matrices: $D$ is that sign vector, and no second array is introduced for it.

**The switch matrix, written out.** It is its own transpose and its own inverse,
$$
D=\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix},
\qquad
D^{\mathsf T}=D,
\qquad
D^{-1}=D .
$$
Entrywise the stitch reads
$$
\bigl(R_{\mathrm{axf}}(\tilde Q)\bigr)_{ij}=d_i\,d_j\,\bigl(L_{\mathrm{axf}}(\tilde Q)\bigr)_{ji},
\qquad d_1=1,\quad d_2=d_3=d_4=-1,
$$
so transposing already writes $R$ except in the bottom-right $3\times3$ block, and the two factors of $D$ negate that block and only that block. On the general element the two displays of §*The Left Family* and §*The Right Family* differ in exactly those six entries, and on the unit $\vec e_x$ the computation is
$$
D\,\bigl(L_{\mathrm{axf},\vec e_x}\bigr)^{\mathsf T}D
=\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}
\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}
=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
=R_{\mathrm{axf},\vec e_x} .
$$
The four matrix displays of the two families are the same arrays read in the two ways, and nothing in the algebra is changed by the choice.

**The invariants.** The trace and the determinant are
$$
\operatorname{tr}L_{\mathrm{axf}}(\tilde Q)=4Q_t,\qquad
\det L_{\mathrm{axf}}(\tilde Q)=\langle\tilde Q\rangle_{\natural}^{2},
$$
and the same values hold for $R$, since the stitch changes neither a trace nor a determinant. They are the values of the matrix of the operator, not of the frame.

### The Sixteen Products in This Frame

**They are real.** The sixteen products $L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}$ are real signed permutation matrices: four entries $\pm1$, one in each row and each column, of determinant $1$, of Hilbert–Schmidt norm two, and mutually orthogonal. Their entries are the structure constants themselves, so the product table of the algebra and the multiplication of the sixteen arrays are one table.

**The sixteen, one by one.** Each is a signed permutation matrix, with four entries $\pm1$, and each is written here with both factors named:

$$
L_{\mathrm{axf},e_t}R_{\mathrm{axf},e_t}=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}
$$

$$
L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},\qquad
L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},e_t}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}-1&0&0&0\\0&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}
$$

$$
L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\-1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

$$
L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},e_t}=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&1\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}0&1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix}
$$

$$
L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},e_t}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_x}=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

$$
L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}=\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix},\qquad
L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix}
$$

**The product closes on the basis operator.** They multiply by multiplying the left factors together and the right factors together,
$$
L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}\,L_{\mathrm{axf},e_\rho}R_{\mathrm{axf},e_\sigma}
=L_{\mathrm{axf},e_{\imath} e_\rho}R_{\mathrm{axf},e_\sigma e_{\jmath}},
$$
which is again a basis operator, so the sixteen span a sixteen-dimensional algebra: the whole ambient $M_4(\mathbb{C})$, as §*The Clifford Structure* reads it.

**The sixteen basis operators, named on the units.** Each basis operator acts on the basis as a signed permutation, so the four images of $(e_t,\vec e_x,\vec e_y,\vec e_z)$ carry the whole array, and the sixteen pairs are read off the arrays above:

| basis operator | images of $(e_t,\vec e_x,\vec e_y,\vec e_z)$ | basis operator | images of $(e_t,\vec e_x,\vec e_y,\vec e_z)$ |
|---|---|---|---|
| $L_{\mathrm{axf},e_t}R_{\mathrm{axf},e_t}$ | $(e_t,\vec e_x,\vec e_y,\vec e_z)$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},e_t}$ | $(\vec e_y,-\vec e_z,-e_t,\vec e_x)$ |
| $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}$ | $(\vec e_x,-e_t,-\vec e_z,\vec e_y)$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_x}$ | $(-\vec e_z,-\vec e_y,-\vec e_x,-e_t)$ |
| $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_y}$ | $(\vec e_y,\vec e_z,-e_t,-\vec e_x)$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}$ | $(-e_t,\vec e_x,-\vec e_y,\vec e_z)$ |
| $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$ | $(\vec e_z,-\vec e_y,\vec e_x,-e_t)$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_z}$ | $(\vec e_x,e_t,-\vec e_z,-\vec e_y)$ |
| $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},e_t}$ | $(\vec e_x,-e_t,\vec e_z,-\vec e_y)$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},e_t}$ | $(\vec e_z,\vec e_y,-\vec e_x,-e_t)$ |
| $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_x}$ | $(-e_t,-\vec e_x,\vec e_y,\vec e_z)$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_x}$ | $(\vec e_y,-\vec e_z,e_t,-\vec e_x)$ |
| $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}$ | $(\vec e_z,-\vec e_y,-\vec e_x,e_t)$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}$ | $(-\vec e_x,-e_t,-\vec e_z,-\vec e_y)$ |
| $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_z}$ | $(-\vec e_y,-\vec e_z,-e_t,-\vec e_x)$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}$ | $(-e_t,\vec e_x,\vec e_y,-\vec e_z)$ |

A column records where one basis unit goes, so the table is the multiplication table read column by column: the first column of $L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}$, for instance, is the coordinate column of $e_{\imath} e_{\jmath}$.

**The same sixteen basis operators in the Pauli frame.** A basis operator does not change with the frame: the pair $(\imath,\jmath)$ names one basis two-sided operator $e_{\imath}[\,]e_{\jmath}$ in both displays, so the sixteen basis operators correspond one to one and index for index,
$$
L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}\;\longleftrightarrow\;L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}},
\qquad \imath,\jmath\in\{t,x,y,z\},
$$
and the coefficients $Q_{\imath} P_{\jmath}$ of a two-sided operator are the same sixteen numbers in both frames. Only the arrays differ: here real signed permutations, in the Peirce frame complex arrays with entries in $\{0,\pm1,\pm i\}$. §*The Switch Between the Two Frames* writes the sixteen expressions one by one, each an equality of the Pauli basis operator with its axis-free partner conjugated, and §*The Legacy Pauli Gamma Formulation* reads the same sixteen as the products of the five frame basis operators.

**The cost.** No $2\times2$ block appears, no Peirce idempotent is visible, and the sixteen arrays are all of one kind, so no five of them are singled out. The frame that gives the transpose dictionary takes away the block and the gamma frame; the next sections buy them back.

**No gamma set is chosen here.** In the Peirce display the five frame basis operators are selected by hand from the sixteen products, and that selection is what writes a Clifford algebra and a gamma map that look like the printed ones. In the axis-free display the sixteen products are all real signed permutations of determinant $1$, and no five of them are marked out: the gamma map is a choice of frame, not a structure of the algebra. The metric sign vector $\varepsilon$ and the substitution $Q_t=i q'_t$ on the material sector are untouched by a change of frame, because a change of frame is a change of display.

**The index is written low in both frames.** The label of a frame basis operator is the coordinate index of its left multiplier, written low as in $iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}$, and the index is never raised or lowered, in either frame.

**The two articles of the frame.** *$M_4(\mathbb{C})$ Axis-Free Representation* gives the matrices, the product, the trace, the determinant and the six subspaces as matrix conditions; *$M_4(\mathbb{C})$ Axis-Free Representation : Operators* gives the operators at the three levels, the sixteen basis operators and the coefficient matrix.

## The $M_4(\mathbb{C})$ Pauli Representation

**A second frame, and what it buys.** The same two operators are displayed in the Peirce frame of the standard pair. The frame is a choice, and it is the choice the matrix literature makes: it is the frame in which the left matrix is a $2\times2$ block matrix, in which every basis operator is a Kronecker product of two $2\times2$ matrices, and in which five of them are the gamma matrices. Its label is $\mathrm{pau}$, and its arrays are the ones the gamma literature prints, so a reader who compares with a textbook compares arrays and not only operators.

**Its cost.** The frame singles out one direction through the idempotents, and that direction is the root $\vec{Ζ}=i\vec e_z$ of *Special Element and Peirce Conventions*, §*The Root*. The two mixed units pair $\vec e_x$ with $\vec e_y$ and leave $\vec e_z$ in the idempotents. The axis-free frame has no root and no block, and this frame has both. A statement about the algebra depends on neither, because the two displays are one operator, $L_{\mathrm{axf}}(\tilde Q)=C_{\Pi}L_{\mathrm{pau}}(\tilde Q)C_{\Pi}^{-1}$ with $C_{\Pi}$ of §*The Switch Between the Two Frames*.

### The Peirce Frame

**The two idempotents and the two mixed units.** The standard pair is
$$
\tilde\Pi_{\mathrm{id},\pm}=\tfrac12(e_t\pm i\vec e_z),\qquad
\tilde\Pi_{\mathrm{id},+}^2=\tilde\Pi_{\mathrm{id},+},\quad \tilde\Pi_{\mathrm{id},-}^2=\tilde\Pi_{\mathrm{id},-},\quad \tilde\Pi_{\mathrm{id},+}\tilde\Pi_{\mathrm{id},-}=0,\quad \tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},-}=e_t,
$$
and its two mixed units are
$$
\vec\Pi_{\mathrm{nil},\pm}=\tfrac12(i\vec e_x\pm\vec e_y),\qquad
\vec\Pi_{\mathrm{nil},\pm}^2=0,\quad \vec\Pi_{\mathrm{nil},+}\vec\Pi_{\mathrm{nil},-}=\tilde\Pi_{\mathrm{id},-},\quad \vec\Pi_{\mathrm{nil},-}\vec\Pi_{\mathrm{nil},+}=\tilde\Pi_{\mathrm{id},+} .
$$
So $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ is a Peirce basis, and the frame is that basis in that order: the two elements of $\mathbb{B}\tilde\Pi_{\mathrm{id},+}$ first and those of $\mathbb{B}\tilde\Pi_{\mathrm{id},-}$ second. The Peirce convention fixes no family (*Special Element and Peirce Conventions*, §*The Biquaternion Peirce Convention*); the choice here is not a preferred pair, it is the frame this display is written in, and the corpus calls it the canonical frame.

**The frame vectors over the basis.** Written in the coefficient basis, the four frame vectors are
$$
\tilde\Pi_{\mathrm{id},+}=\tfrac12\bigl(e_t+i\vec e_z\bigr),\qquad
\vec\Pi_{\mathrm{nil},+}=\tfrac12\bigl(i\vec e_x+\vec e_y\bigr),\qquad
\vec\Pi_{\mathrm{nil},-}=\tfrac12\bigl(i\vec e_x-\vec e_y\bigr),\qquad
\tilde\Pi_{\mathrm{id},-}=\tfrac12\bigl(e_t-i\vec e_z\bigr),
$$
so each is a combination of two units and the switch is two $2\times2$ blocks, as §*The Switch Between the Two Frames* writes it out.

### The Two Tensor Factors

**The Pauli matrices.** The $4\times4$ arrays of this frame are built from three $2\times2$ matrices, and they are fixed here once:
$$
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\sigma_2=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\qquad
\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
They are Hermitian, traceless, of determinant $-1$ and of square $I_2$, and they multiply by
$$
\sigma_1\sigma_2=i\sigma_3,\qquad \sigma_2\sigma_3=i\sigma_1,\qquad \sigma_3\sigma_1=i\sigma_2,
\qquad
\sigma_1\sigma_2\sigma_3=iI_2,
$$
so $\sigma_j\sigma_{\imath}=-\sigma_{\imath}\sigma_j$ for $j\ne k$ and $\{\sigma_j,\sigma_{\imath}\}=2\delta_{j\imath}I_2$. The image of the algebra is their complex linear combination,
$$
\mathsf{M}_2(\tilde Q)=Q_tI_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr)
=\begin{pmatrix}Q_t-iQ_z&-iQ_x-Q_y\\-iQ_x+Q_y&Q_t+iQ_z\end{pmatrix},
$$
and every $4\times4$ array of this frame is a Kronecker product of these three with $I_2$ or with each other. That is why each $4\times4$ display carries the same $2\times2$ arrays twice, and why the four left matrices below are read as $-i\sigma_{\imath}$ repeated in the two diagonal blocks, the four right ones as $-i\sigma_{\imath}^{\mathsf T}$ multiplying the four blocks of $I_2$.

**The left matrix.** In the Peirce frame the left matrix of $\tilde Q$ is the $2\times2$ matrix taken twice,
$$
\mathsf{M}_{\mathrm{pau},4L}(\tilde Q)=L_{\mathrm{pau}}(\tilde Q)=I_2\otimes\mathsf{M}_2(\tilde Q),
$$
so its four blocks are $\mathsf{M}_2(\tilde Q)$, $0$, $0$, $\mathsf{M}_2(\tilde Q)$. The first factor is the multiplicity and the second the matrix of the element.

**The four left matrices.** Each is the image of an invertible element,
$$
L_{\mathrm{pau},e_t}=\mathsf{M}_{4L}(e_t)=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_x}=\mathsf{M}_{4L}(\vec e_x)=\begin{pmatrix}0&-i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix},
$$
$$
L_{\mathrm{pau},\vec e_y}=\mathsf{M}_{4L}(\vec e_y)=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_z}=\mathsf{M}_{4L}(\vec e_z)=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix},
$$
each equal to $I_2\otimes\mathsf{M}_2(\vec e_{\imath})$, with $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$:
$$
L_{\mathrm{pau},e_t}=\operatorname{diag}\bigl(I_2,I_2\bigr),\qquad
L_{\mathrm{pau},\vec e_x}=\operatorname{diag}\bigl(-i\sigma_1,-i\sigma_1\bigr),\qquad
L_{\mathrm{pau},\vec e_y}=\operatorname{diag}\bigl(-i\sigma_2,-i\sigma_2\bigr),\qquad
L_{\mathrm{pau},\vec e_z}=\operatorname{diag}\bigl(-i\sigma_3,-i\sigma_3\bigr).
$$
The visible structure of the four arrays is the structure of the three Pauli matrices: $L_{\mathrm{pau},\vec e_z}$ is diagonal because $\sigma_3$ is, $L_{\mathrm{pau},\vec e_x}$ and $L_{\mathrm{pau},\vec e_y}$ are off the diagonal inside each block because $\sigma_1$ and $\sigma_2$ are, and the factor $i$ is what makes each square $-I_4$. A general element is their linear combination,
$$
\mathsf{M}_{4L}(\tilde Q)=Q_tL_{\mathrm{pau},e_t}+Q_xL_{\mathrm{pau},\vec e_x}+Q_yL_{\mathrm{pau},\vec e_y}+Q_zL_{\mathrm{pau},\vec e_z}=I_2\otimes\mathsf{M}_2(\tilde Q).
$$

**The four right matrices.** Right multiplication is the transpose of left multiplication in the exchanged frame. Let $\mathsf S$ be the linear involution of the carrier that fixes the two idempotents and exchanges the two mixed Peirce units,
$$
\mathsf S\tilde\Pi_{\mathrm{id},\pm}=\tilde\Pi_{\mathrm{id},\pm},\qquad
\mathsf S\vec\Pi_{\mathrm{nil},+}=\vec\Pi_{\mathrm{nil},-},\qquad
\mathsf S\vec\Pi_{\mathrm{nil},-}=\vec\Pi_{\mathrm{nil},+},
$$
the permutation of the second and third canonical coordinates. Its matrix there is
$$
\mathsf S=\begin{pmatrix}1&0&0&0\\0&0&1&0\\0&1&0&0\\0&0&0&1\end{pmatrix},
$$
symmetric and involutive, $\mathsf S^{\mathsf T}=\mathsf S=\mathsf S^{-1}$, of trace $2$ and determinant $-1$; in the coefficient basis the same operator is the reflection $\operatorname{diag}(1,1,-1,1)$, which fixes $e_t,\vec e_x,\vec e_z$ and negates $\vec e_y$. It is a linear involution of the carrier, not an algebra map, not one of the sixteen basis operators and not a one-sided multiplication. Then
$$
\mathsf M_{4R}(\tilde Q)=\mathsf S\,\mathsf M_{4L}(\tilde Q)^{\mathsf T}\mathsf S^{-1},\qquad
R_{\mathrm{pau},e_{\jmath}}=\mathsf S\,{L_{\mathrm{pau},e_{\jmath}}}^{\mathsf T}\,\mathsf S^{-1},
\qquad
\mathsf{M}_{\mathrm{pau},4R}(\tilde Q)=R_{\mathrm{pau}}(\tilde Q)=\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2 .
$$
Explicitly,
$$
R_{\mathrm{pau},e_t}=\mathsf{M}_{4R}(e_t)=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
R_{\mathrm{pau},\vec e_x}=\mathsf{M}_{4R}(\vec e_x)=\begin{pmatrix}0&0&-i&0\\0&0&0&-i\\-i&0&0&0\\0&-i&0&0\end{pmatrix},
$$
$$
R_{\mathrm{pau},\vec e_y}=\mathsf{M}_{4R}(\vec e_y)=\begin{pmatrix}0&0&1&0\\0&0&0&1\\-1&0&0&0\\0&-1&0&0\end{pmatrix},\qquad
R_{\mathrm{pau},\vec e_z}=\mathsf{M}_{4R}(\vec e_z)=\begin{pmatrix}-i&0&0&0\\0&-i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}.
$$

**The same Pauli matrices, in the other slot.** The right matrices are
$$
R_{\mathrm{pau},\vec e_k}=\mathsf{M}_2(\vec e_{\imath})^{\mathsf T}\otimes I_2=\bigl(-i\sigma_{\imath}^{\mathsf T}\bigr)\otimes I_2,\qquad
R_{\mathrm{pau},e_t}=I_2\otimes I_2=\operatorname{diag}(I_2,I_2),
$$
so the entry $\bigl(-i\sigma_{\imath}^{\mathsf T}\bigr)_{rc}$ of the $2\times2$ matrix multiplies the block $I_2$ sitting in the $(r,c)$ place. The exchange of the two factors is not a transposition of the array: it moves the Pauli matrix from the diagonal blocks to the block-scaling role, and its blocks become multiples of $I_2$ instead of $I_2$-multiples of the same $2\times2$ array.

**The Pauli form of the two families.** With $\mathsf M_2(\vec e_{\imath})=-i\sigma_{\imath}$,
$$
L_{\mathrm{pau},e_t}=I_2\otimes I_2,\qquad
L_{\mathrm{pau},\vec e_k}=-i\,I_2\otimes\sigma_{\imath},\qquad
R_{\mathrm{pau},e_t}=L_{\mathrm{pau},e_t},\qquad
R_{\mathrm{pau},\vec e_x}=-i\,\sigma_1\otimes I_2,\quad
R_{\mathrm{pau},\vec e_y}=+i\,\sigma_2\otimes I_2,\quad
R_{\mathrm{pau},\vec e_z}=-i\,\sigma_3\otimes I_2 .
$$
The plus on $R_{\mathrm{pau},\vec e_y}$ is the transpose: $\sigma_2^{\mathsf T}=-\sigma_2$, while $\sigma_1$ and $\sigma_3$ are symmetric, so the right matrix carries $-i\sigma_{\imath}$ on $x$ and $z$ and $+i\sigma_{\imath}$ on $y$. The Pauli line is the evaluation of the $L$-based definition, never its replacement.

**What the exchange does, case by case.** $\sigma_1$ and $\sigma_2$ have zero diagonal, so $R_{\mathrm{pau},\vec e_x}$ and $R_{\mathrm{pau},\vec e_y}$ have both diagonal blocks zero and their two off-diagonal blocks equal to $-iI_2$. $\sigma_3$ is diagonal, so the two matrices differ only in the order of four diagonal entries,
$$
L_{\mathrm{pau},\vec e_z}=\operatorname{diag}(-i,\,i,\,-i,\,i),\qquad
R_{\mathrm{pau},\vec e_z}=\operatorname{diag}(-i,\,-i,\,i,\,i),
$$
which is the exchange written on the diagonal: the left array repeats $-i,i$ twice, the right array repeats $-i$ twice and then $i$ twice. The transposition itself leaves $R_{\mathrm{pau},\vec e_x}$ and $R_{\mathrm{pau},\vec e_z}$ as the exchange alone would give them, because $\sigma_1$ and $\sigma_3$ are symmetric, and it swaps the two off-diagonal blocks of $R_{\mathrm{pau},\vec e_y}$ because $\sigma_2$ is antisymmetric: $\sigma_2^{\mathsf T}=-\sigma_2$.

**The laws and the invariants.** Both families obey the laws of the axis-free frame, with the same side conventions,
$$
L_{\mathrm{pau}}(\tilde Q_1\tilde Q_2)=L_{\mathrm{pau}}(\tilde Q_1)L_{\mathrm{pau}}(\tilde Q_2),\qquad
R_{\mathrm{pau}}(\tilde Q_1\tilde Q_2)=R_{\mathrm{pau}}(\tilde Q_2)R_{\mathrm{pau}}(\tilde Q_1),\qquad
L_{\mathrm{pau}}(\tilde Q_1)R_{\mathrm{pau}}(\tilde Q_2)=R_{\mathrm{pau}}(\tilde Q_2)L_{\mathrm{pau}}(\tilde Q_1),
$$
and the trace and determinant are the same numbers, $\operatorname{tr}L_{\mathrm{pau}}(\tilde Q)=4Q_t$ and $\det L_{\mathrm{pau}}(\tilde Q)=\langle\tilde Q\rangle_{\natural}^2$, because they are properties of the matrix of the operator. The dagger is the star conjugate, $L_{\mathrm{pau}}(\tilde Q)^{\dagger}=L_{\mathrm{pau}}(\tilde Q^{*})$. Transposition is not the conjugation in this frame: with the exchange it gives the other family, $R_{\mathrm{pau}}(\tilde Q)=\mathsf S L_{\mathrm{pau}}(\tilde Q)^{\mathsf T}\mathsf S^{-1}$, and the conjugation reads $L_{\mathrm{pau}}(\tilde Q^{\natural})=2Q_t\mathrm I_4-L_{\mathrm{pau}}(\tilde Q)$, which is a linear expression in the element and no transpose at all. The transpose is the conjugation in the axis-free frame alone, §*The Stitch Between the Two Families*.

**The block form of the element.** Since $\mathsf{M}_2(\tilde Q)=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$ with
$$
a=Q_t-iQ_z,\qquad b=-iQ_x-Q_y,\qquad c=-iQ_x+Q_y,\qquad d=Q_t+iQ_z,
$$
the left matrix is
$$
L_{\mathrm{pau}}(\tilde Q)=\begin{pmatrix}a&b&0&0\\ c&d&0&0\\0&0&a&b\\0&0&c&d\end{pmatrix},
$$
so the algebra acts on each Peirce component by the same $2\times2$ matrix, and the two components never mix. This is the block the $2\times2$ display names, §*The $2\times2$ Pauli Representation*.

**The zero block is the point.** Every entry linking an index in $\{1,2\}$ to one in $\{3,4\}$ vanishes for every element. The Peirce frame does not block an arbitrary operator; it blocks the left copy $\mathbb{B}_L$, and the vanishing is the statement that left multiplication preserves the two Peirce components.

### The Sixteen Basis Operators in the Peirce Frame
**The sixteen basis operators, entry by entry.** The basis operators multiply left multipliers with left multipliers and right with right,
$$
L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}\,L_{\mathrm{pau},e_\rho}R_{\mathrm{pau},e_\sigma}
=L_{\mathrm{pau},e_{\imath} e_\rho}R_{\mathrm{pau},e_\sigma e_{\jmath}},
$$
so each basis operator is fixed by its left unit $e_{\imath}$ and its right unit $e_{\jmath}$, and the four left matrices and the four right matrices generate all sixteen. In blocks of $2\times2$,
$$
L_{\mathrm{pau},e_t}=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&-i\\-i&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-i&0\\0&i\end{pmatrix},
$$
$$
R_{\mathrm{pau},e_t}=\begin{pmatrix}1&0\\0&1\end{pmatrix},\qquad
R_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&-i\\-i&0\end{pmatrix},\qquad
R_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
R_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-i&0\\0&i\end{pmatrix},
$$
each a $2\times2$ block repeated twice, $I_2\otimes\mathsf{M}_2(e_{\imath})=\operatorname{diag}\bigl(\mathsf{M}_2(e_{\imath}),\mathsf{M}_2(e_{\imath})\bigr)$ for the left matrices and $\mathsf{M}_2(e_{\jmath})^{\mathsf T}\otimes I_2=\operatorname{diag}\bigl(\mathsf{M}_2(e_{\jmath})^{\mathsf T},\mathsf{M}_2(e_{\jmath})^{\mathsf T}\bigr)$ for the right ones.

**The sixteen basis operators are Kronecker products.** Combining the two tensor forms,
$$
L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}=\bigl(I_2\otimes\mathsf{M}_2(e_{\imath})\bigr)\bigl(\mathsf{M}_2(e_{\jmath})^{\mathsf T}\otimes I_2\bigr)
=\mathsf{M}_2(e_{\jmath})^{\mathsf T}\otimes\mathsf{M}_2(e_{\imath}),
$$
so each basis operator is a Kronecker product: the right unit's matrix, transposed, in the first slot, and the left unit's matrix in the second. The left factor fixes the second slot and the right factor the first, and the basis operator is the pair $(\imath,\jmath)$ read in the two slots:

| basis operator | $\mathsf{M}_2(e_{\jmath})^{\mathsf T}\otimes \mathsf{M}_2(e_{\imath})$ | basis operator | $\mathsf{M}_2(e_{\jmath})^{\mathsf T}\otimes \mathsf{M}_2(e_{\imath})$ |
|---|---|---|---|
| $L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}$ | $I_2\otimes I_2$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t}$ | $I_2\otimes \mathsf{M}_2(\vec e_y)$ |
| $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}$ | $\mathsf{M}_2(\vec e_x)^{\mathsf T}\otimes I_2$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_x}$ | $\mathsf{M}_2(\vec e_x)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_y)$ |
| $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_y}$ | $\mathsf{M}_2(\vec e_y)^{\mathsf T}\otimes I_2$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$ | $\mathsf{M}_2(\vec e_y)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_y)$ |
| $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}$ | $\mathsf{M}_2(\vec e_z)^{\mathsf T}\otimes I_2$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}$ | $\mathsf{M}_2(\vec e_z)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_y)$ |
| $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t}$ | $I_2\otimes \mathsf{M}_2(\vec e_x)$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t}$ | $I_2\otimes \mathsf{M}_2(\vec e_z)$ |
| $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_x}$ | $\mathsf{M}_2(\vec e_x)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_x)$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_x}$ | $\mathsf{M}_2(\vec e_x)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_z)$ |
| $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$ | $\mathsf{M}_2(\vec e_y)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_x)$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$ | $\mathsf{M}_2(\vec e_y)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_z)$ |
| $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_z}$ | $\mathsf{M}_2(\vec e_z)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_x)$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}$ | $\mathsf{M}_2(\vec e_z)^{\mathsf T}\otimes \mathsf{M}_2(\vec e_z)$ |

All sixteen are invertible, of rank four and of Hilbert–Schmidt norm two, because $\langle X\otimes Y\rangle_*^{1/2}=\langle X\rangle_*^{1/2}\langle Y\rangle_*^{1/2}$ and every $\mathsf{M}_2(e_{\imath})$ has norm $\sqrt2$; the only one of trace $4$ is $L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}=I_4$, and the other fifteen have trace $0$.

**The sixteen, one by one.** Written out in full:

$$
L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix},\qquad
L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&0&-i&0\\0&0&0&-i\\-i&0&0&0\\0&-i&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&0&1&0\\0&0&0&1\\-1&0&0&0\\0&-1&0&0\end{pmatrix},\qquad
L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-i&0&0&0\\0&-i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t}=\begin{pmatrix}0&-i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&0&0&-i\\0&0&-i&0\\0&i&0&0\\i&0&0&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_z}=\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&0&0&i\\0&0&-i&0\\0&i&0&0\\-i&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&1&0&0\\-1&0&0&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}=\begin{pmatrix}0&i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&i&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t}=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_x}=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\-1&0&0&0\\0&1&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}=\begin{pmatrix}0&0&-i&0\\0&0&0&i\\i&0&0&0\\0&-i&0&0\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix}
$$

Each has four nonzero entries, one in each row and each column, and in this display the nonzero entries are $\pm1$ or $\pm i$; each is invertible, of determinant $1$, of Hilbert–Schmidt norm $2$, and the sixteen are mutually orthogonal. In the axis-free display the same sixteen are real signed permutations, which is the plainest statement about them: the complex entries are a property of this display alone.

### The Pauli Form

**The Pauli form.** The matrices $I_2\otimes\mathsf{M}_2(\tilde Q)$ and $\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2$ are the two tensor forms of the same element. The first reads the element on the left, the second on the right, and the exchange $\mathsf S$ is the difference between them:
$$
\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2=\mathsf S\,\bigl(I_2\otimes\mathsf{M}_2(\tilde Q)^{\mathsf T}\bigr)\mathsf S^{-1}
=\mathsf S\,\bigl(I_2\otimes\mathsf{M}_2(\tilde Q)\bigr)^{\mathsf T}\mathsf S^{-1}.
$$
The five frame basis operators of this display, their products and their Clifford reading are in §*The Clifford Structure* and §*The Legacy Pauli Gamma Formulation*.

**No entry is read without the frame.** Another fixing condition or another order of the four basis elements gives another matrix of the same operator; the block formula holds in this display alone, and it is the reason the display is kept: the $2\times2$ image taken twice is what a reader of the matrix literature recognises. The mathematics articles of the corpus are written in this display unless they name the coefficient basis, and the physics articles are written in the axis-free one; $C_{\Pi}$ carries the one to the other. The copy and the element are what the frame does not change.

## The Switch Between the Two Frames

**One matrix, and its inverse.** The two frames are two bases of the same four-dimensional vector space, so the two displays of one operator are related by one change of matrix. Write $C_{\Pi}$ for the matrix whose columns are the coordinates of the frame vectors in the coefficient basis,
$$
C_{\Pi}=\tfrac12\begin{pmatrix}1&0&0&1\\0&i&i&0\\0&1&-1&0\\i&0&0&-i\end{pmatrix},
$$
the columns being $\tilde\Pi_{\mathrm{id},+}$, $\vec\Pi_{\mathrm{nil},+}$, $\vec\Pi_{\mathrm{nil},-}$, $\tilde\Pi_{\mathrm{id},-}$ in the order $(e_t,\vec e_x,\vec e_y,\vec e_z)$. Then for every element and every side,
$$
\boxed{\;L_{\mathrm{axf}}(\tilde Q)=C_{\Pi}\,L_{\mathrm{pau}}(\tilde Q)\,C_{\Pi}^{-1},\qquad
R_{\mathrm{axf}}(\tilde Q)=C_{\Pi}\,R_{\mathrm{pau}}(\tilde Q)\,C_{\Pi}^{-1}\;}
$$
and inversely $L_{\mathrm{pau}}(\tilde Q)=C_{\Pi}^{-1}L_{\mathrm{axf}}(\tilde Q)C_{\Pi}$, $R_{\mathrm{pau}}(\tilde Q)=C_{\Pi}^{-1}R_{\mathrm{axf}}(\tilde Q)C_{\Pi}$. The reason is one line: the ${\jmath}$-th column of a regular matrix is the coordinate column of a product, and a change of basis rewrites every coordinate column by the same matrix. Neither side changes, and both displays change by the same conjugation. The direction is the one used throughout the series: the axis-free display is the one on the left of the equality and the Peirce display is its conjugate, so a formula written in $\mathrm{axf}$ and a formula written in $\mathrm{pau}$ are carried into each other without a second convention.

**The inverse.** The inverse is
$$
C_{\Pi}^{-1}=\begin{pmatrix}1&0&0&-i\\0&-i&1&0\\0&-i&-1&0\\1&0&0&i\end{pmatrix}=2C_{\Pi}^{\dagger},
$$
so $C_{\Pi}^{\dagger}C_{\Pi}=\tfrac12\mathrm I_4$ and the change is a scaled unitary, not a unitary. Its determinant is $-\tfrac14$: the frame vectors are not normalised to modulus one, and no normalisation is imposed, because the frame is the Peirce basis and not an orthonormal basis.

**Two $2\times2$ blocks.** In $2\times2$ blocks over the splitting $(1,2)\mid(3,4)$,
$$
C_{\Pi}=\tfrac12\begin{pmatrix}
\begin{pmatrix}1&0\\0&i\end{pmatrix}&\begin{pmatrix}0&1\\i&0\end{pmatrix}\\[2pt]
\begin{pmatrix}0&1\\i&0\end{pmatrix}&\begin{pmatrix}-1&0\\0&-i\end{pmatrix}
\end{pmatrix},
\qquad
C_{\Pi}^{-1}=\begin{pmatrix}
\begin{pmatrix}1&0\\0&-i\end{pmatrix}&\begin{pmatrix}0&1\\-i&0\end{pmatrix}\\[2pt]
\begin{pmatrix}0&1\\-i&0\end{pmatrix}&\begin{pmatrix}-1&0\\0&i\end{pmatrix}
\end{pmatrix},
$$
and the two off-diagonal blocks are equal in each matrix: the switch does not mix the two Peirce components independently, it pairs them symmetrically. The block form is what makes the switch two $2\times2$ computations and not one $4\times4$ one.

**The eight unit matrices.** Apply the switch to each unit matrix, using $C_{\Pi}L_{\mathrm{axf},e_{\imath}}C_{\Pi}^{-1}=L_{\mathrm{pau},e_{\imath}}$ and $C_{\Pi}R_{\mathrm{axf},e_{\imath}}C_{\Pi}^{-1}=R_{\mathrm{pau},e_{\imath}}$. In the axis-free frame the four left matrices are real signed permutations and the four right ones are real signed permutations, and after the switch,
$$
L_{\mathrm{axf},e_t}\mapsto L_{\mathrm{pau},e_t}=\mathrm I_4,\qquad
L_{\mathrm{axf},\vec e_x}\mapsto L_{\mathrm{pau},\vec e_x},\qquad
L_{\mathrm{axf},\vec e_y}\mapsto L_{\mathrm{pau},\vec e_y},\qquad
L_{\mathrm{axf},\vec e_z}\mapsto L_{\mathrm{pau},\vec e_z},
$$
$$
R_{\mathrm{axf},e_t}\mapsto R_{\mathrm{pau},e_t}=\mathrm I_4,\qquad
R_{\mathrm{axf},\vec e_x}\mapsto R_{\mathrm{pau},\vec e_x},\qquad
R_{\mathrm{axf},\vec e_y}\mapsto R_{\mathrm{pau},\vec e_y},\qquad
R_{\mathrm{axf},\vec e_z}\mapsto R_{\mathrm{pau},\vec e_z},
$$
with the eight displays of §*The Two Tensor Factors*. The identity is the identity in both frames, and the seven others change. The two families agree on the identity and nowhere else, as they must: $L_{\mathrm{pau}}(\tilde Q)=R_{\mathrm{pau}}(\tilde Q)$ forces $\tilde Q\in\mathbb{C}e_t$.

**The sixteen basis operators, one by one.** The switch carries the basis operators one by one, and each basis operator of the Pauli frame is the conjugate of the basis operator of the same index in the axis-free frame. The sixteen expressions follow, and in each the Pauli basis operator stands on the left, the conjugation of the axis-free basis operator stands in the middle, and the computed Pauli array stands on the right:
$$
L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}=C_{\Pi}^{-1}\,L_{\mathrm{axf},e_t}R_{\mathrm{axf},e_t}\,C_{\Pi}=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}
$$

$$
L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}=C_{\Pi}^{-1}\,L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}\,C_{\Pi}=\begin{pmatrix}0&0&-i&0\\0&0&0&-i\\-i&0&0&0\\0&-i&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_y}=C_{\Pi}^{-1}\,L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_y}\,C_{\Pi}=\begin{pmatrix}0&0&1&0\\0&0&0&1\\-1&0&0&0\\0&-1&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}=C_{\Pi}^{-1}\,L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}\,C_{\Pi}=\begin{pmatrix}-i&0&0&0\\0&-i&0&0\\0&0&i&0\\0&0&0&i\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},e_t}\,C_{\Pi}=\begin{pmatrix}0&-i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&-i&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_x}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_x}\,C_{\Pi}=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}\,C_{\Pi}=\begin{pmatrix}0&0&0&-i\\0&0&-i&0\\0&i&0&0\\i&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_z}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_z}\,C_{\Pi}=\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},e_t}\,C_{\Pi}=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_x}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_x}\,C_{\Pi}=\begin{pmatrix}0&0&0&i\\0&0&-i&0\\0&i&0&0\\-i&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}\,C_{\Pi}=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&1&0&0\\-1&0&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_z}\,C_{\Pi}=\begin{pmatrix}0&i&0&0\\-i&0&0&0\\0&0&0&-i\\0&0&i&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},e_t}\,C_{\Pi}=\begin{pmatrix}-i&0&0&0\\0&i&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_x}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_x}\,C_{\Pi}=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\-1&0&0&0\\0&1&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}\,C_{\Pi}=\begin{pmatrix}0&0&-i&0\\0&0&0&i\\i&0&0&0\\0&-i&0&0\end{pmatrix}
$$

$$
L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}=C_{\Pi}^{-1}\,L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}\,C_{\Pi}=\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&-1\end{pmatrix}
$$

The sixteen equalities were checked by multiplying the three matrices of each line; the middle expression is the axis-free display of §*The Sixteen Products in This Frame* conjugated by $C_{\Pi}^{-1}$ on the left and $C_{\Pi}$ on the right, and the right-hand array is the Pauli display of §*The Sixteen Basis Operators in the Peirce Frame*. The pair $(\imath,\jmath)$ is the same operator on both sides of each line, $e_{\imath}[\,]e_{\jmath}$, so the list is a dictionary of arrays and not a table of operators. Two of the sixteen have the same array in both frames, $L_{\mathrm{axf},e_t}R_{\mathrm{axf},e_t}=L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}=\mathrm I_4$ and $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}=L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}=\operatorname{diag}(-1,1,1,-1)$, two more differ by the single sign $L_{\mathrm{axf}}=-L_{\mathrm{pau}}$ at $(t,y)$ and $(z,x)$, and the other twelve differ in their entries. The explanation is commutation: $L_{e_t}R_{e_t}=\mathrm I_4$ commutes with everything, and $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}=\operatorname{diag}(-1,1,1,-1)$ commutes with $C_{\Pi}$, since both fix the two $2\times2$ blocks that $C_{\Pi}$ pairs. The two basis operators at $(t,y)$ and $(z,x)$ are the ones that anticommute with $C_{\Pi}$, which is why their two displays differ by $-1$ and not in their entries.

**A worked element.** Take $\tilde Q=e_t+\vec e_x$, so that $Q_t=Q_x=1$ and $Q_y=Q_z=0$. In the axis-free frame,
$$
L_{\mathrm{axf}}(e_t+\vec e_x)=L_{\mathrm{axf},e_t}+L_{\mathrm{axf},\vec e_x}
=\begin{pmatrix}1&-1&0&0\\1&1&0&0\\0&0&1&-1\\0&0&1&1\end{pmatrix},
$$
and in the Peirce frame the same element reads
$$
L_{\mathrm{pau}}(e_t+\vec e_x)=\mathsf{M}_{4L}(e_t)+\mathsf{M}_{4L}(\vec e_x)=\begin{pmatrix}1&-i&0&0\\-i&1&0&0\\0&0&1&-i\\0&0&-i&1\end{pmatrix},
$$
which is the block $\mathsf{M}_2(e_t+\vec e_x)=\begin{pmatrix}1&-i\\-i&1\end{pmatrix}$ written twice. The switch is checked by multiplying, $L_{\mathrm{pau}}= C_{\Pi}^{-1}L_{\mathrm{axf}}C_{\Pi}$, and it holds entry by entry. The right displays of the same element are obtained the same way, $R_{\mathrm{pau}}(e_t+\vec e_x)=\mathsf S\,L_{\mathrm{pau}}(e_t+\vec e_x)^{\mathsf T}\mathsf S^{-1}$.

**What the switch preserves, and what it does not.** It preserves the trace, the determinant, the spectrum, the ranks of all powers, and the algebra of the sixteen basis operators: it is a conjugation, so it is an isomorphism of the ambient $M_4(\mathbb{C})$ carrying $\mathbb{B}_L$ onto $\mathbb{B}_L$ and $\mathbb{B}_R$ onto $\mathbb{B}_R$. It does not preserve the transpose dictionary, the reality of the sixteen arrays, the vanishing of the cross blocks, or the property that a matrix is a signed permutation. Those four are properties of the axis-free frame; the vanishing of the cross blocks and the tensor form are properties of the Peirce frame.

**Where the $2\times2$ display sits.** The switch moves the $4\times4$ displays and leaves the $2\times2$ image alone: $\mathsf{M}_2(\tilde Q)$ appears as a block before the switch and after it, and it never meets $C_{\Pi}$. §*The $2\times2$ Pauli Representation* and its §*The Bridge to the $4\times4$ Displays* state the consequence.

## The Clifford Structure

**The Clifford algebra is the basis operator algebra.** The sixteen basis operators $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$ are linearly independent, and their complex span is all of $M_4(\mathbb{C})$. They multiply by multiplying the left multipliers together and the right multipliers together,
$$
L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}\,L_{\mathrm{pau},e_\rho}R_{\mathrm{pau},e_\sigma}
=L_{\mathrm{pau},e_{\imath} e_\rho}R_{\mathrm{pau},e_\sigma e_{\jmath}};
$$
the result is again a left multiplication and a right multiplication, so the assignment $e_{\imath}\otimes e_{\mathrm{opp},\jmath}\mapsto L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$ is an algebra isomorphism
$$
\mathbb{B}\otimes_{\mathbb{C}}\mathbb{B}_{\mathrm{opp}}\longrightarrow M_4(\mathbb{C})\cong\mathrm{Cl}_{1,3}(\mathbb{C}).
$$
The sixteen products of the five frame basis operators span over $\mathbb{R}$ the algebra $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$, of real dimension $16$, and the sixteen basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$, the opposite real form. The full Clifford structure, odd part included, is a structure of the two-sided operators themselves; it is not an external tool, and the even part is not a limitation. The Dirac, Weyl and Majorana matrices are three presentations of the same complex algebra, related by a change of frame; a change of frame is a change of basis, not a change of object.

**The five basis operators of the frame.** The five frame basis operators are
$$
\boxed{\;iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\qquad
iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\qquad
iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\qquad
iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\qquad
-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}\;}
$$
Each is an invertible multiple of a basis operator; the left factor is invertible and the right factor a spatial unit, written $\vec e_{\mathrm{spt}(\imath)}$ with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$. The order is timelike, the three spatial, chirality. For the first and the last the left factor is $e_t$, so the basis operator collapses to a single right multiplication, $iR_{\mathrm{pau},\vec e_x}$ and $-iR_{\mathrm{pau},\vec e_z}$, and the two spellings are the same operator. In the Peirce frame the five are monomial matrices, written out in §*The Legacy Pauli Gamma Formulation*; in the axis-free frame they are $i$ times real signed permutation matrices, displayed there too, and the conjugation of §*The Switch Between the Two Frames* carries the whole basis operator algebra with it.

**The anticommutation relations.**
$$
\{iL_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}},iL_{\mathrm{pau},e_{\jmath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\jmath)}}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(iL_{\mathrm{pau},\vec e_k}R_{\mathrm{pau},\vec e_y})^2=-I_4,
$$
$$
-iR_{\mathrm{pau},\vec e_z}=i\,(iR_{\mathrm{pau},\vec e_x})(iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y})(iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y})(iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}),
$$
with $\varepsilon=(1,-1,-1,-1)$ the plain weight. No index is raised or lowered, and a contravariant index is not allowed: the metric is the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, which is the identity, and the sign is carried by the weight inside the product. The relations are unchanged by the conjugation, so the same six lines hold with the label $\mathrm{axf}$ throughout, and that is the spelling the physics articles print.

**The sixteen products are the sixteen basis operators.** The five frame basis operators are five basis operators up to a factor $i$, and the sixteen products of the five are the sixteen basis operators:

| grade | basis operators |
|---|---|
| $0$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}$ |
| $1$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}$, $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$, $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$, $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$ |
| $2$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t}$, $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_z}$, $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t}$, $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}$, $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t}$, $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}$ |
| $3$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_y}$, $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_x}$, $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_x}$, $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_x}$ |
| $4$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}$ |

Each row lists the basis operators of one grade, and the counts are $1+4+6+4+1=16$. The same sixteen lines with the label $\mathrm{axf}$ list the same sixteen operators: the grade is a property of the product and not of the display, and the physics articles read the table with $\mathrm{axf}$ labels. The frame is one frame among many: another orthogonal pair $(\beta,\delta)$ gives another five basis operators, the relations survive, and the basis operator labels do not. The proof, and the freedom in the choice of frame, are in *Operators Acting on Two Sides*, §*Composition and the Two Closures*.

**A basis operator is written as its two multipliers, never as a letter.** The basis operator is $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$, for two unit indices, and the frame basis operator of the coordinate $x_{\imath}$ is $iL_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}$ with $\mathrm{spt}(t)=x$ and $\mathrm{spt}(\varsigma_{\mathrm{spt}})=y$; the chirality basis operator is $-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}$. The arrow follows the index: $\mathrm{spt}(\imath)$ is spatial for every $\mu$, so the right multiplier of a frame basis operator always carries one, $R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}$; the left multiplier carries one only when its index is written out as spatial, as in $L_{\mathrm{pau},\vec e_k}$, while the generic $L_{\mathrm{pau},e_{\imath}}$ stays plain because ${\imath}=t$ is the scalar unit $e_t=1$. No single letter stands for a frame basis operator in either part of the corpus: a letter there collides with the basis operators and with the symmetry generators $T_a=\tfrac12\vec e_a$ of the unification articles. The factor $i$ belongs to the basis operator, so a product of two basis operators multiplies the two multipliers on each side, $iL_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}\,iL_{\mathrm{pau},e_{\jmath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\jmath)}}=-L_{\mathrm{pau},e_{\imath}}L_{\mathrm{pau},e_{\jmath}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\imath)}}R_{\mathrm{pau},\vec e_{\mathrm{spt}(\jmath)}}$, and the sign is carried by the product, not by a symbol.

**The opposite algebra is written with three letters.** The opposite of an algebra, with the product reversed, carries the superscript $\mathrm{opp}$: the reversed product is $a\cdot_{\mathrm{opp}}b=ba$, and the opposite of $\mathbb{B}$ is $\mathbb{B}_{\mathrm{opp}}$. The two-letter form $\mathrm{op}$ is not used at all, neither for the opposite algebra nor for the operator norm, which is written $\lVert A\rVert$ (*Index and Notation Conventions*, mathematical corpus, §*The Labels*). The competing norms keep their own labels, $\langle A\rangle_*^{1/2}$, $\lVert A\rVert_{\mathrm{nuc}}$, $\langle A\rangle_*^{1/2}$, $\lVert A\rVert_{*}$.

**The comparison map.** The $\mathbb{R}$-linear map $\iota_{\mathrm{Cl}}$ of the Dirac articles is read in basis operators as
$$
e_t\mapsto L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t},\qquad
\vec e_x\mapsto L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t},\qquad
\vec e_y\mapsto L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t},\qquad
\vec e_z\mapsto L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t},\qquad
i\mapsto L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z} .
$$
Its image is the real span of the eight basis operators $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_t}$ and $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},\vec e_z}$, of real dimension $8$, and it satisfies $\iota_{\mathrm{Cl}}(i\tilde Q)=L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}\,\iota_{\mathrm{Cl}}(\tilde Q)$. It is $\mathbb{R}$-linear and not $\mathbb{C}$-linear: it is the comparison with the even subalgebra of $\mathrm{Cl}_{1,3}$, not a second representation of $\mathbb{B}$. It agrees with left multiplication on the four real units and sends the scalar imaginary to right multiplication by $\vec e_z$. In the axis-free frame the same map reads $\iota_{\mathrm{Cl}}(e_{\imath})=L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_t}$ and $\iota_{\mathrm{Cl}}(i)=L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$, because the conjugation carries the whole basis operator algebra with it, and that is the spelling the physics articles print.

**The basis, read in basis operators.** On the eight real units the reading is

| $\tilde Q$ | basis operator | $\tilde Q$ | basis operator |
|---|---|---|---|
| $e_t$ | $L_{\mathrm{axf},e_t}R_{\mathrm{axf},e_t}$ | $i$ | $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$ |
| $\vec e_x$ | $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},e_t}$ | $i\vec e_x$ | $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_z}$ |
| $\vec e_y$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},e_t}$ | $i\vec e_y$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_z}$ |
| $\vec e_z$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},e_t}$ | $i\vec e_z$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}$ |

The three quaternion units become the three spacelike bivectors and the three imaginary units the three timelike bivectors, all with positive coefficients. The only minus in the reading sits on $i$ itself, $i\mapsto L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}=-i\,\omega$, and it is the freedom the correspondence carries: the sign of the pseudoscalar is a convention, and it fixes the sign of every entry in the last four rows.

**The odd part.** The reading lands in the even part. Multiplication by the fixed basis operator $iR_{\mathrm{axf},\vec e_x}$ reaches the odd part, and the two real sectors separate: $iR_{\mathrm{axf},\vec e_x}$ times the image of $\mathbb{B}_{\Psi}$ is the vector space, and $iR_{\mathrm{axf},\vec e_x}$ times the image of $\mathbb{B}_{\Phi}$ the trivector space. So a four-vector is $iR_{\mathrm{axf},\vec e_x}$ times the image of $w\in\mathbb{B}_{\Psi}$, and a trivector is $iR_{\mathrm{axf},\vec e_x}$ times the image of $w\in\mathbb{B}_{\Phi}$. The basis operator $iR_{\mathrm{axf},\vec e_x}$ is the one choice in the odd half of the reading, and it is fixed by the representation. The same holds with the Peirce label, $iR_{\mathrm{pau},\vec e_x}$ times the image of $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$.

**Lorentz generators.** For ${\imath}\neq\jmath$ the two frame basis operators anticommute, $\{iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}},iL_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}\}=0$, so the commutator is twice the product, and
$$
\sigma_{\imath\jmath}=\tfrac14\bigl[iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}},iL_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}\bigr]=\tfrac12\,iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}\,iL_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}=-\tfrac12\,L_{\mathrm{axf},e_{\imath}}L_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}
$$
is half a bivector. Read in basis operators and in biquaternions,

| generator | basis operator | biquaternion |
|---|---|---|
| $\sigma_{23}$ | $\tfrac12L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},e_t}$ | $\tfrac12\vec e_x$ |
| $\sigma_{31}$ | $\tfrac12L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},e_t}$ | $\tfrac12\vec e_y$ |
| $\sigma_{12}$ | $\tfrac12L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},e_t}$ | $\tfrac12\vec e_z$ |
| $\sigma_{01}$ | $\tfrac12L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_z}$ | $\tfrac12 i\vec e_x$ |
| $\sigma_{02}$ | $\tfrac12L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_z}$ | $\tfrac12 i\vec e_y$ |
| $\sigma_{03}$ | $\tfrac12L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}$ | $\tfrac12 i\vec e_z$ |

The spacelike generators are the half quaternion units and the boosts the half imaginary units, again with positive signs. The half is not removable: the product of two frame basis operators is the bivector and the Lorentz generator is half of it.

**Reversal, conjugation and the two traces.** Clifford reversal, reading an ordered product of frame basis operators backwards, is quaternion conjugation under the reading: reversing the image of $\tilde Q$ gives the image of $\tilde Q^{\natural}$, checked on the eight real units, where both sides carry $+$ on $e_t$ and $i$ and $-$ on the six vector units. Hence the biquaternion norm is the Clifford norm built with the reversal: the image of $\tilde Q\tilde Q^{\natural}$ is the product of the image of $\tilde Q$ with its reversal.

Two traces must not be confused. The trace of the corpus formula is taken on the $2\times2$ image, $\operatorname{Tr}\mathsf M_2(\tilde Q)$, and it equals twice the scalar part. The $4\times4$ trace of the image is $4\,\mathrm{Sc}(\tilde Q)$, complex in general, and its real part is twice the real part of the $2\times2$ trace,
$$
2\,\mathrm{Re}\operatorname{Tr}\mathsf M_2(\tilde Q)=4\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q).
$$
The identity uses $\operatorname{Tr}\mathsf M_2(\tilde Q)=2\,\mathrm{Sc}(\tilde Q)$, which is the reduction formula of §*The Isomorphism*. Both were checked on a general element with complex coefficients.

**A matrix frame is a coordinate, not an object.** The Dirac, Weyl and Majorana matrices are three bases of the same algebra, related by $\mathsf X\,(iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}})\,\mathsf X^{-1}$ with $\mathsf X$ invertible. A change of frame is a change of basis, and the normal forms are those of the sector-labelled operator $L_{\tilde Q}R_{\tilde P,\Phi}$, §*The Operator $L_{\tilde Q}R_{\tilde Q_2}$* of *Operators Acting on Two Sides*. No statement of the corpus depends on the basis written.

**The presentation is the stronger one for the corpus's purpose.** Four things are carried by the algebra and not by a chosen matrix frame. The state is an element of $\mathbb{B}$, and the left regular module is the Dirac spinor space, so no column and no minimal left ideal has to be chosen. The pairing $\operatorname{Tr}\mathsf M_2(\tilde Q_1\tilde Q_2^{*})$ and the three involutions are fixed by the algebra, whereas the Dirac adjoint needs a chosen time generator. The two real sectors $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ and the $i r'_t$ metric are part of the data. The frame is internal: it is a set of basis operators, not an array of matrices carried from outside. The Clifford algebra is recovered from these data; the data are not recovered from the algebra.

**Remark (the two coordinate frames, $\mathbb{B}$ and $\mathbb{B}_{\Phi}$).** The series has exactly two coordinate frames, and they are not to be mixed. Both are fixed, with their coordinate and their interval, in *Frame and Metric Conventions*, and neither is a matrix frame. There is one metric, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, the same in both.

- The **$\mathbb{B}$ frame** is the biquaternion space read in its own coordinate, $Q_{\imath}\in\mathbb{C}$; on the material case $Q_t=i q'_t$ and $Q_{\imath}=q_{\imath}$, so $Q_t^2=-(r'_{t})^2$. Its metric is the unit metric, $(1,1,1,1)$ on the four $Q_{\imath}$, and every basis operator of this display squares to $+I_4$.
- The **$\mathbb{B}_{\Phi}$ frame** is the material real frame, $x_0=r'_{t}$ and $x_{\imath}=q_{\imath}$, with $Q_t=i q'_t$. Its metric is the same unit metric; the interval reads $-{r'_{t}}^2+r_x^2+r_y^2+r_z^2$, and the plain weight of the basis operators is $(1,-1,-1,-1)$, which is not a metric.

The five frame basis operators are the ones of §*The Clifford Structure* in the $\mathbb{B}_{\Phi}$ frame, and their three spatial squares are $-I_4$ there. In the $\mathbb{B}$ frame the four basis operators that all square to $+I_4$ are
$$
(iR_{\mathrm{axf},\vec e_x})^2=+I_4,\qquad
(-L_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_y})^2=+I_4,\quad k=1,2,3 ,
$$
and §*The Legacy Pauli Gamma Formulation* prints the $\mathbb{B}_{\Phi}$ arrays: the $\mathbb{B}$-frame ones follow by multiplying the three spatial generators by $i$, which replaces $iL_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_y}$ by $-L_{\mathrm{axf},\vec e_k}R_{\mathrm{axf},\vec e_y}$ and leaves $iR_{\mathrm{axf},\vec e_x}$ unchanged.

The d'Alembertian is one operator, $\Box_\Phi=\partial^2/\partial R_t^2+\Delta_\Phi=\Delta_\Phi-\partial^2/\partial x_0^2$, and only its reading in the frame changes. A frame display in the series is in the $\mathbb{B}_{\Phi}$ frame unless it says otherwise. The other uses of the word are not coordinate frames: the five generators are the image of the Clifford map and are not a coordinate frame, the **axis-free** and **Peirce** frames are the two bases that fix the matrix display, and a **rest frame** is a physical observer.

**The slash is not used.** The Dirac slash is not part of the notation of the corpus. A contraction is written out with the index repeated in the same position, as the basis operator sum below for a momentum. No index is raised or lowered and no metric tensor enters: the metric of the series is the sign vector $\varepsilon$ inside the product, and $Q_t=i q'_t$ is substituted only on the material sector $\mathbb{B}_{\Phi}$. A multi-slot object is written with every slot low, in the order of its definition: row or output first, column or input second; a tetrad is frame first, world second, and a structure constant is output first. An inverse matrix is written $X^{-1}$, so the inverse metric is $(g^{-1})_{\imath\jmath}$ and never a second symbol $g_{\imath\jmath}$. In both frames the momentum contraction is a basis operator sum,
$$
\sum_{\imath} iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}p_{\imath}=i\bigl(L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}p_t+L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}p_x+L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}p_y+L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}p_z\bigr),
$$
so the frame is visible in the formula.

## The Legacy Pauli Gamma Formulation

The Pauli and gamma formulation is legacy: the reasons are explained in the article *The AXF Matrices: Axis-Free, Integer Entries*, §*Why the Pauli and the Gamma Displays Are Refused*. The generators carry no frame label: $\gamma_{\imath}$ is one set of matrices, $\gamma_0^2=I_4$ and $\gamma_{\imath}^2=-I_4$. The frame belongs to the coordinate, $Q_{\imath}$ or $x_{\imath}$, not to the array. The fifth is written $\gamma_5$ with no bracket and no frame, because it is the product of the four and not the image of a direction.

The gammas are the five frame basis operators of §*The Clifford Structure* written as arrays, and the section writes them in both frames: first the Peirce arrays, which are the ones the gamma literature prints, and then the axis-free ones, which are the display of the body. The operator behind each array is the substitution of §*The Rule on Pauli and Gamma Matrices*, $\gamma_{\imath}=iL_{e_{\imath}}R_{\vec e_{\mathrm{spt}(\imath)}}$ and $\gamma_5=-iR_{\vec e_z}$, and it is the form a body article prints.

**The five gammas.** The five Dirac matrices are two-sided operators of the frame,
$$
\boxed{\;\gamma_0=iR_{\mathrm{pau},\vec e_x}=iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x},\qquad
\gamma_1=iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y},\qquad
\gamma_2=iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y},\qquad
\gamma_3=iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y},\qquad
\gamma_5=-iR_{\mathrm{pau},\vec e_z}=-iL_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}\;}
$$

**In the Peirce frame.**
$$
\gamma_0=\begin{pmatrix}0&0&1&0\\0&0&0&1\\1&0&0&0\\0&1&0&0\end{pmatrix},\qquad
\gamma_1=\begin{pmatrix}0&0&0&1\\0&0&1&0\\0&-1&0&0\\-1&0&0&0\end{pmatrix},
$$
$$
\gamma_2=\begin{pmatrix}0&0&0&-i\\0&0&i&0\\0&i&0&0\\-i&0&0&0\end{pmatrix},\qquad
\gamma_3=\begin{pmatrix}0&0&1&0\\0&0&0&-1\\-1&0&0&0\\0&1&0&0\end{pmatrix},\qquad
\gamma_5=\begin{pmatrix}-1&0&0&0\\0&-1&0&0\\0&0&1&0\\0&0&0&1\end{pmatrix}.
$$
They satisfy $\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4$, $(\gamma_{\imath})^2=-I_4$ and $\gamma_5=i\gamma_0\gamma_1\gamma_2\gamma_3$. In the Pauli form the same five are
$$
\gamma_0=\sigma_1\otimes I_2,\qquad
\gamma_{\imath}=i\,\sigma_2\otimes\sigma_{\imath},\qquad
\gamma_5=-\sigma_3\otimes I_2 .
$$
That form is what a textbook prints, and it is what makes the five recognisable to a reader of the Dirac literature: the first and the last are one Pauli matrix repeated, the three spatial ones are a single Pauli matrix crossed with the triplet.

**In the axis-free frame.** The conjugation of §*The Switch Between the Two Frames* carries them, and there they are $i$ times real signed permutation matrices,
$$
\gamma_0=i\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},\qquad
\gamma_1=i\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix},
$$
$$
\gamma_2=i\begin{pmatrix}-1&0&0&0\\0&1&0&0\\0&0&-1&0\\0&0&0&1\end{pmatrix},\qquad
\gamma_3=i\begin{pmatrix}0&-1&0&0\\-1&0&0&0\\0&0&0&-1\\0&0&-1&0\end{pmatrix},\qquad
\gamma_5=i\begin{pmatrix}0&0&0&1\\0&0&-1&0\\0&1&0&0\\-1&0&0&0\end{pmatrix}.
$$
The entries are $\pm i$ or $0$ in both frames, and the axis-free arrays are exactly the basis operators $iR_{\mathrm{axf},\vec e_x}$, $iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}$, $iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}$, $iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}$ and $-iR_{\mathrm{axf},\vec e_z}$: the same five basis operators, drawn in the other frame. No entry marks them out from the other eleven basis operators there.

**The display, and the relation between the two.** Both arrays of each of the five are printed above, and the reason is the same for both: the Peirce array is the one a reader can compare with a textbook, and the axis-free array is the one the physics articles multiply. The two arrays of one operator are conjugates,
$$
\gamma_{\mathrm{axf},\imath}=C_{\Pi}\,\gamma_{\mathrm{pau},\imath}\,C_{\Pi}^{-1},\qquad
\gamma_{\mathrm{pau},\imath}=C_{\Pi}^{-1}\,\gamma_{\mathrm{axf},\imath}\,C_{\Pi},
$$
with $C_{\Pi}$ the change of §*The Switch Between the Two Frames*, $\det C_{\Pi}=-\tfrac14$ and $C_{\Pi}^{-1}=2C_{\Pi}^{\dagger}$. Every identity of this section holds in both displays, because a conjugation preserves products, anticommutators, traces, determinants and spectra; what it does not preserve is the reading of a single entry. In the axis-free display $\gamma_0$ is $iR_{\mathrm{axf},\vec e_x}$ and the four others are four more signed permutations times $i$, so the printed array shows nothing of the Pauli structure. The gamma map is therefore a display of the five basis operators and not the five basis operators themselves.

### The Subscript on an Element

Chirality is the subscript: an element is $L$ or $R$, and those are the two values. The chirality of an operator is its slot, and the basis operator that reads the subscript is $\mathsf{V}_{\mathrm{vol}}$ of *Special Element Conventions*, §*The Chirality Convention*, printed here $\gamma_5$ with the rest of the gamma display. The letters are the Dirac ones. In the Peirce display $\gamma_5=\operatorname{diag}(-I_2,I_2)$, so $\tilde Q_L$ is the upper block, which is $\tilde{Ξ}=(\tilde{Ξ}_{L},\tilde{Ξ}_{R})$; a display moves the entries and not the values. Every element is a sum of one of each, only the zero element is both, a product takes the letter of its right factor, and left multiplication keeps the letter. The subscript is a function of the element and of the declared frame, so an invertible element, a product and a general element carry it as well as a state.

**The three uses of the two letters.** $L_a$ and $R_b$ are the left and the right multiplier, an operator. $\mathsf M_{4L}$ and $\mathsf M_{4R}$ are the left and the right regular matrix, an array. $\tilde Q_L$, $\tilde Q_R$, $\tilde{Ξ}_{L}$ and $\tilde{Ξ}_{R}$ are the chirality of an element, and only the third applies to every element of the algebra.

**The frames do not touch the five.** These matrices are one set, the same in both coordinate frames: $\gamma_0^2=+I_4$ and $\gamma_{\imath}^2=-I_4$, with $\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4$. What a frame changes is the coordinate that feeds the derivative and the interval it forms. A formula that mixes the two metrics belongs to neither frame; the matrices carry no such label.

**The sixteen products.** The five frame basis operators are five of the sixteen products up to a factor $i$, and their products in increasing grade are the sixteen basis operators:

| grade | $\gamma$-product | Peirce basis operator | Peirce equality | axis-free basis operator |
|---|---|---|---|---|
| $0$ | $1$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},e_t}=I_4$ | $L_{\mathrm{axf},e_t}R_{\mathrm{axf},e_t}$ |
| $1$ | $\gamma_0$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}=-i\,\gamma_0$ | $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}$ |
| $1$ | $\gamma_1$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}=-i\,\gamma_1$ | $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}$ |
| $1$ | $\gamma_2$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}=-i\,\gamma_2$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}$ |
| $1$ | $\gamma_3$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}=-i\,\gamma_3$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}$ |
| $2$ | $\gamma_0\gamma_1$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_z}$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_z}=\gamma_0\gamma_1$ | $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_z}$ |
| $2$ | $\gamma_0\gamma_2$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_z}=\gamma_0\gamma_2$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_z}$ |
| $2$ | $\gamma_0\gamma_3$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_z}=\gamma_0\gamma_3$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_z}$ |
| $2$ | $\gamma_1\gamma_2$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t}$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},e_t}=\gamma_1\gamma_2$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},e_t}$ |
| $2$ | $\gamma_1\gamma_3$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t}$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},e_t}=-\gamma_1\gamma_3$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},e_t}$ |
| $2$ | $\gamma_2\gamma_3$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t}$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},e_t}=\gamma_2\gamma_3$ | $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},e_t}$ |
| $3$ | $\gamma_0\gamma_1\gamma_2$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_x}$ | $L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_x}=-i\,\gamma_0\gamma_1\gamma_2$ | $L_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_x}$ |
| $3$ | $\gamma_0\gamma_1\gamma_3$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_x}$ | $L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_x}=i\,\gamma_0\gamma_1\gamma_3$ | $L_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_x}$ |
| $3$ | $\gamma_0\gamma_2\gamma_3$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_x}$ | $L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_x}=-i\,\gamma_0\gamma_2\gamma_3$ | $L_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_x}$ |
| $3$ | $\gamma_1\gamma_2\gamma_3$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_y}$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_y}=i\,\gamma_1\gamma_2\gamma_3$ | $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_y}$ |
| $4$ | $\gamma_0\gamma_1\gamma_2\gamma_3$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}$ | $L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_z}=i\,\gamma_5=-\gamma_0\gamma_1\gamma_2\gamma_3$ | $L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$ |

Each row reads the basis operator as a unit coefficient times the $\gamma$-product; the inverse reading carries the conjugate coefficient, since $c\in\{1,-1,i,-i\}$. The last column is the same operator in the axis-free frame, and it is the one the body writes: the pair $(\imath,\jmath)$ is the same in both columns, and only the array changes.

**The Clifford reading in gammas.**
$$
e_t\mapsto I_4,\qquad
\vec e_x\mapsto\gamma_2\gamma_3,\qquad
\vec e_y\mapsto\gamma_3\gamma_1,\qquad
\vec e_z\mapsto\gamma_1\gamma_2,\qquad
i\mapsto-\gamma_0\gamma_1\gamma_2\gamma_3 .
$$
The only minus sits on $i$ itself, and it fixes the sign of the last four rows of the basis operator table. Multiplication by the fixed generator $\gamma_0$ reaches the odd part: $\gamma_0$ times the image of $\mathbb{B}_{\Psi}$ is the vector space, and $\gamma_0$ times the image of $\mathbb{B}_{\Phi}$ the trivector space.

**Lorentz generators and reversal.**
$$
\sigma_{\imath\jmath}=\tfrac14[\gamma_{\imath},\gamma_{\jmath}]=\tfrac12\gamma_{\imath}\gamma_{\jmath}\quad(\imath\neq\jmath),
$$
and Clifford reversal, $\mathrm{rev}(\gamma_{\alpha}\gamma_{\beta}\cdots\gamma_{\gamma})=\gamma_{\gamma}\cdots\gamma_{\beta}\gamma_{\alpha}$, is quaternion conjugation under the reading.

**The contractions.** In gamma notation a momentum contraction is $\sum_{\imath} \gamma_{\imath} p_{\imath}=i(L_{\mathrm{pau},e_t}R_{\mathrm{pau},\vec e_x}p_t+L_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}p_x+L_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}p_y+L_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}p_z)$, a derivative contraction is $i\sum_{\imath} \gamma_{\imath}\partial/\partial x_{\imath}$ with $x_0=q'_t$, and the same contraction in the $\mathbb{B}$ coordinate is $\sum_{\imath} \gamma_{\imath}\partial/\partial R_{\imath}$. The two differ by the coordinate, $Q_t=i q'_t$, and not by the matrices: $\partial/\partial x_{\imath}$ and $\partial/\partial R_{\imath}$ already name the frame, so the array needs no label to say which is meant. The axis-free spelling of the same sums is the one with the $\mathrm{axf}$ basis operators, and it is the one the body writes.

Over $\mathbb{R}$ the products of the five span $\mathrm{Cl}_{1,3}(\mathbb{R})\cong M_2(\mathbb{H})$ and the basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})\cong M_4(\mathbb{R})$.

**The identities the bodies cite.** In the $\gamma$ reading, with $\varepsilon=(1,-1,-1,-1)$ the sign vector of the basis operators,
$$
\{\gamma_{\imath},\gamma_{\jmath}\}=2\varepsilon_{\imath}\delta_{\imath\jmath}I_4,\qquad
(\gamma_{\imath})^2=-I_4,\qquad
\gamma_5^2=I_4,\qquad
\{\gamma_{\imath},\gamma_5\}=0,
$$
$$
[\gamma_{\imath},\gamma_{\jmath}]=2\gamma_{\imath}\gamma_{\jmath}\quad(\imath\ne\jmath),\qquad
[\gamma_a,S_{cd}]=\varepsilon_a\delta_{ac}\gamma_d-\varepsilon_a\delta_{ad}\gamma_c,\qquad
S_{cd}=\tfrac14[\gamma_c,\gamma_d],
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath})=4\varepsilon_{\imath}\delta_{\imath\jmath},\qquad
\mathrm{tr}(\gamma_5\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)=-4i\,\epsilon_{\imath\jmath\rho\sigma},
$$
$$
\mathrm{tr}(\gamma_{\imath}\gamma_{\jmath}\gamma_\rho\gamma_\sigma)
=4\bigl(\varepsilon_{\imath}\delta_{\imath\jmath}\varepsilon_\rho\delta_{\rho\sigma}
-\varepsilon_{\imath}\delta_{\imath\rho}\varepsilon_{\jmath}\delta_{\jmath\sigma}
+\varepsilon_{\imath}\delta_{\imath\sigma}\varepsilon_{\jmath}\delta_{\jmath\rho}\bigr).
$$
The contraction sums follow from the squares. No index is raised: the summed index carries the weight $\varepsilon_{\imath}$, so that $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_{\imath}=4I_4$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_{\imath}=-2\gamma_\alpha$, $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\alpha\gamma_\beta\gamma_{\imath}=4\varepsilon_\alpha\delta_{\alpha\beta}I_4$ and $\sum_{\imath}\varepsilon_{\imath}\gamma_{\imath}\gamma_\gamma\gamma_\beta\gamma_\alpha\gamma_{\imath}=2\gamma_\gamma\gamma_\beta\gamma_\alpha$.
## The $2\times2$ Pauli Representation

**Read last, and not because it is small.** The $2\times2$ display is the algebra itself, not an operator on it. It is placed last because it is best read after both $4\times4$ displays have shown what a matrix of an operator is, and because its matrices are the block of the Pauli display: the object it displays is the one the other two displays act on.

### The Isomorphism

**The map.** The isomorphism is $\mathbb{C}$-linear, multiplicative and bijective,
$$
\mathsf{M}_2:\mathbb{B}\longrightarrow M_2(\mathbb{C}),\qquad
\mathsf{M}_2(\tilde Q_1+\tilde Q_2)=\mathsf{M}_2(\tilde Q_1)+\mathsf{M}_2(\tilde Q_2),\qquad
\mathsf{M}_2(\tilde Q_1\tilde Q_2)=\mathsf{M}_2(\tilde Q_1)\mathsf{M}_2(\tilde Q_2),
$$
and it is the reading every numerical check in the corpus is performed with.

### The Four Unit Images

The images of the invertibles are fixed once, because every article depends on them agreeing:
$$
\mathsf{M}_2(e_t)=I_2,\qquad
\mathsf{M}_2(\vec e_x)=\begin{pmatrix}0&-i\\-i&0\end{pmatrix}=-i\sigma_1,\qquad
\mathsf{M}_2(\vec e_y)=\begin{pmatrix}0&-1\\1&0\end{pmatrix}=-i\sigma_2,\qquad
\mathsf{M}_2(\vec e_z)=\begin{pmatrix}-i&0\\0&i\end{pmatrix}=-i\sigma_3,
$$
with $\sigma_1,\sigma_2,\sigma_3$ the Pauli matrices of §*The Two Tensor Factors*. The central scalar is $\mathsf{M}_2(i)=iI_2$, and $\mathbb{C}$-linearity gives the Hermitian units, $\mathsf{M}_2(i\vec e_{\imath})=i\,\mathsf{M}_2(\vec e_{\imath})$. A general element is
$$
\mathsf{M}_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}
=\begin{pmatrix}a&b\\ c&d\end{pmatrix},
$$
which is the $a,b,c,d$ of §*The Two Tensor Factors*, and the reason the Pauli display has that block.

**The assignment is forced, not chosen.** $\vec e_{\imath}^2=-e_t$ requires the factor $i$ and $\vec e_x\vec e_y=\vec e_z$ fixes the sign, so neither the factor nor the sign in the three vector images could have been otherwise. A reviewer must not "correct" the assignment by making the three images real, nor by negating all three. *Introduction to the $2\times2$ Matrix Element Representation $M_2(\mathbb{C})_{\mathbb{H}}$ of Quaternions* derives both.

**No frame is needed.** The isomorphism is a map of algebras and does not depend on a frame of $\mathbb{B}$. The four matrices above are the images of the units, not the entries of a matrix read in a basis, and no Peirce family enters. The frame enters only in the two $4\times4$ displays, which read operators on the algebra.

**The trace is the trace of this image.** The Hermitian form is defined on the algebra and needs no matrix. The trace is defined only here, on the image, and it is a reading of the Hermitian form in this presentation, not a second pairing. The symbol is written on a matrix and never on an element: an element of $\mathbb{B}$ has no trace, and the trace of its image is written out,
$$
\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t .
$$
There is no abbreviation that puts an element under $\operatorname{Tr}$. Outside the matrix category the same number is written $2\,\mathrm{Sc}\tilde Q$, because there the element has only a scalar part.
$$
2\langle\tilde Q_1,\tilde Q_2\rangle_{*}=2\,\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})=\operatorname{Tr}\mathsf M_2(\tilde Q_1\tilde Q_2^{*}),\qquad 2\,\mathrm{Sc}(\tilde Q)=\operatorname{Tr}\mathsf M_2(\tilde Q),
$$

**The determinant is the norm.** The determinant of the image is the biquaternion norm, $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$, and it is multiplicative, which is what makes the matrix model compute every norm in the series. The invertibility criterion, the group of invertibles and the unit-norm group are read from it; the derivations are *Introduction to the $2\times2$ Matrix Element Representation $M_2(\mathbb{C})_{\mathbb{H}}$ of Quaternions*.

**Never conjugate the matrix entries on their own.** Conjugating the entries of $\mathsf{M}_2(\tilde Q)$ is *not* the image of any involution of the algebra: it negates the images of $\vec e_x$ and $\vec e_z$ while leaving $\mathsf{M}_2(\vec e_y)$, which has real entries, untouched, and so it destroys the sector dictionary. The four conjugations $\natural$, $\bar{\phantom{Q}}$, ${}^{*}$ and $\flat$ are evaluated through the matrix formulas recorded in *Element and Operator Representations: The Three Actions*, never by conjugating entries.

**The realisation is a convention of presentation, not of content.** The isomorphisms that preserve the subspace dictionary are the $\mathsf{M}_{2,\mathrm{S}}=S\mathsf{M}_2S^{-1}$ with $S$ $*$-unitary up to a nonzero complex scalar, and an arbitrary invertible $S$ destroys the dictionary. The practical consequence is that a mistake of translation between the algebra and its matrices is repaired **here**, by correcting the assignment or the explicit factors of $i$, and never by altering the biquaternion norm, the $i r'_t$ assignment or the sector split.

**Two models multiply.** A product of two algebras is read through the product of their images,
$$
\mathsf{M}_2\otimes\mathsf{M}_2:\ \mathbb{B}\otimes\mathbb{B}\longrightarrow M_2(\mathbb{C})\otimes M_2(\mathbb{C})\cong M_4(\mathbb{C}),
$$
and the trace factorises over the two factors, each trace taken on an image,
$$
\operatorname{Tr}\bigl(\mathsf M_2(x)\otimes\mathsf M_2(y)\bigr)=\operatorname{Tr}\mathsf M_2(x)\;\operatorname{Tr}\mathsf M_2(y),\qquad
\operatorname{Tr}\mathsf M_2(e_t)=2,\qquad \operatorname{Tr}\mathsf M_2(\vec e_{\imath})=0 .
$$
A subscript names the factor whose image is traced, $\operatorname{Tr}_\mathbb{B}\mathsf M_2(e_t)=2$ and $\operatorname{Tr}_\mathbb{B}\mathsf M_2(\vec e_{\imath})=0$, and an unsubscripted $\operatorname{Tr}$ on $\mathbb{B}\otimes\mathbb{B}$ is the trace of the $4\times4$ image: on the units $\operatorname{Tr}(\mathsf M_2(e_t)\otimes\mathsf M_2(e_t))=4$ and $\operatorname{Tr}(\mathsf M_2(\vec e_j)\otimes\mathsf M_2(\vec e_{\imath}))=0$. The two-qubit setting of the exercises is this algebra and is read with this trace; it needs no second trace convention.

**A bare $\mathsf{M}_2$ means this isomorphism and nothing else.** A plain $\mathsf{M}_2$, with no subscript, superscript or tilde, is reserved throughout the series for this isomorphism alone. The other uses a reader may meet are marked differently: $\iota$ is an abstract homomorphism on the mathematics pages and an angle in the Thomas-precession exercise, $\tilde{Ξ}=\iota\,e_t$ is the central scalar field of the Higgs articles, and $Ξ_{\tilde U}$ is the quantum channel of the gates article. None of these is the isomorphism, and a bare $\mathsf{M}_2$ is not any of them.

### The Bridge to the $4\times4$ Displays

**The block.** In the Pauli frame the left regular matrix is $I_2\otimes\mathsf{M}_2(\tilde Q)$, so the $2\times2$ image is the block of the $4\times4$ display, and the right regular matrix is $\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2$, the same block transposed in the other slot. This is the whole reason the Peirce frame earns its root: it turns a $4\times4$ operator into a $2\times2$ matrix written twice.

**The frame moves the block, not the image.** In the axis-free frame the same operator reads
$$
L_{\mathrm{axf}}(\tilde Q)=C_{\Pi}\,\bigl(I_2\otimes\mathsf{M}_2(\tilde Q)\bigr)\,C_{\Pi}^{-1},
$$
so the axis-free display is the conjugated block. The $2\times2$ image $\mathsf{M}_2(\tilde Q)$ is untouched by $C_{\Pi}$: a change of frame conjugates the $4\times4$ displays and leaves the $2\times2$ display alone.

**The determinant squares, the trace doubles.** From the block form, $\det L(\tilde Q)=\det\mathsf{M}_2(\tilde Q)^2=\langle\tilde Q\rangle_{\natural}^2$ and $\operatorname{tr}L(\tilde Q)=2\operatorname{Tr}\mathsf{M}_2(\tilde Q)=4Q_t$, in either frame. The two invariants of the operator are the invariants of the element, counted twice.

## Summary

The algebra is displayed in three ways, in the order in which the displays are built.

**The axis-free representation comes first.** Its basis is the tensor basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, its product is the multiplication table, and its two matrices are read off that table by columns:
$$
L_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&-Q_z&Q_y\\
Q_y&Q_z&Q_t&-Q_x\\
Q_z&-Q_y&Q_x&Q_t
\end{pmatrix},
\qquad
R_{\mathrm{axf}}(\tilde Q)=
\begin{pmatrix}
Q_t&-Q_x&-Q_y&-Q_z\\
Q_x&Q_t&Q_z&-Q_y\\
Q_y&-Q_z&Q_t&Q_x\\
Q_z&Q_y&-Q_x&Q_t
\end{pmatrix}.
$$
Its eight unit matrices are real signed permutations, its stitch is $R_{\mathrm{axf}}=D(L_{\mathrm{axf}})^{\mathsf T}D$ with $D=\operatorname{diag}(1,-1,-1,-1)$, its transpose is the conjugation, and its sixteen products are real. Nothing is chosen but the basis the algebra already carries. This is the display of record for the physics articles of the series, because a formula of general physics distinguishes no spatial direction.

**The Pauli representation comes second.** Its frame is the Peirce basis $(\tilde\Pi_{\mathrm{id},+},\vec\Pi_{\mathrm{nil},+},\vec\Pi_{\mathrm{nil},-},\tilde\Pi_{\mathrm{id},-})$ of the standard pair, and in it the left matrix is $I_2\otimes\mathsf{M}_2(\tilde Q)$ and the right one $\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2=\mathsf S L(\tilde Q)^{\mathsf T}\mathsf S^{-1}$. The four left matrices $L_{\mathrm{pau},e_{\imath}}$, the four right matrices $R_{\mathrm{pau},e_{\jmath}}$ and the sixteen basis operators $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$ are written out. It is the display the gamma literature prints: $\gamma_0=\sigma_1\otimes I_2$, $\gamma_{\imath}=i\sigma_2\otimes\sigma_{\imath}$ and $\gamma_5=-\sigma_3\otimes I_2$, five basis operators of the frame, written in both frames in §*The Legacy Pauli Gamma Formulation*.

**The switch comes between them, and belongs to both.** It is $C_{\Pi}$ and its inverse, of determinant $-\tfrac14$ and normalisation $C_{\Pi}^{\dagger}C_{\Pi}=\tfrac12I_4$, with $L_{\mathrm{axf}}=C_{\Pi}L_{\mathrm{pau}}C_{\Pi}^{-1}$ and $R_{\mathrm{axf}}=C_{\Pi}R_{\mathrm{pau}}C_{\Pi}^{-1}$. It is two $2\times2$ blocks, it carries the eight unit matrices and the sixteen basis operators, and it leaves the trace $4Q_t$ and the determinant $\langle\tilde Q\rangle_{\natural}^2$ alone. What it does not carry is a single entry: the transpose dictionary, the reality of the sixteen arrays and the disappearance of the cross blocks are properties of the axis-free frame, the block form and the monomial five are properties of the Peirce frame.

**The Clifford structure is the algebra of the two-sided operators.** $e_{\imath}\otimes e_{\mathrm{opp},\jmath}\mapsto L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}$ is an isomorphism onto $M_4(\mathbb{C})\cong\mathrm{Cl}_{1,3}(\mathbb{C})$, the sixteen products of the five frame basis operators span $\mathrm{Cl}_{1,3}(\mathbb{R})$ and the sixteen basis operators span $\mathrm{Cl}_{3,1}(\mathbb{R})$. The five frame basis operators are $iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}$, $iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}$, $iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}$, $iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}$ and $-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$, and a change of frame is a change of basis. The Clifford reading is the $\mathbb{R}$-linear comparison with the even subalgebra; in the axis-free frame $e_{\imath}\mapsto L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_t}$ and $i\mapsto L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$. On the eight real units it sends the three vector units to the spacelike bivectors and the three imaginary units to the timelike ones, and the odd part is reached by the fixed basis operator: $iR_{\mathrm{axf},\vec e_x}$ times the image of $\mathbb{B}_{\Psi}$ is the vector space, and $iR_{\mathrm{axf},\vec e_x}$ times the image of $\mathbb{B}_{\Phi}$ the trivector space. The Lorentz generators are half the corresponding bivectors, $\sigma_{\imath\jmath}=\tfrac12\,iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}\,iL_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}$ for ${\imath}\neq\jmath$, Clifford reversal is quaternion conjugation, and the $4\times4$ trace has real part $2\,\mathrm{Re}\operatorname{Tr}\mathsf M_2(\tilde Q)=4\,\mathrm{Re}\,\mathrm{Sc}(\tilde Q)$, twice the real part of the $2\times2$ trace.

**No five of the sixteen products are singled out in the axis-free display**, so the gamma map is a display and not a structure of the algebra; §*The Switch Between the Two Frames* pairs each of the sixteen with its Peirce array through $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}=C_{\Pi}^{-1}L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}C_{\Pi}$.

**The $2\times2$ isomorphism comes last.** It is $\mathsf{M}_2(e_t)=I_2$, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ and $\mathsf{M}_2(i)=iI_2$, forced by $\vec e_{\imath}^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, with $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$ and $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$. It needs no frame, and it is the block of the Pauli display: the change of frame moves the block and never the image. Conjugating entries on its own is not an involution of the algebra, a bare $\mathsf{M}_2$ names this isomorphism and nothing else, and the realisation is fixed up to a star-unitary change of basis and a central scalar.

**The coordinate frames are two, and neither is a matrix frame.** The $\mathbb{B}$ frame reads $Q_{\imath}$ with $Q_t=i q'_t$; the $\mathbb{B}_{\Phi}$ frame reads $x_0=r'_{t}$ and carries the printed gammas. The metric is one, the unit metric $\delta_{\imath\jmath}=(1,1,1,1)$, in both. A contraction stays in one frame, and the d'Alembertian is one operator in both.

**The subscript names the copy, and a bare $\mathsf{M}_4$ is not written.** A regular matrix carries the family letter $L$ or $R$ in its subscript and the frame label $\mathrm{axf}$ or $\mathrm{pau}$ in its caret.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$ | The isomorphism of the element; $\mathsf{M}_2(e_t)=I_2$, $\mathsf{M}_2(\vec e_{\imath})=-i\sigma_{\imath}$ |
| $\operatorname{Tr}\mathsf M_2(\tilde Q)=2Q_t$ | The trace of the image, twice the scalar part |
| $\det\mathsf{M}_2(\tilde Q)=\langle\tilde Q\rangle_{\natural}$ | The determinant, the biquaternion norm |
| $\rho_L,\rho_R$ | Left and right multiplication as linear maps, $\rho_L(\tilde Q_1)(\tilde Q_2)=\tilde Q_1\tilde Q_2$, $\rho_R(\tilde Q_1)(\tilde Q_2)=\tilde Q_2\tilde Q_1$ |
| $\mathbb{B}_L=M_4(\mathbb{C})_{\mathbb{B}_L}$ | The left copy, $\rho_L(\mathbb{B})$; $\mathbb{B}_R$ is its commutant |
| $L_{\mathrm{axf}}(\tilde Q)$, $L_{\mathrm{axf},e_{\imath}}$ | The left regular matrix and the matrix of the unit $e_{\imath}$ in the axis-free frame, the display of record |
| $R_{\mathrm{axf}}(\tilde Q)$, $R_{\mathrm{axf},e_{\imath}}$ | The right regular matrix in the axis-free frame |
| $D=\operatorname{diag}(1,-1,-1,-1)$ | The stitch of the axis-free frame, $R_{\mathrm{axf}}=D(L_{\mathrm{axf}})^{\mathsf T}D$; the Gram matrix of $\operatorname{Sc}(XY)$ there |
| $L_{\mathrm{pau}}(\tilde Q)=\mathsf{M}_{4L}(\tilde Q)=I_2\otimes\mathsf{M}_2(\tilde Q)$ | The left regular matrix in the Peirce display |
| $R_{\mathrm{pau}}(\tilde Q)=\mathsf{M}_{4R}(\tilde Q)=\mathsf{M}_2(\tilde Q)^{\mathsf T}\otimes I_2=\mathsf S\mathsf{M}_{4L}(\tilde Q)^{\mathsf T}\mathsf S^{-1}$ | The right regular matrix in the Peirce display |
| $\mathsf S$ | The exchange of $\vec\Pi_{\mathrm{nil},+}$ and $\vec\Pi_{\mathrm{nil},-}$ fixing $\tilde\Pi_{\mathrm{id},\pm}$; the swap of the second and third Peirce coordinates, $\operatorname{diag}(1,1,-1,1)$ in the coefficient basis |
| $L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_{\jmath}}$, $L_{\mathrm{pau},e_{\imath}}R_{\mathrm{pau},e_{\jmath}}$ | The sixteen basis operators in the two frames; their complex span is $M_4(\mathbb{C})\cong\mathrm{Cl}_{1,3}(\mathbb{C})$ |
| $e_{\imath}[\,]e_{\jmath}$, $L_{e_{\imath}}R_{e_{\jmath}}$ | The basis two-sided operator $X\mapsto e_{\imath} Xe_{\jmath}$ and its matrix, the basis operator |
| $c(T)$, $\ell(T)=\operatorname{rank}c(T)$ | The coefficient array of an operator $T$ in the basis of the sixteen basis operators and its length; $c(L_{\tilde Q}R_{\tilde P,\Phi})=QP^{\mathsf T}$ |
| $C_{\Pi}$ | The change between the two displays, $L_{\mathrm{axf}}=C_{\Pi}L_{\mathrm{pau}}C_{\Pi}^{-1}$; $\det C_{\Pi}=-\tfrac14$, $C_{\Pi}^{-1}=2C_{\Pi}^{\dagger}$ |
| $\tilde\Pi_{\mathrm{id},\pm}$, $\vec\Pi_{\mathrm{nil},\pm}$ | The standard pair and its two mixed units, which fix the Peirce frame |
| $iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_x}$, $iL_{\mathrm{axf},\vec e_x}R_{\mathrm{axf},\vec e_y}$, $iL_{\mathrm{axf},\vec e_y}R_{\mathrm{axf},\vec e_y}$, $iL_{\mathrm{axf},\vec e_z}R_{\mathrm{axf},\vec e_y}$, $-iL_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$ | The five frame basis operators, timelike, three spatial, chirality; the gammas in the axis-free spelling |
| $\gamma_0,\gamma_1,\gamma_2,\gamma_3,\gamma_5$ | The same five as arrays, $iR_{\mathrm{pau},\vec e_x}$, $iL_{\mathrm{pau},\vec e_x}R_{\mathrm{pau},\vec e_y}$, $iL_{\mathrm{pau},\vec e_y}R_{\mathrm{pau},\vec e_y}$, $iL_{\mathrm{pau},\vec e_z}R_{\mathrm{pau},\vec e_y}$, $-iR_{\mathrm{pau},\vec e_z}$ |
| $\tilde Q_L$, $\tilde Q_R$ | The two parts of an element, $\tfrac12(\mathrm I\mp\mathsf{V}_{\mathrm{vol}})\tilde Q$, of dimension two each; the Dirac subscript $\tilde{Ξ}_{L},\tilde{Ξ}_{R}$, available on every element |
| $\iota_{\mathrm{Cl}}$ | The $\mathbb{R}$-linear comparison with the even subalgebra; $\iota_{\mathrm{Cl}}(e_{\imath})=L_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},e_t}$, $\iota_{\mathrm{Cl}}(i)=L_{\mathrm{axf},e_t}R_{\mathrm{axf},\vec e_z}$ |
| $\sigma_{\imath\jmath}=\tfrac12\,iL_{\mathrm{axf},e_{\imath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\imath)}}\,iL_{\mathrm{axf},e_{\jmath}}R_{\mathrm{axf},\vec e_{\mathrm{spt}(\jmath)}}$ (${\imath}\neq\jmath$) | The Lorentz generators; half the bivectors of the table |

## Further Reading

- [The AXF Matrices: Axis-Free, Integer Entries](the-axf-matrices-axis-free-integer-entries.html#why-the-pauli-and-the-gamma-displays-are-refused), for the reasons the AXF matrices replace the Pauli and gamma matrices.
- [Conventions in the Biquaternion Universe](algebra-and-element-conventions.html), for the algebra and the element glyphs.
- [Conventions of the Products and the Forms](product-and-form-conventions.html), for the products the matrix product mirrors.
- [Operator and Calculus Conventions](operator-and-calculus-conventions.html), for the left and right multiplications these matrices represent.
- [Frame and Metric Conventions](frame-and-metric-conventions.html), for the two coordinate frames, their metrics and their table.
- [The Operators of the Algebra](the-operators-of-the-algebra.html), companion article, for the coefficient space and the three actions.
- [$M_4(\mathbb{C})$ Axis-Free Representation](../articles_maths/m4c-axis-free-representation.html) and [its Operators companion](../articles_maths/m4c-axis-free-representation-operators.html), for the matrices, the product, the trace, the determinant and the sixteen basis operators in the coefficient basis.
- [$M_4(\mathbb{C})$ Pauli Representation](../articles_maths/m4c-pauli-representation.html) and [its Operators companion](../articles_maths/m4c-pauli-representation-operators.html), for the Peirce frame, the switch and the same objects in it.
- [Operators Acting on Two Sides](../articles_maths/operators-acting-on-two-sides.html), for the sixteen basis operators, the frames of the normal form and the proof of the basis operator table.
- [Index and Notation Conventions](../articles_maths/index-and-notation-conventions.html), for the superscripts and the labels.
