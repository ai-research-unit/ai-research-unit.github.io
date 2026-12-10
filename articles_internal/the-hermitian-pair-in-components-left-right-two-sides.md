# __The Hermitian Pair in Components: Left, Right, Two Sides__

## Introduction

**The subject.** One element $\tilde Q$ of $\mathbb{B}$ and three operators it defines:

$$
L_{\tilde Q}(\tilde X)=\tilde Q\tilde X,\qquad
R_{\tilde Q^{*}}(\tilde X)=\tilde X\tilde Q^{*},\qquad
\mathrm{Hp}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*}.
$$

The first multiplies on the left, the second on the right by the Hermitian conjugate, the third does both, and it is the **Hermitian pair**. The article writes all three as products of explicit $4\times4$ arrays and derives each identity between them by multiplying those arrays.

**The one array.** The frame is $\mathcal{E}=(e_t,\vec e_x,\vec e_y,\vec e_z)$, with $\vec e_k^{2}=-e_t$ and $\vec e_x\vec e_y=\vec e_z$ cyclically, and every operator here is read from the matrix of the element in this frame,

$$
L(\tilde Q)=L_{\mathrm{axf}}(\tilde Q),
$$

the matrix whose $\jmath$-th column is the coordinate column $[\tilde Qe_{\jmath}]$. Three facts about it carry the whole article. It is multiplicative and faithful, so a statement about elements is a statement about arrays. Its conjugate transpose is $L(\tilde Q^{*})$, so the star of the algebra is the dagger of the array. Its transpose is $L(\tilde Q^{\natural})$, so the quaternion conjugation is the transpose.

**Boundaries.** The abstract statements belong to *Operators Acting on One Side*, *Operators Acting on Two Sides* and *The Hermitian Pair of Operators Acting on Two Sides*; the frame and its two regular matrices to *$M_4(\mathbb{C})$ Axis-Free Representation*; the transport of the parameter to *The Transposition of the Two Sides*. Nothing here treats the Pauli frame, the idempotent frames or the Lorentz action of the pair.

## The Matrix of the Element

**The display.** Reading the four columns off the multiplication table,

$$
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}
\tag{1}
$$

The first column is $[\tilde Q]$, so the array determines the element.

**One array, two roles.** As a matrix of an operator on coefficient columns, (1) is the matrix of $L_{\tilde Q}$, because its $\jmath$-th column is $[L_{\tilde Q}e_{\jmath}]$. As a matrix of an element, it is multiplied by the matrix of another element. The two roles are one array because the map $\tilde Q\mapsto L(\tilde Q)$ preserves the product.

**Theorem (multiplicativity).** $L(\tilde Q_1\tilde Q_2)=L(\tilde Q_1)L(\tilde Q_2)$, and $L(\tilde Q)=0$ only for $\tilde Q=0$.

*Proof.* The $\jmath$-th column of the left side is $[\tilde Q_1(\tilde Q_2e_{\jmath})]$, which is $L(\tilde Q_1)$ applied to the $\jmath$-th column of $L(\tilde Q_2)$; a matrix is its columns. For the second part, the first column is $[\tilde Q]$.

**The dagger of the array,** which is the matrix of $L_{\tilde Q^{*}}$:

$$
\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&\bar Q_t\end{pmatrix}
\tag{2}
$$

**The transpose of the array,** which is the matrix of $L_{\tilde Q^{\natural}}$:

$$
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{3}
$$

**Two entries tell the whole story.** In (1) the mixed entry in the scalar row is $-Q_k$ and the mixed entry in the scalar column is $+Q_k$. Transposition exchanges the two, which is why (3) is (1) with each vector coefficient negated; conjugation leaves the signs and conjugates the four coefficients, which is why the dagger is the conjugate of the transpose.

**Theorem (the three conjugations).**

$$
L(\tilde Q)^{\mathsf T}=L(\tilde Q^{\natural}),\qquad
L(\tilde Q)^{\dagger}=L(\tilde Q^{*}),\qquad
\overline{L(\tilde Q)}=L(\bar{\tilde Q}),
$$

with $\tilde Q^{\natural}=Q_te_t-Q_x\vec e_x-Q_y\vec e_y-Q_z\vec e_z$, $\tilde Q^{*}$ the Hermitian conjugate of $\tilde Q$, and $\bar{\tilde Q}$ its coefficient conjugate.

*Proof.* A pair of entries symmetric about the diagonal carries one vector coefficient twice with the same sign, so transposition negates that coefficient; every other entry is shared with its image. The entrywise conjugation of (1) is the display of $\bar{\tilde Q}$, and the two operations compose to the dagger.

**The dictionary.** Four maps on the elements, four operations on the array, one for one.

| map on $\mathbb{B}$ | operation on $L(\tilde Q)$ |
|---|---|
| identity | $L(\tilde Q)$ |
| $\natural$ | $L(\tilde Q)^{\mathsf T}$ |
| $\ast$ | $L(\tilde Q)^{\dagger}$ |
| $\bar{\cdot}$ | $\overline{L(\tilde Q)}$ |

**The invariants.** The trace is $4Q_t$. The determinant is

$$
\det L(\tilde Q)=\langle\tilde Q\rangle_{\natural}^{2},
$$

because in the canonical frame the array is two copies of the two-by-two matrix of the element, whose determinant is $\langle\tilde Q\rangle_{\natural}$. The rank is twice the rank of that two-by-two matrix, hence $0$, $2$ or $4$.

**The sign matrix.** The array

$$
\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}
\tag{4}
$$

with $D^{\mathsf T}=D=D^{-1}$, is the Gram matrix of the symmetric form $\operatorname{Sc}(\tilde X\tilde Y)$ on the frame. It is not the matrix of an element: every left matrix has four equal diagonal entries and (4) does not. It is needed once, to write the right multiplication in the column picture.

## The Left Multiplication, Written Out

**The statement.** For all $\tilde Q,\tilde X$,

