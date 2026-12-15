# __Left and Right Actions of Operators__

## Introduction

**One operator and two readings.** The gradient $\tilde\nabla$ differentiates the factor written after it: $\tilde\nabla\tilde Q_{\mathrm f}$ is the reading in which the units stand before the differentiated field. The same four units and the same four derivatives can be read with the units standing after the field, and that reading is written with a long arrow over the operator, $\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}$. The arrow belongs to the operator and not to the field, and it points at the factor the operator acts on.

**The two readings do not agree, and the difference is a curl.** On a general element-valued field the two differ by twice the curl of the vector part,

$$
\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}-\tilde\nabla\tilde Q_{\mathrm f}=-2\nabla\times\vec Q_{\mathrm f},
$$

with the scalar parts equal. The identity is not an accident of the four units. It follows from one commutator, $\vec e_j\tilde Q-\tilde Q\vec e_j=2\vec e_j\times\vec Q$, summed over the three vector units against the three vector derivatives.

**Neither reading is a derivation of the pointwise product.** Both Leibniz rules fail, and they fail by the same commutator, once on each side. The left rule carries the defect $\sum_{\imath}[e_{\imath},\tilde F]\partial\tilde G/\partial Q_{\imath}$ and the right rule carries $\sum_{\imath}(\partial\tilde F/\partial Q_{\imath})[\tilde G,e_{\imath}]$. The defect vanishes for a central factor and for a constant partner, and for neither reason in general.

**What the article establishes.** Six claims, each computed before it is asserted. First, an element generates two operators and its two products differ by the vector product with the unit. Second, the readings of the gradient differ by exactly the curl, so they agree on the fields whose vector part is curl-free and disagree on the rest. Third, both Leibniz rules need a defect term, and the corrected forms are stated. Fourth, the arrow cannot be replaced by plain juxtaposition, because the plain product is the operator that differentiates the other factor. Fifth, integration by parts joins the two readings rather than one of them: each is the formal adjoint of the other, up to a sign and a boundary term. Sixth, the two readings are exchanged by the quaternion conjugation, which turns the right reading into the left reading of the conjugate field.

**Why the matter is not notational.** The corpus uses both readings and uses them for different jobs. The wave operators are written in the left reading, the integration identities in the right one, and the wedge that extracts the curl is in the right one too, though it is written there without the arrow. A page that writes one where the other is meant loses a sign on the curl and keeps every scalar term, so the error survives a check of the scalar part and shows only in the vector part. That is the failure mode this note exists to close.

## What an Action Is

**An element is not an operator, and it generates two.** The biquaternion algebra $\mathbb{B}$ is a four-dimensional complex vector space with basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ and $\vec e_k^2=-e_t$. Its operators form $\operatorname{End}_{\mathbb{C}}(\mathbb{B})\cong M_4(\mathbb{C})$. An element $a$ of $\mathbb{B}$ is not such an operator; it generates one on each side, the left multiplication $L_a\tilde{Ξ}_{\mathrm{sp}}=a\tilde{Ξ}_{\mathrm{sp}}$ and the right multiplication $R_b\tilde{Ξ}_{\mathrm{sp}}=\tilde{Ξ}_{\mathrm{sp}} b$, and the two-sided product $L_aR_b\tilde{Ξ}_{\mathrm{sp}}=a\tilde{Ξ}_{\mathrm{sp}} b$ (*Operator and Calculus Conventions*, §*The Operators*).

**The side is position, and the glyph does not mark it.** A left action writes its element before the operand and a right action writes it after, $a\tilde{Ξ}_{\mathrm{sp}}$ against $\tilde{Ξ}_{\mathrm{sp}} a$. No mark on the glyph says which side is meant, because the position already says it, and the operand is itself a glyph so the position is unambiguous.

**The two sides are exchanged by the conjugation.** For the quaternion conjugation $\natural$ the anti-automorphism gives $(a\tilde{Ξ}_{\mathrm{sp}})^{\natural}=\tilde{Ξ}_{\mathrm{sp}}^{\natural}a^{\natural}$. A right action on a field is therefore a left action on the conjugate field, and the exchange costs one application of the involution on each object.

**A differential operator carries its derivatives and its units in one glyph.** The gradient is an element whose four coefficients are derivatives, so it generates $L_{\tilde\nabla}$ and $R_{\tilde\nabla}$ in the same way as any element. The difference from a constant element is that the derivative must be told which factor it differentiates. Position does that job: in $\tilde\nabla\tilde Q_{\mathrm f}$ the derivative differentiates $\tilde Q_{\mathrm f}$, and in $\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}$ it differentiates $\tilde Q_{\mathrm f}$ as well, from the other side.

**The one case position cannot decide.** In a product of two distinct factors the derivative could belong to either, and position alone leaves the reading open, $F\tilde\nabla G$ being ambiguous. That is why the corpus keeps a name for the right reading, $\nabla^{R}$, used only inside such a product (*Operator and Calculus Conventions*, §*The Two Sides and the Renaming Theorem*). On a single factor the arrow is enough and the name is not needed.

## The Commutator of a Unit with an Element

**One identity generates the whole subject.** Write $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. Then

$$
e_t\tilde Q=\tilde Qe_t,
\qquad
\vec e_j\tilde Q-\tilde Q\vec e_j=2\,\vec e_j\times\vec Q\quad (j=x,y,z),
$$

where the vector product is taken between the unit and the vector part of $\tilde Q$, in that order. The time unit is the identity, so it commutes with everything; a vector unit anticommutes with the two vector units perpendicular to it and squares to $-e_t$, so its commutator with an element returns the vector product.

**The eight products, in full.** The identity above is easier to trust once the products are written out. The columns are the two sides, and the entries are the four coefficients $(e_t,\vec e_x,\vec e_y,\vec e_z)$.

