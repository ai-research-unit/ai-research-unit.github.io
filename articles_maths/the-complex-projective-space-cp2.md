# __The Complex Projective Space $\mathbb{CP}^{2}$__

## Introduction

This article treats the complex projective plane $\mathbb{CP}^{2}$: homogeneous coordinates, the three affine charts, the cell decomposition and homology, the tautological and hyperplane line bundles, $\mathbb{CP}^{2}$ as the space of complex lines in $\mathbb{C}^{3}$ and as $\operatorname{Gr}(1,3)$, and the Fubini–Study metric and its Kähler form. The space is *The Complex Three-Dimensional Space*; the sphere and fibration are *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$*; the compactification is *The Compactifications of $\mathbb{C}^{3}$*. The general theory is *Projective Geometry* and *Kähler Manifolds*.

**$\mathbb{CP}^{2}$ is the projectivisation of $\mathbb{C}^{3}$: a compact complex surface of complex dimension $2$ and real dimension $4$, with cells in real dimensions $0,2,4$, Euler characteristic $3$, and cohomology ring $\mathbb{Z}[h]/(h^{3})$.**

## Homogeneous Coordinates and Charts

**Three affine charts $\mathbb{C}^{2}$ cover $\mathbb{CP}^{2}$; the complement of each chart is a projective line $\mathbb{CP}^{1}$.**

**Definition.** The **complex projective plane** is
$$
\mathbb{CP}^{2}=(\mathbb{C}^{3}\setminus\{0\})/\mathbb{C}^{*}
=\{[Q_{1}:Q_{2}:Q_{3}]\},
$$
where $[Q]=\{\lambda Q:\lambda\in\mathbb{C}^{*}\}$. The **charts** are $U_{j}=\{[Q]:Q_{j}\neq0\}$, $j=1,2,3$.

**Proposition.** Each $U_{j}$ is biholomorphic to $\mathbb{C}^{2}$ by dividing by $Q_{j}$; the complement $H_{j}=\{Q_{j}=0\}$ is a projective line $\mathbb{CP}^{1}$, and the three charts cover $\mathbb{CP}^{2}$.

*Proof.* On $U_{j}$ the map $[Q]\mapsto Q/Q_{j}$ is well defined, bijective onto $\mathbb{C}^{2}$, holomorphic with holomorphic inverse. The set $H_{j}$ is the projectivisation of a two-dimensional complex subspace of $\mathbb{C}^{3}$, hence $\mathbb{CP}^{1}$.

## Cell Decomposition and Homology

**$\mathbb{CP}^{2}$ has one cell in each real dimension $0,2,4$; its integral homology is $\mathbb{Z}$ in degrees $0,2,4$ and zero in odd degrees.**

**Theorem (cells and homology).** There is a cell decomposition $\mathbb{CP}^{2}=\mathbb{C}^{0}\sqcup\mathbb{C}^{1}\sqcup\mathbb{C}^{2}$ of real dimensions $0,2,4$; hence
$$
H_{k}(\mathbb{CP}^{2};\mathbb{Z})=\begin{cases}\mathbb{Z},&k=0,2,4,\\0,&\text{otherwise},\end{cases}
\qquad \chi(\mathbb{CP}^{2})=3.
$$

*Proof.* Assign to $[Q]$ the largest index $j$ with $Q_{j}\neq0$; normalising $Q_{j}=1$ leaves $j$ free coordinates, giving cells $\mathbb{C}^{j}$, $j=0,1,2$, and a CW structure with one cell in each even dimension. The cellular differential vanishes by parity, giving the homology; the Euler characteristic is $1+1+1=3$.

**Proposition (cohomology ring).** $H^{*}(\mathbb{CP}^{2};\mathbb{Z})=\mathbb{Z}[h]/(h^{3})$ with $\lvert h\rvert=2$, where $h=c_{1}(\mathcal O(1))$ is the hyperplane class; $h\cup h$ generates $H^{4}$ and $h^{3}=0$.

