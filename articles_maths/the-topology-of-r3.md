# __The Topology of $\mathbb{R}^{3}$__

## Introduction

The space $\mathbb{R}^{3}$ carries the Euclidean topology of the norm; all norms on it are equivalent. This article treats the norm topology, the basic properties, the punctured space and the unit sphere $S^{2}$, and the ends. The space is *The Real Vector Space $\mathbb{R}^{3}$*; the general theory is *The Topology of $\mathbb{R}^{n}$*.

## The Norm Topology

**The norm.** $\lVert x\rVert=\sqrt{x_{1}^{2}+x_{2}^{2}+x_{3}^{2}}$, distance $d(x,y)=\lVert x-y\rVert$; the open balls generate the **Euclidean topology**.

**Equivalence of norms.** Every norm on $\mathbb{R}^{3}$ satisfies $c\lVert x\rVert\le\lVert x\rVert'\le C\lVert x\rVert$ (compactness of $S^{2}$), so the topology is canonical; it coincides with the product topology of three copies of $\mathbb{R}$.

**Continuity.** Every linear map $\mathbb{R}^{3}\to\mathbb{R}^{m}$ and every bilinear form is continuous; the topology does not depend on the choice of the basis. The Euclidean inner product and the cross product are continuous maps.

## Basic Properties

**Metric properties.** $\mathbb{R}^{3}$ is complete (coordinatewise limits), separable, second countable; **Heine–Borel**: a subset is compact iff closed and bounded; the closed unit ball is compact, the space is not.

**Connectedness and contractibility.** $\mathbb{R}^{3}$ is path-connected (segments), contractible ($H(x,t)=(1-t)x$); all homotopy groups vanish: $\pi_{j}(\mathbb{R}^{3})=0$ for all $j$.

**Local properties.** $\mathbb{R}^{3}$ is locally compact, a $3$-dimensional manifold, simply connected; it is not compact; the one-point compactification is $S^{3}$ (*The Compactifications of $\mathbb{R}^{3}$*).

## The Unit Sphere and the Complement of the Origin

**The unit sphere.** $S^{2}=\{x:\lVert x\rVert=1\}$ is compact, connected, a closed $2$-dimensional submanifold; it is simply connected ($\pi_{1}(S^{2})=0$) but not contractible: $\pi_{2}(S^{2})=\mathbb{Z}$, by the Hurewicz theorem since $H_{2}(S^{2})=\mathbb{Z}$ (*The Unit Sphere $S^{2}$*).

**The radial retraction.** $r(x)=x/\lVert x\rVert$ is a deformation retraction of $\mathbb{R}^{3}\setminus\{0\}$ onto $S^{2}$ via $H(x,t)=(1-t)x+t\,x/\lVert x\rVert$; hence
$$
\mathbb{R}^{3}\setminus\{0\}\simeq S^{2},\qquad \pi_{1}=0,\qquad \pi_{2}(\mathbb{R}^{3}\setminus\{0\})=\mathbb{Z},\qquad H_{2}=\mathbb{Z}.
$$
The punctured space is simply connected but not $2$-connected: the $2$-spheres around the origin are non-contractible and the class of a sphere is the generator of $\pi_{2}$. This contrasts with the plane, where the punctured plane retracts to $S^{1}$ and has $\pi_{1}=\mathbb{Z}$.

**The complement of a point.** For any $a\in\mathbb{R}^{3}$, $\mathbb{R}^{3}\setminus\{a\}\simeq S^{2}$ by translation; the punctured space is simply connected for $k\ge3$.

**The map to the sphere.** The radial projection $r$ is the polar coordinate projection; $\mathbb{R}^{3}\setminus\{0\}\cong S^{2}\times(0,\infty)$; the angular coordinates are two.

## The Orthogonal Group and the Ends

**The orthogonal group.** $\mathrm{O}(3)$ has dimension $3$ and two components; $\mathrm{SO}(3)\cong\mathbb{RP}^{3}$ is compact, connected, with $\pi_{1}=\mathbb{Z}/2$; its universal cover is $\mathrm{SU}(2)\cong S^{3}$. $\mathbb{R}^{3}$ has one end: the complement of a large closed ball is connected ($k\ge2$).

**The spheres.** $S^{2}$ is the boundary of the closed ball; the closed ball $D^{3}=\{x:\lVert x\rVert\le1\}$ is compact and convex, and its boundary is $S^{2}$; the open ball is homeomorphic to $\mathbb{R}^{3}$ by $x\mapsto x/(1-\lVert x\rVert)$.

**Summary.** $\mathbb{R}^{3}$ with the Euclidean norm is complete, contractible, simply connected and locally compact, with compact balls; $\mathbb{R}^{3}\setminus\{0\}\simeq S^{2}$ with $\pi_{1}=0$ and $\pi_{2}=\mathbb{Z}$; the unit sphere $S^{2}$ is the compact simply connected $2$-manifold; the space has one end and compactification $S^{3}$.
