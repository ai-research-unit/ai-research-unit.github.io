# __The Transposition of the Two Sides, Proved in Axis-Free Matrices__

## The Claims, and the Plan

**What is proved here.** *The Transposition of the Two Sides* states a theorem, three corollaries, two propositions and a remark, and proves them with element arithmetic. This article proves the same statements by multiplication of $4\times4$ matrices in the axis-free frame. Nothing new is asserted; every identity is the one of the parent article, and every proof below is a display of the matrices, followed by their product.

**The statements.** They are numbered, and the numbers are used throughout the article.

| | claim of the parent article |
|---|---|
| C1 | $\tau L_{\tilde Q}\tau^{-1}=R_{\tau(\tilde Q)}$ and $\tau R_{\tilde Q}\tau^{-1}=L_{\tau(\tilde Q)}$, for a reversal $\tau$ |
| C2 | $R_{\tilde Q}=\tau^{-1}L_{\tau(\tilde Q)}\tau$, and $L_{\tilde Q_1}R_{\tilde Q_2}=L_{\tilde Q_1}\tau^{-1}L_{\tau(\tilde Q_2)}\tau$ |
| C3 | conjugation by $\tau$ is multiplicative, exchanges the two families, and keeps a two-sided operator two-sided with the two sides and the two parameters exchanged |
| C4 | $R_{\tilde Q}=L_{\tilde Q}$ exactly when $\tilde Q$ is central |
| C5 | if $\tau(\tilde Q)=\tilde Q$, then $\tau(x\tilde Q)=\tilde Q\,\tau(x)$ for every $x$ |
| C6 | $R_{\tilde Q_1}R_{\tilde Q_2}=R_{\tilde Q_2\tilde Q_1}$, and the anti-representation is the representation conjugated by $\tau$ |
| C7 | the left multiplications together with $\tau$ and $\tau^{-1}$ generate every operator of the algebra |
| C8 | every $\mathbb{C}$-linear reversal is $\tau_U(x)=U\natural(x)U^{-1}$, and it is in general not an involution |
| C9 | the coefficient conjugation $\bar{\cdot}$ is not a reversal |

**The one principle that makes the article possible.** The map $\tilde Q\mapsto L_{\mathrm{axf}}(\tilde Q)$ is injective and multiplicative,

$$
L_{\mathrm{axf}}(\tilde Q_1\tilde Q_2)=L_{\mathrm{axf}}(\tilde Q_1)L_{\mathrm{axf}}(\tilde Q_2),
\qquad
L_{\mathrm{axf}}(\tilde Q)=0\iff\tilde Q=0 .
$$

An identity between elements is therefore an identity between $4\times4$ matrices, and conversely: an element **is** its left matrix.

**The notation of the switch.** The diagonal sign matrix is written $D$ here, as in *$M_4(\mathbb{C})$ Axis-Free Representation*, where it is called the switch matrix. The companion internal article *The Hermitian Pair in Components* writes the same matrix $D$.

## The Frame, and the Matrices Written Out

**The basis.** $\mathcal{E}=(e_t,\vec e_x,\vec e_y,\vec e_z)$, with

$$
\vec e_x^{2}=\vec e_y^{2}=\vec e_z^{2}=-e_t,\qquad
\vec e_x\vec e_y=\vec e_z,\quad\vec e_y\vec e_z=\vec e_x,\quad\vec e_z\vec e_x=\vec e_y,
$$

and the reverse products negated. An element is $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_{\imath}\in\mathbb{C}$.

**The left matrix.** The $\jmath$-th column is the coordinate column of $\tilde Qe_{\jmath}$:

$$
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}
\tag{1}
$$

**The right matrix.** The $\jmath$-th column is the coordinate column of $e_{\jmath}\tilde Q$:

$$
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{2}
$$

**The element is the first column of either.** $L_{\mathrm{axf}}(\tilde Q)e_1=[\tilde Q]=R_{\mathrm{axf}}(\tilde Q)e_1$, so each array determines the element.

**The two displays agree where the order is invisible.** They have the same first column, the same first row, and the same diagonal $Q_t$. They differ inside the three-by-three block, and by nothing else. That single observation is the source of every identity of the article.

**The switch matrix.**

$$
\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}
\tag{3}
$$

with $D^{2}=\mathrm I_4$, $D^{-1}=D$, $\det D=-1$. The equality $D^{-1}=D$ makes every congruence by $D$ at the same time a similarity, and that is why the invariants of the two families agree.

**The six unit matrices.** Write $S_{\imath}=L_{\mathrm{axf}}(e_{\imath})$ and $T_{\imath}=R_{\mathrm{axf}}(e_{\imath})$. Then $S_t=T_t=\mathrm I_4$, and the three vector matrices of each family are

$$
S_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix},
\quad
S_y=\begin{pmatrix}0&0&-1&0\\0&0&0&1\\1&0&0&0\\0&-1&0&0\end{pmatrix},
\quad
S_z=\begin{pmatrix}0&0&0&-1\\0&0&-1&0\\0&1&0&0\\1&0&0&0\end{pmatrix},
$$

$$
T_x=\begin{pmatrix}0&-1&0&0\\1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix},
\quad
T_y=\begin{pmatrix}0&0&-1&0\\0&0&0&-1\\1&0&0&0\\0&1&0&0\end{pmatrix},
\quad
T_z=\begin{pmatrix}0&0&0&-1\\0&0&1&0\\0&-1&0&0\\1&0&0&0\end{pmatrix}.
$$

**What the six have in common.** Each is a signed permutation matrix, each is **antisymmetric**,

$$
S_k^{\mathsf T}=-S_k,\qquad T_k^{\mathsf T}=-T_k\qquad(k=x,y,z),
\tag{4}
$$

and $S_k^{2}=T_k^{2}=-\mathrm I_4$. Property (4) is the whole proof of Step One.

**The decomposition of the two displays.** By (1) and (2),

$$
L_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4+\sum_{k\in\{x,y,z\}}Q_kS_k,
\qquad
R_{\mathrm{axf}}(\tilde Q)=Q_t\mathrm I_4+\sum_{k\in\{x,y,z\}}Q_kT_k .
\tag{5}
$$

Four matrices, four coefficients. The two families differ only in which of the two triples is used.

## Three Things That Carry the Name