$$
L_{\tilde Q}(\tilde X)=\tilde Q\tilde X
\quad\text{has matrix}\quad
L(\tilde Q)\,L(\tilde X),
$$

by multiplicativity. The second factor is

$$
\begin{pmatrix}X_t&-X_x&-X_y&-X_z\\X_x&X_t&-X_z&X_y\\X_y&X_z&X_t&-X_x\\X_z&-X_y&X_x&X_t\end{pmatrix}
\tag{5}
$$

and the product is

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}X_t&-X_x&-X_y&-X_z\\X_x&X_t&-X_z&X_y\\X_y&X_z&X_t&-X_x\\X_z&-X_y&X_x&X_t\end{pmatrix}}_{L(\tilde X)}
\;=\;
\begin{pmatrix}Q_tX_t-Q_xX_x-Q_yX_y-Q_zX_z&-Q_tX_x-Q_xX_t-Q_yX_z+Q_zX_y&-Q_tX_y+Q_xX_z-Q_yX_t-Q_zX_x&-Q_tX_z-Q_xX_y+Q_yX_x-Q_zX_t\\Q_tX_x+Q_xX_t+Q_yX_z-Q_zX_y&Q_tX_t-Q_xX_x-Q_yX_y-Q_zX_z&-Q_tX_z-Q_xX_y+Q_yX_x-Q_zX_t&Q_tX_y-Q_xX_z+Q_yX_t+Q_zX_x\\Q_tX_y-Q_xX_z+Q_yX_t+Q_zX_x&Q_tX_z+Q_xX_y-Q_yX_x+Q_zX_t&Q_tX_t-Q_xX_x-Q_yX_y-Q_zX_z&-Q_tX_x-Q_xX_t-Q_yX_z+Q_zX_y\\Q_tX_z+Q_xX_y-Q_yX_x+Q_zX_t&-Q_tX_y+Q_xX_z-Q_yX_t-Q_zX_x&Q_tX_x+Q_xX_t+Q_yX_z-Q_zX_y&Q_tX_t-Q_xX_x-Q_yX_y-Q_zX_z\end{pmatrix}
\tag{6}
$$

which is $L(\tilde Q\tilde X)$ read on the entries. **The left multiplication is the operator the frame writes with no transport**: the matrix of the operator and the matrix of the parameter are one array, and acting on element matrices is left multiplication by that array. **The sign of the left action.** A left multiplier is an element of the algebra, and the algebra covers the rotation group twice: the rotor that returns a frame after a full turn is $-e_t$ on a field multiplied on the left, $\tilde u(\theta+2\pi)=-\tilde u(\theta)$, so the frame returns after $2\pi$ and the field after $4\pi$. The sign is the double cover, a property of the carrier and not of this equation (*The Classical Origin of $g-2$ in Biquaternionic Form*, §*The Algebraic Factor Two*).

**Two left factors at the same parameter.** Multiplying (1) by itself:

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}&-Q_tQ_x&-Q_tQ_y&-Q_tQ_z\\Q_tQ_x&Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}&-Q_tQ_z&Q_tQ_y\\Q_tQ_y&Q_tQ_z&Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}&-Q_tQ_x\\Q_tQ_z&-Q_tQ_y&Q_tQ_x&Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}\end{pmatrix}
\tag{7}
$$

and the diagonal entry at the scalar slot is $Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}$, which is $\langle\tilde Q\rangle_{\natural}$: the square of the array carries the norm of the element in its scalar slot. That single entry is the reason the pair's determinant is a fourth power.

**The array against its transpose.**

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\-Q_x&Q_t&Q_z&-Q_y\\-Q_y&-Q_z&Q_t&Q_x\\-Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)^{\mathsf T}}
\;=\;
\begin{pmatrix}Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0&0&0\\0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0&0\\0&0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}&0\\0&0&0&Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}\end{pmatrix}
\tag{8}
$$

The product is $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ on the whole diagonal and zero elsewhere: the transpose is the inverse of the array up to the norm, which is (3) read on a product.

## The Right Multiplication, Written Out

**The statement.** For all $\tilde Q,\tilde X$,

$$
R_{\tilde Q}(\tilde X)=\tilde X\tilde Q
\quad\text{has matrix}\quad
L(\tilde X)\,L(\tilde Q),
\qquad
R_{\tilde Q^{*}}(\tilde X)=\tilde X\tilde Q^{*}
\quad\text{has matrix}\quad
L(\tilde X)\,L(\tilde Q)^{\dagger}.
$$

**The same operator on columns.** On coefficient columns the right multiplication by $\tilde Q$ has matrix

$$
R(\tilde Q)=D\,L(\tilde Q)^{\mathsf T}D .
$$

The transpose alone, preceded and followed by the sign matrix, is

$$
\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&-Q_z&Q_y\\Q_y&Q_z&-Q_t&-Q_x\\Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}}_{D\,L(\tilde Q)^{\mathsf T}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{9}
$$

Written with the transported parameter standing still, the same computation is

$$
\underbrace{\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&-Q_z&Q_y\\Q_y&Q_z&-Q_t&-Q_x\\Q_z&-Q_y&Q_x&-Q_t\end{pmatrix}}_{D\,L(\tilde Q^{\natural})}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{10}
$$

and (10) is the right matrix of the same parameter,

$$
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}
\tag{11}
$$

entry by entry. So the right multiplication carries two arrays — right multiplication by $L(\tilde Q)$ on element matrices, and (11) on columns — equal as operators and different as arrays.

**The two one-sided products, in one display each.**

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t&Q_x&Q_y&Q_z\\Q_x&-Q_t&Q_z&-Q_y\\Q_y&-Q_z&-Q_t&Q_x\\Q_z&Q_y&-Q_x&-Q_t\end{pmatrix}
\tag{12}
$$

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\-Q_x&-Q_t&Q_z&-Q_y\\-Q_y&-Q_z&-Q_t&Q_x\\-Q_z&Q_y&-Q_x&-Q_t\end{pmatrix}
\tag{13}
$$

