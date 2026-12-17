# __The Quaternion Subspace and the Anti-Quaternion Subspace__

## Introduction

The coefficient conjugation $\bar{\cdot}$ of the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ is the $\mathbb{C}$-antilinear involution that conjugates the four complex coefficients and fixes the four basis elements. Its fixed and anti-fixed spaces are the two subspaces of this article, the **quaternion subspace** and the **anti-quaternion subspace**:

$$
\mathbb{B}_{H}=\{\tilde Q\in\mathbb{B}:\bar{\tilde Q}=\tilde Q\},\qquad
\mathbb{B}_{iH}=\{\tilde Q\in\mathbb{B}:\bar{\tilde Q}=-\tilde Q\}.
$$

They are complementary real subspaces of real dimension four each, and their direct sum is the whole algebra,

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{H}\oplus\mathbb{B}_{iH}\;},
$$

the **real–imaginary** or **quaternion decomposition** of the complexification. The quaternion subspace is the copy of the real quaternion algebra $\mathbb{H}$ inside $\mathbb{B}$; the anti-quaternion subspace is its scalar-imaginary multiple $i\mathbb{B}_{H}$. This article defines the two spaces and their bases, gives their complementary decomposition, their coordinate blocks and their intersections with the other four remarkable subspaces, the sign patterns of the involutions, and the particular forms of the matrices in each of the three matrix representations of $\mathbb{B}$.

The algebra and its conjugations are *Introduction to the Algebra of Biquaternions*, *The Element, the Coordinates and the Conjugations in the Biquaternion Algebra* and *The Group of Involutions of the Biquaternion Algebra*. The other two pairs are *The Hermitian Subspace and the Anti-Hermitian Subspace* and *The Centre Subspace and the Vector Subspace*.

## Definitions and Bases

### The Quaternion Subspace

**Definition.** The **quaternion subspace** is the fixed space of the coefficient conjugation:

$$
\mathbb{B}_{H}=\left\{\tilde Q\in\mathbb{B}:\bar{\tilde Q}=\tilde Q\right\}.
$$

**Coordinate condition.** Writing $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, the condition $\bar{\tilde Q}=\tilde Q$ says that every coefficient is real:

$$
Q_\mu=q_\mu\in\mathbb{R}\qquad(\mu=t,x,y,z).
$$

Thus

$$
\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z ,
$$

the copy of the real quaternion algebra $\mathbb{H}$ inside $\mathbb{B}$.

**Basis and dimension.** The real basis is

$$
e_t,\ \vec e_x,\ \vec e_y,\ \vec e_z ,
$$

and $\dim_{\mathbb{R}}\mathbb{B}_{H}=4$.

**Role.** The subspace is the real quaternion subalgebra of $\mathbb{B}$. It is a division algebra: every nonzero element is invertible, with inverse $\tilde Q^{-1}=\tilde Q^{\natural}/N(\tilde Q)$ and $N(\tilde Q)=\sum q_\mu^2>0$. It is non-commutative. It is the fixed space of coefficient conjugation and the image of $\mathbb{H}$ in the tensor product $\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$.

### The Anti-Quaternion Subspace

**Definition.** The **anti-quaternion subspace** is the anti-fixed space of coefficient conjugation:

$$
\mathbb{B}_{iH}=\left\{\tilde Q\in\mathbb{B}:\bar{\tilde Q}=-\tilde Q\right\}.
$$

**Coordinate condition.** Every coefficient is purely imaginary:

$$
Q_\mu=iq'_\mu,\qquad q'_\mu\in\mathbb{R}\qquad(\mu=t,x,y,z),
$$

so

