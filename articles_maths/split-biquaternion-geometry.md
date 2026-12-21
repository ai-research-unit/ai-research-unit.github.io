
# __Split-Biquaternion Geometry__

## Introduction

This article is the geometry slot of the split biquaternion system. It describes the geometric structures that the algebra $\mathbb{B}_{\mathrm{spl}}$ carries in its own right: the two quadratic forms attached to it, the unit sphere and its metric, the zero divisor cone and its two ruling ideals, the quadric defined by the Hermitian form, and the incidence geometry of the neutral planes. The article is the geometric companion of the written algebraic articles of the same system and the split-biquaternion entry of the ladder that Part V traverses one number system at a time.

The article assumes the split biquaternion algebra from *Split-Biquaternion Algebra*: the tensor product $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$, the basis $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ with $\vec e_k^2 = -e_t$, the central split complex unit $j$ with $j^2 = +e_t$, the four conjugations ${}^{\natural}$, $\bar{\cdot}$, ${}^{*} = \bar{\cdot}\circ{}^{\natural}$ and ${}^{\flat} = -{}^{*}$, the idempotents $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1+ j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1- j)$ and the isomorphism $\mathbb{B}_{\mathrm{spl}}\cong\mathbb{H}\oplus\mathbb{H}$. It assumes the split-biquaternion norm $\langle\tilde Q\rangle_{\natural} = \tilde Q\tilde{Q}^{\natural}$, its non-invertibility exactly on the zero divisors, and the idempotent description of invertibility, from *Split-Biquaternion Norm and Invertibility*; the description of the zero divisors as the union of the two ideals from *Split-Biquaternion Zero Divisors*; the classification of the roots of $-e_t$ from *Split-Biquaternion Roots of Minus One*; and the polar decomposition of the invertibles from *Split-Biquaternion Polar Decomposition*, whose algebraic content is used here only as the input to a geometric statement and is not restated. The Hermitian scalar form and its two Lorentzian and neutral restrictions are established in *Split-Biquaternion Rotations and the Lorentz Group*, and are used here as the metric datum. The general theory of quadrics, of isotropic subspaces and of the isometry groups of forms is the subject of the Part II companion *Pseudo-Riemannian and Lorentzian Geometry* and of the Part I companions *Quadratic Forms and Polarisation*, *Bilinear Forms* and *Isometries and Orthogonal Transformations*, written in parallel; the present article treats only the structures of this one algebra.

Throughout, $\tilde Q = \sum_{\mu\in\{t,x,y,z\}}Q_\mu e_\mu$ with $Q_\mu = q_\mu + jq'_\mu$ and $q_\mu, q'_\mu\in\mathbb{R}$, and the real coordinates of $\tilde Q$ are $(q_t,q_x,q_y,q_z,q'_t,q'_x,q'_y,q'_z)$. Two quadratic forms are used, both established in *Split-Biquaternion Norm and Invertibility* and *Split-Biquaternion Rotations and the Lorentz Group* and cited here rather than redefined: the **Euclidean form**

