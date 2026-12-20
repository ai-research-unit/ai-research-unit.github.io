# __The Exterior Algebra and the Cross Product on $\mathbb{C}^{3}$__

## Introduction

This article treats the exterior algebra of the complex three-dimensional space: the degrees $0,1,2,3$, the wedge product, the volume form and the Hodge star, the cross product of two vectors, its coordinates and identities, and the relation to the Lie algebras $\mathfrak{so}_{3}(\mathbb{C})$ and $\mathfrak{sl}_{2}(\mathbb{C})$.

The space and the basis are *The Complex Three-Dimensional Space*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*; the exterior square is *The Tensor Square of $\mathbb{C}^{3}$*; the group is *The Classical Groups of $\mathbb{C}^{3}$*. The general theory is *The Exterior Algebra*.

**The dimensions are the first data.** The exterior algebra is $\Lambda^{*}\mathbb{C}^{3}=\bigoplus_{k=0}^{3}\Lambda^{k}\mathbb{C}^{3}$, with $\dim\Lambda^{0}=1$, $\dim\Lambda^{1}=3$, $\dim\Lambda^{2}=3$, $\dim\Lambda^{3}=1$; the total dimension is $1+3+3+1=8=2^3$. The volume form identifies $\Lambda^{2}$ with $\Lambda^{1}$ and gives the cross product; the resulting Lie algebra $(\mathbb{C}^{3},\times)$ is isomorphic to $\mathfrak{so}_{3}(\mathbb{C})\cong\mathfrak{sl}_{2}(\mathbb{C})$, of dimension $3$.

## The Exterior Algebra

**The exterior algebra is the quotient of the tensor algebra by the relations $Q\wedge Q=0$; the grades have dimensions $1,3,3,1$.**

**Definition.** The **exterior algebra** of $V=\mathbb{C}^{3}$ is the algebra $\Lambda^{*}V=\bigoplus_{k\ge0}\Lambda^{k}V$, where $\Lambda^{k}V$ is spanned by
$$
v_{1}\wedge\cdots\wedge v_{k},\qquad v_{1},\dots,v_{k}\in V,
$$
subject to bilinearity, associativity, and the **exterior relation**
$$
Q\wedge Q=0\qquad\text{for all }Q\in V,
$$
equivalently $Q\wedge R=-R\wedge Q$.

**Proposition (the basis and the dimension).** The vectors
$$
1;\qquad e_x,e_y,e_z;\qquad e_x\wedge e_y,\ e_x\wedge e_z,\ e_y\wedge e_z;\qquad e_x\wedge e_y\wedge e_z
$$
form a basis of $\Lambda^{*}V$; hence $\dim\Lambda^{k}V=1,3,3,1$ for $k=0,1,2,3$ and $\dim\Lambda^{*}V=8$.

*Proof.* The wedge of distinct basis vectors spans by bilinearity; any wedge with a repeated factor or a factor expressed twice vanishes or reorders to one of the listed wedges with a sign. The listed vectors are independent because they are the images of the independent exterior tensors in the tensor algebra $\bigotimes V$, where the quotient relations are imposed.

**Proposition (the exterior relation, characteristic not two).** For all $Q,R\in V$, $Q\wedge R=-R\wedge Q$; in particular $Q\wedge Q=0$. More generally, for forms and vectors of degrees $p$ and $q$,
$$
\alpha\wedge\beta=(-1)^{pq}\beta\wedge\alpha.
$$

*Proof.* From $(Q+R)\wedge(Q+R)=0$ and $Q\wedge Q=R\wedge R=0$ one gets $Q\wedge R+R\wedge Q=0$. The general sign is the number of transpositions needed to move $q$ factors past $p$ factors.

**Proposition (the top degree).** $\Lambda^{3}V$ is one-dimensional, spanned by the **volume form** $\Omega=e_x\wedge e_y\wedge e_z$; for vectors $u,v,w$ with coordinate matrix $M=[u\ v\ w]$,
$$
u\wedge v\wedge w=\det(M)\,\Omega.
$$

*Proof.* Bilinearity and alternation reduce to the determinant of the coefficient matrix; the determinant is the unique alternating trilinear form on $\mathbb{C}^{3}$ with value $1$ on the standard basis.

## The Wedge Product and the Hodge Star

