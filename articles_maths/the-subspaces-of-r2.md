# __The Subspaces of $\mathbb{R}^{2}$__

## Introduction

The subspaces of $\mathbb{R}^{2}$ are only three kinds: $\{0\}$, the lines through the origin, and the whole plane. This article treats the lattice of subspaces, the dimension formula, the parametrisation of the lines by $\mathbb{RP}^{1}$, the dual and the orthogonal complements. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *The Subspaces of $\mathbb{R}^{n}$*.

## The Lattice of Subspaces

**Definition.** A subset $U\subseteq\mathbb{R}^{2}$ is a **linear subspace** if $0\in U$ and $u,v\in U$, $\lambda\in\mathbb{R}$ imply $u+v\in U$ and $\lambda u\in U$.

**The list.** By dimension, a subspace of $\mathbb{R}^{2}$ is:
- $\{0\}$, of dimension $0$;
- a **line** $\mathbb{R}u=\{tu:t\in\mathbb{R}\}$ for a nonzero $u$, of dimension $1$;
- $\mathbb{R}^{2}$ itself, of dimension $2$.

**Intersection and sum.** For subspaces $U,W$ the sum is $U+W=\{u+w\}$; the dimension formula
$$
\dim(U+W)+\dim(U\cap W)=\dim U+\dim W
$$
gives the cases at $n=2$: two distinct lines have $U\cap W=\{0\}$ and $U+W=\mathbb{R}^{2}$; a line and the plane sum to the plane with intersection the line; a line contained in a line is equal to it. The subspaces form a lattice under $\cap$ and $+$, with least element $\{0\}$ and greatest element $\mathbb{R}^{2}$.

**Direct sums.** $\mathbb{R}^{2}=U\oplus W$ when $U\cap W=\{0\}$; the possibilities are $U$ a line and $W$ a distinct line, or one of the summands $\{0\}$ and the other $\mathbb{R}^{2}$. A decomposition into two lines is the data of two complementary lines (a **pair of axes**).

**Spans and linear independence.** A nonzero vector spans a line; two vectors span $\mathbb{R}^{2}$ exactly when they are linearly independent, i.e. $\det(u,v)\neq0$.

## Lines, the Dual and the Parametrisation

**Lines and functionals.** Every line is $\ker f$ for a nonzero $f\in(\mathbb{R}^{2})^{*}$, and $f$ is unique up to a nonzero scalar. In coordinates, the line $\{a_{1}x_{1}+a_{2}x_{2}=0\}$ for $(a_{1},a_{2})\neq(0,0)$. The map $f\mapsto\ker f$ sends the projective class of $f$ to the line, a bijection $\mathbb{RP}^{1}\to$ \{lines\}.

**The space of lines.** The lines of $\mathbb{R}^{2}$ form the **real projective line** $\mathbb{RP}^{1}=\{ \mathbb{R}u:u\ne0\}$, the quotient of $S^{1}$ by $u\sim -u$; it is a circle, $\mathbb{RP}^{1}\cong S^{1}$ (*The Double Cover $S^{1}\to\mathbb{RP}^{1}$*). The Grassmannian is $\operatorname{Gr}(1,2)=\mathbb{RP}^{1}$ of dimension $1$, and $\operatorname{Gr}(2,2)$ is a point.

**The dual lattice.** For a subspace $U$ the annihilator is $U^{\circ}=\{f\in(\mathbb{R}^{2})^{*}:f|_{U}=0\}$; it reverses inclusions and $\dim U^{\circ}=2-\dim U$. So the annihilator of a line is a line in the dual plane, that of $\{0\}$ is the whole dual, that of $\mathbb{R}^{2}$ is $\{0\}$.

## Flags, Orthogonal Complements and the Forms

**Flags.** A **full flag** is $0\subset U_{1}\subset\mathbb{R}^{2}$ with $U_{1}$ a line; the set of full flags is the space of lines, $\mathbb{RP}^{1}$.

**The orthogonal complement.** Given a nondegenerate symmetric form $G$ of inertia $(2,0)$ or $(1,1)$, the $G$-orthogonal complement of a line $U=\mathbb{R}u$ is $U^{\perp}=\{x:b_{G}(x,u)=0\}$, a line; $U\perp U$ exactly when $u$ is **isotropic**, $q_{G}(u)=0$.
- Inertia $(2,0)$: no nonzero isotropic vector, $U\cap U^{\perp}=\{0\}$ and $\mathbb{R}^{2}=U\oplus U^{\perp}$ for every line; the orthogonal complement is the Euclidean perpendicular (*The Euclidean Plane*).
- Inertia $(1,1)$: two isotropic lines, the **null directions**, each equal to its own orthogonal complement; for a non-null line $U$, $\mathbb{R}^{2}=U\oplus U^{\perp}$ still holds, and for $U$ null, $U=U^{\perp}$ and $U$ is the only line orthogonal to itself (*The Lorentzian Plane*).

**Summary.** The subspaces of $\mathbb{R}^{2}$ are $\{0\}$, the lines and $\mathbb{R}^{2}$; the lines form $\mathbb{RP}^{1}\cong S^{1}$ and are the kernels of the nonzero functionals; the dimension formula governs the lattice; for a form of inertia $(2,0)$ the orthogonal complement is a line transverse to the given one for every line, while for inertia $(1,1)$ the two null lines are self-orthogonal.
