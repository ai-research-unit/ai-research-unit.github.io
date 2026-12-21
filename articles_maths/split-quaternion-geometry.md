
# __Split-Quaternion Geometry__

## Introduction

This article describes the geometry carried by the split-quaternion algebra. It separates the two quadratic forms of the system, the inertia-$(2,2)$ form on the algebra and its restriction of inertia $(2,1)$ to the vector subspace, and describes the geometry each determines: the null quadric with its ruling, and the hyperboloids and the Lorentzian geometry of the vector subspace. It records the isometry groups and the homogeneous descriptions, and compares the situation with the neighbouring systems. The skeleton follows the sibling articles *Quaternion Geometry* and *Split-Biquaternion Geometry*, named only; no result of theirs is used, and the definite case of the first and the inertia-$(4,2)$ case of the second share nothing beyond the shape.

The split-quaternion algebra, its vector subspace $V$, its split-quaternion norm $\langle\cdot\rangle_{\natural}$ and its idempotents are assumed from *Split-Quaternion Algebra*; the inertia of the restricted form and the isotropy are assumed from *Split-Quaternion Norm and Invertibility*, the null cone and its two families of maximal isotropic subspaces from *Split-Quaternion Zero Divisors*, the adjoint action and the Lorentz group from *Split-Quaternion Rotations and the Lorentz Group*, and the hyperbolic-plane model on the split-quaternions from *Split-Quaternions and Hyperbolic Geometry*, which owns the model. The Lorentzian and pseudo-Riemannian geometry of Part II is that of *Pseudo-Riemannian and Lorentzian Geometry*, the hyperboloid model and the hyperbolic isometries are those of *Hyperbolic Geometry* and *Hyperbolic Rotations*, and the projective geometry of the quadric is that of *Projective Geometry*. Nothing physical is invoked.

## The Two Quadratic Forms and the Geometry Each Determines

**Definition.** The two quadratic forms of the system are

$$
N : \mathbb{H}_{\mathrm{spl}} \to \mathbb{R}, \quad \langle\tilde q\rangle_{\natural} = q_t^2 + q_x^2 - q_y^2 - q_z^2,
$$

of inertia $(2,2)$ on the four-dimensional algebra, and its restriction

$$
N|_{V} : V \to \mathbb{R}, \quad \langle q_x \vec e_x + q_y \vec e_y + q_z \vec e_z\rangle_{\natural} = q_x^2 - q_y^2 - q_z^2,
$$

of inertia $(2,1)$ on the three-dimensional vector subspace. The two associated geometries are the **projective geometry** of the quadric $N = 0$ in $\mathbb{P}^3$, on the algebra, and the **Lorentzian geometry** of the vector subspace with the form of inertia $(2,1)$.

**Theorem (The Two Geometries Are Related by Restriction and by the Ruling).** The vector subspace is the $-1$ eigenspace of the conjugation inside the algebra, and the restriction of $\langle\cdot,\cdot\rangle_{\natural}$ to it is the form of the Lorentzian geometry. The null cone of the restriction is the intersection of the null cone of $\langle\cdot,\cdot\rangle_{\natural}$ with $V$, and the two families of maximal isotropic subspaces of the algebra meet $V$ in the isotropic lines and planes of the restricted form.

**Proof.** The identification of $V$ with the $-1$ eigenspace of the conjugation is (*Split-Quaternion Algebra*, §*The Two Eigenspaces*), and the restriction of the form to $V$ is computed in *Split-Quaternion Norm and Invertibility*, §*The Split-Quaternion Norm*. The statements about the cones and the isotropic subspaces are the definitions of *Split-Quaternion Norm and Invertibility*, §*Isotropy*, and *Split-Quaternion Zero Divisors*, §*The Two Families*.

