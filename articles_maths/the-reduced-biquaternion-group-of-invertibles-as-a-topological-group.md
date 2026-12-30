# __The Reduced Biquaternion Group of Invertibles as a Topological Group__

## Introduction

The group of invertibles ${\mathbb{B}_{\mathrm{red}}}^{\times}$ of the reduced biquaternion algebra is the set of invertible elements, $\{\breve Q: Q_+\neq0,\ Q_-\neq0\}$, an open and dense subset of the algebra, and it carries both a group structure and the topology of that open set. This article reads the two together: the invertibles as the complement of the zero-divisor set, the two idempotent coordinates and the homeomorphism they give, the group as a product of two copies of $\mathbb{C}^{\times}$, the reduced norm read as a homomorphism, the exponential as the universal cover, the torsion, and the retraction onto the norm-one group. The algebra is **commutative**, and the two facts that shape the group are that every element is a pair of complex numbers read in the idempotent basis, so the group is a product and abelian, and that the multiplication **has zero divisors**, so the group of invertibles is the complement of a closed cone and not a sphere.

**The results.** The group of invertibles is
$$
{\mathbb{B}_{\mathrm{red}}}^{\times}=\{\breve Q:\langle \breve Q\rangle_{\mathrm{ts}}\neq0\}=\{\breve Q:Q_+\neq0,\ Q_-\neq0\},
$$
a real four-dimensional Lie group, homeomorphic to $\mathbb{C}^{\times}\times\mathbb{C}^{\times}\cong(S^{1}\times S^{1})\times(\mathbb{R}_{>0}\times\mathbb{R}_{>0})$ through the two idempotent coordinates; it is connected, abelian and non-compact, it deformation-retracts onto the two-torus, and its fundamental group is $\mathbb{Z}^{2}$. The reduced norm $\langle\cdot\rangle_{\mathrm{ts}}$ is a split surjective homomorphism onto $\mathbb{C}^{\times}$ with kernel $\{Q_+Q_-=1\}\cong\mathbb{C}^{\times}$. The exponential is a surjective homomorphism from the additive group of the algebra, with kernel the lattice $2\pi i(\mathbb{Z}\Pi_{\mathrm{id},++}\oplus\mathbb{Z}\Pi_{\mathrm{id},--})\cong\mathbb{Z}^{2}$, and it is the universal cover. The torsion subgroup is $\mu_{\infty}\times\mu_{\infty}$, dense in the compact torus, and the two-torsion is the four roots of $1$.

**The boundaries.** The algebraic statements — the partition of the algebra, the invertibility criterion, the two ideals and the formula for the inverse — are *The Group of Invertibles of the Algebra of the Reduced Biquaternions*. The metric and the Euclidean unit sphere are *The Euclidean Topology of the Reduced Biquaternion Algebra*; the zero-divisor set is *The Topology of the Zero-Divisor Cone of the Reduced Biquaternions*. The two $*$-unitary groups and the retractions onto them are *The Unitary Group of the Reduced Biquaternion Algebra*; the Lie algebra and the closed form of the exponential are *Reduced Biquaternion Lie Group and Exponential Structure*; the elementary functions are *Reduced Biquaternion Elementary Functions*. Nothing below is read from the four products as forms: the only input is the multiplication and the topology of the ambient real vector space.

## The Group of Invertibles

**Definition.** The **group of invertibles** of $\mathbb{B}_{\mathrm{red}}$, equivalently the **invertible set**, is
$$
{\mathbb{B}_{\mathrm{red}}}^{\times}=\{\breve Q\in\mathbb{B}_{\mathrm{red}}:\breve Q\ \text{is invertible}\}=\{\breve Q\in\mathbb{B}_{\mathrm{red}}:\langle \breve Q\rangle_{\mathrm{ts}}\neq0\},
$$
a group under the plain product with unit $1$.

