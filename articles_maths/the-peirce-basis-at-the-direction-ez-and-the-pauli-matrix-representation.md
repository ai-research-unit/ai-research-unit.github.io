# __The Peirce Basis at the Direction $\vec e_z$ and the Pauli Matrix Representation__

## Introduction

**The subject.** A worked example of the Peirce decomposition of the biquaternion algebra at one declared direction, and its exact coincidence with the $4\times4$ Pauli representation. The direction is the coordinate axis $\vec e_z$. The root is $\vec{Ζ}=i\vec e_z$, the two idempotents are $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$, the two nilpotents are $\vec\Pi_{\mathrm{nil},-+},\quad \vec\Pi_{\mathrm{nil},+-}$, and the four elements form the Peirce basis
$$
\mathcal{P}=\bigl(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\bigr).
$$
In this basis, left and right multiplication by a biquaternion are the matrices $\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and $\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$, where $\mathsf M_2$ is the $2\times2$ Pauli image.

**The status of the example.** The axis is a datum of this article, not an element selected by the algebra. The algebra is isotropic and has no preferred direction; the coordinate direction $\vec e_z$ is chosen so that every formula can be printed explicitly. The general construction, with the axis left arbitrary, is *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra* and *The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra*. This article reads the case $\vec e_z$ from start to finish and connects it to the matrix display.

**The order of the article.** The root and the two idempotents come first (§*The Axis and the Two Idempotents*). The nilpotents and the multiplication table of the basis follow (§*The Two Nilpotents and the Peirce Basis*). The four Peirce corners and the two minimal left ideals are read in the same table (§*The Corners and the Ideals*). The regular matrices in the Peirce basis are then computed (§*The Regular Matrices in the Peirce Basis*), and the same matrices are written in the coefficient basis by the change matrix $C_{\mathrm{mu}}$ (§*The Switch to the Coefficient Basis*). A worked element closes the computation (§*A Worked Element*).

**The relation to the Pauli article.** *$M_4(\mathbb{C})$ Pauli Representation* constructs the same matrices from the matrix-unit basis $\mathcal{E}=(E_{11},E_{21},E_{12},E_{22})$ of $M_2(\mathbb{C})$, without naming any idempotent. The preimage of $\mathcal{E}$ under the isomorphism $\mathsf M_2$ is exactly the Peirce basis $\mathcal{P}$ of this article:
$$
\tilde\Pi_{\mathrm{id},++}\leftrightarrow E_{11},\qquad
\vec\Pi_{\mathrm{nil},-+}\leftrightarrow E_{21},\qquad
\vec\Pi_{\mathrm{nil},+-}\leftrightarrow E_{12},\qquad
\tilde\Pi_{\mathrm{id},--}\leftrightarrow E_{22}.
$$
The two articles print the same four matrices; one reads them as elementary matrix units, the other as the Peirce decomposition of the algebra.

**The algebra.** The biquaternion algebra is $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ on the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$, with $\vec e_k^2=-e_t$ and
$$
\vec e_x\vec e_y=\vec e_z,\qquad
\vec e_y\vec e_z=\vec e_x,\qquad
\vec e_z\vec e_x=\vec e_y .
$$
The central scalar imaginary is $i$, and $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ with $Q_\mu\in\mathbb{C}$.

**Boundaries.** The algebra and its conjugations are *The Plain Bilinear Product* and *The Four Conjugations*. The general Peirce decomposition is *Peirce Decompositions of the Biquaternion Algebra*, and the general basis at an axis is *The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra*. The arbitrary-direction reading of the same chain is *The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences*. The matrix display without the Peirce reading is *$M_4(\mathbb{C})$ Pauli Representation*, and its companion operators are *$M_4(\mathbb{C})$ Pauli Representation : Operators*. The block at element size is *$M_2(\mathbb{C})$ Pauli Representation*.

## The Axis and the Two Idempotents

