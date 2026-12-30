# __The Topology of the Zero-Divisor Cone of the Reduced Biquaternions__

## Introduction

The reduced biquaternion algebra is not a division algebra, and its zero divisors are not scattered through it: they form the vanishing set of the reduced norm,
$$
\mathcal Z=\{\breve Q\in\mathbb{B}_{\mathrm{red}}:\langle \breve Q\rangle_{\mathrm{ts}}=0\}=\{Q_+=0\}\cup\{Q_-=0\},
$$
a real cone of real dimension two in the real four-dimensional algebra, the union of two complex lines meeting at the origin. This article treats that set as a topological object: its shape and its two planes, its cone structure and its link in the Euclidean unit sphere, its components, the nature of its singular point, its complement, the distance of an element to it, and its reading as the union of the two maximal ideals. Nothing below is read from the four products as forms: the set is selected by the failure of invertibility alone, and the only metric input is the Euclidean norm of the underlying space.

**The results.** The set $\mathcal Z$ is the union of the two complex lines $\mathcal I_+=\mathbb{C}\Pi_{\mathrm{id},++}=\{Q_-=0\}$ and $\mathcal I_-=\mathbb{C}\Pi_{\mathrm{id},--}=\{Q_+=0\}$, each a real plane, meeting in $\{0\}$; it is a real and complex cone, closed, connected, path-connected, contractible, of empty interior and of Lebesgue measure zero, non-compact; it is the boundary of the group of invertibles; the origin is its only singular point, since $\mathcal Z\setminus\{0\}$ is a smooth real $2$-manifold with two connected components, each diffeomorphic to $\mathbb{C}^{\times}$. The link $\mathcal Z\cap S^{3}$ is the union of the two disjoint circles $\{Q_-=0,\lvert Q_+\rvert=\sqrt2\}$ and $\{Q_+=0,\lvert Q_-\rvert=\sqrt2\}$, which are linked in $S^{3}$ with linking number one. The distance of an element to $\mathcal Z$ is $\tfrac{1}{\sqrt2}\min(\lvert Q_+\rvert,\lvert Q_-\rvert)$, because the two planes are orthogonal in the Euclidean form.

**The boundaries.** The algebraic statements — the two ideals, the idempotents, the invertibility criterion — are *The Group of Invertibles of the Algebra of the Reduced Biquaternions* and *Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions*. The metric and the sphere are *The Euclidean Topology of the Reduced Biquaternion Algebra*. The projective reading of the same set is *The Null Quadric and Its Projective Geometry*. The group of invertibles as an object is *The Reduced Biquaternion Group of Invertibles as a Topological Group*.

## The Shape and the Two Planes

**Theorem (the shape).** The zero-divisor set is the union of the two idempotent lines,
$$
\boxed{\;
\mathcal Z=\mathcal I_+\cup\mathcal I_-,\qquad \mathcal I_+=\mathbb{C}\Pi_{\mathrm{id},++}=\{Q_-=0\},\qquad \mathcal I_-=\mathbb{C}\Pi_{\mathrm{id},--}=\{Q_+=0\},
\;}
$$
where in complex coordinates
$$
\mathcal I_+=\{\breve Q=Q_t+Q_r\vec u_{\mathrm r}:Q_t=-iQ_r\},\qquad \mathcal I_-=\{\breve Q=Q_t+Q_r\vec u_{\mathrm r}:Q_t=iQ_r\}.
$$
Each of $\mathcal I_\pm$ is a real two-dimensional subspace of $\mathbb{B}_{\mathrm{red}}\cong\mathbb{R}^{4}$, a copy of $\mathbb{C}$, and the two meet only at the origin: $\mathcal I_+\cap\mathcal I_-=\{0\}$.

*Proof.* $\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-=(Q_t-iQ_r)(Q_t+iQ_r)$ vanishes exactly when one factor does; the vanishing of $Q_-=Q_t+iQ_r$ is the condition $Q_t=-iQ_r$, a complex line, that is a real plane, and the vanishing of $Q_+=Q_t-iQ_r$ is $Q_t=iQ_r$. An element of the intersection satisfies $Q_t=-iQ_r$ and $Q_t=iQ_r$, hence $Q_r=0$ and $Q_t=0$.