**Proposition (the criterion and the inverse).** An element $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ is invertible if and only if $Q_+\neq0$ and $Q_-\neq0$, that is $\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-\neq0$; its inverse is
$$
\breve Q^{-1}=\frac{Q_t-Q_r\vec u_{\mathrm r}}{\langle \breve Q\rangle_{\mathrm{ts}}}=\frac{1}{Q_+}\Pi_{\mathrm{id},++}+\frac{1}{Q_-}\Pi_{\mathrm{id},--}.
$$

*Proof.* The product $(Q_t+Q_r\vec u_{\mathrm r})(Q_t-Q_r\vec u_{\mathrm r})=Q_t^{2}-Q_r^{2}\vec u_{\mathrm r}^{2}=Q_t^{2}+Q_r^{2}=\langle \breve Q\rangle_{\mathrm{ts}}$, because $\vec u_{\mathrm r}^{2}=-1$; so a nonzero $\langle \breve Q\rangle_{\mathrm{ts}}$ gives the display. In the idempotent coordinates the product is componentwise and the unit is $(1,1)$, so invertibility is the non-vanishing of both coordinates and the inverse has the coordinates $(Q_+^{-1},Q_-^{-1})$, which is the second display.

**Corollary (the dimension and the manifold structure).** ${\mathbb{B}_{\mathrm{red}}}^{\times}$ has real dimension $4$, and it is a smooth real $4$-manifold without boundary, being an open subset of $\mathbb{R}^{4}$.

*Proof.* The algebra has real dimension $4$ and the group is a nonempty open subset of it, hence a manifold of the same dimension.

**Proposition (open and dense).** The group of invertibles is open, and it is dense.

*Proof.* It is the complement of the zero-divisor set $\mathcal Z=\{Q_+=0\}\cup\{Q_-=0\}$, which is closed as the zero set of the continuous functions $Q_+Q_-$; hence the complement is open. The zero-divisor set is a union of two real planes, a proper closed subset of $\mathbb{R}^{4}$, hence of empty interior; so its complement is dense. The group of invertibles is the interior and the closure of itself.

**Proposition (a topological group).** The multiplication and the inversion of ${\mathbb{B}_{\mathrm{red}}}^{\times}$ are continuous; the group is a topological group, and in fact a real Lie group.

*Proof.* The multiplication is the restriction of a bilinear map on a finite-dimensional real vector space, hence continuous; the inversion is the rational map of the proposition above, whose numerator and denominator are continuous and whose denominator $\langle \breve Q\rangle_{\mathrm{ts}}$ does not vanish on the group, hence continuous. A topological group whose ambient is a manifold and whose operations are smooth is a Lie group.

## The Two Idempotent Coordinates

**Theorem (the coordinate isomorphism).** The map
$$
\Phi:{\mathbb{B}_{\mathrm{red}}}^{\times}\longrightarrow\mathbb{C}^{\times}\times\mathbb{C}^{\times},\qquad \breve Q\longmapsto(Q_+,Q_-),
$$
with $Q_\pm=Q_t\mp iQ_r$ the idempotent coordinates, is an isomorphism of groups and a homeomorphism; its inverse is $(z_+,z_-)\mapsto z_+\Pi_{\mathrm{id},++}+z_-\Pi_{\mathrm{id},--}$.

*Proof.* The map $\breve Q\mapsto(Q_+,Q_-)$ is an isomorphism of algebras $\mathbb{B}_{\mathrm{red}}\to\mathbb{C}\times\mathbb{C}$, because the idempotent basis diagonalises the product, $\breve Q=Q_+\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}$ and $\Pi_{\mathrm{id},+\pm}\Pi_{\mathrm{id},\mp\mp}=0$, $\Pi_{\mathrm{id},\pm\pm}^{2}=\Pi_{\mathrm{id},\pm\pm}$; it is real-linear, hence continuous, with a real-linear inverse, hence a homeomorphism. By the invertibility criterion it restricts to the invertible pairs, which are those with both coordinates nonzero, that is $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$; the restriction of an algebra isomorphism to the invertible elements is a group isomorphism.

