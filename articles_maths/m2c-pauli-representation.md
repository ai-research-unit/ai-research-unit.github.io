# __$M_2(\mathbb{C})$ Pauli Representation__

## Introduction

**The question.** This article defines the $2\times2$ Pauli representation of the biquaternion algebra and reads its consequences. It is the primary matrix model of the algebra: the $4\times4$ Pauli representation is the regular representation built from this one, and the constatation on which it rests is that the four Pauli images obey the multiplication rules of the four units.

**The definition in one line.** The scalar unit goes to the identity and the three spatial units go to $-i$ times the three Pauli matrices,
$$
\mathsf M_2(e_t)=\mathrm I_2,\qquad
\mathsf M_2(\vec e_x)=-i\sigma_1,\qquad
\mathsf M_2(\vec e_y)=-i\sigma_2,\qquad
\mathsf M_2(\vec e_z)=-i\sigma_3,
$$
and $\mathsf M_2$ is extended $\mathbb C$-linearly to all of $\mathbb{B}$. Since the four images form a basis of $M_2(\mathbb{C})$, this linear map is bijective; §*The Definition and the Constatation* verifies that it respects the biquaternion product, so it is an algebra isomorphism
$$
\mathsf M_2:\mathbb{B}\longrightarrow M_2(\mathbb{C}).
$$

**What one block says.** The $4\times4$ regular matrices of an element are
$$
L(\tilde Q)=\mathrm I_2\otimes A,\qquad
R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2,\qquad
A=\mathsf M_2(\tilde Q).
$$
The block $A$ occurs twice in $L$ and $A^{\mathsf T}$ twice in $R$, so the $4\times4$ display repeats the information of one $2\times2$ matrix. This article reads that matrix on its own: the trace $2Q_t$, the determinant $\langle\tilde Q\rangle_{\natural}$, the eigenvalues $Q_t\pm iB$, the spectral projectors, the adjugate and the four norms.

**The left and the right.** The two sides are read on the coordinate pairs of the matrix-unit basis. Put $F_{ij}=\mathsf M_2^{-1}(E_{ij})$, and write $F_1=F_{11}$, $F_2=F_{21}$, $F_3=F_{12}$, $F_4=F_{22}$. In the pair $(F_1,F_2)$ left multiplication by $\tilde Q$ has matrix $A$; in the pair $(F_3,F_4)$ it has the same matrix. In the pair $(F_1,F_3)$ right multiplication has matrix $A^{\mathsf T}$; in the pair $(F_2,F_4)$ it has the same matrix. The two matrices are transposes, and the transpose is the stitch. The left and the right actions live on different pairs, so there is no statement that $A$ and $A^{\mathsf T}$ commute.

**What is kept and what is lost.** The matrix-unit basis, the two pairs of coordinate planes, the left and right matrices, the stitch, the product, the trace and the determinant all pass to the $2\times2$ model. The axis-free basis switch of the $4\times4$ article becomes the identity: the $2\times2$ model is already in the matrix-unit basis. The sign matrix of the axis-free basis stitch and the swap matrix of the $4\times4$ display are invisible on one block.

**The algebra.** The algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, with $\vec e_k^2=-e_t$ and $\vec e_x\vec e_y=\vec e_z$, $\vec e_y\vec e_z=\vec e_x$, $\vec e_z\vec e_x=\vec e_y$; the central scalar imaginary is $i$. Write $Q_\mu=q_\mu+iq'_\mu$ with $q_\mu,q'_\mu\in\mathbb{R}$, and put $B^2=Q_x^2+Q_y^2+Q_z^2$ and $\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2=Q_t^2+Q_x^2+Q_y^2+Q_z^2$.

**The matrix-unit preimages.** The four elements
$$
F_1=\tfrac12(e_t+i\vec e_z),\qquad
F_2=\tfrac12(i\vec e_x+\vec e_y),\qquad
F_3=\tfrac12(i\vec e_x-\vec e_y),\qquad
F_4=\tfrac12(e_t-i\vec e_z),
$$
are the preimages under $\mathsf M_2$ of the four matrix units $E_{11},E_{21},E_{12},E_{22}$. The matrix units are $E_{ij}$, $\operatorname{Tr}$ is the $2\times2$ trace, and the Pauli matrices are
$$
\sigma_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
\sigma_2=\begin{pmatrix}0&-i\\ i&0\end{pmatrix},\qquad
\sigma_3=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

**The order of the article.** The definition and the verification of the multiplication rules come first (§*The Definition and the Constatation*). The matrix-unit basis and its coordinates follow (§*The Matrix-Unit Basis*). The left and the right matrices are read on the coordinate pairs (§*The Left and Right Matrices*), then the images of the four units (§*The Images of the Four Units*) and the stitch between the two sides (§*The Stitch Between the Left and the Right*). The compression maps and the surviving switch follow (§*The Compression and the Switch*), and then the entry-size quantities: the product, the trace and the determinant (§*The Product*, §*The Trace*, §*The Determinant*). The spectral projectors, the diagonalising matrix, the adjugate and the inverse, and the four norms are new at the element size (§*The Spectral Projectors*, §*The Adjugate and the Inverse*, §*The Four Norms*).

**Boundaries.** This article is the $2\times2$ primary model; *$M_4(\mathbb{C})$ Pauli Representation* is its $4\times4$ regular version. The algebra and the multiplication table are *Introduction to the Algebra of Biquaternions*; the element, its coordinates and the four conjugations are *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra*. The general theory of the two families is *Families of Matrix Representations*, and the matrix-unit tensor display is *Matrix Representations Conventions*.

## The Definition and the Constatation

**The four images.** Define the $\mathbb C$-linear map $\mathsf M_2$ on the four units by
$$
\mathsf M_2(e_t)=\mathrm I_2,\qquad
\mathsf M_2(\vec e_x)=-i\sigma_1,\qquad
\mathsf M_2(\vec e_y)=-i\sigma_2,\qquad
\mathsf M_2(\vec e_z)=-i\sigma_3,
$$
so that for $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$,
$$
\mathsf M_2(\tilde Q)
=Q_t\mathrm I_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr)
=\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}.
$$

