# __The Compactifications of $\mathbb{C}^{3}$__

## Introduction

This article treats the two standard compactifications of the complex three-dimensional space: the one-point compactification $\mathbb{C}^{3}\cup\{\infty\}\cong S^{6}$ and the projective compactification $\mathbb{CP}^{3}=\mathbb{C}^{3}\cup\mathbb{CP}^{2}$. It records the cell decompositions, the homology and the Euler characteristics, the line at infinity, and the reason the two compactifications are not homeomorphic.

The space is *The Complex Three-Dimensional Space*; the projective space is *The Complex Projective Space $\mathbb{CP}^{2}$* and *The Complex Projective Space $\mathbb{CP}^{3}$*; the topology is *The Topology of $\mathbb{C}^{3}$*. The general theory is *Compactification* and *Cell Decomposition*.

**The comparison is the main point.** The one-point compactification adds a single point and is the sphere $S^{6}$, with reduced homology $\tilde H_{k}=0$ for $k<6$ and $\tilde H_{6}=\mathbb{Z}$, Euler characteristic $2$. The projective compactification adds the hyperplane at infinity $\mathbb{CP}^{2}$ and is $\mathbb{CP}^{3}$, whose cells have real dimensions $0,2,4,6$, with integral homology $\mathbb{Z}$ in degrees $0,2,4,6$ and Euler characteristic $4$. Since $H_{2}(S^{6})=0$ while $H_{2}(\mathbb{CP}^{3})=\mathbb{Z}$, the two compactifications are not homeomorphic.

## The One-Point Compactification

**The one-point compactification of $\mathbb{C}^{3}$ adds a single point at infinity and is homeomorphic to $S^{6}$.**

**Definition.** The **one-point compactification** (Alexandroff compactification) of a locally compact Hausdorff space $X$ is $X^{+}=X\cup\{\infty\}$, with the open sets the open sets of $X$ together with the complements of compact subsets of $X$.

**Theorem (the sphere).** Since $\mathbb{C}^{3}\cong\mathbb{R}^{6}$ is locally compact Hausdorff and noncompact, its one-point compactification is compact Hausdorff and homeomorphic to the six-sphere:
$$
\mathbb{C}^{3}\cup\{\infty\}\cong S^{6}.
$$
Its reduced homology is $\tilde H_{k}(S^{6};\mathbb{Z})=0$ for $k\neq6$ and $\mathbb{Z}$ for $k=6$; its Euler characteristic is $\chi(S^{6})=2$.

*Proof.* Stereographic projection from the north pole is a homeomorphism $S^{6}\setminus\{N\}\cong\mathbb{R}^{6}\cong\mathbb{C}^{3}$, and it extends by sending the point at infinity to $N$; the complements of compact subsets of $\mathbb{C}^{3}$ correspond to the neighbourhoods of $N$. The homology and Euler characteristic of $S^{6}$ are the standard ones.

**Remark (the local topology at infinity).** A neighbourhood of $\infty$ in $S^{6}$ is the complement of a closed ball in $\mathbb{C}^{3}$; it is homeomorphic to $D^{6}$ and has boundary a copy of $S^{5}$, which is the unit sphere of *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$* after inversion $Q\mapsto Q/\lVert Q\rVert^{2}$.

## The Projective Compactification

**The projective compactification adds the hyperplane at infinity $\mathbb{CP}^{2}$; the result is $\mathbb{CP}^{3}$, with one cell in each even real dimension $0,2,4,6$.**

**Definition.** The **projective compactification** of $\mathbb{C}^{3}$ is
$$
\mathbb{CP}^{3}=\mathbb{C}^{3}\cup\mathbb{CP}^{2},\qquad
\mathbb{CP}^{2}=\{[Q_{0}:Q_{1}:Q_{2}:Q_{3}]:Q_{0}=0\},
$$
where $\mathbb{C}^{3}$ is the affine chart $Q_{0}=1$ with coordinates $Q_{1},Q_{2},Q_{3}$, and $\mathbb{CP}^{2}$ is the **hyperplane at infinity**.

**Theorem (the cell decomposition and the homology).** The projective space $\mathbb{CP}^{3}$ has a decomposition into open cells
$$
\mathbb{CP}^{3}=\mathbb{C}^{0}\sqcup\mathbb{C}^{1}\sqcup\mathbb{C}^{2}\sqcup\mathbb{C}^{3},
$$
of real dimensions $0,2,4,6$, obtained by choosing the last nonzero homogeneous coordinate. Hence
$$
H_{k}(\mathbb{CP}^{3};\mathbb{Z})=
\begin{cases}
\mathbb{Z},&k=0,2,4,6,\\
0,&\text{otherwise},
\end{cases}
\qquad
\chi(\mathbb{CP}^{3})=4.
$$
There is no torsion. The subvariety at infinity $\mathbb{CP}^{2}$ is a hyperplane, with cells in real dimensions $0,2,4$ and Euler characteristic $3$.