**Corollary (the Euclidean reading of the coordinates).** The map $\Phi$ is, up to the fixed constant, an isometry: for all $\breve Q$,
$$
\lVert \breve Q\rVert^{2}=\langle \breve Q\rangle_{\mathrm{ts}*}=\tfrac12\bigl(\lvert Q_+\rvert^{2}+\lvert Q_-\rvert^{2}\bigr)=\lvert Q_t\rvert^{2}+\lvert Q_r\rvert^{2},
$$
so $\Phi$ carries the Euclidean topology of $\mathbb{B}_{\mathrm{red}}$ to the product topology of $\mathbb{C}^{2}$, and a homeomorphism of the group of invertibles onto $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$ equipped with the product topology.

*Proof.* $\langle \breve Q\rangle_{\mathrm{ts}*}=\lvert Q_t\rvert^{2}+\lvert Q_r\rvert^{2}$ and $\lvert Q_\pm\rvert^{2}=\lvert Q_t\mp iQ_r\rvert^{2}$; adding the two identities gives $\lvert Q_+\rvert^{2}+\lvert Q_-\rvert^{2}=2(\lvert Q_t\rvert^{2}+\lvert Q_r\rvert^{2})$, which is the display. A bijective linear map between finite-dimensional real spaces is a homeomorphism, and the product topology is the topology of the product norm.

## The Topology of the Group

**Theorem (the homeomorphism with the torus times the plane).** There is an isomorphism of topological groups
$$
\boxed{\;
{\mathbb{B}_{\mathrm{red}}}^{\times}\cong\mathbb{C}^{\times}\times\mathbb{C}^{\times}\cong(S^{1}\times S^{1})\times(\mathbb{R}_{>0}\times\mathbb{R}_{>0}),
\;}
$$
given by $\breve Q\mapsto(\lvert Q_+\rvert,\arg Q_+,\lvert Q_-\rvert,\arg Q_-)$, and the underlying space is homeomorphic to $\mathbb{T}^{2}\times\mathbb{R}^{2}$. The group is connected, abelian and non-compact.

*Proof.* Each $\mathbb{C}^{\times}$ is isomorphic, as a topological group, to $S^{1}\times\mathbb{R}_{>0}$ by the polar form $z=\lvert z\rvert e^{i\theta}$ with the componentwise multiplication, and the multiplication of the algebra is componentwise under the coordinate isomorphism, so the first isomorphism of the display is an isomorphism of topological groups; the second is the same bijection read on the two factors. $\mathbb{C}^{\times}$ is connected as the image of $\mathbb{C}$ under the exponential, and it is abelian under the multiplication; a product of abelian connected groups is abelian and connected. It is non-compact because $\mathbb{R}_{>0}$ is not compact, and the group is a product with a non-compact factor.

**Corollary (the homotopy and the homology).** The group deformation-retracts onto the torus $\mathbb{T}^{2}=\{\lvert Q_+\rvert=\lvert Q_-\rvert=1\}$, and
$$
\pi_{1}({\mathbb{B}_{\mathrm{red}}}^{\times})=\mathbb{Z}^{2},\qquad \pi_{k}({\mathbb{B}_{\mathrm{red}}}^{\times})=0\ (k\ge2),\qquad H_{1}=\mathbb{Z}^{2},\qquad H_{2}=\mathbb{Z}.
$$

*Proof.* In the idempotent coordinates the deformation retraction is
$$
(z_+,z_-,s)\longmapsto\bigl(\lvert z_+\rvert^{-s}z_+,\ \lvert z_-\rvert^{-s}z_-\bigr),\qquad s\in[0,1],
$$
which at $s=0$ is the identity, at $s=1$ is the map $z\mapsto e^{i\arg z}$ onto the torus and fixes the torus, and is jointly continuous because $\lvert z\rvert^{-s}$ is continuous in $(z,s)$ and nonzero. The torus has the stated homotopy and homology groups, and both are homotopy invariants.

