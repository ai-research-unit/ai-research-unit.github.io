# __The Classical Groups of $\mathbb{C}^{3}$__

## Introduction

This article treats the classical groups attached to the complex three-dimensional space: the general linear group $\mathrm{GL}_{3}(\mathbb{C})$, the special linear group $\mathrm{SL}_{3}(\mathbb{C})$, the unitary and special unitary groups $\mathrm{U}(3)$ and $\mathrm{SU}(3)$ of the standard Hermitian form, and the complex orthogonal and special orthogonal groups $\mathrm{O}_{3}(\mathbb{C})$ and $\mathrm{SO}_{3}(\mathbb{C})$ of the standard symmetric bilinear form. The article records their defining equations, dimensions, inclusions and basic homogeneous spaces, and explains why no symplectic group occurs in dimension three.

The space and the basis are *The Complex Three-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$* and *The Sesquilinear Forms on $\mathbb{C}^{3}$*; the operators are *The Endomorphisms of $\mathbb{C}^{3}$*; the spectral theorem is *The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$*; the projective plane is *The Complex Projective Space $\mathbb{CP}^{2}$*. The general theory is *The Classical Groups*.

**The dimensions are the first data.** Over $\mathbb{C}$, the complex dimensions are $9$ for $\mathrm{GL}_{3}$, $8$ for $\mathrm{SL}_{3}$, and $3$ for $\mathrm{O}_{3}(\mathbb{C})$ and $\mathrm{SO}_{3}(\mathbb{C})$. Over $\mathbb{R}$, $\mathrm{U}(3)$ has real dimension $9$, $\mathrm{SU}(3)$ has real dimension $8$, and the complex orthogonal groups have real dimension $6$. No symplectic group occurs because a nondegenerate alternating form requires even dimension.

## The General and Special Linear Groups

**$\mathrm{GL}_{3}(\mathbb{C})$ is the group of invertible operators; $\mathrm{SL}_{3}(\mathbb{C})$ is the kernel of the determinant and is the commutator subgroup.**

**Definition.** The **general linear group** is
$$
\mathrm{GL}_{3}(\mathbb{C})=\{A\in\mathsf{M}_3(\mathbb{C}):\det A\neq0\},
$$
and the **special linear group** is
$$
\mathrm{SL}_{3}(\mathbb{C})=\{A\in\mathsf{M}_3(\mathbb{C}):\det A=1\}.
$$

**Proposition (dimensions and inclusions).** $\mathrm{GL}_{3}(\mathbb{C})$ is an open dense subset of the complex vector space $\mathsf{M}_3(\mathbb{C})$, of complex dimension $9$ and real dimension $18$. The determinant $\det:\mathrm{GL}_{3}(\mathbb{C})\to\mathbb{C}^{*}$ is surjective with kernel $\mathrm{SL}_{3}(\mathbb{C})$, which has complex dimension $8$ and real dimension $16$; $\mathrm{SL}_{3}(\mathbb{C})$ is the commutator subgroup of $\mathrm{GL}_{3}(\mathbb{C})$.

*Proof.* The condition $\det A\neq0$ cuts out the complement of the zero set of a polynomial, so $\mathrm{GL}_3(\mathbb{C})$ is open and dense in $\mathbb{C}^9$, of complex dimension $9$. The determinant is a surjective group homomorphism: $\operatorname{diag}(\lambda,1,1)$ has determinant $\lambda$, and its kernel is a complex hypersurface of dimension $8$. The commutator statement is the standard fact that every element of $\mathrm{SL}_n(\mathbb{C})$ is a product of commutators for $n\ge2$; explicitly, the elementary matrices generate $\mathrm{SL}_3$, and each elementary matrix is a commutator involving a diagonal matrix.

**Proposition (the action on vectors and lines).** $\mathrm{GL}_{3}(\mathbb{C})$ acts transitively on $\mathbb{C}^{3}\setminus\{0\}$ and on $\mathbb{CP}^{2}$, with stabilisers of a nonzero vector $\mathbb{C}^{3}\rtimes\mathrm{GL}_{2}(\mathbb{C})$ and of a line the parabolic subgroup of matrices preserving that line; $\mathrm{SL}_{3}(\mathbb{C})$ also acts transitively on $\mathbb{C}^{3}\setminus\{0\}$ and on $\mathbb{CP}^{2}$.

