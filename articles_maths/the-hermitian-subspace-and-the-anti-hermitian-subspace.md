# __The Hermitian Subspace and the Anti-Hermitian Subspace__

## Introduction

The Hermitian conjugation ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ is an involution of the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$. Its fixed elements and its reversed elements are the two subspaces of this article, the **Hermitian subspace** and the **anti-Hermitian subspace**:

$$
\mathbb{B}_{\Psi}=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=\tilde Q\},\qquad
\mathbb{B}_{\Phi}=\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\}.
$$

They are complementary real subspaces of real dimension four each, and their direct sum is the whole algebra,

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}\;},
$$

the **Hermitian decomposition**. The anti-Hermitian subspace is also the fixed space of the sign-twisted adjoint $\flat=-{}^{*}$, so the same pair is obtained from $\flat$ with the signs reversed. This article defines the two subspaces and their bases, gives their complementary decomposition and projections, records their coordinate blocks and their intersections with the other four remarkable subspaces, and gives the particular form of the matrices in each of the three matrix representations of $\mathbb{B}$.

The algebra and its conjugations are *The Plain Bilinear Product* and *The Four Conjugations*. The other two pairs of remarkable subspaces are in *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

## Definitions and Bases

### The Hermitian Subspace

**Definition.** The **Hermitian subspace** is the fixed space of Hermitian conjugation,

$$
\mathbb{B}_{\Psi}=\left\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=\tilde Q\right\}.
$$

**Coordinate condition.** Write $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The condition $\tilde Q^{*}=\tilde Q$ says that the scalar coefficient is fixed by complex conjugation, $Q_t=\bar Q_t$, and that the three vector coefficients are negated by it, $Q_k=-\bar Q_k$ for $k=x,y,z$:

$$
Q_t=q_t,\qquad Q_k=iq'_k\quad(k=x,y,z),\qquad q_t,q'_k\in\mathbb{R}.
$$

Thus

$$
\tilde Q=q_te_t+iq'_x\vec e_x+iq'_y\vec e_y+iq'_z\vec e_z ,
$$

equivalently, $\tilde Q$ has real scalar part and purely imaginary vector part.

**Basis and dimension.** The real basis is

$$
e_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z ,
$$

and $\dim_{\mathbb{R}}\mathbb{B}_{\Psi}=4$. Each element is one real scalar coordinate and three real vector coordinates.

**Role.** The subspace is not a subalgebra: the plain product of two of its elements need not remain Hermitian. It is closed under the symmetrized product, since for $\tilde Q_1,\tilde Q_2\in\mathbb{B}_{\Psi}$,

$$
\bigl(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1\bigr)^{*}
=\tilde Q_2^{*}\tilde Q_1^{*}+\tilde Q_1^{*}\tilde Q_2^{*}
=\tilde Q_2\tilde Q_1+\tilde Q_1\tilde Q_2 .
$$

The plain product on the Hermitian subspace is studied further in *The Four General Products, the Four Forms and the Four Algebraic Norms* of this article.

### The Anti-Hermitian Subspace

**Definition.** The **anti-Hermitian subspace** is the anti-fixed space of Hermitian conjugation, and equally the fixed space of the reversal $\flat=-{}^{*}$:

$$
\mathbb{B}_{\Phi}=\left\{\tilde Q\in\mathbb{B}:\tilde Q^{*}=-\tilde Q\right\}
=\left\{\tilde Q\in\mathbb{B}:\tilde Q^{\flat}=\tilde Q\right\}.
$$

**Coordinate condition.** Here the scalar coefficient is purely imaginary and the three vector coefficients are real:

$$
Q_t=iq'_t,\qquad Q_k=q_k\quad(k=x,y,z),\qquad q'_t,q_k\in\mathbb{R},
$$

so

$$
\tilde Q=iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z .
$$

Equivalently, $\tilde Q$ has purely imaginary scalar part and real vector part.

**Basis and dimension.** The real basis is

$$
ie_t,\ \vec e_x,\ \vec e_y,\ \vec e_z ,
$$

and $\dim_{\mathbb{R}}\mathbb{B}_{\Phi}=4$.

**Role.** The subspace is not a subalgebra. It is closed under the commutator: for $\tilde Q_1,\tilde Q_2\in\mathbb{B}_{\Phi}$,

$$
[\tilde Q_1,\tilde Q_2]^{*}
=\tilde Q_2^{*}\tilde Q_1^{*}-\tilde Q_1^{*}\tilde Q_2^{*}
=(\tilde Q_2\tilde Q_1-\tilde Q_1\tilde Q_2)
=-[\tilde Q_1,\tilde Q_2].
$$

It is therefore a real Lie algebra of dimension four, with centre the line $\mathbb{R}(ie_t)$. It is the anti-fixed space of ${}^{*}$ and the fixed space of $\flat$.

## The Four Coordinate Blocks

The two subspaces are read from the four real coordinate blocks of $\mathbb{B}$:

$$
A_1=\mathbb{R}e_t,\qquad A_2=\mathbb{R}(ie_t),\qquad
B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\qquad
B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$

The scalar blocks $A_1,A_2$ have dimension $1$; the vector blocks $B_1,B_2$ have dimension $3$. The Hermitian subspaces are the two sums

$$
\mathbb{B}_{\Psi}=A_1\oplus B_2,\qquad
\mathbb{B}_{\Phi}=A_2\oplus B_1 .
$$

The two sums use the two different scalar blocks and the two different vector blocks, so they share no block. Their intersection is therefore $\{0\}$ and their sum is the whole algebra. The intersections of the two subspaces with the other four remarkable subspaces, and the full intersection and sum tables, are in *Relations Between the Subspaces of the Biquaternion Algebra*: $\mathbb{B}_{\Psi}$ meets the centre and the quaternion subspace in the real line $A_1$, and the vector and anti-quaternion subspaces in the imaginary vector triple $B_2$; $\mathbb{B}_{\Phi}$ meets the centre and anti-quaternion subspace in the imaginary line $A_2$, and the vector and quaternion subspaces in the real vector triple $B_1$.

