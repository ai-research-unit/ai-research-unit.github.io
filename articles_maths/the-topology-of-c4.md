# __The Topology of $\mathbb{C}^4$__

## Introduction

This article treats the topology of $\mathbb{C}^4$ as a real eight-dimensional space: the Euclidean topology, the norm as a proper map, the unit ball and the unit sphere $S^7$, the complement of the origin, and the homotopy type of $\mathrm{GL}_4(\mathbb{C})$.

The space and the element are *The Complex Four-Dimensional Space*; the real coordinates and the operator $J$ are *The Realification of $\mathbb{C}^4$*; the compactifications are *The Compactifications of $\mathbb{C}^4$*; the sphere as a bundle is *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^4$*; the groups are *The Classical Groups of $\mathbb{C}^4$*. The general topology is *Real Topology*, *The Fundamental Group and Covering Spaces*, *Simplicial and Singular Homology* and *Homotopy Groups and Fibrations*.

**The topology of $\mathbb{C}^4$ is the topology of $\mathbb{R}^8$.** The complex structure is an extra operator, not a topological datum. The space is contractible, the punctured space is homotopy equivalent to $S^7$, and $\mathrm{GL}_4(\mathbb{C})$ is homotopy equivalent to $\mathrm{U}(4)$.

## The Euclidean Topology

**The norm and the distance make $\mathbb{C}^4$ a metric space isometric to $\mathbb{R}^8$, and the topology is the product topology of the eight real coordinates.**

**Definition.** The **norm** of $Q=(Q_t,Q_x,Q_y,Q_z)$ is
$$
\lVert Q\rVert=\sqrt{\sum_{\mu}\lvert Q_\mu\rvert^2},
$$
the **distance** is $d(Q_1,Q_2)=\lVert Q_1-Q_2\rVert$, and the topology is the metric topology.

**Proposition (the linear isometry).** The map
$$
\Phi:\mathbb{C}^4\longrightarrow\mathbb{R}^8,\qquad Q\longmapsto(q_t,q'_t,q_x,q'_x,q_y,q'_y,q_z,q'_z),
\qquad Q_\mu=q_\mu+iq'_\mu,
$$
is a real-linear isometry onto $\mathbb{R}^8$ with the Euclidean norm. Hence the topology of $\mathbb{C}^4$ is the Euclidean topology of $\mathbb{R}^8$.

