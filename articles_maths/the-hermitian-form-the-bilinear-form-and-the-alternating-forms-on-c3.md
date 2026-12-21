# __The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$__

## Introduction

This article fixes the three coordinate form families on the complex three-dimensional space: the standard Hermitian form $H$, the standard symmetric complex-bilinear form $B$, and the space $\Lambda^{2}(\mathbb{C}^{3})^{*}$ of alternating complex-bilinear forms. It computes their matrices, their symmetries, their behaviour under the complex structure $J$, the action of the Hodge star through the volume form, and the isotropic cone of $B$.

The space and the basis are *The Complex Three-Dimensional Space*; the operator $J$ is *The Complex Structure $J$ on $\mathbb{C}^{3}$*. The general theory is *The Sesquilinear Forms on $\mathbb{C}^{3}$*, *The Bilinear Form* and *The Exterior Algebra*; the real and imaginary parts are *The Realification of $\mathbb{C}^{3}$*. The counterparts in the other dimensions are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{4}$* and *The Three Canonical Forms on $\mathbb{C}^{2}$*.

**The difference from dimension four is the parity.** In odd dimension $\Lambda^{2}(\mathbb{C}^{3})^{*}$ has complex dimension $3$ and there is no Pfaffian; a nonzero alternating form on $\mathbb{C}^{3}$ is degenerate, so there is no symplectic form and no symplectic group. The Hermitian form $H$ and the bilinear form $B$ remain canonical, with identity Gram matrix on the basis $e_x,e_y,e_z$.

## The Three Form Spaces

**The sesquilinear forms and the bilinear forms have complex dimension $9$, the alternating forms complex dimension $3$, and the Hermitian forms real dimension $9$.**

**Definition.** Let $V=\mathbb{C}^{3}$ with the basis $e_x,e_y,e_z$.

- A **sesquilinear form** is linear in the first slot and conjugate-linear in the second; the space $\operatorname{Sesq}(V)$ has complex dimension $9$.
- A **complex-bilinear form** is complex-linear in each slot; the space $\operatorname{Bil}(V)$ has complex dimension $9$.
- An **alternating form** is a complex-bilinear form $\omega$ with $\omega(Q,Q)=0$ for all $Q$; the space is $\Lambda^{2}V^{*}$, of complex dimension $\binom{3}{2}=3$.
- A sesquilinear form is **Hermitian** when $S(Q,R)=\overline{S(R,Q)}$; the Hermitian forms form a real subspace of real dimension $9$.

**Proposition (the dimensions).** The bilinear forms are in bijection with $\mathsf{M}_3(\mathbb{C})$ by $B\mapsto(G_{jk}=B(e_j,e_k))$; the alternating forms correspond to the skew-symmetric matrices $G^{\mathsf T}=-G$, of complex dimension $3$; the Hermitian forms correspond to the Hermitian matrices $G=G^{\dagger}$, of real dimension $9$.

*Proof.* The form–matrix correspondence is coordinatewise. The skew-symmetric $3\times3$ matrices have three independent complex entries above the diagonal. The Hermitian matrices have three real diagonal entries and three complex entries above the diagonal, that is $3+6=9$ real parameters.

**Remark (the three families are different objects).** A sesquilinear form is not complex-bilinear and a bilinear form is not sesquilinear; the alternating forms are the alternating part of the bilinear forms. The three are read together because they are the three coordinate forms of the category.

## The Standard Hermitian Form

**The standard Hermitian form $H(Q,R)=\sum_j Q_j\overline{R_j}$ has the identity matrix, is positive definite, and is invariant under $\mathrm{U}(3)$.**

**Definition.** The **standard Hermitian form** is
$$
H(Q,R)=\sum_{j=1}^{3}Q_j\overline{R_j}=Q^{\mathsf T}\bar R,
$$
with Gram matrix $I_3$ in the basis $e_x,e_y,e_z$.

**Proposition (positivity and the norm).** $H(Q,Q)=\sum_j\lvert Q_j\rvert^2>0$ for $Q\neq0$, so $H$ is positive definite, of real dimension $6$. The **norm** is $\lVert Q\rVert=H(Q,Q)^{1/2}$.

*Proof.* The sum of the squared moduli of the three complex coordinates vanishes only when all three coordinates vanish.

**Proposition (the action of $J$).** The form $H$ satisfies
$$
H(JQ,R)=i\,H(Q,R),\qquad H(Q,JR)=-i\,H(Q,R),\qquad H(JQ,JR)=H(Q,R).
$$
In particular $J$ is skew-Hermitian for $H$: $H(JQ,R)=-H(Q,JR)$.