**Remark (the centre is the whole group).** The group of invertibles is abelian, so its centre is ${\mathbb{B}_{\mathrm{red}}}^{\times}$ itself. This is the extreme opposite of the non-commutative members of the family, whose centre is only the scalar line; the contrast is the first thing the idempotent coordinates say.

## The Reduced Norm as a Homomorphism

**Theorem (the norm sequence).** The reduced norm $\langle\cdot\rangle_{\mathrm{ts}}$ is a continuous surjective homomorphism of groups
$$
\boxed{\;
1\longrightarrow {\mathbb{G}}_{1}=\{\breve Q:Q_+Q_-=1\}\longrightarrow{\mathbb{B}_{\mathrm{red}}}^{\times}\xrightarrow{\ \langle\cdot\rangle_{\mathrm{ts}}\ }\mathbb{C}^{\times}\longrightarrow 1
\;}
$$
and the sequence splits.

*Proof.* $\langle \breve Q_1\breve Q_2\rangle_{\mathrm{ts}}=\langle \breve Q_1\rangle_{\mathrm{ts}}\langle \breve Q_2\rangle_{\mathrm{ts}}$ is multiplicativity of the norm; $\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-$ is continuous; it is surjective because $\langle \zeta\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}\rangle_{\mathrm{ts}}=\zeta$, so $\zeta\mapsto\zeta\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}$ is a section of the norm over $\mathbb{C}^{\times}$. The kernel is the set of invertibles of norm one.

**Corollary (the kernel and the splitting).** The map $z\mapsto z\Pi_{\mathrm{id},++}+z^{-1}\Pi_{\mathrm{id},--}$ is an isomorphism of topological groups $\mathbb{C}^{\times}\to{\mathbb{G}}_{1}$, and
$$
\boxed{\;
{\mathbb{B}_{\mathrm{red}}}^{\times}={\mathbb{G}}_{1}\times\mathbb{C}^{\times},\qquad \breve Q=\Bigl(Q_-^{-1}\Pi_{\mathrm{id},++}+Q_-\Pi_{\mathrm{id},--}\Bigr)\cdot\Bigl(\zeta\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--}\Bigr),\quad \zeta=Q_+Q_-.
\;}
$$

*Proof.* In the coordinates the first map is $z\mapsto(z,z^{-1})$, which is a group homomorphism and a homeomorphism onto its image because $z^{-1}$ is continuous; the factorisation is the display read in the coordinates, $(Q_-^{-1},Q_-)\cdot(\zeta,1)=(Q_-^{-1}\zeta,Q_-)=(Q_+,Q_-)$ because the coordinates multiply componentwise and $\zeta=Q_+Q_-$. Both factors are continuous in $\breve Q$.

**Remark (not the Euclidean norm).** The reduced norm $\langle\cdot\rangle_{\mathrm{ts}}$ is complex-valued and multiplicative, and it decides invertibility; the Euclidean norm $\lVert\cdot\rVert=\sqrt{\langle\cdot\rangle_{\mathrm{ts}*}}$ is real-valued, positive definite, and not multiplicative — it is not a homomorphism, and its level sets are not subgroups. The two norms share the notation and nothing else.

## The Exponential and the Universal Cover

**Definition.** The **exponential** of the algebra is
$$
\exp(\breve Q)=\sum_{n\ge0}\frac{\breve Q^{n}}{n!}=e^{Q_+}\Pi_{\mathrm{id},++}+e^{Q_-}\Pi_{\mathrm{id},--}.
$$

**Theorem (the exponential is a homomorphism).** The exponential is a continuous surjective homomorphism of the additive group $(\mathbb{B}_{\mathrm{red}},+)$ onto the group of invertibles, with kernel
$$
\ker\exp=2\pi i\mathbb{Z}\Pi_{\mathrm{id},++}\oplus 2\pi i\mathbb{Z}\Pi_{\mathrm{id},--}\cong\mathbb{Z}^{2}.
$$