$$
\tilde Q=i q'_te_t+i q'_x\vec e_x+i q'_y\vec e_y+i q'_z\vec e_z
=i\bigl(q'_te_t+q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z\bigr).
$$

Thus $\mathbb{B}_{iH}=i\mathbb{B}_{H}$.

**Basis and dimension.** The real basis is

$$
ie_t,\ i\vec e_x,\ i\vec e_y,\ i\vec e_z ,
$$

and $\dim_{\mathbb{R}}\mathbb{B}_{iH}=4$.

**Role.** The subspace is not a subalgebra: the product of two elements of $i\mathbb{B}_{H}$ lies in $\mathbb{B}_{H}$, since $(i\tilde h_1)(i\tilde h_2)=-\tilde h_1\tilde h_2\in\mathbb{B}_{H}$. It is not closed under the commutator either; the commutator of two anti-quaternion elements lies in $\mathbb{B}_{H}$. It is stable under multiplication by $\mathbb{B}_{H}$ on either side, because $i$ is central: $\tilde h(i\tilde k)=i(\tilde h\tilde k)$ and $(i\tilde k)\tilde h=i(\tilde k\tilde h)$. It is the anti-fixed space of coefficient conjugation.

## The Four Coordinate Blocks

The four real coordinate blocks are

$$
A_1=\mathbb{R}e_t,\qquad A_2=\mathbb{R}(ie_t),\qquad
B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\},\qquad
B_2=\operatorname{span}_{\mathbb{R}}\{i\vec e_x,i\vec e_y,i\vec e_z\}.
$$

The quaternion subspaces are the two block sums

$$
\mathbb{B}_{H}=A_1\oplus B_1,\qquad
\mathbb{B}_{iH}=A_2\oplus B_2.
$$

They share no block, so their intersection is $\{0\}$ and their sum is the whole algebra of real dimension $8$. The block description fixes the intersections with the other four remarkable subspaces:

$$
\begin{aligned}
\mathbb{B}_{H}\cap\mathbb{B}_{C}&=A_1, &
\mathbb{B}_{H}\cap\mathbb{B}_{V}&=B_1, &
\mathbb{B}_{H}\cap\mathbb{B}_{\Psi}&=A_1, &
\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}&=B_1,\\
\mathbb{B}_{iH}\cap\mathbb{B}_{C}&=A_2, &
\mathbb{B}_{iH}\cap\mathbb{B}_{V}&=B_2, &
\mathbb{B}_{iH}\cap\mathbb{B}_{\Psi}&=B_2, &
\mathbb{B}_{iH}\cap\mathbb{B}_{\Phi}&=A_2 .
\end{aligned}
$$

Thus the quaternion subspace meets the centre and the Hermitian subspace in the real line $A_1$, and the vector and anti-Hermitian subspaces in the real vector triple $B_1$. The anti-quaternion subspace meets the centre and anti-Hermitian subspace in the imaginary line $A_2$, and the vector and Hermitian subspaces in the imaginary vector triple $B_2$.

| | $\mathbb{B}_{C}$ | $\mathbb{B}_{V}$ | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ | $\mathbb{B}_{\Psi}$ | $\mathbb{B}_{\Phi}$ |
|---|---|---|---|---|---|---|
| $\mathbb{B}_{H}\cap\cdot$ | $1$ | $3$ | $4$ | $0$ | $1$ | $3$ |
| $\mathbb{B}_{H}+\cdot$ | $5$ | $7$ | $4$ | $8$ | $7$ | $5$ |
| $\mathbb{B}_{iH}\cap\cdot$ | $1$ | $3$ | $0$ | $4$ | $3$ | $1$ |
| $\mathbb{B}_{iH}+\cdot$ | $5$ | $7$ | $8$ | $4$ | $5$ | $7$ |

## The Complementary Decomposition

Every biquaternion decomposes uniquely as a quaternion plus an anti-quaternion part:

$$
\tilde Q=\tilde Q_r+\tilde Q_{iH},\qquad
\tilde Q_r\in\mathbb{B}_{H},\quad \tilde Q_{iH}\in\mathbb{B}_{iH},
$$

with the real-linear projections

