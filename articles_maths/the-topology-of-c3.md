# __The Topology of $\mathbb{C}^{3}$__

## Introduction

This article treats the topology of the complex three-dimensional space: the identification $\mathbb{C}^{3}\cong\mathbb{R}^{6}$, contractibility, the norm as a proper map, the unit sphere $S^{5}$, the complement of the origin, the homotopy type of $\mathrm{GL}_{3}(\mathbb{C})$ and its relation to $\mathrm{U}(3)$, the fundamental group $\mathbb{Z}$, and the low homology and homotopy groups.

The space and the basis are *The Complex Three-Dimensional Space*; the groups are *The Classical Groups of $\mathbb{C}^{3}$*; the sphere and fibration are *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$*; the compactifications are *The Compactifications of $\mathbb{C}^{3}$*. The general theory is *Homotopy* and *Singular Homology*.

**The main topological facts are these.** $\mathbb{C}^{3}\cong\mathbb{R}^{6}$ is contractible; the norm $\lVert\cdot\rVert:\mathbb{C}^{3}\to[0,\infty)$ is proper with $\lVert Q\rVert=1$ on $S^{5}$; $\mathbb{C}^{3}\setminus\{0\}\simeq S^{5}$; and $\mathrm{GL}_{3}(\mathbb{C})$ deformation retracts onto $\mathrm{U}(3)$, so $\pi_{1}(\mathrm{GL}_{3}(\mathbb{C}))=\mathbb{Z}$ and the homotopy of $\mathrm{GL}_{3}(\mathbb{C})$ is that of $\mathrm{U}(3)$.

## Euclidean Structure and Contractibility

**The space $\mathbb{C}^{3}$ is the Euclidean space $\mathbb{R}^{6}$; it is contractible and its norm has the unit sphere $S^{5}$ as the only nonzero level that matters homotopically.**

**Proposition (the identification with $\mathbb{R}^{6}$).** The map
$$
(Q_{1},Q_{2},Q_{3})\longmapsto(\operatorname{Re}Q_{1},\operatorname{Im}Q_{1},\operatorname{Re}Q_{2},\operatorname{Im}Q_{2},\operatorname{Re}Q_{3},\operatorname{Im}Q_{3})
$$
is an isomorphism of real vector spaces $\mathbb{C}^{3}\to\mathbb{R}^{6}$ carrying $H(Q,Q)=\sum_j\lvert Q_j\rvert^2$ to the squared Euclidean norm. In particular $\mathbb{C}^{3}$ is contractible, and $H^{k}(\mathbb{C}^{3})=0$ for $k>0$.

*Proof.* The map is real-linear, bijective, and carries the Hermitian norm to the sum of squares of the six real coordinates. The straight-line homotopy $Q\mapsto(1-t)Q$ contracts the space to $0$, so it is contractible and has the homology of a point.

**Proposition (the norm and the sphere).** The norm $\lVert\cdot\rVert:\mathbb{C}^{3}\to[0,\infty)$ is proper; its unit sphere $S^{5}=\{Q:\lVert Q\rVert=1\}$ is a smooth compact manifold of real dimension $5$, and the map
$$
S^{5}\times(0,\infty)\longrightarrow\mathbb{C}^{3}\setminus\{0\},\qquad (u,r)\longmapsto ru
$$
is a homeomorphism. Hence $\mathbb{C}^{3}\setminus\{0\}$ deformation retracts onto $S^{5}$, and is simply connected with $H_{5}(\mathbb{C}^{3}\setminus\{0\})\cong\mathbb{Z}$.

*Proof.* The inverse sends $Q\neq0$ to $(Q/\lVert Q\rVert,\lVert Q\rVert)$, and both maps are continuous; the deformation retraction is $Q\mapsto(1-t)Q+tQ/\lVert Q\rVert$. Since $5\ge2$, $S^{5}$ is simply connected, and its top homology is $\mathbb{Z}$.

## The Homotopy Type of the General Linear Group

**The polar decomposition gives a deformation retraction of $\mathrm{GL}_{3}(\mathbb{C})$ onto $\mathrm{U}(3)$; the fundamental group of both groups is $\mathbb{Z}$.**

**Theorem (the retraction).** The polar decomposition $A=U\lvert A\rvert$ produces a deformation retraction
$$
\mathrm{GL}_{3}(\mathbb{C})\longrightarrow\mathrm{U}(3),\qquad A\longmapsto U=A\lvert A\rvert^{-1}.
$$
Consequently $\mathrm{GL}_{3}(\mathbb{C})$ and $\mathrm{U}(3)$ have the same homotopy type, and the inclusion $\mathrm{U}(3)\hookrightarrow\mathrm{GL}_{3}(\mathbb{C})$ is a homotopy equivalence. The same holds for $\mathrm{SL}_{3}(\mathbb{C})$ and $\mathrm{SU}(3)$.

*Proof.* The polar decomposition of *The Singular Value Decomposition of the Operators on $\mathbb{C}^{3}$* writes $A=U\lvert A\rvert$ uniquely with $U$ unitary and $\lvert A\rvert=(A^{\dagger}A)^{1/2}$ positive definite. For each $t\in[0,1]$, the matrix $\lvert A\rvert^{t}$ is positive definite with eigenvalues $\sigma_i^{t}>0$, hence invertible; the homotopy $H(A,t)=U\lvert A\rvert^{t}$ connects $U$ at $t=0$ to $A$ at $t=1$ and stays in $\mathrm{GL}_{3}(\mathbb{C})$. Thus $A\mapsto U$ is a deformation retraction. For $\mathrm{SL}_{3}$, the determinant of $U$ equals that of $A$, so the retraction restricts to $\mathrm{SL}_{3}\to\mathrm{SU}_{3}$.

