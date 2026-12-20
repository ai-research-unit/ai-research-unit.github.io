# __The Tensor Square of $\mathbb{C}^{3}$__

## Introduction

This article treats the tensor square of the complex three-dimensional space: the space $\mathbb{C}^{3}\otimes_{\mathbb{C}}\mathbb{C}^{3}$ of complex dimension $9$, its decomposition into the symmetric square and the exterior square of dimensions $6$ and $3$, the swap operator, the induced action of $\mathrm{GL}_{3}(\mathbb{C})$, the symmetric pairing induced by the standard bilinear form, and the Veronese embedding.

The space and the basis are *The Complex Three-Dimensional Space*; the exterior square is related to *The Exterior Algebra and the Cross Product on $\mathbb{C}^{3}$*; the projective space is *The Complex Projective Space $\mathbb{CP}^{2}$*. The general theory of tensor products is *The Tensor Product* and *The Symmetric and Exterior Powers*.

**The dimensions are the first data.** The tensor square has complex dimension $3\cdot3=9$. The symmetric square $\operatorname{Sym}^{2}(\mathbb{C}^{3})$ has dimension $\binom{3+1}{2}=6$ and the exterior square $\Lambda^{2}(\mathbb{C}^{3})$ has dimension $\binom{3}{2}=3$, so $9=6+3$. The Veronese map sends a line $[Q]\in\mathbb{CP}^{2}$ to the line $[Q\otimes Q]$ in $\mathbb{P}(\operatorname{Sym}^{2}\mathbb{C}^{3})=\mathbb{CP}^{5}$.

## The Tensor Square

**The tensor square is the complex span of the nine products $e_i\otimes e_j$, with the relations making it bilinear in the two factors.**

**Definition.** The **tensor square** is the complex vector space $V\otimes_{\mathbb{C}}V$, where $V=\mathbb{C}^{3}$, spanned by the symbols $Q\otimes R$ subject to
$$
(\lambda Q_1+\mu Q_2)\otimes R=\lambda(Q_1\otimes R)+\mu(Q_2\otimes R),\qquad Q\otimes(\lambda R_1+\mu R_2)=\lambda(Q\otimes R_1)+\mu(Q\otimes R_2).
$$

**Proposition (the basis and the dimension).** The nine tensors $e_i\otimes e_j$, $1\le i,j\le3$, form a complex basis of $V\otimes V$; hence $\dim_{\mathbb{C}}(V\otimes V)=9$. Every tensor is uniquely
$$
T=\sum_{i,j=1}^{3}T_{ij}\,e_i\otimes e_j,\qquad T_{ij}\in\mathbb{C}.
$$

*Proof.* By bilinearity every $Q\otimes R=(\sum_iQ_ie_i)\otimes(\sum_jR_je_j)=\sum_{i,j}Q_iR_je_i\otimes e_j$, so the nine symbols span. They are independent by the universal property of the tensor product: a linear functional vanishing on all $e_i\otimes e_j$ vanishes on every $Q\otimes R$, hence on the whole space.

**Remark (the tensor square is not the exterior square).** The tensor square is symmetric under the exchange of factors only after imposing a projection; the antisymmetric tensors form a proper subspace $\Lambda^{2}$ of dimension $3$, and the symmetric tensors a subspace $\operatorname{Sym}^{2}$ of dimension $6$.

## The Swap Operator and the Two Summands

**The exchange $\tau(Q\otimes R)=R\otimes Q$ is an involution with eigenspaces $\operatorname{Sym}^{2}$ of dimension $6$ (eigenvalue $+1$) and $\Lambda^{2}$ of dimension $3$ (eigenvalue $-1$).**

**Definition.** The **swap operator** $\tau:V\otimes V\to V\otimes V$ is the unique linear map with
$$
\tau(Q\otimes R)=R\otimes Q.
$$
It satisfies $\tau^2=I$. The **symmetric square** and the **exterior square** are the eigenspaces
$$
\operatorname{Sym}^{2}(V)=\{T:\tau T=T\},\qquad \Lambda^{2}(V)=\{T:\tau T=-T\}.
$$

**Theorem (the decomposition).** The swap is diagonalisable with eigenvalues $+1$ and $-1$, and
$$
V\otimes V=\operatorname{Sym}^{2}(V)\oplus\Lambda^{2}(V),\qquad 9=6+3,
$$
with projections
$$
P_{+}=\tfrac12(I+\tau),\qquad P_{-}=\tfrac12(I-\tau).
$$

*Proof.* The minimal polynomial $t^2-1$ has the distinct roots $\pm1$, so $\tau$ is diagonalisable and the projections $\tfrac12(I\pm\tau)$ split the space into the two eigenspaces. In the basis $e_i\otimes e_j$, the eigenvectors are $e_i\otimes e_i$ and $e_i\otimes e_j+e_j\otimes e_i$ ($i<j$), six in number, and $e_i\otimes e_j-e_j\otimes e_i$ ($i<j$), three in number.

