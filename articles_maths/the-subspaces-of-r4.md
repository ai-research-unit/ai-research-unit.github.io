# __The Subspaces of $\mathbb{R}^{4}$__

## Introduction

The subspaces of $\mathbb{R}^{4}$ are $\{0\}$, the lines, the planes, the hyperplanes and $\mathbb{R}^{4}$; the lines and the hyperplanes are parametrised by $\mathbb{RP}^{3}$, and the planes by the four-dimensional Grassmannian $\operatorname{Gr}(2,4)$. This article treats the lattice, the incidence of the subspaces, the Grassmannians, the orthogonal and isotropic subspaces. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *The Subspaces of $\mathbb{R}^{n}$*.

## The Lattice of Subspaces

**The list.** By dimension: $\{0\}$; a **line** (dimension $1$); a **plane** (dimension $2$); a **hyperplane** (dimension $3$); $\mathbb{R}^{4}$. The dimensions are $0,1,2,3,4$.

**Intersection and sum.** The dimension formula $\dim(U+W)+\dim(U\cap W)=\dim U+\dim W$ gives:
- two planes: the intersection can be $\{0\}$ (then $U+W=\mathbb{R}^{4}$), a line, or a plane (then $U=W$);
- a line and a plane: intersection $\{0\}$ or the line (if contained), sum of dimension $3$ or $2$;
- two hyperplanes: intersection a plane (dimension $3+3-4=2$), sum $\mathbb{R}^{4}$;
- a plane and a hyperplane: intersection a line or the plane; sum $\mathbb{R}^{4}$ if the intersection is a line;
- a line and a hyperplane: intersection $\{0\}$ or the line; sum $\mathbb{R}^{4}$ or the hyperplane.

**The dimension forcing intersections.** Two subspaces with $\dim U+\dim W>4$ intersect nontrivially; two planes ($2+2=4$) can be disjoint, unlike two planes in $\mathbb{R}^{3}$ which always meet in a line.

**Direct sums.** $\mathbb{R}^{4}=U\oplus W$ with $\dim U+\dim W=4$: a line and a hyperplane transverse, two complementary planes, a plane and a hyperplane... e.g. $\dim 2+2$: two planes with $U\cap W=\{0\}$; $\dim 1+3$: a line and a hyperplane not containing it.

**Spans and independence.** A nonzero vector spans a line; two independent vectors span a plane; three independent vectors span a hyperplane; four span $\mathbb{R}^{4}$ iff $\det(u,v,w,z)\neq0$.

## Lines, Planes, the Dual and the Incidence

**Lines and hyperplanes.** The lines form $\mathbb{RP}^{3}=\operatorname{Gr}(1,4)$, of dimension $3$; the hyperplanes are the kernels of the nonzero functionals and form the dual $\mathbb{RP}^{3}=\operatorname{Gr}(3,4)$. The annihilator $U^{\circ}$ has dimension $4-\dim U$: a line annihilates a hyperplane of functionals, a hyperplane annihilates a line, a plane annihilates a plane.

**The planes.** The Grassmannian $\operatorname{Gr}(2,4)$ has dimension $2\cdot2=4$; it is the Klein quadric in $\mathbb{P}(\Lambda^{2}\mathbb{R}^{4})=\mathbb{P}^{5}$, the set of decomposable $2$-vectors modulo scalars: $\operatorname{Gr}(2,4)\subset\mathbb{P}^{5}$ is a smooth quadric of dimension $4$, defined by the Plücker form of signature $(3,3)$ (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

**The incidence.** Two planes in $\mathbb{R}^{4}$ meet in a point (generically), in a line, or coincide; they meet in a line exactly when they are distinct planes inside a common hyperplane $H$, and a pair meeting in a line is carried by a flag $(L,H)$ with $L\subset H$, the two planes being distinct planes of $H$ through $L$. Two hyperplanes meet in a plane; a line and a hyperplane either lie or meet in a point; a plane and a hyperplane meet in a line (dimension $2+3-4=1$). In $\mathbb{RP}^{4}$ every two planes meet ($2+2-4=0$), unlike in $\mathbb{R}^{4}$.

**Flags.** A **full flag** is $0\subset L\subset P\subset H\subset\mathbb{R}^{4}$ with $L$ a line in a plane in a hyperplane; the flag manifold has dimension $1+1+1=3$.

## The Grassmannians, Orthogonality and Isotropy

**The Grassmannians.** $\operatorname{Gr}(1,4)=\mathbb{RP}^{3}$ (dimension $3$); $\operatorname{Gr}(2,4)$ (dimension $4$); $\operatorname{Gr}(3,4)=\mathbb{RP}^{3}$ (dimension $3$, dual to $\operatorname{Gr}(1,4)$); $\operatorname{Gr}(4,4)$ a point.

**The orthogonal complement.** For the Euclidean form of inertia $(4,0)$ the complement $U^{\perp}$ has dimension $4-\dim U$: a line $\leftrightarrow$ hyperplane, a plane $\leftrightarrow$ plane; $\mathbb{R}^{4}=U\oplus U^{\perp}$ for every subspace; no nonzero isotropic vectors.

**The Lorentzian form of inertia $(3,1)$.** The isotropic vectors form the **null cone** over $S^{2}$; the maximal totally isotropic subspaces are the null lines (dimension $1$, since $\min(3,1)=1$); the null (degenerate) planes are the $2$-planes containing a null line, and the null hyperplanes are those containing a null line.

**The split form of inertia $(2,2)$.** The maximal totally isotropic subspaces have dimension $2$: the **null planes**, which form two families (the two rulings of the quadric); every null line lies in one plane of each family. The form has isotropic subspaces of every dimension up to $2$.

**The Euclidean forms of inertia $(4,0)$.** No nonzero isotropic subspace; the $G$-orthogonal complement of a plane is a plane, and the decomposition $\mathbb{R}^{4}=P\oplus P^{\perp}$ holds for every plane.

**Summary.** The subspaces of $\mathbb{R}^{4}$ are $\{0\}$, the lines ($\mathbb{RP}^{3}$), the planes ($\operatorname{Gr}(2,4)$, dimension $4$, the Klein quadric in $\mathbb{P}^{5}$), the hyperplanes ($\mathbb{RP}^{3}$) and $\mathbb{R}^{4}$; two planes can be disjoint; for the Euclidean form the complement of a plane is a plane with no isotropic vectors; for $(3,1)$ the maximally isotropic subspaces are the null lines; for $(2,2)$ the null planes form two families.