$$
\lvert\tilde Q\rvert^2 = \sum_{\mu\in\{t,x,y,z\}}\left(q_\mu^2 + (q'_\mu)^2\right),
$$

which is positive definite of inertia $(8,0)$, and the **Hermitian form**, the corpus's $\langle\tilde Q_1,\tilde Q_2\rangle_{*}$ written $g$,

$$
g(\tilde Q_1,\tilde Q_2) = \langle\tilde Q_1,\tilde Q_2\rangle_{*} = \mathrm{Sc}\!\left(\tilde Q_1\tilde Q_2^{*}\right),
$$

which is non-degenerate of inertia $(4,4)$. In coordinates the split-biquaternion norm splits as $\langle\tilde Q\rangle_{\natural} = \lvert\tilde Q\rvert^2 + j\,I(\tilde Q)$ with $I(\tilde Q) = 2\sum_\mu q_\mu q'_\mu$. The involution ${}^{*}$ and its two eigenspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ are those of *Split-Biquaternion Rotations and the Lorentz Group*.

## The Zero Divisor Cone

### The Split-Biquaternion Norm and Its Zero Set

**Remark.** The **split-biquaternion norm** is the map $N : \mathbb{B}_{\mathrm{spl}}\to\mathbb{C}_{\mathrm{spl}}$, $\langle\tilde Q\rangle_{\natural} = \tilde Q\tilde{Q}^{\natural}$; it is multiplicative and quadratic over $\mathbb{R}$, with $\langle\tilde Q\rangle_{\natural} = \sum_{\mu\in\{t,x,y,z\}}Q_\mu^2$, and it is anisotropic, so its proper zero set $\{\tilde Q : \langle\tilde Q\rangle_{\natural} = 0\}$ is the single point $\{0\}$. These properties are established in *Split-Biquaternion Norm and Invertibility*.

### The Zero Set

**Definition.** The **zero divisor cone** is the set of non-invertible elements of $\mathbb{B}_{\mathrm{spl}}$, equivalently the set of elements whose split-biquaternion norm is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$:

$$
Z = \{\tilde Q\in\mathbb{B}_{\mathrm{spl}} : \langle\tilde Q\rangle_{\natural}\notin{\mathbb{C}_{\mathrm{spl}}}^\times\}.
$$

The name *null set of the split-biquaternion norm* attaches to $Z$ through the zero divisors of the coefficient algebra rather than through vanishing, since the split-biquaternion norm itself is anisotropic.

**Theorem.** The element $\tilde Q$ lies in $Z$ if and only if the split complex number $\langle\tilde Q\rangle_{\natural}$ is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$, equivalently if and only if one of the idempotent components $\tilde Q_\pm$ is the quaternion zero, in which case

$$
\boxed{\;
Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++}\cup\mathbb{H}\tilde\Pi_{\mathrm{id},--} = \{\tilde Q : \tilde Q_+ = 0\}\cup\{\tilde Q : \tilde Q_- = 0\}
\;},
$$

the union of the two ideals, and each of the two sets is a real four-dimensional subspace; the two meet only at the origin, and $Z$ is the union of two four-dimensional subspaces of the eight-dimensional real space $\mathbb{B}_{\mathrm{spl}}$. In terms of the decomposition $N = R + jI$ the cone is the locus $\lvert I(\tilde Q)\rvert = R(\tilde Q)$, which for the two real forms $R$ and $I$ is the equality case of the Cauchy–Schwarz inequality.

*Proof.* In the split complex algebra an element $u = c + js$ is a zero divisor if and only if $c^2 = s^2$, that is, if and only if $u$ has the form $\lambda(1\pm j)$ with $\lambda\in\mathbb{R}$; equivalently $uu^{*} = 0$ (see *Split Complex Algebra*). Since $\langle\tilde Q\rangle_{\natural} = \langle\tilde Q_+\rangle_{\natural}\tilde\Pi_{\mathrm{id},++} + \langle\tilde Q_-\rangle_{\natural}\tilde\Pi_{\mathrm{id},--}$ under the idempotent decomposition, the split-biquaternion norm is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$ exactly when one of the two quaternion norms vanishes, and a quaternion norm vanishes only at the quaternion zero. This gives the two ideals, and each ideal is four-dimensional over $\mathbb{R}$ because it is a copy of $\mathbb{H}$. They meet only at the origin because $\tilde Q_+ = 0$ and $\tilde Q_- = 0$ together give $\tilde Q = 0$. For the last statement, $\langle\tilde Q\rangle_{\natural} = R + jI$ with $R = \sum_\mu(q_\mu^2 + (q'_\mu)^2)$ and $I = 2\sum_\mu q_\mu q'_\mu$, so the idempotent components of $\langle\tilde Q\rangle_{\natural}$ are $R \pm I = \sum_\mu(q_\mu\pm q'_\mu)^2$, which vanish exactly when $q'_\mu = \mp q_\mu$ for all $\mu$; this is the equality case of $\lvert\sum_\mu q_\mu q'_\mu\rvert \leq \sqrt{\sum_\mu q_\mu^2}\sqrt{\sum_\mu (q'_\mu)^2}$.

The description of the zero divisor set is the geometric counterpart of the algebraic statement of *Split-Biquaternion Zero Divisors*: the set of non-invertible elements is a union of two subspaces, not a hypersurface, and it is not a cone in the sense of a single quadratic cone but the union of the two ruling subspaces.

**Proposition.** Both ideals $\mathbb{H}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H}\tilde\Pi_{\mathrm{id},--}$ are totally isotropic for the Hermitian scalar form $g$: $g(\tilde Q_1,\tilde Q_2) = 0$ for all $\tilde Q_1,\tilde Q_2$ in the same ideal. They are four-dimensional and maximal with this property, since the maximal totally isotropic subspaces of a neutral form of inertia $(4,4)$ are four-dimensional.

*Proof.* If $\tilde Q_2 = \tilde Q_{2-}\tilde\Pi_{\mathrm{id},--}$ then $\tilde Q_2^{*} = \tilde Q_{2-}^{\natural}\tilde\Pi_{\mathrm{id},++}$, so $\tilde Q_2\tilde Q_2^{*} = \tilde Q_{2-}\tilde Q_{2-}^{\natural}\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++} = 0$ and hence $g(\tilde Q_2,\tilde Q_2) = 0$; polarisation gives $g(\tilde Q_1,\tilde Q_2) = 0$ within the ideal, since $\tilde Q_1\tilde Q_2^{*}$ has the same form with $\tilde Q_{1-},\tilde Q_{2-}$ and $\mathrm{Sc}(\tilde Q_{1-}\tilde Q_{2-}^{\natural}\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}) = 0$ because every element of the form $\tilde Q_3 \tilde\Pi_{\mathrm{id},++}$ has scalar part $\tfrac{1}{2}\mathrm{Sc}(\tilde Q_3)$ and $\tilde Q_{1-}\tilde Q_{2-}^{\natural}\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++} = 0$. By Witt's theorem the maximal totally isotropic subspaces of a non-degenerate form of inertia $(4,4)$ have dimension the minimum of the two indices, which is four.

## The Unit Sphere and Its Metric

### The Unit Sphere

**Definition.** The **unit sphere** of the split biquaternion algebra is

$$
S(\mathbb{B}_{\mathrm{spl}}) = \{\tilde Q\in\mathbb{B}_{\mathrm{spl}} : \langle\tilde Q\rangle_{\natural} = e_t\}.
$$

**Theorem.** The unit sphere is the product $S^3\times S^3$ of two round three-spheres, exhibited by the idempotent decomposition: an element $\tilde Q$ has norm $e_t$ if and only if $\lvert\tilde Q_+\rvert = \lvert\tilde Q_-\rvert = 1$, and the map

$$
\mathbb{H}\tilde\Pi_{\mathrm{id},++}\oplus\mathbb{H}\tilde\Pi_{\mathrm{id},--}\longrightarrow\mathbb{H}\oplus\mathbb{H}, \qquad
\tilde Q = \tilde Q_+\tilde\Pi_{\mathrm{id},++} + \tilde Q_-\tilde\Pi_{\mathrm{id},--}\longmapsto(\tilde Q_+,\tilde Q_-)
$$

is a ring isomorphism carrying $S(\mathbb{B}_{\mathrm{spl}})$ onto $S^3\times S^3$. In particular $S(\mathbb{B}_{\mathrm{spl}})$ is a compact six-dimensional manifold, and it is a group under multiplication.

*Proof.* The split-biquaternion norm of $\tilde Q = \tilde Q_+\tilde\Pi_{\mathrm{id},++} + \tilde Q_-\tilde\Pi_{\mathrm{id},--}$ is $\langle\tilde Q_+\rangle_{\natural}\tilde\Pi_{\mathrm{id},++} + \langle\tilde Q_-\rangle_{\natural}\tilde\Pi_{\mathrm{id},--}$ because $\tilde\Pi_{\mathrm{id},++},\quad \tilde\Pi_{\mathrm{id},--}$ are orthogonal idempotents, and this equals $e_t = \tilde\Pi_{\mathrm{id},++} + \tilde\Pi_{\mathrm{id},--}$ exactly when both quaternion norms equal $1$. The identification $S^3\times S^3$ is then immediate.

The unit sphere is thus a compact Lie group of dimension six. It is not a hyperboloid and not a symmetric space of non-compact type; the hyperboloids of this system are described, and are level sets of the Hermitian form rather than of the split-biquaternion norm.

### The Product Metric

**Definition.** The **product metric** on $S(\mathbb{B}_{\mathrm{spl}})\cong S^3\times S^3$ is

$$
d\left((u_+,u_-),(v_+,v_-)\right)^2 = d_{S^3}(u_+,v_+)^2 + d_{S^3}(u_-,v_-)^2,
$$