*Proof.* In the idempotent coordinates $\exp$ is the pair $(e^{Q_+},e^{Q_-})$: the series converges and sums to the display, because $\Pi_{\mathrm{id},\pm\pm}^{k}=\Pi_{\mathrm{id},\pm\pm}$. The exponential of a sum is the product of the exponentials because the two coordinates multiply componentwise, and $e^{a+b}=e^{a}e^{b}$ in $\mathbb{C}$. Surjectivity: every complex number is an exponential of some complex number, so every nonzero pair $(e^{z_+},e^{z_-})$ is attained. The kernel: $e^{Q_+}=e^{Q_-}=1$ exactly when $Q_+,Q_-\in2\pi i\mathbb{Z}$.

**Theorem (the universal cover).** The exponential is a covering map, the algebra $\mathbb{B}_{\mathrm{red}}\cong\mathbb{R}^{4}$ is its simply connected total space, and therefore the exponential is the universal cover of the group of invertibles; in particular
$$
{\mathbb{B}_{\mathrm{red}}}^{\times}\cong\mathbb{R}^{4}/\mathbb{Z}^{2},\qquad \pi_{1}({\mathbb{B}_{\mathrm{red}}}^{\times})\cong\mathbb{Z}^{2}.
$$

*Proof.* A continuous surjective homomorphism of Lie groups of the same dimension whose kernel is discrete is a covering map: in the idempotent coordinates the exponential is the pair of complex exponentials, a local diffeomorphism at every point, the kernel is a lattice of rank two, and each point has a neighbourhood on which the exponential is a homeomorphism onto an open set whose translates tile the group. The algebra is a real vector space of dimension $4$, hence contractible and simply connected; the universal cover of a connected manifold is unique up to isomorphism, and its group of deck transformations is the kernel, a copy of $\mathbb{Z}^{2}$.

**Corollary (the lattice in the coordinates).** In the idempotent coordinates the covering is the product of the two complex coverings,
$$
\mathbb{C}\times\mathbb{C}\longrightarrow\mathbb{C}^{\times}\times\mathbb{C}^{\times},\qquad (z_+,z_-)\longmapsto(e^{z_+},e^{z_-}),
$$
with deck group $2\pi i\mathbb{Z}\times2\pi i\mathbb{Z}$; the logarithm is multivalued exactly by this lattice, which is the period lattice of *Reduced Biquaternion Elementary Functions*.

*Proof.* The coordinate reading of the exponential is the pair of complex exponentials, and the kernel of the complex exponential is $2\pi i\mathbb{Z}$; the ambiguity of a logarithm of a pair of nonzero complex numbers is the independent choice of a branch in each factor.

## The Torsion

**Proposition (the torsion subgroup).** The torsion subgroup of the group of invertibles is
$$
\operatorname{Tor}\bigl({\mathbb{B}_{\mathrm{red}}}^{\times}\bigr)=\{\breve Q:Q_+^{n}=Q_-^{n}=1\ \text{for some }n\ge1\}=\mu_{\infty}\times\mu_{\infty}\cong(\mathbb{Q}/\mathbb{Z})^{2},
$$
where $\mu_{\infty}$ is the group of roots of unity; it is countable and dense in the compact torus $\mathbb{T}^{2}$.

*Proof.* An element is a torsion element exactly when both coordinates are roots of unity; $\mu_{\infty}$ is isomorphic to $\mathbb{Q}/\mathbb{Z}$ and is dense in $S^{1}$, so the product is dense in the product.

