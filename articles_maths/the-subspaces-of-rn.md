# __The Subspaces of $\mathbb{R}^{n}$__

## Introduction

A subspace of $\mathbb{R}^{n}$ is a subset closed under addition and scalar multiplication. This article treats the lattice of subspaces under intersection and sum, the lines and hyperplanes, the Grassmannians, the flags and the coordinate subspaces. The space itself is *The n-Dimensional Real Vector Space*; the orthogonal complement needs the Euclidean form and belongs to the form article; the involutions associated with a splitting are *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

## Subspaces and the Lattice

**Definition.** A subset $U\subseteq\mathbb{R}^{n}$ is a **linear subspace** if $0\in U$ and $u,v\in U$, $\lambda\in\mathbb{R}$ imply $u+v\in U$ and $\lambda u\in U$. Equivalently, $U$ is the image of an injective linear map $\mathbb{R}^{k}\to\mathbb{R}^{n}$, or the kernel of a linear map $\mathbb{R}^{n}\to\mathbb{R}^{m}$, or the solution set of a homogeneous linear system.

**The span.** For a subset $S\subseteq\mathbb{R}^{n}$ the **span** $\operatorname{span} S$ is the set of finite linear combinations of elements of $S$; it is the smallest subspace containing $S$. If $S=\{v_1,\dots,v_k\}$ then $\operatorname{span}S=\{ \sum_i \lambda_i v_i:\lambda_i\in\mathbb{R}\}$ has dimension equal to the rank of the matrix with rows $v_i$.

**Intersection and sum.** The **sum** is $U+W=\{u+w:u\in U,\ w\in W\}$. Both $U\cap W$ and $U+W$ are subspaces, and the **modular identity**
$$
\dim(U+W)+\dim(U\cap W)=\dim U+\dim W
$$
holds. The set of subspaces, ordered by inclusion, is a lattice: the meet is $\cap$, the join is $+$, the least element is $\{0\}$ and the greatest is $\mathbb{R}^{n}$. The lattice is modular (the identity above) and is not distributive at $n\ge2$: the lines of $\mathbb{R}^{2}$ give a counterexample.

**Direct sums.** $U+W=U\oplus W$ when $U\cap W=\{0\}$, and then $\dim(U\oplus W)=\dim U+\dim W$. A decomposition $\mathbb{R}^{n}=U\oplus W$ is the data of complementary subspaces; it is the data of an involution by *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

**The dimension formula and the classification.** Two subspaces of the same dimension are carried one to the other by some $P\in\mathrm{GL}_n(\mathbb{R})$: if $u_1,\dots,u_k$ is a basis of $U$ and $v_1,\dots,v_k$ a basis of $U'$, both families extend to bases of $\mathbb{R}^{n}$ and the transition matrix maps one to the other. Hence the $\mathrm{GL}_n(\mathbb{R})$-orbits on the subspaces are exactly the dimensions $0,\dots,n$.

## Lines, Hyperplanes and the Dual

**Lines.** A 1-dimensional subspace is a **line** $\mathbb{R}u=\{tu:t\in\mathbb{R}\}$ for a nonzero $u$. The nonzero vectors of a line fall into two open rays; the line records the direction and not the sign. The lines form the real projective space $\mathbb{RP}^{n-1}$, the set of pairs $\{u,-u\}$ for $u\neq0$; the projective space of lines is treated in *The Compactifications of $\mathbb{R}^{n}$* and in *The Double Cover $S^{1}\to\mathbb{RP}^{1}$* for $n=2$.

**Hyperplanes.** An $(n-1)$-dimensional subspace is a **hyperplane**. A hyperplane is the kernel of a nonzero functional $f\in(\mathbb{R}^{n})^{*}$ and conversely; the functional is unique up to a nonzero scalar. Hyperplanes are the kernel of the determinant: for $u_1,\dots,u_{n-1}$ independent, the hyperplane they span is $\{x:\det(x,u_1,\dots,u_{n-1})=0\}$.

**The dual lattice.** The map $U\mapsto U^{\circ}=\{f\in(\mathbb{R}^{n})^{*}:f|_{U}=0\}$ reverses inclusions and satisfies $\dim U^{\circ}=n-\dim U$, $(U\cap W)^{\circ}=U^{\circ}+W^{\circ}$ and $(U+W)^{\circ}=U^{\circ}\cap W^{\circ}$: the lattice of subspaces of the dual is the order dual of the lattice of subspaces of $\mathbb{R}^{n}$.

## The Grassmannians and the Flags

**Grassmannian.** For $0\le k\le n$ the set $\operatorname{Gr}(k,n)$ of $k$-dimensional subspaces of $\mathbb{R}^{n}$ is a smooth compact manifold of dimension $k(n-k)$, on which $\mathrm{GL}_n(\mathbb{R})$ acts transitively with stabiliser the block-parabolic subgroup of matrices preserving a fixed $k$-plane (*Grassmannians and Stiefel Manifolds*). The special cases are $\operatorname{Gr}(1,n)=\mathbb{RP}^{n-1}$ and $\operatorname{Gr}(n-1,n)=(\mathbb{RP}^{n-1})^{*}$.