*Proof.* Given $Q\neq0$, extend $Q$ to a basis and send the standard basis to it; the matrix is invertible, and it can be rescaled to determinant $1$ without changing the image of the line. The stabiliser of $e_x$ consists of matrices whose first column is a nonzero multiple of $e_x$, with arbitrary invertible lower right block and arbitrary entries in the first row beyond the diagonal.

**Remark (the real forms).** The matrices with real entries form $\mathrm{GL}_{3}(\mathbb{R})$, the standard real form; the unitary groups presented in this section are the compact real forms of the complex groups. The maximal compact subgroup of $\mathrm{GL}_{3}(\mathbb{C})$ is $\mathrm{U}(3)$, and the maximal compact subgroup of $\mathrm{SL}_{3}(\mathbb{C})$ is $\mathrm{SU}(3)$.

## The Unitary and Special Unitary Groups

**$\mathrm{U}(3)$ is the isometry group of the standard Hermitian form; $\mathrm{SU}(3)$ is the subgroup of determinant one.**

**Definition.** The **unitary group** and **special unitary group** are
$$
\mathrm{U}(3)=\{U\in\mathsf{M}_3(\mathbb{C}):U^{\dagger}U=I_3\},
\qquad
\mathrm{SU}(3)=\{U\in\mathrm{U}(3):\det U=1\}.
$$

**Proposition (dimensions and defining equations).** $\mathrm{U}(3)$ has real dimension $9$; $\mathrm{SU}(3)$ is the kernel of $\det:\mathrm{U}(3)\to S^{1}$ and has real dimension $8$. The Lie algebra of $\mathrm{U}(3)$ is the space of skew-Hermitian matrices, of real dimension $9$, and that of $\mathrm{SU}(3)$ is the trace-zero skew-Hermitian matrices, of real dimension $8$.

*Proof.* The equation $U^{\dagger}U=I_3$ says that the columns of $U$ are orthonormal for $H$; the group is a real submanifold of $\mathbb{C}^9$ of real dimension $18-9=9$, with tangent space at $I_3$ the skew-Hermitian matrices. The determinant on $\mathrm{U}(3)$ has values in the unit circle, and its differential at the identity is the trace; the kernel is therefore a codimension-one closed subgroup of real dimension $8$.

**Proposition (inclusions and intersections).** There are inclusions
$$
\mathrm{SU}(3)\subset\mathrm{U}(3)\subset\mathrm{GL}_{3}(\mathbb{C}),\qquad
\mathrm{SU}(3)=\mathrm{SL}_{3}(\mathbb{C})\cap\mathrm{U}(3),
$$
and the quotient $\mathrm{U}(3)/\mathrm{SU}(3)\cong S^{1}$.

*Proof.* A unitary matrix is invertible, and a unitary matrix with determinant one has determinant $1$, hence lies in the intersection. Conversely, $A\in\mathrm{SL}_3\cap\mathrm{U}_3$ is unitary and has determinant $1$, hence lies in $\mathrm{SU}_3$. The determinant realizes $\mathrm{U}_3/\mathrm{SU}_3$ as a subgroup of $S^1$, and every unimodular complex number is the determinant of a diagonal unitary matrix, so the quotient is the whole circle.

**Proposition (homogeneous actions).** $\mathrm{U}(3)$ acts transitively on the unit sphere $S^{5}\subset\mathbb{C}^{3}$ and on $\mathbb{CP}^{2}$; $\mathrm{SU}(3)$ also acts transitively on both. The stabiliser of a line in $\mathrm{U}(3)$ is $\mathrm{U}(2)\times\mathrm{U}(1)$, and in $\mathrm{SU}(3)$ it is the subgroup $\mathrm{S}(\mathrm{U}(2)\times\mathrm{U}(1))$.