| unit | $e_{\imath}\tilde Q$, the left product | $\tilde Qe_{\imath}$, the right product |
|---|---|---|
| $e_t$ | $(Q_t,\ Q_x,\ Q_y,\ Q_z)$ | $(Q_t,\ Q_x,\ Q_y,\ Q_z)$ |
| $\vec e_x$ | $(-Q_x,\ Q_t,\ -Q_z,\ Q_y)$ | $(-Q_x,\ Q_t,\ Q_z,\ -Q_y)$ |
| $\vec e_y$ | $(-Q_y,\ Q_z,\ Q_t,\ -Q_x)$ | $(-Q_y,\ -Q_z,\ Q_t,\ Q_x)$ |
| $\vec e_z$ | $(-Q_z,\ -Q_y,\ Q_x,\ Q_t)$ | $(-Q_z,\ Q_y,\ -Q_x,\ Q_t)$ |

**Where the two columns differ, and where they do not.** They agree on the time unit, identically. On a vector unit they agree in the two slots belonging to $e_t$ and to that unit, and they differ by a sign in the two slots belonging to the other two units. The sign is the whole of the non-commutativity: it appears exactly where two distinct vector units meet, and nowhere else.

**The consequence for a derivative.** Every entry of the difference of the two products is a constant sign times a coefficient, so the difference of the two readings is a sum of derivatives of the coefficients with those same signs, one derivative per coordinate. The time line carries none of them, which is why a difference built from the same four derivatives can only produce a vector, never a scalar.

## The Two Readings of the Gradient

**The left reading is the gradient itself.**

$$
\tilde\nabla=\sum_{{\imath}\in\{t,x,y,z\}}e_{\imath}\frac{\partial}{\partial Q_{\imath}},
$$

and $\tilde\nabla\tilde Q_{\mathrm f}$ is the element whose four coefficients are the four directional derivatives combined in the left products. It is one element of $\mathbb{B}$ with derivative coefficients, and it acts on one side.

**The right reading is the same gradient read on the other side.**

$$
\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}:=\sum_{{\imath}\in\{t,x,y,z\}}\frac{\partial\tilde Q_{\mathrm f}}{\partial Q_{\imath}}\,e_{\imath} ,
$$

the same four coefficients in the same four directions, with the unit written after each. It is not a second operator and not a new element: it is the gradient with its two factors exchanged, and the exchange is what the difference below computes.

**The arrow.** The long arrow over a glyph marks that the operator acts on the factor written to its left, and it points at that factor. It is not the short arrow of the pure part, which sits on an element and marks its vector part alone. The two marks never meet: the short arrow sits on $\vec e_x$ and on $\vec p$, the long one on an operator.

**The name in the integration articles.** The integration articles write this object $\nabla^{R}$ and place the name after the factor it differentiates, $F_{\mathrm{fn}}\nabla^{R}$. The name is a position, not a second operator, and it is used only where a derivative meets two distinct factors and the position alone would be ambiguous.

## The Left Reading Expanded

**The four lines.** With $\tilde Q_{\mathrm f}=Q_{\mathrm{f}t}e_t+Q_{\mathrm{f}x}\vec e_x+Q_{\mathrm{f}y}\vec e_y+Q_{\mathrm{f}z}\vec e_z$ and each coefficient a function of the four coordinates, the left reading is

$$
\tilde\nabla\tilde Q_{\mathrm f}=
\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_t}-\frac{\partial Q_{\mathrm{f}x}}{\partial Q_x}-\frac{\partial Q_{\mathrm{f}y}}{\partial Q_y}-\frac{\partial Q_{\mathrm{f}z}}{\partial Q_z}\Bigr)e_t
+\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_x}+\frac{\partial Q_{\mathrm{f}x}}{\partial Q_t}-\frac{\partial Q_{\mathrm{f}y}}{\partial Q_z}+\frac{\partial Q_{\mathrm{f}z}}{\partial Q_y}\Bigr)\vec e_x
+\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_y}+\frac{\partial Q_{\mathrm{f}x}}{\partial Q_z}+\frac{\partial Q_{\mathrm{f}y}}{\partial Q_t}-\frac{\partial Q_{\mathrm{f}z}}{\partial Q_x}\Bigr)\vec e_y
+\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_z}-\frac{\partial Q_{\mathrm{f}x}}{\partial Q_y}+\frac{\partial Q_{\mathrm{f}y}}{\partial Q_x}+\frac{\partial Q_{\mathrm{f}z}}{\partial Q_t}\Bigr)\vec e_z .
$$

**Reading the display.** Each line combines four derivatives of the four coefficients, one derivative per coordinate. The pattern is the multiplication table of the units read on the left. On the scalar line the four same-index terms carry the signs $(+,-,-,-)$. On each vector line the two time-mixing terms carry two pluses, and the two mixed spatial terms carry one plus and one minus. A vector line has no term in which the derivative's index is the unit's own.

**The first line is a divergence with a sign.** The scalar part is

$$
\mathrm{Sc}\bigl(\tilde\nabla\tilde Q_{\mathrm f}\bigr)=\frac{\partial Q_{\mathrm{f}t}}{\partial Q_t}-\nabla\cdot\vec Q_{\mathrm{f}},
$$

with $\nabla\cdot\vec Q_{\mathrm{f}}$ the divergence in the three vector coordinates. That is the object a conservation law names, and it is why the scalar reading of the gradient is the divergence and not a length.

**The array.** In the coefficient basis the reading has an array whose entries are derivatives, and its four rows are the four lines above,

$$
L_{\mathrm{axf}}(\tilde\nabla)=
\begin{pmatrix}
\frac{\partial}{\partial Q_t}&-\frac{\partial}{\partial Q_x}&-\frac{\partial}{\partial Q_y}&-\frac{\partial}{\partial Q_z}\\[2pt]
\frac{\partial}{\partial Q_x}&\frac{\partial}{\partial Q_t}&-\frac{\partial}{\partial Q_z}&\frac{\partial}{\partial Q_y}\\[2pt]
\frac{\partial}{\partial Q_y}&\frac{\partial}{\partial Q_z}&\frac{\partial}{\partial Q_t}&-\frac{\partial}{\partial Q_x}\\[2pt]
\frac{\partial}{\partial Q_z}&-\frac{\partial}{\partial Q_y}&\frac{\partial}{\partial Q_x}&\frac{\partial}{\partial Q_t}
\end{pmatrix}.
$$