*Proof.* For $[Q_{0}:Q_{1}:Q_{2}:Q_{3}]\in\mathbb{CP}^{3}$ let $j$ be the largest index with $Q_{j}\neq0$; if $j=0$ the point has $Q_{0}\neq0$ and lies in the affine chart $\mathbb{C}^{3}$, and grouping by $j=1,2,3$ gives the cells $\mathbb{C}^{j}$ after normalising $Q_{j}=1$. Each attaching boundary is a $\mathbb{CP}^{j-1}$, giving the CW structure with one cell in each even dimension. The cellular chain groups are free of rank one in each even degree and zero in odd degree, with zero differential by dimensional parity, so the homology is as displayed; summing $(-1)^{k}$ over the cells gives $1+1+1+1=4$. The hyperplane $Q_{0}=0$ is $\mathbb{CP}^{2}$ with cells of dimensions $0,2,4$.

**Proposition (the complement and the tangent bundle).** The complement of the hyperplane at infinity is the affine chart $\mathbb{CP}^{3}\setminus\mathbb{CP}^{2}\cong\mathbb{C}^{3}$; the Euler sequence reads
$$
0\longrightarrow\mathcal{O}\longrightarrow\mathcal{O}(1)^{\oplus4}\longrightarrow T\mathbb{CP}^{3}\longrightarrow0.
$$

*Proof.* The affine chart is the set $Q_{0}=1$, which is $\mathbb{C}^{3}$; the Euler sequence on $\mathbb{CP}^{3}$ is the displayed exact sequence, so the total Chern class is $c(T\mathbb{CP}^{3})=(1+h)^{4}$ with $h=c_{1}(\mathcal{O}(1))$.

## Non-Homeomorphism

**The two compactifications are not homeomorphic; the obstruction is already in the second homology group.**

**Proposition (distinct homology).** $H_{2}(S^{6};\mathbb{Z})=0$ while $H_{2}(\mathbb{CP}^{3};\mathbb{Z})=\mathbb{Z}$; also $\chi(S^{6})=2$ while $\chi(\mathbb{CP}^{3})=4$. Hence
$$
\mathbb{C}^{3}\cup\{\infty\}\not\cong\mathbb{CP}^{3}.
$$

*Proof.* The homology and Euler characteristics were computed above; homology and the Euler characteristic are homeomorphism invariants.

**Remark (the geometric reason).** In the projective compactification the set at infinity is not a point but the complex surface $\mathbb{CP}^{2}$, with complex curves and lines; a sequence $Q_n$ can tend to different points at infinity along different directions, while in the one-point compactification all directions collapse to $\infty$. The projective closure also records the line directions: the lines of $\mathbb{C}^{3}$ compactify to projective lines meeting the hyperplane at infinity in a $\mathbb{CP}^{1}$.

## Summary

- The one-point compactification of $\mathbb{C}^{3}$ is $S^{6}$, with homology $\mathbb{Z}$ in degrees $0,6$ and Euler characteristic $2$.
- The projective compactification is $\mathbb{CP}^{3}=\mathbb{C}^{3}\cup\mathbb{CP}^{2}$, with cells of real dimensions $0,2,4,6$, homology $\mathbb{Z}$ in degrees $0,2,4,6$ and Euler characteristic $4$.
- The hyperplane at infinity is $\mathbb{CP}^{2}$, of Euler characteristic $3$; its complement is the affine space $\mathbb{C}^{3}$.
- The two compactifications are not homeomorphic: $H_{2}$ is $0$ for $S^{6}$ and $\mathbb{Z}$ for $\mathbb{CP}^{3}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{C}^{3}\cup\{\infty\}$ | the one-point compactification, $S^{6}$ |
| $\mathbb{CP}^{3}$ | the projective compactification, $\mathbb{C}^{3}\cup\mathbb{CP}^{2}$ |
| $\mathbb{CP}^{2}$ | the hyperplane at infinity |
| $\chi$ | the Euler characteristic |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the affine space.
- [The Topology of $\mathbb{C}^{3}$](the-topology-of-c3.html), for the unit sphere and the norm.
- [The Complex Projective Space $\mathbb{CP}^{3}$](the-complex-projective-space-cp3.html), for the projective space.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the hyperplane at infinity.
