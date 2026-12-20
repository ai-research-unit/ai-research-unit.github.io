# __The Topology of $\mathbb{R}^{n}$__

## Introduction

This article treats the topology of $\mathbb{R}^{n}$: the norm topology, the basic properties of contractibility, connectedness, completeness and local compactness, the unit sphere $S^{n-1}$, the complement of the origin, the orthogonal group and the ends. The space itself is *The n-Dimensional Real Vector Space*; the compactifications are *The Compactifications of $\mathbb{R}^{n}$*; the general theory of topological vector spaces is *Topological Modules and Vector Spaces* and *Normed and Banach Spaces*.

## The Norm Topology

**The Euclidean norm.** For $x=(x_1,\dots,x_n)$,
$$
\lVert x\rVert=\Bigl(\sum_{i=1}^{n}x_i^{2}\Bigr)^{1/2},\qquad d(x,y)=\lVert x-y\rVert .
$$
The **ball of radius $r$** is $B_r=\{x:\lVert x\rVert<r\}$ and the **sphere of radius $r$** is $S^{n-1}_r=\{x:\lVert x\rVert=r\}$; the unit sphere $S^{n-1}=S^{n-1}_1$ lies in the unit ball $B_1$.

**Equivalence of norms.** All norms on $\mathbb{R}^{n}$ are equivalent: there are constants $c,C>0$ with $c\lVert x\rVert_{\infty}\le\lVert x\rVert\le C\lVert x\rVert_{\infty}$ for $\lVert x\rVert_{\infty}=\max_i|x_i|$. Hence the topology of $\mathbb{R}^{n}$ is independent of the norm, and the same topology is induced by $\lVert\cdot\rVert_{1}$, $\lVert\cdot\rVert_{\infty}$ or any inner-product norm.

**The topology.** The open sets are the unions of balls; the closed sets are the complements. The topology is first countable, separable, metrisable (by $d$ above), paracompact and second countable; the metric is complete (a Cauchy sequence is bounded and has a convergent coordinate subsequence; a Cauchy sequence with a convergent subsequence converges).

## Basic Properties

**Contractibility.** The homotopy $H(x,t)=(1-t)x$ is a homotopy from the identity of $\mathbb{R}^{n}$ to the constant map at $0$. Hence $\mathbb{R}^{n}$ is **contractible**, so it is connected, path connected and simply connected, and all its homotopy groups vanish: $\pi_k(\mathbb{R}^{n})=0$ for every $k\ge1$.

**Completeness and Baire.** $\mathbb{R}^{n}$ is complete and a Baire space (it has the Baire property: a countable intersection of dense open sets is dense); this is the source of the Banach–Steinhaus, open mapping and closed graph theorems (*Normed and Banach Spaces*). It is not compact: the closed ball $\overline B_1$ is compact (Heine–Borel), but $\mathbb{R}^{n}$ is unbounded.

**Local compactness and properness.** $\mathbb{R}^{n}$ is locally compact: every point has a compact neighbourhood. The norm is a proper map: the preimage of a compact set is compact; a subset is compact if and only if it is closed and bounded (Heine–Borel). The compact sets are the closed bounded sets.

**Connectedness and the separation properties.** $\mathbb{R}^{n}$ is Hausdorff, normal and paracompact; the complement of a hyperplane has two components, the two open half-spaces $\{f>0\}$ and $\{f<0\}$ for the defining functional $f$. For $n\ge2$ the complement of a subspace of codimension at least $2$ is connected.

**Dimension and the topology.** $\mathbb{R}^{n}$ is homeomorphic to $\mathbb{R}^{m}$ only if $n=m$ (by invariance of domain or by the dimension theory of compact sets). $\mathbb{R}^{n}$ is a topological manifold of dimension $n$, with tangent space at each point canonically $\mathbb{R}^{n}$.

## The Unit Sphere and the Complement of the Origin