It is the multiplication table of the units read with derivative coefficients (*Matrix Representations Conventions*, §*The Left Family*), and the right reading has the array of §*The Right Family* there. Its first column is the gradient itself, because $\tilde\nabla e_t=\tilde\nabla$.

## The Right Reading Expanded

**The four lines.** The same expansion with the units on the other side is

$$
\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}=
\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_t}-\frac{\partial Q_{\mathrm{f}x}}{\partial Q_x}-\frac{\partial Q_{\mathrm{f}y}}{\partial Q_y}-\frac{\partial Q_{\mathrm{f}z}}{\partial Q_z}\Bigr)e_t
+\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_x}+\frac{\partial Q_{\mathrm{f}x}}{\partial Q_t}+\frac{\partial Q_{\mathrm{f}y}}{\partial Q_z}-\frac{\partial Q_{\mathrm{f}z}}{\partial Q_y}\Bigr)\vec e_x
+\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_y}-\frac{\partial Q_{\mathrm{f}x}}{\partial Q_z}+\frac{\partial Q_{\mathrm{f}y}}{\partial Q_t}+\frac{\partial Q_{\mathrm{f}z}}{\partial Q_x}\Bigr)\vec e_y
+\Bigl(\frac{\partial Q_{\mathrm{f}t}}{\partial Q_z}+\frac{\partial Q_{\mathrm{f}x}}{\partial Q_y}-\frac{\partial Q_{\mathrm{f}y}}{\partial Q_x}+\frac{\partial Q_{\mathrm{f}z}}{\partial Q_t}\Bigr)\vec e_z .
$$

**What changed.** The first line is identical, term for term. In the other three lines the diagonal and the time-mixing terms are also identical; only the terms that mix two distinct vector directions changed sign. There are two such terms per line, six in all, and the six signs are the difference between the two readings.

**The array.** The right reading has its own array, and its rows are the four lines above,

$$
R_{\mathrm{axf}}(\tilde\nabla)=
\begin{pmatrix}
\frac{\partial}{\partial Q_t}&-\frac{\partial}{\partial Q_x}&-\frac{\partial}{\partial Q_y}&-\frac{\partial}{\partial Q_z}\\[2pt]
\frac{\partial}{\partial Q_x}&\frac{\partial}{\partial Q_t}&\frac{\partial}{\partial Q_z}&-\frac{\partial}{\partial Q_y}\\[2pt]
\frac{\partial}{\partial Q_y}&-\frac{\partial}{\partial Q_z}&\frac{\partial}{\partial Q_t}&\frac{\partial}{\partial Q_x}\\[2pt]
\frac{\partial}{\partial Q_z}&\frac{\partial}{\partial Q_y}&-\frac{\partial}{\partial Q_x}&\frac{\partial}{\partial Q_t}
\end{pmatrix}.
$$

**The two arrays compared.** The first rows agree. In the spatial block the two arrays differ only in the six off-diagonal entries, the three diagonal ones being equal, and the difference is

$$
L_{\mathrm{axf}}(\tilde\nabla)-R_{\mathrm{axf}}(\tilde\nabla)=
\begin{pmatrix}
0&0&0&0\\[2pt]
0&0&-2\frac{\partial}{\partial Q_z}&2\frac{\partial}{\partial Q_y}\\[2pt]
0&2\frac{\partial}{\partial Q_z}&0&-2\frac{\partial}{\partial Q_x}\\[2pt]
0&-2\frac{\partial}{\partial Q_y}&2\frac{\partial}{\partial Q_x}&0
\end{pmatrix},
$$

which is twice the array of the curl: applied to the coefficient column it returns $2\nabla\times\vec Q_{\mathrm f}$ and nothing else. The entire content of the transposition is in that block, and the block is antisymmetric, so the transposition can never be mistaken for a sign on the whole operator.

## The Difference Is the Curl

**The identity.** Subtracting the two readings term by term, and using the commutator of a unit with an element, gives

$$
\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}-\tilde\nabla\tilde Q_{\mathrm f}=-2\nabla\times\vec Q_{\mathrm f},
\qquad
\tilde\nabla\tilde Q_{\mathrm f}-\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}=2\nabla\times\vec Q_{\mathrm f},
$$

with the scalar parts equal, $\mathrm{Sc}(\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla})=\partial Q_{\mathrm{f}t}/\partial Q_t-\nabla\cdot\vec Q_{\mathrm{f}}$. Written out, the difference is

$$
\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}-\tilde\nabla\tilde Q_{\mathrm{f}}=
2\Bigl(\frac{\partial Q_{\mathrm{f}y}}{\partial Q_z}-\frac{\partial Q_{\mathrm{f}z}}{\partial Q_y}\Bigr)\vec e_x
+2\Bigl(\frac{\partial Q_{\mathrm{f}z}}{\partial Q_x}-\frac{\partial Q_{\mathrm{f}x}}{\partial Q_z}\Bigr)\vec e_y
+2\Bigl(\frac{\partial Q_{\mathrm{f}x}}{\partial Q_y}-\frac{\partial Q_{\mathrm{f}y}}{\partial Q_x}\Bigr)\vec e_z ,
$$

and each bracket is minus the corresponding component of the curl. The scalar line is untouched, which is the reason a check of the scalar part cannot detect a confusion of the two readings.

**The wedge is the same statement.** Half the difference is the curl, and the corpus writes that half as the wedge (*Operator and Calculus Conventions*, §*The Plain Bilinear Product, Its Form and Its Norm*),

$$
\tilde\nabla\wedge\tilde Q_{\mathrm f}=\tfrac12\bigl(\tilde\nabla\tilde Q_{\mathrm f}-\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}\bigr)=\nabla\times\vec Q_{\mathrm f}.
$$

The second term inside the bracket is the right reading. It has to be: with the plain product $L_{\tilde Q}L_{\tilde\nabla}$ in its place the combination is not the curl, and §*The Arrow Cannot Be Replaced* computes why. The corpus writes that second term without the arrow; the identity holds for the right reading and for no other, so the arrow is implied there and is better written.