**The word is overloaded, and the overload is the difficulty.** Three different objects are in play.

| object | what it acts on | symbol here | where it is used |
|---|---|---|---|
| the matrix transpose | a $4\times4$ matrix | $M\mapsto M^{\mathsf T}$ | (4), Step One, Step Two |
| the reversal | the elements of $\mathbb{B}$ | $\natural$, $\ast$, $\tau$ | C1, C2, C3, C5, C6 |
| the transport | the parameter alone | $\tilde Q\mapsto\tilde Q^{\natural}$ | C2, C4, C5 |

**What each one is.** The matrix transpose is an operation on arrays and knows nothing about the algebra. The reversal is an operation on the algebra: an additive bijection with $\tau(xy)=\tau(y)\tau(x)$. The transport is the effect of the reversal on the parameter.

**The compound sentence of the parent article, in symbols.**

$$
\underbrace{R_{\tilde Q}}_{\text{right matrix}}
=\underbrace{D}_{\text{reversal}}\;\underbrace{L_{\tilde Q}^{\mathsf T}}_{\text{transpose}}\;\underbrace{D}_{\text{reversal}} .
$$

The transpose is then replaced by a left matrix of a transported parameter, and the replacement is Step One followed by Step Two.

## Lemma: A Map on Elements Acts on Operators by Conjugation

**The statement.** Let $\tau$ be an additive bijection of $\mathbb{B}$ with matrix $S$ on coefficient columns, $[\tau(x)]=S\,[x]$, with $S$ complex and invertible for a linear $\tau$. Then for every $\mathbb{C}$-linear operator $A$,

$$
\bigl[\tau A\tau^{-1}\bigr]=S\,[A]\,S^{-1}.
\tag{6}
$$

*Proof.* Apply the composite to $y$: $\tau\bigl(A\tau^{-1}y\bigr)$, whose column is $S[A]S^{-1}[y]$. A matrix is what it does to every column.

**The antilinear case.** If $\tau$ is conjugate-linear with $[\tau(x)]=S\overline{[x]}$, then $[\tau A\tau^{-1}]=S\overline{[A]}S^{-1}$. **Conjugation of operators in the algebra is conjugation of matrices in the frame.**

**The three matrices.**

$$
\natural\longmapsto D,
\qquad
\ast\longmapsto\bigl([x]\mapsto D\overline{[x]}\bigr),
\qquad
\bar{\cdot}\longmapsto\bigl([x]\mapsto\overline{[x]}\bigr).
\tag{7}
$$

## Step One: The Transpose Is the Quaternion Conjugation

**Theorem.** $L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural})$ and $R_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=R_{\mathrm{axf}}(\tilde Q^{\natural})$.

**The transpose, written out.** Transposing (1) moves each entry to its mirrored position:

$$
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{8}
$$

**The left matrix of the transported parameter.** Putting $\tilde Q^{\natural}=Q_te_t-Q_x\vec e_x-Q_y\vec e_y-Q_z\vec e_z$ into (1):

$$
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{9}
$$

**The two displays are equal.** (8) and (9) have the same sixteen entries: the diagonal $Q_t$ is untouched, and each of the twelve off-diagonal entries has changed sign, because $S_k^{\mathsf T}=-S_k$ by (4). Hence $L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural})$.

**The right family, the same way.** Transposing (2):

$$
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&-Q_z&Q_y\\-Q_y&Q_z&Q_t&-Q_x\\-Q_z&-Q_y&Q_x&Q_t\end{pmatrix}
\tag{10}
$$

and writing (2) at the transported parameter:

$$
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&-Q_z&Q_y\\-Q_y&Q_z&Q_t&-Q_x\\-Q_z&-Q_y&Q_x&Q_t\end{pmatrix}
\tag{11}
$$

The two agree entry by entry, by $T_k^{\mathsf T}=-T_k$.

**The array is orthogonal up to the norm.** Multiplying (1) by its transpose, and the transpose by (1):

$$
\begin{pmatrix}Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0&0&0\\0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0&0\\0&0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0\\0&0&0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}\end{pmatrix}
\tag{12}
$$

$$
\begin{pmatrix}Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0&0&0\\0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0&0\\0&0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0\\0&0&0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}\end{pmatrix}
\tag{13}
$$

Both products are $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$, the quaternionic norm $\langle\tilde Q\rangle_{\natural}$, on the diagonal and nowhere else. So $L(\tilde Q)L(\tilde Q)^{\mathsf T}=L(\tilde Q)^{\mathsf T}L(\tilde Q)=\langle\tilde Q\rangle_{\natural}\mathrm I_4$: the transpose is the inverse of the array up to the norm, and a unit element gives an orthogonal array. This is the same fact as (8) read on a product.

**The same statement in coordinates.** Write $\delta$ for the Kronecker delta and $\varepsilon$ for the alternating symbol with $\varepsilon_{xyz}=1$, and write the spatial indices $k,l$. The display (1) is the four formulas

$$
L_{tt}=Q_t,\qquad L_{tk}=-Q_k,\qquad L_{kt}=Q_k,\qquad
L_{kl}=Q_t\,\delta_{kl}-\varepsilon_{klm}Q_m .
$$

Transposition exchanges $L_{{\imath}{\jmath}}$ with $L_{{\jmath}{\imath}}$, which keeps the four diagonal entries and negates all twelve others,

$$
L^{\mathsf T}_{tt}=Q_t,\qquad
L^{\mathsf T}_{tk}=L_{kt}=Q_k,\qquad
L^{\mathsf T}_{kt}=L_{tk}=-Q_k,\qquad
L^{\mathsf T}_{kl}=L_{lk}=Q_t\,\delta_{kl}+\varepsilon_{klm}Q_m ,
$$

using $\varepsilon_{lkm}=-\varepsilon_{klm}$. These are the four formulas above with $Q_k$ replaced by $-Q_k$.

**Two reasons, and which one belongs where.** *$M_4(\mathbb{C})$ Axis-Free Representation* writes the sign pattern $s_{\imath} s_{\jmath}$ beside this identity. That pattern is the rule of the **congruence** of Step Two, where each entry is read at the transposed position; applied to the transpose alone it does not hold, because in (1) every one of the six off-diagonal pairs carries opposite signs, including the pairs inside the vector block, where $s_{\imath} s_{\jmath}=+1$. The reason of the transpose itself is (4).