where $d_{S^3}$ is the geodesic distance of the quaternion sphere, $d_{S^3}(u,v) = \arccos\mathrm{Sc}(uv^{\natural})$.

**Proposition.** The product metric is a bi-invariant metric on the group $S^3\times S^3$, it is the metric induced by the Euclidean form restricted to the unit sphere in the directions tangent to it, and its geodesics are the products of great circles. Its diameter is $\pi$ in each coordinate, the cut locus of a point is the product of the two antipodes, and the volume of the unit sphere with respect to the induced Riemannian volume is

$$
\boxed{\;
\operatorname{vol}(S^3\times S^3) = (2\pi^2)^2 = 4\pi^4
\;}.
$$

*Proof.* The group $S^3\times S^3$ is a direct product of compact Lie groups, and the product of bi-invariant metrics is bi-invariant, since translations act coordinatewise. The product of the tangent spaces at the identity is $\operatorname{Im}\mathbb{H}\oplus\operatorname{Im}\mathbb{H}$, on which the product of the quaternion invariant inner products is invariant under the adjoint action. The geodesics of a Riemannian product are the products of geodesics, and the cut locus and diameter statements follow. The volume of $S^3$ with the round metric of radius one is $2\pi^2$, and volumes multiply in a Riemannian product.

The unit sphere therefore carries the geometry of a product of two round spheres; its curvature is not of constant sign but non-negative, and its fundamental group is trivial. The two-sided action of the unit sphere on itself, giving left and right translations, is the geometric expression of the group structure, and it extends to the whole algebra by multiplication.

### The Quotients

The unit sphere contains two distinguished compact subgroups, the two factors $S^3\times\{1\}$ and $\{1\}\times S^3$, and the diagonal $\Delta S^3$. Their geometric quotients are the following.

**Proposition.** The quotients

$$
\boxed{\;
(S^3\times S^3)/\Delta S^3\cong S^3, \qquad (S^3\times S^3)/(S^3\times\{1\})\cong S^3, \qquad (S^3\times S^3)/\{\pm(1,1)\}
\;}
$$

are respectively the quaternion sphere, the quaternion sphere again, and a compact six-dimensional group covered two-to-one by the unit sphere. The first two identifications show that the split biquaternion unit sphere fibres over the quaternion unit sphere, with a fibre the diagonal copy of $S^3$ in the first case and a right coset in the second.

*Proof.* The diagonal acts freely by $(u,v)\mapsto(uw,vw)$, and the map $(u,v)\mapsto uw$ for $w = v^{-1}$ exhibits the orbit space as the set of ratios $uv^{-1}$, which is all of $S^3$ because $S^3$ is a group; the stabiliser is the diagonal. The quotient by the first factor is the set of second coordinates. The last quotient is the quotient by the centre, computed from the centre of the product.

These quotients are the split-biquaternion counterpart of the projective quotient $\mathbb{H}P^1 = S^4$ of the quaternion theory; the difference is that here the quotients are again three-spheres rather than a four-sphere, because the split biquaternion group of invertibles is a product and its quotients by the factors are the factors themselves.

## The Projective and Incidence Geometry

### The Quadric of the Hermitian Form

The Hermitian scalar form defines a quadric, and its isotropic subspaces carry an incidence geometry.

**Definition.** Let $\mathbb{P}(\mathbb{B}_{\mathrm{spl}})$ be the real projective space of seven dimensions on the real vector space $\mathbb{B}_{\mathrm{spl}}$. The **Hermitian quadric** is

$$
\mathcal{Q}(g) = \left\{[\tilde Q]\in\mathbb{P}(\mathbb{B}_{\mathrm{spl}}) : g(\tilde Q,\tilde Q) = 0\right\},
$$

the projectivisation of the null cone of $g$; it is a non-degenerate quadric of dimension six and of inertia $(4,4)$, called a quadric of Kleinian type.

**Proposition.** The quadric $\mathcal{Q}(g)$ contains two families of four-dimensional totally isotropic subspaces, namely the projectivisations of the maximal totally isotropic subspaces of $g$; through each point of $\mathcal{Q}(g)$ there passes at least one member of each family, and the two families are interchanged by the symmetries of the quaternion index set. The ideals $\mathbb{H}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H}\tilde\Pi_{\mathrm{id},--}$ project to two members of these families, so the zero divisor set of the algebra is a union of two ruling subspaces of the quadric.

*Proof.* The zero divisor ideals are totally isotropic of dimension four by the proposition above, so their projectivisations are three-dimensional projective subspaces contained in $\mathcal{Q}(g)$; in the projective space $\mathbb{P}^7$ the maximal projective subspaces of a $(4,4)$ quadric have dimension three, since the maximal totally isotropic vector subspaces have dimension four. The incidence statement is the standard description of the maximal isotropic subspaces of a form of inertia $(4,4)$, whose two families are parametrised by the choice of a maximal positive subspace of dimension four and its orthogonal complement; the identification with the quaternion index set is made through the pairing $\mu\leftrightarrow$ the coordinate $e_\mu$ and the split partner.

The zero divisor set therefore has a projective interpretation: it is not a hypersurface but a union of two families of maximal linear spaces on the quadric. This is the sense in which the split biquaternion geometry has two rulings, and it is the geometric content of the algebraic decomposition into two ideals.

### The Neutral Planes and Their Incidence

**Definition.** A **neutral plane** in $\mathbb{B}_{\mathrm{spl}}$ is a four-dimensional real subspace on which $g$ has inertia $(2,2)$. A neutral plane is **totally isotropic** if the restriction of $g$ to it is zero, which with dimension four is the maximal isotropic case.

**Proposition.** Let $\mu\neq\nu$ be distinct elements of $\{t,x,y,z\}$. The $\mathbb{C}_{\mathrm{spl}}$-span $\mathbb{C}_{\mathrm{spl}}e_\mu\oplus\mathbb{C}_{\mathrm{spl}}e_\nu$ is a neutral plane with $g$-orthonormal basis $(e_\mu, je_\mu, e_\nu, je_\nu)$ with signs $(+1,-1,+1,-1)$; the group $O(2,2)$ is its isometry group. Two such planes intersect in the two-dimensional split complex line $\mathbb{C}_{\mathrm{spl}}e_\mu$ when they share exactly one index, and in the origin otherwise.

