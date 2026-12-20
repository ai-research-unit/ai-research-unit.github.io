# __The Ball and the Bicylinder in $\mathbb{C}^{3}$__

## Introduction

This article treats the ball $\mathbb{B}^{3}=\{\lVert Q\rVert<1\}$ and the polydisc (tricylinder) $\Delta^{3}=\{\lvert Q_{j}\rvert<1,\ j=1,2,3\}$ in $\mathbb{C}^{3}$: their automorphism groups $\mathrm{PU}(3,1)$ and $(\mathrm{PSL}_{2}(\mathbb{R}))^{3}\rtimes S_{3}$, the fact that they are not biholomorphic, their boundary geometry, their Reinhardt structure, the Bergman kernel, and the Schwarz lemma. The space is *The Complex Three-Dimensional Space*; the analysis is *Analysis on $\mathbb{C}^{3}$*; the general theory is *Bounded Symmetric Domains* and *The Bergman Kernel*.

**The comparison is the main point.** Both domains are bounded, connected, balanced complete Reinhardt domains. They are not biholomorphic: the automorphism group of $\mathbb{B}^{3}$ is $\mathrm{PU}(3,1)$ of real dimension $15$, while that of $\Delta^{3}$ is $(\mathrm{PSL}_{2}(\mathbb{R}))^{3}\rtimes S_{3}$ of real dimension $9$. The boundary of the ball is the smooth sphere $S^{5}$; the boundary of the polydisc has corners along the distinguished torus $\mathbb{T}^{3}$.

## The Two Domains

**The ball is the unit ball of the Hermitian norm and the polydisc is the product of three unit disks.**

**Definition.** The **ball** and the **polydisc** are
$$
\mathbb{B}^{3}=\{Q\in\mathbb{C}^{3}:\lvert Q_{1}\rvert^{2}+\lvert Q_{2}\rvert^{2}+\lvert Q_{3}\rvert^{2}<1\},
\qquad
\Delta^{3}=\{Q\in\mathbb{C}^{3}:\lvert Q_{j}\rvert<1,\ j=1,2,3\}.
$$
The **distinguished boundary** of $\Delta^{3}$ is the torus $\mathbb{T}^{3}=\{\lvert Q_{j}\rvert=1,\ j=1,2,3\}$; the **Shilov boundary** of the polydisc is $\mathbb{T}^{3}$ and that of the ball is $S^{5}=\partial\mathbb{B}^{3}$.

**Proposition (symmetries and volumes).** Both domains are bounded, connected, balanced and invariant under the coordinate torus $\mathbb{T}^{3}$; both are complete Reinhardt domains. The ball is invariant under $\mathrm{U}(3)$, the polydisc under independent disk rotations and coordinate permutations. Their volumes are
$$
\operatorname{vol}(\mathbb{B}^{3})=\frac{\pi^{3}}{3!}=\frac{\pi^{3}}{6},\qquad
\operatorname{vol}(\Delta^{3})=\pi^{3}.
$$

*Proof.* The defining inequalities show boundedness, connectedness, balancedness and torus invariance; completeness of a Reinhardt domain is the stability under replacing each coordinate by one of smaller modulus, which both inequalities satisfy. The volume of the ball is $\pi^{n}/n!$ for $n=3$, and the volume of $\Delta^{3}$ is the cube of the area $\pi$ of the disk.

## Automorphism Groups and Non-Biholomorphism

**The automorphism group of the ball is $\mathrm{PU}(3,1)$ of real dimension $15$; that of the polydisc is $(\mathrm{PSL}_{2}(\mathbb{R}))^{3}\rtimes S_{3}$ of real dimension $9$; hence the domains are not biholomorphic.**

**Theorem (the ball).** $\operatorname{Aut}(\mathbb{B}^{3})=\mathrm{PU}(3,1)$; it acts transitively on $\mathbb{B}^{3}$, with stabiliser of the origin $\mathrm{U}(3)$. Hence
$$
\dim_{\mathbb{R}}\mathrm{PU}(3,1)=\dim_{\mathbb{R}}\mathbb{B}^{3}+\dim_{\mathbb{R}}\mathrm{U}(3)=6+9=15.
$$