**The root.** Put
$$
\vec{Ζ}=i\vec e_z .
$$
Since $\vec e_z^2=-e_t$ and $i^2=-1$,
$$
\vec{Ζ}^2=(i\vec e_z)^2=-(-e_t)=e_t .
$$
The element $\vec{Ζ}$ is a pure square root of the identity, non-central, and it singles out the direction $\vec e_z$ together with the central imaginary $i$.

**The idempotents.** The spectral halves of the involution $\vec{Ζ}$ are
$$
\tilde\Pi_{\mathrm{id},++}=\frac12\bigl(e_t+\vec{Ζ}\bigr)=\frac12\bigl(e_t+ i\vec e_z\bigr).
,\qquad 
\tilde\Pi_{\mathrm{id},--}=\frac12\bigl(e_t-\vec{Ζ}\bigr)=\frac12\bigl(e_t- i\vec e_z\bigr).
$$
They satisfy
$$
\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\qquad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t .
$$
Each is a non-central primitive idempotent of $\mathbb{B}$, and the root is recovered as their difference:
$$
\tilde\Pi_{\mathrm{id},++}-\tilde\Pi_{\mathrm{id},--}=i\vec e_z=\vec{Ζ}.
$$

**What the axis fixes.** The pair $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ cuts the algebra into the four Peirce corners
$$
\mathbb{B}_{\varsigma\varsigma'}=\tilde\Pi_{\mathrm{id},\varsigma}\mathbb{B}\tilde\Pi_{\mathrm{id},\varsigma'},
\qquad \varsigma,\varsigma'\in\{+,-\},
$$
and the two minimal left ideals
$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}.
,\qquad 
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}.
$$
The decomposition $\mathbb{B}=S_+\oplus S_-$ is the $2+2$ split at the direction $\vec e_z$. These objects depend on the axis alone; the choice of the two nilpotents below uses one further normalisation.

## The Two Nilpotents and the Peirce Basis

**The standard pair.** In the oriented coefficient basis $(\vec e_x,\vec e_y,\vec e_z)$, with $\vec e_x\vec e_y=\vec e_z$, the standard pair at the direction $\vec e_z$ is
$$
\vec\Pi_{\mathrm{nil},-+}=\frac12\bigl(i\vec e_x+\vec e_y\bigr).
,\qquad 
\vec\Pi_{\mathrm{nil},+-}=\frac12\bigl(i\vec e_x-\vec e_y\bigr).
$$
The sign is the standard Pauli labelling of *Matrix Representations Conventions*, §*The Peirce Frame*; the other completion of the same axis exchanges the names of the two nilpotents, and the exchange is recorded in *The Particular Spatial Direction*, §*The Consequences*.

**Nilpotence.** The unit products are $\vec e_x^2=\vec e_y^2=-e_t$ and $\vec e_y\vec e_x=-\vec e_z$, so
$$
\vec\Pi_{\mathrm{nil},-+}^2
=\frac14\bigl(i\vec e_x+\vec e_y\bigr)^2
=\frac14\bigl(-\vec e_x^2+\vec e_y^2+2i\vec e_x\vec e_y\bigr)
=\frac14\bigl(e_t-e_t+2i\vec e_z-2i\vec e_z\bigr)=0 .
$$
The same computation gives $\vec\Pi_{\mathrm{nil},+-}^2=0$.

**The two products.** Multiplying the two nilpotents gives the two idempotents:
$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}
=\frac14\bigl(i\vec e_x+\vec e_y\bigr)\bigl(i\vec e_x-\vec e_y\bigr)
=\frac12\bigl(e_t-i\vec e_z\bigr)=\tilde\Pi_{\mathrm{id},--},
$$
$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}
=\frac14\bigl(i\vec e_x-\vec e_y\bigr)\bigl(i\vec e_x+\vec e_y\bigr)
=\frac12\bigl(e_t+i\vec e_z\bigr)=\tilde\Pi_{\mathrm{id},++}.
$$