*Proof.* $H(iQ,R)=iH(Q,R)$; $H(Q,iR)=\bar iH(Q,R)=-iH(Q,R)$; composing gives $i(-i)H(Q,R)=H(Q,R)$.

**Proposition (the isometry group).** The isometries of $H$ are the unitary group $\mathrm{U}(3)=\{U:U^{\dagger}U=I_3\}$, of real dimension $9$; the special unitary group $\mathrm{SU}(3)$ has real dimension $8$.

*Proof.* The condition $H(UQ,UR)=H(Q,R)$ for all $Q,R$ is $U^{\dagger}U=I_3$. The unitary group has real dimension $3^2=9$, and $\mathrm{SU}(3)$ is the determinant-one subgroup, one real equation.

## The Standard Bilinear Form

**The standard bilinear form $B(Q,R)=\sum_j Q_jR_j$ is symmetric and nondegenerate with identity matrix; its isotropic cone is a smooth quadric in $\mathbb{C}^{3}$ whose image in $\mathbb{CP}^{2}$ is a smooth conic.**

**Definition.** The **standard bilinear form** is
$$
B(Q,R)=\sum_{j=1}^{3}Q_jR_j=Q^{\mathsf T}R,
$$
with Gram matrix $I_3$; it is symmetric and nondegenerate.

**Proposition (the action of $J$).** The form $B$ satisfies
$$
B(JQ,R)=i\,B(Q,R)=B(Q,JR),\qquad B(JQ,JR)=-B(Q,R).
$$
Thus $J$ is $B$-skew-adjoint, and $B$ is anti-invariant under the complex structure.

*Proof.* $B(iQ,R)=iB(Q,R)$; $B(Q,iR)=iB(Q,R)$; $B(iQ,iR)=i^2B(Q,R)=-B(Q,R)$.

**Proposition (the isotropic cone).** The isotropic cone of $B$ is
$$
\{Q\neq0:B(Q,Q)=Q_1^2+Q_2^2+Q_3^2=0\}.
$$
Its image in $\mathbb{CP}^{2}$ is the smooth conic $Z_1^2+Z_2^2+Z_3^2=0$, isomorphic to $\mathbb{CP}^{1}$; the cone has complex dimension $2$ and is not a union of hyperplanes.

*Proof.* The polynomial $Q_1^2+Q_2^2+Q_3^2$ is nondegenerate of rank $3$, so its zero set in $\mathbb{C}^{3}$ is an irreducible quadric cone of dimension $2$. In homogeneous coordinates the same equation defines a smooth conic in $\mathbb{CP}^{2}$, and a smooth conic is $\mathbb{CP}^{1}$.

**Proposition (the isometry group).** The isometries of $B$ are the complex orthogonal group
$$
\mathrm{O}(3,\mathbb{C})=\{A\in\mathsf{M}_3(\mathbb{C}):A^{\mathsf T}A=I_3\},
$$
of complex dimension $3$; the special orthogonal group $\mathrm{SO}(3,\mathbb{C})$ is the subgroup of determinant one, of the same dimension.

*Proof.* The condition $B(AQ,AR)=B(Q,R)$ for all $Q,R$ is $A^{\mathsf T}A=I_3$. The group has complex dimension $3\cdot2/2=3$, and the determinant takes the two values $\pm1$, so $\mathrm{SO}(3,\mathbb{C})$ is an open subgroup of the same dimension.

## The Alternating Forms and the Hodge Star

**The alternating forms on $\mathbb{C}^{3}$ form a space of complex dimension $3$; the volume form identifies them with the dual space, and the Hodge star with $\mathbb{C}^{3}$.**

**Definition.** Let $\Omega=e^x\wedge e^y\wedge e^z$ be the standard volume form on $(\mathbb{C}^{3})^{*}$, where $e^{j}$ is the dual basis. The **Hodge star** is the complex-linear map
$$
*:\Lambda^{k}(\mathbb{C}^{3})^{*}\longrightarrow\Lambda^{3-k}(\mathbb{C}^{3})^{*}
$$
defined on basis forms by
$$
*(e^{j_1}\wedge\cdots\wedge e^{j_k})=\pm e^{j_{k+1}}\wedge\cdots\wedge e^{j_3}
$$
with the sign chosen so that the wedge of the form with its star is a positive multiple of $\Omega$.

**Proposition (the identifications in dimension three).** The Hodge star gives
$$
*:\Lambda^{1}(\mathbb{C}^{3})^{*}\xrightarrow{\ \sim\ }\Lambda^{2}(\mathbb{C}^{3})^{*},\qquad
*:\Lambda^{2}(\mathbb{C}^{3})^{*}\xrightarrow{\ \sim\ }\Lambda^{1}(\mathbb{C}^{3})^{*},\qquad
*:\Lambda^{3}(\mathbb{C}^{3})^{*}\xrightarrow{\ \sim\ }\Lambda^{0}(\mathbb{C}^{3})^{*}.
$$
The space $\Lambda^{2}(\mathbb{C}^{3})^{*}$ is therefore identified with $(\mathbb{C}^{3})^{*}$, and through the standard bilinear form $B$ with $\mathbb{C}^{3}$.