*Proof.* The group $\mathrm{U}(3,1)$ acts projectively and transitively on the ball via its identification with the unit ball of the projective action; the stabiliser of $0$ is the linear unitary group, by the Schwarz lemma below. The orbit-stabiliser dimension count gives $15$. The familiar Cayley-type maps
$$
Q\longmapsto\frac{a-P_{a}Q-\sqrt{1-\lVert a\rVert^{2}}\,(Q-P_{a}Q)}{1-\langle Q,a\rangle}
$$
with $a\in\mathbb{B}^{3}$ and $P_{a}$ the orthogonal projection onto $\mathbb{C}a$ are automorphisms sending $a$ to $0$.

**Theorem (the polydisc).** $\operatorname{Aut}(\Delta^{3})=(\operatorname{Aut}\Delta)^{3}\rtimes S_{3}=(\mathrm{PSL}_{2}(\mathbb{R}))^{3}\rtimes S_{3}$, where each factor acts coordinatewise by a disk automorphism and $S_{3}$ permutes the three coordinates; its real dimension is $3\cdot3=9$.

*Proof.* $\operatorname{Aut}(\Delta)=\mathrm{PSL}_{2}(\mathbb{R})$ has real dimension $3$. The product of the three automorphism groups acts coordinatewise and the permutation group permutes the factors. Conversely, an automorphism of the polydisc sends the Shilov boundary $\mathbb{T}^{3}$ to itself and the maximum modulus principle forces it to permute the three face structures, so it is of the displayed form; this is the standard Cartan argument for the polydisc.

**Corollary (non-biholomorphism).** There is no biholomorphism $\mathbb{B}^{3}\to\Delta^{3}$: it would conjugate the automorphism groups and hence force their real dimensions to be equal, whereas $15\neq9$.

*Proof.* The dimension of an automorphism group is a biholomorphic invariant, and the displayed dimensions differ.

## Boundary Geometry and Reinhardt Structure

**The boundary of the ball is smooth and strictly pseudoconvex; the boundary of the polydisc has corners at the distinguished torus, and both domains are logarithmically convex.**

**Proposition (the boundaries).** $\partial\mathbb{B}^{3}=S^{5}$ is a smooth real hypersurface with strictly positive Levi form; it is the Shilov boundary of the ball. For $\Delta^{3}$, $\partial\Delta^{3}\setminus\mathbb{T}^{3}$ consists of the open faces (products of two disks and one circle), and $\mathbb{T}^{3}$ is the Shilov boundary.

*Proof.* The boundary of the ball is the level set $\lVert Q\rVert=1$; strict pseudoconvexity is computed in *The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$*. The boundary of the product of three disks has the product structure; maximum modulus in one variable at a time shows that a continuous function holomorphic in $\Delta^{3}$ attains its maximum on $\mathbb{T}^{3}$, so $\mathbb{T}^{3}$ is the Shilov boundary.

**Proposition (logarithmic convexity).** Both domains are complete Reinhardt and logarithmically convex: the images of $\mathbb{B}^{3}$ and $\Delta^{3}$ under $Q\mapsto(\log\lvert Q_{1}\rvert,\log\lvert Q_{2}\rvert,\log\lvert Q_{3}\rvert)$ are
$$
\{t\in\mathbb{R}^{3}:\log(e^{2t_{1}}+e^{2t_{2}}+e^{2t_{3}})<0\}
\quad\text{and}\quad
\{t\in\mathbb{R}^{3}:t_{j}<0,\ j=1,2,3\},
$$
both convex. Hence the ball and the polydisc are domains of holomorphy.

*Proof.* The first set is a sublevel set of the convex function $\log\sum e^{2t_{j}}$, the second is an orthant. A complete Reinhardt domain with convex logarithmic image is a domain of holomorphy by the standard theorem of Reinhardt domains.