$$
\tilde Q_r=\frac12\left(\tilde Q+\bar{\tilde Q}\right),\qquad
\tilde Q_{iH}=\frac12\left(\tilde Q-\bar{\tilde Q}\right).
$$

The coefficient conjugation fixes $\tilde Q_r$ and negates $\tilde Q_{iH}$. The intersection is $\{0\}$ (an element fixed and negated by the same involution is zero), and the two real dimensions $4+4=8$ show that the sum is all of $\mathbb{B}$. This is the **quaternion decomposition**

$$
\boxed{\;\mathbb{B}=\mathbb{B}_{H}\oplus\mathbb{B}_{iH}\;}.
$$

Equivalently, every biquaternion is written uniquely as

$$
\tilde Q=\tilde Q_r+i\tilde Q_i,\qquad \tilde Q_r,\tilde Q_i\in\mathbb{B}_{H},
$$

where both $\tilde Q_r$ and $\tilde Q_i$ are ordinary quaternions (real coefficients). The second quaternion is obtained from

$$
\tilde Q_i=\frac{1}{2i}\left(\tilde Q-\bar{\tilde Q}\right),
\qquad \tilde Q_{iH}=i\tilde Q_i .
$$

The two components are the real and imaginary parts of the complexification $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$: $\tilde Q_r$ is the real part and $\tilde Q_{iH}$ the imaginary part. The decomposition is a real vector-space decomposition, not an algebra decomposition in which both summands are subalgebras; only $\mathbb{B}_{H}$ is a subalgebra.

The complex structure $J(\tilde Q)=i\tilde Q$ exchanges the two summands:

$$
J(\mathbb{B}_{H})=\mathbb{B}_{iH},\qquad J(\mathbb{B}_{iH})=\mathbb{B}_{H}.
$$

The four conjugations preserve both summands; the coefficient conjugation fixes $\mathbb{B}_{H}$ pointwise and negates $\mathbb{B}_{iH}$, while the natural conjugation, the star and the reversal act with mixed signs shown below.

## The Involutions as Sign Patterns

The table gives the multiplicity of $-1$ for each conjugation on each of the two spaces, as a fraction of the real dimension.

| conjugation | $\mathbb{B}_{H}$ | $\mathbb{B}_{iH}$ |
|---|---|---|
| ${}^{\natural}$ | $3$ of $4$ | $3$ of $4$ |
| $\bar{\cdot}$ | $0$ of $4$ | $4$ of $4$ |
| ${}^{*}$ | $3$ of $4$ | $1$ of $4$ |
| $\flat$ | $1$ of $4$ | $3$ of $4$ |

The coefficient conjugation fixes the whole quaternion subspace and negates the whole anti-quaternion subspace. On $\mathbb{B}_{H}$ the natural conjugation and the star negate the three vector directions and fix the scalar line; on $\mathbb{B}_{iH}$ the natural conjugation negates the three imaginary vector directions and fixes the imaginary scalar line. The star negates the imaginary scalar line of $\mathbb{B}_{iH}$ and fixes its three imaginary vector directions. The reversal reverses the signs of the star.

## Matrix Representations

The three representations are the axis-free $M_4(\mathbb{C})$ representation, the $M_2(\mathbb{C})$ Pauli representation and the $4\times4$ $M_4(\mathbb{C})$ Pauli representation. In each one the quaternion subspace and the anti-quaternion subspace become two four-real-dimensional matrix sets, and the trace, determinant, characteristic polynomial, eigenvalues and rank are recorded for both.

### $M_4(\mathbb{C})$ Axis-Free Representation

Let $M=L_{\mathrm{axf}}(\tilde Q)$. For the quaternion subspace
$\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$ with $q_\mu\in\mathbb{R}$,

$$
M=
\begin{pmatrix}
q_t&-q_x&-q_y&-q_z\\
q_x&q_t&-q_z&q_y\\
q_y&q_z&q_t&-q_x\\
q_z&-q_y&q_x&q_t
\end{pmatrix},
$$