**The small cases.** $\operatorname{Gr}(1,2)=\mathbb{RP}^{1}\cong S^{1}$; $\operatorname{Gr}(1,3)=\mathbb{RP}^{2}$ and $\operatorname{Gr}(2,3)\cong\mathbb{RP}^{2}$ by the orthogonal complement of the Euclidean form (as abstract manifolds; the duality uses the form). $\operatorname{Gr}(2,4)$ is the Klein quadric in $\mathbb{P}^{5}$ (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

**Flags.** A **flag** is a chain $U_1\subset U_2\subset\dots\subset U_k$ of subspaces; the **full flag** has dimensions $1,2,\dots,n-1$. For a basis $v_1,\dots,v_n$ the flag $U_j=\operatorname{span}(v_1,\dots,v_j)$ is the **coordinate flag**; the set of full flags is the homogeneous space $\mathrm{GL}_n(\mathbb{R})/B$ where $B$ is the upper triangular subgroup, of dimension $n(n-1)/2$, and is the real flag manifold (*Flag Manifolds*).

**The Schubert cells.** Fix a full coordinate flag $0=F_0\subset F_1\subset\dots\subset F_n=\mathbb{R}^{n}$. For a $k$-plane $U$ the intersection dimensions $\dim(U\cap F_j)$ give a word $0\le a_1\le\dots\le a_k\le n$; each word defines a **Schubert cell** of codimension $\sum_i (n-k+i-a_i)$, and the cells partition $\operatorname{Gr}(k,n)$. The cell count is the Gaussian binomial coefficient, and $\chi(\operatorname{Gr}(k,n))=\binom{n}{k}$.

## The Subspaces of $\mathbb{R}^{2}$, $\mathbb{R}^{3}$, $\mathbb{R}^{4}$

**$\mathbb{R}^{2}$.** The subspaces are $\{0\}$, the lines $\mathbb{RP}^{1}$, and $\mathbb{R}^{2}$. Every nonzero subspace is a line or the whole space; a line is the kernel of a nonzero functional and the span of a nonzero vector.

**$\mathbb{R}^{3}$.** The subspaces are $\{0\}$, the lines (a copy of $\mathbb{RP}^{2}$), the planes (a copy of $\mathbb{RP}^{2}$ by the dual), and $\mathbb{R}^{3}$. Two distinct planes in $\mathbb{R}^{3}$ always meet in a line, because $\dim(U\cap W)=\dim U+\dim W-\dim(U+W)\ge 2+2-3=1$. Distinct lines meet in $\{0\}$ or coincide.

**$\mathbb{R}^{4}$.** The subspaces are $\{0\}$, the lines ($\mathbb{RP}^{3}$), the planes ($\operatorname{Gr}(2,4)$), the hyperplanes ($\mathbb{RP}^{3}$ by the dual), and $\mathbb{R}^{4}$. Two distinct 2-planes meet in $\{0\}$ or in a line; the planes containing a fixed line form the lines of the quotient $\mathbb{R}^{4}/U\cong\mathbb{R}^{3}$.

**The real subspaces of $\mathbb{C}^{n}$.** $\mathbb{C}^{n}$ is the real space $\mathbb{R}^{2n}$; a real subspace of $\mathbb{C}^{n}$ is an $\mathbb{R}$-subspace of $\mathbb{R}^{2n}$, not necessarily $\mathbb{C}$-linear. A subspace $U\subseteq\mathbb{R}^{2n}$ is **$J$-invariant** if the complex structure $J$ of $\mathbb{C}^{n}$ preserves it, and exactly then is it a complex subspace; the $J$-invariant subspaces of $\mathbb{R}^{2}$ are $\{0\}$ and $\mathbb{R}^{2}$ (*The Complex Structures on $\mathbb{R}^{2}$*).

## The Orthogonal Complement

When the Euclidean form is fixed, the **orthogonal complement** of $U$ is $U^{\perp}=\{x:\langle x,u\rangle=0\ \forall u\in U\}$. Then $\dim U^{\perp}=n-\dim U$, $\mathbb{R}^{n}=U\oplus U^{\perp}$, and $(U^{\perp})^{\perp}=U$. The map $U\mapsto U^{\perp}$ identifies $\operatorname{Gr}(k,n)$ with $\operatorname{Gr}(n-k,n)$ and is the source of the duality of the small cases above; the complement is not intrinsic to the space and changes with the form (*Bilinear Forms*, *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*).

**Summary.** The subspaces of $\mathbb{R}^{n}$ form a modular lattice under intersection and sum, with the dimension formula; they are classified by dimension under $\mathrm{GL}_n(\mathbb{R})$; the $k$-planes form the Grassmannian $\operatorname{Gr}(k,n)$ with its Schubert cell decomposition, the flags form the flag manifold, and the hyperplane and the line are described by the dual.
