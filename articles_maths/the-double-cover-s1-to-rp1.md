# __The Double Cover $S^{1}\to\mathbb{RP}^{1}$__

## Introduction

The circle $S^{1}\subset\mathbb{R}^{2}$ is the twofold cover of the real projective line $\mathbb{RP}^{1}$, the space of lines of $\mathbb{R}^{2}$. This article treats the covering map, its deck group, the identification $\mathbb{RP}^{1}\cong S^{1}$ and the degree-two map, the relation to the tautological line bundle and the reading of the bundle as the one-dimensional Hopf-type bundle with fibre $S^{0}$. It is not a Hopf fibration: the Hopf fibrations have fibre $S^{1}$, $S^{3}$ or $S^{7}$. The space is *The n-Dimensional Real Vector Space* at $n=2$; the topology is *The Topology of $\mathbb{R}^{n}$*; the spheres are *The Unit Sphere $S^{2}$* and *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*.

## The Covering Map

**Definition.** Let $p:S^{1}\to\mathbb{RP}^{1}$ send $z\in S^{1}$ to the line $\mathbb{R}z=\{tz:t\in\mathbb{R}\}$, equivalently to the pair $\{z,-z\}$. This is the quotient map for the antipodal action of $\mathbb{Z}/2$ on $S^{1}$.

**Proposition (a twofold covering).** $p$ is a **covering map** of degree $2$: every point of $\mathbb{RP}^{1}$ has a neighbourhood $U$ with $p^{-1}(U)$ the disjoint union of two open sets each mapped homeomorphically onto $U$.