The two geometries are genuinely different, and the geometry of the algebra is not the geometry of the vector subspace. The form on the algebra has four variables and produces a surface in projective three-space; the form on the vector subspace has three variables and produces the geometry of three-dimensional Lorentzian space. The algebra structure relates them: conjugation is the involution whose $-1$ eigenspace is $V$, and the algebra automorphisms preserve the split-quaternion norm and act on the vector subspace as the isometries of the restricted form; they form the three-dimensional group $\mathrm{PGL}_2(\mathbb{R}) \cong \mathrm{SO}(2,1)$, a subgroup of the six-dimensional isometry group $\mathrm{O}(2,2)$ of the full form, not the whole of it.

## The Null Quadric and the Ruling

**Definition.** The **null quadric** of the algebra is the real projective quadric

$$
\mathcal{Q} = \{[\tilde q] \in \mathbb{P}^3 : \langle\tilde q\rangle_{\natural} = 0\} = \{[\tilde q] : \tilde q \neq 0, \ \langle\tilde q\rangle_{\natural} = 0\},
$$

that is, the set of isotropic lines of the form.

**Theorem (The Quadric Is Doubly Ruled).** The quadric $\mathcal{Q}$ is a smooth surface, and it is the union of the projective lines of the two families of maximal isotropic planes of (*Split-Quaternion Zero Divisors*, §*The Two Families*):

$$
\boxed{\;
\mathcal{Q} = \bigcup_{P \in \mathcal{K}} \mathbb{P}(P) = \bigcup_{P \in \mathcal{R}} \mathbb{P}(P)
\;},
$$

where $\mathbb{P}(P)$ denotes the projective line of the plane $P$. Every point of $\mathcal{Q}$ lies in exactly one plane of each family; the two families are each parametrised by a projective line and are exchanged by the anti-automorphism $\tau$.

**Proof.** An isotropic line lies in a maximal totally isotropic plane by *Split-Quaternion Zero Divisors*, §*The Two Families*, and in exactly one plane of each family by the corollary of the theorem on the two families there. Each $\mathbb{P}(P)$ is a projective line contained in $\mathcal{Q}$, since $P$ is totally isotropic; and the union of these lines is $\mathcal{Q}$, because every isotropic line lies in some plane of the family.

**Corollary (The Quadric Is a Torus).** The quadric $\mathcal{Q}$ is homeomorphic to a two-dimensional torus: $\mathcal{Q} \cong S^1 \times S^1$.

**Proof.** Send a point of $\mathcal{Q}$ to the pair consisting of the plane of the first family containing it, which is a point of the projective line parametrising that family, and its position inside that plane, which is a point of $\mathbb{P}(P) \cong \mathbb{P}^1$. The theorem shows that the map is a bijection; each parametrising projective line is a circle over the reals, so the product is a torus.

**Corollary (The Ruling in Coordinates).** In the angular coordinates of *Split-Quaternion Norm and Invertibility*, §*Isotropy*, a point of $\mathcal{Q}$ is the line of $(\cos\alpha, \sin\alpha, \cos\beta, \sin\beta)$, and the ruling is described by the two combinations $\alpha+\beta$ and $\alpha-\beta$: one family of planes is the family of loci of constant $\alpha+\beta$, and the other the family of loci of constant $\alpha-\beta$. The identification $(\alpha,\beta) \sim (\alpha+\pi,\beta+\pi)$ leaves both combinations of angles unchanged, so the two combinations are coordinates on the torus of lines, and the two rulings are its two families of circles.

The quadric is the projective image of the ruling by maximal isotropic planes, and it is the natural projective object of the system: a smooth quadric surface with the two rulings, on which the algebra's structure group acts.

**Theorem (The Group Action on the Quadric).** The group of invertibles acts on $\mathcal{Q}$ by conjugation, and the action descends to an action of $\mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1)$, of dimension three, on the torus $\mathcal{Q}$; the kernel of the action is the centre $\mathbb{R}^{\times}$ of the group of invertibles.