*Proof.* The orthogonality and the diagonal values are the computation of *Split-Biquaternion Rotations and the Lorentz Group*; the intersection statement is immediate from the direct sum decomposition of $\mathbb{B}_{\mathrm{spl}}$ into the four split complex lines $\mathbb{C}_{\mathrm{spl}}e_\mu$.

The neutral planes are the geometric home of the hyperbolic rotations of the system: by the results of *Split-Biquaternion Rotations and the Lorentz Group*, left multiplication by an invertible element $\exp(\theta j)$ of the split complex part acts on each neutral plane as a simultaneous hyperbolic rotation in the two coordinate planes, giving a two-dimensional subgroup of $SO^{+}(2,2)$.

## The Isometry Group and the Homogeneous Description

### The Group Preserving the Hermitian Form

The geometry of the Hermitian form is governed by its isometry group.

**Definition.** The **isometry group** of $g$ is

$$
O(4,4) = \{T\in GL_8(\mathbb{R}) : g(T\tilde Q_1,T\tilde Q_2) = g(\tilde Q_1,\tilde Q_2)\ \text{for all }\tilde Q_1,\tilde Q_2\},
$$

with identity component $SO^{+}(4,4)$ and maximal compact subgroup $O(4)\times O(4)$.

**Proposition.** $\dim O(4,4) = 28$, the maximal compact subgroup of $SO^{+}(4,4)$ is $SO(4)\times SO(4)$, and the quadric $\mathcal{Q}(g)$ is the compact dual of the symmetric space $SO^{+}(4,4)/(SO(4)\times SO(4))$, which is of dimension sixteen and rank four.

*Proof.* The dimension of $O(n,m)$ is $\tfrac{1}{2}(p+q)(p+q-1) = \tfrac{1}{2}\cdot 8\cdot 7 = 28$. The maximal compact subgroup is $O(p)\times O(q)$ for a form of inertia $(n,m)$ with $p,q > 0$, giving $O(4)\times O(4)$; its identity component is $SO(4)\times SO(4)$. The symmetric space $SO^{+}(n,m)/(SO(n)\times SO(m))$ is the Grassmannian of maximal positive subspaces, of dimension $pq = 16$ and rank $\min(n,m) = 4$, and the quadric is its compact dual, the standard duality of the symmetric space and the quadric associated to a form of inertia $(n,m)$ with $p = q$.

**Proposition.** The subgroup of $GL_8(\mathbb{R})$ preserving the algebra structure of $\mathbb{B}_{\mathrm{spl}}$ and the Hermitian form $g$ is a closed subgroup of $O(4,4)$; it contains the compact group $Sp(1)\times Sp(1)$ of two-sided multiplication by unit quaternions, acting on the quaternion subspace and inducing $SO(4)$, and the split complex group of invertibles $\exp(\theta j)$ of the neutral planes.

*Proof.* The algebra automorphisms and the two-sided multiplications preserve the algebra structure, and the claim is that those among them preserve $g$. The two-sided multiplication by $\tilde S_+,\tilde S_-\in Sp(1)$ acts on the quaternion part by $SO(4)$, which preserves the definite form on the quaternion subspace of the algebra; combined with the identity action on the split partners it preserves $g$. The split complex units preserve $g$ on each neutral plane by the proposition of the previous article.

### The Algebra as a Normed Space

The Euclidean form $\lvert\cdot\rvert^2$ gives $\mathbb{B}_{\mathrm{spl}}$ the structure of a normed real vector space of dimension eight, and the multiplication is continuous in that norm but not norm-multiplicative. The sharp inequality is

$$
\lvert\tilde Q_1\tilde Q_2\rvert \leq \sqrt{2}\,\lvert\tilde Q_1\rvert\lvert\tilde Q_2\rvert,
$$

and the constant $\sqrt{2}$ is attained, for instance at $\tilde Q_1 = \tilde Q_2 = (1+j)e_t$. This follows from multiplicativity of $N = R + jI$: writing $R_{\tilde Q_1} = \lvert\tilde Q_1\rvert^2$ and $I_{\tilde Q_1}$ for the second form, one has $R_{\tilde Q_1\tilde Q_2} = R_{\tilde Q_1}R_{\tilde Q_2} + I_{\tilde Q_1}I_{\tilde Q_2}$, and $\lvert I_{\tilde Q_1}I_{\tilde Q_2}\rvert \leq R_{\tilde Q_1}R_{\tilde Q_2}$ by the inequality $\lvert I(\tilde{Q})\rvert\leq R(\tilde{Q})$ established above, so $R_{\tilde Q_1\tilde Q_2}\leq 2R_{\tilde Q_1}R_{\tilde Q_2}$; equality holds exactly when both $\tilde Q_1$ and $\tilde Q_2$ lie on the zero divisor cone with $I_{\tilde Q_1}I_{\tilde Q_2} > 0$, as for the displayed example, where $R = 2$, $I = 2$ and $\lvert\tilde Q_1^2\rvert = \sqrt{8} = \sqrt2\,\lvert\tilde Q_1\rvert^2$. The polar decomposition of a non-zero element is

$$
\tilde Q = \lvert\tilde Q\rvert\,\frac{\tilde Q}{\lvert\tilde Q\rvert},
$$

with the second factor a point of the Euclidean unit sphere of $\mathbb{B}_{\mathrm{spl}}$, not of the unit sphere $S(\mathbb{B}_{\mathrm{spl}})$; the two spheres are different, and the geometric content of the difference is exactly that the Euclidean sphere meets both the zero divisor cone and the algebraic unit sphere in lower-dimensional sets. The polar decomposition of the invertibles of the algebra, established in *Split-Biquaternion Polar Decomposition*, describes which units occur; the geometric statement kept here is that the set of invertibles is not the Euclidean unit sphere and not the algebraic unit sphere, but the complement of the zero divisor cone.

## The Imaginary Span and the Split Form of Inertia $(3,3)$

The two quadratic forms used in this article are the Euclidean form of inertia $(8,0)$ and the Hermitian form $g$ of inertia $(4,4)$, whose eigenspaces $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$ carry the Lorentzian restrictions $(1,3)$ and $(3,1)$. There is a third form used here, obtained by restricting $g$ to the subspace left when the two scalar directions are removed, and its inertia is neither definite nor Lorentzian but split. This section describes that restriction and the transformations of it that the multiplication of the algebra realises.

### The Scalar Plane and the Imaginary Span