**The constatation.** The Pauli images satisfy the same relations as the units:
$$
\mathsf M_2(\vec e_k)^2=-\mathrm I_2=\mathsf M_2(-e_t)\qquad(k=x,y,z),
$$
and
$$
\mathsf M_2(\vec e_x)\mathsf M_2(\vec e_y)=\mathsf M_2(\vec e_z),\qquad
\mathsf M_2(\vec e_y)\mathsf M_2(\vec e_z)=\mathsf M_2(\vec e_x),\qquad
\mathsf M_2(\vec e_z)\mathsf M_2(\vec e_x)=\mathsf M_2(\vec e_y).
$$
The first line is direct: $\sigma_k^2=\mathrm I_2$ and $(-i)^2=-1$, so $(-i\sigma_k)^2=-\mathrm I_2$. For the second, $\sigma_1\sigma_2=i\sigma_3$ gives
$(-i\sigma_1)(-i\sigma_2)=(-1)\sigma_1\sigma_2=-i\sigma_3=\mathsf M_2(\vec e_z)$, and the cyclic permutations give the other two. Equivalently, the four matrices obey the multiplication table of the four units; therefore, by linearity,
$$
\mathsf M_2(\tilde Q_1\tilde Q_2)=\mathsf M_2(\tilde Q_1)\mathsf M_2(\tilde Q_2)
$$
for all $\tilde Q_1,\tilde Q_2\in\mathbb B$.

**The isomorphism.** The four matrices $\mathrm I_2,\sigma_1,\sigma_2,\sigma_3$ are linearly independent over $\mathbb C$ and span $M_2(\mathbb C)$, so $\mathsf M_2$ is a bijective algebra homomorphism. Its inverse sends $E_{11},E_{21},E_{12},E_{22}$ back to $F_1,F_2,F_3,F_4$.

## The Matrix-Unit Basis

**The preimage basis.** The four matrix units $E_{ij}=e_ie_j^{\mathsf T}$ satisfy
$$
E_{ij}E_{kl}=\delta_{jk}E_{il}.
$$
Since $\mathsf M_2$ is an algebra isomorphism, the preimages $F_{ij}=\mathsf M_2^{-1}(E_{ij})$ satisfy the same rule, and the ordered quadruple
$$
\mathcal{F}=(F_1,F_2,F_3,F_4)=(F_{11},F_{21},F_{12},F_{22})
$$
is a $\mathbb{C}$-basis of $\mathbb{B}$. The four vectors are
$$
F_1=\tfrac12(e_t+i\vec e_z),\qquad
F_2=\tfrac12(i\vec e_x+\vec e_y),\qquad
F_3=\tfrac12(i\vec e_x-\vec e_y),\qquad
F_4=\tfrac12(e_t-i\vec e_z),
$$
the preimages of $E_{11},E_{21},E_{12},E_{22}$. No other property of the four basis vectors is used below.

**The coordinates.** An element written in the basis $\mathcal{F}$ is
$$
\tilde Q=aF_1+cF_2+bF_3+dF_4,\qquad a,b,c,d\in\mathbb{C},
$$
and its image is
$$
\mathsf M_2(\tilde Q)=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
$$
Comparing with the Pauli display gives
$$
a=Q_t-iQ_z,\qquad b=-iQ_x-Q_y,\qquad c=-iQ_x+Q_y,\qquad d=Q_t+iQ_z .
$$

**The four coordinate planes.** The left action preserves the two planes
$$
U_1=\mathbb{C}F_1\oplus\mathbb{C}F_2,\qquad
U_2=\mathbb{C}F_3\oplus\mathbb{C}F_4,
$$
and the right action preserves the two planes
$$
V_1=\mathbb{C}F_1\oplus\mathbb{C}F_3,\qquad
V_2=\mathbb{C}F_2\oplus\mathbb{C}F_4.
$$
The pairs $(F_1,F_2)$ and $(F_3,F_4)$ are the left bases; the pairs $(F_1,F_3)$ and $(F_2,F_4)$ are the right bases. The left action on each $U_i$ has the same matrix, and the right action on each $V_i$ has the same matrix; the two matrices are read in the next section.

## The Left and Right Matrices

**The left matrix.** On $U_1$, in the basis $(F_1,F_2)$, left multiplication by $\tilde Q$ has the matrix $A$. On $U_2$, in the basis $(F_3,F_4)$, it has the same matrix. The two columns in the first basis are
$$
\tilde QF_1=aF_1+cF_2,\qquad
\tilde QF_2=bF_1+dF_2,
$$
and the two columns in the second are
$$
\tilde QF_3=aF_3+cF_4,\qquad
\tilde QF_4=bF_3+dF_4 .
$$
In both bases the columns are $(a,c)$ and $(b,d)$, so
$$
L(\tilde Q)=\begin{pmatrix}a&b\\c&d\end{pmatrix}=A.
$$
The computation in the first basis is the left action on a pair; the second basis repeats it.

**The right matrix.** On $V_1$, in the basis $(F_1,F_3)$, right multiplication by $\tilde Q$ has the matrix $A^{\mathsf T}$. On $V_2$, in the basis $(F_2,F_4)$, it has the same matrix. The two columns in the first basis are
$$
F_1\tilde Q=aF_1+bF_3,\qquad
F_3\tilde Q=cF_1+dF_3,
$$
and the two columns in the second are
$$
F_2\tilde Q=aF_2+bF_4,\qquad
F_4\tilde Q=cF_2+dF_4 .
$$
In both bases the columns are $(a,b)$ and $(c,d)$, so
$$
R(\tilde Q)=\begin{pmatrix}a&c\\b&d\end{pmatrix}=A^{\mathsf T}.
$$
The right matrix is the transpose of the left matrix. This is the whole content of the compression: the left action reads the columns of $A$, the right action reads the rows, and a row written as a column is the transpose.

**The example.** For
$$
\tilde Q=(2+i)e_t+(1-i)\vec e_x+3\vec e_y+i\vec e_z,
$$
the two matrices are
$$
A=\begin{pmatrix}3+i&-4-i\\2-i&1+i\end{pmatrix},\qquad
A^{\mathsf T}=\begin{pmatrix}3+i&2-i\\-4-i&1+i\end{pmatrix}.
$$
The trace is $4+2i=2(2+i)=2Q_t$, and the determinant is
$$
(2+i)^2+(1-i)^2+3^2+i^2=(3+4i)+(-2i)+9-1=11+2i=\langle\tilde Q\rangle_{\natural}.
$$

**A note on the element.** The matrix $A$ is the matrix of the element itself, not a regular matrix on a larger space. The left action is multiplication by $A$ on the coordinate plane $U_1$; the right action is multiplication by $A^{\mathsf T}$ on the coordinate plane $V_1$. There is no ambient $4\times4$ space in the compressed model, and the two actions are not two operators on one space.

**Against the $4\times4$ article.** There the same two matrices are §*The Left Family* and §*The Right Family*, displayed as the Kronecker products $\mathrm I_2\otimes A$ and $A^{\mathsf T}\otimes\mathrm I_2$. The compression keeps the block and drops the identity factor. The two bases used above are the two columns of that repeated block: the first block acts on $(F_1,F_2)$, the second on $(F_3,F_4)$, and the right action uses the pairs $(F_1,F_3)$ and $(F_2,F_4)$.

## The Images of the Four Units