The two are different arrays, and their entries differ in the spatial block. Neither equals (11), which is the same conjugation applied on both sides.

**Theorem (the dagger exchanges the sides).**

$$
R_{\tilde Q^{*}}=\ast\,L_{\tilde Q}\,\ast,
$$

that is, $X^{\dagger}$ is sent to $L(\tilde Q)X^{\dagger}$, and the dagger is taken again.

*Proof.* The dagger of a matrix product reverses the order, $(AB)^{\dagger}=B^{\dagger}A^{\dagger}$. Hence $(L(\tilde Q)X^{\dagger})^{\dagger}=X\,L(\tilde Q)^{\dagger}$, which is $\tilde X\tilde Q^{*}$. The outer dagger is the star of the algebra by the dictionary above, so the composite is the right multiplication by $\tilde Q^{*}$.

**What the theorem says.** A right multiplication is a left multiplication read through the Hermitian conjugation, and the reason is one line of array algebra: the dagger reverses the order of a product. The reversal that a right multiplication performs on the elements and the reversal that the dagger performs on the arrays are the same reversal. **No sign matrix enters the exchange of the sides**; $D$ belongs to the column picture, and the exchange is a dagger.

## The Two Sides

**The congruence.** Composing the two operators,

$$
\mathrm{Hp}_{\tilde Q}(\tilde X)=\tilde Q\tilde X\tilde Q^{*}
\quad\text{has matrix}\quad
L(\tilde Q)\,L(\tilde X)\,L(\tilde Q)^{\dagger},
$$

