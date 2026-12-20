# __The Complex Structures on $\mathbb{R}^{2}$__

## Introduction

A complex structure on $\mathbb{R}^{2}$ is an endomorphism $J$ with $J^{2}=-I$. Such operators exist, form a single orbit of $\mathrm{GL}_2(\mathbb{R})$, and make $\mathbb{R}^{2}$ a one-dimensional complex vector space. This article treats the set of complex structures, the orbit and its two components, the identification with $\mathbb{C}$ and the complexification. The space is *The n-Dimensional Real Vector Space* at $n=2$; the algebra structures on $\mathbb{R}^{2}$ are *The Three Two-Dimensional Associative Algebra Structures on $\mathbb{R}^{2}$*; the four-dimensional case is *The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple*.

## Definition and Normal Form

**Definition.** A **complex structure** on $\mathbb{R}^{2}$ is an endomorphism $J\in\operatorname{End}(\mathbb{R}^{2})$ with $J^{2}=-I$.

**The matrix form.** A $2\times2$ matrix $J=\begin{pmatrix}a&b\\ c&-a\end{pmatrix}$ with trace zero satisfies
$$
J^{2}=\begin{pmatrix}a^{2}+bc&0\\0&a^{2}+bc\end{pmatrix}=(a^{2}+bc)I,
$$
so $J^{2}=-I$ if and only if $a^{2}+bc=-1$ (all matrices with $J^{2}=-I$ have trace $0$, because $J$ has no real eigenvalue). The model is
$$
J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad J_0(e_1)=e_2,\quad J_0(e_2)=-e_1 ,
$$
the rotation by $\pi/2$ in the standard orientation. In the standard basis, the complex structure is $J_0$ uniquely; every other one is $PJ_0P^{-1}$ (proposition below).

**The determinant and the trace.** $J^{2}=-I$ implies $(\det J)^{2}=\det(-I)=1$, so $\det J=\pm1$; over $\mathbb{R}$ the eigenvalues are $\pm i$ and the determinant is $+1$. Hence $\operatorname{tr}J=0$ and $\det J=1$: a complex structure is a real matrix with characteristic polynomial $x^{2}+1$.

## The Space of Complex Structures

**Proposition (one orbit).** Every complex structure on $\mathbb{R}^{2}$ is of the form $PJ_0P^{-1}$ with $P\in\mathrm{GL}_2(\mathbb{R})$; the set of complex structures is the homogeneous space $\mathrm{GL}_2(\mathbb{R})/\mathrm{GL}_1(\mathbb{C})$.

*Proof.* Let $J$ be a complex structure and $v\neq0$ any vector; the vectors $v$ and $Jv$ are independent (if $Jv=\lambda v$ then $-\!v=J^{2}v=\lambda^{2}v$, impossible over $\mathbb{R}$). So $(v,Jv)$ is a basis; in that basis $J$ has the matrix $J_0$. Let $P$ map $(e_1,e_2)$ to $(v,Jv)$; then $J=PJ_0P^{-1}$. The stabiliser of $J_0$ is $\{P:PJ_0=J_0P\}$, the matrices $\begin{pmatrix}a&-b\\ b&a\end{pmatrix}$, which is the non-zero complex numbers $\mathbb{C}^{\times}=\mathrm{GL}_1(\mathbb{C})$.

**The dimension.** $\dim\mathrm{GL}_2(\mathbb{R})=4$ and $\dim\mathrm{GL}_1(\mathbb{C})=2$; the set of complex structures is a $2$-dimensional manifold embedded in the $3$-dimensional trace-zero subspace of $M_2(\mathbb{R})$ by the equation $a^{2}+bc=-1$.

**The two components.** $\mathrm{GL}_2(\mathbb{R})$ has two components and $\mathrm{GL}_1(\mathbb{C})$ is connected, so the space of complex structures has **two connected components**, distinguished by the orientation of the identification: $J$ and $-J$ are conjugate in $\mathrm{GL}_2(\mathbb{R})$ (e.g. by $\operatorname{diag}(1,-1)$), but they lie in different components and are swapped by every orientation-reversing map. Each component is diffeomorphic to $\mathrm{GL}_2^{+}(\mathbb{R})/\mathrm{GL}_1(\mathbb{C})$. The equation $a^{2}+bc=-1$ is a two-sheeted hyperboloid in the $(a,b,c)$-space (in the coordinates $a$, $b+c$, $b-c$: $a^{2}+\tfrac14(b+c)^{2}-\tfrac14(b-c)^{2}=-1$).