**Proof.** Conjugation by an invertible element is an algebra automorphism and preserves $\langle\cdot\rangle_{\natural}$, so it maps isotropic lines to isotropic lines; this gives the action of ${\mathbb{H}_{\mathrm{spl}}}^{\times}$ on $\mathcal{Q}$. The kernel of the action on the projective space is the set of invertibles acting trivially on all lines of $\mathbb{H}_{\mathrm{spl}}$, which is the centre $\mathbb{R}^{\times}$; the quotient is $\mathrm{PGL}_2(\mathbb{R})$ by the corollary of *Split-Quaternion Rotations and the Lorentz Group*, §*The Adjoint Action on the Vector Subspace*.

## The Unit Hyperboloids and Their Metrics

The level sets of the two forms carry metrics of opposite character.

**Theorem (The Level Set in the Algebra).** The set

$$
U = \{\tilde q \in \mathbb{H}_{\mathrm{spl}} : \langle\tilde q\rangle_{\natural} = 1\}
$$

is a connected smooth three-dimensional submanifold of $\mathbb{R}^4$, equal as a set to the norm-one group $\mathrm{SL}_2(\mathbb{R})$. The polar form $\langle\cdot,\cdot\rangle$ restricts to a pseudo-Riemannian metric of inertia $(2,1)$ on it, and the metric is bi-invariant under left and right translations, so that $U$ is a three-dimensional Lorentzian group manifold.

**Proof.** The set is the level set of a regular value of $\langle\cdot\rangle_{\natural}$, since the gradient $2\tilde q$ does not vanish on it, so it is a smooth three-dimensional submanifold; it is connected because $\{N>0\}$ is connected by *Split-Quaternion Norm and Invertibility*, §*The Group of Invertibles*, and the map $\tilde q \mapsto \tilde q/\sqrt{\langle\tilde q\rangle_{\natural}}$ is a retraction of $\{N>0\}$ onto it. The identification with the norm-one group is the same section. At the identity the tangent space is $V$, on which $\langle\cdot\rangle$ has inertia $(2,1)$; left translations carry this form to a metric on all of $U$, and the form is invariant under left and right translations because $\langle\cdot,\cdot\rangle$ is associative.

The quadric $U$ in $\mathbb{R}^{2,2}$ is the three-dimensional Lorentzian space form of inertia $(2,1)$, the analogue for this inertia of the de Sitter and anti-de Sitter quadrics; the Part II treatment of the space forms is in *Pseudo-Riemannian and Lorentzian Geometry*.

**Theorem (The Level Sets in the Vector Subspace).** In the vector subspace, the level sets of the restricted form are as follows.

1. The set $\{v \in V : \langle v\rangle_{\natural} = 1\}$ is a hyperboloid of two sheets. The induced form $\langle\cdot,\cdot\rangle$ is definite on each sheet; hence $-B$ is a Riemannian metric of constant curvature $-1$, and each sheet is a copy of the hyperbolic plane, on which $\mathrm{SO}^{+}(2,1)$ acts transitively with stabiliser $SO(2)$.
2. The set $\{v \in V : \langle v\rangle_{\natural} = -1\}$ is a one-sheeted hyperboloid, connected. The induced form $\langle\cdot,\cdot\rangle$ is indefinite of inertia $(1,1)$ on it, and it is a Lorentzian surface, on which $\mathrm{SO}^{+}(2,1)$ acts transitively with stabiliser the one-parameter hyperbolic subgroup.
3. The set $\{v \in V : \langle v\rangle_{\natural} = 0\}$ is the null cone, a singular cone on the circle of isotropic lines.