## Step Two: The Right Matrix Is the Left Matrix of the Transported Element

**Theorem.** $R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D$.

**The multiplication on the left.** Multiply (3) by (8), the sign matrix on the left of the transpose. Row $t$ is kept and the three spatial rows change sign:

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\text{(3)}}
\;\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{\text{(8)}}
\;=\;
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&-Q_z&Q_y\\Q_y&Q_z&-Q_t&-Q_x\\Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}
\tag{14}
$$

**The multiplication on the right alone.** Multiply (8) by (3) on the right. Column $t$ is kept and the three spatial columns change sign:

$$
\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{\text{(8)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\text{(3)}}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\-Q_x&-Q_t&-Q_z&Q_y\\-Q_y&Q_z&-Q_t&-Q_x\\-Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}
\tag{15}
$$

**Both multiplications.** Multiply (14) by (3) on the right, which restores the two mixed entries and negates the two entries of the spatial block:

$$
\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&-Q_z&Q_y\\Q_y&Q_z&-Q_t&-Q_x\\Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}}_{\text{(14)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\text{(3)}}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{16}
$$

**The result is the right matrix.** Comparing (16) with (2) entry by entry, the sixteen entries agree: the diagonal $Q_t$, the six mixed entries $-Q_k$ in the scalar row and $Q_k$ in the scalar column, and the spatial block $Q_t\delta_{kl}+\varepsilon_{klm}Q_m$. Hence

$$
D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D=R_{\mathrm{axf}}(\tilde Q),
\tag{17}
$$

which is the theorem.

**Why each factor does what it does.** The left factor multiplies the entry at $({\imath},{\jmath})$ by $s_{\imath}$ and the right factor by $s_{\jmath}$, so the congruence multiplies the entry at $({\imath},{\jmath})$ by $s_{\imath} s_{\jmath}$. That factor is $+1$ when the two indices agree in kind — both scalar or both spatial — and $-1$ when exactly one of them is the scalar slot. Hence the congruence negates the six mixed entries of the transpose and leaves its diagonal and its spatial block alone, which is exactly the difference between (1) and (2).

**The same statement with the parameter carried.** Substituting (9) into the congruence,

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{L(\tilde Q^{\natural})}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{18}
$$

and (18) is (2) again, by the same entry comparison. This is the form used below, because the parameter stands still and the switch moves.

**And the same statement read on the units.** $D\,S_k\,D=-T_k$ for each direction: the congruence negates the two mixed entries of $S_k$ and keeps its two spatial entries, and that is $-T_k$ at all four positions. Hence, applying the congruence term by term to (5),

$$
D\,L_{\mathrm{axf}}(\tilde Q^{\natural})\,D
=D\Bigl(Q_t\mathrm I_4-\sum_{k\in\{x,y,z\}}Q_kS_k\Bigr)D
=Q_t\mathrm I_4+\sum_{k\in\{x,y,z\}}Q_kT_k
=R_{\mathrm{axf}}(\tilde Q).
$$

**The mechanism in one sentence.** The reversal negates the vector part of the parameter, the right family acts with the vector part of the opposite sign, and the matrix $D$ is the map that negates the vector coordinates; so conjugating the left matrix by the matrix of the reversal produces the right matrix.

## Step Three: Conjugation by the Reversal

**The theorem, for $\natural$.** By (6) with $S=D$, and by (18),

$$
\bigl[\natural\,L_{\tilde Q}\,\natural^{-1}\bigr]=D\,L_{\mathrm{axf}}(\tilde Q)\,D=R_{\mathrm{axf}}(\tilde Q^{\natural}),
$$

that is $\natural L_{\tilde Q}\natural=R_{\tilde Q^{\natural}}$, which is C1 for $\tau=\natural$.

**The multiplication on the left of the untransposed matrix.**

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\-Q_x&-Q_t&Q_z&-Q_y\\-Q_y&-Q_z&-Q_t&Q_x\\-Q_z&Q_y&-Q_x&-Q_t\end{pmatrix}
\tag{19}
$$

**The multiplication on the right.**

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&Q_z&-Q_y\\Q_y&-Q_z&-Q_t&Q_x\\Q_z&Q_y&-Q_x&-Q_t\end{pmatrix}
\tag{20}
$$

**Both, which is the congruence.** The scalar row and the scalar column are negated twice and come back, and the spatial block is negated twice and comes back:

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\-Q_x&-Q_t&Q_z&-Q_y\\-Q_y&-Q_z&-Q_t&Q_x\\-Q_z&Q_y&-Q_x&-Q_t\end{pmatrix}}_{\text{(19)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&-Q_z&Q_y\\-Q_y&Q_z&Q_t&-Q_x\\-Q_z&-Q_y&Q_x&Q_t\end{pmatrix}
\tag{21}
$$

and (21) is (11), the right matrix of the transported parameter. Hence

$$
D\,L_{\mathrm{axf}}(\tilde Q)\,D=R_{\mathrm{axf}}(\tilde Q^{\natural}).
\tag{22}
$$

**The right family, the same way.** Two multiplications and their composite:

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{R(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\-Q_x&-Q_t&-Q_z&Q_y\\-Q_y&Q_z&-Q_t&-Q_x\\-Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}
\tag{23}
$$

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{R(\tilde Q)}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&-Q_z&Q_y\\Q_y&Q_z&-Q_t&-Q_x\\Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}
\tag{24}
$$

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\-Q_x&-Q_t&-Q_z&Q_y\\-Q_y&Q_z&-Q_t&-Q_x\\-Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}}_{\text{(23)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{25}
$$

and (25) is (9), so $D\,R_{\mathrm{axf}}(\tilde Q)\,D=L_{\mathrm{axf}}(\tilde Q^{\natural})$.

**Read on the entries.** The entry of $D\,L\,D$ at $({\imath},{\jmath})$ is $s_{\imath} s_{\jmath} L_{{\imath}{\jmath}}$: the diagonal and the spatial block are untouched and the six mixed entries change sign. That is $R_{\mathrm{axf}}(\tilde Q^{\natural})$ entry by entry, because its mixed entries are $-Q_k^{\natural}=+Q_k$ and $Q_k^{\natural}=-Q_k$, the negated mixed entries of (1), and its spatial block is $Q_t\delta_{kl}+\varepsilon_{klm}Q^{\natural}_m=Q_t\delta_{kl}-\varepsilon_{klm}Q_m$, the block of (1) itself.

**The right factor alone (C2).** The boxed identity of the parent article is $R_{\tilde Q}=\natural^{-1}L_{\natural\tilde Q}\natural$. Since $\natural$ is an involution, $\natural^{-1}=\natural$, and (18) **is** that identity read in the frame. The element-level proof solves the conjugation theorem for the right factor; the matrix statement does not need solving, because it puts the right multiplication on the left from the start.

**The invariants agree, the entries do not.** Because $D^{-1}=D$, (18) is a similarity and not merely a congruence, so the characteristic polynomial, the trace, the determinant and the rank of $L_{\mathrm{axf}}(\tilde Q^{\natural})$ and of $R_{\mathrm{axf}}(\tilde Q)$ coincide. In both the trace is $4Q_t$ and the determinant is $\langle\tilde Q\rangle_{\natural}^{2}$. The entries are another matter: the two matrices have the same diagonal and the same three-by-three block, and they differ at the six mixed entries.

**C3, in the same language.** Multiplication of matrices is associative, so $M\mapsto DMD$ is multiplicative; it maps the left copy onto the right copy and back, by (18); and applied to a two-sided product,

$$
D\,L_{\mathrm{axf}}(\tilde Q_1)R_{\mathrm{axf}}(\tilde Q_2)\,D
=\bigl(DL_{\mathrm{axf}}(\tilde Q_1)D\bigr)\bigl(DR_{\mathrm{axf}}(\tilde Q_2)D\bigr)
=R_{\mathrm{axf}}(\tilde Q_1^{\natural})L_{\mathrm{axf}}(\tilde Q_2^{\natural}),
$$

because $D^{2}=\mathrm I_4$ supplies the missing factor between the two congruences. The two sides have exchanged and the two parameters have been transported.

## Step Four: The Star Case

**The matrix of $\ast$.** By (7), $\ast$ acts on coefficient columns by $[x]\mapsto D\overline{[x]}$. Since $\ast$ is an involution, (6) for the antilinear case gives $\bigl[\ast\,A\,\ast^{-1}\bigr]=D\,\overline{[A]}\,D$.

**The entrywise conjugate of the left matrix.** Conjugating every entry of (1) conjugates the four coefficients and leaves the signs alone:

$$
\begin{pmatrix}\bar Q_t&-\bar Q_x&-\bar Q_y&-\bar Q_z\\\bar Q_x&\bar Q_t&-\bar Q_z&\bar Q_y\\\bar Q_y&\bar Q_z&\bar Q_t&-\bar Q_x\\\bar Q_z&-\bar Q_y&\bar Q_x&\bar Q_t\end{pmatrix}
\tag{26}
$$

**The multiplication on the left by the sign matrix.**

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\text{(3)}}
\;\underbrace{\begin{pmatrix}\bar Q_t&-\bar Q_x&-\bar Q_y&-\bar Q_z\\\bar Q_x&\bar Q_t&-\bar Q_z&\bar Q_y\\\bar Q_y&\bar Q_z&\bar Q_t&-\bar Q_x\\\bar Q_z&-\bar Q_y&\bar Q_x&\bar Q_t\end{pmatrix}}_{\text{(26)}}
\;=\;
\begin{pmatrix}\bar Q_t&-\bar Q_x&-\bar Q_y&-\bar Q_z\\-\bar Q_x&-\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&-\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&-\bar Q_t\end{pmatrix}
\tag{27}
$$

**The multiplication on the right.**

$$
\underbrace{\begin{pmatrix}\bar Q_t&-\bar Q_x&-\bar Q_y&-\bar Q_z\\-\bar Q_x&-\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&-\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&-\bar Q_t\end{pmatrix}}_{\text{(27)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\text{(3)}}
\;=\;
\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&-\bar Q_z&\bar Q_y\\-\bar Q_y&\bar Q_z&\bar Q_t&-\bar Q_x\\-\bar Q_z&-\bar Q_y&\bar Q_x&\bar Q_t\end{pmatrix}
\tag{28}
$$

**The result is the right matrix of the starred parameter.** With $\tilde Q^{*}=\overline{Q_t}e_t-\overline{Q_x}\vec e_x-\overline{Q_y}\vec e_y-\overline{Q_z}\vec e_z$, the display (2) reads

$$
\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&-\bar Q_z&\bar Q_y\\-\bar Q_y&\bar Q_z&\bar Q_t&-\bar Q_x\\-\bar Q_z&-\bar Q_y&\bar Q_x&\bar Q_t\end{pmatrix}
\tag{29}
$$

and (29) is (28) entry by entry. Hence

$$
\ast L_{\tilde Q}\ast=R_{\tilde Q^{*}} .
$$

**Where the star entered.** Once, at the coefficients, through the entrywise conjugation of (26). The switch $D$ is untouched, and the reversal of the order is still done by $D$.

**The dagger of the array.** Transposing (26) gives the conjugate transpose, which is the left matrix of the starred parameter:

$$
\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&\bar Q_t\end{pmatrix}
\tag{30}
$$

so $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$, and the array of the pair is read from the array of the element alone.

**The array times its dagger.** Multiplying (1) by (30):

$$
\begin{pmatrix}Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t+Q_y\bar Q_z-Q_z\bar Q_y&Q_t\bar Q_y-Q_x\bar Q_z-Q_y\bar Q_t+Q_z\bar Q_x&Q_t\bar Q_z+Q_x\bar Q_y-Q_y\bar Q_x-Q_z\bar Q_t\\-Q_t\bar Q_x+Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_z+Q_x\bar Q_y-Q_y\bar Q_x-Q_z\bar Q_t&-Q_t\bar Q_y+Q_x\bar Q_z+Q_y\bar Q_t-Q_z\bar Q_x\\-Q_t\bar Q_y+Q_x\bar Q_z+Q_y\bar Q_t-Q_z\bar Q_x&-Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t+Q_y\bar Q_z-Q_z\bar Q_y\\-Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_y-Q_x\bar Q_z-Q_y\bar Q_t+Q_z\bar Q_x&-Q_t\bar Q_x+Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z\end{pmatrix}
\tag{31}
$$

The diagonal is $\Sigma=\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}$ in all four slots, and the off-diagonal entries are the mixed terms $Q_t\overline{Q_x}-Q_x\overline{Q_t}+Q_y\overline{Q_z}-Q_z\overline{Q_y}$ and its companions. This is $L_{\mathrm{axf}}(\tilde Q\tilde Q^{*})$, which is $L$ of a Hermitian element: **the product of the array with its dagger is again an array of the left family, and its diagonal is the squared Euclidean norm.** It is a scalar matrix only when the vector part vanishes; the off-diagonal entries are the obstruction, and they are exactly the coefficients of the vector part of $\tilde Q\tilde Q^{*}$.

**The two reversals, side by side.** The quaternion conjugation acts by the symmetric sign matrix $D$ and the star acts by $D$ composed with conjugation. Both reverse the order of the factors, and both carry the parameter; they differ in the grade, and the grade is the only difference that matters, because the operators of the corpus are complex-linear and a conjugate-linear reversal does not act on them. That is why $\natural$ is the reversal used in C1 and $\ast$ is the reversal used in the Hermitian pair.

## Step Five: The Coefficient Conjugation Is Not a Reversal (C9)

**The matrix.** By (7) the coefficient conjugation acts on coefficient columns by entrywise conjugation, matrix $\mathrm I_4$. Applied to a left matrix it gives another left matrix,

$$
\overline{L_{\mathrm{axf}}(\tilde Q)}=L_{\mathrm{axf}}(\bar{\tilde Q}),
$$

whose display is (26) with the four coefficients read as the conjugates of the four coordinates of $\bar{\tilde Q}$. **The image is in $\mathbb{B}_L$, on the same side as the original.** An operation that stays inside one family cannot exchange the two.

**The reversal property, tested.** The coefficient conjugation fixes each of the four units, because the structure constants in this frame are real. A reversal must satisfy $\tau(xy)=\tau(y)\tau(x)$, so for $\tau=\bar{\cdot}$ the requirement on the units reads $e_{\imath} e_{\jmath}=e_{\jmath} e_{\imath}$: the test is whether the product commutes.

| pair | $e_{\imath} e_{\jmath}$ | $e_{\jmath} e_{\imath}$ | $L_{\mathrm{axf}}(e_{\imath} e_{\jmath})$ | $L_{\mathrm{axf}}(e_{\jmath} e_{\imath})$ | agree |
|---|---|---|---|---|
| ${\imath}={\jmath}=x$ | $-e_t$ | $-e_t$ | $-\mathrm I_4$ | $-\mathrm I_4$ | yes |
| ${\imath}=t$, any $\nu$ | $e_{\jmath}$ | $e_{\jmath}$ | $S_{\jmath}$ | $S_{\jmath}$ | yes |
| ${\imath}=x,{\jmath}=y$ | $\vec e_z$ | $-\vec e_z$ | $S_z$ | $-S_z$ | **no** |

The failures are exactly the six ordered pairs of **distinct** vector units, $xy$, $xz$, $yx$, $yz$, $zx$, $zy$. The scalar row and the three squares agree, because there the order of the two factors is not visible.

**The one-line diagnosis.** The unit matrices $S_k$ anticommute, so exchanging the order of two distinct vector units costs a sign; the coefficient conjugation is the identity on the matrices and cannot produce that sign. A reversal must produce it, and $D$ does, because $D S_k D=-T_k$ is a signed permutation matrix and the sign is exactly what the exchange of the order costs.

## Step Six: Two-Sided Operators, the Anti-Representation, and Generation

**The two-sided product (C2).** By (18),

$$
L_{\mathrm{axf}}(\tilde Q_1)\,R_{\mathrm{axf}}(\tilde Q_2)
=L_{\mathrm{axf}}(\tilde Q_1)\;D\;L_{\mathrm{axf}}(\tilde Q_2^{\natural})\;D .
\tag{32}
$$

**The two-sided operator with one parameter, written out.** Both sides at the same element:

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{R(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}&-Q_tQ_x&-Q_tQ_y&-Q_tQ_z\\Q_tQ_x&Q_t^{2}-Q_x^{2}+Q_y^{2}+Q_z^{2}&-Q_xQ_y&-Q_xQ_z\\Q_tQ_y&-Q_xQ_y&Q_t^{2}+Q_x^{2}-Q_y^{2}+Q_z^{2}&-Q_yQ_z\\Q_tQ_z&-Q_xQ_z&-Q_yQ_z&Q_t^{2}+Q_x^{2}+Q_y^{2}-Q_z^{2}\end{pmatrix}
\tag{33}
$$

which is the array of $x\mapsto\tilde Qx\tilde Q$, the two-sided operator of one parameter. Its first column is $[\tilde Q^{2}]$, as it must be.

**The product written out.** With two parameters $\tilde P$ and $\tilde Q$,

$$
\underbrace{\begin{pmatrix}P_t&-P_x&-P_y&-P_z\\P_x&P_t&-P_z&P_y\\P_y&P_z&P_t&-P_x\\P_z&-P_y&P_x&P_t\end{pmatrix}}_{L(\tilde P)}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{R(\tilde Q)}
\;=\;
\begin{pmatrix}P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&-P_tQ_x-P_xQ_t+P_yQ_z-P_zQ_y&-P_tQ_y-P_xQ_z-P_yQ_t+P_zQ_x&-P_tQ_z+P_xQ_y-P_yQ_x-P_zQ_t\\P_tQ_x+P_xQ_t+P_yQ_z-P_zQ_y&P_tQ_t-P_xQ_x+P_yQ_y+P_zQ_z&P_tQ_z-P_xQ_y-P_yQ_x-P_zQ_t&-P_tQ_y-P_xQ_z+P_yQ_t-P_zQ_x\\P_tQ_y-P_xQ_z+P_yQ_t+P_zQ_x&-P_tQ_z-P_xQ_y-P_yQ_x+P_zQ_t&P_tQ_t+P_xQ_x-P_yQ_y+P_zQ_z&P_tQ_x-P_xQ_t-P_yQ_z-P_zQ_y\\P_tQ_z+P_xQ_y-P_yQ_x+P_zQ_t&P_tQ_y-P_xQ_z-P_yQ_t-P_zQ_x&-P_tQ_x+P_xQ_t-P_yQ_z-P_zQ_y&P_tQ_t+P_xQ_x+P_yQ_y-P_zQ_z\end{pmatrix}
\tag{34}
$$

and the first column of (34) is $[\tilde P\tilde Q]$, the first column of $L_{\mathrm{axf}}(\tilde P\tilde Q)$; the other columns follow by reading the same computation at $\tilde Qe_{\jmath}$ in place of $\tilde Q$. Faithfulness then gives the whole identity: **the product of the two arrays is the left matrix of the product of the two elements.** The same statement inside one family, two left factors:

$$
\underbrace{\begin{pmatrix}P_t&-P_x&-P_y&-P_z\\P_x&P_t&-P_z&P_y\\P_y&P_z&P_t&-P_x\\P_z&-P_y&P_x&P_t\end{pmatrix}}_{L(\tilde P)}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;=\;
\begin{pmatrix}P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&-P_tQ_x-P_xQ_t-P_yQ_z+P_zQ_y&-P_tQ_y+P_xQ_z-P_yQ_t-P_zQ_x&-P_tQ_z-P_xQ_y+P_yQ_x-P_zQ_t\\P_tQ_x+P_xQ_t+P_yQ_z-P_zQ_y&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&-P_tQ_z-P_xQ_y+P_yQ_x-P_zQ_t&P_tQ_y-P_xQ_z+P_yQ_t+P_zQ_x\\P_tQ_y-P_xQ_z+P_yQ_t+P_zQ_x&P_tQ_z+P_xQ_y-P_yQ_x+P_zQ_t&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&-P_tQ_x-P_xQ_t-P_yQ_z+P_zQ_y\\P_tQ_z+P_xQ_y-P_yQ_x+P_zQ_t&-P_tQ_y+P_xQ_z-P_yQ_t-P_zQ_x&P_tQ_x+P_xQ_t+P_yQ_z-P_zQ_y&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z\end{pmatrix}
\tag{35}
$$

and the right side is $L_{\mathrm{axf}}(\tilde P\tilde Q)$, the left matrix of the product read on the entries.

**The anti-representation (C6).** Right multiplication is an anti-representation. In matrices, using (18) twice and $D^{2}=\mathrm I_4$,

$$
R_{\mathrm{axf}}(\tilde Q_1)R_{\mathrm{axf}}(\tilde Q_2)
=DL_{\mathrm{axf}}(\tilde Q_1^{\natural})D\;DL_{\mathrm{axf}}(\tilde Q_2^{\natural})D
=DL_{\mathrm{axf}}(\tilde Q_1^{\natural})L_{\mathrm{axf}}(\tilde Q_2^{\natural})D
=DL_{\mathrm{axf}}(\tilde Q_1^{\natural}\tilde Q_2^{\natural})D .
$$

Now $\natural$ is a reversal, so $\tilde Q_1^{\natural}\tilde Q_2^{\natural}=(\tilde Q_2\tilde Q_1)^{\natural}$, and the last display is $R_{\mathrm{axf}}(\tilde Q_2\tilde Q_1)$. **The order reverses inside $\natural$, exactly once, and that once is the whole of the anti-representation.**

**The same statement in one display of matrices.** Two right factors, then the right matrix of the reversed product:

$$
\underbrace{\begin{pmatrix}P_t&-P_x&-P_y&-P_z\\P_x&P_t&P_z&-P_y\\P_y&-P_z&P_t&P_x\\P_z&P_y&-P_x&P_t\end{pmatrix}}_{R(\tilde P)}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{R(\tilde Q)}
\;=\;
\begin{pmatrix}P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&-P_tQ_x-P_xQ_t+P_yQ_z-P_zQ_y&-P_tQ_y-P_xQ_z-P_yQ_t+P_zQ_x&-P_tQ_z+P_xQ_y-P_yQ_x-P_zQ_t\\P_tQ_x+P_xQ_t-P_yQ_z+P_zQ_y&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&P_tQ_z-P_xQ_y+P_yQ_x+P_zQ_t&-P_tQ_y-P_xQ_z-P_yQ_t+P_zQ_x\\P_tQ_y+P_xQ_z+P_yQ_t-P_zQ_x&-P_tQ_z+P_xQ_y-P_yQ_x-P_zQ_t&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&P_tQ_x+P_xQ_t-P_yQ_z+P_zQ_y\\P_tQ_z-P_xQ_y+P_yQ_x+P_zQ_t&P_tQ_y+P_xQ_z+P_yQ_t-P_zQ_x&-P_tQ_x-P_xQ_t+P_yQ_z-P_zQ_y&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z\end{pmatrix}
\tag{36}
$$

$$
\begin{pmatrix}P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&-P_tQ_x-P_xQ_t+P_yQ_z-P_zQ_y&-P_tQ_y-P_xQ_z-P_yQ_t+P_zQ_x&-P_tQ_z+P_xQ_y-P_yQ_x-P_zQ_t\\P_tQ_x+P_xQ_t-P_yQ_z+P_zQ_y&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&P_tQ_z-P_xQ_y+P_yQ_x+P_zQ_t&-P_tQ_y-P_xQ_z-P_yQ_t+P_zQ_x\\P_tQ_y+P_xQ_z+P_yQ_t-P_zQ_x&-P_tQ_z+P_xQ_y-P_yQ_x-P_zQ_t&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z&P_tQ_x+P_xQ_t-P_yQ_z+P_zQ_y\\P_tQ_z-P_xQ_y+P_yQ_x+P_zQ_t&P_tQ_y+P_xQ_z+P_yQ_t-P_zQ_x&-P_tQ_x-P_xQ_t+P_yQ_z-P_zQ_y&P_tQ_t-P_xQ_x-P_yQ_y-P_zQ_z\end{pmatrix}
\tag{37}
$$

and (36) is (37) entry by entry: the product of the two right arrays is the right array of $\tilde Q\tilde P$, not of $\tilde P\tilde Q$. Compare it with (35), where the order is kept. **One pair of displays is the whole difference between the representation and the anti-representation.**

**The conjugation that explains it.** With the congruence kept in place,

$$
D\,R_{\mathrm{axf}}(\tilde Q_1)D\;D\,R_{\mathrm{axf}}(\tilde Q_2)D
=L_{\mathrm{axf}}(\tilde Q_1^{\natural})L_{\mathrm{axf}}(\tilde Q_2^{\natural})
=L_{\mathrm{axf}}\bigl((\tilde Q_2\tilde Q_1)^{\natural}\bigr),
$$

so conjugating the right family by $D$ turns the anti-representation into the representation.

**The sixteen elementary products.** The products $S_{\imath} T_{\jmath}=L_{\mathrm{axf}}(e_{\imath})R_{\mathrm{axf}}(e_{\jmath})$ are sixteen signed permutation matrices, each with one nonzero entry in each row and each column, all of modulus one. They are linearly independent, hence a basis of $M_4(\mathbb{C})$.

**Generation (C7).** Every matrix is a unique combination $M=\sum_{{\imath},{\jmath}}c_{{\imath}{\jmath}}S_{\imath} T_{\jmath}$, and by (18) each $T_{\jmath}=DS_{\jmath} D$. Hence every operator is a word in left multiplications and switch matrices. The reversal is genuinely a new generator and not a hidden multiplication: $D$ is in **neither** family, since every matrix in $\mathbb{B}_L$ and every matrix in $\mathbb{B}_R$ has the same four diagonal entries, and the diagonal of $D$ is $(1,-1,-1,-1)$.

## Step Seven: The Parameter Is Carried (C4, C5)

**The difference of the two displays.** Subtracting (2) from (1) leaves the scalar row and the scalar column zero and puts a matrix in the vector block:

$$
\begin{pmatrix}0&0&0&0\\0&0&-Q_z&Q_y\\0&Q_z&0&-Q_x\\0&-Q_y&Q_x&0\end{pmatrix}
\tag{38}
$$

**The block is the cross product.** The six off-diagonal slots are $-2Q_z$, $2Q_y$, $2Q_z$, $-2Q_x$, $-2Q_y$, $2Q_x$, each a single vector coordinate up to the factor $\pm2$, so the block vanishes exactly when the three coordinates do. That is C4: **the two families meet in the scalars and nowhere else.**

**The fixed-space shortcut (C5).** Let $\tau$ be a reversal with matrix $S$, and suppose $\tau(\tilde Q)=\tilde Q$. Then by (6), $\bigl[\tau R_{\tilde Q}\bigr]=S\,R_{\mathrm{axf}}(\tilde Q)$ and $\bigl[L_{\tilde Q}\tau\bigr]=L_{\mathrm{axf}}(\tilde Q)\,S$, and the two agree exactly when $S\,R_{\mathrm{axf}}(\tilde Q)=L_{\mathrm{axf}}(\tilde Q)\,S$. Two instances: for $\natural$, $S=D$, and (21) is the identity, holding for **central** $\tilde Q$, the fixed space of $\natural$; for $\ast$, $S=D\overline{(\cdot)}$, and $D\,\overline{R_{\mathrm{axf}}(\tilde Q)}=L_{\mathrm{axf}}(\tilde Q)D$ holds for **Hermitian** $\tilde Q$, the fixed space $\mathbb{B}_{\Psi}$ of $\ast$. Neither holds off its fixed space, and the error the parent article warns about is the substitution of a fixed-space identity for a general one: in the frame it is the claim that two matrices with visibly different entries are equal.

**Why the transport cannot be dropped.** In (18) the parameter on the right is $\tilde Q^{\natural}$ and the parameter on the left is $\tilde Q$. An identity written with the same parameter on both sides would read $R_{\mathrm{axf}}(\tilde Q)=DL_{\mathrm{axf}}(\tilde Q)D$, and by (5) that would say $\sum_{k\in\{x,y,z\}}Q_kT_k=-\sum_{k\in\{x,y,z\}}Q_kS_k$ for all $\tilde Q$, which fails for every noncentral parameter: in the frame it is a sign error in the vector block, visible in (21) against (2).

## Step Eight: The General Complex-Linear Reversal (C8)

**The matrix of $\tau_U$.** Let $U$ be invertible and $\tau_U(x)=U\natural(x)U^{-1}$. As a composite it is $\mathrm{Ad}_U\circ\natural$, and $\mathrm{Ad}_U$ has matrix $L_{\mathrm{axf}}(U)R_{\mathrm{axf}}(U)^{-1}$, since $x\mapsto UxU^{-1}$ is a left multiplication followed by a right multiplication by $U^{-1}$. Hence

$$
S_U=L_{\mathrm{axf}}(U)\,R_{\mathrm{axf}}(U)^{-1}\,D .
\tag{39}
$$

**$\tau_U$ is a reversal.** The inner automorphism preserves the order, $\natural$ reverses it, and the composite reverses it. In the frame the property is a check on the sixteen basis pairs: the column of $\tau_U(xy)$ must equal $L_{\mathrm{axf}}(\tau_U x)\,[\tau_U y]$, which is the column of $\tau_U(y)\tau_U(x)$.

**$\tau_U$ is not an involution in general.** Squaring (39) and using $D^{2}=\mathrm I_4$ together with (18) twice,

$$
S_U^{2}
=L_{\mathrm{axf}}(U)R_{\mathrm{axf}}(U)^{-1}\,D\,L_{\mathrm{axf}}(U)R_{\mathrm{axf}}(U)^{-1}\,D
=L_{\mathrm{axf}}(V)\,R_{\mathrm{axf}}(V)^{-1},
\qquad V=U\natural(U)^{-1},
\tag{40}
$$

which is the matrix of the inner automorphism $x\mapsto VxV^{-1}$. That automorphism is the identity exactly when $V$ is central, and $U=\lambda\natural(U)$ forces $\lambda^{2}=1$; so

$$
\tau_U^{2}=\mathrm{id}\iff\natural(U)=\pm U
\iff U\ \text{is central or pure vector}.
$$

**Reading the same display.** Since $S_U=D$ is the same statement as $L_{\mathrm{axf}}(U)=R_{\mathrm{axf}}(U)$, the switch is the matrix of $\tau_U$ exactly when $U$ is central, by (38). Every other choice of $U$ gives a matrix that is a genuine word in a left matrix, an inverse and the switch, and no cheaper. The corpus chooses $U=e_t$, and the choice is what makes the switch a sign matrix and the whole correspondence concrete.

## Why It Works

**The argument in one paragraph.** The left and right displays of one element share their diagonal, and the diagonal carries the scalar coordinate, the centre; they differ in the three-by-three vector block, which is where the order of the two factors of a product is visible. The three vector units are antisymmetric matrices, so the block changes sign under transposition, and the three-by-three structure is exhausted by that fact. The reversal $\natural$ is the map that negates exactly the vector coordinates, so its matrix is the diagonal sign matrix $D$; conjugating by $D$ negates exactly the vector block. Transposition is the same operation read on the array, reversal is the same operation read on the algebra, and transport is the same operation read on the parameter. **Three readings of one sign change.**

**What the reader should retain.** The identity $R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q^{\natural})\,D$ is the statement that a right multiplication is a left multiplication whose parameter has had its vector part reversed, written in the frame where that reversal is a diagonal sign matrix. Everything else follows from that single line and from $D^{2}=\mathrm I_4$.

**The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

## Summary: Claim, Matrix Identity, Proof

| claim | matrix identity | proof |
|---|---|---|
| C1, $\tau=\natural$ | $D\,L_{\mathrm{axf}}(\tilde Q)\,D=R_{\mathrm{axf}}(\tilde Q^{\natural})$ | (21), (22) |
| C1, $\tau=\ast$ | $D\,\overline{L_{\mathrm{axf}}(\tilde Q)}\,D=R_{\mathrm{axf}}(\tilde Q^{*})$ | (28), (29) |
| C2 | $R_{\mathrm{axf}}(\tilde Q)=D\,L_{\mathrm{axf}}(\tilde Q^{\natural})\,D$ | (18) |
| C2, two sides | $L_{\mathrm{axf}}(\tilde P)R_{\mathrm{axf}}(\tilde Q)=L_{\mathrm{axf}}(\tilde P\tilde Q)$ | (34) |
| C3 | $D\bigl(L_{\mathrm{axf}}\cdot R_{\mathrm{axf}}\bigr)D=R_{\mathrm{axf}}\cdot L_{\mathrm{axf}}$ with both parameters transported | Step Three |
| C4 | $L_{\mathrm{axf}}-R_{\mathrm{axf}}=2[\vec Q]_{\times}$ in the vector block | (38) |
| C5 | $\tau(\tilde Q)=\tilde Q$ gives $S\,R_{\mathrm{axf}}(\tilde Q)=L_{\mathrm{axf}}(\tilde Q)\,S$ | Step Seven |
| C6 | $R_{\mathrm{axf}}(\tilde Q_1)R_{\mathrm{axf}}(\tilde Q_2)=DL_{\mathrm{axf}}(\tilde Q_1^{\natural}\tilde Q_2^{\natural})D=R_{\mathrm{axf}}(\tilde Q_2\tilde Q_1)$ | Step Six |
| C7 | $\{S_{\imath} T_{\jmath}\}$ is a basis of $M_4(\mathbb{C})$, and $T_{\jmath}=DS_{\jmath} D$ | Step Six |
| C8 | $S_U=L_{\mathrm{axf}}(U)R_{\mathrm{axf}}(U)^{-1}D$, with $S_U^{2}$ inner by $U\natural(U)^{-1}$ | (39), (40) |
| C9 | $\overline{L_{\mathrm{axf}}(\tilde Q)}=L_{\mathrm{axf}}(\bar{\tilde Q})$, still a left matrix | (26) |

## Verification

**The checks.** Every display of this article was recomputed against an explicit implementation of the algebra in the axis-free frame, on random parameters with complex coordinates, and on the basis and the fixed spaces. The script was written outside the repository and deleted.

| claim | check |
|---|---|
| $L_{\mathrm{axf}}(\tilde Q_1\tilde Q_2)=L_{\mathrm{axf}}(\tilde Q_1)L_{\mathrm{axf}}(\tilde Q_2)$ | exact, all basis pairs |
| $S_k$ and $T_k$ are antisymmetric, $S_k^{2}=T_k^{2}=-\mathrm I_4$ | exact |
| $L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural})$, same on the right | exact, $50$ random parameters |
| $D\,L_{\mathrm{axf}}(\tilde Q)^{\mathsf T}D=R_{\mathrm{axf}}(\tilde Q)$ | exact, $50$ random parameters |
| $D\,L_{\mathrm{axf}}(\tilde Q)\,D=R_{\mathrm{axf}}(\tilde Q^{\natural})$ | exact, $50$ random parameters |
| $D\,R_{\mathrm{axf}}(\tilde Q)\,D=L_{\mathrm{axf}}(\tilde Q^{\natural})$ | exact, $50$ random parameters |
| $D\,S_k\,D=-T_k$ | exact, three directions |
| $D\,\overline{L_{\mathrm{axf}}(\tilde Q)}\,D=R_{\mathrm{axf}}(\tilde Q^{*})$ | exact, $50$ random parameters |
| $\overline{L_{\mathrm{axf}}(\tilde Q)}=L_{\mathrm{axf}}(\bar{\tilde Q})$ | exact |
| $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$ | exact |
| $\natural$ reverses the product on the sixteen basis pairs | $16/16$ |
| $\bar{\cdot}$ fails to reverse the product | $6$ failures: $xy,xz,yx,yz,zx,zy$ |
| $L_{\mathrm{axf}}(\tilde Q)=R_{\mathrm{axf}}(\tilde Q)$ iff $\vec Q=0$ | $50$ random parameters |
| $D\,R_{\mathrm{axf}}(\tilde Q)\,D=L_{\mathrm{axf}}(\tilde Q)$ for central $\tilde Q$ | exact |
| $D\,\overline{R_{\mathrm{axf}}(\tilde Q)}=L_{\mathrm{axf}}(\tilde Q)D$ for Hermitian $\tilde Q$ | $40$ random Hermitian parameters; none off the fixed space |
| the sixteen $S_{\imath} T_{\jmath}$ are signed permutation matrices, of rank $16$ | exact |
| $D$ lies in neither $\mathbb{B}_L$ nor $\mathbb{B}_R$ | exact |
| $S_U L_{\mathrm{axf}}(\tilde Q)S_U^{-1}=R_{\mathrm{axf}}(\tau_U\tilde Q)$ | $20$ random pairs $(U,\tilde Q)$ |
| $S_U^{2}=\mathrm I_4$ iff $U$ is central or pure vector | $20$ random pairs $(U,\tilde Q)$ |
| trace and determinant of $L_{\mathrm{axf}}$ and $R_{\mathrm{axf}}$ | $4Q_t$ and $\langle\tilde Q\rangle_{\natural}^{2}$, both families |