**The complex conjugation.** On $\mathbb{R}^{2}= \mathbb{C}$ with the standard complex structure $J_0$ (multiplication by $i$), the conjugate-linear maps satisfy $T J_0=-J_0T$; they carry $J_0$ to $-J_0$.

## $\mathbb{R}^{2}$ as a Complex Vector Space

**The complex scalar action.** A complex structure $J$ defines a scalar multiplication by $\mathbb{C}$: for $a+bi\in\mathbb{C}$ and $v\in\mathbb{R}^{2}$,
$$
(a+bi)\cdot v=av+b\,Jv .
$$
The vector space axioms follow from $J^{2}=-I$; $\mathbb{R}^{2}$ with $J$ is a complex vector space of dimension $1$, with basis $(v)$ any nonzero vector and $v,Jv$ the real basis.

**Proposition (all complex structures give isomorphic complex spaces).** For any two complex structures $J,J'$ the spaces $(\mathbb{R}^{2},J)$ and $(\mathbb{R}^{2},J')$ are isomorphic complex lines. Hence $\mathbb{R}^{2}$ with $J$ is $\mathbb{C}$ up to complex-linear isomorphism, and the choice of $J$ is the choice of a complex structure, not of a different complex vector space.

**The complexification.** $\mathbb{R}^{2}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}^{2}$, with $J$ extended complex-linearly; over $\mathbb{C}$ the operator $J_0$ diagonalises: the eigenvectors of $J_0$ are $e_1\mp i e_2$ with eigenvalues $\pm i$,
$$
J_0(e_1\mp ie_2)=\pm i(e_1\mp ie_2),
$$
so $\mathbb{C}^{2}$ is the sum of two complex lines, the $\pm i$ eigenspaces. This is the complexification of the real complex structure (*Extension of Scalars*).

## Forms and the Complex Structure

**The area form.** With the Euclidean inner product $\langle\ ,\ \rangle$ and the standard orientation,
$$
\langle Ju,v\rangle=\det(u,v)=\omega(u,v),\qquad \langle Ju,Jv\rangle=\langle u,v\rangle ,
$$
so $J$ is orthogonal and the area form is the inner product with $Ju$. Conversely, an orthogonal complex structure on $\mathbb{R}^{2}$ is one of the two rotations by $\pm\pi/2$, one per orientation: the orthogonal complex structures form the two-point set $\{J_0,-J_0\}=\mathrm{SO}(2)/\mathrm{U}(1)$.

**The classification of the orthogonal involutions.** The reflection $\operatorname{diag}(1,-1)$ and its conjugates fix a line; the complex structures $J$ are not involutions ($J^{2}=-I$) and are treated here, not in *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

**The relation to the two-dimensional algebras.** The algebra $\mathbb{C}$ with the product $(a+bi)(c+di)$ has the real module $\mathbb{R}^{2}$ on which multiplication by $i$ is the complex structure $J_0$. The algebra structure is extra data on the space and is treated in *Complex Numbers* and *The Three Two-Dimensional Associative Algebra Structures on $\mathbb{R}^{2}$*; here only the operator $J$ and the complex vector-space structure are treated.

**Summary.** A complex structure on $\mathbb{R}^{2}$ is a trace-zero matrix $J$ with $J^{2}=-I$, equivalently $a^{2}+bc=-1$; the set is the single $\mathrm{GL}_2(\mathbb{R})$-orbit $\mathrm{GL}_2(\mathbb{R})/\mathrm{GL}_1(\mathbb{C})$ of dimension $2$ and two components (the two orientations); each $J$ makes $\mathbb{R}^{2}$ a complex line, and all choices are isomorphic; the area form is $\omega(u,v)=\langle Ju,v\rangle$.