**The Peirce basis.** The ordered quadruple
$$
\mathcal{P}=\bigl(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\bigr)
$$
is a $\mathbb{C}$-basis of $\mathbb{B}$. It is the Peirce basis of the standard pair at the direction $\vec e_z$. The one remaining freedom is the phase scaling
$$
\vec\Pi_{\mathrm{nil},-+}\mapsto\lambda\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},+-}\mapsto\lambda^{-1}\vec\Pi_{\mathrm{nil},+-},\qquad \lambda\in\mathbb{C}^{\times},
$$
which leaves the two products and the two idempotents unchanged; the standard pair fixes $\lambda=1$.

**The multiplication table.** In the order $\mathcal{P}$, the four elements multiply as
$$
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},++}=\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,
$$
$$
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},+-}=\vec\Pi_{\mathrm{nil},+-},\qquad
\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},-+}=\vec\Pi_{\mathrm{nil},-+},\qquad
\tilde\Pi_{\mathrm{id},++}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},--}\vec\Pi_{\mathrm{nil},+-}=0,
$$
$$
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}^2=\vec\Pi_{\mathrm{nil},+-}^2=0,
$$
and
$$
\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},++}=\vec\Pi_{\mathrm{nil},-+},\qquad
\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},+-},\qquad
\vec\Pi_{\mathrm{nil},-+}\tilde\Pi_{\mathrm{id},--}=\vec\Pi_{\mathrm{nil},+-}\tilde\Pi_{\mathrm{id},++}=0 .
$$
No coefficient other than $0$ and $1$ appears. The table is the Peirce table of a pair of complementary idempotents; the two nilpotents are the chosen units of the two mixed corners.

**The identification with the matrix units.** Under the isomorphism $\mathsf M_2:\mathbb{B}\to M_2(\mathbb{C})$, the four basis elements map to the four matrix units:
$$
\mathsf M_2(\tilde\Pi_{\mathrm{id},++})=E_{11},\qquad
\mathsf M_2(\vec\Pi_{\mathrm{nil},-+})=E_{21},\qquad
\mathsf M_2(\vec\Pi_{\mathrm{nil},+-})=E_{12},\qquad
\mathsf M_2(\tilde\Pi_{\mathrm{id},--})=E_{22}.
$$
Indeed, with $E_{ij}=e_ie_j^{\mathsf T}$ and $E_{ij}E_{kl}=\delta_{jk}E_{il}$, the matrix-unit table is term-by-term the table above. This is the bridge to *$M_4(\mathbb{C})$ Pauli Representation*: the matrix-unit basis used there is precisely the Peirce basis printed here.

## The Corners and the Ideals

**The four corners.** Multiplying the idempotents on both sides gives
$$
\mathbb{B}_{++}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\tilde\Pi_{\mathrm{id},++},\qquad
\mathbb{B}_{+-}=\tilde\Pi_{\mathrm{id},++}\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\vec\Pi_{\mathrm{nil},+-},
$$
$$
\mathbb{B}_{-+}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\vec\Pi_{\mathrm{nil},-+},\qquad
\mathbb{B}_{--}=\tilde\Pi_{\mathrm{id},--}\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$
Each corner has complex dimension one, and
$$
\mathbb{B}=\mathbb{B}_{++}\oplus\mathbb{B}_{+-}\oplus\mathbb{B}_{-+}\oplus\mathbb{B}_{--}
$$
is the two-sided Peirce decomposition. The corner $\mathbb{B}_{+-}$ is the line of $\vec\Pi_{\mathrm{nil},+-}$, and the corner $\mathbb{B}_{-+}$ is the line of $\vec\Pi_{\mathrm{nil},-+}$; the off-diagonal corners are exchanged by the star and by the reversal of the product.