**The left matrices.** The four left matrices are the images of the four units under the model:
$$
\mathsf M_2(e_t)=\mathrm I_2,\qquad
\mathsf M_2(\vec e_x)=-i\sigma_1,\qquad
\mathsf M_2(\vec e_y)=-i\sigma_2,\qquad
\mathsf M_2(\vec e_z)=-i\sigma_3,
$$
that is,
$$
\mathrm I_2,\qquad
-i\sigma_1=\begin{pmatrix}0&-i\\-i&0\end{pmatrix},\qquad
-i\sigma_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
-i\sigma_3=\begin{pmatrix}-i&0\\0&i\end{pmatrix}.
$$
Each has determinant $1$; the identity has trace $2$ and the three others trace $0$. The four are linearly independent and form a basis of $M_2(\mathbb{C})$.

**Why the factor $i$, and why the signs.** The images must reproduce the two relations that define the algebra. The first is the square,
$$
\mathsf M_2(\vec e_k)^2=\mathsf M_2(\vec e_k^2)=\mathsf M_2(-e_t)=-\mathrm I_2 .
$$
The Pauli matrices are Hermitian and satisfy $\sigma_k^2=\mathrm I_2$, so the image must be $i$ times a Pauli matrix: the factor $i$ is exactly what turns $+\mathrm I_2$ into $-\mathrm I_2$, and without it the image of $\vec e_k$ would square to the image of $e_t$. The second relation is the cross-product,
$$
\vec e_x\vec e_y=\vec e_z .
$$
Since $\sigma_1\sigma_2=i\sigma_3$, the product of the two images is
$$
(-i\sigma_1)(-i\sigma_2)=(-i)^2\sigma_1\sigma_2=-\sigma_1\sigma_2=-i\sigma_3=\mathsf M_2(\vec e_z),
$$
and the signs of the three images are fixed by this line. With the opposite overall sign the same product would give $-i\sigma_3$ while the image of $\vec e_z$ would be $+i\sigma_3$, and the cross-relation would be lost. The factor and the signs are not conventions laid on the algebra: they are the algebra read in matrices.

**The right matrices.** The four right matrices are the transposes:
$$
\mathsf M_2(e_t)^{\mathsf T}=\mathrm I_2,\qquad
\mathsf M_2(\vec e_x)^{\mathsf T}=-i\sigma_1,\qquad
\mathsf M_2(\vec e_y)^{\mathsf T}=i\sigma_2,\qquad
\mathsf M_2(\vec e_z)^{\mathsf T}=-i\sigma_3 .
$$
The matrices $\sigma_1$ and $\sigma_3$ are symmetric, and $\sigma_2$ is antisymmetric, so transposition fixes $\mathrm I_2$, $-i\sigma_1$ and $-i\sigma_3$ and negates $-i\sigma_2$. The right family differs from the left by the sign of the second matrix alone. Each has determinant $1$; the identity has trace $2$ and the three others trace $0$. The four are a basis of $M_2(\mathbb{C})$.

**The two families in one space.** In the $4\times4$ article the left and right families are bases of two different four-dimensional subspaces of $M_4(\mathbb{C})$. In the compressed model both are bases of the same space $M_2(\mathbb{C})$. This is not an identification of the two copies: the left family is read on $U_1,U_2$, the right family on $V_1,V_2$, and the two actions remain different. It is the compression of the two copies to the one algebra that carries both.

**The products.** The four left matrices multiply as the four units do,
$$
\mathsf M_2(\vec e_x)\mathsf M_2(\vec e_y)=\mathsf M_2(\vec e_z),\qquad
\mathsf M_2(\vec e_y)\mathsf M_2(\vec e_x)=-\mathsf M_2(\vec e_z),
$$
$$
\mathsf M_2(\vec e_z)\mathsf M_2(\vec e_x)=\mathsf M_2(\vec e_y),\qquad
\mathsf M_2(\vec e_x)^2=\mathsf M_2(\vec e_y)^2=\mathsf M_2(\vec e_z)^2=-\mathrm I_2 .
$$
For the right family the two factors are exchanged,
$$
\mathsf M_2(\vec e_x)^{\mathsf T}\mathsf M_2(\vec e_y)^{\mathsf T}=-\mathsf M_2(\vec e_z)^{\mathsf T},\qquad
\mathsf M_2(\vec e_y)^{\mathsf T}\mathsf M_2(\vec e_x)^{\mathsf T}=\mathsf M_2(\vec e_z)^{\mathsf T}.
$$
The sign of $\sigma_2$ is the only difference between the two families, and it is the matrix form of the anti-automorphism.

**Trace and determinant.** Every matrix of the two families is invertible, with determinant $1$; the identity has trace $2$ and the other matrices trace $0$. The algebra is simple and has zero divisors, and the invertibility of the four units does not extend to the complex span.

## The Stitch Between the Left and the Right

**The transpose.** For every $\tilde Q$,
$$
R(\tilde Q)=L(\tilde Q)^{\mathsf T},\qquad
L(\tilde Q)=R(\tilde Q)^{\mathsf T}.
$$
The stitch is the plain transpose. There is no sign matrix and no swap matrix in the compressed formula.

**In full.** For a matrix written entrywise,
$$
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad
A^{\mathsf T}=\begin{pmatrix}a&c\\b&d\end{pmatrix}.
$$
The diagonal entries are fixed, and the two off-diagonal entries are exchanged. In the coordinates of §*The Matrix-Unit Basis* the exchange is
$$
b\longleftrightarrow c,
$$
with $a$ and $d$ fixed.

**Why the transpose.** The left action is read by columns on the pairs $(F_1,F_2)$ and $(F_3,F_4)$: the first column of $A$ is the image of $F_1$, the second the image of $F_2$. The right action is read by rows on the pairs $(F_1,F_3)$ and $(F_2,F_4)$: the first row of $A$ is the image of $F_1$, the second the image of $F_3$. Writing a row as a column transposes the matrix. The two pairings differ by the exchange $F_2\leftrightarrow F_3$, and that exchange is exactly the exchange of the column index with the row index.

**Against the $4\times4$ article.** There the stitch is
$$
R(\tilde Q)=\mathsf P\,L(\tilde Q)^{\mathsf T}\mathsf P,
$$
with $\mathsf P$ the permutation of the second and third coordinates (§*The Stitch Between the Two Families*). The permutation exchanges the two tensor slots, and one of the two slots is the identity factor: $\mathsf P(\mathrm I_2\otimes A^{\mathsf T})\mathsf P=A^{\mathsf T}\otimes\mathrm I_2$, which is $R$. On one block there is no slot left to exchange, the permutation acts as the identity, and the stitch is the plain transpose $R=A^{\mathsf T}$. The $4\times4$ statement is a transpose conjugated; the $2\times2$ statement is the transpose; the conjugation is invisible here because the two slots it swaps are one block and one identity.