**Corollary (the parametrisations and the identification with the two coordinates).** The two planes are
$$
\mathcal I_+=\{Q_r(-i+\vec u_{\mathrm r}):Q_r\in\mathbb{C}\},\qquad \mathcal I_-=\{Q_r(i+\vec u_{\mathrm r}):Q_r\in\mathbb{C}\},
$$
and in the idempotent coordinates $\mathcal I_+=\{(Q_+,0):Q_+\in\mathbb{C}\}$ and $\mathcal I_-=\{(0,Q_-):Q_-\in\mathbb{C}\}$.

*Proof.* $Q_t=-iQ_r$ gives $\breve Q=Q_r(-i+\vec u_{\mathrm r})$ and $Q_t=iQ_r$ gives $\breve Q=Q_r(i+\vec u_{\mathrm r})$; the coordinates of $Q_+\Pi_{\mathrm{id},++}$ are $(Q_+,0)$ and those of $Q_-\Pi_{\mathrm{id},--}$ are $(0,Q_-)$.

**Proposition (the zero-divisor set is the vanishing set of the determinant).** For the operator $L_{\breve Q}$ of left multiplication on $\mathbb{B}_{\mathrm{red}}$,
$$
\mathcal Z=\{\breve Q:\det L_{\breve Q}=0\}=\{\breve Q:\breve Q\ \text{is not invertible}\}=\mathbb{B}_{\mathrm{red}}\setminus{\mathbb{B}_{\mathrm{red}}}^{\times}.
$$

*Proof.* $\det L_{\breve Q}=\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-$ by the spectral theory of the algebra, and an element is invertible exactly when the reduced norm does not vanish; the non-invertible elements are the zero divisors together with the origin, which lies on both planes.

## The Cone Structure and the Link

**Theorem (the cone).** The set $\mathcal Z$ is a cone over the reals and over the complex numbers: for every $\breve Q\in\mathcal Z$ and every $\lambda\in\mathbb{C}$ one has $\lambda\breve Q\in\mathcal Z$; in particular it is invariant under the homotheties $\breve Q\mapsto s\breve Q$ of $\mathbb{R}_{>0}$, and each of its two planes is a complex line through the origin.

*Proof.* For $\lambda\neq0$, $\langle \lambda\breve Q\rangle_{\mathrm{ts}}=\lambda^{2}\langle \breve Q\rangle_{\mathrm{ts}}=0$, so $\lambda\breve Q\in\mathcal Z$; for $\lambda=0$ the product is $0\in\mathcal Z$. The planes of the shape theorem are stable under the scalar multiplication of the complex vector space.

**Theorem (the link).** The intersection of $\mathcal Z$ with the Euclidean unit sphere $S^{3}=\{\breve Q:\langle \breve Q\rangle_{\mathrm{ts}*}=1\}$ is the union of the two disjoint circles
$$
\boxed{\;
\mathcal Z\cap S^{3}=\{Q_+=0,\ \lvert Q_-\rvert=\sqrt2\}\ \sqcup\ \{Q_-=0,\ \lvert Q_+\rvert=\sqrt2\},
\;}
$$
that is, in the idempotent coordinates, the sets $\{(0,\sqrt2e^{i\theta}):\theta\in\mathbb{R}/2\pi\mathbb{Z}\}$ and $\{(\sqrt2e^{i\theta},0)\}$; and
$$
\mathcal Z\setminus\{0\}\cong(\mathcal Z\cap S^{3})\times\mathbb{R}_{>0}\cong(S^{1}\sqcup S^{1})\times\mathbb{R}_{>0}.
$$

*Proof.* On $S^{3}$ one has $\langle \breve Q\rangle_{\mathrm{ts}*}=\tfrac12(\lvert Q_+\rvert^{2}+\lvert Q_-\rvert^{2})=1$; imposing $Q_+=0$ gives $\lvert Q_-\rvert^{2}=2$, a circle parameterised by the phase of $Q_-$, and symmetrically for $Q_-=0$. The two circles are disjoint because $Q_+=Q_-=0$ is the origin, which is not on the sphere. Every nonzero point of $\mathcal Z$ is a positive real multiple of exactly one point of the link, its radial projection $\breve Q/\lVert \breve Q\rVert$, and the map $(\breve U,s)\mapsto s\breve U$ is a homeomorphism onto the punctured set.

**Corollary (the two components).** The punctured zero-divisor set $\mathcal Z\setminus\{0\}$ has exactly two connected components, the two punctured planes $\mathcal I_\pm\setminus\{0\}$, each homeomorphic to $\mathbb{C}^{\times}\cong S^{1}\times\mathbb{R}_{>0}$; removing the origin separates the two punctured planes, and every path in $\mathcal Z$ between the two components passes through the origin.