**The minimal left ideals.** The two minimal left ideals are
$$
S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++}=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\},\qquad
S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}=\mathbb{C}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}.
$$
Each has complex dimension two, and $\mathbb{B}=S_+\oplus S_-$. The two minimal right ideals are
$$
T_+=\tilde\Pi_{\mathrm{id},++}\mathbb{B}=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-}\},\qquad
T_-=\tilde\Pi_{\mathrm{id},--}\mathbb{B}=\mathbb{C}\{\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}\}.
$$
The left ideal $S_+$ is the span of the first two vectors of $\mathcal{P}$, and $S_-$ is the span of the last two; the right ideals cut the same basis across the diagonal.

**The projection matrices.** Left and right multiplication by the two idempotents are projections. In the basis $\mathcal{P}$, with coordinates ordered as $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$,
$$
L(\tilde\Pi_{\mathrm{id},++})=\operatorname{diag}(1,0,1,0),\qquad
L(\tilde\Pi_{\mathrm{id},--})=\operatorname{diag}(0,1,0,1),
$$
$$
R(\tilde\Pi_{\mathrm{id},++})=\operatorname{diag}(1,1,0,0),\qquad
R(\tilde\Pi_{\mathrm{id},--})=\operatorname{diag}(0,0,1,1).
$$
The image of $R(\tilde\Pi_{\mathrm{id},++})$ is $S_+$ and the image of $L(\tilde\Pi_{\mathrm{id},++})$ is $T_+$. The two nilpotent left multiplications satisfy
$$
L(\vec\Pi_{\mathrm{nil},-+})^2=L(\vec\Pi_{\mathrm{nil},+-})^2=0,\qquad
R(\vec\Pi_{\mathrm{nil},-+})^2=R(\vec\Pi_{\mathrm{nil},+-})^2=0,
$$
and on $S_+$ the two operators shift the two lines $S_+=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+}$; the shift has exactly two steps because the algebra has no third corner in a row.

**The coordinates.** A generic element written in the Peirce basis is
$$
\tilde Q
=P_+\tilde\Pi_{\mathrm{id},++}
+X_+\vec\Pi_{\mathrm{nil},-+}
+X_-\vec\Pi_{\mathrm{nil},+-}
+P_-\tilde\Pi_{\mathrm{id},--},
\qquad P_\pm,X_\pm\in\mathbb{C}.
$$
Its four Peirce coordinates are the coefficients of the four corners:
$$
P_+=\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},++},\quad
X_+=\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},++},\quad
X_-=\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--},\quad
P_-=\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},--}.
$$
Comparing with the coefficient basis gives
$$
P_+=Q_t-iQ_z,\qquad P_-=Q_t+iQ_z,\qquad
X_+=-iQ_x+Q_y,\qquad X_-=-iQ_x-Q_y .
$$
The trace of the element is $Q_t=(P_++P_-)/2$, and the diagonal corners carry the axis plane $\mathbb{C}\{e_t,i\vec e_z\}$.

### The Peirce Basis and the Two Orders

**The frame.** The standard Peirce frame is the ordered basis
$$
\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}),
\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y),
,\qquad 
\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}),
\qquad
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y),
$$
introduced in §*The Two Nilpotents and the Peirce Basis*; its multiplication table is printed there. The two orders below are the left and right pairings of the same four vectors.

**The second order.** The second order is
$$
\mathcal{P}'=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--}).
$$
The images of the four frame vectors are the four matrix units:
$$
\mathsf M_2(\tilde\Pi_{\mathrm{id},++})=E_{11},\qquad
\mathsf M_2(\vec\Pi_{\mathrm{nil},+-})=E_{12},\qquad
\mathsf M_2(\vec\Pi_{\mathrm{nil},-+})=E_{21},\qquad
\mathsf M_2(\tilde\Pi_{\mathrm{id},--})=E_{22}.
$$
In the order $\mathcal{P}$ the images are $(E_{11},E_{21},E_{12},E_{22})$; in the order $\mathcal{P}'$ they are $(E_{11},E_{12},E_{21},E_{22})$, the standard matrix-unit order. The two orders differ by the swap of the two nilpotents,
$$
\vec\Pi_{\mathrm{nil},-+}\longleftrightarrow\vec\Pi_{\mathrm{nil},+-},
$$
which is the swap $\mathsf P$ of the $4\times4$ stitch. This is the only frame exchange that survives the compression.