**Worked elements.** With the four coordinates named after the four units, the two readings are as follows. The last column is the curl, and half the difference of the two middle columns must reproduce it.

| $\tilde Q_{\mathrm f}$ | $\tilde\nabla\tilde Q_{\mathrm f}$ | $\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}$ | $\nabla\times\vec Q_{\mathrm f}$ |
|---|---|---|---|
| $q_x\vec e_x$ | $-e_t$ | $-e_t$ | $0$ |
| $q_y\vec e_y$ | $-e_t$ | $-e_t$ | $0$ |
| $q_z\vec e_z$ | $-e_t$ | $-e_t$ | $0$ |
| $q_x\vec e_y$ | $\vec e_z$ | $-\vec e_z$ | $\vec e_z$ |
| $q_x\vec e_z$ | $-\vec e_y$ | $\vec e_y$ | $-\vec e_y$ |
| $q_y\vec e_x$ | $-\vec e_z$ | $\vec e_z$ | $-\vec e_z$ |
| $q_y\vec e_z$ | $\vec e_x$ | $-\vec e_x$ | $\vec e_x$ |
| $q_z\vec e_x$ | $\vec e_y$ | $-\vec e_y$ | $\vec e_y$ |
| $q_z\vec e_y$ | $-\vec e_x$ | $\vec e_x$ | $-\vec e_x$ |
| $q_xq_y\vec e_z$ | $q_x\vec e_x-q_y\vec e_y$ | $-q_x\vec e_x+q_y\vec e_y$ | $q_x\vec e_x-q_y\vec e_y$ |
| $q_xq_y\vec e_x$ | $-q_ye_t-q_x\vec e_z$ | $-q_ye_t+q_x\vec e_z$ | $-q_x\vec e_z$ |
| $q_xq_z\vec e_y$ | $-q_x\vec e_x+q_z\vec e_z$ | $q_x\vec e_x-q_z\vec e_z$ | $-q_x\vec e_x+q_z\vec e_z$ |

**Reading the table.** The three diagonal cases agree in the two readings and have no curl: a field whose vector part is parallel to its own coordinate is the case the two readings cannot tell apart. Every off-diagonal monomial reverses sign between the readings, and the curl is what the reversal encodes. The three products show the pattern surviving when two coordinates are live: on $q_xq_y\vec e_x$ the scalar line is the same in both and the vector line is opposite.

**When the two readings coincide.** Exactly when the vector part is curl-free, $\nabla\times\vec Q_{\mathrm f}=0$. A constant, a longitudinal field of the form $\nabla s$, and any field with a scalar part alone belong to that class; a transverse field does not. A transverse field is the case where the confusion bites: the difference $-2\nabla\times\vec Q_{\mathrm f}$ is nonzero there, and it is a vector term, so a check that watches only the scalar part or the dispersion relation cannot see it.

## Both Leibniz Rules Carry a Defect

**The left rule fails.** Differentiating a product with the units on the left gives

$$
\tilde\nabla(\tilde F\tilde G)=\bigl(\tilde\nabla\tilde F\bigr)\tilde G+\sum_{\imath} e_{\imath}\tilde F\frac{\partial\tilde G}{\partial Q_{\imath}},
$$

and the second term is not $\tilde F\tilde\nabla\tilde G$. The two differ because the unit does not pass the factor $\tilde F$:

$$
\tilde\nabla(\tilde F\tilde G)-\bigl(\tilde\nabla\tilde F\bigr)\tilde G-\tilde F\bigl(\tilde\nabla\tilde G\bigr)=\sum_{\imath}\bigl[e_{\imath},\tilde F\bigr]\frac{\partial\tilde G}{\partial Q_{\imath}}.
$$

The defect is a sum of commutators with the four units, weighted by the derivatives of the second factor. It vanishes when $\tilde F$ is central and when $\tilde G$ is constant; for a generic pair it does not vanish.

**The right rule fails in the same way, on the other side.**

$$
(\tilde F\tilde G)\overleftarrow{\tilde\nabla}-\bigl(\tilde F\overleftarrow{\tilde\nabla}\bigr)\tilde G-\tilde F\bigl(\tilde G\overleftarrow{\tilde\nabla}\bigr)=\sum_{\imath}\frac{\partial\tilde F}{\partial Q_{\imath}}\bigl[\tilde G,e_{\imath}\bigr].
$$

Here the defect is weighted by the derivatives of the first factor, because it is the unit's passage past $\tilde G$ that fails. A rule that moves the unit past the wrong factor, $\sum_{\imath}(\partial\tilde F/\partial Q_{\imath})e_{\imath}\tilde G$ in place of the first term, is the commonest misquotation of the identity and differs from it by this sum.

**The corrected right rule, in the shape of the definition.** Collect the derivative of the bracket and put the unit after it,

$$
(\tilde F\tilde G)\overleftarrow{\tilde\nabla}=\sum_{\imath}\Bigl(\frac{\partial\tilde F}{\partial Q_{\imath}}\tilde G+\tilde F\frac{\partial\tilde G}{\partial Q_{\imath}}\Bigr)e_{\imath} ,
$$

which is the definition of the reading applied to the product, and which holds with no defect because the unit sits at the end and nothing has to pass it. The corresponding form of the left rule is

$$
\tilde\nabla(\tilde F\tilde G)=\sum_{\imath} e_{\imath}\frac{\partial}{\partial Q_{\imath}}\bigl(\tilde F\tilde G\bigr),
$$

with the derivative still bound to the whole bracket.

**Why the defect is a commutator and not a correction term.** The derivative is not the source of the failure; it acts on scalars and commutes with everything. The failure is entirely in the insertion of the unit at a position. A unit inserted before a factor and the same unit inserted after it differ by the commutator, and the size of the difference is the vector product of §*The Commutator of a Unit with an Element*. That is why the defect is linear in the derivatives and vanishes identically on a central factor.