**The anti-automorphism.** The transpose is an anti-automorphism of $M_2(\mathbb{C})$:
$$
(A_1A_2)^{\mathsf T}=A_2^{\mathsf T}A_1^{\mathsf T},\qquad
(A^{\mathsf T})^{\mathsf T}=A .
$$
It preserves the trace and the determinant,
$$
\operatorname{Tr}A^{\mathsf T}=\operatorname{Tr}A,\qquad
\det A^{\mathsf T}=\det A,
$$
so the two matrices of the same element have the same invariants.

**The element-level reading.** The transpose is the image of the anti-automorphism $\varrho$ of $\mathbb{B}$ that fixes $e_t,\vec e_x,\vec e_z$ and negates $\vec e_y$:
$$
\varrho(Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z)
=Q_te_t+Q_x\vec e_x-Q_y\vec e_y+Q_z\vec e_z,\qquad
\mathsf M_2(\varrho(\tilde Q))=\mathsf M_2(\tilde Q)^{\mathsf T}.
$$
The map $\varrho$ is an anti-automorphism, not an automorphism, and it is not the quaternion conjugation $\natural$, which negates all three vector coefficients. The transpose of the matrix is the image of this reflection of the $y$ axis.

**The relation to the $4\times4$ stitch.** The $4\times4$ stitch is
$$
R(\tilde Q)=\mathsf P\,L(\tilde Q)^{\mathsf T}\mathsf P,
$$
with $\mathsf P$ the swap of the two middle basis vectors $F_2\leftrightarrow F_3$. The compression keeps one block from each tensor factor. On that block the swap $\mathsf P$ exchanges the two middle basis vectors, and they index the row and the column of the block; the block of the stitched matrix is therefore the transpose of the block of $L$. The sign matrix of the axis-free basis stitch and the swap matrix of the matrix-unit stitch have no separate $2\times2$ image: the axis-free basis display is not compressed, and the swap acts on the tensor factors, of which the block keeps one at a time. The only trace of the swap is the exchange $b\leftrightarrow c$.

## The Compression and the Switch

**The two blocks.** In the order $\mathcal{F}$,
$$
L(\tilde Q)=\mathrm I_2\otimes A,\qquad
R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2 .
$$
In the order $\mathcal{F}'=(F_1,F_3,F_2,F_4)$,
$$
L(\tilde Q)=A\otimes\mathrm I_2,\qquad
R(\tilde Q)=\mathrm I_2\otimes A^{\mathsf T}.
$$
The left copy is block diagonal in $\mathcal{F}$ with the block $A$ twice; the right copy is block diagonal in $\mathcal{F}'$ with the block $A^{\mathsf T}$ twice. The two orders differ by the swap $F_2\leftrightarrow F_3$. Each copy therefore has one block, repeated twice, and the compression keeps one copy of it.

**The compression maps.** Define the inflations
$$
\iota_L(A)=\mathrm I_2\otimes A\quad\text{in }\mathcal{F},\qquad
\iota_R(B)=\mathrm I_2\otimes B\quad\text{in }\mathcal{F}'.
$$
They are algebra isomorphisms onto the left and right copies. Their inverses on the copies are the compressions $\kappa_L$ and $\kappa_R$. Then
$$
\kappa_L\bigl(L(\tilde Q)\bigr)=\mathsf M_2(\tilde Q)=A,\qquad
\kappa_R\bigl(R(\tilde Q)\bigr)=\mathsf M_2(\tilde Q)^{\mathsf T}=A^{\mathsf T}.
$$
Equivalently,
$$
\kappa_L\circ L=\mathsf M_2,\qquad
\kappa_R\circ R=\mathrm{J}\circ\mathsf M_2,
$$
where $\mathrm{J}(A)=A^{\mathsf T}$. The first composition is an algebra isomorphism; the second is an anti-isomorphism, because $R$ is anti-multiplicative and $\mathrm{J}$ is an anti-automorphism.

**The fixed-order extraction is not multiplicative.** The block extraction in a fixed order is not an algebra map on the ambient $M_4(\mathbb{C})$. Let $\kappa_0$ be the extraction of the block in rows and columns $1,2$ of the matrix-unit order, and let $G_{ij}$ be the $4\times4$ matrix units. Then $\kappa_0(G_{13})=\kappa_0(G_{31})=0$, while $G_{13}G_{31}=G_{11}$ has block $E_{11}$:
$$
\kappa_0(G_{13}G_{31})=E_{11}\neq0=\kappa_0(G_{13})\kappa_0(G_{31}).
$$
The compression is defined on the two copies, in their own orders, not on the ambient.

**The invariants under compression.** The tensor forms give
$$
\operatorname{Tr}L(\tilde Q)=2\operatorname{Tr}A=4Q_t,\qquad
\det L(\tilde Q)=(\det A)^2=\langle\tilde Q\rangle_{\natural}^2,
$$
$$
\operatorname{Tr}R(\tilde Q)=2\operatorname{Tr}A^{\mathsf T}=4Q_t,\qquad
\det R(\tilde Q)=(\det A)^2=\langle\tilde Q\rangle_{\natural}^2,
$$
and
$$
\operatorname{rank}L(\tilde Q)=2\operatorname{rank}A,\qquad
\operatorname{rank}R(\tilde Q)=2\operatorname{rank}A .
$$
The factors $2$ and the square are the only changes from the $2\times2$ invariants.

**No axis-free basis switch remains.** The $4\times4$ article has a change matrix $C_{\mathrm{mu}}$ between the matrix-unit basis and the axis-free basis,
$$
C_{\mathrm{mu}}=\frac12\begin{pmatrix}1&0&0&1\\0&i&i&0\\0&1&-1&0\\i&0&0&-i\end{pmatrix},
\qquad
\det C_{\mathrm{mu}}=-\tfrac14 .
$$
The matrix $C_{\mathrm{mu}}$ mixes the four basis vectors across the two coordinate planes: its columns are the four basis vectors, and the compression keeps one pair, so $C_{\mathrm{mu}}$ has no $2\times2$ image. The $2\times2$ model is already in the matrix-unit basis: $\mathsf M_2(\tilde Q)$ is the matrix of the left action in the basis $(F_1,F_2)$, and its transpose is the matrix of the right action in the basis $(F_1,F_3)$. The switch of the compressed model is the identity. The only surviving exchange is the swap $F_2\leftrightarrow F_3$, which is what makes the right block the transpose of the left; that transpose is already the stitch.

**What does not compress.** The two $4\times4$ families commute, $L(\tilde Q_1)R(\tilde Q_2)=R(\tilde Q_2)L(\tilde Q_1)$, because they act on the two tensor factors. The two $2\times2$ matrices need not commute, and they are not operators on one space. The mixed trace
$$
\operatorname{Tr}\bigl(L(\tilde Q_1)R(\tilde Q_2)\bigr)=4Q_{1t}Q_{2t}
$$
is a trace over both factors; it does not descend to a trace of $A_1A_2^{\mathsf T}$. The two bases are two bases of the same $2\times2$ space, not bases of two different subspaces. These are the three places where the compression changes the statement, and they are the reason the $2\times2$ article is not a verbatim copy of the $4\times4$ one.