*Proof.* For $Q\in S^5$, the vector $Q$ can be completed to an orthonormal basis, giving $U\in\mathrm{U}(3)$ with $Ue_x=Q$; multiplying by a diagonal unitary matrix of determinant $e^{i\theta}$ gives determinant one without changing the line, so $\mathrm{SU}(3)$ is transitive on $S^5$ and on $\mathbb{CP}^{2}$ as well. A unitary matrix fixing the line $\mathbb{C}e_x$ acts on $e_x$ by a unit scalar and preserves its orthogonal complement $\mathbb{C}^{2}$, hence lies in $\mathrm{U}(2)\times\mathrm{U}(1)$; for $\mathrm{SU}(3)$ the product of the two determinants must be $1$.

**Remark (the special unitary group as compact form).** $\mathrm{U}(3)$ is the maximal compact subgroup of $\mathrm{GL}_{3}(\mathbb{C})$, and $\mathrm{SU}(3)$ is the maximal compact subgroup of $\mathrm{SL}_{3}(\mathbb{C})$; the Lie algebra $\mathfrak{u}(3)$ decomposes as $\mathfrak{su}(3)\oplus i\mathbb{R}I$, of real dimensions $8+1$. The Lie algebra $\mathfrak{su}(3)$ is the compact real form of $\mathfrak{sl}_{3}(\mathbb{C})$, of real dimension $8$.

## The Complex Orthogonal Groups

**$\mathrm{O}_{3}(\mathbb{C})$ and $\mathrm{SO}_{3}(\mathbb{C})$ are the isometry groups of the standard symmetric bilinear form $B$ on $\mathbb{C}^{3}$, of complex dimension $3$ and real dimension $6$.**

**Definition.** The **complex orthogonal group** and **special orthogonal group** are
$$
\mathrm{O}_{3}(\mathbb{C})=\{A\in\mathsf{M}_3(\mathbb{C}):B(Au,Av)=B(u,v)\ \forall u,v\}=\{A:A^{\mathsf T}A=I_3\},
$$
$$
\mathrm{SO}_{3}(\mathbb{C})=\{A\in\mathrm{O}_{3}(\mathbb{C}):\det A=1\}.
$$

**Proposition (dimensions and components).** $\mathrm{O}_{3}(\mathbb{C})$ is a complex algebraic subgroup of $\mathrm{GL}_{3}(\mathbb{C})$ of complex dimension $3$ and real dimension $6$; the determinant maps $\mathrm{O}_{3}(\mathbb{C})$ onto $\{\pm1\}$ with kernel $\mathrm{SO}_{3}(\mathbb{C})$, and $\mathrm{SO}_{3}(\mathbb{C})$ is connected. The Lie algebra of both groups is
$$
\mathfrak{so}_{3}(\mathbb{C})=\{X\in\mathsf{M}_3(\mathbb{C}):X^{\mathsf T}=-X\},
$$
of complex dimension $3$, and is isomorphic to $\mathfrak{sl}_{2}(\mathbb{C})$.

*Proof.* The condition $A^{\mathsf T}A=I_3$ is a copy of the symmetric matrix equation; it imposes $3\cdot4/2=6$ independent complex equations on the $9$ entries of $A$, leaving complex dimension $3$. Equivalently, $\mathrm{O}_{3}(\mathbb{C})$ is the stabiliser of the nondegenerate symmetric form $B$, and arises by base change from $\mathrm{O}_{3}(\mathbb{R})$, whose real dimension is $\binom{3}{2}=3$; hence the complex dimension is $3$. The tangent space at the identity is obtained by differentiating $A^{\mathsf T}A=I_3$ at $A=I_3$, giving $X^{\mathsf T}+X=0$. The isomorphism with $\mathfrak{sl}_{2}(\mathbb{C})$ is the adjoint representation of $\mathfrak{sl}_{2}$ on itself, with the symmetric nondegenerate trace form and dimension $3$.

