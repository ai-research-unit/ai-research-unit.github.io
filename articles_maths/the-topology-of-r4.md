# __The Topology of $\mathbb{R}^{4}$__

## Introduction

The space $\mathbb{R}^{4}$ carries the Euclidean topology of the norm; all norms on it are equivalent. This article treats the norm topology, the basic properties, the punctured space and the unit sphere $S^{3}$, and the ends. The space is *The Real Vector Space $\mathbb{R}^{4}$*; the general theory is *The Topology of $\mathbb{R}^{n}$*.

## The Norm Topology

**The norm.** $\lVert x\rVert=\sqrt{x_{1}^{2}+x_{2}^{2}+x_{3}^{2}+x_{4}^{2}}$ and $d(x,y)=\lVert x-y\rVert$; the open balls generate the **Euclidean topology**.

**Equivalence of norms.** Every norm on $\mathbb{R}^{4}$ satisfies $c\lVert x\rVert\le\lVert x\rVert'\le C\lVert x\rVert$ (compactness of $S^{3}$), so the topology is canonical and coincides with the product topology of four copies of $\mathbb{R}$.

**Continuity.** Every linear map, every bilinear form, every polynomial is continuous; the topology does not depend on the basis. The space is a $4$-dimensional manifold, orientable, with a canonical orientation from the standard basis.

## Basic Properties

**Metric properties.** $\mathbb{R}^{4}$ is complete, separable, second countable; **Heine–Borel**: compact iff closed and bounded; the closed unit ball (the $4$-ball $D^{4}$) is compact; the space is not.

**Connectedness and contractibility.** $\mathbb{R}^{4}$ is path-connected and contractible ($H(x,t)=(1-t)x$); all homotopy groups vanish; it is simply connected and $2$-connected.

**Local properties.** Locally compact, locally connected, a $4$-manifold; not compact; the one-point compactification is $S^{4}$ (*The Compactifications of $\mathbb{R}^{4}$*).

## The Unit Sphere and the Complement of the Origin

**The unit sphere.** $S^{3}=\{x:\lVert x\rVert=1\}$ is compact, connected, a closed $3$-dimensional submanifold; it is simply connected and $2$-connected: $\pi_{1}(S^{3})=\pi_{2}(S^{3})=0$, and $\pi_{3}(S^{3})=\mathbb{Z}$ (Hopf; a generator is the identity map). $S^{3}$ is also a Lie group, the group of unit quaternions (*The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*; the quaternion product belongs to the quaternion category).

**The Hopf fibration.** The map $S^{3}\to S^{2}$ with fibres $S^{1}$ exhibits $S^{3}$ as a circle bundle over $S^{2}$ with Chern class $1$; it is the first Hopf fibration and gives $\pi_{3}(S^{3})=\pi_{3}(S^{2})=\mathbb{Z}$ (*The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*).

**The radial retraction.** $r(x)=x/\lVert x\rVert$ is a deformation retraction of $\mathbb{R}^{4}\setminus\{0\}$ onto $S^{3}$ via $H(x,t)=(1-t)x+t\,x/\lVert x\rVert$; hence
$$
\mathbb{R}^{4}\setminus\{0\}\simeq S^{3},\qquad \pi_{1}=\pi_{2}=0,\qquad \pi_{3}=\mathbb{Z},\qquad H_{3}=\mathbb{Z}.
$$
The punctured space is simply connected; the class of a $3$-sphere around the origin is the generator of $\pi_{3}$. In contrast with the plane, $\mathbb{R}^{4}\setminus\{0\}$ is $1$-connected and its first nonzero homotopy group is in degree $3$.

**The complement of a point.** For any $a\in\mathbb{R}^{4}$, $\mathbb{R}^{4}\setminus\{a\}\simeq S^{3}$; the punctured space has the homotopy type of $S^{3}$ and is not contractible.

## The Orthogonal Group and the Ends

**The orthogonal group.** $\mathrm{O}(4)$ has dimension $6$ and two components; $\mathrm{SO}(4)\cong(S^{3}\times S^{3})/\{\pm(1,1)\}$ is compact, connected, with $\pi_{1}=\mathbb{Z}/2$ and universal cover $\mathrm{SU}(2)\times\mathrm{SU}(2)\cong S^{3}\times S^{3}$ (*The Matrix Groups on $\mathbb{R}^{4}$*).

**The ends.** For $k\ge2$ the complement of a large ball is connected; $\mathbb{R}^{4}$ has one end. The closed ball $D^{4}$ is compact and convex with boundary $S^{3}$; the open ball is homeomorphic to $\mathbb{R}^{4}$ by $x\mapsto x/(1-\lVert x\rVert)$.

**The homology.** $H_{0}(\mathbb{R}^{4})=\mathbb{Z}$, $H_{j}=0$ for $j>0$ (contractible); $H_{0}(S^{3})=H_{3}(S^{3})=\mathbb{Z}$; $H_{3}(\mathbb{R}^{4}\setminus\{0\})=\mathbb{Z}$.

**Summary.** $\mathbb{R}^{4}$ with the Euclidean norm is complete, contractible, $2$-connected and locally compact with compact balls; $\mathbb{R}^{4}\setminus\{0\}\simeq S^{3}$ with $\pi_{1}=\pi_{2}=0$, $\pi_{3}=\mathbb{Z}$; the unit sphere $S^{3}$ is the compact simply connected $3$-manifold and Lie group of unit quaternions, with the Hopf fibration $S^{3}\to S^{2}$; the space has one end and compactification $S^{4}$.