**Proposition (the symmetric square).** The symmetric square has basis
$$
e_i\otimes e_i\ (1\le i\le3),\qquad e_i\otimes e_j+e_j\otimes e_i\ (1\le i<j\le3),
$$
hence dimension $3+3=6$. It is identified with the homogeneous polynomials of degree $2$ in the three coordinates by $e_i\otimes e_j+e_j\otimes e_i\mapsto2Z_iZ_j$ and $e_i\otimes e_i\mapsto Z_i^2$.

*Proof.* The listed vectors are invariant under $\tau$ and independent, and every invariant tensor is a combination of them. The polynomial correspondence preserves the dimension and the multiplication of variables.

**Proposition (the exterior square).** The exterior square has basis
$$
e_i\wedge e_j=e_i\otimes e_j-e_j\otimes e_i,\qquad 1\le i<j\le3,
$$
and dimension $\binom{3}{2}=3$. Under the volume form it is identified with $(\mathbb{C}^{3})^{*}$, and through the standard bilinear form with $\mathbb{C}^{3}$.

*Proof.* The vectors $e_i\wedge e_j$ are anti-invariant, independent, and span the $-1$ eigenspace. The identification by the volume form is the Hodge star of *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*.

## The Induced Action of $\mathrm{GL}_{3}(\mathbb{C})$

**An invertible operator $A$ acts on the tensor square by $A\cdot(Q\otimes R)=AQ\otimes AR$; the action preserves the two summands and has determinant $(\det A)^6$ on the whole space.**

**Definition.** For $A\in\mathrm{GL}_{3}(\mathbb{C})$, the **tensor-square action** is
$$
A\otimes A:V\otimes V\longrightarrow V\otimes V,\qquad (A\otimes A)(Q\otimes R)=AQ\otimes AR,
$$
extended linearly. It is a group homomorphism $\mathrm{GL}_{3}(\mathbb{C})\to\mathrm{GL}(V\otimes V)$.

**Proposition (the two summands are invariant).** The action commutes with the swap, hence preserves $\operatorname{Sym}^{2}$ and $\Lambda^{2}$; on the basis $e_i\otimes e_j$ its matrix is the Kronecker product $A\otimes A$, of size $9\times9$. The determinants on the summands are
$$
\det(A|_{\operatorname{Sym}^{2}})=(\det A)^{4},\qquad \det(A|_{\Lambda^{2}})=(\det A)^{2},
$$
and $\det(A\otimes A)=(\det A)^{6}$ on the whole tensor square.

*Proof.* Since $\tau(A\otimes A)(Q\otimes R)=AR\otimes AQ=(A\otimes A)\tau(Q\otimes R)$, the action commutes with $\tau$. The eigenvalues of $A\otimes A$ are the products $\lambda_i\lambda_j$ with $1\le i,j\le3$. In the symmetric square the products are $\lambda_i^2$ (three) and $\lambda_i\lambda_j$ with $i<j$ (three), giving
$$
\lambda_1^2\lambda_2^2\lambda_3^2\cdot\lambda_1\lambda_2\lambda_1\lambda_3\lambda_2\lambda_3=\lambda_1^4\lambda_2^4\lambda_3^4=(\det A)^4;
$$
in the exterior square the eigenvalues are $\lambda_i\lambda_j$ with $i<j$, whose product is $(\det A)^2$; and the product over all nine products is $(\det A)^6$.

**Remark (the representation on $\Lambda^{2}$).** The exterior square is three-dimensional and carries the representation $A\mapsto\Lambda^{2}A$; under the identification $\Lambda^{2}V\cong V^{*}$ it is the contragredient representation $(\det A)A^{-\mathsf T}$. In particular $\Lambda^{2}A$ has determinant $(\det A)^2$, and the two representations $\Lambda^{2}V$ and $V^{*}$ are equivalent.

## The Symmetric Pairing

**The standard bilinear form $B$ induces a nondegenerate symmetric pairing on the tensor square, and the two summands are orthogonal for it.**

**Definition.** Let $B(Q,R)=\sum_j Q_jR_j$ be the standard symmetric bilinear form on $V$. The **induced pairing** on $V\otimes V$ is
$$
B_{2}(Q_1\otimes Q_2,R_1\otimes R_2)=B(Q_1,R_1)B(Q_2,R_2),
$$
extended bilinearly. It is symmetric, nondegenerate, with matrix $I_9$ in the basis $e_i\otimes e_j$.

**Proposition (the pairings on the summands).** The pairing $B_2$ restricts to a nondegenerate symmetric form on $\operatorname{Sym}^{2}(V)$ and to a nondegenerate symmetric form on $\Lambda^{2}(V)$; the two summands are orthogonal for $B_2$. In the basis $e_i\wedge e_j$ ($i<j$) the restriction to $\Lambda^{2}(V)$ has the identity matrix of size $3$.