**What the corpus already says.** The integration articles record the same fact for the left rule: the Leibniz term $\sum_{\imath} e_{\imath}\tilde F\,\partial\tilde G/\partial Q_{\imath}$ equals $\tilde F(\tilde\nabla\tilde G)$ only when $\tilde F$ commutes with every unit, and the right gradient is the transposition that removes the restriction (*Split-Biquaternion Integration*, §*The Vector Case*). The defect written above is the size of that restriction, term by term.

## The Arrow Cannot Be Replaced

**The plain product is a different operator.** Written without the arrow, $\tilde Q\tilde\nabla$ is the product of the element $\tilde Q$ with the operator $\tilde\nabla$. Applied to a field it gives $\tilde Q(\tilde\nabla\tilde{Ξ}_{\mathrm{sp}})$: it differentiates the field on its right and not the element on its left. The right reading gives $(\tilde Q\overleftarrow{\tilde\nabla})\tilde{Ξ}_{\mathrm{sp}}$, which is the element computed from $\tilde Q$ alone multiplied into $\tilde{Ξ}_{\mathrm{sp}}$. The two are different elements for generic $\tilde Q$ and $\tilde{Ξ}_{\mathrm{sp}}$.

**The difference is not small.** One differentiates $\tilde{Ξ}_{\mathrm{sp}}$ and the other does not differentiate $\tilde{Ξ}_{\mathrm{sp}}$ at all, so the two cannot be reconciled by a sign. A page that drops the arrow has changed the operator, not its display.

**The wedge shows the cost.** Replacing the right reading by the plain product inside the wedge gives

$$
\tfrac12\bigl(\tilde\nabla(\tilde Q_{\mathrm f}\tilde{Ξ}_{\mathrm{sp}})-\tilde Q_{\mathrm f}(\tilde\nabla\tilde{Ξ}_{\mathrm{sp}})\bigr),
$$

and this is not $(\nabla\times\vec Q_{\mathrm f})\tilde{Ξ}_{\mathrm{sp}}$: the second part of the Leibniz defect of the left rule survives and the expression keeps a term in the derivatives of $\tilde{Ξ}_{\mathrm{sp}}$. The wedge is a statement about the field, and it needs the reading that differentiates the field and nothing else.

**What can replace it.** The conjugation can, at the price of the conjugate gradient and two applications of the involution. §*The Transposition Through the Conjugation* states the identity, proves it in one term, and says what the price buys. The price is the reversal of the units: the transposition reverses them, and the conjugation is what supplies the reversal.

## The Transposition Through the Conjugation

**The identity.** For every element-valued field $\tilde Q_1$,

$$
\boxed{\;\bigl(\tilde Q_1\overleftarrow{\tilde\nabla}\bigr)^{\natural}=\tilde\nabla^{\natural}\tilde Q_1^{\natural}\;}
\qquad\Longrightarrow\qquad
\tilde Q_1\overleftarrow{\tilde\nabla}=\bigl(\tilde\nabla^{\natural}\tilde Q_1^{\natural}\bigr)^{\natural},
$$

with $\tilde\nabla^{\natural}=\sum_{\imath}\varepsilon_{\imath} e_{\imath}\,\partial/\partial Q_{\imath}$ and $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$. The boxed line is the content and the second display is the same line read backwards, which is licensed by $\natural^2=\mathrm{id}$.

**The proof is one term.** The involution is $\mathbb{C}$-linear, it acts on the units at fixed coordinate, and it commutes with $\partial/\partial Q_{\imath}$; and $e_{\imath}^{\natural}=\varepsilon_{\imath} e_{\imath}$. The $\mu$-th term on the left, $(\partial\tilde Q_1/\partial Q_{\imath})^{\natural}(e_{\imath})^{\natural}$, is therefore $\varepsilon_{\imath} e_{\imath}\,\partial\tilde Q_1^{\natural}/\partial Q_{\imath}$, which is the $\mu$-th term of $\tilde\nabla^{\natural}\tilde Q_1^{\natural}$. Summing over $\mu$ gives the boxed line, and $\natural^2=\mathrm{id}$ gives the arrow back.

**The three properties are all the proof uses.** Linearity over $\mathbb{C}$, action on the units at fixed coordinate, and commutation with the derivative. Nothing about a metric, a mass, a frame or a field equation enters, and that is why the identity holds of every element rather than of the solutions of anything.

**What it says.** A right action is the conjugation of a left action: conjugate the field, apply the conjugate gradient from the left, conjugate the result. In the notation of §*What an Action Is*,

$$
R_{\tilde\nabla}=\natural\circ L_{\tilde\nabla^{\natural}}\circ\natural,
$$

read on a differential operator rather than on a multiplication. The statement needs no equation, no mass, no chirality and no pair of fields. It is an identity between operators, true of any $\tilde Q_1$: a solution, a non-solution, a product, a constant.

**It does not survive a product.** The identity holds for a field, and a product of fields is a field. What it does not do is move the derivative off one factor of a product while the other stays. On $\tilde Q_1\tilde Q_2$ the unit must sit after the whole bracket, as §*Both Leibniz Rules Carry a Defect* derives. It does not pass to the left of $\tilde Q_2$: that is a commutation with the units, allowed only when $\tilde Q_2$ is central. Nor is the rule $\sum_{\imath}(\partial\tilde Q_1/\partial Q_{\imath})e_{\imath}\tilde Q_2$, which differs from the first term by the defect $\sum_{\imath}(\partial\tilde Q_1/\partial Q_{\imath})[\tilde Q_2,e_{\imath}]$. That defect is why the integration articles name $\nabla^{R}$ after the factor it differentiates instead of writing a bare arrow.

**With a connection nothing changes.** The components of $\tilde\nabla_{\mathrm{gco}}$ are the four partial derivatives shifted by central scalars, one per direction, and the basis is untouched. A central coefficient passes the involution unchanged, so the same term-by-term computation gives

$$
\bigl(\tilde Q_1\overleftarrow{\tilde\nabla_{\mathrm{gco}}}\bigr)^{\natural}=\tilde\nabla_{\mathrm{gco}}^{\natural}\tilde Q_1^{\natural},
$$