**Proposition (the fundamental group).** $\pi_{1}(\mathrm{U}(3))\cong\mathbb{Z}$; hence $\pi_{1}(\mathrm{GL}_{3}(\mathbb{C}))\cong\mathbb{Z}$. The determinant induces an isomorphism $\pi_{1}(\mathrm{U}(3))\to\pi_{1}(S^{1})=\mathbb{Z}$, and $\pi_{1}(\mathrm{SU}(3))=0$.

*Proof.* The unitary group is connected and the determinant $\mathrm{U}(3)\to S^{1}$ is a fibration with fibre $\mathrm{SU}(3)$. The long exact sequence gives
$$
\pi_{1}(\mathrm{SU}(3))\to\pi_{1}(\mathrm{U}(3))\to\pi_{1}(S^{1})\to\pi_{0}(\mathrm{SU}(3)).
$$
The group $\mathrm{SU}(3)$ is simply connected (the fibration $\mathrm{SU}(2)\to\mathrm{SU}(3)\to S^{5}$ has total space simply connected because $S^{5}$ is simply connected and $\mathrm{SU}(2)=S^{3}$ is simply connected), so $\pi_{1}(\mathrm{SU}(3))=0$ and $\pi_{1}(\mathrm{U}(3))\cong\pi_{1}(S^{1})=\mathbb{Z}$. The retraction gives the same for $\mathrm{GL}_{3}(\mathbb{C})$.

**Proposition (low homology and homotopy).** The integral homology of $\mathrm{U}(3)$ is exterior on generators of degrees $1,3,5$:
$$
H_{0}=\mathbb{Z},\quad H_{1}=\mathbb{Z},\quad H_{3}=\mathbb{Z},\quad H_{5}=\mathbb{Z},\quad H_{8}=\mathbb{Z},\quad H_{k}=0\ \text{otherwise}.
$$
The low homotopy groups are $\pi_{1}(\mathrm{U}(3))=\mathbb{Z}$, $\pi_{2}(\mathrm{U}(3))=0$, $\pi_{3}(\mathrm{U}(3))=\mathbb{Z}$, $\pi_{4}(\mathrm{U}(3))=0$. For the complementary dual, $\mathrm{SU}(3)$ has $H_{3}=H_{5}=\mathbb{Z}$ and $H_{1}=H_{2}=0$.

*Proof.* The fibration $\mathrm{U}(3)\to\mathrm{U}(3)/\mathrm{U}(2)\cong S^{5}$ has fibre $\mathrm{U}(2)$ and gives the cohomology of $\mathrm{U}(3)$ inductively from the exterior generators of degrees $1,3$ for $\mathrm{U}(2)$ and the degree $5$ class pulled from the base; the Poincaré polynomial is $(1+t)(1+t^{3})(1+t^{5})$, whose coefficients are $1$ in degrees $0,1,3,5,8$ and vanish otherwise. The homotopy groups follow from the fibration $\mathrm{SU}(3)\to\mathrm{U}(3)\to S^{1}$ and the fibration $\mathrm{SU}(2)\to\mathrm{SU}(3)\to S^{5}$: $\pi_{3}(\mathrm{U}(3))=\pi_{3}(\mathrm{SU}(3))=\pi_{3}(S^{3})=\mathbb{Z}$ and $\pi_{2}(\mathrm{U}(3))=\pi_{2}(\mathrm{SU}(3))=0$.

## Summary

- $\mathbb{C}^{3}\cong\mathbb{R}^{6}$ is contractible; the norm is proper and $\mathbb{C}^{3}\setminus\{0\}\simeq S^{5}$.
- $\mathrm{GL}_{3}(\mathbb{C})$ deformation retracts onto $\mathrm{U}(3)$ by polar decomposition, and $\mathrm{SL}_{3}(\mathbb{C})$ onto $\mathrm{SU}(3)$.
- $\pi_{1}(\mathrm{GL}_{3}(\mathbb{C}))=\pi_{1}(\mathrm{U}(3))=\mathbb{Z}$ via the determinant; $\mathrm{SU}(3)$ is simply connected.
- $H_{k}(\mathrm{U}(3);\mathbb{Z})$ is $\mathbb{Z}$ in degrees $0,1,3,5,8$ and $0$ otherwise; $\pi_{3}(\mathrm{U}(3))=\mathbb{Z}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{C}^{3}\cong\mathbb{R}^{6}$ | the underlying real vector space |
| $S^{5}$ | the unit sphere in $\mathbb{C}^{3}$ |
| $\mathrm{GL}_{3}(\mathbb{C})\simeq\mathrm{U}(3)$ | the polar deformation retraction |
| $\pi_{1}(\mathrm{GL}_{3}(\mathbb{C}))=\mathbb{Z}$ | the fundamental group via the determinant |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the norm.
- [The Classical Groups of $\mathbb{C}^{3}$](the-classical-groups-of-c3.html), for $\mathrm{GL}_{3}$ and $\mathrm{U}(3)$.
- [The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$](the-unit-sphere-and-the-hopf-fibration-on-c3.html), for the fibration.
- [The Compactifications of $\mathbb{C}^{3}$](the-compactifications-of-c3.html), for the compactifications.
