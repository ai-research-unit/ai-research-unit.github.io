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

The algebra and its conjugations are *Introduction to the Algebra of Biquaternions*, *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra* and *The Group of Involutions of the Biquaternion Algebra*. The other two pairs of remarkable subspaces are in *The Centre Subspace and the Vector Subspace* and *The Quaternion Subspace and the Anti-Quaternion Subspace*.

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

The plain product is studied further in *Remarkable Subspaces and the Four General Products, Forms and Norms*.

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

The two sums use the two different scalar blocks and the two different vector blocks, so they share no block. Their intersection is therefore $\{0\}$ and their sum is the whole algebra. More explicitly, the block decomposition fixes the intersections with the other four remarkable subspaces:

$$
\begin{aligned}
\mathbb{B}_{\Psi}\cap\mathbb{B}_{C}&=A_1=\mathbb{R}e_t, &
\mathbb{B}_{\Psi}\cap\mathbb{B}_{V}&=B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\},\\
\mathbb{B}_{\Psi}\cap\mathbb{B}_{H}&=A_1, &
\mathbb{B}_{\Psi}\cap\mathbb{B}_{iH}&=B_2,\\
\mathbb{B}_{\Phi}\cap\mathbb{B}_{C}&=A_2=\mathbb{R}(ie_t), &
\mathbb{B}_{\Phi}\cap\mathbb{B}_{V}&=B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\\
\mathbb{B}_{\Phi}\cap\mathbb{B}_{H}&=B_1, &
\mathbb{B}_{\Phi}\cap\mathbb{B}_{iH}&=A_2 .
\end{aligned}
$$

Thus the Hermitian subspace meets the centre and the quaternion subspace in the real line $A_1$, and the vector and anti-quaternion subspaces in the imaginary vector triple $B_2$. The anti-Hermitian subspace meets the centre and anti-quaternion subspace in the imaginary line $A_2$, and the vector and quaternion subspaces in the real vector triple $B_1$.

The intersection and sum dimensions with the other four subspaces are collected in the following rows; the entries are the real dimensions.

| | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ |
|---|---|---|---|---|---|---|
| $\mathbb{B}_{\Psi}\cap\cdot$ | $1$ | $3$ | $1$ | $3$ | $4$ | $0$ |
| $\mathbb{B}_{\Psi}+\cdot$ | $5$ | $7$ | $7$ | $5$ | $4$ | $8$ |
| $\mathbb{B}_{\Phi}\cap\cdot$ | $1$ | $3$ | $3$ | $1$ | $0$ | $4$ |
| $\mathbb{B}_{\Phi}+\cdot$ | $5$ | $7$ | $5$ | $7$ | $8$ | $4$ |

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
\operatorname{Tr}M=4q_t,\qquad
\det\mathsf M_2(\tilde Q)=q_t^2-\lvert\vec q'\rvert^2,\qquad
\det M=\bigl(q_t^2-\lvert\vec q'\rvert^2\bigr)^2,
$$

$$
\chi_M(X)=\det(X\mathrm I_4-M)
=\bigl((X-q_t)^2-\lvert\vec q'\rvert^2\bigr)^2,
$$

so the eigenvalues are $q_t+|\vec q'|$ and $q_t-|\vec q'|$, each with multiplicity two. The rank is $4$ unless $q_t^2=|\vec q'|^2$; on the null cone $q_t^2=|\vec q'|^2$ the matrix is nonzero of rank $2$, and it is the zero matrix only at $\tilde Q=0$.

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
\operatorname{Tr}M=4iq'_t,\qquad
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
A_{\Psi}:&\quad \operatorname{Tr}A=2q_t, &\det A&=q_t^2-\lvert\vec q'\rvert^2, &\chi_A(X)&=(X-q_t)^2-\lvert\vec q'\rvert^2,\\
A_{\Phi}:&\quad \operatorname{Tr}A=2iq'_t, &\det A&=\lvert\vec q\rvert^2-(q'_t)^2, &\chi_A(X)&=(X-iq'_t)^2+\lvert\vec q\rvert^2,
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
\operatorname{Tr}A=2q_t,\qquad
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
\operatorname{Tr}A=2iq'_t,\qquad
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

## Summary

The Hermitian subspace $\mathbb{B}_{\Psi}$ is the fixed space of ${}^{*}$: it has real basis $e_t,i\vec e_x,i\vec e_y,i\vec e_z$, real dimension $4$, and coordinate condition $Q_t=q_t$, $Q_k=iq'_k$ with real coordinates. The anti-Hermitian subspace $\mathbb{B}_{\Phi}$ is its anti-fixed space, equivalently the fixed space of $\flat=-{}^{*}$: it has real basis $ie_t,\vec e_x,\vec e_y,\vec e_z$, real dimension $4$, and coordinate condition $Q_t=iq'_t$, $Q_k=q_k$. Together they give the complementary Hermitian decomposition $\mathbb{B}=\mathbb{B}_{\Psi}\oplus\mathbb{B}_{\Phi}$ of real dimensions $4+4$, with projections $\tilde Q_\pm=\tfrac12(\tilde Q\pm\tilde Q^{*})$. The Hermitian subspace is not a subalgebra and is closed under the symmetrized product; the anti-Hermitian subspace is not a subalgebra and is a real Lie algebra under the commutator. The complex structure $J$ exchanges the two subspaces, while the four conjugations preserve both. In the axis-free $M_4(\mathbb{C})$ representation the conditions are $M=M^{\dagger}$ and $M=-M^{\dagger}$; in the $M_2(\mathbb{C})$ model they are $A=A^{\dagger}$ and $A=-A^{\dagger}$; and in the Pauli $M_4(\mathbb{C})$ representation $M=\mathrm I_2\otimes A$ with $A=A^{\dagger}$ or $A=-A^{\dagger}$.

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
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the definitions of the conjugations
- [The Group of Involutions of the Biquaternion Algebra](the-group-of-involutions-of-the-biquaternion-algebra.html), for the group generated by the conjugations
- [The Biquaternion Algebra](introduction-to-the-algebra-of-biquaternions.html), for the algebra and its basis
- [Remarkable Subspaces and the Four General Products, Forms and Norms](remarkable-subspaces-and-the-four-general-products-forms-and-norms.html), for the algebraic products on the subspaces
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the axis-free matrices
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the compressed matrices
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the $4\times4$ Pauli matrices