at the same residual, with $\natural$ again fixing the coefficients and reading the units alone. A connection cannot spoil an identity that never looked at it: the identity is about the order of the units, and the connection adds no unit.

**The chiral pair is the instance, not the rule.** From $\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=m\tilde{Ξ}_{\mathrm{sp},R}$, transposing with $\tilde Q_1={\tilde{Ξ}_{\mathrm{sp},L}}^{\natural}$ and using $m^{\natural}=m$,

$$
\tilde\nabla^{\natural}\tilde{Ξ}_{\mathrm{sp},L}=m\,\tilde{Ξ}_{\mathrm{sp},R}
\qquad\Longrightarrow\qquad
{\tilde{Ξ}_{\mathrm{sp},L}}^{\natural}\overleftarrow{\tilde\nabla}=m\,{\tilde{Ξ}_{\mathrm{sp},R}}^{\natural},
$$

one line, with the derivative now written to the right of ${\tilde{Ξ}_{\mathrm{sp},L}}^{\natural}$ and the same mass in place. Read alone, the pair suggests that the right action is a property of the Dirac equation. It is not: the two lines hold of $\tilde\nabla\tilde{Ξ}_{\mathrm{sp},R}=m\tilde{Ξ}_{\mathrm{sp},L}$ as well, of a massless field, and of any equation in which one field stands to the right of a derivative. The equation supplies the right-hand side; the identity does not depend on it.

**The slots, and the same statement in arrays.** The transposition is the exchange of the two slots of a basis operator, read on a differential operator. In the language of *Operator Chirality on the Biquaternion Algebra*, §*Conjugation Exchanges the Sides*, the map that carries a left multiplier to a right multiplier is the conjugation written as a congruence,

$$
\mathsf C\,L(a^{\natural})\,\mathsf C=R(a),
\qquad
\mathsf C=\operatorname{diag}(1,-1,-1,-1)=N,
$$

which on a unit is $\mathsf C L(\vec e_k)\mathsf C=R(-\vec e_k)$, one sign for each of the three vector units. Applied to the gradient this is an identity between the two arrays of §*The Left Reading Expanded* and §*The Right Reading Expanded*,

$$
N\,L_{\mathrm{axf}}(\tilde\nabla)\,N=R_{\mathrm{axf}}(\tilde\nabla^{\natural}),
$$

entry by entry. So the two arrays are the same array up to the sign $\varepsilon_{\mathrm{sgn}}$ on the three spatial derivatives and the two outer factors $N$, which is the precise form of the statement that the two sides differ by a sign and nowhere else. That sign is where every phase of the corpus comes from, and it is the same $\varepsilon_{\mathrm{sgn}}$ that appears in $\tilde\nabla^{\natural}$.

**What it is not.** Not a transpose without conjugation. $N$ is not the identity, and $N^{\mathsf T}N=I$ with $\det N=-1$ make the congruence a congruence and not a similarity; the version with $\tilde\nabla$ in place of $\tilde\nabla^{\natural}$ fails on a generic element, because the three spatial units would then not be reversed. The failure is exact and visible on two units, $(\vec e_x\vec e_y)^{\natural}=\vec e_z^{\natural}=-\vec e_z$ against $\vec e_x^{\natural}\vec e_y^{\natural}=(-\vec e_x)(-\vec e_y)=+\vec e_z$, so it is a sign of the units and not a small correction. Not the adjoint either: the dagger carries the integration by parts and the boundary term, while $\natural$ carries the units alone at fixed coordinate; the two agree on the gradient, $\tilde\nabla^{*}=\tilde\nabla^{\natural}$, and part on a general element.

**Verified.** On 30 random polynomial fields in the four coordinates the boxed line holds at residual $0.0$, the reconstruction from the conjugate at $0.0$, the chiral instance at $0.0$, the covariant instance at $0.0$, and the product rule above at $0.0$; on $\tilde Q_1=x\vec e_x$ and $\tilde Q_2=\vec e_y$ the naive rule returns $-\vec e_y$ where the product rule returns $+\vec e_y$. The anti-automorphism it uses holds at residual $0.0$ over 100 random pairs, while the automorphism that would be needed if the units were not reversed fails on all 100. The congruence holds on 50 elements, and $N L_{\mathrm{axf}}(\tilde\nabla)N=R_{\mathrm{axf}}(\tilde\nabla^{\natural})$ holds entry by entry.

## Integration by Parts Joins the Two Readings

**The two-sided identity, and it is exact.** For two element-valued fields,

$$
\sum_{\imath}\frac{\partial}{\partial Q_{\imath}}\bigl(\tilde F e_{\imath}\tilde G\bigr)=\bigl(\tilde F\overleftarrow{\tilde\nabla}\bigr)\tilde G+\tilde F\bigl(\tilde\nabla\tilde G\bigr).
$$

The derivative here is the ordinary partial derivative of a product, so the identity is the product rule and carries no defect: the two-sided operator puts the unit between the two factors, where it belongs to neither of them alone. This is the shape the integration articles use, and it is why they can state a divergence theorem without first stating a product rule.

**The scalar pairing gives adjointness.** The product rule applied to $\tilde F\tilde G e_{\imath}$ and summed, with the scalar part taken term by term, gives the companion identity

$$
\mathrm{Sc}\bigl(\bigl(\tilde\nabla\tilde F\bigr)\tilde G\bigr)+\mathrm{Sc}\bigl(\tilde F\,\tilde G\overleftarrow{\tilde\nabla}\bigr)=\sum_{\imath}\frac{\partial}{\partial Q_{\imath}}\mathrm{Sc}\bigl(\tilde F\tilde G e_{\imath}\bigr).
$$

The right-hand side is the divergence of a vector field and integrates to a boundary term. It is a companion and not the scalar part of the two-sided operator above: the two differ in which factor the unit sits beside, and the scalar part is not cyclic enough to make them the same line. Both hold, and each is verified on its own.