*Proof.* The two punctured planes are disjoint and each is homeomorphic to the punctured plane; the link has two components and the product with $\mathbb{R}_{>0}$ preserves the number of components. A path from a point of $\mathcal I_+\setminus\{0\}$ to a point of $\mathcal I_-\setminus\{0\}$ cannot stay inside either punctured plane, so it must meet a point of the intersection $\mathcal I_+\cap\mathcal I_-=\{0\}$.

**Theorem (the link is two linked circles).** The two circles of the link are linked in $S^{3}$: the linking number of the circle $\{Q_+=0\}\cap S^{3}$ with the circle $\{Q_-=0\}\cap S^{3}$ is $\pm1$.

*Proof.* The circle $C_1=\{Q_+=0\}\cap S^{3}=\{Q_+=0,\lvert Q_-\rvert=\sqrt2\}$ bounds the disk
$$
D_1=\{Q_+=0,\ \lvert Q_-\rvert\le\sqrt2\}\subset\mathcal I_-
$$
in the plane $\mathcal I_-$. The other circle $C_2=\{Q_-=0,\lvert Q_+\rvert=\sqrt2\}$ lies in the plane $\mathcal I_+$, which meets $\mathcal I_-$ only at the origin; so $C_2$ meets $D_1$ at the single point $0$, and it meets it transversally there, because the two planes are transverse, $ \mathcal I_+\cap\mathcal I_-=\{0\}$. The intersection number of $C_2$ with the spanning disk $D_1$ is therefore $\pm1$, which is the linking number.

**Remark (the Hopf reading).** In the coordinates $(Q_+,Q_-)$ the sphere $S^{3}$ is the sphere of radius $\sqrt2$ in $\mathbb{C}^{2}$, and the two circles are the two exceptional fibres of its Hopf fibration, the fibres over the two coordinate axes; two distinct fibres of the Hopf fibration are linked with linking number one, which is the computation of the theorem.

## The Topology of the Zero-Divisor Set

**Theorem (the topological properties).** The set $\mathcal Z$ is closed, connected, path-connected, contractible, of empty interior and of Lebesgue measure zero in $\mathbb{R}^{4}$; it is non-compact; it is the boundary of the group of invertibles; and it is not a topological manifold at the origin.

*Proof.* Closed: it is the zero set of the continuous functions $Q_+$ and $Q_-$, and the union of two closed planes. Connected and path-connected: each plane is path-connected and contains the origin, so a point of one plane reaches a point of the other by a path through the origin. Contractible: the homothety $(\breve Q,s)\mapsto(1-s)\breve Q$ stays in $\mathcal Z$ and contracts it to $0$. Empty interior: each plane is a proper linear subspace of $\mathbb{R}^{4}$; measure zero: a union of two real planes has two-dimensional measure in a four-dimensional space. Non-compact: a plane is unbounded. Boundary of the group of invertibles: the group is the complement of $\mathcal Z$ and is dense, so $\mathcal Z$ is the boundary of its complement. Not a manifold at the origin: see the next theorem.

**Theorem (the singular point).** The origin is the only point at which $\mathcal Z$ is not locally Euclidean: $\mathcal Z\setminus\{0\}$ is a smooth real two-dimensional submanifold with two connected components, and at the origin the link of the set in a small sphere is two circles, whereas the link of a point of a real two-manifold is one circle.

*Proof.* Each punctured plane is a smooth two-dimensional submanifold, and the two are disjoint away from the origin. At the origin, for $0<\varepsilon$ small, $\mathcal Z\cap\{\lVert \breve Q\rVert=\varepsilon\}$ is the union of two circles, by the link theorem applied to the sphere of radius $\varepsilon$; a point of a real two-manifold has a neighbourhood homeomorphic to an open disk, whose intersection with a small sphere is a single circle. Hence no neighbourhood of $0$ in $\mathcal Z$ is homeomorphic to an open subset of $\mathbb{R}^{2}$.

**Corollary (the local homology at the origin).** The one-point local homology of $\mathcal Z$ is $H_{1}(\mathcal Z,\mathcal Z\setminus\{0\})\cong\mathbb{Z}^{2}$, whereas for a real two-manifold it is $\mathbb{Z}$; the rank two is the number of planes through the origin.

