# __The Involutions of $\mathbb{R}^{2}$__

## Introduction

An involution of $\mathbb{R}^{2}$ is an endomorphism $A$ with $A^{2}=I$. It splits the plane into the $+1$ and $-1$ eigenspaces, and at $n=2$ there are only three types: $(2,0)$, $(0,2)$ and $(1,1)$. This article treats the splitting, the classification, the space of involutions of type $(1,1)$ and the orthogonal involutions. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

## The Splitting

**Definition.** $A\in\operatorname{End}(\mathbb{R}^{2})$ is an **involution** if $A^{2}=I$; then $A^{-1}=A$ and the minimal polynomial divides $x^{2}-1=(x-1)(x+1)$.

**The eigenspaces.** $V_{+}=\ker(A-I)$, $V_{-}=\ker(A+I)$; for every $x$,
$$
x=\tfrac12(x+Ax)+\tfrac12(x-Ax),\qquad \tfrac12(x+Ax)\in V_{+},\quad \tfrac12(x-Ax)\in V_{-},
$$
so $\mathbb{R}^{2}=V_{+}\oplus V_{-}$ and the decomposition is unique. The fixed space is $V_{+}$; on $V_{-}$ the map is $-I$.

**The projection and the invariants.** $P=\tfrac12(I+A)$ is the projection onto $V_{+}$ along $V_{-}$ and $A=2P-I$. With $k=\dim V_{+}$ the **type** is $(k,2-k)$, and
$$
\operatorname{tr}A=2k-2,\qquad \det A=(-1)^{2-k},\qquad \operatorname{rank}(I+A)=k.
$$
Thus the trace and the determinant determine the type; at $n=2$ the trace is $2,0,-2$ for the types $(2,0)$, $(1,1)$, $(0,2)$.

## The Types and the Classification

**The three types.**
- $(2,0)$: $A=I$, fixed space $\mathbb{R}^{2}$;
- $(0,2)$: $A=-I$, fixed space $\{0\}$ (the rotation by $\pi$);
- $(1,1)$: $V_{+}$ a line and $V_{-}$ a complementary line; in a basis adapted to the pair, $A=\operatorname{diag}(1,-1)$.

**The classification.** Two involutions of $\mathbb{R}^{2}$ are conjugate under $\mathrm{GL}_{2}(\mathbb{R})$ exactly when they have the same type: $I$ and $-I$ are single points, and every $(1,1)$ involution is $\mathrm{GL}_{2}(\mathbb{R})$-conjugate to $\operatorname{diag}(1,-1)$.

**The space of type $(1,1)$.** Such an involution is the same thing as an ordered pair $(V_{+},V_{-})$ of distinct lines (a decomposition of the plane). The set of pairs of distinct lines is
$$
\mathrm{GL}_{2}(\mathbb{R})/\bigl(\mathrm{GL}_{1}(\mathbb{R})\times\mathrm{GL}_{1}(\mathbb{R})\bigr)=\mathrm{GL}_{2}(\mathbb{R})/\bigl(\mathbb{R}^{\times}\times\mathbb{R}^{\times}\bigr),
$$
of dimension $4-2=2$; it is the complement of the diagonal in $\mathbb{RP}^{1}\times\mathbb{RP}^{1}$, homeomorphic to $S^{1}\times\mathbb{R}$, connected.

**The equation in coordinates.** If $A=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$ with $A^{2}=I$ and $A\neq\pm I$, then $d=-a$, $a^{2}+bc=1$ and $A=\begin{pmatrix}a&b\\ c&-a\end{pmatrix}$; the condition $a^{2}+bc=1$ cuts a quadric in the $4$-dimensional space $\operatorname{End}(\mathbb{R}^{2})$.

## The Orthogonal Involutions

**Orthogonal case.** Fix the Euclidean form. An involution is orthogonal when $A^{\mathsf T}=A$, equivalently $A^{\mathsf T}A=I$, and then $V_{-}=V_{+}^{\perp}$: since $A$ is symmetric, its eigenspaces are orthogonal. The orthogonal involutions of $\mathbb{R}^{2}$ are:
- $I$ of type $(2,0)$ and $-I$ of type $(0,2)$ (both of determinant $+1$);
- the reflections in a line: type $(1,1)$ with $V_{+}$ the line of reflection and $V_{-}$ its perpendicular, determinant $-1$; they are parametrised by the line, i.e. by $\mathbb{RP}^{1}\cong S^{1}$.

**The determinant and the orientation.** $\det A=+1$ for $I$ and $-I$ (rotations by $0$ and $\pi$), and $\det A=-1$ for every $(1,1)$ orthogonal involution (a reflection reverses the orientation). So the orthogonal involutions are exactly the two central elements of $\mathrm{SO}(2)$ and the elements of $\mathrm{O}(2)\setminus\mathrm{SO}(2)$ of order $2$.

**The hyperbolic case.** Fix the Lorentzian form of inertia $(1,1)$. The $G$-orthogonal involutions satisfy $A^{\mathsf T}GA=G$; the type $(1,1)$ cases have fixed non-null line $V_{+}$ and $V_{-}=V_{+}^{\perp}$ the other non-null line; a null line $L$ is isotropic with $L^{\perp}=L$, so no $G$-orthogonal involution has a null eigenspace (*The Lorentzian Plane*).

**Summary.** The involutions of $\mathbb{R}^{2}$ have types $(2,0)$ ($I$), $(0,2)$ ($-I$), $(1,1)$ (a splitting into two complementary lines); the type $(1,1)$ ones form a connected $2$-dimensional space $S^{1}\times\mathbb{R}$; the orthogonal $(1,1)$ involutions are the reflections in a line, parametrised by $\mathbb{RP}^{1}$.