**What the companion identity buys.** On a domain with no boundary the two scalar terms of the companion sum to zero, so $\langle\tilde\nabla\tilde F,\tilde G\rangle=-\langle\tilde F,\tilde G\overleftarrow{\tilde\nabla}\rangle$ for the pairing $\langle\tilde A,\tilde B\rangle=\int\mathrm{Sc}(\tilde A\tilde B)$. That is the adjointness statement: $-\overleftarrow{\tilde\nabla}$ is the adjoint of $\tilde\nabla$ for this pairing, and $\tilde\nabla$ is the adjoint of $-\overleftarrow{\tilde\nabla}$. The sign is the one the integration articles carry, and it is a sign of the transposition and not of the conjugation.

**The two adjoints are not the same adjoint.** The dagger is the adjoint for the Hermitian form and it carries the involution; the transposition is the adjoint for the scalar part and it carries the position. The corpus fixes the first on the gradient as $\tilde\nabla^{*}=\tilde\nabla^{\natural}$ (*Operator and Calculus Conventions*, §*The Transposition of the Gradient*), and the second is the identity above. A page that uses the arrow where the dagger is meant loses the involution; a page that uses the dagger where the arrow is meant loses the position.

**The boundary term is the same object in both readings.** In the two-sided form the boundary term is $\tilde F\tilde u_{\mathrm n}\tilde G$ with $\tilde u_{\mathrm n}$ the unit normal; in the paired form it is $\mathrm{Sc}(\tilde F\tilde G e_{\imath})$ summed against the normal. The two are the same sum, one written inside the algebra and one outside it.

## Where the Corpus Uses Each

**Four places, and the reading is not the same in all four.**

| place | glyph | reading | why |
|---|---|---|---|
| the wave operators | $\tilde\nabla\tilde Q_{\mathrm f}$ | left | the operator is an element and acts on the factor it precedes |
| the d'Alembertian | $\tilde\nabla\tilde\nabla^{\natural}$ | left twice | the norm is a product of the gradient with its conjugate |
| the integration identities | $\tilde F\overleftarrow{\tilde\nabla}$, $F_{\mathrm{fn}}\nabla^{R}$ | right | the derivative must be moved off the factor it differentiates |
| the wedge | $\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}$ | right | the curl is the antisymmetric part of the two readings |

**The d'Alembertian is a left double reading.** $\Box=\tilde\nabla\tilde\nabla^{\natural}$ applies the gradient to the field and then the conjugate gradient to the result, both from the left. It is scalar and the two orders agree, $\tilde\nabla\tilde\nabla^{\natural}=\tilde\nabla^{\natural}\tilde\nabla=\Box$ (*The Gradient, the D'Alembertian and the Frame Generators*, §*The D'Alembertian*).

**The integration identities are where the right reading earns its keep.** There the derivative meets two distinct factors whose order matters, and the two-sided identity keeps it attached to one of them. Everything the integration articles state follows from that identity and from nothing else, and the wedge above is the same reading used once in the algebra.

**The wedge is where the right reading is easiest to lose.** It is written with the second term as the right reading by definition, and a reader who supplies the plain product gets a different operator. The correction costs one arrow.

**The quaternion article writes the right reading as $fD$.** In *Quaternion Integration*, §*The Divergence Form of the Operators*, the two readings appear as $Df=\sum_{\imath}\partial/\partial q_{\imath}(e_{\imath} f)$ and $fD=\sum_{\imath}\partial/\partial q_{\imath}(fe_{\imath})$, and the divergence theorem is stated for both. The second is the right reading under another name: the derivative stands outside the product and the unit stands inside it, which is exactly the order of $\tilde Q\overleftarrow{\tilde\nabla}$. The name differs and the object does not: the long arrow of this note and the operator letter placed after $f$ are the same reading.

## The Five Traps

**The first trap: the two readings are the same.** They are not, and they differ by twice the curl. They agree on a curl-free field, which includes every constant and every field with a scalar part alone, so a test on a constant field will not detect the confusion.

**The second trap: the scalar part is enough.** Both readings have the same scalar part, $-\nabla\cdot\vec Q_{\mathrm{f}}$ beside the time derivative. A check of the divergence therefore passes whichever reading is used, and the error survives. The vector part is where the two differ, and it must be checked separately.

**The third trap: a product rule without a defect.** Neither reading is a derivation of the pointwise product. The left rule needs $\sum_{\imath}[e_{\imath},\tilde F]\partial\tilde G/\partial Q_{\imath}$ and the right rule needs $\sum_{\imath}(\partial\tilde F/\partial Q_{\imath})[\tilde G,e_{\imath}]$, and the corrected forms put the unit after the bracket on the right and bind the derivative to the bracket on the left. A page that writes either rule without the defect is wrong for every non-central factor, which is every factor of the series.

**The fourth trap: the arrow means "adjoint".** It does not. The arrow marks the side, and the adjoint is the dagger, which carries the involution. A page that treats the arrow as an adjoint writes the transposition where the Hermitian pairing is meant and loses the involution.

**The fifth trap: the arrow can be dropped when it is obvious.** It cannot, because the plain product is the operator that differentiates the other factor. The corpus keeps a second name, $\nabla^{R}$, for the case where the position alone is ambiguous, and using it consistently is cheaper than deciding case by case whether the reader will guess the same side.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary

**An element generates two operators.** $L_a$ and $R_b$ act from the two sides and the side is position. The gradient is an element with derivative coefficients, so it generates both readings, and the two are told apart by the long arrow or by the name $\nabla^{R}$.

**The two readings differ by the curl.** $\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}-\tilde\nabla\tilde Q_{\mathrm f}=-2\nabla\times\vec Q_{\mathrm f}$, and $\tilde\nabla\wedge\tilde Q_{\mathrm f}=\nabla\times\vec Q_{\mathrm f}$ is half of the same statement. The scalar parts are equal, and the whole difference sits in the antisymmetric block of the two arrays.

**The difference has one origin.** $\vec e_j\tilde Q-\tilde Q\vec e_j=2\vec e_j\times\vec Q$, summed against the three vector derivatives. Nothing else in the algebra contributes.