*Proof.* The cohomology is free of rank one in degrees $0,2,4$ by the cell decomposition; $h$ is the Poincaré dual of a projective line, and two generic lines meet in one point, so $h^{2}=[pt]$; the cube vanishes by dimension.

## Line Bundles, Hopf Fibration and Fubini–Study Metric

**The tautological bundle $\mathcal O(-1)$ and the hyperplane bundle $\mathcal O(1)$ are dual; the Hopf fibration $S^{1}\to S^{5}\to\mathbb{CP}^{2}$ is the unit circle bundle of $\mathcal O(-1)$; the Fubini–Study form represents $h$.**

**Proposition (the Hopf fibration).** The space $\mathbb{CP}^{2}$ is the quotient of the unit sphere $S^{5}\subset\mathbb{C}^{3}$ by the free circle action $e^{i\theta}\cdot Q=e^{i\theta}Q$:
$$
S^{1}\longrightarrow S^{5}\longrightarrow\mathbb{CP}^{2}.
$$
The total space of $\mathcal O(-1)$ is $\{(Q,L):Q\in L\}$ and its unit vectors form $S^{5}$; $c_{1}(\mathcal O(-1))=-h$ and $c_{1}(\mathcal O(1))=h$.

*Proof.* Two unit vectors span the same line exactly when they differ by a phase, giving the quotient; the unit sphere of the tautological line is as displayed; dual bundles have opposite first Chern classes, and $\mathcal O(1)$ is the dual of $\mathcal O(-1)$ with $c_{1}(\mathcal O(1))=h$.

**Theorem (Fubini–Study metric).** The **Fubini–Study metric** on $\mathbb{CP}^{2}$ is the Kähler metric with Kähler form
$$
\omega_{\mathrm{FS}}=\frac{i}{2\pi}\partial\bar\partial\log\lVert Q\rVert^{2}
$$
in homogeneous coordinates; $[\omega_{\mathrm{FS}}]=h$, the Ricci curvature is positive, and the holomorphic isometry group is $\mathrm{PU}(3)$.

*Proof.* The form is well defined because $\partial\bar\partial\log\lvert\lambda\rvert^{2}=0$ for constants $\lambda\neq0$, so it descends to $\mathbb{CP}^{2}$; it is the curvature form of the Hopf bundle normalised so that its integral over a projective line is $1$, giving $[\omega]=h$. Positivity is the positivity of the Hessian of $\log\sum\lvert Q_{j}\rvert^{2}$, and the isometry group is the projective unitary group.

## Summary

- $\mathbb{CP}^{2}=(\mathbb{C}^{3}\setminus\{0\})/\mathbb{C}^{*}$, covered by three charts $\mathbb{C}^{2}$, with each complement a line $\mathbb{CP}^{1}$.
- The cell decomposition has cells in real dimensions $0,2,4$; homology $\mathbb{Z}$ in degrees $0,2,4$; Euler characteristic $3$; cohomology ring $\mathbb{Z}[h]/(h^{3})$.
- The Hopf fibration $S^{1}\to S^{5}\to\mathbb{CP}^{2}$ is the unit circle bundle of $\mathcal O(-1)$; $c_{1}(\mathcal O(-1))=-h$, $c_{1}(\mathcal O(1))=h$.
- The Fubini–Study form represents $h$, is positive, and its isometry group is $\mathrm{PU}(3)$.

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space of lines.
- [The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$](the-unit-sphere-and-the-hopf-fibration-on-c3.html), for the circle bundle.
- [The Grassmannians of $\mathbb{C}^{3}$](the-grassmannians-of-c3.html), for $\mathbb{CP}^{2}=\operatorname{Gr}(1,3)$.
- [The Compactifications of $\mathbb{C}^{3}$](the-compactifications-of-c3.html), for the hyperplane at infinity.