**The two ideal bases.** The left ideals and the right ideals have the bases
$$
S_+=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},-+},\qquad
S_-=\mathbb{C}\vec\Pi_{\mathrm{nil},+-}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--},
$$
$$
T_+=\mathbb{C}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{C}\vec\Pi_{\mathrm{nil},+-},\qquad
T_-=\mathbb{C}\vec\Pi_{\mathrm{nil},-+}\oplus\mathbb{C}\tilde\Pi_{\mathrm{id},--}.
$$
The left bases are the two pairs of $\mathcal{P}$; the right bases are the two pairs of $\mathcal{P}'$. This is the origin of the transpose: the left matrix is read in the $\mathcal{P}$ pairing, the right matrix in the $\mathcal{P}'$ pairing, and the two pairings differ by the exchange of the nilpotents.

## The Regular Matrices in the Peirce Basis

**The $2\times2$ image.** In the basis $\mathcal{P}$ the multiplication table identifies $\tilde Q$ with the $2\times2$ matrix
$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}
P_+&X_-\\
X_+&P_-
\end{pmatrix}
=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}.
$$
Equivalently, in the Pauli matrices $\sigma_1,\sigma_2,\sigma_3$,
$$
A=Q_t\mathrm I_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr).
$$
This is the $2\times2$ Pauli image of *$M_2(\mathbb{C})$ Pauli Representation*.

**The left matrix.** The map $\rho_L(\tilde Q)(\tilde X)=\tilde Q\tilde X$ has the matrix
$$
L(\tilde Q)=\mathrm I_2\otimes A=
\begin{pmatrix}
P_+&X_-&0&0\\
X_+&P_-&0&0\\
0&0&P_+&X_-\\
0&0&X_+&P_-
\end{pmatrix}.
$$
The block repeats because the multiplication table treats the first two basis vectors in the same way as the last two: left multiplication by $\tilde Q$ acts on the pairs $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ and $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ with the same block $A$.

**The right matrix.** The map $\rho_R(\tilde Q)(\tilde X)=\tilde X\tilde Q$ has the matrix
$$
R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2=
\begin{pmatrix}
P_+&0&X_+&0\\
0&P_+&0&X_+\\
X_-&0&P_-&0\\
0&X_-&0&P_-
\end{pmatrix}.
$$
The transpose records that the element now multiplies on the left of the basis vector. The two families satisfy
$$
L(\tilde Q_1\tilde Q_2)=L(\tilde Q_1)L(\tilde Q_2),\qquad
R(\tilde Q_1\tilde Q_2)=R(\tilde Q_2)R(\tilde Q_1),\qquad
L(\tilde Q_1)R(\tilde Q_2)=R(\tilde Q_2)L(\tilde Q_1).
$$

**The four unit matrices.** The four units $e_t,\vec e_x,\vec e_y,\vec e_z$ are read from the same formula. In the Peirce basis the left matrices are
$$
L(\tilde Q)(e_t)=\mathrm I_4,
$$
$$
L_{\mathrm{pau},\vec e_x}=
\begin{pmatrix}
0&-i&0&0\\
-i&0&0&0\\
0&0&0&-i\\
0&0&-i&0
\end{pmatrix},\qquad
L_{\mathrm{pau},\vec e_y}=
\begin{pmatrix}
0&-1&0&0\\
1&0&0&0\\
0&0&0&-1\\
0&0&1&0
\end{pmatrix},
$$
$$
L_{\mathrm{pau},\vec e_z}=
\begin{pmatrix}
-i&0&0&0\\
0&i&0&0\\
0&0&-i&0\\
0&0&0&i
\end{pmatrix}.
$$
Each is monomial, with entries $0,\pm1,\pm i$, and each is unitary; the right family is the transposed counterpart. These are the matrices $L_{\mathrm{pau},e_\mu}$ of *$M_4(\mathbb{C})$ Pauli Representation*, §*The Left Family*, derived here from the Peirce table.