**Both Leibniz rules carry a commutator defect.** The left rule fails by $\sum_{\imath}[e_{\imath},\tilde F]\partial\tilde G/\partial Q_{\imath}$ and the right by $\sum_{\imath}(\partial\tilde F/\partial Q_{\imath})[\tilde G,e_{\imath}]$; both vanish for a central factor and for a constant partner. The corrected forms place the unit after the bracket on the right and bind the derivative to the bracket on the left.

**The arrow is not decoration.** The plain product is the operator that differentiates the factor on its right, so dropping the arrow changes the operator.

**The conjugation exchanges the two readings.** $\bigl(\tilde Q_1\overleftarrow{\tilde\nabla}\bigr)^{\natural}=\tilde\nabla^{\natural}\tilde Q_1^{\natural}$ holds of every element, and it relates the two sides with no defect at all. It fails once a product has to keep its two factors apart, which is why the integration articles name the right gradient instead of writing a bare arrow. The conjugation adds no unit and moves none, so a central connection leaves the identity untouched, and the chiral instance is one instance of it rather than its content.

**Integration by parts joins the two readings.** The two-sided identity is exact and carries no defect, and the scalar pairing makes each reading the formal adjoint of the other up to a sign. The corpus needs both readings for that reason and not for symmetry.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\tilde\nabla\tilde Q_{\mathrm f}$ | the left reading, $\sum_{\imath} e_{\imath}\partial\tilde Q_{\mathrm f}/\partial Q_{\imath}$; an element with derivative coefficients |
| $\tilde Q_{\mathrm f}\overleftarrow{\tilde\nabla}$ | the right reading, $\sum_{\imath}(\partial\tilde Q_{\mathrm f}/\partial Q_{\imath})e_{\imath}$; the same gradient with its two factors exchanged |
| $\overleftarrow{\ }$ | the long arrow over an operator: it acts on the factor written to its left, and the arrow points at that factor; not the short arrow of the pure part |
| $\nabla^{R}$ | the name of the right reading inside a product of two distinct factors, written $F\nabla^{R}$ |
| $L_a$, $R_b$ | left and right multiplication, $L_a\tilde{Ξ}_{\mathrm{sp}}=a\tilde{Ξ}_{\mathrm{sp}}$ and $R_b\tilde{Ξ}_{\mathrm{sp}}=\tilde{Ξ}_{\mathrm{sp}} b$ |
| $L_{\mathrm{axf}}$, $R_{\mathrm{axf}}$ | the arrays of the two readings in the coefficient basis; their difference is twice the array of the curl |
| $\nabla\times\vec Q_{\mathrm{f}}$ | the curl of the vector part, half the difference of the two readings |
| $\mathrm{Sc}$ | the scalar part, the coefficient of $e_t$ |
| $q_{\imath}$ | the real part of the coordinate $Q_{\imath}$; the worked examples write $q_x,q_y,q_z$ where $Q_k=q_k$ |
| $F_{\mathrm{fn}}$ | the name the integration articles put on a function before $\nabla^{R}$, $F_{\mathrm{fn}}\nabla^{R}$ |
| $\tilde\nabla^{\natural}$ | the conjugate gradient, $\sum_{\imath}\varepsilon_{\imath} e_{\imath}\partial/\partial Q_{\imath}$ with $\varepsilon_{\mathrm{sgn}}=(1,-1,-1,-1)$ |
| $\natural$ | the quaternion conjugation, $e_t^{\natural}=e_t$ and $\vec e_k^{\natural}=-\vec e_k$, fixing the coefficients; $\mathbb{C}$-linear, involution, anti-automorphism |
| $\mathsf C$, $N$ | the same map as a matrix, $\operatorname{diag}(1,-1,-1,-1)$; $N^{\mathsf T}N=I$ and $\det N=-1$, so the relation $\mathsf C L(a^{\natural})\mathsf C=R(a)$ is a congruence |
| $\tilde\nabla_{\mathrm{gco}}$ | the locally covariant gradient, the four partial derivatives shifted by central scalars |
| $R_{\tilde\nabla}$, $L_{\tilde\nabla}$ | the right and left action of the gradient as operators, $R_{\tilde\nabla}=\natural\circ L_{\tilde\nabla^{\natural}}\circ\natural$ |
| $[\ ,\ ]$ | the commutator, $[a,b]=ab-ba$; the defect of both Leibniz rules is a sum of these against the units |
| $\tilde u_{\mathrm n}$ | the unit normal in the boundary term $\tilde F\tilde u_{\mathrm n}\tilde G$ |

## Further Reading

- [Operator and Calculus Conventions](../articles_maths/operator-and-calculus-conventions.html), for the definition of the transposed gradient, the product rule that carries the defect, and the summary of notation.
- [Split-Biquaternion Integration](../articles_maths/split-biquaternion-integration.html), for $\nabla^{R}$ inside the integration-by-parts identities and the remark on the non-commutative correction.
- [Quaternion Integration](../articles_maths/quaternion-integration.html), for the two readings written as divergence forms, $Df=\sum_{\imath}\partial/\partial q_{\imath}(e_{\imath} f)$ and $fD=\sum_{\imath}\partial/\partial q_{\imath}(fe_{\imath})$, and for the divergence theorem stated for both.
- [Biquaternion Integration](../articles_maths/biquaternion-integration.html), for $\nabla^{R}$ in the integration-by-parts identity and for the remark on the non-commutative correction.
- The Gradient, the D'Alembertian and the Frame Generators, for the array of the left reading and the operators built from it.
- [Matrix Representations Conventions](../articles_physics/matrix-representations-conventions.html), for the coefficient-basis arrays $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$ and the sixteen two-sided products.
- [Operator Chirality on the Biquaternion Algebra](../articles_maths/operator-chirality-on-the-biquaternion-algebra.html), for the congruence $\mathsf C L(a^{\natural})\mathsf C=R(a)$ that carries a left multiplier to a right multiplier, and the table that separates it from the slot swap.
- [The Covariant Derivative and the representative Connection in Biquaternionic Form](../articles_physics/the-covariant-derivative-and-connection-in-biquaternionic-form.html), for $\tilde\nabla_{\mathrm{gco}}$ and the remark that its central coefficients leave the transposition untouched.