so with $L(\tilde X)$ written out in (5), the whole map is the product

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}X_t&-X_x&-X_y&-X_z\\X_x&X_t&-X_z&X_y\\X_y&X_z&X_t&-X_x\\X_z&-X_y&X_x&X_t\end{pmatrix}}_{L(\tilde X)}
\;\underbrace{\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&\bar Q_t\end{pmatrix}}_{L(\tilde Q)^{\dagger}}
\;=\;
\begin{pmatrix}Q_tX_t\bar Q_t+Q_tX_x\bar Q_x+Q_tX_y\bar Q_y+Q_tX_z\bar Q_z+Q_xX_t\bar Q_x-Q_xX_x\bar Q_t+Q_xX_y\bar Q_z-Q_xX_z\bar Q_y+Q_yX_t\bar Q_y-Q_yX_x\bar Q_z-Q_yX_y\bar Q_t+Q_yX_z\bar Q_x+Q_zX_t\bar Q_z+Q_zX_x\bar Q_y-Q_zX_y\bar Q_x-Q_zX_z\bar Q_t&Q_tX_t\bar Q_x-Q_tX_x\bar Q_t+Q_tX_y\bar Q_z-Q_tX_z\bar Q_y-Q_xX_t\bar Q_t-Q_xX_x\bar Q_x-Q_xX_y\bar Q_y-Q_xX_z\bar Q_z+Q_yX_t\bar Q_z+Q_yX_x\bar Q_y-Q_yX_y\bar Q_x-Q_yX_z\bar Q_t-Q_zX_t\bar Q_y+Q_zX_x\bar Q_z+Q_zX_y\bar Q_t-Q_zX_z\bar Q_x&Q_tX_t\bar Q_y-Q_tX_x\bar Q_z-Q_tX_y\bar Q_t+Q_tX_z\bar Q_x-Q_xX_t\bar Q_z-Q_xX_x\bar Q_y+Q_xX_y\bar Q_x+Q_xX_z\bar Q_t-Q_yX_t\bar Q_t-Q_yX_x\bar Q_x-Q_yX_y\bar Q_y-Q_yX_z\bar Q_z+Q_zX_t\bar Q_x-Q_zX_x\bar Q_t+Q_zX_y\bar Q_z-Q_zX_z\bar Q_y&Q_tX_t\bar Q_z+Q_tX_x\bar Q_y-Q_tX_y\bar Q_x-Q_tX_z\bar Q_t+Q_xX_t\bar Q_y-Q_xX_x\bar Q_z-Q_xX_y\bar Q_t+Q_xX_z\bar Q_x-Q_yX_t\bar Q_x+Q_yX_x\bar Q_t-Q_yX_y\bar Q_z+Q_yX_z\bar Q_y-Q_zX_t\bar Q_t-Q_zX_x\bar Q_x-Q_zX_y\bar Q_y-Q_zX_z\bar Q_z\\-Q_tX_t\bar Q_x+Q_tX_x\bar Q_t-Q_tX_y\bar Q_z+Q_tX_z\bar Q_y+Q_xX_t\bar Q_t+Q_xX_x\bar Q_x+Q_xX_y\bar Q_y+Q_xX_z\bar Q_z-Q_yX_t\bar Q_z-Q_yX_x\bar Q_y+Q_yX_y\bar Q_x+Q_yX_z\bar Q_t+Q_zX_t\bar Q_y-Q_zX_x\bar Q_z-Q_zX_y\bar Q_t+Q_zX_z\bar Q_x&Q_tX_t\bar Q_t+Q_tX_x\bar Q_x+Q_tX_y\bar Q_y+Q_tX_z\bar Q_z+Q_xX_t\bar Q_x-Q_xX_x\bar Q_t+Q_xX_y\bar Q_z-Q_xX_z\bar Q_y+Q_yX_t\bar Q_y-Q_yX_x\bar Q_z-Q_yX_y\bar Q_t+Q_yX_z\bar Q_x+Q_zX_t\bar Q_z+Q_zX_x\bar Q_y-Q_zX_y\bar Q_x-Q_zX_z\bar Q_t&Q_tX_t\bar Q_z+Q_tX_x\bar Q_y-Q_tX_y\bar Q_x-Q_tX_z\bar Q_t+Q_xX_t\bar Q_y-Q_xX_x\bar Q_z-Q_xX_y\bar Q_t+Q_xX_z\bar Q_x-Q_yX_t\bar Q_x+Q_yX_x\bar Q_t-Q_yX_y\bar Q_z+Q_yX_z\bar Q_y-Q_zX_t\bar Q_t-Q_zX_x\bar Q_x-Q_zX_y\bar Q_y-Q_zX_z\bar Q_z&-Q_tX_t\bar Q_y+Q_tX_x\bar Q_z+Q_tX_y\bar Q_t-Q_tX_z\bar Q_x+Q_xX_t\bar Q_z+Q_xX_x\bar Q_y-Q_xX_y\bar Q_x-Q_xX_z\bar Q_t+Q_yX_t\bar Q_t+Q_yX_x\bar Q_x+Q_yX_y\bar Q_y+Q_yX_z\bar Q_z-Q_zX_t\bar Q_x+Q_zX_x\bar Q_t-Q_zX_y\bar Q_z+Q_zX_z\bar Q_y\\-Q_tX_t\bar Q_y+Q_tX_x\bar Q_z+Q_tX_y\bar Q_t-Q_tX_z\bar Q_x+Q_xX_t\bar Q_z+Q_xX_x\bar Q_y-Q_xX_y\bar Q_x-Q_xX_z\bar Q_t+Q_yX_t\bar Q_t+Q_yX_x\bar Q_x+Q_yX_y\bar Q_y+Q_yX_z\bar Q_z-Q_zX_t\bar Q_x+Q_zX_x\bar Q_t-Q_zX_y\bar Q_z+Q_zX_z\bar Q_y&-Q_tX_t\bar Q_z-Q_tX_x\bar Q_y+Q_tX_y\bar Q_x+Q_tX_z\bar Q_t-Q_xX_t\bar Q_y+Q_xX_x\bar Q_z+Q_xX_y\bar Q_t-Q_xX_z\bar Q_x+Q_yX_t\bar Q_x-Q_yX_x\bar Q_t+Q_yX_y\bar Q_z-Q_yX_z\bar Q_y+Q_zX_t\bar Q_t+Q_zX_x\bar Q_x+Q_zX_y\bar Q_y+Q_zX_z\bar Q_z&Q_tX_t\bar Q_t+Q_tX_x\bar Q_x+Q_tX_y\bar Q_y+Q_tX_z\bar Q_z+Q_xX_t\bar Q_x-Q_xX_x\bar Q_t+Q_xX_y\bar Q_z-Q_xX_z\bar Q_y+Q_yX_t\bar Q_y-Q_yX_x\bar Q_z-Q_yX_y\bar Q_t+Q_yX_z\bar Q_x+Q_zX_t\bar Q_z+Q_zX_x\bar Q_y-Q_zX_y\bar Q_x-Q_zX_z\bar Q_t&Q_tX_t\bar Q_x-Q_tX_x\bar Q_t+Q_tX_y\bar Q_z-Q_tX_z\bar Q_y-Q_xX_t\bar Q_t-Q_xX_x\bar Q_x-Q_xX_y\bar Q_y-Q_xX_z\bar Q_z+Q_yX_t\bar Q_z+Q_yX_x\bar Q_y-Q_yX_y\bar Q_x-Q_yX_z\bar Q_t-Q_zX_t\bar Q_y+Q_zX_x\bar Q_z+Q_zX_y\bar Q_t-Q_zX_z\bar Q_x\\-Q_tX_t\bar Q_z-Q_tX_x\bar Q_y+Q_tX_y\bar Q_x+Q_tX_z\bar Q_t-Q_xX_t\bar Q_y+Q_xX_x\bar Q_z+Q_xX_y\bar Q_t-Q_xX_z\bar Q_x+Q_yX_t\bar Q_x-Q_yX_x\bar Q_t+Q_yX_y\bar Q_z-Q_yX_z\bar Q_y+Q_zX_t\bar Q_t+Q_zX_x\bar Q_x+Q_zX_y\bar Q_y+Q_zX_z\bar Q_z&Q_tX_t\bar Q_y-Q_tX_x\bar Q_z-Q_tX_y\bar Q_t+Q_tX_z\bar Q_x-Q_xX_t\bar Q_z-Q_xX_x\bar Q_y+Q_xX_y\bar Q_x+Q_xX_z\bar Q_t-Q_yX_t\bar Q_t-Q_yX_x\bar Q_x-Q_yX_y\bar Q_y-Q_yX_z\bar Q_z+Q_zX_t\bar Q_x-Q_zX_x\bar Q_t+Q_zX_y\bar Q_z-Q_zX_z\bar Q_y&-Q_tX_t\bar Q_x+Q_tX_x\bar Q_t-Q_tX_y\bar Q_z+Q_tX_z\bar Q_y+Q_xX_t\bar Q_t+Q_xX_x\bar Q_x+Q_xX_y\bar Q_y+Q_xX_z\bar Q_z-Q_yX_t\bar Q_z-Q_yX_x\bar Q_y+Q_yX_y\bar Q_x+Q_yX_z\bar Q_t+Q_zX_t\bar Q_y-Q_zX_x\bar Q_z-Q_zX_y\bar Q_t+Q_zX_z\bar Q_x&Q_tX_t\bar Q_t+Q_tX_x\bar Q_x+Q_tX_y\bar Q_y+Q_tX_z\bar Q_z+Q_xX_t\bar Q_x-Q_xX_x\bar Q_t+Q_xX_y\bar Q_z-Q_xX_z\bar Q_y+Q_yX_t\bar Q_y-Q_yX_x\bar Q_z-Q_yX_y\bar Q_t+Q_yX_z\bar Q_x+Q_zX_t\bar Q_z+Q_zX_x\bar Q_y-Q_zX_y\bar Q_x-Q_zX_z\bar Q_t\end{pmatrix}
\tag{14}
$$