so $M=\bar M$ entrywise: the matrix has real entries. Its invariants are

$$
\operatorname{Tr}M=4q_t,\qquad
\det\mathsf M_2(\tilde Q)=q_t^2+q_x^2+q_y^2+q_z^2,\qquad
\det M=\bigl(q_t^2+q_x^2+q_y^2+q_z^2\bigr)^2,
$$

$$
\chi_M(X)=\det(X\mathrm I_4-M)
=\bigl((X-q_t)^2+q_x^2+q_y^2+q_z^2\bigr)^2 ,
$$

so the eigenvalues are $q_t+i|\vec q|$ and $q_t-i|\vec q|$, each with multiplicity two, where $|\vec q|^2=q_x^2+q_y^2+q_z^2$. The rank is $4$ for every nonzero element and $0$ at the origin, since $q_t^2+|\vec q|^2>0$ unless all coordinates vanish.

For the anti-quaternion subspace
$\tilde Q=i(q'_te_t+q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z)$,

$$
M=i
\begin{pmatrix}
q'_t&-q'_x&-q'_y&-q'_z\\
q'_x&q'_t&-q'_z&q'_y\\
q'_y&q'_z&q'_t&-q'_x\\
q'_z&-q'_y&q'_x&q'_t
\end{pmatrix},
$$

so $M=-\bar M$ entrywise: the matrix is purely imaginary. Its invariants are

$$
\operatorname{Tr}M=4iq'_t,\qquad
\det\mathsf M_2(\tilde Q)=-\bigl(q_t'^2+q_x'^2+q_y'^2+q_z'^2\bigr),\qquad
\det M=\bigl(q_t'^2+q_x'^2+q_y'^2+q_z'^2\bigr)^2,
$$

$$
\chi_M(X)=\det(X\mathrm I_4-M)
=\bigl((X-iq'_t)^2-(q_x'^2+q_y'^2+q_z'^2)\bigr)^2 ,
$$

so the eigenvalues are $iq'_t+|\vec q'|$ and $iq'_t-|\vec q'|$, each with multiplicity two. The rank is $4$ for every nonzero element and $0$ at the origin.

The right matrices satisfy the same conditions, $R=\bar R$ for the quaternion subspace and $R=-\bar R$ for the anti-quaternion subspace, and have the same trace, determinant, characteristic polynomial, eigenvalues and rank as the left matrices. The conditions $M=\bar M$ and $M=-\bar M$ select the correct spaces only inside the image $\mathbb{B}_L$ (respectively $\mathbb{B}_R$ for the right matrix), because the ambient $M_4(\mathbb{C})$ has far larger real and purely imaginary subspaces.

### $M_2(\mathbb{C})$ Pauli Representation

In the compressed model the matrix is $A=\mathsf M_2(\tilde Q)$ itself, so the two subspaces are the two block shapes displayed below:

$$
\mathbb{B}_{H}\longleftrightarrow
\left\{\begin{pmatrix}a&b\\-\bar b&\bar a\end{pmatrix}:a,b\in\mathbb{C}\right\},
\qquad
\mathbb{B}_{iH}\longleftrightarrow
\left\{\begin{pmatrix}a&b\\\bar b&-\bar a\end{pmatrix}:a,b\in\mathbb{C}\right\}.
$$

Here the image is all of $M_2(\mathbb{C})$, so the conditions are exact on the entire matrix algebra. The traces are $2q_t$ and $2iq'_t$, the determinants are $q_t^2+q_x^2+q_y^2+q_z^2$ and $-(q_t'^2+q_x'^2+q_y'^2+q_z'^2)$, the characteristic polynomials are $(X-q_t)^2+|\vec q|^2$ and $(X-iq'_t)^2-|\vec q'|^2$, and the eigenvalues are $q_t\pm i|\vec q|$ and $iq'_t\pm|\vec q'|$. The rank of the block is $2$ for every nonzero element. The right matrix $A^{\mathsf T}$ remains in the same shape.