*Proof.* The map is continuous, surjective and $p(z)=p(z')$ if and only if $z'=\pm z$. Take a line $\ell$ and an open arc $U$ in the circle of directions of angular width $<\pi$; its inverse image is two disjoint arcs, each mapped homeomorphically. The fibre over each point is the two-point set $S^{0}=\{\pm1\}$.

**The deck group.** The deck transformations are the two maps $z\mapsto z$ and $z\mapsto -z$; the deck group is $\mathbb{Z}/2$, acting antipodally.

**The fundamental group.** $\mathbb{RP}^{1}\cong S^{1}$ has $\pi_1(\mathbb{RP}^{1})=\mathbb{Z}$, and the induced map $p_*:\pi_1(S^{1})=\mathbb{Z}\to\pi_1(\mathbb{RP}^{1})=\mathbb{Z}$ is multiplication by $2$: the connected twofold covers of the circle are classified by the subgroups $2\mathbb{Z}$. The cover $S^{1}\to\mathbb{RP}^{1}$ is the cover associated with $2\mathbb{Z}$, and the circle is not its own universal cover through this map since it is not simply connected.

**The tautological bundle.** Let $\gamma^{1}$ be the tautological line bundle over $\mathbb{RP}^{1}$, of fibre the line $\ell\subset\mathbb{R}^{2}$ over the point $\ell$. Its total space is the open **Möbius band**; its unit sphere bundle has fibre $S^{0}=\{\pm u\}$ over each unit vector $u$ in the line, and its total space is the circle $S^{1}$: the boundary of the closed Möbius band. The map $S^{1}\to\mathbb{RP}^{1}$ sending a unit vector to its line is exactly this sphere bundle, so the double cover is the unit sphere bundle of the tautological line, whose total space is the boundary of the Möbius band.

## The Identification $\mathbb{RP}^{1}\cong S^{1}$

**The map by angle doubling.** Write $z=\cos\theta+i\sin\theta\in S^{1}=\{e^{i\theta}\}$; the line is determined by $\theta$ modulo $\pi$. The map
$$
q:S^{1}\to S^{1},\qquad e^{i\theta}\mapsto e^{2i\theta},
$$
identifies $\mathbb{RP}^{1}$ with $S^{1}$: $q$ is a continuous surjection with $q(z)=q(z')$ if and only if $z'=\pm z$, so it induces a homeomorphism $\mathbb{RP}^{1}\to S^{1}$. In this identification the covering $p$ is the degree-two map $z\mapsto z^{2}$.

**The consequences.** $\mathbb{RP}^{1}$ is a compact connected one-dimensional manifold without boundary, homeomorphic to $S^{1}$; its fundamental group is $\mathbb{Z}$ (with $\pi_1(S^{1})\to\pi_1(\mathbb{RP}^{1})$ the multiplication by $2$ under the identification). The two identification maps $z\mapsto z^{2}$ and $z\mapsto z^{-2}$ differ by the orientation of $\mathbb{RP}^{1}$.

**The general projective space.** The same construction in dimension $n$ gives the twofold cover $S^{n}\to\mathbb{RP}^{n}$ with deck group $\mathbb{Z}/2$ and fibre $S^{0}$; it is the **antipodal cover**, and $S^{n}$ is the universal cover of $\mathbb{RP}^{n}$ for $n\ge2$ (*The Compactifications of $\mathbb{R}^{n}$*). For $n=1$ the circle is not simply connected and the cover is not a universal cover; the universal cover of $\mathbb{RP}^{1}\cong S^{1}$ is the line $\mathbb{R}$.

## Why It Is Not a Hopf Fibration

**The Hopf fibrations.** The Hopf fibrations are the bundles (fibre, total, base)
$$
S^{1}\to S^{3}\to S^{2},\qquad S^{3}\to S^{7}\to S^{4},\qquad S^{7}\to S^{15}\to S^{8},
$$
together with the complex family $S^{1}\to S^{2n+1}\to\mathbb{CP}^{n}$; in each case the fibre is a connected sphere and the structure group is a compact Lie group ($S^{1}$, $S^{3}$, …). The degenerate member of the family of the division algebras with fibre $S^{0}$ is the map $S^{1}\to S^{1}$, $z\mapsto z^{2}$, which is the double cover of the circle.

**The difference.** The cover $S^{1}\to\mathbb{RP}^{1}$ has fibre $S^{0}=\{\pm1\}$ and deck group $\mathbb{Z}/2$, discrete; it is a covering, not a fibration by a Lie group. It is a Hopf bundle only in the degenerate sense of the fibre $S^{0}$. The Hopf fibration with base $S^{2}$ and fibre $S^{1}$ is *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*.

## The Low-Dimensional Geometry

**In coordinates.** $S^{1}=\{(x,y):x^{2}+y^{2}=1\}$, $\mathbb{RP}^{1}=\{\text{lines through }0\in\mathbb{R}^{2}\}=\{(u,v)\neq(0,0)\}/{\sim}$ with $(u,v)\sim(\lambda u,\lambda v)$ for $\lambda\neq0$; the map $(x,y)\mapsto[x:y]$ has fibre $\{\pm(x,y)\}$ on the circle.

**The circle group.** $S^{1}=\mathrm{SO}(2)$: the rotations of *The Euclidean Plane*; the quotient $\mathbb{RP}^{1}=S^{1}/\{\pm1\}$ is the space of unoriented directions; $\mathrm{O}(2)/\mathrm{SO}(2)=\mathbb{Z}/2$ records the two orientations of the plane (*The Classical Groups of $\mathbb{R}^{2}$*).

**The link with the complex structures.** The two points $J_0$ and $-J_0$ of the space of complex structures on $\mathbb{R}^{2}$ are the two orientations of the plane; the antipodal pair on $S^{1}$ is the same choice (*The Complex Structures on $\mathbb{R}^{2}$*).

**Summary.** $S^{1}\to\mathbb{RP}^{1}$, $z\mapsto\{z,-z\}$, is the twofold covering with deck group $\mathbb{Z}/2$ and fibre $S^{0}$; $\mathbb{RP}^{1}\cong S^{1}$ via angle doubling, so the map is $z\mapsto z^{2}$; it is the unit sphere bundle of the tautological line over $\mathbb{RP}^{1}$ (the boundary of the Möbius band) and it is not a Hopf fibration.