*Proof.* Excision identifies the local homology with the reduced homology of the link shifted by one, and the link is two circles, whose reduced homology has rank two in degree zero; for a single circle the reduced homology has rank one.

**Remark (the origin is the intersection of the two ideals).** The two planes are the two maximal ideals of the algebra, and the origin is their intersection; the set $\mathcal Z$ is their union, not their sum. The sum $\mathcal I_++\mathcal I_-=\mathbb{B}_{\mathrm{red}}$ is the whole algebra, and the unit $1=\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}$ is the sum of a nonzero element of each plane: the zero-divisor set is not closed under addition.

## The Complement and the Group of Invertibles

**Proposition (the complement).** The complement of $\mathcal Z$ is the group of invertibles,
$$
\mathbb{B}_{\mathrm{red}}\setminus\mathcal Z={\mathbb{B}_{\mathrm{red}}}^{\times}=\{\breve Q:Q_+\neq0,\ Q_-\neq0\},
$$
which is open and dense; the set $\mathcal Z$ is nowhere dense and equals the boundary and the frontier of the group, and the group is connected while its complement has two components.

*Proof.* The complement is the set of invertibles by the invertibility criterion; it is open as the complement of a closed set, and dense because $\mathcal Z$ has empty interior; a closed set with empty interior is the boundary of its complement. The group is homeomorphic to $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$, hence connected, while $\mathcal Z\setminus\{0\}$ has two components.

**Corollary (the closure of the group and the one-point compactification).** The closure of the group is $\mathbb{B}_{\mathrm{red}}$, and the one-point compactification of the algebra is $S^{4}$; the closure of $\mathcal Z$ in $S^{4}$ is $\mathcal Z\cup\{\infty\}$, a compact set whose link at infinity is the same two circles.

*Proof.* The group is dense; the algebra is $\mathbb{R}^{4}$, whose one-point compactification is $S^{4}$; the closure adds the one point at infinity.

## The Zero-Divisor Set as a Union of Ideals

**Proposition (the two ideals).** The planes $\mathcal I_+=\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathcal I_-=\mathbb{C}\Pi_{\mathrm{id},--}$ are the two maximal ideals of $\mathbb{B}_{\mathrm{red}}$, and they are the only proper nonzero ideals; the set $\mathcal Z=\mathcal I_+\cup\mathcal I_-$ is not an ideal.

*Proof.* The algebra is the direct product $\mathbb{C}\Pi_{\mathrm{id},++}\oplus\mathbb{C}\Pi_{\mathrm{id},--}$ of two copies of the field $\mathbb{C}$, whose ideals are $0$ and the whole ring in each factor; the ideals of the product are the four products of ideals, giving $\{0\}$, $\mathcal I_+$, $\mathcal I_-$ and $\mathbb{B}_{\mathrm{red}}$. The union of two ideals is an ideal only if one contains the other, and here neither does: $\Pi_{\mathrm{id},++}\in\mathcal I_+$ and $\Pi_{\mathrm{id},--}\in\mathcal I_-$ have sum $1$, which is not a zero divisor.

**Corollary (annihilators and the zero-divisor set).** The annihilator of a nonzero element of one plane is the other plane; the annihilator of the structure is $\{0\}$, and the zero-divisor set is the union of the two ideals, each the annihilator of the other.

*Proof.* $\mathcal I_+\mathcal I_-=0$ because $\Pi_{\mathrm{id},++}\Pi_{\mathrm{id},--}=0$, and an element of $\mathcal I_+\setminus\{0\}$ annihilates exactly the elements of $\mathcal I_-$, by the coordinate formula for the annihilators.

**Remark (the two planes are the two Peirce corners).** The decomposition $\mathbb{B}_{\mathrm{red}}=\mathcal I_+\oplus\mathcal I_-$ is the Peirce decomposition relative to the two idempotents, and the zero-divisor set is the union of the two nonzero Peirce corners; the mixed corners are absent because the algebra is commutative and the two idempotents are central. The same set is the support of the degenerate null quadric of the reduced norm, and its projective reading is *The Null Quadric and Its Projective Geometry*.

## The Distance to the Zero-Divisor Set

**Theorem (the planes are orthogonal).** In the Euclidean inner product $\langle\cdot,\cdot\rangle_{\mathrm{ts}*}$ the two planes are orthogonal:
$$
\langle \Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\rangle_{\mathrm{ts}*}=0,\qquad \mathcal I_+\perp\mathcal I_-,
$$
and accordingly for $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$,
$$
\lVert \breve Q\rVert^{2}=\lVert Q_+\Pi_{\mathrm{id},++}\rVert^{2}+\lVert Q_-\Pi_{\mathrm{id},--}\rVert^{2}=\tfrac12\lvert Q_+\rvert^{2}+\tfrac12\lvert Q_-\rvert^{2}.
$$

