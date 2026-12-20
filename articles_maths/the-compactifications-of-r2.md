# __The Compactifications of $\mathbb{R}^{2}$__

## Introduction

The plane has two standard compactifications: the one-point compactification, homeomorphic to the sphere $S^{2}$, and the projective compactification, the projective plane $\mathbb{RP}^{2}$ with a line at infinity. This article treats both, the stereographic projection, the maps between them and the comparison. The space is *The Real Vector Space $\mathbb{R}^{2}$*; the general theory is *The Compactifications of $\mathbb{R}^{n}$*.

## The One-Point Compactification

**Construction.** Let $\widehat{\mathbb{R}}^{2}=\mathbb{R}^{2}\cup\{\infty\}$. The open sets are the open sets of $\mathbb{R}^{2}$ and the sets $\{\infty\}\cup(\mathbb{R}^{2}\setminus K)$ with $K$ compact in $\mathbb{R}^{2}$. Since $\mathbb{R}^{2}$ is locally compact and Hausdorff, this is a compact Hausdorff topology (the **Alexandroff compactification**), and $\mathbb{R}^{2}$ is an open dense subspace.

**The identification with $S^{2}$.** The **stereographic projection** from the north pole $N=(0,0,1)$ sends $p=(x_{1},x_{2},x_{3})\in S^{2}\setminus\{N\}$ to
$$
\sigma(p)=\Bigl(\frac{x_{1}}{1-x_{3}},\ \frac{x_{2}}{1-x_{3}}\Bigr)\in\mathbb{R}^{2},
$$
with inverse $x\mapsto\bigl(\frac{2x_{1}}{1+\lVert x\rVert^{2}},\frac{2x_{2}}{1+\lVert x\rVert^{2}},\frac{\lVert x\rVert^{2}-1}{\lVert x\rVert^{2}+1}\bigr)$; it is a homeomorphism $S^{2}\setminus\{N\}\to\mathbb{R}^{2}$ and extends to a homeomorphism $\widehat{\mathbb{R}}^{2}\to S^{2}$ with $\infty\mapsto N$. So
$$
\widehat{\mathbb{R}}^{2}=S^{2}.
$$

**The metric and the behaviour at infinity.** In the chordal metric on $S^{2}$ a sequence $x_{n}$ converges to $\infty$ iff $\lVert x_{n}\rVert\to\infty$; the point $\infty$ is the unique end of the plane. The compactified space is a smooth closed surface, the Riemann sphere of the classical theory.

**The conformal reading.** The stereographic projection is conformal: it sends circles through $N$ to lines and circles not through $N$ to circles. Thus $\mathbb{R}^{2}\cup\{\infty\}$ is the conformal compactification of the Euclidean plane, and the Möbius transformations extend to its conformal (holomorphic) automorphisms.

## The Projective Compactification

**Construction.** The real projective plane is $\mathbb{RP}^{2}=( \mathbb{R}^{3}\setminus\{0\})/\mathbb{R}^{\times}$, the space of lines through the origin in $\mathbb{R}^{3}$. The **affine chart** $x_{3}\neq0$ identifies with $\mathbb{R}^{2}$ via $(x_{1},x_{2})\mapsto[(x_{1},x_{2},1)]$; the complement is the **line at infinity** $\{x_{3}=0\}/\mathbb{R}^{\times}=\mathbb{RP}^{1}\cong S^{1}$. So
$$
\mathbb{RP}^{2}=\mathbb{R}^{2}\cup\mathbb{RP}^{1},
$$
with $\mathbb{R}^{2}$ open dense and $\mathbb{RP}^{1}$ the circle at infinity.

**The quotient picture.** $\mathbb{RP}^{2}=S^{2}/\{\pm1\}$: the quotient of the compactification by the antipodal map. The map $S^{2}\to\mathbb{RP}^{2}$ is a twofold covering; $\mathbb{RP}^{2}$ is compact, connected, non-orientable, and $\pi_{1}(\mathbb{RP}^{2})=\mathbb{Z}/2$. It is the quotient of the disk by the antipodal map of the boundary, and it contains a Möbius band (the neighbourhood of the line at infinity).

**The lines and the complement.** In $\mathbb{RP}^{2}$ every two distinct affine lines meet in a point, either in $\mathbb{R}^{2}$ or at infinity; two parallel lines meet in the point of $\mathbb{RP}^{1}$ that they define. The line at infinity is a copy of $S^{1}$: $\mathbb{RP}^{1}$ is the circle of directions of the parallel classes of lines of the plane.

**The relation to the sphere.** The natural map $S^{2}\to\mathbb{RP}^{2}$ restricts to the identity on $\mathbb{R}^{2}$ (in the affine chart) and to the quotient $S^{1}\to\mathbb{RP}^{1}$ at infinity, the antipodal map.

## The Two Compactifications Compared

| compactification | added set | topology | orientation | $\pi_{1}$ |
|---|---|---|---|---|
| one-point: $S^{2}$ | one point $\infty$ | compact, Hausdorff | orientable | $0$ |
| projective: $\mathbb{RP}^{2}$ | a circle $\mathbb{RP}^{1}$ | compact, Hausdorff | non-orientable | $\mathbb{Z}/2$ |

**Differences.** The one-point compactification adds the single end of the plane, while the projective one adds one point for each direction of parallel lines: the two compactifications are not homeomorphic and the maps between them differ. Both contain $\mathbb{R}^{2}$ as an open dense subspace. The one-point compactification is the conformal and stereographic one used in analysis; the projective one is the space of lines through the origin in $\mathbb{R}^{3}$, the classifying space of the projective geometry.

**The Euclidean disc.** A third compactification is the closed disk $D^{2}=\{x:\lVert x\rVert\le1\}$ containing $\mathbb{R}^{2}$ by the homeomorphism $x\mapsto x/(1+\lVert x\rVert)$ onto the open disk; its boundary $S^{1}$ corresponds to the directions at infinity and identifies with the boundary under the radial compactification. It is the compactification used for the Poincaré disk and for the radial analysis of Fourier transforms.

**Summary.** The one-point compactification of $\mathbb{R}^{2}$ is $S^{2}$ (stereographic projection), with a single point at infinity; the projective compactification is $\mathbb{RP}^{2}=\mathbb{R}^{2}\cup\mathbb{RP}^{1}$, with the circle at infinity, non-orientable and with fundamental group $\mathbb{Z}/2$.