**Definition.** The **scalar plane** of $\mathbb{B}_{\mathrm{spl}}$ is the two-dimensional space

$$
S = \mathbb{R}e_t\oplus\mathbb{R}je_t = \operatorname{span}\{e_t, je_t\},
$$

and the **imaginary span** is its orthogonal complement

$$
V = S^{\perp} = \operatorname{Im}\mathbb{H}\oplus j\operatorname{Im}\mathbb{H} = \operatorname{span}\{\vec e_x,\vec e_y,\vec e_z,j\vec e_x,j\vec e_y,j\vec e_z\}.
$$

**Proposition.** The scalar plane is non-degenerate of inertia $(1,1)$, the imaginary span is six-dimensional and non-degenerate, the two are orthogonal, and the restriction satisfies

$$
g(e_r,e_s) = \delta_{rs}, \qquad g(je_r,je_s) = -\delta_{rs}, \qquad g(e_r,je_s) = 0 ,
$$

so that $g$ restricted to $V$ has inertia $(3,3)$ in the orthogonal basis $(\vec e_x,\vec e_y,\vec e_z,j\vec e_x,j\vec e_y,j\vec e_z)$, positive on the first three vectors and negative on the last three.

*Proof.* Direct computation from $g(\tilde Q_1,\tilde Q_2) = \mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, with ${}^{*}$ fixing $e_t$, negating each $e_r$, negating $j$ and fixing each $je_r$. On the first triple, $g(e_r,e_s) = \mathrm{Sc}(e_re_s^{\dagger}) = -\mathrm{Sc}(e_re_s) = \delta_{rs}$, since $e_re_s = -\delta_{rs}e_t + \sum_t\varepsilon_{rst}e_t$ has scalar part $-\delta_{rs}$. On the second, $g(je_r,je_s) = \mathrm{Sc}(je_r(je_s)^{\dagger}) = \mathrm{Sc}(je_rje_s) = \mathrm{Sc}(e_re_s) = -\delta_{rs}$. Across the two, $g(e_r,je_s) = \mathrm{Sc}(e_rje_s) = \mathrm{Sc}(je_re_s) = 0$, because the scalar part of $j$ times a quaternion vanishes. The statement for the scalar plane, and the two inertias together, follow by complementation: $\mathbb{B}_{\mathrm{spl}} = S\oplus V$ is an orthogonal direct sum, the inertia $(1,1)$ of $S$ is read from $g(e_t,e_t) = +1$ and $g(je_t,je_t) = -1$, and $8 - 2 = 6$ with inertia $(4,4) - (1,1) = (3,3)$.

**Remark (the same statement in the Clifford description).** Under the identification of the algebra with $\mathrm{Cl}_{0,3}$ recorded in *The Number Systems as Clifford Algebras*, the three elements $\vec e_x,\vec e_y,\vec e_z$ are the bivectors of the Clifford algebra and the three elements $j\vec e_x,j\vec e_y,j\vec e_z$ are its vectors, while $e_t$ is the scalar and $je_t$ the trivector. In that description the proposition says that $g$ is positive definite on the bivectors, negative definite on the vectors, and orthogonal across the two, so the split form of inertia $(3,3)$ is the form of the Clifford algebra on the direct sum of its one- and two-vector parts. This is the same mechanism by which $\mathbb{B}_{\Phi}$ and $\mathbb{B}_{\Psi}$ acquire opposite Lorentzian inertias, applied one degree away: the sign of $g$ is carried by the conjugation ${}^{*}$, which fixes the vectors of the Clifford algebra and negates its bivectors.

**Remark (relation to the eigenspaces).** The imaginary span meets each eigenspace of ${}^{*}$ in a three-dimensional space,

$$
V\cap\mathbb{B}_{\Psi} = \operatorname{span}\{j\vec e_x,j\vec e_y,j\vec e_z\}, \qquad V\cap\mathbb{B}_{\Phi} = \operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\},
$$

so that $V$ is the direct sum of a spacelike triple of $\mathbb{B}_{\Phi}$ and a negative definite triple of $\mathbb{B}_{\Psi}$. On a single eigenspace the scalar direction has the sign opposite to the remaining three, as recorded above; removing the two scalar directions leaves the two triples with those opposite signs, and the split inertia $(3,3)$ is the result.

### The Two Splittings of the Imaginary Span

**Proposition.** The idempotents of the algebra split the imaginary span into two maximal totally isotropic three-planes,

$$
V = V\tilde\Pi_{\mathrm{id},++}\oplus V\tilde\Pi_{\mathrm{id},--}, \qquad V\tilde\Pi_{\mathrm{id},++} = \operatorname{span}\{\vec e_x\tilde\Pi_{\mathrm{id},++}, \vec e_y\tilde\Pi_{\mathrm{id},++}, \vec e_z\tilde\Pi_{\mathrm{id},++}\},
,\qquad 
V = V\tilde\Pi_{\mathrm{id},++}\oplus V\tilde\Pi_{\mathrm{id},--}, \qquad V\tilde\Pi_{\mathrm{id},--} = \operatorname{span}\{\vec e_x\tilde\Pi_{\mathrm{id},--}, \vec e_y\tilde\Pi_{\mathrm{id},--}, \vec e_z\tilde\Pi_{\mathrm{id},--}\},
$$

and the form pairs the two summands dually: $g$ vanishes on each of them separately, and $g(e_r\tilde\Pi_{\mathrm{id},++}, e_s\tilde\Pi_{\mathrm{id},--}) = \tfrac12\delta_{rs}$.

*Proof.* The idempotents are orthogonal, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$, and they are exchanged by the conjugation, $\tilde\Pi_{\mathrm{id},++}^{\dagger} = \tilde\Pi_{\mathrm{id},--}$, because ${}^{*}$ negates $j$. Hence ${}^{*}(e_s\tilde\Pi_{\mathrm{id},--}) = {}^{*}(\tilde\Pi_{\mathrm{id},--}){}^{*}(e_s) = \tilde\Pi_{\mathrm{id},++}\cdot(-e_s) = -e_s\tilde\Pi_{\mathrm{id},++}$, and

$$
g(e_r\tilde\Pi_{\mathrm{id},++}, e_s\tilde\Pi_{\mathrm{id},--}) = -\mathrm{Sc}(e_re_s\tilde\Pi_{\mathrm{id},++}^2) = -\mathrm{Sc}(e_re_s\tilde\Pi_{\mathrm{id},++}) = \tfrac12\delta_{rs},
$$