**Proof.** *Induced metric.* At $v = \vec e_x$ the tangent space to the level set $\{N=1\}$ is $v^{\perp} = \operatorname{span}\{\vec e_y,\vec e_z\}$, on which $B$ is negative definite; the group acts transitively on the level set by *Split-Quaternion Rotations and the Lorentz Group*, §*The Trichotomy of Timelike, Lightlike and Spacelike Elements*, so definiteness holds everywhere and the metric is Riemannian up to sign. At $v = \vec e_y$ the tangent space to the level set $\{N=-1\}$ is $v^{\perp} = \operatorname{span}\{\vec e_x,\vec e_z\}$, on which $B = q_x^2 - q_z^2$ is indefinite of inertia $(1,1)$, and transitivity again carries the statement everywhere. The curvature and the identification of each sheet with the hyperbolic plane are the hyperboloid model of *Hyperbolic Geometry*; the model built on the split-quaternions is *Split-Quaternions and Hyperbolic Geometry*. *Singularity of the cone.* The gradient of the restricted form vanishes at the origin, and the cone is a cone on its link, which is the circle of isotropic lines. The stabilisers are those computed in *Split-Quaternion Rotations and the Lorentz Group*, §*The Trichotomy of Timelike, Lightlike and Spacelike Elements*.

**Corollary (The Three Geometries of the Level Sets).** The level sets of the two forms give three geometries of different character: the Riemannian hyperbolic plane on each sheet of the timelike hyperboloid, the Lorentzian geometry of the one-sheeted hyperboloid and of the four-dimensional unit hyperboloid, and the degenerate null-cone geometry of the null level set. All three are acted on by the same group $\mathrm{SO}^{+}(2,1)$ in the vector subspace, and by the norm-one group in the algebra.

## The Isometry Group and the Homogeneous Description

**Theorem (The Isometry Groups).** The isometry group of the restricted form is $O(2,1)$, whose identity component is $\mathrm{SO}^{+}(2,1) \cong \mathrm{PSL}_2(\mathbb{R})$; the isometry group of the full form is $O(2,2)$, of dimension six. The algebra automorphisms form the subgroup $\mathrm{PGL}_2(\mathbb{R}) \cong SO(2,1)$, which is strictly smaller than the isometry group of the full form.

**Proof.** The orthogonal groups of the two forms are described in *Isometries and Orthogonal Transformations*, and the identification of the identity component of the first with $\mathrm{PSL}_2(\mathbb{R})$ is the double cover of *Split-Quaternion Rotations and the Lorentz Group*, §*The Double Cover of $\mathrm{SO}^{+}(2,1)$*. The automorphism group is $\mathrm{PGL}_2(\mathbb{R})$ by *Split-Quaternion Automorphisms and Derivations*, and it acts on the algebra preserving $\langle\cdot\rangle_{\natural}$, hence is a subgroup of $O(2,2)$; it is not all of it, since $\dim O(2,2) = 6$ and $\dim PGL_2(\mathbb{R}) = 3$.

**Theorem (The Homogeneous Descriptions).** The level sets are homogeneous spaces of the isometry group:

$$
\boxed{\;
\{N = 1\} \subset V \ \cong\ \mathrm{SO}^{+}(2,1)/SO(2)
\;},
$$

each sheet being one connected component of the coset space; and

$$
\{N = -1\} \subset V \ \cong\ \mathrm{SO}^{+}(2,1)/SO(1,1),
$$

and the nappes of the null cone are orbits with stabiliser the one-parameter unipotent group of null transvections of *Split-Quaternion Rotations and the Lorentz Group*, §*The Trichotomy of Timelike, Lightlike and Spacelike Elements*.

**Proof.** Transitivity on each level set and the computation of the stabilisers are that section, and the orbit–stabiliser theorem gives the display.

**Corollary (The Decomposition of the Vector Subspace).** The vector subspace decomposes into the orbits

$$
\boxed{\;
V = \{0\} \ \sqcup\ \{N = 1\} \ \sqcup\ \{N = -1\} \ \sqcup\ \{N = 0, v \neq 0\}
\;},
$$

and the last term is the union of the two nappes of the cone. The trichotomy of timelike, lightlike and spacelike elements is the orbit decomposition of the Lorentzian geometry.

## The Lorentzian Geometry of the Vector Subspace

The geometry of $V$ is three-dimensional Lorentzian geometry, and its features are those of Part II.