The real bases in this model are

$$
\mathbb{B}_{H}:\quad \mathrm I_2,\ -i\sigma_1,\ -i\sigma_2,\ -i\sigma_3,
\qquad
\mathbb{B}_{iH}:\quad i\mathrm I_2,\ \sigma_1,\ \sigma_2,\ \sigma_3,
$$

where $\sigma_1,\sigma_2,\sigma_3$ are the Pauli matrices; the anti-quaternion blocks are $i$ times the quaternion blocks, as the correspondences $\mathbb{B}_{iH}=i\mathbb{B}_{H}$ require.

### $M_4(\mathbb{C})$ Pauli Representation

Let $M=L_{\mathrm{pau}}(\tilde Q)=\mathrm I_2\otimes A$ with $A=\mathsf M_2(\tilde Q)$. The quaternion and anti-quaternion elements give the two block shapes

$$
A_{H}=
\begin{pmatrix}
a&b\\
-\bar b&\bar a
\end{pmatrix},
\qquad
A_{iH}=
\begin{pmatrix}
a&b\\
\bar b&-\bar a
\end{pmatrix},
$$

with complex parameters $a,b$. For the quaternion subspace, with $\tilde Q=q_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$,

$$
A_{H}=
\begin{pmatrix}
q_t-iq_z&-iq_x-q_y\\
-iq_x+q_y&q_t+iq_z
\end{pmatrix},
\qquad a=q_t-iq_z,\quad b=-iq_x-q_y .
$$

The block has trace $2q_t$, determinant $q_t^2+q_x^2+q_y^2+q_z^2$, characteristic polynomial

$$
\chi_{A_H}(X)=(X-q_t)^2+q_x^2+q_y^2+q_z^2,
$$

and eigenvalues $q_t\pm i|\vec q|$. The full matrix $M=\mathrm I_2\otimes A_H$ has trace $4q_t$, determinant $(q_t^2+|\vec q|^2)^2$, characteristic polynomial $\chi_{A_H}(X)^2$, and the eigenvalues $q_t\pm i|\vec q|$ each twice.

For the anti-quaternion subspace, with $\tilde Q=i(q'_te_t+q'_x\vec e_x+q'_y\vec e_y+q'_z\vec e_z)$,

$$
A_{iH}=
\begin{pmatrix}
q'_z+iq'_t&q'_x-iq'_y\\
q'_x+iq'_y&-q'_z+iq'_t
\end{pmatrix},
\qquad a=q'_z+iq'_t,\quad b=q'_x-iq'_y .
$$

The block has trace $2iq'_t$, determinant $-(q_t'^2+q_x'^2+q_y'^2+q_z'^2)$, characteristic polynomial

$$
\chi_{A_{iH}}(X)=(X-iq'_t)^2-(q_x'^2+q_y'^2+q_z'^2),
$$

and eigenvalues $iq'_t\pm|\vec q'|$. The full matrix $M=\mathrm I_2\otimes A_{iH}$ has trace $4iq'_t$, determinant $(q_t'^2+|\vec q'|^2)^2$, characteristic polynomial $\chi_{A_{iH}}(X)^2$, and the eigenvalues $iq'_t\pm|\vec q'|$ each twice.

In both cases the rank of the block is $2$ for every nonzero element, and the rank of the full matrix is $4$ for every nonzero element. The right matrix is $A^{\mathsf T}\otimes\mathrm I_2$; the two shapes are stable under transpose, since
$A_H(a,b)^{\mathsf T}=A_H(a,-\bar b)$ and $A_{iH}(a,b)^{\mathsf T}=A_{iH}(a,\bar b)$, so the right matrix has the same invariants. The condition on the ambient $M_4(\mathbb{C})$ is exact only inside the image $\mathbb{B}_R$, as in the axis-free frame.