**The unit sphere.** $S^{n-1}=\{x\in\mathbb{R}^{n}:\lVert x\rVert=1\}$ is a compact $(n-1)$-dimensional manifold without boundary. The cases: $S^{0}=\{\pm1\}$ is two points; $S^{1}$ is the circle; $S^{2}$ is the sphere of *The Unit Sphere $S^{2}$*; $S^{3}$ is the sphere of *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*. $S^{-1}$ is empty (only for $n=0$).

**Radial retraction.** The map $r(x)=x/\lVert x\rVert$ is a retraction of $\mathbb{R}^{n}\setminus\{0\}$ onto $S^{n-1}$, and $H(x,t)=x/\bigl((1-t)\lVert x\rVert+t\bigr)$ is a homotopy from the identity of $\mathbb{R}^{n}\setminus\{0\}$ to the inclusion of $S^{n-1}$ composed with $r$. Hence
$$
\mathbb{R}^{n}\setminus\{0\}\simeq S^{n-1},\qquad \mathbb{R}^{n}\cong S^{n-1}\times\mathbb{R}_{>0}.
$$
**The fundamental group.** For $n=2$, $\pi_1(\mathbb{R}^{2}\setminus\{0\})=\pi_1(S^{1})=\mathbb{Z}$; for $n\ge3$, $\pi_1(\mathbb{R}^{n}\setminus\{0\})=\pi_1(S^{n-1})=0$. The generator of $\pi_1$ at $n=2$ is the loop $t\mapsto e^{2\pi it}$, the **winding number** (*The Double Cover $S^{1}\to\mathbb{RP}^{1}$*).

**The higher homology.** $\widetilde H_k(\mathbb{R}^{n}\setminus\{0\})=\widetilde H_k(S^{n-1})$ is $\mathbb{Z}$ for $k=n-1\ge1$ and $0$ otherwise: the complement of the origin has the homology of a sphere $S^{n-1}$.

**The radial structure.** Every $x\neq0$ is written uniquely as $\rho u$ with $\rho=\lVert x\rVert>0$ and $u\in S^{n-1}$; the sphere is a strong deformation retract and the space is a cone over $S^{n-1}$ minus the vertex.

## The Orthogonal Group and the Ends

**The polar decomposition.** Every $A\in\mathrm{GL}_n(\mathbb{R})$ is written uniquely as $A=QP$ with $Q\in\mathrm{O}(n)$ and $P$ symmetric positive definite ($P=(A^{\mathsf T}A)^{1/2}$). The map $A\mapsto Q$ is the deformation retraction of $\mathrm{GL}_n(\mathbb{R})$ onto $\mathrm{O}(n)$: the inclusion $\mathrm{O}(n)\hookrightarrow\mathrm{GL}_n(\mathbb{R})$ is a homotopy equivalence. Hence $\mathrm{GL}_n(\mathbb{R})$ has two contractible components, cut by the sign of the determinant, and $\mathrm{SO}(n)$ is connected.

**The ends.** For $n\ge2$ the space $\mathbb{R}^{n}$ has one end: the complement of a compact set is connected. For $n=1$ it has two ends (the two rays). The one-point compactification adds one point for the one end (*The Compactifications of $\mathbb{R}^{n}$*).

**The sphere and the compactification.** The one-point compactification of $\mathbb{R}^{n}$ is the sphere $S^{n}$ and the unit sphere $S^{n-1}$ is the equator: $S^{n}=(\mathbb{R}^{n})^{+}$ with $\mathbb{R}^{n}=S^{n}\setminus\{\infty\}$ by inverse stereographic projection.

**Summary.** $\mathbb{R}^{n}$ with the Euclidean topology is a contractible, complete, locally compact, separable metrisable space, locally like $\mathbb{R}^{n}$; the complement of the origin retracts onto the sphere $S^{n-1}$ and has the homology of that sphere; $\mathrm{GL}_n(\mathbb{R})$ retracts onto $\mathrm{O}(n)$ with two components; the space has one end for $n\ge2$ and two for $n=1$.