*Proof.* The spaces $\Lambda^{2}$ and $\Lambda^{1}$ have the same complex dimension $3$, and the star is invertible: on the basis $e^x\wedge e^y$ it gives $e^z$ (up to sign), and on $e^z$ it gives $\pm e^x\wedge e^y$. The identification of $(\mathbb{C}^{3})^{*}$ with $\mathbb{C}^{3}$ is the inverse of the metric $B$: $\ell\mapsto$ the vector $\ell^{\sharp}$ with $B(\ell^{\sharp},Q)=\ell(Q)$.

**Proposition (there is no Pfaffian and no symplectic form).** There is no Pfaffian on the alternating space of $\mathbb{C}^{3}$, and no nondegenerate alternating form on $\mathbb{C}^{3}$.

*Proof.* A Pfaffian is defined for an alternating form on a space of even dimension, as the square root of the determinant; the determinant of a skew-symmetric matrix of odd order is zero, so every alternating form on $\mathbb{C}^{3}$ is degenerate. Nondegeneracy would force an even dimension, since a skew-symmetric invertible matrix has even order.

**Proposition (a nonzero alternating form has a line kernel).** A nonzero alternating form $\omega\in\Lambda^{2}(\mathbb{C}^{3})^{*}$ has rank $2$ and a kernel that is a complex line; the form descends to a symplectic form on the two-dimensional quotient $\mathbb{C}^{3}/\ker\omega$.

*Proof.* The skew-symmetric Gram matrix of $3\times3$ order has rank at most $2$ and is even; it is nonzero, hence rank exactly $2$. The kernel of the associated linear map $V\to V^{*}$ has dimension $1$ and is the radical of $\omega$.

**Remark (the action of $J$).** On the space of alternating forms, $J$ acts by pullback, $(J\cdot\omega)(Q,R)=\omega(JQ,JR)$. On the basis $e^{j}$ the pullback multiplies by $i$, so on $\Lambda^{k}(\mathbb{C}^{3})^{*}$ it multiplies by $i^{k}$. In particular the volume form $\Omega$ is an eigenvector with eigenvalue $i^{3}=-i$, and an alternating two-form $\omega$ is an eigenvector with eigenvalue $i^{2}=-1$.

## Summary

- The form spaces have dimensions $9$ (sesquilinear), $9$ (bilinear), $3$ (alternating), and the Hermitian forms have real dimension $9$.
- $H$ is positive definite with Gram matrix $I_3$, is invariant under $\mathrm{U}(3)$, and $J$ is $H$-skew-Hermitian.
- $B$ is symmetric nondegenerate with Gram matrix $I_3$, has isotropic cone the smooth quadric $Q_1^2+Q_2^2+Q_3^2=0$, and is invariant under $\mathrm{O}(3,\mathbb{C})$.
- $\Lambda^{2}(\mathbb{C}^{3})^{*}$ has complex dimension $3$; the Hodge star identifies it with $(\mathbb{C}^{3})^{*}$ and with $\mathbb{C}^{3}$; there is no Pfaffian, and every alternating form on $\mathbb{C}^{3}$ is degenerate.

## Summary of Notation

| symbol | meaning |
|---|---|
| $H(Q,R)=\sum_j Q_j\overline{R_j}$ | the standard Hermitian form |
| $B(Q,R)=\sum_j Q_jR_j$ | the standard symmetric bilinear form |
| $\Lambda^{2}(\mathbb{C}^{3})^{*}$ | the three-dimensional space of alternating forms |
| $\Omega=e^x\wedge e^y\wedge e^z$ | the standard volume form |
| $*$ | the Hodge star |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Sesquilinear Forms on $\mathbb{C}^{3}$](the-sesquilinear-forms-on-c3.html), for the general theory of sesquilinear forms.
- [The Exterior Algebra and the Cross Product on $\mathbb{C}^{3}$](the-exterior-algebra-and-the-cross-product-on-c3.html), for the exterior algebra and the cross product.
- [The Realification of $\mathbb{C}^{3}$](the-realification-of-c3.html), for the real and imaginary parts and the inertias.
- [The Biquaternion Discriminant and the Bilinear Form on $\mathbb{C}^{3}$](the-biquaternion-discriminant-and-the-bilinear-form-on-c3.html), for $B$ as the diagonal of the biquaternion discriminant square.