| representation | quaternion condition | anti-quaternion condition | trace | determinant | eigenvalues |
|---|---|---|---|---|---|
| $M_4(\mathbb{C})$ axis-free, $M$ | $M=\bar M$ | $M=-\bar M$ | $4q_t$ / $4iq'_t$ | $(q_t^2+\|\vec q\|^2)^2$ / $(q_t'^2+\|\vec q'\|^2)^2$ | $q_t\pm i\|\vec q\|$ / $iq'_t\pm\|\vec q'\|$, twice |
| $M_2(\mathbb{C})$ Pauli, $A$ | $A=A_H(a,b)$ | $A=A_{iH}(a,b)$ | $2q_t$ / $2iq'_t$ | $q_t^2+\|\vec q\|^2$ / $-(q_t'^2+\|\vec q'\|^2)$ | $q_t\pm i\|\vec q\|$ / $iq'_t\pm\|\vec q'\|$ |
| $M_4(\mathbb{C})$ Pauli, block $A$ | $A=A_H(a,b)$ | $A=A_{iH}(a,b)$ | $2q_t$ / $2iq'_t$ | $q_t^2+\|\vec q\|^2$ / $-(q_t'^2+\|\vec q'\|^2)$ | $q_t\pm i\|\vec q\|$ / $iq'_t\pm\|\vec q'\|$ |

The names **real** and **imaginary** refer to the coefficients in the algebra, not to the entries of the matrix: in the Pauli $M_2(\mathbb{C})$ block for $i\vec e_x$, one has $q'_x=1$ and $A_{iH}=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, which is a real matrix even though the element is anti-quaternion.

## Closure and Worked Examples

**Closure.** The quaternion subspace is a division subalgebra of $\mathbb{B}$, non-commutative, isomorphic to $\mathbb{H}$. The anti-quaternion subspace is not a subalgebra and is not closed under the commutator: the product and the commutator of two anti-quaternion elements lie in $\mathbb{B}_{H}$. It is stable under multiplication by $\mathbb{B}_{H}$ on both sides. Multiplication by $i$ exchanges the two subspaces, and all four conjugations preserve each.

**Worked example.** For $\tilde Q=(2+i)e_t+3\vec e_x+i\vec e_y-4\vec e_z$ the quaternion decomposition is

$$
\tilde Q_r=2e_t+3\vec e_x-4\vec e_z\in\mathbb{B}_{H},
\qquad
\tilde Q_{iH}=ie_t+i\vec e_y\in\mathbb{B}_{iH},
$$

and $\tilde Q=\tilde Q_r+\tilde Q_{iH}$. Equivalently, $\tilde Q=\tilde Q_r+i\tilde Q_i$ with $\tilde Q_i=e_t+\vec e_y\in\mathbb{B}_{H}$.

**An intersection of dimension three.** The quaternion subspace meets the anti-Hermitian subspace in the real pure quaternions:
$\mathbb{B}_{H}\cap\mathbb{B}_{\Phi}=B_1=\operatorname{span}_{\mathbb{R}}\{\vec e_x,\vec e_y,\vec e_z\}$, the real vector triple. In the opposite direction the anti-quaternion subspace meets the Hermitian subspace in the imaginary vector triple $B_2$.

## Summary

