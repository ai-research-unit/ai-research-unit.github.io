# __The Compactifications of $\mathbb{R}^{n}$__

## Introduction

A compactification of $\mathbb{R}^{n}$ is a compact Hausdorff space containing a dense copy of $\mathbb{R}^{n}$. This article treats the two standard ones: the **one-point compactification**, which is the sphere $S^{n}$, and the **projective compactification**, which is the real projective space $\mathbb{RP}^{n}=\mathbb{R}^{n}\cup\mathbb{RP}^{n-1}$. The topology of the space is *The Topology of $\mathbb{R}^{n}$*; the sphere $S^{2}$ and $S^{3}$ are in the R categories; the projective space as a manifold is *Projective Geometry*; the general theory of compactifications is *Compactifications*.

## The One-Point Compactification

**Definition.** For a locally compact Hausdorff space $X$ the **one-point compactification** (Alexandroff compactification) is $X^{+}=X\cup\{\infty\}$ with the open sets of $X$ together with the sets $U\ni\infty$ with $X\setminus U$ compact.

**Proposition (the axioms).** For locally compact non-compact Hausdorff $X$, the space $X^{+}$ is compact and Hausdorff, $X$ is open dense in $X^{+}$, and $X^{+}$ has one more point.

*Proof.* An open cover of $X^{+}$ contains a neighbourhood $U$ of $\infty$ with $X\setminus U$ compact; finitely many members cover $X\setminus U$; together with $U$ they cover $X^{+}$. For Hausdorff separation of $x\neq\infty$ from $\infty$: take a compact neighbourhood $K$ of $x$; then $X\setminus K$ is a neighbourhood of $\infty$ disjoint from the interior of $K$. Density: a neighbourhood of $\infty$ has compact complement, not all of $X$.

**Theorem (the one-point compactification of $\mathbb{R}^{n}$ is $S^{n}$).** There is a homeomorphism
$$
(\mathbb{R}^{n})^{+}\xrightarrow{\ \sim\ }S^{n}\subset\mathbb{R}^{n+1}
$$
given by inverse stereographic projection on $\mathbb{R}^{n}$ and sending $\infty$ to the north pole.

*Proof.* The inverse stereographic projection
$$
\sigma^{-1}(u)=\Bigl(\frac{2u}{1+\lVert u\rVert^{2}},\ \frac{\lVert u\rVert^{2}-1}{1+\lVert u\rVert^{2}}\Bigr)\in S^{n}
$$
is a homeomorphism $\mathbb{R}^{n}\to S^{n}\setminus\{N\}$ and tends to $N$ as $\lVert u\rVert\to\infty$; extending by $\infty\mapsto N$ gives a continuous bijection from a compact space onto a compact Hausdorff space, hence a homeomorphism.

**Uniqueness.** The one-point compactification is unique up to homeomorphism; a compactification $Y$ of $\mathbb{R}^{n}$ admits a continuous surjection $Y\to(\mathbb{R}^{n})^{+}$ sending $Y\setminus\mathbb{R}^{n}$ to $\infty$.

**The small cases.** $n=0$: a point; $n=1$: $S^{1}$, the circle with $\infty$ joining the two ends of the line; $n=2$: $S^{2}$, the sphere of *The Unit Sphere $S^{2}$*; $n=3$: $S^{3}$, the sphere of *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*; $n=4$: $S^{4}$.

## The Projective Compactification

**Definition.** The **projective compactification** is the real projective space
$$
\mathbb{RP}^{n}=\bigl(\mathbb{R}^{n+1}\setminus\{0\}\bigr)/\mathbb{R}^{*}=\mathbb{R}^{n}\cup\mathbb{RP}^{n-1},
$$
where the affine chart $x_0\neq0$ is $\mathbb{R}^{n}$ with coordinates $(x_1/x_0,\dots,x_n/x_0)$ and the hyperplane $x_0=0$ is $\mathbb{RP}^{n-1}$, the **hyperplane at infinity**.

**The cell decomposition.** $\mathbb{RP}^{n}=\mathbb{RP}^{n-1}\cup\mathbb{R}^{n}$ inductively, and $\mathbb{R}^{n}=\mathbb{RP}^{n}\setminus\mathbb{RP}^{n-1}$ is a cell of dimension $n$; the cells are the sets of points whose first nonzero coordinate is the $k$-th, $k=0,\dots,n$. So there is one cell in every dimension $0,1,\dots,n$.

| space | cell count | manifold | orientable |
|---|---|---|---|
| $S^{n}$ | one 0-cell, one $n$-cell | yes | yes for all $n$ |
| $\mathbb{RP}^{n}$ | one cell each dimension $0,\dots,n$ | yes | only for $n$ odd |