## The Complementary Decomposition

Every biquaternion decomposes uniquely as a Hermitian part plus an anti-Hermitian part:

$$
\tilde Q=\tilde Q_{+}+\tilde Q_{-},\qquad
\tilde Q_{+}\in\mathbb{B}_{\Psi},\quad \tilde Q_{-}\in\mathbb{B}_{\Phi},
$$

with the real-linear projections

$$
\tilde Q_{+}=\frac12\left(\tilde Q+\tilde Q^{*}\right),\qquad
\tilde Q_{-}=\frac12\left(\tilde Q-\tilde Q^{*}\right).
$$

Indeed, ${}^{*}$ fixes $\tilde Q_+$ and negates $\tilde Q_-$, and the two components add to $\tilde Q$. The intersection $\mathbb{B}_{\Psi}\cap\mathbb{B}_{\Phi}=\{0\}$ follows from $\tilde Q^{*}=\tilde Q=-\tilde Q$, hence $\tilde Q=0$; the two dimensions add to $4+4=8$, so the sum is all of $\mathbb{B}$. This is the **Hermitian decomposition**

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}\;},
$$

a vector-space decomposition of the real algebra, not a decomposition of the algebra as a product: neither summand is a subalgebra. It is the decomposition into the fixed and reversed parts of a real-linear involution.

The two projections satisfy $\tilde Q_++\tilde Q_-=\tilde Q$, and the decomposition is unique. In coordinates, the projection onto $\mathbb{B}_{\Psi}$ keeps the real scalar part and the imaginary vector part, while the projection onto $\mathbb{B}_{\Phi}$ keeps the imaginary scalar part and the real vector part. For the element

$$
\tilde Q=(2+i)e_t+3\vec e_x+i\vec e_y-4\vec e_z,
$$

the Hermitian and anti-Hermitian components are

$$
\tilde Q_{+}=2e_t+i\vec e_y,\qquad
\tilde Q_{-}=ie_t+3\vec e_x-4\vec e_z,
$$

because $2e_t+i\vec e_y$ has real scalar part and imaginary vector part, and $ie_t+3\vec e_x-4\vec e_z$ has imaginary scalar part and real vector part.

## Why the Pair Is One of Three

The Hermitian pair is one of the three decomposition pairs of the remarkable subspaces. Over the four coordinate blocks, each four-dimensional subspace is the sum of one scalar block and one vector block:

$$
\mathbb{B}_{\Psi}=A_1\oplus B_2,\qquad \mathbb{B}_{\Phi}=A_2\oplus B_1.
$$

The other pairings of the four blocks give $\{A_1,B_1\}$ against $\{A_2,B_2\}$, the quaternion pair, and $\{A_1,A_2\}$ against $\{B_1,B_2\}$, the centre–vector pair. A four-element set has exactly three pairings into two pairs, so there are exactly three decompositions. The reversal $\flat=-{}^{*}$ adds no fourth: its fixed space is $\mathbb{B}_{\Phi}$ and its anti-fixed space is $\mathbb{B}_{\Psi}$, which is the same pair with the signs exchanged. The centre–vector decomposition with the full pairing argument is in *The Centre Subspace and the Vector Subspace*.

## The Involutions as Sign Patterns

Each conjugation preserves $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, since it commutes with ${}^{*}$, and its restriction to either subspace has only the eigenvalues $+1$ and $-1$. The following table gives, for each of the four conjugations and each of the two subspaces, the multiplicity of $-1$ as a fraction of the real dimension.

| conjugation | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ |
|---|---|---|
| ${}^{\natural}$ | $3$ of $4$ | $3$ of $4$ |
| $\bar{\cdot}$ | $3$ of $4$ | $1$ of $4$ |
| ${}^{*}$ | $0$ of $4$ | $4$ of $4$ |
| $\flat$ | $4$ of $4$ | $0$ of $4$ |

The star fixes $\mathbb{B}_{\Psi}$ pointwise and negates $\mathbb{B}_{\Phi}$; the reversal $\flat$ reverses the two labels. The natural conjugation negates the three vector directions and fixes the scalar line on both subspaces. The coefficient conjugation restricts with mixed signs: on $\mathbb{B}_{\Psi}$ it negates the three imaginary vector directions and fixes the real scalar line, while on $\mathbb{B}_{\Phi}$ it negates only the imaginary scalar line.

## The Complex Structure

The central imaginary unit gives the real-linear map $J:\tilde Q\mapsto i\tilde Q$, with $J^2=-\mathrm{id}$. Since ${}^{*}$ is antilinear, multiplying by $i$ exchanges the two eigenspaces:

$$
J(\mathbb{B}_{\Psi})=\mathbb{B}_{\Phi},\qquad J(\mathbb{B}_{\Phi})=\mathbb{B}_{\Psi}.
$$

At the level of blocks, $J$ exchanges $A_1$ with $A_2$ and $B_2$ with $B_1$, so it carries $A_1\oplus B_2$ onto $A_2\oplus B_1$. The four conjugations preserve each of the two subspaces, while $J$ exchanges them; this is the distinction between the conjugations and the complex structure in this pair.

## Matrix Representations