## The Product

**The left product.** For all $\tilde Q_1,\tilde Q_2$,
$$
L(\tilde Q_1\tilde Q_2)=L(\tilde Q_1)L(\tilde Q_2),\qquad
L(\tilde Q^n)=L(\tilde Q)^n,\qquad
L(\tilde Q^{-1})=L(\tilde Q)^{-1},
$$
the last when either side exists, that is when $\langle\tilde Q\rangle_{\natural}\neq0$. In the matrix model this is the multiplicativity of $\mathsf M_2$.

**The right product.** The right action is anti-multiplicative:
$$
R(\tilde Q_1\tilde Q_2)=R(\tilde Q_2)R(\tilde Q_1),\qquad
R(\tilde Q^n)=R(\tilde Q)^n,\qquad
R(\tilde Q^{-1})=R(\tilde Q)^{-1}.
$$
The reversal is the reversal of the order of the factors in the product $X\tilde Q$.

**No commutation.** The matrices $A$ and $A^{\mathsf T}$ need not commute. For $\tilde Q=F_2$,
$$
A=E_{21}=\begin{pmatrix}0&0\\1&0\end{pmatrix},\qquad
A^{\mathsf T}=E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix},
$$
and
$$
AA^{\mathsf T}=E_{22}\neq E_{11}=A^{\mathsf T}A .
$$
The two matrices are the left and right matrices of the same element, but they act on the two different planes $U_1$ and $V_1$. There is no product of the two actions in the compressed model, and no commutation theorem to state.

**Against the $4\times4$ article.** The three identities above are §*The Product* of the $4\times4$ article with the identity factor removed: $\mathrm I_2\otimes A$ makes the left product a product of blocks, and $A^{\mathsf T}\otimes\mathrm I_2$ makes the right product the reversed product of blocks. The reversal is the reversal of the element order in both sizes; the only difference is that the $4\times4$ display carries the identity factor and this one does not.

**The mixed trace.** The product $A_1A_2^{\mathsf T}$ is a matrix product, not the compression of $L(\tilde Q_1)R(\tilde Q_2)$. Its trace is
$$
\operatorname{Tr}(A_1A_2^{\mathsf T})=2\operatorname{Sc}\bigl(\tilde Q_1\varrho(\tilde Q_2)\bigr),
$$
which involves the vector parts through the reflection $\varrho$. The $4\times4$ mixed trace $4Q_{1t}Q_{2t}$ is the trace over the two tensor factors, and it is not the trace of this $2\times2$ product. The $2\times2$ mixed trace reduces to $2Q_{1t}Q_{2t}$ when the vector parts vanish, so the two differ by the factor $2$ and by the vector terms.

## The Trace

**Twice the scalar part.** For
$$
A=\begin{pmatrix}Q_t-iQ_z&-iQ_x-Q_y\\-iQ_x+Q_y&Q_t+iQ_z\end{pmatrix},
$$
the diagonal entries are $Q_t-iQ_z$ and $Q_t+iQ_z$, so
$$
\operatorname{Tr}A=2Q_t,\qquad
Q_t=\tfrac12\operatorname{Tr}A .
$$
The trace kills the vector part. A matrix is traceless exactly when $Q_t=0$.

**The trace of a product.** For two elements,
$$
\operatorname{Tr}(A_1A_2)=2\operatorname{Sc}(\tilde Q_1\tilde Q_2)
=2(Q_{1t}Q_{2t}-Q_{1x}Q_{2x}-Q_{1y}Q_{2y}-Q_{1z}Q_{2z}).
$$
The trace pairing
$$
\langle\tilde Q_2,\tilde Q\rangle=\tfrac12\operatorname{Tr}(A_PA_Q)
$$
is the plain bilinear form of the algebra. Its Gram matrix on the coefficient basis is
$$
\mathrm E=\begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix},
$$
and it is non-degenerate. The factor is $\tfrac12$ in the $2\times2$ model and $\tfrac14$ in the $4\times4$ model, because the $4\times4$ trace is twice the $2\times2$ trace.

**The trace of the regular matrices.** The compression gives
$$
\operatorname{Tr}L(\tilde Q)=2\operatorname{Tr}A=4Q_t,\qquad
\operatorname{Tr}R(\tilde Q)=2\operatorname{Tr}A^{\mathsf T}=4Q_t,
$$
which is the $4Q_t$ of §*The Trace* of the $4\times4$ article. The factor $2$ is the number of blocks.

**The trace is not the norm.** The trace is additive and complex-valued; it does not detect the vector part.

## The Determinant

**The norm.** The determinant of the general matrix is
$$
\det A=(Q_t-iQ_z)(Q_t+iQ_z)-(-iQ_x-Q_y)(-iQ_x+Q_y)
=Q_t^2+Q_z^2+Q_x^2+Q_y^2=\langle\tilde Q\rangle_{\natural}.
$$
The determinant is the quaternionic norm, not its square. The $4\times4$ determinant of §*The Determinant* of that article is the square of this one, because the block is repeated twice.

**Multiplicativity.** The determinant is multiplicative,
$$
\det(A_1A_2)=\det A_1\det A_2,
$$
which is the multiplicativity of the norm. It is invariant under conjugation and under transposition,
$$
\det(PAP^{-1})=\det A,\qquad
\det A^{\mathsf T}=\det A .
$$
Each matrix in the two families has determinant $1$, so the four left matrices and the four right matrices lie in $SL_2(\mathbb{C})$.

**The characteristic polynomial.** The characteristic polynomial is
$$
\chi_A(\lambda)=\lambda^2-(\operatorname{Tr}A)\lambda+\det A
=\lambda^2-2Q_t\lambda+\langle\tilde Q\rangle_{\natural}
=(\lambda-Q_t)^2+B^2 .
$$
The eigenvalues are
$$
\lambda_\pm=Q_t\pm iB,
$$
each once. The trace is their sum and the determinant is their product. In the $4\times4$ model each eigenvalue occurs twice; the compression removes the repetition.

**Invertibility and rank.** A matrix is invertible exactly when
$$
\det A=\langle\tilde Q\rangle_{\natural}\neq0,
$$
so the invertibles of the algebra are the matrices of nonzero norm. The rank of $A$ is $2$ when $A$ is invertible, $1$ when $A$ is nonzero and singular, and $0$ when $A=0$. The compression gives
$$
\det L(\tilde Q)=(\det A)^2=\langle\tilde Q\rangle_{\natural}^2,\qquad
\operatorname{rank}L(\tilde Q)=2\operatorname{rank}A,
$$
and the same for $R$.