**Corollary (the two-torsion is the four roots of $1$).** The elements of order dividing two are
$$
\{\breve Q:\breve Q^{2}=1\}=\{\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--},\ \Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--},\ -\Pi_{\mathrm{id},++}+\Pi_{\mathrm{id},--},\ -\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--}\}=\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\},
$$
a group isomorphic to $(\mathbb{Z}/2\mathbb{Z})^{2}$, and it is exactly the set of roots of $1$ of the algebra.

*Proof.* $\breve Q^{2}=1$ is the pair of conditions $Q_\pm\in\{\pm1\}$, giving the four elements; $i\vec u_{\mathrm r}=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--}$ and $(i\vec u_{\mathrm r})^{2}=-i^{2}\vec u_{\mathrm r}^{2}=1$.

**Remark (torsion and division).** Every nonzero element of $\mathbb{C}^{\times}$ is a power times a positive real and lies on a one-parameter subgroup, and the group of invertibles inherits the property in each coordinate; the algebra is not a division algebra, yet its group of invertibles is connected, and every invertible element has a logarithm. The torsion is a dense countable union of finite subgroups of the compact torus, not a discrete set.

## The Norm-One Group and the Retraction

**Definition.** The **norm-one group** of the Euclidean form is
$$
\mathcal U=\{\breve Q\in{\mathbb{B}_{\mathrm{red}}}^{\times}:\langle \breve Q\rangle_{\mathrm{ts}*}=1\}=\{\breve Q:Q_+\neq0,\ Q_-\neq0,\ \tfrac12(\lvert Q_+\rvert^{2}+\lvert Q_-\rvert^{2})=1\}.
$$

**Theorem (the polar factorisation).** Every invertible element writes uniquely as $\breve Q=\varrho\,\breve U$ with $\varrho=\lVert \breve Q\rVert>0$ and $\breve U\in\mathcal U$; the map
$$
(\mathbb{R}_{>0}\times\mathcal U)\longrightarrow{\mathbb{B}_{\mathrm{red}}}^{\times},\qquad (\varrho,\breve U)\longmapsto\varrho\breve U,
$$
is a homeomorphism, and $\breve Q\mapsto\breve Q/\lVert \breve Q\rVert$ is a continuous retraction of the group of invertibles onto $\mathcal U$.

*Proof.* $\varrho=\lVert \breve Q\rVert=\sqrt{\langle \breve Q\rangle_{\mathrm{ts}*}}$ is positive for an invertible element and continuous, and $\breve U=\breve Q/\varrho$ has norm one because the norm is homogeneous of degree one; conversely $\varrho\,\breve U=\breve Q$ forces $\varrho=\lVert \breve Q\rVert$ and $\breve U=\breve Q/\varrho$. Both maps are continuous, and the retraction is the second map.

**Proposition (the shape of the norm-one group).** The norm-one group is $\mathcal U\cong S^{1}\times S^{1}\times(-1,1)$: it is the Euclidean unit sphere of *The Euclidean Topology of the Reduced Biquaternion Algebra* with the two zero-divisor circles removed, it has real dimension $3$, it is connected and non-compact, and it is homotopy equivalent to the two-torus.

*Proof.* The sphere $\{\lVert \breve Q\rVert=1\}$ is $\{\tfrac12(\lvert Q_+\rvert^{2}+\lvert Q_-\rvert^{2})=1\}$; removing the two loci $\{Q_+=0\}$ and $\{Q_-=0\}$ leaves the pairs of nonzero complex numbers with $\lvert Q_+\rvert^{2}+\lvert Q_-\rvert^{2}=2$. Write $Q_\pm=r_\pm e^{i\theta_\pm}$ with $r_\pm>0$: the radii satisfy $r_+^{2}+r_-^{2}=2$, an open arc (an interval), and the phases give $S^{1}\times S^{1}$. The interval is contractible, so the product is homotopy equivalent to the torus.