*Proof.* $\langle \breve Q_1,\breve Q_2\rangle_{\mathrm{ts}*}=\tfrac12(Q_{1+}\overline{Q_{2+}}+Q_{1-}\overline{Q_{2-}})$ in the idempotent coordinates, so $\langle \Pi_{\mathrm{id},++},\Pi_{\mathrm{id},--}\rangle_{\mathrm{ts}*}=\tfrac12(1\cdot0+0\cdot1)=0$; the plane $\mathcal I_+$ is the span of $\Pi_{\mathrm{id},++}$ and $\mathcal I_-$ the span of $\Pi_{\mathrm{id},--}$, so the planes are orthogonal; the norm identity is the same formula read at equal arguments.

**Theorem (the distance).** For every $\breve Q\in\mathbb{B}_{\mathrm{red}}$,
$$
\boxed{\;
\operatorname{dist}\bigl(\breve Q,\mathcal Z\bigr)=\frac{1}{\sqrt2}\min\bigl(\lvert Q_+\rvert,\lvert Q_-\rvert\bigr),
\;}
$$
and the nearest point of $\mathcal Z$ to $\breve Q$ is $Q_+\Pi_{\mathrm{id},++}$ when $\lvert Q_+\rvert\ge\lvert Q_-\rvert$ and $Q_-\Pi_{\mathrm{id},--}$ when $\lvert Q_-\rvert\ge\lvert Q_+\rvert$.

*Proof.* Because $\mathcal I_+\perp\mathcal I_-$, the nearest point of the plane $\mathcal I_+$ to $\breve Q$ is the orthogonal projection $Q_+\Pi_{\mathrm{id},++}$, and the squared distance is the squared norm of the orthogonal part $Q_-\Pi_{\mathrm{id},--}$, which is $\tfrac12\lvert Q_-\rvert^{2}$; symmetrically the distance to $\mathcal I_-$ is $\lvert Q_+\rvert/\sqrt2$. The distance to the union is the smaller of the two distances, which is the display; the nearer plane is the one whose opposite coordinate has the smaller modulus.

**Corollary (the group as a level set of the distance).** The group of invertibles is the open set $\{\operatorname{dist}(\breve Q,\mathcal Z)>0\}$, the distance function is continuous, and its vanishing set is exactly $\mathcal Z$; the norm-one sphere is the level set $\{\lVert \breve Q\rVert=1\}$, and the two circles of the link are the points of the sphere at distance zero from $\mathcal Z$.

*Proof.* The distance to a closed set vanishes exactly on the set; the distance to a set is continuous; on the sphere, the distance is $\tfrac{1}{\sqrt2}\min(\lvert Q_+\rvert,\lvert Q_-\rvert)$, which vanishes exactly on the two circles.

## Worked Examples

**Example 1 (a point off the set).** For $\breve Q=1+\vec u_{\mathrm r}$ the coordinates are $Q_+=1-i$, $Q_-=1+i$, with $\lvert Q_\pm\rvert=\sqrt2$; the distance is $\tfrac{1}{\sqrt2}\sqrt2=1$, and both nearest points $Q_+\Pi_{\mathrm{id},++}$ and $Q_-\Pi_{\mathrm{id},--}$ realize it, the element being equidistant from the two planes. Directly, $\breve Q=(1-i)\Pi_{\mathrm{id},++}+(1+i)\Pi_{\mathrm{id},--}$ and $\lVert(1+i)\Pi_{\mathrm{id},--}\rVert=\lvert1+i\rvert/\sqrt2=1$.

**Example 2 (a point on the set).** For $\breve Q=1+i\vec u_{\mathrm r}=2\Pi_{\mathrm{id},++}$ the coordinates are $(2,0)$; the distance is zero, the nearest point is $\breve Q$ itself, and the element lies on $\mathcal I_+$ with annihilator $\mathcal I_-$.

**Example 3 (a scalar).** For $\breve Q=3$ the coordinates are $(3,3)$; the distance is $3/\sqrt2$, the nearest points are the two projections $3\Pi_{\mathrm{id},++}$ and $3\Pi_{\mathrm{id},--}$, of norm $3/\sqrt2$.