**The square.** The determinant of the $2\times2$ matrix is the norm; the determinant of the $4\times4$ matrix is the square of the norm. The trace of the $2\times2$ matrix is half the trace of the $4\times4$ matrix. These two factors are the quantitative content of the compression.

**Cayley–Hamilton.** The matrix satisfies its characteristic polynomial:
$$
A^2-(\operatorname{Tr}A)A+(\det A)\mathrm I_2
=A^2-2Q_tA+\langle\tilde Q\rangle_{\natural}\mathrm I_2=0 .
$$
The identity is the matrix form of $\tilde Q^2-2Q_t\tilde Q+\langle\tilde Q\rangle_{\natural}e_t=0$ in the coefficient basis. Its consequence is the one used elsewhere: for a non-scalar element,
$$
\mathbb{C}[A]=\operatorname{span}\{\mathrm I_2,A\},
$$
of complex dimension two, so every polynomial in $A$ of degree at least two is a linear combination of $\mathrm I_2$ and $A$. The minimal polynomial is $t^2-2Q_tt+\langle\tilde Q\rangle_{\natural}$ for a non-scalar element and $t-Q_t$ for a scalar. Its degree stays two in the first case even when the two eigenvalues coincide, which is why the centraliser of a spectrally regular element is two-dimensional, as in *The Centraliser in the Biquaternion Algebra*.

## The Spectral Projectors

**The element's own projectors.** The matrix-unit basis of §*The Matrix-Unit Basis* is adapted to one fixed direction, $\vec e_z$. A general element has its own pair of spectral projectors, built from the direction of its vector part; no coordinate direction is needed.

### The Two Projectors of an Element

**The square root.** Let $B^2=Q_x^2+Q_y^2+Q_z^2\neq0$ and let $B$ be a square root. Then
$$
\vec{Ζ}=-\frac{i}{B}\vec Q,\qquad
\vec{Ζ}^2=\frac{i^2}{B^2}\vec Q^2=\frac{(-1)(-B^2e_t)}{B^2}=e_t ,
$$
using $\vec Q^2=-B^2e_t$. The two spectral projectors are
$$
\rho_\pm=\tfrac12\bigl(\mathrm I_2\pm\mathsf M_2(\vec{Ζ})\bigr),
$$
and with
$$
\mathsf M_2(\vec{Ζ})=\frac1B\begin{pmatrix}-Q_z&-Q_x+iQ_y\\-Q_x-iQ_y&Q_z\end{pmatrix}
$$
they are
$$
\rho_+=\frac{1}{2B}\begin{pmatrix}B-Q_z&-Q_x+iQ_y\\-Q_x-iQ_y&B+Q_z\end{pmatrix},\qquad
\rho_-=\frac{1}{2B}\begin{pmatrix}B+Q_z&Q_x-iQ_y\\Q_x+iQ_y&B-Q_z\end{pmatrix}.
$$

The choice of square root $B$ exchanges the two labels, since $\vec{Ζ}$ changes sign with $B$.

**Proposition.** The two matrices satisfy $\rho_\pm^2=\rho_\pm$, are complementary, annihilate one another, each has rank one and trace one, and they commute with $A$:
$$
\rho_+^2=\rho_+,\quad
\rho_-^2=\rho_-,\quad
\rho_+\rho_-=\rho_-\rho_+=0,\quad
\rho_++\rho_-=\mathrm I_2,\quad
\operatorname{Tr}\rho_\pm=1,\quad
\det\rho_\pm=0,\quad
A\rho_\pm=\rho_\pm A .
$$

*Proof.* The element $\vec{Ζ}$ squares to the unit, so $\tfrac12(e_t\pm\vec{Ζ})$ are complementary orthogonal projections; applying the isomorphism $\mathsf M_2$ gives the first four identities. The trace of $\rho_\pm$ is $\tfrac12(2\pm0)=1$, and a projection of trace one has rank one, hence determinant zero. For the commutation, use
$$
A=Q_t\mathrm I_2+\mathsf M_2(\vec Q)=Q_t\mathrm I_2+iB\,\mathsf M_2(\vec{Ζ}),
$$
which exhibits $A$ as a polynomial in $\mathsf M_2(\vec{Ζ})$.

**The spectral decomposition.** From the same identity,
$$
A-\lambda_-\mathrm I_2=2iB\rho_+,\qquad
A-\lambda_+\mathrm I_2=-2iB\rho_-,
$$
so the projectors are the Lagrange interpolating matrices of the two eigenvalues,
$$
\rho_+=\frac{A-\lambda_-\mathrm I_2}{\lambda_+-\lambda_-},\qquad
\rho_-=\frac{A-\lambda_+\mathrm I_2}{\lambda_--\lambda_+},
$$
and
$$
A=\lambda_+\rho_++\lambda_-\rho_-,\qquad
\lambda_\pm=Q_t\pm iB .
$$
The trace and the determinant of §*The Trace* and §*The Determinant* are the symmetric functions of the pair: $\operatorname{Tr}A=\lambda_++\lambda_-=2Q_t$ and $\det A=\lambda_+\lambda_-=\langle\tilde Q\rangle_{\natural}$. The two sections are therefore the spectral theorem of this article, read without naming the projectors.

**The coordinate projections are one case.** On the axis $\vec Q=-B\vec e_z$, that is $Q_x=Q_y=0$ and $Q_z=-B$, the square root is $\vec{Ζ}=i\vec e_z$ and the two projectors are $E_{11}$ and $E_{22}$. The coordinate pair of the matrix-unit basis is the spectral pair of the element $Q_te_t-B\vec e_z$; for $Q_z=+B$ the two labels are exchanged. That coordinate pair is one point of the family, not a separate construction.

**When they are Hermitian.** The projectors satisfy $\rho_\pm^{\dagger}=\rho_\pm$ exactly when $\mathsf M_2(\vec{Ζ})$ is Hermitian. This holds when $A$ is Hermitian: if $A=A^{\dagger}$ then $B^2=-\lvert\vec q'\rvert^2$, so $iB$ is real and $\mathsf M_2(\vec{Ζ})=(A-Q_t\mathrm I_2)/(iB)$ is Hermitian. There the two projectors are the orthogonal projectors of the Hermitian matrix. For a general complex element they are not, and $\rho_\pm^{\dagger}$ is the projector of the conjugate direction: the spectral projectors of a complex element are not orthogonal projectors.

**The degenerate case.** When $B^2=0$ the two eigenvalues coincide and the formula has no limit. The element is then either scalar, with minimal polynomial $t-Q_t$, or non-scalar with a single eigenvalue and a nontrivial Jordan block, and the two projectors do not exist. The rest of this section is about the regular case $B^2\neq0$.

### The Diagonalising Matrix