**Remark (the maximal compact subgroup).** The retraction onto $\mathcal U$ is not a retraction onto a compact group, since $\mathcal U$ is not compact; the maximal compact subgroup is the $*$-unitary torus $\{\lvert Q_+\rvert=\lvert Q_-\rvert=1\}$, which lies inside $\mathcal U$ as the set of norm-one units whose two moduli are equal, and the two retractions — onto the norm-one group and onto the torus — are the subject of *The Unitary Group of the Reduced Biquaternion Algebra*.

## Worked Examples

**Example 1 (an invertible element with the two coordinates of equal modulus).** For $\breve Q=1+\vec u_{\mathrm r}$ one has $Q_t=1$, $Q_r=1$,
$$
Q_+=1-i,\qquad Q_-=1+i,\qquad \lvert Q_+\rvert=\lvert Q_-\rvert=\sqrt2,\qquad \langle \breve Q\rangle_{\mathrm{ts}}=2,\qquad \lVert \breve Q\rVert^{2}=2.
$$
The class in $\pi_{1}=\mathbb{Z}^{2}$ is the pair of arguments $(-\pi/4,\pi/4)$ modulo $2\pi$; the inverse is $\breve Q^{-1}=\tfrac12(1-\vec u_{\mathrm r})$, checked as $(1+\vec u_{\mathrm r})(1-\vec u_{\mathrm r})/2=(1-\vec u_{\mathrm r}^{2})/2=1$; the norm-one factor is $\breve Q/\sqrt2$.

**Example 2 (a zero divisor, hence not in the group).** For $\breve Q=1+i\vec u_{\mathrm r}$ one has $Q_t=1$, $Q_r=i$,
$$
Q_+=1-i^{2}=2,\qquad Q_-=1+i^{2}=0,\qquad \langle \breve Q\rangle_{\mathrm{ts}}=0,
$$
so $\breve Q=2\Pi_{\mathrm{id},++}$ lies on the first idempotent line and is not invertible; the second coordinate is the only vanishing one, and the annihilator is the other line.

**Example 3 (an element of the kernel of the norm).** For $\breve Q=\Pi_{\mathrm{id},++}+3\Pi_{\mathrm{id},--}$ the coordinates are $(1,3)$; the element is invertible with inverse $\Pi_{\mathrm{id},++}+\tfrac13\Pi_{\mathrm{id},--}$, $\langle \breve Q\rangle_{\mathrm{ts}}=3$, and $\lVert \breve Q\rVert^{2}=\tfrac12(1+9)=5$. The element $3\Pi_{\mathrm{id},++}+\tfrac13\Pi_{\mathrm{id},--}$ has the same norm and belongs to the kernel $\mathbb{G}_1$.

**Example 4 (a two-torsion element).** For $\breve Q=i\vec u_{\mathrm r}$ the coordinates are $(1,-1)$, since $i\vec u_{\mathrm r}=\Pi_{\mathrm{id},++}-\Pi_{\mathrm{id},--}$; $\breve Q^{2}=1$, $\arg Q_+=\arg Q_-=0$, and the element lies in the torus $\mathbb{T}^{2}$, as every two-torsion element does.

**Example 5 (winding numbers).** The loop $\gamma(t)=e^{it}\Pi_{\mathrm{id},++}+e^{2it}\Pi_{\mathrm{id},--}$, $t\in[0,2\pi]$, is a loop in the group of invertibles whose class in $\pi_{1}\cong\mathbb{Z}^{2}$ is $(1,2)$: the two coordinates sweep the circles with winding numbers one and two.

## Summary