**The wedge product maps $\Lambda^{p}\times\Lambda^{q}$ to $\Lambda^{p+q}$; the Hodge star maps $\Lambda^{k}$ to $\Lambda^{3-k}$ and depends on the choice of the volume form and the standard bilinear form.**

**Proposition (the product with a vector).** For $u=u_1e_x+u_2e_y+u_3e_z$ and $v=v_1e_x+v_2e_y+v_3e_z$,
$$
u\wedge v=(u_1v_2-u_2v_1)e_x\wedge e_y+(u_1v_3-u_3v_1)e_x\wedge e_z+(u_2v_3-u_3v_2)e_y\wedge e_z.
$$

*Proof.* Expand bilinearly and use $e_i\wedge e_i=0$, $e_j\wedge e_i=-e_i\wedge e_j$.

**Definition (Hodge star).** The **Hodge star** is the linear map $*:\Lambda^{k}V\to\Lambda^{3-k}V$ defined on the basis by
$$
*(e_x\wedge e_y\wedge e_z)=1,\qquad *(e_x\wedge e_y)=e_z,\qquad *(e_x\wedge e_z)=-e_y,\qquad *(e_y\wedge e_z)=e_x,
$$
$$
*(1)=e_x\wedge e_y\wedge e_z,\qquad *(e_x)=e_y\wedge e_z,\qquad *(e_y)=-e_x\wedge e_z,\qquad *(e_z)=e_x\wedge e_y,
$$
and extended linearly. It satisfies $**=(-1)^{k(3-k)}$ on $\Lambda^{k}V$; in particular $**=I$ on $\Lambda^{1}$ and $\Lambda^{2}$, and $**=I$ on $\Lambda^{0}$ and $\Lambda^{3}$.

*Proof.* Each basis value is read from $e_i\wedge *(e_i)=\Omega$ and the orthonormal basis; applying $*$ twice returns the original basis element with the stated sign. For $k=1,2$ the exponent $k(3-k)=2$ is even, so $**=I$.

## The Cross Product

**The cross product is defined by $B(u\times v,w)=\Omega(u,v,w)$; in coordinates it is the usual vector product, and it is alternating and orthogonal to its factors.**

**Definition.** For $u,v\in V$, the **cross product** $u\times v\in V$ is the unique vector with
$$
B(u\times v,w)=\det(u,v,w)=\Omega(u,v,w)\qquad\text{for all }w\in V,
$$
where $B$ is the standard symmetric bilinear form.

**Proposition (the coordinates).** For $u=(u_1,u_2,u_3)$, $v=(v_1,v_2,v_3)$,
$$
u\times v=(u_2v_3-u_3v_2,\ u_3v_1-u_1v_3,\ u_1v_2-u_2v_1).
$$

*Proof.* Put $w=e_x,e_y,e_z$ in the defining identity; the determinant of the matrix with columns $u,v,w$ gives the three components, and nondegeneracy of $B$ determines the vector.

**Proposition (the identities).** For all $u,v,w\in V$:
1. $u\times v=-v\times u$, and $u\times u=0$;
2. $B(u\times v,u)=B(u\times v,v)=0$;
3. $B(u\times v,u\times v)=B(u,u)B(v,v)-B(u,v)^2$;
4. $(u\times v)\times w=B(u,w)v-B(v,w)u$;
5. $u\times(v\times w)+v\times(w\times u)+w\times(u\times v)=0$.

*Proof.* (1) follows from the alternation of the determinant in the first two columns. (2) is the determinant with two repeated columns. (3) expands both sides in coordinates, or applies the Cauchy–Binet formula to the $2\times3$ matrix with rows $u,v$. (4) is checked on the basis and extended bilinearly, (equivalently, expand both sides in coordinates and compare). (5) is the Jacobi identity read from the expansion of the ternary alternating form; each cyclic term contributes one permutation.

**Proposition (not associative).** The cross product is not associative: for the standard basis,
$$
(e_x\times e_y)\times e_y=e_z\times e_y=-e_x,\qquad e_x\times(e_y\times e_y)=e_x\times0=0.
$$

*Proof.* Direct computation with $e_i\times e_j=\varepsilon_{ijk}e_k$ shows the two sides differ.

## The Lie Algebra Structure

**With the bracket $[u,v]=u\times v$, the space $\mathbb{C}^{3}$ is a Lie algebra isomorphic to $\mathfrak{so}_{3}(\mathbb{C})$ and to $\mathfrak{sl}_{2}(\mathbb{C})$.**

