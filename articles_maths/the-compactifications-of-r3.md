# __The Compactifications of $\mathbb{R}^{3}$__

## Introduction

The space $\mathbb{R}^{3}$ has two standard compactifications: the one-point compactification, homeomorphic to the sphere $S^{3}$, and the projective compactification, the projective space $\mathbb{RP}^{3}$ with the projective plane at infinity. This article treats both, the stereographic projection, the quotient pictures and the comparison. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *The Compactifications of $\mathbb{R}^{n}$*.

## The One-Point Compactification

**Construction.** $\widehat{\mathbb{R}}^{3}=\mathbb{R}^{3}\cup\{\infty\}$ with the opens of $\mathbb{R}^{3}$ and the sets $\{\infty\}\cup(\mathbb{R}^{3}\setminus K)$, $K$ compact. Since $\mathbb{R}^{3}$ is locally compact Hausdorff, this is compact Hausdorff, and $\mathbb{R}^{3}$ is open dense.

**The identification with $S^{3}$.** The **stereographic projection** from the north pole $N=(0,0,0,1)$ sends $(x_{1},x_{2},x_{3},x_{4})\in S^{3}\setminus\{N\}$ to
$$
\sigma(p)=\frac{(x_{1},x_{2},x_{3})}{1-x_{4}}\in\mathbb{R}^{3},
$$
with inverse $x\mapsto\bigl(\frac{2x}{1+\lVert x\rVert^{2}},\frac{\lVert x\rVert^{2}-1}{\lVert x\rVert^{2}+1}\bigr)$; it extends to $\widehat{\mathbb{R}}^{3}\cong S^{3}$ with $\infty\mapsto N$. So
$$
\widehat{\mathbb{R}}^{3}=S^{3}.
$$

**At infinity.** A sequence $x_{n}$ converges to $\infty$ iff $\lVert x_{n}\rVert\to\infty$; the point $\infty$ is the unique end of $\mathbb{R}^{3}$. The compactification adds one point, and $S^{3}$ is simply connected.

**The conformal reading.** The stereographic projection is conformal; it sends spheres through $N$ to planes and spheres not through $N$ to spheres. The compactified space $S^{3}$ is the conformal compactification of $\mathbb{R}^{3}$: the Möbius transformations of $\mathbb{R}^{3}$ are the conformal automorphisms of $S^{3}$ (Liouville's theorem).

## The Projective Compactification

**Construction.** $\mathbb{RP}^{3}=(\mathbb{R}^{4}\setminus\{0\})/\mathbb{R}^{\times}$, the space of lines through the origin in $\mathbb{R}^{4}$. The affine chart $x_{4}\neq0$ identifies with $\mathbb{R}^{3}$ via $x\mapsto[(x,1)]$; the complement is the **plane at infinity** $\{x_{4}=0\}/\mathbb{R}^{\times}=\mathbb{RP}^{2}$. So
$$
\mathbb{RP}^{3}=\mathbb{R}^{3}\cup\mathbb{RP}^{2},
$$
with $\mathbb{R}^{3}$ open dense and $\mathbb{RP}^{2}$ a projective plane at infinity.

**The quotient picture and the group.** $\mathbb{RP}^{3}=S^{3}/\{\pm1\}$ is the quotient of the one-point compactification by the antipodal map; $\mathbb{RP}^{3}$ is compact, connected, orientable, with $\pi_{1}(\mathbb{RP}^{3})=\mathbb{Z}/2$, and it is diffeomorphic to $\mathrm{SO}(3)$ (*The Matrix Groups on $\mathbb{R}^{3}$*). It carries a split quaternionic structure? No: it is the space of rotations of $\mathbb{R}^{3}$, which is the same as the space of lines through the origin in the quaternions (cited to the quaternion category).

**The geometry at infinity.** The plane at infinity $\mathbb{RP}^{2}$ is the space of directions of lines of $\mathbb{R}^{3}$; parallel planes in $\mathbb{R}^{3}$ meet in a line of $\mathbb{RP}^{2}$ and parallel lines in a point of it; every two planes of $\mathbb{RP}^{3}$ meet in a line and every two lines in a point. The affine space is the complement of a hyperplane.

## The Two Compactifications Compared

| compactification | added set | topology | $\pi_{1}$ | relation |
|---|---|---|---|---|
| one-point: $S^{3}$ | one point $\infty$ | compact | $0$ | stereographic; conformal |
| projective: $\mathbb{RP}^{3}$ | a plane $\mathbb{RP}^{2}$ | compact, orientable | $\mathbb{Z}/2$ | quotient $S^{3}\to\mathbb{RP}^{3}$; $\mathrm{SO}(3)$ |

**Differences.** The one-point compactification adds the single end of $\mathbb{R}^{3}$; the projective one adds one point per direction of lines, the projective plane. The map $S^{3}\to\mathbb{RP}^{3}$ is the twofold cover, restricting to the identity on $\mathbb{R}^{3}$. The compactifications agree at $n=1$ ($S^{1}=\mathbb{RP}^{1}$) and differ at $n\ge2$.

**The ball compactification.** The closed ball $D^{3}$ is another compactification, containing $\mathbb{R}^{3}$ as the open ball via $x\mapsto x/(1+\lVert x\rVert)$; its boundary $S^{2}$ is the sphere of directions at infinity and identifies with the boundary of the radial compactification. The one-point compactification identifies $S^{2}$ to a point, yielding $S^{3}$.

**Summary.** The one-point compactification of $\mathbb{R}^{3}$ is $S^{3}$ via stereographic projection, with a single point at infinity; the projective compactification is $\mathbb{RP}^{3}=\mathbb{R}^{3}\cup\mathbb{RP}^{2}$, with the plane at infinity, orientable with $\pi_{1}=\mathbb{Z}/2$ and diffeomorphic to $\mathrm{SO}(3)$.