**Proposition (inclusions and real intersections).** There are inclusions
$$
\mathrm{SO}_{3}(\mathbb{C})\subset\mathrm{SL}_{3}(\mathbb{C})\subset\mathrm{GL}_{3}(\mathbb{C}),\qquad \mathrm{SO}_{3}(\mathbb{C})=\mathrm{O}_{3}(\mathbb{C})\cap\mathrm{SL}_{3}(\mathbb{C}).
$$
The intersection with the unitary group is the real orthogonal group:
$$
\mathrm{U}(3)\cap\mathrm{O}_{3}(\mathbb{C})=\mathrm{O}(3,\mathbb{R}),\qquad
\mathrm{SU}(3)\cap\mathrm{SO}_{3}(\mathbb{C})=\mathrm{SO}(3,\mathbb{R}).
$$

*Proof.* For $A\in\mathrm{O}_3(\mathbb{C})$ one has $A^{\mathsf T}A=I_3$, so $1=\det(A)^2$ and $\det A=\pm1$; the kernel of the determinant is $\mathrm{SO}_3(\mathbb{C})$, and the intersection with $\mathrm{SL}_3(\mathbb{C})$ consists of the orthogonal matrices with determinant $1$. If $A$ is both unitary and complex orthogonal, then $A^{\dagger}A=A^{\mathsf T}A=I_3$, so $\bar A^{\mathsf T}A=A^{\mathsf T}A$ and hence $\bar A=A$ (as $A$ is invertible); thus the entries are real and $A\in\mathrm{O}(3,\mathbb{R})$. Taking determinants one gives the special intersection.

**Proposition (the action on the quadric).** $\mathrm{SO}_{3}(\mathbb{C})$ acts transitively on the affine quadric
$$
\mathcal{Q}=\{Q\in\mathbb{C}^{3}:B(Q,Q)=1\},
$$
which has complex dimension $2$ and is isomorphic to the homogeneous space $\mathrm{SO}_{3}(\mathbb{C})/\mathrm{SO}_{2}(\mathbb{C})$, with $\mathrm{SO}_{2}(\mathbb{C})\cong\mathbb{C}^{*}$.

*Proof.* If $B(Q,Q)=1$, then $Q$ is nonisotropic; the orthogonal complement $Q^{\perp}$ is two-dimensional and $B|_{Q^{\perp}}$ is nondegenerate. Choose an orthonormal basis $v_1,v_2$ of $Q^{\perp}$ and set $e_x=Q$, $e_y=v_1$, $e_z=v_2$; the resulting matrix lies in $\mathrm{O}_{3}(\mathbb{C})$, and one of the two sign choices gives determinant $1$, so $\mathrm{SO}_{3}(\mathbb{C})$ is transitive. The stabiliser of $e_x$ is the group fixing $e_x$ and acting orthogonally on $\mathbb{C}e_y\oplus\mathbb{C}e_z$, namely $\mathrm{SO}_{2}(\mathbb{C})=\{A\in\mathrm{SL}_{2}(\mathbb{C}):A^{\mathsf T}A=I_2\}$; in an isotropic basis over $\mathbb{C}$, a matrix of this group is $\begin{pmatrix}\lambda&0\\0&\lambda^{-1}\end{pmatrix}$, hence the group is parametrised by $\lambda\in\mathbb{C}^{*}$.

**Remark (the exceptional isomorphism).** The adjoint action of $\mathrm{SL}_{2}(\mathbb{C})$ on its Lie algebra $\mathfrak{sl}_{2}(\mathbb{C})$ preserves the Killing form, a nondegenerate symmetric bilinear form of dimension $3$, giving a surjective homomorphism
$$
\mathrm{SL}_{2}(\mathbb{C})\longrightarrow\mathrm{SO}_{3}(\mathbb{C})
$$
with kernel $\{\pm I\}$; hence $\mathrm{SO}_{3}(\mathbb{C})\cong\mathrm{PSL}_{2}(\mathbb{C})$. On the Lie algebra side, $\mathfrak{so}_{3}(\mathbb{C})\cong\mathfrak{sl}_{2}(\mathbb{C})$ is the isomorphism of *The Exterior Algebra and the Cross Product on $\mathbb{C}^{3}$*, where the bracket on $\mathbb{C}^{3}$ is the cross product.

