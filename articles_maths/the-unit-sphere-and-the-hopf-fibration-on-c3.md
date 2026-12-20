# __The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$__

## Introduction

This article treats the unit sphere $S^{5}\subset\mathbb{C}^{3}$, the free action of the unit circle $S^{1}$ on it by scalar multiplication, the Hopf fibration $S^{1}\to S^{5}\to\mathbb{CP}^{2}$, its homotopy exact sequence, its Chern class, and the CR structure of $S^{5}$ as the boundary of the unit ball in $\mathbb{C}^{3}$.

The space is *The Complex Three-Dimensional Space*; the projective space is *The Complex Projective Space $\mathbb{CP}^{2}$*; the groups are *The Classical Groups of $\mathbb{C}^{3}$*; the topology is *The Topology of $\mathbb{C}^{3}$*. The general theory is *The Hopf Fibration*, *Fibrations* and *CR Structures*.

**The fibration is the central object.** The circle $S^{1}$ acts freely on $S^{5}$ by $e^{i\theta}\cdot Q=e^{i\theta}Q$, and the quotient is $\mathbb{CP}^{2}$:
$$
S^{1}\longrightarrow S^{5}\longrightarrow\mathbb{CP}^{2}.
$$
The total space $S^{5}$ is $4$-connected, $\pi_{5}(S^{5})=\mathbb{Z}$, and the fibration gives $\pi_{2}(\mathbb{CP}^{2})=\mathbb{Z}$ and $\pi_{1}(\mathbb{CP}^{2})=0$. The circle bundle is the unit sphere bundle of the tautological line bundle over $\mathbb{CP}^{2}$.

## The Unit Sphere

**The unit sphere $S^{5}$ is a smooth real hypersurface in $\mathbb{C}^{3}$, the boundary of the unit ball, and the total space of the Hopf fibration.**

**Definition.** The **unit sphere** of $\mathbb{C}^{3}$ is
$$
S^{5}=\{Q\in\mathbb{C}^{3}:H(Q,Q)=\lVert Q\rVert^{2}=1\}.
$$
The **unit ball** is $\mathbb{B}^{3}=\{Q:\lVert Q\rVert<1\}$ and the closed ball is the closure; $\partial\mathbb{B}^{3}=S^{5}$.

**Proposition (the manifold and the tangent space).** $S^{5}$ is a smooth compact real manifold of dimension $5$; at $Q\in S^{5}$ the tangent space is
$$
T_{Q}S^{5}=\{V\in\mathbb{C}^{3}:\operatorname{Re}H(Q,V)=0\}.
$$
The vector $iQ=JQ$ is tangent to $S^{5}$ and spans the fibre of the Hopf fibration through $Q$.

*Proof.* The sphere is the regular level set of the smooth function $\lVert Q\rVert^{2}$ at the value $1$, with derivative $V\mapsto2\operatorname{Re}H(Q,V)$; the tangent space is the kernel. Since $H(Q,iQ)=iH(Q,Q)=i$ has real part $0$, $iQ$ lies in the tangent space.

**Proposition (connectivity and low homotopy).** For $n\ge2$, $S^{n}$ is $(n-1)$-connected: $\pi_{k}(S^{n})=0$ for $k<n$, and $\pi_{n}(S^{n})=\mathbb{Z}$. In particular $S^{5}$ is $4$-connected, $\pi_{5}(S^{5})=\mathbb{Z}$, and $S^{5}$ is simply connected with $H_{0}(S^{5})=H_{5}(S^{5})=\mathbb{Z}$ and all other integral homology vanishing.

*Proof.* This is the standard connectivity and Hurewicz computation for spheres; the first nonzero homology of a simply connected space agrees with the first nonzero homotopy group by Hurewicz, giving $\pi_{5}(S^{5})=\mathbb{Z}$. The homology of $S^{5}$ follows from the Mayer–Vietoris decomposition into two contractible hemispheres.

## The Circle Action and the Hopf Fibration

**The unit circle acts freely on $S^{5}$; the quotient is $\mathbb{CP}^{2}$, and the resulting map is a principal $S^{1}$-bundle.**

**Definition.** The **Hopf action** of $S^{1}=\{e^{i\theta}:\theta\in\mathbb{R}/2\pi\mathbb{Z}\}$ on $S^{5}$ is
$$
e^{i\theta}\cdot Q=e^{i\theta}Q.
$$
The **Hopf map** is the quotient map
$$
\pi:S^{5}\longrightarrow\mathbb{CP}^{2},\qquad Q\longmapsto[Q_{1}:Q_{2}:Q_{3}],
$$
sending $Q$ to the complex line $\mathbb{C}Q$.