The group of invertibles of the reduced biquaternion algebra is the complement of the zero-divisor set, $\{\breve Q:Q_+\neq0,\ Q_-\neq0\}$, an open dense subset of the algebra and a real four-dimensional commutative Lie group. Through the two idempotent coordinates it is homeomorphic to $\mathbb{C}^{\times}\times\mathbb{C}^{\times}\cong\mathbb{T}^{2}\times\mathbb{R}^{2}$; it is connected and non-compact, it deformation-retracts onto the two-torus, and its fundamental group is $\mathbb{Z}^{2}$. The reduced norm is a split surjective homomorphism onto $\mathbb{C}^{\times}$ with kernel $\{Q_+Q_-=1\}\cong\mathbb{C}^{\times}$. The exponential is a surjective homomorphism from the additive algebra with kernel the lattice $2\pi i\mathbb{Z}^{2}$, and it is the universal cover; the torsion subgroup is $\mu_{\infty}\times\mu_{\infty}$, dense in the torus, with the four roots of $1$ as its two-torsion. The norm-one group is $S^{3}$ with the two zero-divisor circles removed, homeomorphic to $S^{1}\times S^{1}\times(-1,1)$, and it is a retract of the group of invertibles but not the maximal compact subgroup, which is the torus $\mathbb{T}^{2}$ of the $*$-unitary group.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| ${\mathbb{B}_{\mathrm{red}}}^{\times}=\{\breve Q:Q_+\neq0,Q_-\neq0\}$ | the group of invertibles, the complement of $\mathcal Z$ |
| $\Phi:\breve Q\mapsto(Q_+,Q_-)$ | the idempotent coordinate isomorphism onto $\mathbb{C}^{\times}\times\mathbb{C}^{\times}$ |
| $\langle \breve Q\rangle_{\mathrm{ts}}=Q_+Q_-$ | the reduced norm, a homomorphism onto $\mathbb{C}^{\times}$ |
| ${\mathbb{G}}_{1}=\{Q_+Q_-=1\}$ | the kernel of the reduced norm, isomorphic to $\mathbb{C}^{\times}$ |
| $\exp(\breve Q)=e^{Q_+}\Pi_{\mathrm{id},++}+e^{Q_-}\Pi_{\mathrm{id},--}$ | the exponential, the universal cover |
| $2\pi i\mathbb{Z}\Pi_{\mathrm{id},++}\oplus2\pi i\mathbb{Z}\Pi_{\mathrm{id},--}$ | the kernel of the exponential, the deck group $\mathbb{Z}^{2}$ |
| $\mathcal U=\{\lVert \breve Q\rVert=1,\ Q_\pm\neq0\}$ | the norm-one group, a retract of the group of invertibles |
| $\{1,-1,i\vec u_{\mathrm r},-i\vec u_{\mathrm r}\}$ | the two-torsion, the four roots of $1$ |

## Further Reading

- [The Group of Invertibles of the Algebra of the Reduced Biquaternions](the-group-of-invertibles-of-the-algebra-of-the-reduced-biquaternions.html), for the algebraic side: the partition of the algebra, the criterion and the inverse.
- [The Euclidean Topology of the Reduced Biquaternion Algebra](the-euclidean-topology-of-the-reduced-biquaternion-algebra.html), for the Euclidean norm, the unit sphere and the topology of the ambient space.
- [The Topology of the Zero-Divisor Cone of the Reduced Biquaternions](the-topology-of-the-zero-divisor-cone-of-the-reduced-biquaternions.html), for the complement of the group and its link.
- [The Unitary Group of the Reduced Biquaternion Algebra](the-unitary-group-of-the-reduced-biquaternion-algebra.html), for the compact torus and the retractions.
- [Reduced Biquaternion Lie Group and Exponential Structure](reduced-biquaternion-lie-group-and-exponential-structure.html), for the Lie algebra and the closed form of the exponential.
- [Reduced Biquaternion Elementary Functions](reduced-biquaternion-elementary-functions.html), for the logarithm and its branches.
- [Square Roots of One and the Idempotents of the Algebra of the Reduced Biquaternions](square-roots-of-one-and-the-idempotents-of-the-algebra-of-the-reduced-biquaternions.html), for the four roots of $1$ and the two idempotents.
- [The Biquaternion Group of Invertibles as a Topological Group](the-biquaternion-group-of-invertibles-as-a-topological-group.html), for the non-commutative companion, whose group is $GL_{2}(\mathbb{C})$.