## Why No Symplectic Group Occurs

**There is no symplectic group in dimension three: a nondegenerate alternating form requires an even-dimensional space.**

**Proposition (odd dimension).** Every alternating matrix of odd size is singular; in particular, there is no nondegenerate alternating bilinear form on $\mathbb{C}^{3}$, and the symplectic group $\mathrm{Sp}_{n}(\mathbb{C})$ exists only for even $n$.

*Proof.* Let $J$ be an alternating matrix of size $3$, so $J^{\mathsf T}=-J$. Then $\det J=\det(J^{\mathsf T})=\det(-J)=(-1)^3\det J=-\det J$, hence $2\det J=0$ and $\det J=0$ over $\mathbb{C}$. Equivalently, a nondegenerate alternating form on $V$ satisfies $\dim V=2k$: choosing a vector $v\neq0$, the map $w\mapsto\omega(v,w)$ is a nonzero linear functional with kernel of dimension $\dim V-1$, and the form descends nondegenerately to a space of dimension $\dim V-2$; induction gives even dimension.

**Remark (the exterior square).** The space $\Lambda^{2}\mathbb{C}^{3}$ also has dimension $3$, so an alternating $2$-form on it is necessarily degenerate; the nondegenerate form on the exterior square is the symmetric form induced by $B$, and the corresponding group is orthogonal. In this dimension the symplectic group does not occur on $\mathbb{C}^{3}$ or on its exterior square.

## Summary

- $\mathrm{GL}_{3}(\mathbb{C})$ has complex dimension $9$ (real $18$), $\mathrm{SL}_{3}(\mathbb{C})$ complex dimension $8$ (real $16$); $\mathrm{SL}_{3}$ is the kernel of the determinant.
- $\mathrm{U}(3)$ has real dimension $9$ and $\mathrm{SU}(3)$ real dimension $8$; $\mathrm{SU}(3)=\mathrm{SL}_{3}(\mathbb{C})\cap\mathrm{U}(3)$ and $\mathrm{U}(3)/\mathrm{SU}(3)\cong S^{1}$; both act transitively on $S^{5}$ and on $\mathbb{CP}^{2}$.
- $\mathrm{O}_{3}(\mathbb{C})$ and $\mathrm{SO}_{3}(\mathbb{C})$ have complex dimension $3$ and real dimension $6$, with Lie algebra $\mathfrak{so}_{3}(\mathbb{C})\cong\mathfrak{sl}_{2}(\mathbb{C})$ and $\mathrm{SO}_{3}(\mathbb{C})\cong\mathrm{PSL}_{2}(\mathbb{C})$; $\mathrm{SO}_{3}$ acts transitively on $\{B(Q,Q)=1\}$.
- $\mathrm{U}(3)\cap\mathrm{O}_{3}(\mathbb{C})=\mathrm{O}(3,\mathbb{R})$ and $\mathrm{SU}(3)\cap\mathrm{SO}_{3}(\mathbb{C})=\mathrm{SO}(3,\mathbb{R})$.
- No symplectic group occurs in dimension three, because a nondegenerate alternating form requires even dimension.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathrm{GL}_{3}(\mathbb{C})$ | invertible operators, complex dimension $9$ |
| $\mathrm{SL}_{3}(\mathbb{C})$ | determinant one, complex dimension $8$ |
| $\mathrm{U}(3),\mathrm{SU}(3)$ | unitary and special unitary groups, real dimensions $9$ and $8$ |
| $\mathrm{O}_{3}(\mathbb{C}),\mathrm{SO}_{3}(\mathbb{C})$ | orthogonal groups of $B$, complex dimension $3$ |
| $\mathcal{Q}=\{Q:B(Q,Q)=1\}$ | the affine quadric of complex dimension $2$ |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Sesquilinear Forms on $\mathbb{C}^{3}$](the-sesquilinear-forms-on-c3.html), for the unitary group.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^{3}$](the-adjoint-and-the-spectral-theorem-on-c3.html), for the spectral classification.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the homogeneous actions.