**Theorem (the principal bundle).** The Hopf action is free and proper, the quotient is $\mathbb{CP}^{2}$, and $\pi$ is the projection of a principal $S^{1}$-bundle
$$
S^{1}\longrightarrow S^{5}\xrightarrow{\ \pi\ }\mathbb{CP}^{2}.
$$
Every fibre is a great circle $S^{1}$; the local trivialisations over the affine charts $Q_{j}\neq0$ of $\mathbb{CP}^{2}$ are given by rescaling $Q$ to unit norm.

*Proof.* If $e^{i\theta}Q=Q$ with $\lVert Q\rVert=1$, then $e^{i\theta}=1$, so the action is free; it is proper because $S^{1}$ is compact. The quotient identifies two unit vectors exactly when they are nonzero complex multiples, hence is the set of complex lines in $\mathbb{C}^{3}$, namely $\mathbb{CP}^{2}$. On the chart $Q_{j}\neq0$, every line has a unique representative with $Q_{j}>0$ real (or with the $j$-th coordinate equal to a chosen positive real number), and the fibre coordinate is the remaining phase.

**Proposition (the tautological bundle).** The Hopf fibration is the unit sphere bundle of the tautological line bundle $\mathcal{O}(-1)$ over $\mathbb{CP}^{2}$; the associated complex line bundle has first Chern class $-h$, where $h$ is the positive generator of $H^{2}(\mathbb{CP}^{2};\mathbb{Z})$. Its Euler class is $\pm h$, with the sign determined by the chosen orientation of the circle.

*Proof.* The total space of $\mathcal{O}(-1)$ is $\{ (Q,L):Q\in L\subset\mathbb{C}^{3}\}$, and the unit vectors in $L$ form $S^{5}$; the projection to $\mathbb{CP}^{2}$ is the Hopf map. The tautological line bundle is dual to the hyperplane bundle $\mathcal{O}(1)$ of first Chern class $h$, hence has first Chern class $-h$; the Euler class of the oriented real $2$-plane bundle agrees with $c_{1}$.

## Homotopy and Cohomology

**The long exact sequence of the Hopf fibration computes the low homotopy groups of $\mathbb{CP}^{2}$ and the bundle class.**

**Proposition (the homotopy exact sequence).** The fibration gives the exact sequence
$$
\cdots\to\pi_{k}(S^{1})\to\pi_{k}(S^{5})\to\pi_{k}(\mathbb{CP}^{2})\to\pi_{k-1}(S^{1})\to\cdots
$$
and therefore
$$
\pi_{1}(\mathbb{CP}^{2})=0,\qquad \pi_{2}(\mathbb{CP}^{2})=\mathbb{Z},\qquad \pi_{3}(\mathbb{CP}^{2})=0,\qquad \pi_{4}(\mathbb{CP}^{2})=0,\qquad \pi_{5}(\mathbb{CP}^{2})=\mathbb{Z}.
$$

*Proof.* Since $\pi_{k}(S^{1})=0$ for $k\ge2$ and $\pi_{1}(S^{1})=\mathbb{Z}$, the sequence reduces to isomorphisms $\pi_{k}(S^{5})\cong\pi_{k}(\mathbb{CP}^{2})$ for $2\le k\le5$, except at $k=2$ where $\pi_{2}(S^{5})=0$ and the boundary map $\pi_{2}(\mathbb{CP}^{2})\to\pi_{1}(S^{1})=\mathbb{Z}$ is an isomorphism. Using $\pi_{k}(S^{5})=0$ for $k<5$ and $\pi_{5}(S^{5})=\mathbb{Z}$ gives the stated groups.

**Proposition (the cohomology ring).** $H^{*}(\mathbb{CP}^{2};\mathbb{Z})=\mathbb{Z}[h]/(h^{3})$ with $\lvert h\rvert=2$; thus $H^{0}=H^{2}=H^{4}=\mathbb{Z}$ and the odd groups vanish. The Hopf bundle has $c_{1}=-h$, and the Gysin sequence of the circle bundle shows that cup product with the Euler class maps $H^{0}$ to $H^{2}$ and $H^{2}$ to $H^{4}$ isomorphically.