*Proof.* The swap $\tau$ is $B_2$-self-adjoint, because $B_2(\tau T,\tau S)=B_2(T,S)$; hence the $+1$ and $-1$ eigenspaces are orthogonal. The restriction to the $+1$ eigenspace is nondegenerate because its $B_2$-orthogonal complement is $\Lambda^{2}$, which is complementary. On the exterior basis, $B_2(e_i\wedge e_j,e_k\wedge e_l)=2(\delta_{ik}\delta_{jl}-\delta_{il}\delta_{jk})$, which is the identity matrix in the basis of the three increasing pairs.

**Remark (the volume form).** The exterior square has dimension $3$; the alternating $3$-form on $\mathbb{C}^{3}$ with $\Omega(e_x,e_y,e_z)=1$ is the volume form, and through the exterior algebra it pairs $\Lambda^{1}$ with $\Lambda^{2}$ to the top degree $\Lambda^{3}$. An alternating $2$-form on the three-dimensional space $\Lambda^{2}V$ is necessarily degenerate, so the nondegenerate form carried by $\Lambda^{2}V$ is the symmetric one displayed above.

## The Veronese Embedding

**The symmetric square gives the Veronese map $\nu_{2}:\mathbb{CP}^{2}\to\mathbb{CP}^{5}$, $[Q]\mapsto[Q\otimes Q]$, whose image is a smooth surface of degree $4$.**

**Definition.** The **Veronese map** is
$$
\nu_{2}:\mathbb{CP}^{2}\longrightarrow\mathbb{P}(\operatorname{Sym}^{2}\mathbb{C}^{3})=\mathbb{CP}^{5},\qquad [Q_1:Q_2:Q_3]\longmapsto[Q_1^2:Q_1Q_2:Q_1Q_3:Q_2^2:Q_2Q_3:Q_3^2].
$$

**Proposition (well defined and injective).** The map $\nu_2$ is well defined and injective; its image is the closed surface defined by the vanishing of all $2\times2$ minors of the symmetric matrix
$$
\begin{pmatrix}Z_{11}&Z_{12}&Z_{13}\\ Z_{12}&Z_{22}&Z_{23}\\ Z_{13}&Z_{23}&Z_{33}\end{pmatrix},
$$
among them $Z_{12}^2-Z_{11}Z_{22}=0$, $Z_{13}^2-Z_{11}Z_{33}=0$ and $Z_{23}^2-Z_{22}Z_{33}=0$.

*Proof.* Scaling $Q$ by $\lambda$ scales all six products by $\lambda^2$, so the map is well defined on lines. If $Q\otimes Q$ and $R\otimes R$ are proportional, then the symmetric matrices $QQ^{\mathsf T}$ and $RR^{\mathsf T}$ are proportional; a rank-one symmetric matrix determines its image line, hence $[Q]=[R]$. The vanishing of all $2\times2$ minors expresses that this symmetric matrix has rank at most one, and the rank-one matrices are exactly those proportional to $QQ^{\mathsf T}$.

**Remark (the degree and the Veronese surface).** The image is the Veronese surface of degree $4$; the hyperplane bundle on $\mathbb{CP}^{5}$ pulls back to $\mathcal{O}_{\mathbb{CP}^{2}}(2)$. The image contains no lines, and every smooth conic of $\mathbb{CP}^{2}$ is a hyperplane section of the Veronese surface.

## Summary

- $V\otimes V$ has complex dimension $9$ with basis $e_i\otimes e_j$, and decomposes as $\operatorname{Sym}^{2}\oplus\Lambda^{2}$ of dimensions $6+3$.
- The swap $\tau$ has eigenspaces of dimensions $6$ and $3$; $\Lambda^{2}V\cong V^{*}\cong V$ through the volume form and $B$.
- $A\in\mathrm{GL}_{3}(\mathbb{C})$ acts by $A\otimes A$, preserves the two summands, and has determinants $(\det A)^4$ and $(\det A)^2$ on them.
- The standard $B$ induces a nondegenerate symmetric pairing $B_2$ on the tensor square, restricting nondegenerately to both summands and making them orthogonal.
- The Veronese map $\nu_2:\mathbb{CP}^{2}\to\mathbb{CP}^{5}$ is injective with image the Veronese surface of degree $4$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $V\otimes V$ | the tensor square, $\mathbb{C}^{9}$ |
| $\tau(Q\otimes R)=R\otimes Q$ | the swap operator |
| $\operatorname{Sym}^{2}(V),\Lambda^{2}(V)$ | the eigenspaces of $\tau$ of dimensions $6$ and $3$ |
| $B_2$ | the induced symmetric pairing on $V\otimes V$ |
| $\nu_2:\mathbb{CP}^{2}\to\mathbb{CP}^{5}$ | the Veronese embedding |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Exterior Algebra and the Cross Product on $\mathbb{C}^{3}$](the-exterior-algebra-and-the-cross-product-on-c3.html), for the exterior algebra.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the projective plane.