## Bergman Kernel and Schwarz Lemma

**The Bergman kernels are explicit: the ball kernel is $\frac{6}{\pi^{3}}(1-\langle Q,W\rangle)^{-4}$, the polydisc kernel is the product of three disk kernels.**

**Theorem (Bergman kernels).** For $Q,W$ in the domains,
$$
K_{\mathbb{B}^{3}}(Q,W)=\frac{6}{\pi^{3}}\frac{1}{(1-\langle Q,W\rangle)^{4}},
\qquad
K_{\Delta^{3}}(Q,W)=\frac{1}{\pi^{3}}\prod_{j=1}^{3}\frac{1}{(1-Q_{j}\bar W_{j})^{2}}.
$$

*Proof.* The general ball formula $K_{\mathbb{B}^{n}}(Q,W)=\frac{n!}{\pi^{n}}(1-\langle Q,W\rangle)^{-(n+1)}$ at $n=3$ gives the coefficient $6/\pi^{3}$ and exponent $4$. The Bergman space of a product is the tensor product of the Bergman spaces of the factors, so the kernel of $\Delta^{3}$ is the product of the three disk kernels $\pi^{-1}(1-\zeta\bar\omega)^{-2}$.

**Theorem (Schwarz lemma on the ball).** If $f:\mathbb{B}^{3}\to\mathbb{B}^{3}$ is holomorphic and $f(0)=0$, then
$$
\lVert f(Q)\rVert\le\lVert Q\rVert\qquad(Q\in\mathbb{B}^{3}),
$$
and equality at some $Q\neq0$ forces $f(Q)=UQ$ for a unitary $U\in\mathrm{U}(3)$.

*Proof.* Fix $Q\in\mathbb{B}^{3}$ and a unit vector $u\in\mathbb{C}^{3}$. The function $t\mapsto\langle f(tQ),u\rangle$ is holomorphic on the disk, maps the disk into the disk and vanishes at $0$; the one-variable Schwarz lemma gives $\lvert\langle f(tQ),u\rangle\rvert\le\lvert t\rvert$. Taking $t=1$ and $u$ in the direction of $f(Q)$ gives $\lVert f(Q)\rVert\le\lVert Q\rVert$. Equality at some $Q\neq0$ gives equality in the scalar Schwarz lemma on the line $\mathbb{C}Q$, so $f$ is linear of norm $1$, hence unitary.

## Summary

- $\mathbb{B}^{3}$ and $\Delta^{3}$ are bounded complete Reinhardt domains; $\operatorname{vol}(\mathbb{B}^{3})=\pi^{3}/6$, $\operatorname{vol}(\Delta^{3})=\pi^{3}$.
- $\operatorname{Aut}(\mathbb{B}^{3})=\mathrm{PU}(3,1)$ has real dimension $15$; $\operatorname{Aut}(\Delta^{3})=(\mathrm{PSL}_{2}(\mathbb{R}))^{3}\rtimes S_{3}$ has real dimension $9$; the domains are not biholomorphic.
- $\partial\mathbb{B}^{3}=S^{5}$ is smooth and strictly pseudoconvex; $\partial\Delta^{3}$ has corners at the distinguished torus $\mathbb{T}^{3}$, the Shilov boundary.
- $K_{\mathbb{B}^{3}}(Q,W)=\frac{6}{\pi^{3}}(1-\langle Q,W\rangle)^{-4}$; $K_{\Delta^{3}}$ is the product of the three disk kernels; the Schwarz lemma on the ball gives $\lVert f(Q)\rVert\le\lVert Q\rVert$ for $f(0)=0$.

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the norm.
- [Analysis on $\mathbb{C}^{3}$](analysis-on-c3.html), for holomorphic functions and the Cauchy formula.
- [The Unit Sphere and the Hopf Fibration on $\mathbb{C}^{3}$](the-unit-sphere-and-the-hopf-fibration-on-c3.html), for the boundary CR structure of the ball.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the compactification.