**Theorem (The Causal Structure and the Hyperbolic Geometry).** The form $\langle\cdot,\cdot\rangle_{\natural}$ on $V$ is indefinite and isotropic, so the vector subspace carries the full causal trichotomy: every nonzero vector is timelike ($N > 0$), lightlike ($N = 0$) or spacelike ($N < 0$), and the lightlike vectors form a cone, which the quaternion case does not have. The hyperboloid model of the hyperbolic plane is the sheet $N = 1$, with the metric $-B$; the isometry group of that metric is $\mathrm{PSL}_2(\mathbb{R})$, acting by the adjoint action, and the geodesics of the model are the intersections of the sheet with the planes through the origin.

**Proof.** The causal trichotomy is the orbit decomposition above; the metric and curvature on the sheet are the theorem on the level sets; the geodesics of a hyperboloid model are the orthogonal intersections with central planes, as treated in *Hyperbolic Geometry*, and the group action is the double cover.

**Corollary (The Lorentzian Surfaces).** The one-sheeted hyperboloid $N = -1$ and the nappes of the null cone carry the Lorentzian and degenerate geometries of three-dimensional Lorentzian space, with the causality relations inherited from $V$; the intersections of the hyperboloids with the central planes through the origin are the geodesics, timelike, lightlike or spacelike according to the type of the plane.

**Proof.** The induced metrics are those computed above; the geodesic statement is the standard reduction to central planes, as in *Pseudo-Riemannian and Lorentzian Geometry*.

## The Incidence Geometry of the Ruling

The two families of maximal isotropic planes give the quadric an incidence structure, and it is the projective geometry of the product $\mathbb{P}^1\times\mathbb{P}^1$.

**Theorem (The Incidence of the Two Families).** Every plane of one family meets every plane of the other family in a line of $\mathbb{H}_{\mathrm{spl}}$, whose projectivisation is exactly one point of the quadric, and the resulting map

$$
\mathcal{K} \times \mathcal{R} \longrightarrow Q, \qquad (P, P') \longmapsto \mathbb{P}(P \cap P'),
$$

is a bijection. Two distinct planes of the same family meet only in the origin, so no two lines of the same family meet in $Q$; two lines of different families meet in exactly one point.

**Proof.** The intersection of a plane of each family is a line, by *Split-Quaternion Zero Divisors*, §*The Two Families*, and its projectivisation is a single point of $Q$. For the bijectivity, a point of $Q$ determines the plane of each family containing it, and the two planes determine the point back; two distinct planes of the same family meet only in the origin by the same section.

**Corollary (The Action on the Ruling).** The inner automorphisms of the algebra, that is the action of $\mathrm{PSL}_2(\mathbb{R})$, preserve each of the two families and act on each by Möbius transformations of the parameter $\mathbb{P}^1$; the anti-automorphism $\tau$ exchanges the two families. The group therefore acts on $Q$ diagonally, on each factor by a Möbius transformation.

**Proof.** For an invertible element $g$, conjugation is an algebra automorphism, so it carries a maximal isotropic plane to a maximal isotropic plane; it maps left ideals to left ideals and right ideals to right ideals, hence preserves each family, and it acts on the projective line parametrising a family by a projective transformation, which is the Möbius action. The anti-automorphism $\tau$ exchanges the families by *Split-Quaternion Zero Divisors*, §*The Two Families*.

## The Geometry of the Distinguished Subspaces

Every distinguished subspace of the algebra inherits a form, and the inherited form determines a geometry of lower dimension.