## The Switch to the Coefficient Basis

**The change matrix.** The four Peirce vectors written in the coefficient basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$ are
$$
\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+i\vec e_z),\qquad
\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y),
$$
$$
\vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y),\qquad
\tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t-i\vec e_z).
$$
Hence the change matrix, with columns the four Peirce vectors in the order $\mathcal{P}$, is
$$
C_{\mathrm{mu}}=
\begin{pmatrix}
\tfrac12&0&0&\tfrac12\\[2pt]
0&\tfrac i2&\tfrac i2&0\\[2pt]
0&\tfrac12&-\tfrac12&0\\[2pt]
\tfrac i2&0&0&-\tfrac i2
\end{pmatrix}.
$$
It is the same array as in *$M_4(\mathbb{C})$ Pauli Representation*, §*The Two Basis Matrices*, and the same one denoted $C_{\Pi}$ in *Matrix Representations Conventions*; it splits into two $2\times2$ blocks: the idempotents use the plane $\{e_t,\vec e_z\}$ and the nilpotents use the plane $\{\vec e_x,\vec e_y\}$.

**The inverse.** The four units written in the Peirce basis are
$$
e_t=\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--},\qquad
\vec e_x=-i\bigl(\vec\Pi_{\mathrm{nil},-+}+\vec\Pi_{\mathrm{nil},+-}\bigr),
$$
$$
\vec e_y=\vec\Pi_{\mathrm{nil},-+}-\vec\Pi_{\mathrm{nil},+-},\qquad
\vec e_z=-i\tilde\Pi_{\mathrm{id},++}+i\tilde\Pi_{\mathrm{id},--},
$$
so
$$
C_{\mathrm{mu}}^{-1}=
\begin{pmatrix}
1&0&0&-i\\
0&-i&1&0\\
0&-i&-1&0\\
1&0&0&i
\end{pmatrix},
\qquad
C_{\mathrm{mu}}^{\dagger}C_{\mathrm{mu}}=\tfrac12\mathrm I_4,\qquad
\det C_{\mathrm{mu}}=-\tfrac14,\qquad
C_{\mathrm{mu}}^{-1}=2C_{\mathrm{mu}}^{\dagger}.
$$
The conjugation that carries the Peirce display to the coefficient basis is
$$
L_{\mathrm{axf}}(\tilde Q)=C_{\mathrm{mu}}L(\tilde Q)C_{\mathrm{mu}}^{-1},\qquad
R_{\mathrm{axf}}(\tilde Q)=C_{\mathrm{mu}}R(\tilde Q)C_{\mathrm{mu}}^{-1}.
$$
The factor $\tfrac14$ in the determinant is the product of the four squared norms, not an invariant of the algebra.

**The same table in the coordinate basis.** Writing $q_e=(Q_t,Q_x,Q_y,Q_z)^{\mathsf T}$ and $p=(P_+,X_+,X_-,P_-)^{\mathsf T}$, the coordinate column changes by the same array:
$$
q_e=C_{\mathrm{mu}}p,\qquad p=C_{\mathrm{mu}}^{-1}q_e.
$$
Thus the Peirce coordinates and the coefficient coordinates are two readings of the same vector, and the two matrix displays are conjugate by one matrix.

## A Worked Element

**The element.** Take the element of *$M_4(\mathbb{C})$ Pauli Representation*, §*The Worked Element, Both Ways*:
$$
q_e=\begin{pmatrix}2+i\\ 1-i\\ 3\\ i\end{pmatrix}.
$$
The Peirce coordinates are
$$
p=C_{\mathrm{mu}}^{-1}q_e=
\begin{pmatrix}3+i\\ 2-i\\ -4-i\\ 1+i\end{pmatrix},
$$
so $P_+=3+i$, $X_+=2-i$, $X_-=-4-i$ and $P_-=1+i$.