**The pair's own array.** On coefficient columns the same map is a product of three factors, the middle one being the entrywise conjugate of (1) preceded by the sign matrix:

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}\bar Q_t&-\bar Q_x&-\bar Q_y&-\bar Q_z\\-\bar Q_x&-\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&-\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&-\bar Q_t\end{pmatrix}}_{D\,\overline{L(\tilde Q)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_y+Q_x\bar Q_z-Q_y\bar Q_t-Q_z\bar Q_x&Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x-Q_z\bar Q_t\\-Q_t\bar Q_x+Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x-Q_y\bar Q_y-Q_z\bar Q_z&-Q_t\bar Q_z+Q_x\bar Q_y+Q_y\bar Q_x-Q_z\bar Q_t&Q_t\bar Q_y+Q_x\bar Q_z+Q_y\bar Q_t+Q_z\bar Q_x\\-Q_t\bar Q_y+Q_x\bar Q_z+Q_y\bar Q_t-Q_z\bar Q_x&Q_t\bar Q_z+Q_x\bar Q_y+Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_t-Q_x\bar Q_x+Q_y\bar Q_y-Q_z\bar Q_z&-Q_t\bar Q_x-Q_x\bar Q_t+Q_y\bar Q_z+Q_z\bar Q_y\\-Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x+Q_z\bar Q_t&-Q_t\bar Q_y+Q_x\bar Q_z-Q_y\bar Q_t+Q_z\bar Q_x&Q_t\bar Q_x+Q_x\bar Q_t+Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_t-Q_x\bar Q_x-Q_y\bar Q_y+Q_z\bar Q_z\end{pmatrix}
\tag{15}
$$

**The pair is a congruence, and the congruence is the array of the pair read on columns.** The two versions of the same computation — three factors on element matrices in (14), three factors on columns in (15) — agree because the middle factor of one is $L(\tilde X)$ and of the other is $D\overline{L(\tilde Q)}$.

**Theorem (the halves are preserved).** A Hermitian element has a Hermitian image and an anti-Hermitian element an anti-Hermitian image, for every parameter.

*Proof.* In arrays the hypothesis is $L(\tilde X)^{\dagger}=\pm L(\tilde X)$, and

$$
\bigl(L(\tilde Q)L(\tilde X)L(\tilde Q)^{\dagger}\bigr)^{\dagger}
=L(\tilde Q)\,L(\tilde X)^{\dagger}\,L(\tilde Q)^{\dagger}
=\pm\,L(\tilde Q)L(\tilde X)L(\tilde Q)^{\dagger},
$$

using the order reversal of the dagger. The map therefore preserves the fixed space $\mathbb{B}_{\Psi}$ of $\ast$ and the fixed space $\mathbb{B}_{\Phi}$.

**Theorem (multiplicativity).** $\mathrm{Hp}_{\tilde P}\mathrm{Hp}_{\tilde Q}=\mathrm{Hp}_{\tilde P\tilde Q}$.

*Proof.* $L(\tilde P)\bigl(L(\tilde Q)L(\tilde X)L(\tilde Q)^{\dagger}\bigr)L(\tilde P)^{\dagger}=L(\tilde P\tilde Q)L(\tilde X)L(\tilde P\tilde Q)^{\dagger}$, and $L(\tilde P\tilde Q)=L(\tilde P)L(\tilde Q)$ by multiplicativity of the array. The order of the factors is kept.

**The invariants.** For every $\tilde X$,

$$
\det\bigl(L(\tilde Q)L(\tilde X)L(\tilde Q)^{\dagger}\bigr)
=\lvert\det L(\tilde Q)\rvert^{2}\det L(\tilde X)
=\lvert\langle\tilde Q\rangle_{\natural}\rvert^{4}\langle\tilde X\rangle_{\natural}^{2}.
$$

**The circle.** For central complex $\omega$,

$$
\mathrm{Hp}_{\omega\tilde Q}(\tilde X)=\omega\tilde Q\,\tilde X\,\overline{\omega}\tilde Q^{*}=\lvert\omega\rvert^{2}\mathrm{Hp}_{\tilde Q}(\tilde X),
$$

so the operator depends on the parameter through the ray and the modulus: $\mathrm{Hp}_{\omega\tilde Q}=\mathrm{Hp}_{\tilde Q}$ for $\lvert\omega\rvert=1$. In arrays the couple $\bigl(L(\tilde Q),L(\tilde Q)^{\dagger}\bigr)$ is rescaled by $\omega$ and $\bar\omega$, one real rescaling by $\lvert\omega\rvert^{2}$.

**The general parameter, in coordinates.** Write $\Sigma=\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ for the squared Euclidean norm of the four coordinates. The four diagonal entries of (15) are

$$
M_{tt}=\Sigma,\qquad
M_{xx}=\Sigma-2\bigl(\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}\bigr),\qquad
M_{yy}=\Sigma-2\bigl(\lvert Q_x\rvert^{2}+\lvert Q_z\rvert^{2}\bigr),\qquad
M_{zz}=\Sigma-2\bigl(\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}\bigr),
$$

so the trace is

$$
\operatorname{tr}M=4\lvert Q_t\rvert^{2}.
$$

**Read on the array.** The scalar slot of (15) is amplified by the whole $\Sigma$, and each spatial slot by $\Sigma$ minus twice the squared moduli of the two coordinates it does not carry. The four entries are unequal as soon as the vector part is nonzero, and their sum is four times the squared modulus of the scalar coordinate alone.

**The determinant and the rank** are

$$
\det M=\lvert\langle\tilde Q\rangle_{\natural}\rvert^{4},\qquad
\operatorname{rank}M=
\begin{cases}
4,&\langle\tilde Q\rangle_{\natural}\neq0,\\
1,&\tilde Q\ \text{a nonzero zero divisor},\\
0,&\tilde Q=0,
\end{cases}
$$