**The eigenbasis.** The two projectors give two eigenvectors: every nonzero column of $\rho_+$ is an eigenvector for $\lambda_+$, and every nonzero column of $\rho_-$ for $\lambda_-$. The diagonalising matrix collects one column of each,
$$
\mathsf C_Q=\begin{pmatrix}B-Q_z&Q_x-iQ_y\\-Q_x-iQ_y&B-Q_z\end{pmatrix},
$$
the first column of $2B\rho_+$ and the second column of $2B\rho_-$.

**The determinant.** Expanding,
$$
\det\mathsf C_Q=(B-Q_z)^2+Q_x^2+Q_y^2=2B(B-Q_z).
$$
It vanishes exactly when $B=Q_z$, that is on the axis of the frame, where the two chosen columns both vanish and this chart degenerates.

**Theorem (diagonalisation).**
$$
\mathsf C_Q^{-1}A\,\mathsf C_Q=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix},
\qquad
\mathsf C_Q^{-1}=\frac{1}{2B(B-Q_z)}\begin{pmatrix}B-Q_z&-(Q_x-iQ_y)\\Q_x+iQ_y&B-Q_z\end{pmatrix},
$$
whenever $B\neq Q_z$.

*Proof.* The two columns are eigenvectors for distinct eigenvalues, so the matrix of eigenvectors diagonalises $A$, and the diagonal entries are the eigenvalues. The inverse is the adjugate over the determinant, computed in §*The Adjugate and the Inverse*.

**The second chart.** When $B=Q_z$ the first chart is singular. The second chart is
$$
\mathsf C_Q'=\begin{pmatrix}-Q_x+iQ_y&B+Q_z\\B+Q_z&Q_x+iQ_y\end{pmatrix},
\qquad
\det\mathsf C_Q'=-2B(B+Q_z),
$$
with the same diagonalisation whenever $B\neq-Q_z$. The two determinants cannot both vanish: $B\neq0$, and $B=Q_z$ with $B=-Q_z$ would give $B=0$.

**The freedom.** The changes that keep the diagonalisation are
$$
\mathsf C_Q\mapsto\lambda\,\mathsf C_Q D,\qquad \lambda\neq0,\qquad D\text{ invertible and diagonal},
$$
because a diagonal matrix commutes with a diagonal matrix. The scalar $\lambda$ cancels from $\mathsf C_Q^{-1}A\mathsf C_Q$, so the freedom is the two parameters of $D$.

**Not the basis change of this article.** The matrix $\mathsf C_Q$ is not the change between the axis-free basis and the matrix-unit basis of §*The Compression and the Switch*; that change is fixed by the algebra, while $\mathsf C_Q$ moves inside the element. The first is a change of basis of the algebra, the second a change of basis adapted to one element, and only the second depends on $\tilde Q$.

## The Adjugate and the Inverse

**The adjugate.** For $A=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ the classical adjugate is
$$
\operatorname{adj}A=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}=(\operatorname{Tr}A)\mathrm I_2-A .
$$
For the image of an element,
$$
\operatorname{adj}\mathsf M_2(\tilde Q)=(\operatorname{Tr}A)\mathrm I_2-A
=Q_t\mathrm I_2-\mathsf M_2(\vec Q)=\mathsf M_2(\tilde Q^{\natural}),
$$
so the adjugate is the matrix of the quaternion conjugation $\natural$. It is not the transpose: the transpose of $A$ is the image of $\varrho$, the reflection that fixes $e_t,\vec e_x,\vec e_z$ and negates $\vec e_y$.

**The identities.**
$$
A\operatorname{adj}A=\operatorname{adj}A\,A=(\det A)\mathrm I_2
$$
is the matrix form of $\tilde Q\tilde Q^{\natural}=\langle\tilde Q\rangle_{\natural}e_t$. The adjugate is linear, it is an anti-automorphism of the product,
$$
\operatorname{adj}(A_1A_2)=\operatorname{adj}A_2\operatorname{adj}A_1,
$$
and it preserves the determinant at this size, $\det(\operatorname{adj}A)=\det A$.

**It is an involution here.** Since $\natural$ is an involution and $\mathsf M_2$ is injective,
$$
\operatorname{adj}(\operatorname{adj}A)=A .
$$
This is a property of the entry size. At the regular size the adjugate has degree three and the iteration is $\operatorname{adj}(\operatorname{adj}M)=\langle\tilde Q\rangle_{\natural}^4M$, as in the doubling rule of *$M_4(\mathbb{C})$ Axis-Free Representation*, §*The Determinant*.

**The inverse.** For $\langle\tilde Q\rangle_{\natural}\neq0$,
$$
A^{-1}=\frac{\operatorname{adj}A}{\det A}=\frac{\mathsf M_2(\tilde Q^{\natural})}{\langle\tilde Q\rangle_{\natural}},
$$
which is the inverse of an element, in contrast with the pair inverse of *$M_2(\mathbb{C})$ Pauli Representation : Operators*, §*The Inverse*. On the null cone the determinant vanishes, the adjugate is nonzero whenever $A\neq0$, and the inverse does not exist.

## The Four Norms

**Four quadratic invariants.** The determinant of §*The Determinant* is one of four quadratic invariants of the element. Each is a trace of a word in $A$, its adjugate and its dagger.

| Norm | Algebra value | Matrix formula | Value ring | Definite |
|---|---|---|---|---|
| Plain $P$ | $Q_t^2-B^2$ | $\tfrac12\operatorname{Tr}(A^2)$ | $\mathbb{C}$ | no |
| Quaternionic $N$ | $Q_t^2+B^2$ | $\det A$ | $\mathbb{C}$ | no |
| Hermitian $H$ | $\sum_\mu\lvert Q_\mu\rvert^2$ | $\tfrac12\operatorname{Tr}(A^{\dagger}A)$ | $\mathbb{R}$ | yes |
| Krein $K$ | $\lvert Q_t\rvert^2-\sum_k\lvert Q_k\rvert^2$ | $\tfrac12\operatorname{Tr}(\operatorname{adj}(A)A^{\dagger})$ | $\mathbb{R}$ | no |

**The plain norm.** Since $A=Q_t\mathrm I_2+\mathsf M_2(\vec Q)$ with a traceless second term,
$$
A^2=Q_t^2\mathrm I_2+2Q_t\mathsf M_2(\vec Q)+\mathsf M_2(\vec Q)^2,
\qquad
\operatorname{Tr}\bigl(\mathsf M_2(\vec Q)^2\bigr)=-2B^2,
$$
so $\tfrac12\operatorname{Tr}(A^2)=Q_t^2-B^2=P$. The word is the square of the matrix, closed by a trace; it is the bilinear form of §*The Trace* read on one element.

**The quaternionic norm.** The determinant is $N=Q_t^2+B^2$, and it is the only one of the four that is multiplicative. On the trace pairing of §*The Trace* it is the quadratic form of the plain pairing with the sign of the vector part reversed.

