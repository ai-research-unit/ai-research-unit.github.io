# __The Involutions of $\mathbb{R}^{3}$__

## Introduction

An involution of $\mathbb{R}^{3}$ is an endomorphism $A$ with $A^{2}=I$; it splits the space into the $+1$ and $-1$ eigenspaces and is classified by their dimensions. At $n=3$ the types are $(3,0)$, $(0,3)$, $(2,1)$ and $(1,2)$: the first two are $\pm I$, and the other two are the plane reflection and the half-turn about a line in the orthogonal case. This article treats the splitting, the classification, the spaces of involutions and the orthogonal ones. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

## The Splitting

**Definition.** $A\in\operatorname{End}(\mathbb{R}^{3})$ is an **involution** if $A^{2}=I$; then $A^{-1}=A$ and the minimal polynomial divides $x^{2}-1$.

**The eigenspaces.** $V_{+}=\ker(A-I)$ and $V_{-}=\ker(A+I)$; for every $x$,
$$
x=\tfrac12(x+Ax)+\tfrac12(x-Ax),\qquad \tfrac12(x+Ax)\in V_{+},\quad \tfrac12(x-Ax)\in V_{-},
$$
so $\mathbb{R}^{3}=V_{+}\oplus V_{-}$ uniquely; $V_{+}$ is the fixed space and $A=-I$ on $V_{-}$.

**The type and the invariants.** With $k=\dim V_{+}$, the **type** is $(k,3-k)$, and
$$
\operatorname{tr}A=2k-3,\qquad \det A=(-1)^{3-k},\qquad \operatorname{rank}(I+A)=k.
$$
The trace is $3,1,-1,-3$ for the types $(3,0)$, $(2,1)$, $(1,2)$, $(0,3)$. The idempotent $P=\tfrac12(I+A)$ projects onto $V_{+}$ along $V_{-}$ and $A=2P-I$.

## The Types and the Classification

**The four types.**
- $(3,0)$: $A=I$, fixed space $\mathbb{R}^{3}$;
- $(0,3)$: $A=-I$, fixed space $\{0\}$;
- $(2,1)$: fixed plane $V_{+}$, negated line $V_{-}$, $\dim V_{-}=1$; in a basis adapted to the decomposition, $\operatorname{diag}(1,1,-1)$;
- $(1,2)$: fixed line $V_{+}$, negated plane $V_{-}$, $\dim V_{-}=2$; in a basis adapted, $\operatorname{diag}(1,-1,-1)$.

**The classification.** Two involutions of $\mathbb{R}^{3}$ are conjugate under $\mathrm{GL}_{3}(\mathbb{R})$ exactly when they have the same type. The types $(2,1)$ and $(1,2)$ are complementary: $-A$ exchanges them, and for $A$ of type $(2,1)$, $-A$ has type $(1,2)$; they are not conjugate since the trace differs.

**The spaces of type $(2,1)$ and $(1,2)$.** An involution of type $(2,1)$ is an ordered pair $(H,L)$ with $H$ a plane, $L$ a line and $H\cap L=\{0\}$ (a complement of $H$), so the space is
$$
\mathrm{GL}_{3}(\mathbb{R})/\bigl(\mathrm{GL}_{2}(\mathbb{R})\times\mathrm{GL}_{1}(\mathbb{R})\bigr),
$$
of dimension $9-(4+1)=4=2k(n-k)$ with $k=2$, and it is connected ($k(n-k)=2>0$). The type $(1,2)$ is the same with $(L,H)$ exchanged. The pair $(H,L)$ with $L$ a complement of $H$: choosing $H$ is $\mathbb{RP}^{2}$ (dimension $2$) and choosing a line transverse to it in the affine plane $L$ is a point of the dual affine plane (dimension $2$), total $4$.

**The equation in coordinates.** A matrix $A\neq\pm I$ with $A^{2}=I$ satisfies $A=2P-I$ with $P$ a rank-$1$ or rank-$2$ idempotent; the rank-$2$ idempotents are the projections onto a plane along a line, a $4$-dimensional family.

## The Orthogonal Involutions

**Orthogonal case.** Fix the Euclidean form. An involution is orthogonal iff $A^{\mathsf T}=A$, equivalently $V_{-}=V_{+}^{\perp}$. The orthogonal involutions of $\mathbb{R}^{3}$ are:
- $I$ of type $(3,0)$, $\det=+1$;
- $-I$ of type $(0,3)$, $\det=-1$ (the central inversion, rotation by $\pi$ in every plane);
- the **reflection in a plane** $H$: type $(2,1)$, $V_{+}=H$, $V_{-}=H^{\perp}$ the normal line, $\det=-1$; parametrised by $H\in\mathbb{RP}^{2}$;
- the **half-turn (rotation by $\pi$) about a line** $L$: type $(1,2)$, $V_{+}=L$, $V_{-}=L^{\perp}$ the plane, $\det=+1$; parametrised by $L\in\mathbb{RP}^{2}$.

**The orthogonal list.** So the orthogonal involutions are $\pm I$ and the two families parametrised by the projective plane: the reflections in planes (determinant $-1$) and the half-turns about lines (determinant $+1$). The orthogonal involution of type $(1,2)$ is a rotation, element of $\mathrm{SO}(3)$ of order $2$, with axis the line $L$ (*The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*).

**The hyperbolic case.** For the Lorentzian form of inertia $(2,1)$, a $G$-orthogonal involution satisfies $A^{\mathsf T}GA=G$ and $V_{-}=V_{+}^{\perp_G}$. The reflection in a non-null plane or the half-turn about a non-null line are orthogonal; the null line is self-orthogonal, so the $(1,2)$ type with $V_{+}$ null has $V_{-}=V_{+}^{\perp}=V_{+}$, impossible dimension $1$ vs $2$: the plane $V_{-}$ must be the null plane, and $A$ acts as $-1$ on it.

**Summary.** The involutions of $\mathbb{R}^{3}$ have types $(3,0)$ ($I$), $(0,3)$ ($-I$), $(2,1)$ (fixed plane, negated line; the orthogonal one is the reflection in that plane) and $(1,2)$ (fixed line, negated plane; the orthogonal one is the half-turn about that line); the non-central types form a connected $4$-dimensional space; the orthogonal involutions are $\pm I$ and the two $\mathbb{RP}^{2}$ families of reflections and half-turns.
