# __The Subspaces of $\mathbb{R}^{3}$__

## Introduction

The subspaces of $\mathbb{R}^{3}$ are $\{0\}$, the lines, the planes and $\mathbb{R}^{3}$; they form a lattice with the dimension formula, and the lines and the planes are each parametrised by $\mathbb{RP}^{2}$ (the planes by the dual). This article treats the lattice, the line–plane incidence, the Grassmannians, the orthogonal and isotropic subspaces. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *The Subspaces of $\mathbb{R}^{n}$*.

## The Lattice of Subspaces

**The list.** By dimension, a subspace of $\mathbb{R}^{3}$ is: $\{0\}$; a **line** $\mathbb{R}u$, of dimension $1$; a **plane** (a $2$-dimensional subspace, a hyperplane); or $\mathbb{R}^{3}$ itself.

**Intersection and sum.** The dimension formula $\dim(U+W)+\dim(U\cap W)=\dim U+\dim W$ gives the cases:
- two distinct lines: $\dim$ sum $2$ (if they meet only in $0$, they span a plane) or $1$ (if equal);
- a line and a plane: either the line lies in the plane (dimensions $1$, sum $2$) or the line meets the plane in $\{0\}$ and $U+W=\mathbb{R}^{3}$ (intersection $0$, sum $3$);
- two distinct planes: the intersection is a line, and the sum is $\mathbb{R}^{3}$ (from $2+2-1=3$);
- a plane and a line not contained in it generate the space.

**Direct sums.** $\mathbb{R}^{3}=U\oplus W$ with $\dim U+\dim W=3$: the possibilities are a line and a plane transverse to it (intersection $\{0\}$), or $\{0\}$ and $\mathbb{R}^{3}$. A line and a plane with a nonzero intersection do not form a direct sum.

**Spans and independence.** A nonzero vector spans a line; two independent vectors span a plane; three vectors span $\mathbb{R}^{3}$ iff $\det(u,v,w)\neq0$.

## Lines, Planes, the Dual and the Incidence

**Lines.** The lines are the $1$-dimensional subspaces; the set of lines is the real projective plane $\mathbb{RP}^{2}=\operatorname{Gr}(1,3)$, the quotient of $S^{2}$ by $\pm1$, of dimension $2$.

**Planes and functionals.** Every plane is $\ker f$ for a nonzero $f\in(\mathbb{R}^{3})^{*}$, unique up to scalar: the planes correspond to the dual plane $\mathbb{RP}^{2}$ by the map $f\mapsto\ker f$. The Grassmannian $\operatorname{Gr}(2,3)$ is also $\mathbb{RP}^{2}$.

**The dual lattice and the annihilators.** For a subspace $U$, $U^{\circ}=\{f:f|_{U}=0\}$ has dimension $3-\dim U$: a line annihilates a plane (a pencil of functionals), a plane annihilates a line, $\{0\}$ annihilates all of $(\mathbb{R}^{3})^{*}$. The correspondence $U\mapsto U^{\circ}$ reverses inclusions: line $\leftrightarrow$ plane, and $U\subset W$ iff $W^{\circ}\subset U^{\circ}$.

**Line–plane incidence.** For a line $L=\mathbb{R}u$ and a plane $H=\ker f$: $L\subset H$ iff $f(u)=0$; $L\cap H=\{0\}$ iff $f(u)\neq0$, in which case $L\oplus H=\mathbb{R}^{3}$. Two planes always meet in a line (in $\mathbb{R}^{3}$, not in $\mathbb{R}^{2}$); two lines either meet in a point, are equal, or are skew (no common point; no plane contains both).

**The Cauchy–Schwarz inequality for subspaces.** Two subspaces of dimensions $d_{1},d_{2}$ with $d_{1}+d_{2}>3$ intersect nontrivially; two lines in $\mathbb{R}^{3}$ can be skew, since $1+1\le3$.

## The Grassmannians, Flags and Orthogonality

**The Grassmannians.** $\operatorname{Gr}(1,3)=\mathbb{RP}^{2}$ and $\operatorname{Gr}(2,3)=\mathbb{RP}^{2}$ (dual), both compact $2$-manifolds; $\operatorname{Gr}(3,3)$ is a point. The incidence pairs $(L,H)$ with $L\subset H$ form the projective flag manifold $(\mathbb{RP}^{2})^{*}$-bundle over $\mathbb{RP}^{2}$, of dimension $3$.

**Flags.** A **full flag** is $0\subset L\subset H\subset\mathbb{R}^{3}$ with $L$ a line in a plane $H$; the set of full flags has dimension $1+1=2$ (a choice of $L$ in $H$ is $\mathbb{RP}^{1}$, plus the plane $\mathbb{RP}^{2}$).

**The orthogonal complement.** For the Euclidean form ($G=I$) the orthogonal complement $U^{\perp}$ has dimension $3-\dim U$:
- a line $L$: $L^{\perp}$ is a plane, $\mathbb{R}^{3}=L\oplus L^{\perp}$;
- a plane $H$: $H^{\perp}$ is a line, the **normal** of the plane; $\mathbb{R}^{3}=H\oplus H^{\perp}$;
- no nonzero subspace is isotropic, since $q$ is positive definite.

**The Lorentzian form of inertia $(2,1)$.** The isotropic vectors form the **null cone** $\{q=0\}$, a double cone with vertex $0$; the **null lines** are the generators of the cone, each equal to its own orthogonal complement ($L=L^{\perp}$). A plane is **null** (degenerate) when it contains a null line; a plane of signature $(1,1)$ contains two null lines. Maximal totally isotropic subspaces are the null lines.

**Summary.** The subspaces of $\mathbb{R}^{3}$ are $\{0\}$, the lines ($\mathbb{RP}^{2}$), the planes ($\mathbb{RP}^{2}$ by duality) and $\mathbb{R}^{3}$; two planes meet in a line, two lines can be skew; a plane is the kernel of a functional; for the Euclidean form the orthogonal complement of a line is a plane and of a plane a line, with no nonzero isotropic vectors; for the Lorentzian $(2,1)$ the null lines are self-orthogonal.