The three representations are the axis-free $M_4(\mathbb{C})$ representation, the $M_2(\mathbb{C})$ Pauli representation and the $4\times4$ $M_4(\mathbb{C})$ Pauli representation. In each one the two subspaces become two matrix sets: the Hermitian subspace becomes a set of matrices fixed by the conjugate transpose, $M=M^{\dagger}$, and the anti-Hermitian subspace a set negated by it, $M=-M^{\dagger}$. The trace, determinant, characteristic polynomial, eigenvalues and rank are the same invariants under the change of representation, and they are recorded below for each pair. In every representation the matrix of the Hermitian subspace is a Hermitian matrix in the ordinary matrix sense and the matrix of the anti-Hermitian subspace is an anti-Hermitian matrix in the ordinary matrix sense.

### $M_4(\mathbb{C})$ Axis-Free Representation

Let $M=L_{\mathrm{axf}}(\tilde Q)$ be the left regular matrix. For
$\tilde Q=q_te_t+iq'_x\vec e_x+iq'_y\vec e_y+iq'_z\vec e_z\in\mathbb{B}_{\Psi}$,

$$
M=
\begin{pmatrix}
q_t&-iq'_x&-iq'_y&-iq'_z\\
iq'_x&q_t&-iq'_z&iq'_y\\
iq'_y&iq'_z&q_t&-iq'_x\\
iq'_z&-iq'_y&iq'_x&q_t
\end{pmatrix}.
$$

The diagonal entries are the real number $q_t$, and the entry below the diagonal is the complex conjugate of the entry above it; hence $M=M^{\dagger}$. The invariants are