**The element in the Peirce basis.** The expansion is
$$
\tilde Q=(3+i)\tilde\Pi_{\mathrm{id},++}+(2-i)\vec\Pi_{\mathrm{nil},-+}
+(-4-i)\vec\Pi_{\mathrm{nil},+-}+(1+i)\tilde\Pi_{\mathrm{id},--}.
$$
The four Peirce corner projections are
$$
\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},++}=(3+i)\tilde\Pi_{\mathrm{id},++},\qquad
\tilde\Pi_{\mathrm{id},++}\tilde Q\tilde\Pi_{\mathrm{id},--}=(-4-i)\vec\Pi_{\mathrm{nil},+-},
$$
$$
\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},++}=(2-i)\vec\Pi_{\mathrm{nil},-+},\qquad
\tilde\Pi_{\mathrm{id},--}\tilde Q\tilde\Pi_{\mathrm{id},--}=(1+i)\tilde\Pi_{\mathrm{id},--}.
$$
The diagonal part is $(3+i)\tilde\Pi_{\mathrm{id},++}+(1+i)\tilde\Pi_{\mathrm{id},--}$, and the off-diagonal part is $(2-i)\vec\Pi_{\mathrm{nil},-+}+(-4-i)\vec\Pi_{\mathrm{nil},+-}$. The two left-ideal projections are
$$
\tilde Q\tilde\Pi_{\mathrm{id},++}=(3+i)\tilde\Pi_{\mathrm{id},++}+(2-i)\vec\Pi_{\mathrm{nil},-+}\in S_+,
$$
$$
\tilde Q\tilde\Pi_{\mathrm{id},--}=(-4-i)\vec\Pi_{\mathrm{nil},+-}+(1+i)\tilde\Pi_{\mathrm{id},--}\in S_- .
$$

**The two matrices.** The block is
$$
A=\mathsf M_2(\tilde Q)=
\begin{pmatrix}3+i&-4-i\\ 2-i&1+i\end{pmatrix},
$$
and the left matrix is
$$
L(\tilde Q)=\mathrm I_2\otimes A=
\begin{pmatrix}
3+i&-4-i&0&0\\
2-i&1+i&0&0\\
0&0&3+i&-4-i\\
0&0&2-i&1+i
\end{pmatrix}.
$$
The right matrix is $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$. The trace is $8+4i=4Q_t$, the determinant is $117+44i=\langle\tilde Q\rangle_{\natural}^2$, and the eigenvalues are $Q_t\pm iB$, each twice. The same matrices in the coefficient basis are $L_{\mathrm{axf}}(\tilde Q)=C_{\mathrm{mu}}L(\tilde Q)C_{\mathrm{mu}}^{-1}$, as printed in *$M_4(\mathbb{C})$ Pauli Representation*.

## Summary

At the declared direction $\vec e_z$ the root $\vec{Ζ}=i\vec e_z$ gives the idempotents $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ and, with the standard orientation, the nilpotents $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y),\quad \vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$. The four elements form the Peirce basis $\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$. The four Peirce corners are one-dimensional, the two minimal left ideals are $S_+=\mathbb{C}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ and $S_-=\mathbb{C}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}$, and the two nilpotents are square-zero with $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$.

