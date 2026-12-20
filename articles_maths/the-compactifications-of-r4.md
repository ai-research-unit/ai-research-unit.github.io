# __The Compactifications of $\mathbb{R}^{4}$__

## Introduction

The space $\mathbb{R}^{4}$ has two standard compactifications: the one-point compactification, homeomorphic to the sphere $S^{4}$, and the projective compactification, the projective space $\mathbb{RP}^{4}$ with the projective $3$-space at infinity. This article treats both, the stereographic projection, the quotient pictures and the comparison. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *The Compactifications of $\mathbb{R}^{n}$*.

## The One-Point Compactification

**Construction.** $\widehat{\mathbb{R}}^{4}=\mathbb{R}^{4}\cup\{\infty\}$ with the opens of $\mathbb{R}^{4}$ and the sets $\{\infty\}\cup(\mathbb{R}^{4}\setminus K)$, $K$ compact; since $\mathbb{R}^{4}$ is locally compact Hausdorff, this is compact Hausdorff and $\mathbb{R}^{4}$ is open dense.

**The identification with $S^{4}$.** The **stereographic projection** from the north pole $N=(0,0,0,0,1)$ sends $(x_{1},\dots,x_{5})\in S^{4}\setminus\{N\}$ to
$$
\sigma(p)=\frac{(x_{1},x_{2},x_{3},x_{4})}{1-x_{5}}\in\mathbb{R}^{4},
$$
with inverse $x\mapsto\bigl(\frac{2x}{1+\lVert x\rVert^{2}},\frac{\lVert x\rVert^{2}-1}{\lVert x\rVert^{2}+1}\bigr)$; it extends to a homeomorphism $\widehat{\mathbb{R}}^{4}\cong S^{4}$ with $\infty\mapsto N$. So
$$
\widehat{\mathbb{R}}^{4}=S^{4}.
$$

**At infinity.** A sequence converges to $\infty$ iff $\lVert x_{n}\rVert\to\infty$; $\infty$ is the unique end. $S^{4}$ is simply connected and $3$-connected: $\pi_{1}=\pi_{2}=\pi_{3}=0$, with $\pi_{4}(S^{4})=\mathbb{Z}$.

**The conformal reading.** The stereographic projection is conformal: spheres through $N$ go to planes and spheres not through $N$ to spheres. The compactified space $S^{4}$ is the conformal compactification of $\mathbb{R}^{4}$; the conformal automorphisms are the Möbius transformations of $\mathbb{R}^{4}$ (Liouville's theorem). The conformal structure of $S^{4}$ is used in the Euclidean conformal model and the instanton theory (*The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*).

## The Projective Compactification

**Construction.** $\mathbb{RP}^{4}=(\mathbb{R}^{5}\setminus\{0\})/\mathbb{R}^{\times}$, the space of lines through the origin in $\mathbb{R}^{5}$. The affine chart $x_{5}\neq0$ identifies with $\mathbb{R}^{4}$ via $x\mapsto[(x,1)]$; the complement is the **hyperplane at infinity** $\{x_{5}=0\}/\mathbb{R}^{\times}=\mathbb{RP}^{3}$. So
$$
\mathbb{RP}^{4}=\mathbb{R}^{4}\cup\mathbb{RP}^{3},
$$
with $\mathbb{R}^{4}$ open dense and $\mathbb{RP}^{3}$ the projective $3$-space at infinity.

**The quotient picture.** $\mathbb{RP}^{4}=S^{4}/\{\pm1\}$ is the quotient of the one-point compactification by the antipodal map; it is compact, connected, with $\pi_{1}(\mathbb{RP}^{4})=\mathbb{Z}/2$. Since $4$ is even, $\mathbb{RP}^{4}$ is non-orientable, unlike $\mathbb{RP}^{3}$; its orientation double cover is $S^{4}$.

**The geometry at infinity.** The hyperplane at infinity $\mathbb{RP}^{3}$ is the space of directions of lines of $\mathbb{R}^{4}$; parallel planes in $\mathbb{R}^{4}$ meet in a line of $\mathbb{RP}^{3}$; in $\mathbb{RP}^{4}$ every two hyperplanes meet in a plane and every two planes in a point (or larger). The affine space is the complement of a hyperplane.

## The Two Compactifications Compared

| compactification | added set | topology | orientable | $\pi_{1}$ | relation |
|---|---|---|---|---|---|
| one-point: $S^{4}$ | one point $\infty$ | compact | yes | $0$ | stereographic; conformal |
| projective: $\mathbb{RP}^{4}$ | a hyperplane $\mathbb{RP}^{3}$ | compact | no | $\mathbb{Z}/2$ | quotient $S^{4}\to\mathbb{RP}^{4}$ |

**Differences.** The one-point compactification adds the single end of $\mathbb{R}^{4}$; the projective one adds one point per direction of lines, the projective $3$-space. The map $S^{4}\to\mathbb{RP}^{4}$ is the twofold cover, the identity on $\mathbb{R}^{4}$. At $n=4$ the projective compactification is non-orientable while $\mathbb{RP}^{3}$ is orientable; the parity alternates: $\mathbb{RP}^{n}$ is orientable iff $n$ is odd.

**The ball compactification.** The closed ball $D^{4}$ contains $\mathbb{R}^{4}$ as the open ball via $x\mapsto x/(1+\lVert x\rVert)$; its boundary $S^{3}$ is the sphere of directions at infinity and identifies with the boundary of the radial compactification. The one-point compactification identifies $S^{3}$ to a point, yielding $S^{4}$.

**Summary.** The one-point compactification of $\mathbb{R}^{4}$ is $S^{4}$ via stereographic projection, with a single point at infinity, simply connected and orientable; the projective compactification is $\mathbb{RP}^{4}=\mathbb{R}^{4}\cup\mathbb{RP}^{3}$, compact, non-orientable, with $\pi_{1}=\mathbb{Z}/2$.
