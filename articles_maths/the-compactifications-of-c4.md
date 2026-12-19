# __The Compactifications of $\mathbb{C}^4$__

## Introduction

A compactification of $\mathbb{C}^4$ is a compact Hausdorff space containing a dense copy of $\mathbb{C}^4$. This article treats the two standard ones: the **one-point compactification**, which adds a single point at infinity and is the sphere $S^8$, and the **projective compactification**, which adds the complex projective space $\mathbb{CP}^3$ at infinity and is $\mathbb{CP}^4$.

The article treats the constructions, the cell decompositions, the homology, the Euler characteristics, the line at infinity and the proof that the two compactifications are not homeomorphic. The topology of the space itself is *The Topology of $\mathbb{C}^4$*; the sphere and its bundles are *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^4$*; the projective space is *The Complex Projective Space $\mathbb{CP}^3$*; the general projective geometry is *Projective Geometry* and *Grassmannians and Stiefel Manifolds*.

**The two compactifications are compact eight-dimensional manifolds containing $\mathbb{C}^4$ densely, and they are not homeomorphic.** The one-point compactification adds a point; the projective one adds $\mathbb{CP}^3$, which carries non-trivial homology in degrees $2,4,6$.

## The Sphere at Infinity

**The open unit ball is $\mathbb{C}^4$, its boundary is $S^7$, and the compactifications are ways of treating that boundary.**

The open ball $B^4$ is homeomorphic to $\mathbb{C}^4$ by *The Topology of $\mathbb{C}^4$*, and its closure $\overline B^4$ has boundary $\partial\overline B^4=S^7$, the **sphere at infinity**.

| space | treatment of the boundary $S^7$ | boundary of the compactification | compact | manifold |
|---|---|---|---|---|
| closed ball $\overline B^4$ | kept | $S^7$ | yes | with boundary |
| one-point compactification $S^8$ | collapsed to a point | a point | yes | without boundary |
| projective compactification $\mathbb{CP}^4$ | attached to $\mathbb{CP}^3$ by the Hopf map | $\mathbb{CP}^3$ | yes | without boundary |

**Remark (the boundary is a choice).** The space $\mathbb{C}^4$ alone does not determine a boundary at infinity: the sphere $S^7$ is a radial model, and the compactifications are quotients of it. **The one-point compactification forgets the direction; the projective compactification records the complex direction; the closed ball records the real direction.**

## The One-Point Compactification

**The one-point compactification adds a single point to $\mathbb{C}^4$ and is homeomorphic to the sphere $S^8$.**

**Definition.** For a locally compact Hausdorff space $X$, the **one-point compactification** is $X^{+}=X\cup\{\infty\}$ with the open sets of $X$ together with the sets $U$ containing $\infty$ such that $X\setminus U$ is compact.

**Proposition (the axioms).** For locally compact non-compact Hausdorff $X$, $X^{+}$ is compact and Hausdorff and $X$ is open and dense in $X^{+}$.

*Proof.* An open cover contains a neighborhood of $\infty$ whose complement is compact and covered by finitely many members; Hausdorff separation follows from compact neighborhoods in $X$; $X$ is open because $\{\infty\}$ is closed and dense because a neighborhood of $\infty$ has compact complement different from $X$.

**Theorem (the one-point compactification of $\mathbb{C}^4$ is $S^8$).** There is a homeomorphism
$$
(\mathbb{C}^4)^{+}\longrightarrow S^8
$$
extending the inverse stereographic projection from the north pole and sending $\infty$ to the north pole.

*Proof.* Identify $\mathbb{C}^4$ with $\mathbb{R}^8$. The inverse stereographic projection
$$
\sigma^{-1}(u)=\left(\frac{2u}{1+\lVert u\rVert^2},\frac{\lVert u\rVert^2-1}{1+\lVert u\rVert^2}\right)\in S^8\subset\mathbb{R}^9
$$
is a homeomorphism $\mathbb{R}^8\to S^8\setminus\{N\}$ and tends to $N$ as $\lVert u\rVert\to\infty$. Extending by $\infty\mapsto N$ gives a continuous bijection from a compact space onto a compact Hausdorff space, hence a homeomorphism.

**Proposition (uniqueness).** The one-point compactification is unique up to homeomorphism, and every compactification $Y$ of $\mathbb{C}^4$ admits a continuous surjection $Y\to(\mathbb{C}^4)^{+}$ sending $Y\setminus\mathbb{C}^4$ to $\infty$.

*Proof.* The identity of $\mathbb{C}^4$ extends by $\infty\mapsto\infty$; for a general compactification, map points of $\mathbb{C}^4$ to themselves and the boundary to $\infty$, and check the open sets as in *The Compactifications of $\mathbb{C}^2$*.

## The Projective Compactification

**The projective compactification adds $\mathbb{CP}^3$ at infinity and is the complex projective space $\mathbb{CP}^4$; its cell decomposition has one cell in every even dimension from $0$ to $8$.**

**Definition.** The **projective compactification** is
$$
\mathbb{CP}^4=\bigl(\mathbb{C}^5\setminus\{0\}\bigr)/\mathbb{C}^{*}
=\mathbb{C}^4\cup\mathbb{CP}^3,
$$
where the affine chart $Q_0\neq0$ is $\mathbb{C}^4$ with coordinates $(Q_1/Q_0,\dots,Q_4/Q_0)$, and the hyperplane $Q_0=0$ is $\mathbb{CP}^3$, the **line at infinity** (more precisely the projective hyperplane at infinity).

