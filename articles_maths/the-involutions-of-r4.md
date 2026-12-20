# __The Involutions of $\mathbb{R}^{4}$__

## Introduction

An involution of $\mathbb{R}^{4}$ is an endomorphism $A$ with $A^{2}=I$; it splits the space into the $+1$ and $-1$ eigenspaces and is classified by their dimensions. At $n=4$ the types are $(4,0)$, $(0,4)$, $(3,1)$, $(1,3)$ and $(2,2)$: the first two are $\pm I$, and the orthogonal cases are the hyperplane reflection, the half-turn about a line, and the involution fixing a plane and negating its orthogonal plane. This article treats the splitting, the classification, the spaces of involutions and the orthogonal ones. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

## The Splitting

**Definition.** $A\in\operatorname{End}(\mathbb{R}^{4})$ is an **involution** if $A^{2}=I$; then $A^{-1}=A$ and the minimal polynomial divides $x^{2}-1$.

**The eigenspaces.** $V_{+}=\ker(A-I)$ and $V_{-}=\ker(A+I)$; for every $x$,
$$
x=\tfrac12(x+Ax)+\tfrac12(x-Ax),\qquad \tfrac12(x+Ax)\in V_{+},\quad \tfrac12(x-Ax)\in V_{-},
$$
so $\mathbb{R}^{4}=V_{+}\oplus V_{-}$ uniquely; $V_{+}$ is the fixed space, and $A=-I$ on $V_{-}$.

**The type and invariants.** With $k=\dim V_{+}$, the **type** is $(k,4-k)$, and
$$
\operatorname{tr}A=2k-4,\qquad \det A=(-1)^{4-k},\qquad \operatorname{rank}(I+A)=k.
$$
The trace is $4,2,0,-2,-4$ for the types $(4,0)$, $(3,1)$, $(2,2)$, $(1,3)$, $(0,4)$; the determinant is $+1$ for $(4,0)$, $(2,2)$, $(0,4)$ and $-1$ for $(3,1)$, $(1,3)$. The idempotent $P=\tfrac12(I+A)$ projects onto $V_{+}$ along $V_{-}$ and $A=2P-I$.

## The Types and the Classification

**The five types.**
- $(4,0)$: $A=I$, fixed space $\mathbb{R}^{4}$;
- $(0,4)$: $A=-I$, fixed space $\{0\}$ (the central inversion, $\det=+1$);
- $(3,1)$: fixed hyperplane, negated line; in an adapted basis $\operatorname{diag}(1,1,1,-1)$;
- $(1,3)$: fixed line, negated hyperplane; adapted basis $\operatorname{diag}(1,-1,-1,-1)$;
- $(2,2)$: fixed plane, negated plane; adapted basis $\operatorname{diag}(1,1,-1,-1)$.

**The classification.** Two involutions of $\mathbb{R}^{4}$ are conjugate under $\mathrm{GL}_{4}(\mathbb{R})$ exactly when they have the same type. The pairs $(3,1)$ and $(1,3)$ are exchanged by $A\mapsto -A$, and the type $(2,2)$ is self-complementary; all three have determinant differing as above.

**The spaces of the non-central types.** An involution of type $(k,4-k)$ is an ordered pair $(V_{+},V_{-})$ of complementary subspaces of dimensions $k$ and $4-k$, so its space is
$$
\mathrm{GL}_{4}(\mathbb{R})/\bigl(\mathrm{GL}_{k}(\mathbb{R})\times\mathrm{GL}_{4-k}(\mathbb{R})\bigr),
$$
of dimension $2k(4-k)$: $6$ for $(3,1)$ and $(1,3)$, $8$ for $(2,2)$. Each is connected since $k(4-k)>0$. For $(2,2)$ the data is a pair of complementary planes: a plane $V_{+}$ (the Grassmannian $\operatorname{Gr}(2,4)$ of dimension $4$) and a plane $V_{-}$ transverse to it (the affine plane of dimension $4$), total $8$ (*The Subspaces of $\mathbb{R}^{4}$*).

**The equation in coordinates.** $A\neq\pm I$ with $A^{2}=I$ is $A=2P-I$ with $P$ an idempotent of rank $k$; the rank-$k$ idempotents are the projections onto a $k$-plane along a complement.

## The Orthogonal Involutions

**Orthogonal case.** Fix the Euclidean form. An involution is orthogonal iff $A^{\mathsf T}=A$, equivalently $V_{-}=V_{+}^{\perp}$. The orthogonal involutions of $\mathbb{R}^{4}$ are:
- $I$ of type $(4,0)$, $\det=+1$, and $-I$ of type $(0,4)$, $\det=+1$ (the central inversion, rotation by $\pi$ in every plane);
- the **reflection in a hyperplane** $H$: type $(3,1)$, $V_{+}=H$, $V_{-}=H^{\perp}$ the normal line, $\det=-1$; parametrised by $H\in\mathbb{RP}^{3}$;
- the involution fixing a line $L$ and negating $L^{\perp}$: type $(1,3)$, $\det=-1$; parametrised by $L\in\mathbb{RP}^{3}$ (it is the rotation by $\pi$ in the hyperplane $L^{\perp}$, with fixed line $L$);
- the involution fixing a plane $P$ and negating $P^{\perp}$: type $(2,2)$, $\det=+1$; parametrised by $P\in\operatorname{Gr}(2,4)$ (a rotation by $\pi$ in the plane $P^{\perp}$, with fixed plane $P$).

**The orthogonal list.** So the orthogonal involutions are $\pm I$ and three families parametrised by the projective space or the Grassmannian: the hyperplane reflections (determinant $-1$), the half-turns about a line, with $+1$ on the line and $-1$ on its orthogonal hyperplane (determinant $-1$), and the plane-negating involutions (determinant $+1$). An orthogonal involution of positive determinant with $\dim V_{-}=2$ is an element of $\mathrm{SO}(4)$ of order $2$ (*The Matrix Groups on $\mathbb{R}^{4}$*).

**The Lorentzian and split cases.** For the Lorentzian form of inertia $(3,1)$, a $G$-orthogonal involution has $V_{-}=V_{+}^{\perp_G}$: the reflection in a hyperplane $H$ with non-null normal line is $(3,1)$-orthogonal; the null line is self-orthogonal so the $(1,3)$ involution with $V_{+}$ a null line has $V_{-}$ the null hyperplane $V_{+}^{\perp}$; for the split form of inertia $(2,2)$ the null planes are totally isotropic and $P=P^{\perp}$, so the involution fixing a null plane negates the other null plane.

**Summary.** The involutions of $\mathbb{R}^{4}$ have types $(4,0)$ ($I$), $(0,4)$ ($-I$), $(3,1)$ (fixed hyperplane, negated line), $(1,3)$ (fixed line, negated hyperplane), $(2,2)$ (complementary planes); the non-central types form connected spaces of dimensions $6,6,8$; the orthogonal involutions are $\pm I$ and the families of hyperplane reflections, half-turns, and plane-negating involutions parametrised by $\mathbb{RP}^{3}$ and $\operatorname{Gr}(2,4)$.