| Subspace | Inherited form | Geometry |
|---|---|---|
| $S = \mathbb{R}\cdot 1$ | $q_t^2$ | definite; the unit level set is $\{\pm 1\}$ |
| $V$ | $q_x^2 - q_y^2 - q_z^2$, inertia $(2,1)$ | the Lorentzian geometry of the vector subspace |
| $\mathbb{R}[\vec e_x] = \operatorname{span}\{1,\vec e_x\}$ | $q_t^2 + q_x^2$ | definite; a copy of the complex plane as a metric plane |
| $\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1,\vec e_y\}$ | $q_t^2 - q_y^2$, inertia $(1,1)$ | two null lines, $\mathbb{R}(1\pm \vec e_y)$; the unit hyperbola $q_t^2 - q_y^2 = 1$ |
| $\mathbb{C}_{\mathrm{spl},3} = \operatorname{span}\{1,\vec e_z\}$ | $q_t^2 - q_z^2$, inertia $(1,1)$ | two null lines, $\mathbb{R}(1\pm \vec e_z)$ |
| $\mathbb{H}_{\mathrm{spl}}\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$, $\tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}\mathbb{H}_{\mathrm{spl}}$ | identically zero | isotropic planes, ruling the quadric |

**Theorem (The Two-Dimensional Geometries).** On each split-complex subalgebra the inherited form has inertia $(1,1)$; the null lines are the lines $\mathbb{R}(1\pm \vec e_y)$ and $\mathbb{R}(1\pm \vec e_z)$, and they are the two isotropic lines of the subalgebra. The isometry group of the subalgebra form is the group $O(1,1)$ of hyperbolic rotations, acting on the hyperbola $q_t^2 - q_y^2 = 1$ with two orbits, the two branches; the distance on a branch is the logarithm of the ratio of the two coordinates in the null basis. The subalgebra $\mathbb{R}[\vec e_x]$ is definite, its form is positive definite, and its geometry is Euclidean; its unit circle is the compact group $SO(2)$ of the elliptic subgroup of *Split-Quaternion Rotations and the Lorentz Group*, §*Elliptic and Hyperbolic One-Parameter Subgroups*.

**Proof.** The forms are read from the split-quaternion norm on the corresponding coordinates. In the null basis $n_{\pm} = \tfrac12(1 \pm \vec e_y)$ of the split-complex subalgebra the form $q_t^2 - q_y^2$ becomes a product, $\langle p n_+ + q n_-\rangle_{\natural} = pq$, so the null lines are the coordinate axes and the hyperbola is $pq = 1$; hyperbolic rotations are the maps $(p,q)\mapsto(\lambda p, \lambda^{-1} q)$, and the invariant distance is $\log(\lambda)$. The definite case is the standard Euclidean geometry of the plane.

## Comparison with the Neighbouring Systems

| | $\mathbb{H}$ | $\mathbb{H}_{\mathrm{spl}}$ |
|---|---|---|
| form on the algebra | definite, inertia $(4,0)$ | indefinite, inertia $(2,2)$ |
| null quadric | empty | a torus, doubly ruled |
| form on the vector part | definite, inertia $(3,0)$ | indefinite, inertia $(2,1)$, isotropic |
| level set of norm one | the sphere $S^3$, compact | the quadric $U \cong \mathrm{SL}_2(\mathbb{R})$, a Lorentzian three-manifold |
| level sets in the vector part | the sphere $S^2$ | two hyperbolic planes and a one-sheeted hyperboloid |
| causality | none | the full trichotomy |
| isometry group of the vector form | $O(3)$ | $O(2,1)$, with identity component $\mathrm{PSL}_2(\mathbb{R})$ |

The quaternion column is the definite geometry of *Quaternion Geometry*, in which the unit sphere is compact and there is no cone. The single cause of every difference is the sign pattern of the form. The eight-dimensional relative $\mathbb{B}_{\mathrm{spl}}$ of the notation table is a later system of Part V, treated under Split-Biquaternions, and nothing of it is used here; the geometry of the present system is the three-dimensional Lorentzian geometry of the vector subspace together with the ruled quadric of the algebra, and the eight-dimensional system carries a different geometry.

## Summary

The split-quaternion system carries two quadratic forms: the form $\langle\cdot,\cdot\rangle_{\natural}$ of inertia $(2,2)$ on the four-dimensional algebra, and its restriction of inertia $(2,1)$ to the three-dimensional vector subspace. The first determines the projective null quadric $\mathcal{Q}$, a smooth doubly ruled surface homeomorphic to a torus, whose two rulings are the families of maximal isotropic planes; the group of invertibles acts on it through $\mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1)$. The set $\{N=1\}$ in the algebra is the connected Lorentzian three-manifold $U \cong \mathrm{SL}_2(\mathbb{R})$ with a bi-invariant metric of inertia $(2,1)$.