**The Hermitian norm.** Since $\operatorname{Tr}(A^{\dagger}A)=\sum_{ij}\lvert A_{ij}\rvert^2$,
$$
\tfrac12\operatorname{Tr}(A^{\dagger}A)
=\tfrac12\Bigl(\lvert Q_t-iQ_z\rvert^2+\lvert -iQ_x-Q_y\rvert^2
+\lvert -iQ_x+Q_y\rvert^2+\lvert Q_t+iQ_z\rvert^2\Bigr)
=\sum_\mu\lvert Q_\mu\rvert^2=H .
$$
It is half the square of the Hilbert–Schmidt norm of $A$, and it is the only one of the four that is positive definite on the complex algebra.

**The Krein norm.** Since $\operatorname{adj}A=Q_t\mathrm I_2-\mathsf M_2(\vec Q)$ and $A^{\dagger}=\overline{Q_t}\mathrm I_2-\mathsf M_2(\overline{\vec Q})$, the two traceless parts contribute only through their product, whose trace is $-2\sum_k\lvert Q_k\rvert^2$, and
$$
\tfrac12\operatorname{Tr}(\operatorname{adj}(A)A^{\dagger})
=\lvert Q_t\rvert^2-\sum_k\lvert Q_k\rvert^2=K .
$$
It is of inertia $(2,6)$ on the real algebra.

**Two pairings, not one.** The trace pairing of §*The Trace* is $\tfrac12\operatorname{Tr}(A_PA_Q)$, the plain word; the Hermitian product is $\tfrac12\operatorname{Tr}(A_P^{\dagger}A_Q)$. The first is complex bilinear and indefinite, the second is a Hilbert–Schmidt product and positive definite, and the four norms are the four ways of reading one element against the two.


## Summary

The $2\times2$ Pauli representation is the primary model of the algebra, defined by the four Pauli images and the constatation that they respect the biquaternion product; the $4\times4$ Pauli representation is its regular version. The left regular matrix is $\mathrm I_2\otimes A$ and the right regular matrix is $A^{\mathsf T}\otimes\mathrm I_2$; the block $A=\mathsf M_2(\tilde Q)$ occurs twice in the left and the block $A^{\mathsf T}$ occurs twice in the right, and the second block is a copy. Keeping one block gives the $2\times2$ model.

The left/right split survives on two different planes. The left action on $U_1=\mathbb{C}F_1\oplus\mathbb{C}F_2$, in the basis $(F_1,F_2)$, has matrix $A$; the right action on $V_1=\mathbb{C}F_1\oplus\mathbb{C}F_3$, in the basis $(F_1,F_3)$, has matrix $A^{\mathsf T}$. The stitch is the transpose. The two matrices need not commute, because they are not operators on one space.

The compression keeps the product, the trace and the determinant. The normal forms of this article are entry-size statements: the spectral projectors $\rho_\pm$ and the diagonalising matrix $\mathsf C_Q$ of the element, the adjugate and the inverse, and the four norms, each of them the $2\times2$ form of a $4\times4$ object. The left product is multiplicative, the right product is anti-multiplicative, the trace is $2Q_t$, the determinant is $\langle\tilde Q\rangle_{\natural}$, and the eigenvalues are $Q_t\pm iB$, each once. The $4\times4$ quantities are the doubled ones: trace $4Q_t$, determinant $\langle\tilde Q\rangle_{\natural}^2$, each eigenvalue twice, rank twice. The axis-free basis switch does not compress: the $2\times2$ model is already in the matrix-unit basis, and the switch is the identity. The only surviving exchange is the swap of the two middle basis vectors $F_2\leftrightarrow F_3$, which is what makes the right block the transpose of the left.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis; $e_t$ the unit, $\vec e_k^2=-e_t$ |
| $\tilde Q=Q_te_t+\vec Q$ | an element, $Q_\mu=q_\mu+iq'_\mu$ |
| $B^2$, $\langle\tilde Q\rangle_{\natural}$ | $Q_x^2+Q_y^2+Q_z^2$ and $Q_t^2+B^2$ |
| $F_{ij}=\mathsf M_2^{-1}(E_{ij})$ | the matrix-unit preimages |
| $\mathcal{F}=(F_1,F_2,F_3,F_4)=(F_{11},F_{21},F_{12},F_{22})$ | the matrix-unit basis |
| $\mathcal{F}'=(F_1,F_3,F_2,F_4)$ | the swapped basis order |
| $U_1,U_2$, $V_1,V_2$ | the left and right coordinate planes |
| $a,b,c,d$ | the coordinates of $\tilde Q$ in $\mathcal{F}$ |
| $A=\mathsf M_2(\tilde Q)=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ | the $2\times2$ image |
| $L(\tilde Q)=A$, $R(\tilde Q)=A^{\mathsf T}$ | the left and right matrices |
| $\mathsf M_2(e_\mu)$ | the images of the four units: $\mathrm I_2$ and $-i\sigma_k$ |
| $\sigma_1,\sigma_2,\sigma_3$ | the Pauli matrices, $\mathsf M_2(\vec e_k)=-i\sigma_k$ |
| $\varrho$ | the anti-automorphism fixing $e_t,\vec e_x,\vec e_z$ and negating $\vec e_y$ |
| $\mathrm{J}$ | the matrix transpose, $\mathrm{J}(A)=A^{\mathsf T}$ |
| $\iota_L,\iota_R$ | the inflations $\mathrm I_2\otimes A$ and $\mathrm I_2\otimes B$ |
| $\kappa_L,\kappa_R$ | the compressions, the inverses of $\iota_L,\iota_R$ on the copies |
| $\rho_\pm=\tfrac12(\mathrm I_2\pm\mathsf M_2(\vec{Ζ}))$ | the spectral projectors of the element, $\vec{Ζ}=-i\vec Q/B$ |
| $\mathsf C_Q$ | the diagonalising matrix, $\mathsf C_Q^{-1}A\mathsf C_Q=\operatorname{diag}(\lambda_+,\lambda_-)$ |
| $\operatorname{adj}A=(\operatorname{Tr}A)\mathrm I_2-A$ | the adjugate, the image of $\tilde Q^{\natural}$ |
| $P,N,H,K$ | the four norms: plain, quaternionic, Hermitian, Krein |
| $E_{ij}$ | the matrix units |

## Further Reading

- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the uncompressed representation, the two blocks, the stitch and the axis-free basis switch.
- [$M_2(\mathbb{C})$ Pauli Representation : Operators](m2c-pauli-representation-operators.html), for the operators on the algebra, the one-matrix and pair descriptions, and the Kronecker display.
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the same element in the axis-free basis.
- [The Biquaternion Algebra](introduction-to-the-algebra-of-biquaternions.html), for the algebra and the multiplication table.
- [The Element, the Coordinates and the Conjugations](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the coefficient form of the element and the four conjugations.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the fixed model and the conventions of the matrix models.