because $\langle\tilde Q\rangle_{\natural}$ vanishes exactly on the zero divisors of $\mathbb{B}$, and $M$ is a product of two factors of rank two there.

**When the pair is a scalar.** $M=\Sigma\,\mathrm I_4$ exactly when $\vec Q=0$, and then $\Sigma=\lvert Q_t\rvert^{2}$ and the pair is multiplication by the real scalar $\lvert Q_t\rvert^{2}$. For every parameter with a nonzero vector part at least one off-diagonal entry of (15) is nonzero, so the pair mixes the four slots; it is a scalar multiple of the identity only on the scalars.

## The Pair Is Not a One-Sided Multiplication

**The difference of the two families.** Subtracting the right array (11) from the left array (1) leaves the scalar row and the scalar column zero:

$$
\begin{pmatrix}0&0&0&0\\0&0&-Q_z&Q_y\\0&Q_z&0&-Q_x\\0&-Q_y&Q_x&0\end{pmatrix}
\tag{16}
$$

The two families therefore differ by a matrix supported on the vector block alone, and they coincide only when that block vanishes.

**Why the pair cannot be one of them.** Every left matrix and every right matrix has four equal diagonal entries, by (1) and (11). The array (15) has unequal diagonal entries by the formulas above, as soon as the vector part is nonzero. So (15) lies in neither family, and the congruence is not left multiplication by any array, nor right multiplication by any array: **the pair genuinely acts on two sides.**

**What the one-sided multiplication would have been.** The product of the array with its dagger,

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&\bar Q_t\end{pmatrix}}_{L(\tilde Q)^{\dagger}}
\;=\;
\begin{pmatrix}Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t+Q_y\bar Q_z-Q_z\bar Q_y&Q_t\bar Q_y-Q_x\bar Q_z-Q_y\bar Q_t+Q_z\bar Q_x&Q_t\bar Q_z+Q_x\bar Q_y-Q_y\bar Q_x-Q_z\bar Q_t\\-Q_t\bar Q_x+Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_z+Q_x\bar Q_y-Q_y\bar Q_x-Q_z\bar Q_t&-Q_t\bar Q_y+Q_x\bar Q_z+Q_y\bar Q_t-Q_z\bar Q_x\\-Q_t\bar Q_y+Q_x\bar Q_z+Q_y\bar Q_t-Q_z\bar Q_x&-Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t+Q_y\bar Q_z-Q_z\bar Q_y\\-Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_y-Q_x\bar Q_z-Q_y\bar Q_t+Q_z\bar Q_x&-Q_t\bar Q_x+Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z\end{pmatrix}
\tag{17}
$$

and in the other order

$$
\underbrace{\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&\bar Q_z&-\bar Q_y\\-\bar Q_y&-\bar Q_z&\bar Q_t&\bar Q_x\\-\bar Q_z&\bar Q_y&-\bar Q_x&\bar Q_t\end{pmatrix}}_{L(\tilde Q)^{\dagger}}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y&Q_t\bar Q_y+Q_x\bar Q_z-Q_y\bar Q_t-Q_z\bar Q_x&Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x-Q_z\bar Q_t\\-Q_t\bar Q_x+Q_x\bar Q_t+Q_y\bar Q_z-Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_z-Q_x\bar Q_y+Q_y\bar Q_x-Q_z\bar Q_t&-Q_t\bar Q_y-Q_x\bar Q_z+Q_y\bar Q_t+Q_z\bar Q_x\\-Q_t\bar Q_y-Q_x\bar Q_z+Q_y\bar Q_t+Q_z\bar Q_x&-Q_t\bar Q_z+Q_x\bar Q_y-Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z&Q_t\bar Q_x-Q_x\bar Q_t-Q_y\bar Q_z+Q_z\bar Q_y\\-Q_t\bar Q_z+Q_x\bar Q_y-Q_y\bar Q_x+Q_z\bar Q_t&Q_t\bar Q_y+Q_x\bar Q_z-Q_y\bar Q_t-Q_z\bar Q_x&-Q_t\bar Q_x+Q_x\bar Q_t+Q_y\bar Q_z-Q_z\bar Q_y&Q_t\bar Q_t+Q_x\bar Q_x+Q_y\bar Q_y+Q_z\bar Q_z\end{pmatrix}
\tag{18}
$$

Both have the constant diagonal $\Sigma$, and neither mixes the slots the way (15) does: they are $L(\tilde Q\tilde Q^{*})$ and $L(\tilde Q^{*}\tilde Q)$, the left matrices of the two norm elements. **The pair multiplies by $\tilde Q$ on the left and by $\tilde Q^{*}$ on the right of $\tilde X$; the products (17) and (18) multiply by both on the same side of $\tilde X$.** The two agree with the pair only when $\tilde Q$ is central.

**Same determinant, different trace.** By multiplicativity of the determinant, (15), (17) and (18) all have determinant $\lvert\langle\tilde Q\rangle_{\natural}\rvert^{4}$. Their traces are different:

$$
\operatorname{tr}M=4\lvert Q_t\rvert^{2},\qquad
\operatorname{tr}\bigl(L(\tilde Q)L(\tilde Q)^{\dagger}\bigr)=4\Sigma
=4\lvert Q_t\rvert^{2}+4\bigl(\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}\bigr).
$$

The difference of the traces is four times the squared modulus of the vector part, and it is the exact measure of what the exchange of the sides does to the array.

## The Pair Without the Product

**Two operators, not one.** The pair $\bigl(L_{\tilde Q},R_{\tilde Q^{*}}\bigr)$ is a point of $L(\mathbb{B})\times R(\mathbb{B})$, and in the frame it is the couple of arrays

$$
\bigl(L(\tilde Q),R(\tilde Q^{*})\bigr)=\bigl(L(\tilde Q),\,D\,\overline{L(\tilde Q)}\,D\bigr),
$$

that is, (1) together with