The second form determines the Lorentzian geometry of the vector subspace. The level set $\langle\cdot,\cdot\rangle_{\natural}=1$ is a two-sheeted hyperboloid, each sheet a copy of the hyperbolic plane with the metric $-B$ and the group $\mathrm{SO}^{+}(2,1)$ acting transitively with stabiliser $SO(2)$; the level set $\langle\cdot\rangle_{\natural}=-1$ is a connected one-sheeted hyperboloid with an induced Lorentzian metric; and the level set $\langle\cdot\rangle_{\natural}=0$ is the null cone, a singular cone on the circle of isotropic lines. The nonzero vectors split into the timelike, lightlike and spacelike classes, so the full causal trichotomy is present, unlike in the quaternion case, where the form is definite and only the sphere occurs. The isometry group of the restricted form is $O(2,1)$ with identity component $\mathrm{PSL}_2(\mathbb{R})$, and the algebra automorphisms form the smaller group $\mathrm{PGL}_2(\mathbb{R}) \cong SO(2,1)$ inside the six-dimensional isometry group $O(2,2)$ of the full form. The eight-dimensional relative is a later system of Part V, named only.

## Summary of Notation

| Symbol | Meaning | Article |
|---|---|---|
| $\langle\tilde q\rangle_{\natural} = q_t^2+q_x^2-q_y^2-q_z^2$ | the form of inertia $(2,2)$ on the algebra | *Split-Quaternion Algebra* |
| $N|_{V} = q_x^2-q_y^2-q_z^2$ | the restricted form of inertia $(2,1)$ | *Split-Quaternion Algebra* |
| $\mathcal{Q} \subset \mathbb{P}^3$ | the projective null quadric, the set of isotropic lines | this article |
| $\mathcal{K}$, $\mathcal{R}$ | the two families of maximal isotropic planes | *Split-Quaternion Zero Divisors* |
| $\mathcal{Q} \cong S^1 \times S^1$ | the quadric as a torus, with its rulings | this article |
| $U = \{N=1\} \cong \mathrm{SL}_2(\mathbb{R})$ | the unit quadric in the algebra, a Lorentzian three-manifold | this article |
| $\{N=1\}$, $\{N=-1\}$, $\{N=0\}$ in $V$ | the two-sheeted hyperboloid, the one-sheeted hyperboloid, the null cone | this article |
| $-B$ on a sheet | the hyperbolic metric of curvature $-1$ | this article |
| $O(2,1)$, $\mathrm{SO}^{+}(2,1) \cong \mathrm{PSL}_2(\mathbb{R})$ | the isometry group of the restricted form | *Split-Quaternion Rotations and the Lorentz Group* |
| $O(2,2)$ | the isometry group of the full form | this article |
| $\mathrm{PGL}_2(\mathbb{R}) \cong SO(2,1)$ | the algebra automorphism group | *Split-Quaternion Automorphisms and Derivations* |
| timelike, lightlike, spacelike | the causal trichotomy in $V$ | *Split-Quaternion Rotations and the Lorentz Group* |

## Further Reading

- Barrett O'Neill, *Semi-Riemannian Geometry with Applications to Relativity* (Academic Press, 1983), for the causal structure of Lorentzian space, the hyperboloids and their induced metrics.
- John G. Ratcliffe, *Foundations of Hyperbolic Manifolds* (Springer, 2006), for the hyperboloid model, its geodesics and the classification of isometries.
- Igor R. Shafarevich, *Basic Algebraic Geometry 1* (Springer, 2013), for quadric surfaces, their rulings and their projective geometry.
- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the orthogonal groups of the low-dimensional indefinite forms and their spin covers.