*Proof.* The cell decomposition of $\mathbb{CP}^{2}$ has one cell in real dimensions $0,2,4$, giving cohomology $\mathbb{Z}$ in degrees $0,2,4$ and zero in odd degrees. The generator $h$ is the first Chern class of $\mathcal{O}(1)$, and $h^{2}$ is the top generator because $\int_{\mathbb{CP}^{2}}h^{2}=1$. The Gysin sequence of the oriented circle bundle has the multiplication by the Euler class as its connecting map, giving the stated isomorphisms.

## The CR Structure of $S^{5}$

**As the boundary of the unit ball, $S^{5}$ carries a natural strictly pseudoconvex CR structure whose characteristic foliation is the Hopf fibration.**

**Definition.** On $S^{5}$, the **complex tangent space** at $Q$ is the maximal $J$-invariant subspace of $T_{Q}S^{5}$:
$$
T_{Q}^{1,0}S^{5}=T_{Q}S^{5}\cap J(T_{Q}S^{5})=\{V\in\mathbb{C}^{3}:H(Q,V)=0\},
\qquad
T_{Q}^{0,1}S^{5}=\{V:H(V,Q)=0\},
$$
a complex two-dimensional space; the **Levi form** is the restriction of $H$ to $T^{1,0}S^{5}$.

**Theorem (strict pseudoconvexity).** The Levi form of $S^{5}$ is positive definite: $H(V,V)>0$ for every nonzero $V\in T^{1,0}_{Q}S^{5}$. Hence $S^{5}=\partial\mathbb{B}^{3}$ is strictly pseudoconvex, and the real tangent space splits as
$$
T_{Q}S^{5}=(T_{Q}^{1,0}S^{5}\oplus T_{Q}^{0,1}S^{5})\oplus\mathbb{R}\,iQ,
$$
so the characteristic line bundle is spanned by $iQ$.

*Proof.* $H(V,V)>0$ for $V\neq0$ by positive definiteness of the standard Hermitian form; the complex tangent space is the Hermitian orthogonal complement of the complex line $\mathbb{C}JQ$ in the complexification of the tangent space, and $iQ$ spans the characteristic direction. The positivity is the definition of strict pseudoconvexity for the sphere.

**Remark (the characteristic foliation).** The leaves of the characteristic foliation of the CR structure are exactly the Hopf circles $S^{1}\cdot Q$; the quotient is $\mathbb{CP}^{2}$ with its complex structure. The Hopf fibration is thus the quotient of the boundary CR structure by its characteristic leaves, and the ball $\mathbb{B}^{3}$ is the strictly pseudoconvex domain whose boundary is the total space.

## Summary

- $S^{5}\subset\mathbb{C}^{3}$ is a smooth compact $5$-manifold, $4$-connected, with $\pi_{5}(S^{5})=\mathbb{Z}$; the sphere is the boundary of the unit ball $\mathbb{B}^{3}$.
- The free action $e^{i\theta}\cdot Q=e^{i\theta}Q$ gives the principal circle bundle $S^{1}\to S^{5}\to\mathbb{CP}^{2}$, the unit sphere bundle of the tautological line bundle $\mathcal{O}(-1)$.
- $\pi_{1}(\mathbb{CP}^{2})=0$, $\pi_{2}(\mathbb{CP}^{2})=\mathbb{Z}$, $\pi_{3}=\pi_{4}=0$, $\pi_{5}=\mathbb{Z}$; $H^{*}(\mathbb{CP}^{2})=\mathbb{Z}[h]/(h^{3})$ with $\lvert h\rvert=2$.
- The CR structure on $S^{5}=\partial\mathbb{B}^{3}$ is strictly pseudoconvex with characteristic foliation the Hopf circles.

## Summary of Notation

| symbol | meaning |
|---|---|
| $S^{5}$ | the unit sphere in $\mathbb{C}^{3}$, dimension $5$ |
| $\mathbb{B}^{3}$ | the unit ball in $\mathbb{C}^{3}$ |
| $S^{1}\to S^{5}\to\mathbb{CP}^{2}$ | the Hopf fibration |
| $\pi$ | the Hopf map $Q\mapsto[Q_{1}:Q_{2}:Q_{3}]$ |
| $h$ | the positive generator of $H^{2}(\mathbb{CP}^{2};\mathbb{Z})$ |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the sphere and the ball.
- [The Topology of $\mathbb{C}^{3}$](the-topology-of-c3.html), for the homotopy of the sphere and the general linear group.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the quotient and its cell decomposition.