the last step because $\mathrm{Sc}(e_re_s) = -\delta_{rs}$ and because the scalar part of $j$ times a quaternion vanishes, so that $\mathrm{Sc}(e_re_s\tilde\Pi_{\mathrm{id},++}) = \tfrac12\mathrm{Sc}(e_re_s)$. On one summand alone the same computation with $\tilde\Pi_{\mathrm{id},++}^2 = \tilde\Pi_{\mathrm{id},++}$ and $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$ gives $g(e_r\tilde\Pi_{\mathrm{id},++}, e_s\tilde\Pi_{\mathrm{id},++}) = -\mathrm{Sc}(e_re_s\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}) = 0$, so each summand is totally isotropic. Both are three-dimensional, and a totally isotropic subspace of a non-degenerate form of inertia $(3,3)$ has dimension at most three, so both are maximal.

**Remark (two splittings, and which one the algebra prefers).** The imaginary span therefore carries two natural decompositions into two three-planes, which do not coincide: the orthogonal one, $V = \operatorname{span}\{\vec e_k\}\oplus\operatorname{span}\{j\vec e_k\}$, whose summands are respectively positive and negative definite, and the isotropic one, $V = V\tilde\Pi_{\mathrm{id},++}\oplus V\tilde\Pi_{\mathrm{id},--}$, whose summands are isotropic and dually paired. The first displays the inertia and the second is the one the multiplication selects; the two are related by the change of basis $\vec e_k\mapsto \vec e_k\tilde\Pi_{\mathrm{id},++},\quad \vec e_k\mapsto \vec e_k\tilde\Pi_{\mathrm{id},--}$, and neither is finer than the other.

### The Transformations the Algebra Realises

**Proposition.** Let $\sigma$ be an automorphism of $\mathbb{B}_{\mathrm{spl}}$. Then $\sigma$ maps the imaginary span to itself, it either preserves each of the two ideals $\mathbb{H}\tilde\Pi_{\mathrm{id},++},\quad \mathbb{H}\tilde\Pi_{\mathrm{id},--}$ or interchanges them, and on $V$ it acts on the two isotropic three-planes by two rotations $\sigma_+,\sigma_-\in SO(3)$. It preserves the Hermitian form $g$ if and only if $\sigma_+ = \sigma_-$; in that case it acts on the two definite triples $\operatorname{span}\{e_r\}$ and $\operatorname{span}\{je_r\}$ by $\operatorname{diag}(R,R)$ when it preserves the ideals and by $\operatorname{diag}(R,-R)$ when it interchanges them, with $R = \sigma_+ = \sigma_-$.

*Proof.* An automorphism of $\mathbb{B}_{\mathrm{spl}}\cong\mathbb{H}\oplus\mathbb{H}$ permutes the two simple summands, so it acts on the ideals by automorphisms $\sigma_\pm$ of $\mathbb{H}$, either with the labels preserved or with them exchanged; every automorphism of $\mathbb{H}$ is inner, hence a rotation of $\operatorname{Im}\mathbb{H}$, and this gives the first statement once $V\tilde\Pi_{\mathrm{id},++},\quad V\tilde\Pi_{\mathrm{id},--}$ is identified with $\operatorname{Im}\mathbb{H}$ through $e_r\tilde\Pi_{\mathrm{id},++}\leftrightarrow e_r,\quad e_r\tilde\Pi_{\mathrm{id},--}\leftrightarrow e_r$. On the imaginary span, the isotropic coordinates $c_{\pm}$ of an element are related to its two quaternion components by $a = c_++c_-$ and $b = c_+-c_-$, so that the form there is $g = 2\sum_r c_r^+c_r^-$. An automorphism sends $c_{\pm}\mapsto\sigma_{\pm}c_{\pm}$, or $c_{\pm}\mapsto\sigma_{\mp}c_{\pm}$ in the interchanged case, and the pairing $2\sum_rc^+_rc^-_r$ becomes $2\langle \sigma_+c^+,\sigma_-c^-\rangle = 2\langle c^+,\sigma_+^{-1}\sigma_-c^-\rangle$ in the first case and $2\langle \sigma_-c^-,\sigma_+c^+\rangle = 2\langle c^-,\sigma_-^{-1}\sigma_+c^+\rangle$ in the second. Either expression equals the pairing identically exactly when $\sigma_+ = \sigma_-$; then the automorphism is a conjugation by a unit quaternion in the first case and the interchange of the two ideals followed by such a conjugation in the second, and the change of coordinates $a = c_++c_-$, $b = c_+-c_-$ turns those two actions into $\operatorname{diag}(R,R)$ and $\operatorname{diag}(R,-R)$.

**Corollary.** The automorphisms of the algebra that preserve the Hermitian form form a group isomorphic to $O(3)$, of dimension three: the identity component is the diagonal $SO(3)$ of the maps $\operatorname{diag}(R,R)$, which are the conjugations by unit quaternions, and the other component consists of the maps $\operatorname{diag}(R,-R)$, among them the interchange of the two ideals.

**Remark (three of the fifteen dimensions).** The isometry group of $(V,g)$ is $O(3,3)$, of dimension $\tfrac{1}{2}\cdot6\cdot5 = 15$, with identity component $SO^{+}(3,3)$ and maximal compact subgroup $SO(3)\times SO(3)$ of dimension six. The automorphisms of the algebra supply only the three-dimensional group of the corollary, so an isometry of the form $\operatorname{diag}(R,S)$ of the two definite triples in which $S$ is neither $R$ nor $-R$ is one that no automorphism of $\mathbb{B}_{\mathrm{spl}}$ realises; these are three dimensions of the compact part, and every one of the nine dimensions of boosts is of the same kind.

**Remark (the boosts come from the split complex scalars).** A family of the missing non-compact directions is nevertheless available, and it comes from the split complex factor rather than from the automorphisms. Let $\sigma = \alpha+j\beta$ be a split complex unit, $\alpha^2-\beta^2 = 1$. Left multiplication by $\sigma$ satisfies ${}^{*}(\sigma)\sigma = e_t$, hence preserves $g$ on the whole algebra; it maps the imaginary span to itself, mixing the two definite triples, and in the isotropic coordinates it is the boost

$$
c_+\longmapsto\lambda c_+, \qquad c_-\longmapsto\lambda^{-1}c_-, \qquad \lambda = \alpha+\beta .
$$