The regular matrices in this basis are $L(\tilde Q)=\mathrm I_2\otimes\mathsf M_2(\tilde Q)$ and $R(\tilde Q)=\mathsf M_2(\tilde Q)^{\mathsf T}\otimes\mathrm I_2$, and the $2\times2$ block is the Pauli image
$$
\mathsf M_2(\tilde Q)=
\begin{pmatrix}
Q_t-iQ_z&-iQ_x-Q_y\\
-iQ_x+Q_y&Q_t+iQ_z
\end{pmatrix}
=Q_t\mathrm I_2-i\bigl(Q_x\sigma_1+Q_y\sigma_2+Q_z\sigma_3\bigr).
$$
The matrix-unit basis of *$M_4(\mathbb{C})$ Pauli Representation* is the preimage of this Peirce basis under $\mathsf M_2$; the two articles print the same four matrices in the same basis. The change to the coefficient basis is the matrix $C_{\mathrm{mu}}$ above, with $\det C_{\mathrm{mu}}=-\tfrac14$ and $C_{\mathrm{mu}}^{-1}=2C_{\mathrm{mu}}^{\dagger}$, and the two displays are conjugate by it.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\vec{Ζ}=i\vec e_z$ | the root at the direction $\vec e_z$, $\vec{Ζ}^2=e_t$ |
| $\tilde\Pi_{\mathrm{id},++}=\tfrac12(e_t+ i\vec e_z),\quad \tilde\Pi_{\mathrm{id},--}=\tfrac12(e_t- i\vec e_z)$ | the two idempotents |
| $\vec\Pi_{\mathrm{nil},-+}=\tfrac12(i\vec e_x+\vec e_y),\quad \vec\Pi_{\mathrm{nil},+-}=\tfrac12(i\vec e_x-\vec e_y)$ | the two standard nilpotents |
| $\mathcal{P}=(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+},\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$ | the Peirce basis |
| $\mathbb{B}_{\varsigma\varsigma'}$ | the four Peirce corners |
| $S_+=\mathbb{B}\tilde\Pi_{\mathrm{id},++},\quad S_-=\mathbb{B}\tilde\Pi_{\mathrm{id},--}$ | the minimal left ideals |
| $T_+=\tilde\Pi_{\mathrm{id},++}\mathbb{B},\quad T_-=\tilde\Pi_{\mathrm{id},--}\mathbb{B}$ | the minimal right ideals |
| $P_\pm$, $X_\pm$ | the Peirce coordinates |
| $A=\mathsf M_2(\tilde Q)=\begin{pmatrix}P_+&X_-\\X_+&P_-\end{pmatrix}$ | the $2\times2$ Pauli block |
| $L(\tilde Q)=\mathrm I_2\otimes A$ | the left regular matrix |
| $R(\tilde Q)=A^{\mathsf T}\otimes\mathrm I_2$ | the right regular matrix |
| $C_{\mathrm{mu}}$ | the Peirce-to-coefficient change matrix |
| $\sigma_1,\sigma_2,\sigma_3$ | the Pauli matrices |
| $E_{ij}$ | the matrix units, the images of the Peirce basis |

## Further Reading

- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the general basis at an arbitrary axis and its multiplication table.
- [The Peirce Basis at Every Nontrivial Root of One in the Biquaternion Algebra](the-peirce-basis-at-a-root-of-one-in-the-biquaternion-algebra.html), for the arbitrary root and the arbitrary completion.
- [The Particular Spatial Direction — From One Axis to the Oriented Orthonormal and Peirce Bases, and the Consequences](the-particular-spatial-direction-from-one-axis-to-the-oriented-orthonormal-and-peirce-bases-and-the-consequences.html), for the orientation bit and the phase freedom at an arbitrary direction.
- [Peirce Decompositions of the Biquaternion Algebra](the-peirce-decomposition-of-the-biquaternion-algebra.html), for the two-sided Peirce decomposition and the ideals.
- [Special Element and Peirce Conventions](special-element-and-peirce-conventions.html), for the Peirce conventions and the canonical standard pair.
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the same matrices presented in the matrix-unit basis without the Peirce reading.
- [$M_4(\mathbb{C})$ Pauli Representation : Operators](m4c-pauli-representation-operators.html), for the products, the coefficient matrix and the length.
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the $2\times2$ block, its constatation and the element-size display.
- [Matrix Representations Conventions](matrix-representations-conventions.html), for the fixed model, the standard pair and the change arrays.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the algebra and its multiplication table.