**Definition.** The **skew-symmetric matrices** relative to $B$ are
$$
\mathfrak{so}_{3}(\mathbb{C})=\{X\in\mathsf{M}_3(\mathbb{C}):B(Xu,v)+B(u,Xv)=0\ \forall u,v\}=\{X:X^{\mathsf T}=-X\},
$$
with bracket $[X,Y]=XY-YX$.

**Theorem (the isomorphism).** Define $\widehat{\cdot}:\mathbb{C}^{3}\to\mathfrak{so}_{3}(\mathbb{C})$ by
$$
\widehat{u}=\begin{pmatrix}0&-u_3&u_2\\ u_3&0&-u_1\\ -u_2&u_1&0\end{pmatrix}.
$$
Then $\widehat{u}\,w=u\times w$, $\widehat{\cdot}$ is a linear isomorphism, and
$$
[\widehat{u},\widehat{v}]=\widehat{u\times v}.
$$
Moreover $\mathfrak{so}_{3}(\mathbb{C})\cong\mathfrak{sl}_{2}(\mathbb{C})$ as complex Lie algebras.

*Proof.* The matrix $\widehat{u}$ is skew-symmetric and the map is injective because its three off-diagonal entries recover the coordinates; both spaces have dimension $3$, so it is an isomorphism. Applying $\widehat{u}$ to $w$ gives the cross product in coordinates. The commutator identity is checked on the basis $u=e_x,v=e_y$, where $\widehat{e_x}\widehat{e_y}-\widehat{e_y}\widehat{e_x}=\widehat{e_z}$, and extended by bilinearity; since $e_i\times e_j=\varepsilon_{ijk}e_k$, the general case follows. The isomorphism with $\mathfrak{sl}_{2}(\mathbb{C})$ is the standard identification of the three-dimensional complex simple Lie algebra with the adjoint representation of $\mathfrak{sl}_{2}$.

**Remark (the orthogonal infinitesimal action).** The Lie algebra $\mathfrak{so}_{3}(\mathbb{C})$ is the tangent space at the identity of $\mathrm{SO}_{3}(\mathbb{C})$; the infinitesimal action on $\mathbb{C}^{3}$ is $w\mapsto u\times w$, and the one-parameter subgroup $\exp(t\widehat{u})$ is the rotation of axis $u$ in the complex orthogonal sense. The cross product is thus the infinitesimal version of the group of orthogonal transformations of *The Classical Groups of $\mathbb{C}^{3}$*.

## Summary

- $\Lambda^{*}\mathbb{C}^{3}$ has dimensions $1,3,3,1$ in degrees $0,1,2,3$, total $8$; the wedge product is alternating and $\alpha\wedge\beta=(-1)^{pq}\beta\wedge\alpha$.
- The volume form $\Omega=e_x\wedge e_y\wedge e_z$ gives $\det(u,v,w)$ and the Hodge star $\Lambda^{k}\leftrightarrow\Lambda^{3-k}$.
- The cross product is defined by $B(u\times v,w)=\Omega(u,v,w)$; it has coordinates $(u_2v_3-u_3v_2,u_3v_1-u_1v_3,u_1v_2-u_2v_1)$, is alternating, orthogonal to its factors, and satisfies the double cross product formula and the Jacobi identity.
- The bracket $[u,v]=u\times v$ makes $\mathbb{C}^{3}$ a Lie algebra isomorphic to $\mathfrak{so}_{3}(\mathbb{C})\cong\mathfrak{sl}_{2}(\mathbb{C})$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $u\wedge v$ | the wedge product in $\Lambda^{2}V$ |
| $\Omega=e_x\wedge e_y\wedge e_z$ | the volume form in $\Lambda^{3}V$ |
| $*$ | the Hodge star $\Lambda^{k}\to\Lambda^{3-k}$ |
| $u\times v$ | the cross product defined by $B(u\times v,w)=\Omega(u,v,w)$ |
| $\widehat{u}$ | the skew-symmetric matrix with $\widehat{u}w=u\times w$ |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Tensor Square of $\mathbb{C}^{3}$](the-tensor-square-of-c3.html), for the exterior square and the symmetric square.
- [The Classical Groups of $\mathbb{C}^{3}$](the-classical-groups-of-c3.html), for $\mathrm{SO}_{3}(\mathbb{C})$ and its Lie algebra.