*Proof.* The map is real-linear and bijective, and
$$
\lVert Q\rVert^2=\sum_\mu(q_\mu^2+{q'_\mu}^2)=\lVert\Phi(Q)\rVert^2.
$$
A linear isometry is a homeomorphism.

**Proposition (independence of the norm).** Any two norms on $\mathbb{C}^4$ are equivalent, so the topology does not depend on the norm.

*Proof.* All norms on a finite-dimensional real vector space are equivalent; apply to $\mathbb{R}^8$.

**Theorem (contractibility).** The space $\mathbb{C}^4$ is contractible, by the straight-line homotopy $H(t,Q)=(1-t)Q$.

*Proof.* The homotopy is continuous, with $H(0,Q)=Q$ and $H(1,Q)=0$.

**Corollary (the invariants).** $\mathbb{C}^4$ is path-connected and simply connected,
$$
\pi_n(\mathbb{C}^4)=0\quad(n\ge1),\qquad
H_0(\mathbb{C}^4;\mathbb{Z})=\mathbb{Z},\quad H_k(\mathbb{C}^4;\mathbb{Z})=0\ (k\ge1).
$$

**Proposition (global properties).** The space $\mathbb{C}^4$ is not compact, is complete, is $\sigma$-compact and is second countable.

## The Norm as a Proper Map

**The norm is proper; closed balls are compact, and a subset is compact exactly when it is closed and bounded.**

**Definition.** A continuous map $f:X\to Y$ of locally compact spaces is **proper** when $f^{-1}(K)$ is compact for every compact $K\subset Y$.

**Theorem (properness of the norm).** The norm $\lVert\cdot\rVert:\mathbb{C}^4\to[0,\infty)$ is proper; the preimage of $[0,R]$ is the closed ball of radius $R$, which is compact.

**Corollary (Heine–Borel).** A subset of $\mathbb{C}^4$ is compact exactly when it is closed and bounded.

**Corollary (closed balls are compact).** For every $R\ge0$, $\overline{B}^8_R=\{Q:\lVert Q\rVert\le R\}$ is compact.

**Remark (finite dimension).** Properness of the norm is the finite-dimensional phenomenon that fails in infinite-dimensional normed spaces; here it follows because the space is $\mathbb{R}^8$.

## The Unit Ball and the Unit Sphere

**The open unit ball is homeomorphic to the whole space; the closed unit ball is compact with boundary $S^7$; the sphere is compact, connected and simply connected.**

**Definition.** The **open unit ball**, **closed unit ball** and **unit sphere** are
$$
B^4=\{Q:\lVert Q\rVert<1\},\qquad
\overline B^4=\{Q:\lVert Q\rVert\le1\},\qquad
S^7=\{Q:\lVert Q\rVert=1\}.
$$

**Proposition (the open ball is the space).** The radial map
$$
B^4\longrightarrow\mathbb{C}^4,\qquad Q\longmapsto\frac{Q}{\sqrt{1-\lVert Q\rVert^2}},
$$
is a homeomorphism with inverse $R\mapsto R/\sqrt{1+\lVert R\rVert^2}$.

*Proof.* The two maps are continuous and inverse; the denominators are positive.

**Proposition (the closed ball).** $\overline B^4$ is compact, contractible and a topological manifold with boundary $S^7$.

**Theorem (the sphere).** The sphere $S^7$ is compact, connected, path-connected and simply connected, and
$$
H_0(S^7;\mathbb{Z})=H_7(S^7;\mathbb{Z})=\mathbb{Z},\qquad H_k(S^7;\mathbb{Z})=0\quad(0<k<7),
$$
with $\pi_1(S^7)=\cdots=\pi_6(S^7)=0$ and $\pi_7(S^7)=\mathbb{Z}$.

*Proof.* The sphere is closed and bounded in $\mathbb{R}^8$, hence compact; it is connected and simply connected in dimension at least $2$; its homology is computed by the cell decomposition $S^7=e^0\cup e^7$; the Hurewicz theorem gives $\pi_7(S^7)\cong\mathbb{Z}$.

**Theorem (not contractible).** The sphere $S^7$ is not contractible, and there is no retraction of $\overline B^4$ onto $S^7$.

*Proof.* A retraction would give $H_7(S^7)\to H_7(S^7)$ factoring through $H_7(\overline B^4)=0$, impossible since the inclusion induces the identity on $H_7$. Equivalently, the Brouwer fixed point theorem fails if a retraction exists.

**Remark (the link of the origin).** The sphere $S^7$ is the link of the origin in $\mathbb{C}^4$; the complement of the origin is a cylinder over it.

## The Complement of the Origin

**The complement of the origin is homeomorphic to $S^7\times(0,\infty)$ and deformation retracts onto $S^7$; it is homotopy equivalent to $S^7$.**

**Theorem (polar coordinates).** The map
$$
S^7\times(0,\infty)\longrightarrow\mathbb{C}^4\setminus\{0\},\qquad (u,r)\longmapsto ru,
$$
is a homeomorphism, with inverse $Q\mapsto(Q/\lVert Q\rVert,\lVert Q\rVert)$.

*Proof.* The map is continuous and bijective with continuous inverse; the norm is positive on the complement.

**Corollary (the deformation retraction).** The map $H(t,Q)=(1-t)Q+tQ/\lVert Q\rVert$ deformation retracts $\mathbb{C}^4\setminus\{0\}$ onto $S^7$. Hence
$$
\pi_k(\mathbb{C}^4\setminus\{0\})\cong\pi_k(S^7),\qquad
H_k(\mathbb{C}^4\setminus\{0\})\cong H_k(S^7).
$$

**Proposition (not the space).** $\mathbb{C}^4\setminus\{0\}$ is not homeomorphic to $\mathbb{C}^4$: the first has $H_7=\mathbb{Z}$ and is not simply connected in degree $7$, the second is contractible.

**Remark (the fundamental group).** Removing a point from $\mathbb{R}^8$ does not change the fundamental group because the complement retracts onto $S^7$, which is simply connected; the plane $\mathbb{R}^2\setminus\{0\}\simeq S^1$ is the exceptional case.

## The Group $\mathrm{GL}_4(\mathbb{C})$

**$\mathrm{GL}_4(\mathbb{C})$ is an open dense complex Lie group of complex dimension $16$ and real dimension $32$; it deformation retracts onto $\mathrm{U}(4)$, and its homotopy type is that of $\mathrm{U}(4)$.**

**Definition.** $\mathrm{GL}_4(\mathbb{C})=\{A\in\mathsf{M}_4(\mathbb{C}):\det A\neq0\}$.

**Proposition (open, dense and connected).** $\mathrm{GL}_4(\mathbb{C})$ is open and dense in $\mathsf{M}_4(\mathbb{C})$, is a complex Lie group of complex dimension $16$ and real dimension $32$, is connected, and is not compact.

*Proof.* It is the complement of the zero set of the determinant polynomial, hence open; its closure is the whole space because $A+\epsilon I$ is invertible for small generic $\epsilon$; connectedness follows from the polar decomposition or from the path $A\mapsto e^{t\log}$ after deformation; the determinant is unbounded, so the group is not compact.

**Theorem (polar decomposition).** Every $A\in\mathrm{GL}_4(\mathbb{C})$ is uniquely
$$
A=U\lvert A\rvert,\qquad U\in\mathrm{U}(4),\quad \lvert A\rvert=(A^{\dagger}A)^{1/2}\text{ positive definite}.
$$
The map $\mathrm{GL}_4(\mathbb{C})\to\mathrm{U}(4)\times P$, $A\mapsto(U,\lvert A\rvert)$, is a homeomorphism, where $P$ is the open cone of positive definite Hermitian matrices.

*Proof.* This is the polar decomposition of *The Singular Value Decomposition of the Operators on $\mathbb{C}^4$*; uniqueness follows because $\lvert A\rvert=(A^{\dagger}A)^{1/2}$ and $U=A\lvert A\rvert^{-1}$. The positive cone $P$ is convex, hence contractible.

**Corollary (the deformation retract).** $\mathrm{GL}_4(\mathbb{C})$ deformation retracts onto $\mathrm{U}(4)$ by $A\mapsto U$ in the polar decomposition; $P$ is convex, so $H(t,A)=U((1-t)\lvert A\rvert+tI)$ is a deformation retraction.

**Proposition (the unitary group).** $\mathrm{U}(4)$ is compact, connected and of real dimension $16$. The map
$$
\mathrm{U}(1)\times\mathrm{SU}(4)\longrightarrow\mathrm{U}(4),\qquad (\lambda,S)\longmapsto\lambda S,
$$
is a covering with kernel $\{(\lambda,\lambda^{-1}I):\lambda^4=1\}$ of order $4$, and as a manifold $\mathrm{U}(4)\cong \mathrm{SU}(4)\times S^1$. The group has
$$
\pi_1(\mathrm{U}(4))=\mathbb{Z},\qquad H^*(\mathrm{U}(4);\mathbb{Z})=\Lambda_{\mathbb{Z}}(x_1,x_3,x_5,x_7),
$$
the exterior algebra on generators of degrees $1,3,5,7$.

*Proof.* The unitary group is the stabiliser of the positive definite Hermitian form, compact and of real dimension $16$; its Lie algebra is the skew-Hermitian matrices. The determinant fibration $\mathrm{SU}(4)\to\mathrm{U}(4)\xrightarrow{\det}S^1$ has a section $\lambda\mapsto\operatorname{diag}(\lambda,1,1,1)$, so $\mathrm{U}(4)\cong\mathrm{SU}(4)\rtimes S^1$ as a manifold; the inclusion $\mathrm{SU}(4)\subset\mathrm{U}(4)$ is $(n-1)$-connected enough to give $\pi_1(\mathrm{U}(4))=\mathbb{Z}$, and the cohomology of $\mathrm{U}(n)$ is the exterior algebra on odd degrees $1,3,\dots,2n-1$.

**Corollary (the homotopy of $\mathrm{GL}_4(\mathbb{C})$).** $\mathrm{GL}_4(\mathbb{C})\simeq\mathrm{U}(4)$, so
$$
\pi_1(\mathrm{GL}_4(\mathbb{C}))=\mathbb{Z},\quad
\pi_2(\mathrm{GL}_4(\mathbb{C}))=0,\quad
\pi_3(\mathrm{GL}_4(\mathbb{C}))=\mathbb{Z},\quad
H^*(\mathrm{GL}_4(\mathbb{C});\mathbb{Z})=\Lambda_{\mathbb{Z}}(x_1,x_3,x_5,x_7).
$$

**Remark (not simply connected).** **$\mathrm{GL}_4(\mathbb{C})$ is connected but not simply connected**: the determinant gives the winding number $\pi_1=\mathbb{Z}$, and the universal cover is the group of pairs $(A,\log\det A)$ with $\det A\neq0$ and a continuous logarithm.

## Summary

- $\mathbb{C}^4\cong\mathbb{R}^8$ topologically, with the Euclidean norm proper; it is contractible and simply connected, and its reduced homology vanishes.
- $B^4\cong\mathbb{C}^4$; $\overline B^4$ is compact with boundary $S^7$; $S^7$ is compact, connected, simply connected, with homology $\mathbb{Z}$ in degrees $0$ and $7$ and homotopy $\pi_7=\mathbb{Z}$.
- $\mathbb{C}^4\setminus\{0\}\cong S^7\times(0,\infty)$ retracts onto $S^7$.
- $\mathrm{GL}_4(\mathbb{C})$ has complex dimension $16$ and real dimension $32$, deformation retracts onto $\mathrm{U}(4)$, and has $\pi_1=\mathbb{Z}$, $\pi_3=\mathbb{Z}$, cohomology $\Lambda(x_1,x_3,x_5,x_7)$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $B^4,\overline B^4$ | the open and closed unit balls |
| $S^7$ | the unit sphere, link of the origin |
| $\mathrm{U}(4)$ | the compact unitary group, deformation retract of $\mathrm{GL}_4(\mathbb{C})$ |
| $P$ | the cone of positive definite Hermitian matrices |
| $\Lambda(x_1,x_3,x_5,x_7)$ | the cohomology of $\mathrm{U}(4)$ and $\mathrm{GL}_4(\mathbb{C})$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Realification of $\mathbb{C}^4$](the-realification-of-c4.html), for the real reading.
- [The Compactifications of $\mathbb{C}^4$](the-compactifications-of-c4.html), for the compactifications.
- [The Unit Sphere and the Hopf Fibration on $\mathbb{C}^4$](the-unit-sphere-and-the-hopf-fibration-on-c4.html), for the sphere as a bundle.
- [The Classical Groups of $\mathbb{C}^4$](the-classical-groups-of-c4.html), for $\mathrm{U}(4)$ and $\mathrm{GL}_4(\mathbb{C})$.
- [The Topology of $\mathbb{C}^2$](the-topology-of-c2.html), for the dimension-two analogue.