$$
\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;\underbrace{\begin{pmatrix}\bar Q_t&-\bar Q_x&-\bar Q_y&-\bar Q_z\\\bar Q_x&\bar Q_t&-\bar Q_z&\bar Q_y\\\bar Q_y&\bar Q_z&\bar Q_t&-\bar Q_x\\\bar Q_z&-\bar Q_y&\bar Q_x&\bar Q_t\end{pmatrix}}_{\overline{L(\tilde Q)}}
\;\underbrace{\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}}_{\natural}
\;=\;
\begin{pmatrix}\bar Q_t&\bar Q_x&\bar Q_y&\bar Q_z\\-\bar Q_x&\bar Q_t&-\bar Q_z&\bar Q_y\\-\bar Q_y&\bar Q_z&\bar Q_t&-\bar Q_x\\-\bar Q_z&-\bar Q_y&\bar Q_x&\bar Q_t\end{pmatrix}
\tag{19}
$$

two arrays, tied entry by entry, the second read from the first by conjugation and the sign matrix. The couple has eight real coordinates, the four complex coefficients of $\tilde Q$, and it is not an operator.

**The product of the two members, with one parameter.** Both sides at the same element:

$$
\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&-Q_z&Q_y\\Q_y&Q_z&Q_t&-Q_x\\Q_z&-Q_y&Q_x&Q_t\end{pmatrix}}_{L(\tilde Q)}
\;\underbrace{\begin{pmatrix}Q_t&-Q_x&-Q_y&-Q_z\\Q_x&Q_t&Q_z&-Q_y\\Q_y&-Q_z&Q_t&Q_x\\Q_z&Q_y&-Q_x&Q_t\end{pmatrix}}_{R(\tilde Q)}
\;=\;
\begin{pmatrix}Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}&-Q_tQ_x&-Q_tQ_y&-Q_tQ_z\\Q_tQ_x&Q_t^{2}-Q_x^{2}+Q_y^{2}+Q_z^{2}&-Q_xQ_y&-Q_xQ_z\\Q_tQ_y&-Q_xQ_y&Q_t^{2}+Q_x^{2}-Q_y^{2}+Q_z^{2}&-Q_yQ_z\\Q_tQ_z&-Q_xQ_z&-Q_yQ_z&Q_t^{2}+Q_x^{2}+Q_y^{2}-Q_z^{2}\end{pmatrix}
\tag{20}
$$

which is the array of $x\mapsto\tilde Qx\tilde Q$. Its first column is $[\tilde Q^{2}]$, and its diagonal entries are unequal, so it is again in neither family.

**What the composition loses.** The congruence is invariant under the circle of the parameter, so it carries seven real coordinates and the couple carries eight. The circle is exactly what the composition forgets, and the difference is the difference between one congruence and the two multiplications that produce it.

**The same tie as a system.** Imposed on one unknown with two data, the couple reads

$$
\tilde Q\tilde X=\tilde Y_1,\qquad \tilde X\tilde Q^{*}=\tilde Y_2,
$$

a first-order system in $\tilde X$, with the compatibility condition $\tilde Q\tilde Y_2=\tilde Y_1\tilde Q^{*}$. Composed, the same tie reads $\tilde Q\tilde X\tilde Q^{*}=\tilde Y$, one equation and one unknown. In arrays the difference is one line: the couple is two products of two arrays, the congruence is one product of three.

## The Two Adjoints

**The word needs a form.** On $\mathbb{B}$ there are two forms, and each has its adjoint. The symmetric form $\operatorname{Sc}(\tilde X\tilde Y)$ has Gram matrix $D$ in the frame; the coefficient form $\operatorname{Sc}(\tilde X^{*}\tilde Y)$ has Gram matrix $\mathrm I_4$. The adjoint of an operator for a form is fixed by $\langle A\tilde X,\tilde Y\rangle=\langle\tilde X,A^{\mathrm{ad}}\tilde Y\rangle$, and on arrays it is the transposed array conjugated by the Gram matrix.

| adjoint | form | on the array | on the operator |
|---|---|---|---|
| plain | $\operatorname{Sc}(\tilde X\tilde Y)$, Gram $D$ | $D\,L(\tilde Q)^{\mathsf T}D=R(\tilde Q)$ | $L_{\tilde Q}\mapsto R_{\tilde Q}$ |
| Hermitian | $\operatorname{Sc}(\tilde X^{*}\tilde Y)$, Gram $\mathrm I_4$ | $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$ | $L_{\tilde Q}\mapsto L_{\tilde Q^{*}}$ |

**The two adjoints compose to the pair.** The plain adjoint changes the side and keeps the parameter; the Hermitian adjoint stars the parameter and keeps the side. Applying them in the two orders to $L_{\tilde Q}$ gives the same operator,

$$
R_{\tilde Q^{*}}=\bigl(L_{\tilde Q}^{\dagger}\bigr)^{\approx}=\bigl(L_{\tilde Q}^{\approx}\bigr)^{\dagger},
$$

so **the two adjoints commute, and their composite is the second member of the pair.** The star on the parameter and the exchange of the sides are one operation each, and the pair is the two of them.

**Why the Hermitian adjoint is the one that carries the star.** The eigenvalue problems of the physical corpus are posed for the coefficient form, where the adjoint is the conjugate transpose, and the conjugate transpose of $L(\tilde Q)$ is (2). The plain adjoint is the adjoint for the symmetric form of the algebra; it produces the right multiplication of the same parameter and is blind to the star. The two coincide only for real central parameters, where both give $c\,\mathrm I_4$ with $c$ real.

## Summary

The three operators of one element are three products of one array. The left multiplication is $X\mapsto L(\tilde Q)X$, and its operator matrix in the frame is $L(\tilde Q)$ itself. The right multiplication is $X\mapsto XL(\tilde Q)$, so the right multiplication by the Hermitian conjugate is $X\mapsto XL(\tilde Q)^{\dagger}$. The exchange of the sides is the dagger, because the dagger reverses the order of a product, $(AB)^{\dagger}=B^{\dagger}A^{\dagger}$, whence $R_{\tilde Q^{*}}=\ast L_{\tilde Q}\ast$.