**Example 4 (a purely vector element).** For $\breve Q=i$ the coordinates are $Q_+=i$, $Q_-=i$, of modulus one; the distance is $1/\sqrt2$, and the element lies at distance $1/\sqrt2$ from each plane, its nearest points being $i\Pi_{\mathrm{id},++}$ and $i\Pi_{\mathrm{id},--}$.

**Example 5 (the parametrisation of a plane).** The element $\breve Q=(3+4i)\Pi_{\mathrm{id},++}$ has $Q_+=3+4i$, $Q_-=0$, $\lvert Q_+\rvert=5$, and it lies on $\mathcal I_+$; its norm is $\lVert \breve Q\rVert=5/\sqrt2$, and its radial projection onto the link is
$$
\frac{\breve Q}{\lVert \breve Q\rVert}=\frac{\sqrt2}{5}(3+4i)\Pi_{\mathrm{id},++},
$$
whose first coordinate has modulus $\sqrt2$, so that it lies on the circle $\{Q_-=0,\lvert Q_+\rvert=\sqrt2\}$.

## Summary

The zero-divisor set of the reduced biquaternion algebra is the union of the two complex lines $\mathbb{C}\Pi_{\mathrm{id},++}$ and $\mathbb{C}\Pi_{\mathrm{id},--}$, a real cone of real dimension two in the four-dimensional algebra, and the vanishing set of the reduced norm and of the determinant of the left multiplication. It is closed, connected, contractible, of empty interior and of measure zero, non-compact, and it is the boundary of the group of invertibles; the origin is its only singular point, its punctured part having two smooth components, each a copy of $\mathbb{C}^{\times}$. The link in the unit sphere is two disjoint circles $\{\lvert Q_+\rvert=\sqrt2\}$ and $\{\lvert Q_-\rvert=\sqrt2\}$, linked with linking number one; the two planes are orthogonal in the Euclidean form, and the distance of an element to the set is $\tfrac{1}{\sqrt2}\min(\lvert Q_+\rvert,\lvert Q_-\rvert)$. The two planes are the two maximal ideals; the set is their union and not their sum, the unit $1=\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}$ being the sum of a point of each.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal Z=\{Q_+Q_-=0\}$ | the zero-divisor set, the vanishing set of the reduced norm |
| $\mathcal I_+=\mathbb{C}\Pi_{\mathrm{id},++}=\{Q_-=0\}$ | the first maximal ideal, a real plane |
| $\mathcal I_-=\mathbb{C}\Pi_{\mathrm{id},--}=\{Q_+=0\}$ | the second maximal ideal, a real plane |
| $S^{3}=\{\lVert \breve Q\rVert=1\}$ | the Euclidean unit sphere |
| $\{Q_+=0,\lvert Q_-\rvert=\sqrt2\}\sqcup\{Q_-=0,\lvert Q_+\rvert=\sqrt2\}$ | the link, two linked circles |
| $\operatorname{dist}(\breve Q,\mathcal Z)=\tfrac{1}{\sqrt2}\min(\lvert Q_+\rvert,\lvert Q_-\rvert)$ | the distance to the zero-divisor set |
| $\mathcal Z\setminus\{0\}\cong(S^{1}\sqcup S^{1})\times\mathbb{R}_{>0}$ | the punctured set, two components |

## Further Reading

- [The Euclidean Topology of the Reduced Biquaternion Algebra](the-euclidean-topology-of-the-reduced-biquaternion-algebra.html), for the Euclidean norm, the sphere and the topology of the ambient space.
- [The Reduced Biquaternion Group of Invertibles as a Topological Group](the-reduced-biquaternion-group-of-invertibles-as-a-topological-group.html), for the complement, its topology and its fundamental group.
- [Zero Divisors of the Algebra of the Reduced Biquaternions](zero-divisors-of-the-algebra-of-the-reduced-biquaternions.html), for the algebraic reading: the two lines, the criterion and the annihilators.
- [Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions](ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.html), for the two maximal ideals and the Peirce corners.
- [The Null Quadric and Its Projective Geometry](the-null-quadric-and-its-projective-geometry.html), for the projective reading of the same set.
- [The Group of Invertibles of the Algebra of the Reduced Biquaternions](the-group-of-invertibles-of-the-algebra-of-the-reduced-biquaternions.html), for the partition of the algebra.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html), for the non-commutative companion and its link $S^{2}\times S^{3}$.