It is not an automorphism of the algebra, because it does not fix $e_t$. The automorphisms and these scalar multiplications together generate a four-dimensional group of isometries of the imaginary span, out of the fifteen dimensions of $O(3,3)$.

**Remark (the Klein quadric).** The split form $D_3$ is also $A_3$, so $\mathfrak{so}(3,3)\cong\mathfrak{sl}(4,\mathbb{R})$ and $SO^{+}(3,3)\cong SL(4,\mathbb{R})/\{\pm I\}$. In this identification the imaginary span is $\Lambda^2\mathbb{R}^4$ with the form induced by the wedge product against a volume element, whose isotropic cone is the Klein quadric $\mathfrak{Q}(3,3)\subset\mathbb{P}^5$, the quadric whose points are the lines of $\mathbb{P}^3$; the two isotropic three-planes $V\tilde\Pi_{\mathrm{id},++},\quad V\tilde\Pi_{\mathrm{id},--}$ are then the self-dual and the anti-self-dual two-forms. The split quadric of the imaginary span is thus the five-dimensional relative of the Kleinian quadric $\mathcal{Q}(g)$ of the projective section, and the diagonal $SO(3)$ of the corollary is the subgroup of $SO(4)$ that fixes a vector of $\mathbb{R}^4$, acting on the self-dual and the anti-self-dual two-forms by the same rotation.

## Comparison with the Neighbouring Systems

The geometry of the split biquaternions is best read against the two geometries it generalises and against the quaternion geometry it doubles.

| Feature | $\mathbb{C}$ | $\mathbb{C}_{\mathrm{spl}}$ | $\mathbb{H}$ | $\mathbb{B}_{\mathrm{spl}}$ |
|---|---|---|---|---|
| Real dimension | $2$ | $2$ | $4$ | $8$ |
| Norm | $A\bar A > 0$ | $c^2 - s^2$ indefinite | $qq^{\natural} > 0$ | $N = R + jI$ split complex |
| Zero divisors | none | two lines | none | two four-dimensional ideals |
| Unit sphere | $S^1$ | two hyperbola branches | $S^3$ | $S^3\times S^3$ |
| Unit sphere compact | yes | no | yes | yes |
| Isometry group of the form | $O(2)$ | $O(1,1)$ | $O(4)$ | $O(4,4)$ |
| Inertia of the ambient form | $(2,0)$ | $(1,1)$ | $(4,0)$ | $(4,4)$ |
| Projective line | $\mathbb{C}P^1=S^2$ | — | $\mathbb{H}P^1 = S^4$ | quotient $S^3$ |

Two features separate the split biquaternion system from both the complex and the quaternion systems. First, the split-biquaternion norm is not real-valued but split complex valued, so it does not define a distance; the metric that $\mathbb{B}_{\mathrm{spl}}$ carries is the Euclidean metric $\lvert\cdot\rvert^2$, and the split-biquaternion norm instead defines the zero divisor cone. Second, the zero divisor cone is not a hypersurface but a union of two linear subspaces; the geometry of the system is therefore affine and incidence-theoretic rather than conformal. Against the split complex system, the split biquaternion system replaces the two-branched hyperbola of norm-one elements by the compact group $S^3\times S^3$: naively passing from $\mathbb{C}_{\mathrm{spl}}$ to $\mathbb{C}_{\mathrm{spl}}\otimes\mathbb{H}$ restores compactness, because the quaternion factor is definite even though the split complex factor is not.

## Summary