$$
\operatorname{tr}M=4q_t,\qquad
\det\mathsf M_2(\tilde Q)=q_t^2-\lvert\vec q'\rvert^2,\qquad
\det M=\bigl(q_t^2-\lvert\vec q'\rvert^2\bigr)^2,
$$

$$
\chi_M(X)=\det(X\mathrm I_4-M)
=\bigl((X-q_t)^2-\lvert\vec q'\rvert^2\bigr)^2,
$$

so the eigenvalues are $q_t+|\vec q'|$ and $q_t-|\vec q'|$, each with multiplicity two. The rank is $4$ unless $q_t^2=|\vec q'|^2$; on the N-null cone $q_t^2=|\vec q'|^2$ the matrix is nonzero of rank $2$, and it is the zero matrix only at $\tilde Q=0$.

For
$\tilde Q=iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z\in\mathbb{B}_{\Phi}$,

$$
M=
\begin{pmatrix}
iq'_t&-q_x&-q_y&-q_z\\
q_x&iq'_t&-q_z&q_y\\
q_y&q_z&iq'_t&-q_x\\
q_z&-q_y&q_x&iq'_t
\end{pmatrix}.
$$

The diagonal entries are the purely imaginary number $iq'_t$, and the entry below the diagonal is minus the complex conjugate of the entry above it; hence $M=-M^{\dagger}$. Its invariants are

$$
\operatorname{tr}M=4iq'_t,\qquad
\det\mathsf M_2(\tilde Q)=-(q'_t)^2+\lvert\vec q\rvert^2,\qquad
\det M=\bigl(-(q'_t)^2+\lvert\vec q\rvert^2\bigr)^2,
$$

$$
\chi_M(X)=\det(X\mathrm I_4-M)
=\bigl((X-iq'_t)^2+\lvert\vec q\rvert^2\bigr)^2,
$$

so the eigenvalues are $i(q'_t+|\vec q|)$ and $i(q'_t-|\vec q|)$, each with multiplicity two. The rank is $4$ unless $|\vec q|^2=(q'_t)^2$, where a nonzero matrix has rank $2$.

The right regular matrix $R_{\mathrm{axf}}(\tilde Q)$ satisfies the same condition, $R=R^{\dagger}$ for $\mathbb{B}_{\Psi}$ and $R=-R^{\dagger}$ for $\mathbb{B}_{\Phi}$, and has the same trace, determinant, characteristic polynomial, eigenvalues and rank as the left matrix.

**The warning.** Inside the ambient $M_4(\mathbb{C})$ the Hermitian matrices form a real space of dimension $16$, and the anti-Hermitian matrices form another. The conditions $M=M^{\dagger}$ and $M=-M^{\dagger}$ select the correct four-dimensional subspaces only inside the image $\mathbb{B}_L=L_{\mathrm{axf}}(\mathbb{B})$ (respectively $\mathbb{B}_R=R_{\mathrm{axf}}(\mathbb{B})$ for the right matrix), whose Hermitian and anti-Hermitian parts have real dimension $4$ each.

### $M_2(\mathbb{C})$ Pauli Representation

In the compressed model the matrix is the $2\times2$ block $A=\mathsf M_2(\tilde Q)$ itself. The Hermitian and anti-Hermitian subspaces are the Hermitian and anti-Hermitian matrices of $M_2(\mathbb{C})$:

$$
A_{\Psi}=
\begin{pmatrix}
q_t+q'_z&q'_x-iq'_y\\
q'_x+iq'_y&q_t-q'_z
\end{pmatrix},
\qquad
A_{\Phi}=
\begin{pmatrix}
i(q'_t-q_z)&-iq_x-q_y\\
-iq_x+q_y&i(q'_t+q_z)
\end{pmatrix}.
$$

The first satisfies $A=A^{\dagger}$ and the second $A=-A^{\dagger}$. Here the image is all of $M_2(\mathbb{C})$, so the conditions are exact on the entire matrix algebra: every Hermitian $2\times2$ matrix is the block of one element of $\mathbb{B}_{\Psi}$, and every anti-Hermitian $2\times2$ matrix is the block of one element of $\mathbb{B}_{\Phi}$. In entries, a Hermitian block has real diagonal entries and conjugate off-diagonal entries,

$$
A_{\Psi}=\begin{pmatrix}a&b\\ \bar b&d\end{pmatrix},\qquad a,d\in\mathbb{R},\ b\in\mathbb{C},
$$

and an anti-Hermitian block has purely imaginary diagonal entries and opposite-conjugate off-diagonal entries,

$$
A_{\Phi}=\begin{pmatrix}ia&b\\ -\bar b&id\end{pmatrix},\qquad a,d\in\mathbb{R},\ b\in\mathbb{C}.
$$

The real bases in this model are the matrices

$$
\mathbb{B}_{\Psi}:\quad \mathrm I_2,\ \sigma_1,\ \sigma_2,\ \sigma_3,
\qquad
\mathbb{B}_{\Phi}:\quad i\mathrm I_2,\ i\sigma_1,\ i\sigma_2,\ i\sigma_3,
$$

where $\sigma_1,\sigma_2,\sigma_3$ are the Pauli matrices; the anti-Hermitian blocks are $i$ times the Hermitian blocks, with the signs of the basis elements absorbed by the element correspondence. The invariants of the blocks are

$$
\begin{aligned}
A_{\Psi}:&\quad \operatorname{tr}A=2q_t, &\det A&=q_t^2-\lvert\vec q'\rvert^2, &\chi_A(X)&=(X-q_t)^2-\lvert\vec q'\rvert^2,\\
A_{\Phi}:&\quad \operatorname{tr}A=2iq'_t, &\det A&=\lvert\vec q\rvert^2-(q'_t)^2, &\chi_A(X)&=(X-iq'_t)^2+\lvert\vec q\rvert^2,
\end{aligned}
$$

with eigenvalues $q_t\pm|\vec q'|$ and $i(q'_t\pm|\vec q|)$, respectively. The right matrix $A^{\mathsf T}$ is $\bar A$; it satisfies the same Hermitian or anti-Hermitian condition and has the same trace and determinant.

### $M_4(\mathbb{C})$ Pauli Representation

Let $M=L_{\mathrm{pau}}(\tilde Q)=\mathrm I_2\otimes A$ with $A=\mathsf M_2(\tilde Q)$. For the Hermitian subspace the block is

$$
A=
\begin{pmatrix}
q_t+q'_z&q'_x-iq'_y\\
q'_x+iq'_y&q_t-q'_z
\end{pmatrix},
\qquad A=A^{\dagger},
$$

and the full matrix is the duplicated block

$$
M=\mathrm I_2\otimes A=
\begin{pmatrix}
q_t+q'_z&q'_x-iq'_y&0&0\\
q'_x+iq'_y&q_t-q'_z&0&0\\
0&0&q_t+q'_z&q'_x-iq'_y\\
0&0&q'_x+iq'_y&q_t-q'_z
\end{pmatrix}.
$$

The block is Hermitian, so $M=M^{\dagger}$. Its invariants are

$$
\operatorname{tr}A=2q_t,\qquad
\det A=q_t^2-\lvert\vec q'\rvert^2,\qquad
\chi_A(X)=(X-q_t)^2-\lvert\vec q'\rvert^2 ,
$$

with eigenvalues $q_t\pm|\vec q'|$. The full matrix has trace $4q_t$, characteristic polynomial $\chi_M(X)=\chi_A(X)^2$, determinant $(\det A)^2$, and the eigenvalues $q_t\pm|\vec q'|$ each twice.

For the anti-Hermitian subspace

$$
A=
\begin{pmatrix}
i(q'_t-q_z)&-iq_x-q_y\\
-iq_x+q_y&i(q'_t+q_z)
\end{pmatrix},
\qquad A=-A^{\dagger},
$$

and

$$
M=\mathrm I_2\otimes A=
\begin{pmatrix}
i(q'_t-q_z)&-iq_x-q_y&0&0\\
-iq_x+q_y&i(q'_t+q_z)&0&0\\
0&0&i(q'_t-q_z)&-iq_x-q_y\\
0&0&-iq_x+q_y&i(q'_t+q_z)
\end{pmatrix}.
$$

The block is anti-Hermitian, so $M=-M^{\dagger}$. Its invariants are

$$
\operatorname{tr}A=2iq'_t,\qquad
\det A=\lvert\vec q\rvert^2-(q'_t)^2,\qquad
\chi_A(X)=(X-iq'_t)^2+\lvert\vec q\rvert^2 ,
$$

with eigenvalues $i(q'_t\pm|\vec q|)$. The full matrix has trace $4iq'_t$, characteristic polynomial $\chi_A(X)^2$, determinant $(\det A)^2$, and the eigenvalues $i(q'_t\pm|\vec q|)$ each twice.

The right matrix is $R=A^{\mathsf T}\otimes\mathrm I_2$. A Hermitian $A$ has $A^{\mathsf T}=\bar A$, which is again Hermitian, and an anti-Hermitian $A$ has $A^{\mathsf T}=-\bar A$, again anti-Hermitian, so the right matrix satisfies the same condition as the left and has the same invariants. As in the axis-free frame, the condition on the ambient $M_4(\mathbb{C})$ is exact only inside the image $\mathbb{B}_R$.

**The ambient condition.** The condition $M=\mathrm I_2\otimes A$ with $A=A^{\dagger}$ or $A=-A^{\dagger}$ is the condition on the image $\mathbb{B}_L$; a general Hermitian or anti-Hermitian matrix of $M_4(\mathbb{C})$ need not be a tensor product with repeated block.


| representation | Hermitian condition | anti-Hermitian condition | trace | determinant | eigenvalues |
|---|---|---|---|---|---|
| $M_4(\mathbb{C})$ axis-free, left $M$ | $M=M^{\dagger}$ | $M=-M^{\dagger}$ | $4q_t$ / $4iq'_t$ | $(q_t^2-\|\vec q'\|^2)^2$ / $(\|\vec q\|^2-(q'_t)^2)^2$ | $q_t\pm\|\vec q'\|$ / $i(q'_t\pm\|\vec q\|)$, twice |
| $M_2(\mathbb{C})$ Pauli, $A$ | $A=A^{\dagger}$ | $A=-A^{\dagger}$ | $2q_t$ / $2iq'_t$ | $q_t^2-\|\vec q'\|^2$ / $\|\vec q\|^2-(q'_t)^2$ | $q_t\pm\|\vec q'\|$ / $i(q'_t\pm\|\vec q\|)$ |
| $M_4(\mathbb{C})$ Pauli, block $A$ | $A=A^{\dagger}$ | $A=-A^{\dagger}$ | $2q_t$ / $2iq'_t$ | $q_t^2-\|\vec q'\|^2$ / $\|\vec q\|^2-(q'_t)^2$ | $q_t\pm\|\vec q'\|$ / $i(q'_t\pm\|\vec q\|)$ |

In the two $M_4(\mathbb{C})$ rows the full matrix has the trace, determinant and eigenvalues of the row written twice; in the $M_2(\mathbb{C})$ row the matrix itself has the displayed trace, determinant and eigenvalues.

## Closure and Worked Examples

**Closure.** Neither subspace is closed under the plain product. The Hermitian subspace is closed under the symmetrized product. The anti-Hermitian subspace is a real Lie algebra under the commutator, with centre $\mathbb{R}(ie_t)$. Multiplication by $i$ exchanges the two subspaces, and multiplication by a real scalar preserves each. Both subspaces are preserved by each of the four conjugations.

**Worked example.** For $\tilde Q=(2+i)e_t+3\vec e_x+i\vec e_y-4\vec e_z$,

$$
\tilde Q_{+}=2e_t+i\vec e_y\in\mathbb{B}_{\Psi},
\qquad
\tilde Q_{-}=ie_t+3\vec e_x-4\vec e_z\in\mathbb{B}_{\Phi}.
$$

In the $M_2(\mathbb{C})$ model the Hermitian component $\tilde Q_+=2e_t+i\vec e_y$ has block

$$
A_{\Psi}(\tilde Q_+)=
\begin{pmatrix}2&-i\\i&2\end{pmatrix},
$$

which is Hermitian and has determinant $3$. The anti-Hermitian component $\tilde Q_-=ie_t+3\vec e_x-4\vec e_z$ has block

$$
A_{\Phi}(\tilde Q_-)=
\begin{pmatrix}i(1+4)&-3i\\-3i&i(1-4)\end{pmatrix}
=
\begin{pmatrix}5i&-3i\\-3i&-3i\end{pmatrix},
$$

which is anti-Hermitian. The two blocks add to the block of $\tilde Q$, and their determinant and trace identities agree with the formulas above.

## The Four General Products, the Four Forms and the Four Algebraic Norms

### The Hermitian Subspace

**The Hermitian subspace is a Jordan algebra but not a Lie algebra.** Under $\bullet_{\mathrm{pl}}$ and $\bullet_{*}$, which coincide there, it is $H_{2}(\mathbb{C})=J(\mathbb{B})$, and it is **no Lie algebra** for any of the four brackets.

A Hermitian element is $\tilde Q=q_te_t+i\vec q'$ with $q_t\in\mathbb{R}$ and $\vec q'$ a real vector. The subspace is the fixed set of the Hermitian conjugation ${}^{*}$, has real dimension four, and in the blocks is $A_1\oplus B_2$. It is the mirror of the vector subspace — there the antisymmetric half is the richer, here the symmetric half — and it is the first subspace of the list that is a Jordan algebra but not a Lie algebra. In the informational-material theory it is the **informational sector** $A^{+}$.

#### The Four General Products

**None of the four keeps the Hermitian subspace inside itself.** The product of two Hermitian elements,

$$
(q_{1t}e_t+i\vec q'_1)(q_{2t}e_t+i\vec q'_2)=\bigl(q_{1t}q_{2t}+(\vec q'_1,\vec q'_2)\bigr)e_t-\vec q'_1\times\vec q'_2+i(q_{1t}\vec q'_2+q_{2t}\vec q'_1),
$$

has a real scalar part and a vector part that runs over the whole complex vector subspace, and the middle term $-\vec q'_1\times\vec q'_2$ is a real pure vector, which no Hermitian element has: the witness is $(i\vec e_x)(i\vec e_y)=-\vec e_z$. The four products come in two pairs on the subspace, $f_{\mathrm{pl}}=f_{\mathrm{pl}*}$ and $f_{\natural}=f_{\natural*}$, and each of the four **spans $\mathbb{R}e_t\oplus\mathbb{B}_{V}$**, of real dimension seven. It is the failure of the interior term that does the work: the Hermitian subspace has no real vector part, and that is precisely what the product of two of its elements supplies.

**The symmetrisation.** This is the operation that stays. **All four symmetrisations keep the Hermitian subspace inside itself**, the special feature of this subspace: the cross-product term is antisymmetric and cancels, and the Hermitian conjugation fixes a Hermitian element, so the general plain bilinear and the general plain sesquilinear symmetrisations agree:

$$
(q_{1t}e_t+i\vec q'_1)\bullet_{\mathrm{pl}}(q_{2t}e_t+i\vec q'_2)=(q_{1t}e_t+i\vec q'_1)\bullet_{*}(q_{2t}e_t+i\vec q'_2)=\bigl(q_{1t}q_{2t}+(\vec q'_1,\vec q'_2)\bigr)e_t+i(q_{1t}\vec q'_2+q_{2t}\vec q'_1).
$$

This is the **Jordan product**, and

$$
\boxed{\;(\mathbb{B}_{\Psi},\bullet_{\mathrm{pl}})\cong H_{2}(\mathbb{C})=J(\mathbb{B})\;}
$$

is the Hermitian Jordan algebra of degree two, with two orthogonal idempotents and Jordan space dimensions $1+2+1$ (*Symmetric and Antisymmetric Decomposition of the Four General Products*). The two quaternionic symmetrisations also stay inside but are central,

$$
(q_{1t}e_t+i\vec q'_1)\bullet(q_{2t}e_t+i\vec q'_2)=(q_{1t}e_t+i\vec q'_1)\bullet_{\natural*}(q_{2t}e_t+i\vec q'_2)=\bigl(q_{1t}q_{2t}-(\vec q'_1,\vec q'_2)\bigr)e_t,
$$

and give **no Jordan algebra**, the identity failing at $x=i\vec e_x$, where $x\bullet x=e_t$ and the two sides of $(x\bullet x)\bullet(x\bullet x)=x\bullet\bigl(x\bullet(x\bullet x)\bigr)$ are $e_t$ and $0$. The Hermitian subspace is therefore a **Jordan algebra for the general plain bilinear product and for the general plain sesquilinear product**, which coincide there, and for neither of the two quaternionic products.

**The bracket.** **No bracket keeps the Hermitian subspace inside itself.** The bracket of two Hermitian elements has zero scalar part, because the scalar part of every product is symmetric and real on $\mathbb{B}_{\Psi}$, so it is a pure vector; and the values are not all imaginary, so the subspace does not close. The commutator and the general plain sesquilinear bracket fill the real vector triple, and the two quaternionic brackets the whole complex vector subspace:

$$
[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}]=B_1,\qquad
[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}]_{\natural}=\mathbb{B}_{V},\qquad
[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}]_*=B_1,\qquad
[\mathbb{B}_{\Psi},\mathbb{B}_{\Psi}]_{\natural*}=\mathbb{B}_{V}.
$$

The commutator of two Hermitian elements is twice the cross product of their two imaginary vector parts, a real pure vector outside the subspace, so the Hermitian subspace is a **Lie algebra for none** of the four products. It is the exact counterpart of the vector subspace: there the bracket is carried and the symmetrisation is not, here the symmetrisation is carried and the bracket is not, and the two are the subspaces on which the two halves of the product each find their richest expression.

#### The Four Forms

On the Hermitian subspace the four forms collapse to two, the plain with the Hermitian and the quaternionic with the Krein:

$$
\langle\tilde Q_1,\tilde Q_2\rangle=\langle\tilde Q_1,\tilde Q_2\rangle_{*}=q_{1t}q_{2t}+(\vec q'_1,\vec q'_2),\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=q_{1t}q_{2t}-(\vec q'_1,\vec q'_2).
$$

They are the **Euclidean form** of inertia $(4,0)$ and the **Minkowski form** of inertia $(1,3)$. The collapse pairs each bilinear form with the sesquilinear form of the same family, the plain with the Hermitian and the quaternionic with the Krein; on the other subspaces the pairing is crossed or carries a sign. The reason is that on the Hermitian subspace the star of the second slot acts as the identity, since the coefficients are already real in the scalar slot and purely imaginary in the vector slots. All four are real-valued, so the imaginary part vanishes identically, and the Gram matrices are $\mathrm I_4$ for the plain and the Hermitian forms and $\operatorname{diag}(1,-1,-1,-1)$ for the quaternionic and the Krein forms, both of full rank. The N-null sets are the origin of the Euclidean pair, the plain and the Hermitian forms, and the N-null cone of the Minkowski pair, the quaternionic and the Krein forms, of real dimension three.

#### The Four Algebraic Norms

The four norms are

$$
\langle\tilde Q\rangle=\langle\tilde Q\rangle_{*}=q_t^{2}+(\vec q',\vec q'),\qquad
\langle\tilde Q\rangle_{\natural}=\langle\tilde Q\rangle_{\natural*}=q_t^{2}-(\vec q',\vec q'),
$$

of inertias $(4,0)$ and $(1,3)$ respectively. The Euclidean pair is positive definite and the Minkowski pair indefinite. These are the two classical forms of the Jordan algebra $H_{2}(\mathbb{C})$: the Euclidean norm and the Minkowski norm, and the two coincide with the corresponding forms on the subspace.

### The Anti-Hermitian Subspace

**The anti-Hermitian subspace is a Lie algebra but not a Jordan algebra.** Under $[\cdot,\cdot]$ and $[\cdot,\cdot]_{*}$, the latter the negative of the former, it is $\mathfrak{u}(2)\cong\mathbb{R}(ie_t)\oplus B_1$, and it is **no Jordan algebra** for any of the four symmetrisations.

An anti-Hermitian element is $\tilde Q=iq'_te_t+\vec q$ with $q'_t\in\mathbb{R}$ and $\vec q$ a real vector. It is the anti-fixed set of ${}^{*}$, has real dimension four, and in the blocks is $A_2\oplus B_1$. It is the image of the Hermitian subspace under multiplication by $ie_t$, and it is the **material sector** $A^{-}$ of the informational-material theory.

#### The Four General Products

**None of the four keeps the anti-Hermitian subspace inside itself.** The product of two anti-Hermitian elements,

$$
(iq'_{1t}e_t+\vec q_1)(iq'_{2t}e_t+\vec q_2)=\bigl(-q'_{1t}q'_{2t}-(\vec q_1,\vec q_2)\bigr)e_t+\vec q_1\times\vec q_2+i(q'_{1t}\vec q_2+q'_{2t}\vec q_1),
$$

has a real scalar part and a vector part that runs over the whole complex vector subspace, and it is the real scalar part that leaves the subspace: the witness is $(ie_t)(ie_t)=-e_t$, whereas an anti-Hermitian element has a purely imaginary scalar part. Each of the four **spans $\mathbb{R}e_t\oplus\mathbb{B}_{V}$**, of real dimension seven, and the subspace is closed under no product.

**The symmetrisation.** **No symmetrisation keeps the anti-Hermitian subspace inside itself.** The general plain bilinear symmetrisation is Hermitian-valued,

$$
(iq'_{1t}e_t+\vec q_1)\bullet_{\mathrm{pl}}(iq'_{2t}e_t+\vec q_2)=\bigl(-q'_{1t}q'_{2t}-(\vec q_1,\vec q_2)\bigr)e_t+i(q'_{1t}\vec q_2+q'_{2t}\vec q_1)\in\mathbb{B}_{\Psi},
$$

with a real scalar part and an imaginary vector part, and the general plain sesquilinear symmetrisation is its negative, since ${}^{*}$ negates an anti-Hermitian element. The two quaternionic symmetrisations are central, and are the negative of each other:

$$
(iq'_{1t}e_t+\vec q_1)\bullet(iq'_{2t}e_t+\vec q_2)=\bigl(-q'_{1t}q'_{2t}+(\vec q_1,\vec q_2)\bigr)e_t,\qquad
(iq'_{1t}e_t+\vec q_1)\bullet_{\natural*}(iq'_{2t}e_t+\vec q_2)=\bigl(q'_{1t}q'_{2t}-(\vec q_1,\vec q_2)\bigr)e_t.
$$

The anti-Hermitian subspace is therefore a **Jordan algebra for none** of the four products, and the symmetrised product of two anti-Hermitian elements is never anti-Hermitian. This is the sign reversal that separates the two sectors: multiplication by the central imaginary exchanges $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$, but it does not carry the symmetrisation of one to the symmetrisation of the other, and only $\mathbb{B}_{\Psi}$ is closed under it.

**The bracket.** This is the operation that stays. **The commutator keeps the anti-Hermitian subspace inside itself**, and gives a Lie algebra:

$$
\boxed{\;[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}]=B_1,\qquad
(\mathbb{B}_{\Phi},[\cdot,\cdot])\cong\mathfrak{u}(2)\cong\mathbb{R}(ie_t)\oplus B_1\;},
$$

the bracket of two anti-Hermitian elements being twice the real cross product of their two real vector parts, a real pure vector. The derived subalgebra is $B_1$, which under the cross product is $\mathfrak{su}(2)$, and the line $\mathbb{R}(ie_t)$ is central; the algebra is therefore the direct sum of a central line and $\mathfrak{su}(2)$, which is the **Lie algebra $\mathfrak{u}(2)$** of $\mathrm{U}(2)$, the anti-Hermitian complex $2\times2$ matrices, with centre $\mathbb{R}(ie_t)$ and derived subalgebra $\mathfrak{su}(2)$. The general plain sesquilinear bracket is the negative of the commutator, since ${}^{*}$ negates an anti-Hermitian element:

$$
[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}]_{*}=-[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}],
$$

so the anti-Hermitian subspace is a **Lie algebra for the general plain bilinear product and for the general plain sesquilinear product**. The two quaternionic brackets leave the subspace: their values are complex pure vectors and fill the whole complex vector subspace,

$$
[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}]_{\natural}=[\mathbb{B}_{\Phi},\mathbb{B}_{\Phi}]_{\natural*}=\mathbb{B}_{V},
$$

with the witness $[ie_t,\vec e_x]_{\natural}=2i\vec e_x\notin\mathbb{B}_{\Phi}$. The anti-Hermitian subspace is therefore a **Lie algebra for exactly the two products** whose brackets reproduce the commutator up to sign, and a **Jordan algebra for none**.

#### The Four Forms

On the anti-Hermitian subspace the four forms are four distinct functions:

$$
\langle\tilde Q_1,\tilde Q_2\rangle=-q'_{1t}q'_{2t}-(\vec q_1,\vec q_2),\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{*}=q'_{1t}q'_{2t}+(\vec q_1,\vec q_2),
$$
$$
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=-q'_{1t}q'_{2t}+(\vec q_1,\vec q_2),\qquad
\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=q'_{1t}q'_{2t}-(\vec q_1,\vec q_2),
$$

with the two sign relations $\langle\cdot,\cdot\rangle=-\langle\cdot,\cdot\rangle_{\natural*}$ and $\langle\cdot,\cdot\rangle_{\natural}=-\langle\cdot,\cdot\rangle_{*}$. The inertias are $(0,4)$ for the plain form, $(4,0)$ for the Hermitian, $(3,1)$ for the quaternionic and $(1,3)$ for the Krein, and the Gram matrices are $-\mathrm I_4$, $\mathrm I_4$, $\operatorname{diag}(-1,1,1,1)$ and $\operatorname{diag}(1,-1,-1,-1)$, all of full rank. All four are real-valued, so the imaginary part vanishes identically. The null sets are the origins of the plain and the Hermitian forms and the null cones of the quaternionic and the Krein forms, of real dimension three.

**This is the material sector.** The four forms here are the two sesquilinear ones with their signs, $\langle\cdot,\cdot\rangle_{*}=q'_t{}^{2}+(\vec q,\vec q)$ the **Euclidean square** of inertia $(4,0)$ and $\langle\cdot,\cdot\rangle_{\natural*}=q'_t{}^{2}-(\vec q,\vec q)$ of inertia $(1,3)$, against the two bilinear ones $\langle\cdot,\cdot\rangle=-\langle\cdot,\cdot\rangle_{*}$ and $\langle\cdot,\cdot\rangle_{\natural}=-\langle\cdot,\cdot\rangle_{\natural*}$. The interval of the corpus is the general quaternionic bilinear norm $\langle\cdot\rangle_{\natural}=-q'_t{}^{2}+(\vec q,\vec q)$, of inertia $(3,1)$, and its negative is the Krein form; the pair of the material sector is the interval against the Euclidean square, and the N-null cone of the quaternionic norm against the definite Hermitian form. These are exactly the columns of the Hermitian and the quaternionic forms of the table above.

#### The Four Algebraic Norms

The four norms are

$$
\langle\tilde Q\rangle=-q'_t{}^{2}-(\vec q,\vec q),\qquad
\langle\tilde Q\rangle_{*}=q'_t{}^{2}+(\vec q,\vec q),\qquad
\langle\tilde Q\rangle_{\natural}=-q'_t{}^{2}+(\vec q,\vec q),\qquad
\langle\tilde Q\rangle_{\natural*}=q'_t{}^{2}-(\vec q,\vec q),
$$

with inertias $(0,4)$, $(4,0)$, $(3,1)$ and $(1,3)$ in that order. The two bilinear norms are the negatives of those on the Hermitian subspace and the two sesquilinear ones agree with it: $\langle\cdot\rangle=-\langle\cdot\rangle_{*}$, $\langle\cdot\rangle_{\natural}=-\langle\cdot\rangle_{\natural*}$, while $\langle\cdot\rangle_{*}$ and $\langle\cdot\rangle_{\natural*}$ are unchanged. The Hermitian norm is positive definite, the plain norm negative definite, and the other two indefinite. The four values are the four norms of the material sector: the interval $\langle\cdot\rangle_{\natural}$, the Euclidean square $\langle\cdot\rangle_{*}$, and their negatives $\langle\cdot\rangle_{\natural*}$ and $\langle\cdot\rangle$.

## Summary

The Hermitian subspace $\mathbb{B}_{\Psi}$ is the fixed space of ${}^{*}$: it has real basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$, real dimension $4$, and coordinate condition $Q_t=q_t$, $Q_k=iq'_k$ with real coordinates. The anti-Hermitian subspace $\mathbb{B}_{\Phi}$ is its anti-fixed space, equivalently the fixed space of $\flat=-{}^{*}$: it has real basis $ie_t,\vec e_x,\vec e_y,\vec e_z$, real dimension $4$, and coordinate condition $Q_t=iq'_t$, $Q_k=q_k$. Together they give the complementary Hermitian decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ of real dimensions $4+4$, with projections $\tilde Q_\pm=\tfrac12(\tilde Q\pm\tilde Q^{*})$. The Hermitian subspace is not a subalgebra and is closed under the symmetrized product; the anti-Hermitian subspace is not a subalgebra and is a real Lie algebra under the commutator. The complex structure $J$ exchanges the two subspaces, while the four conjugations preserve both. In the axis-free $M_4(\mathbb{C})$ representation the conditions are $M=M^{\dagger}$ and $M=-M^{\dagger}$; in the $M_2(\mathbb{C})$ model they are $A=A^{\dagger}$ and $A=-A^{\dagger}$; and in the Pauli $M_4(\mathbb{C})$ representation $M=\mathrm I_2\otimes A$ with $A=A^{\dagger}$ or $A=-A^{\dagger}$. In the informational-material theory the Hermitian subspace is the informational sector $A^{+}$ and the anti-Hermitian subspace the material sector $A^{-}$; the positive cone $C=\{q_t\ge|\vec q'|\}$ lies in $A^{+}$, and the material sector carries none. The biquaternion common object is [The Common Object on the Biquaternion Algebra](the-common-object-on-the-biquaternion-algebra.html).

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis, with $e_t$ the unit and $\vec e_k^2=-e_t$ |
| $i$ | the central imaginary unit |
| $\tilde Q=Q_te_t+\vec Q$ | a general biquaternion |
| $Q_\mu=q_\mu+iq'_\mu$ | the complex coordinates |
| ${}^{\natural},\bar{\cdot},{}^{*},\flat$ | quaternion, coefficient, Hermitian conjugations and reversal, $\flat=-{}^{*}$ |
| $\mathbb{B}_{\Psi}$ | the Hermitian subspace, fixed space of ${}^{*}$; basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$ |
| $\mathbb{B}_{\Phi}$ | the anti-Hermitian subspace, anti-fixed space of ${}^{*}$; basis $ie_t,\vec e_x,\vec e_y,\vec e_z$ |
| $\tilde Q_+,\tilde Q_-$ | Hermitian and anti-Hermitian components |
| $\tilde Q_+=\tfrac12(\tilde Q+\tilde Q^{*})$, $\tilde Q_-=\tfrac12(\tilde Q-\tilde Q^{*})$ | the projections onto the two summands |
| $A_1,A_2,B_1,B_2$ | the scalar blocks $\mathbb{R}e_t,\mathbb{R}(ie_t)$ and the vector blocks $\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\},\mathbb{R}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ |
| $J(\tilde Q)=i\tilde Q$ | the complex structure exchanging $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ |

## Further Reading

- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the centre–vector pair and the scalar–vector decomposition
- [The Quaternion Subspace and the Anti-Quaternion Subspace](the-quaternion-subspace-and-the-anti-quaternion-subspace.html), for the quaternion pair and the real–imaginary decomposition
- [The Four Conjugations](the-four-conjugations.html), for the definitions of the conjugations, the group they generate and the three splittings.
- [The Biquaternion Algebra](the-plain-bilinear-product.html), for the algebra and its basis
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html), for the general comparison of the four products, forms and norms
- [Relations Between the Subspaces of the Biquaternion Algebra](relations-between-the-subspaces-of-the-biquaternion-algebra.html), for the intersection and sum tables of the six subspaces
- [The Alternating Forms and the Exterior Square of the Anti-Hermitian Subspace](the-alternating-forms-and-the-exterior-square-of-the-anti-hermitian-subspace.html), for the alternating forms, the exterior square and the Pfaffian on $\mathbb{B}_{\Phi}$
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the axis-free matrices
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the compressed matrices
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the $4\times4$ Pauli matrices