**Proposition (the chart and the compactification).** The affine chart $U_0=\{[Q_0:\cdots:Q_4]:Q_0\neq0\}$ is biholomorphic to $\mathbb{C}^4$ and is dense; its complement is $\mathbb{CP}^3$, closed and of complex dimension $3$.

*Proof.* The chart map $[Q_0:Q]\mapsto Q/Q_0$ is a biholomorphism onto $\mathbb{C}^4$ with inverse $Q\mapsto[1:Q]$; the complement $Q_0=0$ is the image of $\mathbb{CP}^3$.

**Proposition (the cell decomposition).** $\mathbb{CP}^4$ decomposes into the disjoint cells
$$
\mathbb{CP}^4=e^0\cup e^2\cup e^4\cup e^6\cup e^8,
$$
one cell in each even real dimension $2k$ for $k=0,1,2,3,4$.

*Proof.* The filtration by coordinate subspaces $\mathbb{CP}^{k}=\{[Q_0:\cdots:Q_k:0:\cdots:0]\}$ has successive differences $\mathbb{CP}^{k}\setminus\mathbb{CP}^{k-1}\cong\mathbb{C}^{k}$, a cell of real dimension $2k$.

**Corollary (homology and Euler characteristic).** The integral homology is
$$
H_{2k}(\mathbb{CP}^4;\mathbb{Z})=\mathbb{Z}\quad(k=0,1,2,3,4),\qquad H_j(\mathbb{CP}^4;\mathbb{Z})=0\quad(j\text{ odd}),
$$
and the Euler characteristic is $\chi(\mathbb{CP}^4)=5$.

**Proposition (the attaching map).** The projective compactification is obtained from the closed ball $\overline B^4$ by identifying the boundary $S^7$ through the Hopf map $S^7\to\mathbb{CP}^3$: the fibres are the circles of the Hopf fibration. Hence
$$
\mathbb{CP}^4=\overline B^4\cup_{h}\mathbb{CP}^3,
$$
where $h:S^7\to\mathbb{CP}^3$ is the Hopf projection of *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^4$*.

*Proof.* On the boundary of the chart $B^4$, the projective class of a unit vector depends only on the complex line it spans, which is the image under the Hopf map. Conversely the quotient of $\overline B^4$ by this identification is the set of complex lines in $\mathbb{C}^5$, which is $\mathbb{CP}^4$.

**Remark (the line at infinity).** The hyperplane at infinity is $\mathbb{CP}^3$; it has homology $\mathbb{Z}$ in degrees $0,2,4,6$. **The projective compactification retains the complex directions at infinity, while the one-point compactification collapses all of them to one point.**

## The Two Compactifications Are Not Homeomorphic

**The sphere $S^8$ and the projective space $\mathbb{CP}^4$ are not homeomorphic; the difference is visible in the second homology group.**

**Theorem (non-homeomorphism).** There is no homeomorphism $\mathbb{CP}^4\to S^8$.

*Proof.* $H_2(\mathbb{CP}^4;\mathbb{Z})=\mathbb{Z}$ by the cell decomposition, while $H_2(S^8;\mathbb{Z})=0$ because $S^8$ is the one-point compactification of $\mathbb{R}^8$ with cell decomposition $e^0\cup e^8$. Homology is a topological invariant, so the spaces are not homeomorphic.

**Corollary (the boundary).** The one-point compactification adds a boundary of dimension $0$ (a point); the projective compactification adds a boundary of real dimension $6$, with non-trivial $H_2$. **The two compactifications cannot be homeomorphic because their boundaries at infinity have different homology.**

**Remark (other compactifications).** The closed ball $\overline B^4$ is a third compactification with boundary $S^7$; it is not a compact manifold without boundary, and its boundary is the entire sphere at infinity. Other compactifications are obtained by collapsing other quotients of $S^7$; the two treated here are the minimal one-point compactification and the complex-projective one.

## Summary

- The one-point compactification of $\mathbb{C}^4$ is $S^8$, with cell decomposition $e^0\cup e^8$ and homology $\mathbb{Z}$ in degrees $0$ and $8$.
- The projective compactification is $\mathbb{CP}^4=\mathbb{C}^4\cup\mathbb{CP}^3$, with cells in real dimensions $0,2,4,6,8$, homology $\mathbb{Z}$ in those degrees and Euler characteristic $5$.
- $\mathbb{CP}^4$ is obtained from $\overline B^4$ by attaching $\mathbb{CP}^3$ along the Hopf map $S^7\to\mathbb{CP}^3$.
- $S^8$ and $\mathbb{CP}^4$ are not homeomorphic because $H_2(\mathbb{CP}^4)=\mathbb{Z}$ and $H_2(S^8)=0$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $(\mathbb{C}^4)^{+}$ | the one-point compactification, homeomorphic to $S^8$ |
| $\mathbb{CP}^4$ | the projective compactification, $\mathbb{C}^4\cup\mathbb{CP}^3$ |
| $h:S^7\to\mathbb{CP}^3$ | the Hopf map used in the attaching |
| $e^{2k}$ | the cell of real dimension $2k$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Topology of $\mathbb{C}^4$](the-topology-of-c4.html), for the topology of the space itself.
- [The Unit Sphere and the Hopf Fibration on $\mathbb{C}^4$](the-unit-sphere-and-the-hopf-fibration-on-c4.html), for the Hopf map.
- [The Complex Projective Space $\mathbb{CP}^3$](the-complex-projective-space-cp3.html), for the hyperplane at infinity.
- [The Compactifications of $\mathbb{C}^2$](the-compactifications-of-c2.html), for the dimension-two analogue.
- [Projective Geometry](projective-geometry.html), for projective spaces in general.