**Homology.** With integer coefficients,
$$
H_k(\mathbb{RP}^{n};\mathbb{Z})=
\begin{cases}
\mathbb{Z}, & k=0,\\
\mathbb{Z}/2, & k\ \text{odd},\ 0<k<n,\\
\mathbb{Z}, & k=n,\ n\ \text{odd},\\
0, & \text{otherwise}.
\end{cases}
$$
In particular $H_1(\mathbb{RP}^{n};\mathbb{Z})=\mathbb{Z}/2$ for $n\ge2$, and $H_n(\mathbb{RP}^{n};\mathbb{Z})=\mathbb{Z}$ only for odd $n$ (the non-orientability for even $n$). With $\mathbb{Z}/2$ coefficients, $H_k(\mathbb{RP}^{n};\mathbb{Z}/2)=\mathbb{Z}/2$ for $0\le k\le n$.

**The Euler characteristic.** $\chi(\mathbb{RP}^{n})=1$ for even $n$ and $0$ for odd $n$, from the cell decomposition with one cell in each dimension $0,\dots,n$. The characteristic is that of a point in even dimensions and of a circle in odd ones.

**The fundamental group.** $\pi_1(\mathbb{RP}^{n})=\mathbb{Z}/2$ for $n\ge2$, and $\pi_1(\mathbb{RP}^{n})=1$ only for $n=1$, where $\mathbb{RP}^{1}\cong S^{1}$. The universal cover of $\mathbb{RP}^{n}$ is $S^{n}$ with the antipodal action; the cover is twofold.

**The line at infinity.** $\mathbb{RP}^{n-1}$ is the hyperplane at infinity; a line of $\mathbb{R}^{n}$ has one point at infinity, the direction, and the directions are the points of $\mathbb{RP}^{n-1}$. The projective completion of an affine subspace is its projective closure.

## The Two Compactifications Compared

**Proposition (not homeomorphic for $n\ge2$).** $S^{n}$ and $\mathbb{RP}^{n}$ are not homeomorphic for $n\ge2$.

*Proof.* $S^{n}$ is simply connected for $n\ge2$, while $\pi_1(\mathbb{RP}^{n})=\mathbb{Z}/2$. Independently, for even $n$, $S^{n}$ is orientable and $\mathbb{RP}^{n}$ is not.

**The exception $n=1$.** Both compactifications are the circle: $S^{1}$ and $\mathbb{RP}^{1}\cong S^{1}$.

**The boundary choice.** $\mathbb{R}^{n}$ carries no boundary at infinity by itself: the sphere $S^{n-1}$ of directions is a radial model, the one-point compactification forgets the direction and the projective one records the line of the direction.

| compactification | boundary | dimension of boundary | cells |
|---|---|---|---|
| closed ball $\overline{B^{n}}$ | $S^{n-1}$ | $n-1$ | boundary kept |
| one-point $S^{n}$ | one point | $0$ | $2$ |
| projective $\mathbb{RP}^{n}$ | $\mathbb{RP}^{n-1}$ | $n-1$ | $n+1$ |

**The maps between them.** The collapsing map $S^{n}\to\mathbb{RP}^{n}$ identifies antipodal points; the map $S^{n-1}\to S^{n}$ that collapses the boundary of the ball to the point at infinity is the quotient by the boundary. The closed ball $\overline{B^{n}}$ is a compactification with boundary, and the two closed compactifications are its quotients: collapse the boundary to a point ($S^{n}$) or to $\mathbb{RP}^{n-1}$ ($\mathbb{RP}^{n}$).

**The cases $n=2,3,4$.** For $\mathbb{R}^{2}$: $(\mathbb{R}^{2})^{+}=S^{2}$ and $\mathbb{RP}^{2}$ (non-orientable, $\pi_1=\mathbb{Z}/2$, $\chi=1$); for $\mathbb{R}^{3}$: $S^{3}$ and $\mathbb{RP}^{3}$ (orientable, $\pi_1=\mathbb{Z}/2$, $\chi=0$); for $\mathbb{R}^{4}$: $S^{4}$ and $\mathbb{RP}^{4}$. The compactification of $\mathbb{C}^{4}$ is the complex one (*The Compactifications of $\mathbb{C}^{4}$*), and the present article is its real counterpart.

**Summary.** $\mathbb{R}^{n}$ has the one-point compactification $S^{n}$ (add a point) and the projective compactification $\mathbb{RP}^{n}$ (add the hyperplane $\mathbb{RP}^{n-1}$); the first is simply connected, the second has $\pi_1=\mathbb{Z}/2$, and the two are not homeomorphic for $n\ge2$, coinciding only at $n=1$.