The Hermitian pair is the two of them composed, and it is a congruence, $X\mapsto L(\tilde Q)XL(\tilde Q)^{\dagger}$. It preserves the two halves of the algebra for every parameter, it is multiplicative with the order kept, its determinant is $\lvert\langle\tilde Q\rangle_{\natural}\rvert^{4}\langle\tilde X\rangle_{\natural}^{2}$, its own array has determinant $\lvert\langle\tilde Q\rangle_{\natural}\rvert^{4}$ and trace $4\lvert Q_t\rvert^{2}$, and it is invariant under the circle of the parameter. It lies in neither family of arrays, so it is not a one-sided multiplication, and it carries seven real coordinates against the eight of the uncomposed couple.

The dictionary between the element and the array has four entries: the identity is $L(\tilde Q)$, the quaternion conjugation the transpose, the Hermitian conjugation the dagger, the coefficient conjugation the entrywise conjugate. Every identity of this article is one of the four applied to a product.

## Verification

Every display above was recomputed on an explicit implementation of the algebra in the axis-free frame, with random complex coordinates and with zero divisors, outside the repository.

| claim | check |
|---|---|
| $L(\tilde Q_1\tilde Q_2)=L(\tilde Q_1)L(\tilde Q_2)$ | exact, all basis pairs |
| $L(\tilde Q)^{\mathsf T}=L(\tilde Q^{\natural})$, $L(\tilde Q)^{\dagger}=L(\tilde Q^{*})$, $\overline{L(\tilde Q)}=L(\bar{\tilde Q})$ | exact, $50$ random parameters |
| $D\,L(\tilde Q^{\natural})\,D=R(\tilde Q)$, $D\,\overline{L(\tilde Q)}\,D=R(\tilde Q^{*})$ | exact, $50$ random parameters |
| $L(\tilde Q)R(\tilde Q)=L(\tilde Q^{2})$, and $M$ diagonal $(\Sigma,\Sigma-2(\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2}),\dots)$ | exact |
| $\operatorname{tr}M=4\lvert Q_t\rvert^{2}$, $\det M=\lvert\langle\tilde Q\rangle_{\natural}\rvert^{4}$ | $50$ random parameters |
| $\operatorname{tr}\bigl(L(\tilde Q)L(\tilde Q)^{\dagger}\bigr)=4\Sigma$, same determinant | $50$ random parameters |
| $\operatorname{rank}M=4$ when $\langle\tilde Q\rangle_{\natural}\neq0$, $1$ on six zero divisors, $0$ at $\tilde Q=0$ | exact |
| (15) lies in neither the left nor the right family when $\vec Q\neq0$ | $50$ random parameters |
| $L(\tilde Q)L(\tilde X)L(\tilde Q)^{\dagger}=L(\tilde Q\tilde X\tilde Q^{*})$ | exact, $50$ random pairs |
| the two halves are preserved | $40$ random Hermitian and $40$ random anti-Hermitian $\tilde X$ |
| $\mathrm{Hp}_{\tilde P}\mathrm{Hp}_{\tilde Q}=\mathrm{Hp}_{\tilde P\tilde Q}$ | exact, $30$ random pairs |

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $L(\tilde Q)$, $R(\tilde Q)$ | the left and the right regular matrix of $\tilde Q$ in the axis-free frame, $L(\tilde Q)=L_{\mathrm{axf}}(\tilde Q)$ |
| $L_{\tilde Q}$, $R_{\tilde Q}$ | left and right multiplication by $\tilde Q$, $L_{\tilde Q}(\tilde X)=\tilde Q\tilde X$ and $R_{\tilde Q}(\tilde X)=\tilde X\tilde Q$ |
| $\mathrm{Hp}_{\tilde Q}$ | the Hermitian pair, $\mathrm{Hp}_{\tilde Q}=L_{\tilde Q}R_{\tilde Q^{*}}$ |
| $\tilde Q^{\natural}$, $\tilde Q^{*}$, $\bar{\tilde Q}$ | quaternion conjugation, Hermitian conjugation, coefficient conjugation |
| $D$ | the sign matrix $\operatorname{diag}(1,-1,-1,-1)$, Gram matrix of $\operatorname{Sc}(\tilde X\tilde Y)$, its own inverse |
| $\langle\tilde Q\rangle_{\natural}$ | the quaternionic norm $Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$ |
| $\Sigma$ | the squared Euclidean norm $\sum_{\imath}\lvert Q_{\imath}\rvert^{2}$ of the four coordinates |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | the Hermitian and the anti-Hermitian halves, the fixed spaces of $+1$ and $-1$ of $\ast$ |
| $A^{\approx}$, $A^{\dagger}$ | the plain adjoint and the Hermitian adjoint of an operator |

## Further Reading

- [Operators Acting on One Side](../articles_maths/operators-acting-on-one-side.html), for the two regular families, their injectivity and their composition laws
- [Operators Acting on Two Sides](../articles_maths/operators-acting-on-two-sides.html), for the complex cone of two-sided operators of which the pair is a real slice
- [The Hermitian Pair of Operators Acting on Two Sides](../articles_maths/the-hermitian-pair-of-operators-acting-on-two-sides.html), for the multiplicativity, the sector preservation and the Lorentz action proved abstractly
- [$M_4(\mathbb{C})$ Axis-Free Representation](../articles_maths/m4c-axis-free-representation.html), for the frame, the two regular matrices and the sign matrix
- [The Transposition of the Two Sides](../articles_maths/the-transposition-of-the-two-sides.html), for the transport of the parameter by an anti-automorphism, which is the dagger here
- [Matrix Representations Conventions](../articles_physics/matrix-representations-conventions.html), for the two regular matrices in a general frame and the stitch between them