The quaternion subspace $\mathbb{B}_{H}$ is the fixed space of coefficient conjugation: it is the real quaternion algebra with real basis $e_t,\vec e_x,\vec e_y,\vec e_z$, real dimension $4$, a non-commutative division subalgebra. The anti-quaternion subspace $\mathbb{B}_{iH}$ is its anti-fixed space: it is $i\mathbb{B}_{H}$ with real basis $ie_t,i\vec e_x,i\vec e_y,i\vec e_z$, real dimension $4$, not a subalgebra, stable under multiplication by $\mathbb{B}_{H}$ on either side. Together they give the complementary quaternion decomposition $\mathbb{B}=\mathbb{B}_{H}\oplus\mathbb{B}_{iH}$ of real dimensions $4+4$, with projections $\tilde Q_r=\tfrac12(\tilde Q+\bar{\tilde Q})$ and $\tilde Q_{iH}=\tfrac12(\tilde Q-\bar{\tilde Q})$, equivalently $\tilde Q=\tilde Q_r+i\tilde Q_i$. In the axis-free $M_4(\mathbb{C})$ matrix representation the conditions are $M=\bar M$ and $M=-\bar M$; in the compressed $M_2(\mathbb{C})$ representation they are the two block shapes; and in the Pauli $M_4(\mathbb{C})$ representation $M=\mathrm I_2\otimes A$ with the same two block shapes. The complex structure $J$ exchanges the two subspaces, while the four conjugations preserve both.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $e_t,\vec e_x,\vec e_y,\vec e_z$ | the basis, with $e_t$ the unit and $\vec e_k^2=-e_t$ |
| $i$ | the central imaginary unit |
| $\tilde Q=Q_te_t+\vec Q$ | a general biquaternion |
| $Q_\mu=q_\mu+iq'_\mu$ | the complex coordinates |
| ${}^{\natural},\bar{\cdot},{}^{*},\flat$ | quaternion, coefficient, Hermitian conjugations and reversal |
| $\mathbb{B}_{H}$ | the quaternion subspace, fixed space of $\bar{\cdot}$; basis $e_t,\vec e_x,\vec e_y,\vec e_z$ |
| $\mathbb{B}_{iH}=i\mathbb{B}_{H}$ | the anti-quaternion subspace, anti-fixed space of $\bar{\cdot}$; basis $ie_t,i\vec e_x,i\vec e_y,i\vec e_z$ |
| $\tilde Q_r,\tilde Q_{iH}$ | quaternion and anti-quaternion components, $\tilde Q_r=\tfrac12(\tilde Q+\bar{\tilde Q})$, $\tilde Q_{iH}=\tfrac12(\tilde Q-\bar{\tilde Q})$ |
| $\tilde Q=\tilde Q_r+i\tilde Q_i$ | the complexification form, $\tilde Q_i=\tfrac{1}{2i}(\tilde Q-\bar{\tilde Q})\in\mathbb{B}_{H}$ |
| $A_1,A_2,B_1,B_2$ | the scalar blocks $\mathbb{R}e_t,\mathbb{R}(ie_t)$ and the vector blocks $\mathbb{R}\{\vec e_x,\vec e_y,\vec e_z\},\mathbb{R}\{i\vec e_x,i\vec e_y,i\vec e_z\}$ |
| $J(\tilde Q)=i\tilde Q$ | the complex structure exchanging $\mathbb{B}_{H}$ and $\mathbb{B}_{iH}$ |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html), for the Hermitian pair and its decomposition
- [The Centre Subspace and the Vector Subspace](the-centre-subspace-and-the-vector-subspace.html), for the centre–vector pair and its decomposition
- [The Element, the Coordinates and the Conjugations in the Biquaternion Algebra](the-element-the-coordinates-and-the-conjugations-in-the-biquaternion-algebra.html), for the definitions of the conjugations
- [The Group of Involutions of the Biquaternion Algebra](the-group-of-involutions-of-the-biquaternion-algebra.html), for the group generated by the conjugations
- [The Biquaternion Algebra](introduction-to-the-algebra-of-biquaternions.html), for the algebra and its basis
- [Remarkable Subspaces and the Four General Products, Forms and Norms](remarkable-subspaces-and-the-four-general-products-forms-and-norms.html), for the algebraic products on the subspaces
- [$M_4(\mathbb{C})$ Axis-Free Representation](m4c-axis-free-representation.html), for the axis-free matrices
- [$M_2(\mathbb{C})$ Pauli Representation](m2c-pauli-representation.html), for the compressed matrices
- [$M_4(\mathbb{C})$ Pauli Representation](m4c-pauli-representation.html), for the $4\times4$ Pauli matrices