The split biquaternion algebra carries two quadratic forms used in this article, the Euclidean form and the Hermitian form, in addition to the split-complex-valued norms of the layer. The Euclidean form $\lvert\tilde Q\rvert^2 = \sum_\mu(q_\mu^2 + (q'_\mu)^2)$ is positive definite of inertia $(8,0)$ and gives the metric of the underlying real vector space. The split-biquaternion norm $\langle\tilde Q\rangle_{\natural} = \tilde Q\tilde{Q}^{\natural}$ is split complex valued, equal to $R + jI$ with $R = \lvert\tilde Q\rvert^2$ and $I = 2\sum_\mu q_\mu q'_\mu$, and multiplicative. Its proper zero set is the origin, while the set on which it is a zero divisor of $\mathbb{C}_{\mathrm{spl}}$ — the zero divisor set — is the union of the two ideals $\mathbb{H}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{H}\tilde\Pi_{\mathrm{id},--}$, each a real four-dimensional subspace, meeting only at the origin; the zero divisors are therefore a union of two ruling subspaces rather than a hypersurface.

The unit sphere $\{\tilde Q : \langle\tilde Q\rangle_{\natural} = e_t\}$ is the product $S^3\times S^3$, a compact six-dimensional group with the product of the round metrics, of volume $4\pi^4$, bi-invariant, with geodesics the products of great circles. Its quotients by the diagonal and by either factor are three-spheres. The Hermitian form $g=\langle\cdot,\cdot\rangle_{*}$, $g(\tilde Q_1,\tilde Q_2) = \mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$, is non-degenerate of inertia $(4,4)$; its projectivised null cone is a Kleinian quadric of dimension six, on which the two zero divisor ideals project to two maximal totally isotropic subspaces; the $\mathbb{C}_{\mathrm{spl}}$-span of two quaternion coordinates is a neutral plane of inertia $(2,2)$ with isometry group $O(2,2)$. The isometry group of $g$ is $O(4,4)$, of dimension twenty-eight, with maximal compact subgroup $O(4)\times O(4)$, and the quadric is the compact dual of the Hermitian symmetric space $SO^{+}(4,4)/(SO(4)\times SO(4))$.

The imaginary span $V = \operatorname{Im}\mathbb{H}\oplus j\operatorname{Im}\mathbb{H}$, the orthogonal complement of the scalar plane $\mathbb{R}e_t\oplus\mathbb{R}je_t$, is the split six-space of the system: $g$ restricts to it with inertia $(3,3)$, positive on the triple $(\vec e_x,\vec e_y,\vec e_z)$ of bivectors and negative on the triple $(j\vec e_x,j\vec e_y,j\vec e_z)$ of vectors of the Clifford algebra $\mathrm{Cl}_{0,3}$, so the isometry group of the restriction is $O(3,3)$, of dimension fifteen, with identity component $SO^{+}(3,3)\cong SL(4,\mathbb{R})/\{\pm I\}$ and maximal compact subgroup $SO(3)\times SO(3)$. The idempotents give a second splitting, $V = V\tilde\Pi_{\mathrm{id},++}\oplus V\tilde\Pi_{\mathrm{id},--}$, into two maximal totally isotropic three-planes that are $g$-dual to one another, on which the restriction is the pairing $2\sum_rc_r^+c_r^-$ of the isotropic coordinates. The automorphisms of the algebra map $V$ to itself and rotate the two isotropic planes independently, with or without exchanging them, and they preserve $g$ exactly when the two rotations agree, so the realised group is $O(3)$, of dimension three, acting by $\operatorname{diag}(R,R)$ and $\operatorname{diag}(R,-R)$ on the two definite triples. None of the nine dimensions of boosts is an automorphism, though one family of them is reached by multiplication by the split complex units, acting as $c_+\mapsto\lambda c_+$, $c_-\mapsto\lambda^{-1}c_-$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{spl}} = \mathbb{C}_{\mathrm{spl}}\otimes_{\mathbb{R}}\mathbb{H}$ | The split biquaternion algebra, real dimension $8$ |
| $e_t = 1, \vec e_x, \vec e_y, \vec e_z$ | Quaternion basis, $\vec e_k^2 = -e_t$ |
| $j$ | Split complex unit, $j^2 = +e_t$, central |
| $Q_\mu = q_\mu + jq'_\mu$ | Split complex coefficients, $q_\mu, q'_\mu\in\mathbb{R}$ |
| $\tilde\Pi_{\mathrm{id},++} = \tfrac{1}{2}(1+ j),\quad \tilde\Pi_{\mathrm{id},--} = \tfrac{1}{2}(1- j)$ | Idempotents, $\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--} = 0$ |
| ${}^{\natural},\ \bar{\cdot},\ {}^{*},\ {}^{\flat}$ | Quaternion, split complex, Hermitian and anti-Hermitian conjugations |
| $\langle\tilde Q\rangle_{\natural} = \tilde Q\tilde{Q}^{\natural} = R + jI$ | Split-Biquaternion norm, split complex valued |
| $R = \lvert\tilde Q\rvert^2 = \sum_\mu(q_\mu^2 + (q'_\mu)^2)$ | Euclidean form, inertia $(8,0)$ |
| $I = 2\sum_\mu q_\mu q'_\mu$ | Split part of the split-biquaternion norm |
| $Z = \mathbb{H}\tilde\Pi_{\mathrm{id},++}\cup\mathbb{H}\tilde\Pi_{\mathrm{id},--}$ | Zero divisor cone, the two ideals |
| $\mathbb{B}_{\Psi}$, $\mathbb{B}_{\Phi}$ | Hermitian and anti-Hermitian subspaces |
| $g(\tilde Q_1,\tilde Q_2) = \langle\tilde Q_1,\tilde Q_2\rangle_{*} = \mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ | Hermitian form, inertia $(4,4)$ |
| $S(\mathbb{B}_{\mathrm{spl}}) = \{\tilde Q : \langle\tilde Q\rangle_{\natural} = e_t\}\cong S^3\times S^3$ | Unit sphere, compact group |
| $d_{S^3}(u,v) = \arccos\mathrm{Sc}(uv^{\natural})$ | Geodesic distance on $S^3$ |
| $\Delta S^3$ | Diagonal subgroup of $S^3\times S^3$ |
| $\mathcal{Q}(g)$ | Hermitian quadric in $\mathbb{P}^7$, Kleinian type $(4,4)$ |
| $\mathbb{C}_{\mathrm{spl}}e_\mu\oplus\mathbb{C}_{\mathrm{spl}}e_\nu$ | Neutral four-plane, inertia $(2,2)$ |
| $O(4,4)$, $SO^{+}(4,4)$, $O(2,2)$ | Isometry groups of $g$ and of the neutral planes |
| $S = \mathbb{R}e_t\oplus\mathbb{R}je_t$ | Scalar plane, inertia $(1,1)$ |
| $V = S^{\perp} = \operatorname{Im}\mathbb{H}\oplus j\operatorname{Im}\mathbb{H}$ | Imaginary span, six-dimensional, split form $(3,3)$; bivectors positive, vectors negative |
| $V = V\tilde\Pi_{\mathrm{id},++}\oplus V\tilde\Pi_{\mathrm{id},--}\cong\Lambda^2\mathbb{R}^4$ | Isotropic splitting of $V$; on it $g = 2\sum_rc_r^+c_r^-$ |
| $O(3,3)$, $SO^{+}(3,3)\cong SL(4,\mathbb{R})/\{\pm I\}$ | Isometry group of the split form on $V$; Klein quadric $\mathfrak{Q}(3,3)$ |
| $\operatorname{diag}(R,R)$, $\operatorname{diag}(R,-R)$ | The isometries of $V$ realised by the automorphisms of the algebra |
| $\exp(\theta j) = \cosh\theta + j\sinh\theta$ | Split complex unit, hyperbolic one-parameter group |


## Further Reading

- Sigurdur Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces* (Academic Press, 1978), for symmetric spaces, their compact duals and the maximal compact subgroups of the orthogonal groups.
- Jacques Faraut and Adam Korányi, *Analysis on Symmetric Cones* (Clarendon Press, 1994), for the geometry of positive cones and the Jordan-theoretic description of the associated symmetric spaces.
- Dirk J. Struik, *Lectures on Classical Differential Geometry* (Dover, 1988), for the classification of ruled quadrics and their two families of rulings.
- Walter Benz, *Classical Geometries in Modern Contexts* (Birkhäuser, 2005), for the incidence geometry of quadrics of arbitrary inertia.
- Barrett O'Neill, *Semi-Riemannian Geometry with Applications to Relativity* (Academic Press, 1983), for the null cone, the totally isotropic subspaces and the classification of forms of inertia $(n,m)$.
- John Stillwell, *Naive Lie Theory* (Springer, 2008), for the product of compact Lie groups and the quotient geometry of $S^3\times S^3$.
- William Fulton and Joe Harris, *Representation Theory: A First Course* (Springer, 1991), for the split orthogonal Lie algebras, their maximal compact subgroups, and the decomposition of the second exterior power of a four-dimensional space into self-dual and anti-self-dual parts.
- J. G. Semple and G. T. Kneebone, *Algebraic Projective Geometry* (Oxford University Press, 1952), for the Klein quadric and the correspondence between its points and the lines of three-dimensional projective space.
