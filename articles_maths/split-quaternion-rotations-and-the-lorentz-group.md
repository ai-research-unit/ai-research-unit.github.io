
# __Split-Quaternion Rotations and the Lorentz Group__

## Introduction

This article studies the action of the unit split-quaternions on the vector subspace. It identifies the groups of invertibles, computes the adjoint action, proves the double cover $\mathrm{SL}_2(\mathbb{R}) \to \mathrm{SO}^{+}(2,1)$ of the Lorentz group of inertia $(2,1)$, describes the elliptic and hyperbolic one-parameter subgroups, and classifies the elements of the vector subspace as timelike, lightlike or spacelike according to their orbits.

The split-quaternion algebra, its vector subspace $V$, its split-quaternion norm $\langle\cdot\rangle_{\natural}$, its conjugation and its idempotents are assumed from *Split-Quaternion Algebra*; the group of invertibles, the norm-one group and the inertia of the restricted form are assumed from *Split-Quaternion Norm and Invertibility*. The Lorentz groups and the orthogonal groups are those of *The Orthogonal Lie Algebra* and *Isometries and Orthogonal Transformations*; the hyperbolic plane that the sheets carry is the subject of *Split-Quaternions and Hyperbolic Geometry*, to which the last step of this article points. Nothing physical is invoked.

## The Unit Split-Quaternions

**Definition.** The **norm-one group** of the algebra is

$$
\mathrm{U} = \{\tilde q \in \mathbb{H}_{\mathrm{spl}} : \langle\tilde q\rangle_{\natural} = 1\},
$$

and the set of elements of norm $\pm 1$ is

$$
\mathrm{U}^{\pm} = \{\tilde q \in \mathbb{H}_{\mathrm{spl}} : \langle\tilde q\rangle_{\natural} = \pm 1\} = \mathrm{SL}_2^{\pm}(\mathbb{R}).
$$

Both are groups under multiplication, and $\mathrm{U}$ is a subgroup of $\mathrm{U}^{\pm}$.

**Theorem (The Two Components).** The group $\mathrm{U}$ is isomorphic to $\mathrm{SL}_2(\mathbb{R})$ and is connected; the group $\mathrm{U}^{\pm}$ has exactly two connected components,

$$
\boxed{\;
\mathrm{U} = \mathrm{SL}_2(\mathbb{R}) \quad \text{and} \quad \{\tilde q : \langle\tilde q\rangle_{\natural} = -1\} = \mathrm{SL}_2^{-}(\mathbb{R})
\;},
$$

and the two components are interchanged by multiplication by $\vec e_y$. The full group of invertibles is

$$
{\mathbb{H}_{\mathrm{spl}}}^{\times} = \{N \neq 0\},
$$

its centre is $\mathbb{R}^{\times}$, and it has the two components $\{N > 0\}$ and $\{N < 0\}$.

**Proof.** The identification $\mathrm{U} \cong \mathrm{SL}_2(\mathbb{R})$ and the description of the group of invertibles are (*Split-Quaternion Norm and Invertibility*, §*The Group of Invertibles*), where the connectedness of the norm-one group and the splitting of the units into the two components $\{N>0\}$, $\{N<0\}$ are recorded. The element $\vec e_y$ has $\langle \vec e_y\rangle_{\natural} = -1$ and $\vec e_y^{-1} = \vec e_y$, so multiplication by $\vec e_y$ exchanges the two split-quaternion norm levels; it therefore identifies the two components of $\mathrm{U}^{\pm}$, and since $\mathrm{U}$ is connected, $\mathrm{U}^{\pm}$ has exactly two components. The centre is $\mathbb{R}$ by (*Split-Quaternion Algebra*, §*The Centre and Simplicity*), so the central units are the nonzero scalars.

**Remark (Two readings of "the unit split-quaternions").** The norm-one group $\mathrm{U}$ is connected and has no two-component structure; the two components appear for the group $\mathrm{U}^{\pm}$ of elements of norm $\pm 1$. Both readings occur in the literature, and this article keeps them apart: the double cover below is a statement about $\mathrm{U} = \mathrm{SL}_2(\mathbb{R})$, and the second component of $\mathrm{U}^{\pm}$ is reached by $\vec e_y$ and acts by isometries reversing the time direction.

## The Adjoint Action on the Vector Subspace

For an invertible element $\tilde u$ define the conjugation map

$$
\mathrm{Ad}(\tilde u) : V \to V, \qquad \mathrm{Ad}(\tilde u)\vec q = \tilde u \vec q \tilde u^{-1}.
$$

**Theorem (The Adjoint Representation).** For every invertible $\tilde u$, the map $\mathrm{Ad}(\tilde u)$ is a real-linear automorphism of $V$ preserving the form $\langle\cdot\rangle_{\natural}$; the assignment $\tilde u \mapsto \mathrm{Ad}(\tilde u)$ is a group homomorphism

$$
\mathrm{Ad} : {\mathbb{H}_{\mathrm{spl}}}^{\times} \longrightarrow O(V, N) \cong O(2,1),
$$

whose kernel is the centre $\mathbb{R}^{\times}$ and whose image lies in $SO(2,1)$. On the norm-one group the restriction

$$
\boxed{\;
\mathrm{Ad} : \mathrm{U} \cong \mathrm{SL}_2(\mathbb{R}) \longrightarrow \mathrm{SO}^{+}(2,1)
\;}
$$

has kernel $\{\pm 1\}$.

**Proof.** *The maps land in $V$.* Conjugation by $\tilde u$ is an algebra automorphism, and it commutes with the conjugation, since $\overline{\tilde u\vec q\tilde u^{-1}} = \tilde u^{\natural}\,\vec q^{\natural}\,(\tilde u^{\natural})^{-1}$ and $\overline{\tilde u^{-1}} = (\tilde u^{\natural})^{-1}$. The vector subspace is the $-1$ eigenspace of the conjugation by (*Split-Quaternion Algebra*, §*The Two Eigenspaces*), so it is mapped to itself. *The form is preserved.* $\langle \tilde u\vec q\tilde u^{-1}\rangle_{\natural} = \langle\tilde u\rangle_{\natural}\langle\vec q\rangle_{\natural}\langle\tilde u\rangle_{\natural}^{-1} = \langle\vec q\rangle_{\natural}$ by multiplicativity, since $\langle\cdot\rangle_{\natural}$ is real and nonzero on an invertible element. Hence $\mathrm{Ad}(\tilde u) \in O(V,N)$. *Kernel.* If $\mathrm{Ad}(\tilde u) = \mathrm{id}$ then $\tilde u$ commutes with every element of $V$; since $1$ and $V$ generate the algebra, $\tilde u$ is central, so $\tilde u \in \mathbb{R}^{\times}$. Conversely every nonzero scalar is in the kernel. *Determinant.* The map $\det\circ\,\mathrm{Ad} : {\mathbb{H}_{\mathrm{spl}}}^{\times} \to \{\pm 1\}$ is a continuous homomorphism. Its domain has the two components $\{N>0\}$ and $\{N<0\}$; the first is connected, so $\det\mathrm{Ad} \equiv 1$ there. On the second component, the computation of (*Split-Quaternion Algebra*, §*The Multiplication Table*) gives $\vec e_y \vec e_x \vec e_y = -\vec e_x$, $\vec e_y \vec e_y \vec e_y = \vec e_y$, $\vec e_y \vec e_z \vec e_y = -\vec e_z$, so $\mathrm{Ad}(\vec e_y) = \operatorname{diag}(-1,1,-1)$ in the basis $\vec e_x,\vec e_y,\vec e_z$ and $\det\mathrm{Ad}(\vec e_y) = +1$. Hence $\det\mathrm{Ad} \equiv 1$ and the image lies in $SO(2,1)$. *The restricted kernel.* The kernel on $\mathrm{U}$ is the centre intersected with $\{N=1\}$, that is $\{\pm 1\}$.

**Corollary (The Image of the Group of Invertibles).** The image of the full group of invertibles is

$$
\boxed{\;
\mathrm{Ad}({\mathbb{H}_{\mathrm{spl}}}^{\times}) = SO(2,1) \cong PGL_2(\mathbb{R})
\;},
$$

and the image of the norm-one group is $\mathrm{Ad}(\mathrm{U}) = SO^{+}(2,1)$, the identity component.

**Proof.** The image of ${\mathbb{H}_{\mathrm{spl}}}^{\times}$ is a subgroup of $SO(2,1)$ containing the image of the connected group $\mathrm{U}$, which is connected and contains the identity, so the image contains the identity component; the domain has exactly two components and the image lies in $SO(2,1)$, which has two components, so the image is all of $SO(2,1)$. The second statement is proved below, where $\mathrm{Ad}(\mathrm{U})$ is identified with $\mathrm{SO}^{+}(2,1)$ through the double cover.

## The Multiplication Operators

The adjoint action is not the only way an element acts on the algebra: left and right multiplication also realise it as operators on itself.

**Definition.** For $\tilde q \in \mathbb{H}_{\mathrm{spl}}$ the **left multiplication operator** and the **right multiplication operator** are

$$
L_{\tilde q} : \tilde q_2 \mapsto \tilde q \tilde q_2, \qquad R_{\tilde q} : \tilde q_2 \mapsto \tilde q_2\tilde q .
$$

Both are $\mathbb{R}$-linear endomorphisms of the four-dimensional space, and the assignments $\tilde q \mapsto L_{\tilde q}$, $\tilde q \mapsto R_{\tilde q}$ are $\mathbb{R}$-algebra (anti-)homomorphisms into $\operatorname{End}_{\mathbb{R}}(\mathbb{H}_{\mathrm{spl}})$; the first is the **left regular representation**. Multiplication differs from the adjoint action in kind: it is not an algebra automorphism, since it does not carry $1$ to $1$, whereas the adjoint action fixes the scalar line pointwise.

**Proposition.** Both $L_{\tilde q}$ and $R_{\tilde q}$ have trace $4\operatorname{Sc}(\tilde q) = 4q_t$ and determinant $\langle\tilde q\rangle_{\natural}^2$, and $L_{\tilde q}$ is invertible if and only if $\tilde q$ is invertible.

**Proof.** Under the identification of the algebra with $M_2(\mathbb{R})$ — a statement about the algebra, not about a representation — left multiplication by $\tilde q$ on the four-dimensional space becomes, on $M_2(\mathbb{R})\cong\mathbb{R}^4$, left multiplication by the matrix of $\tilde q$, whose eigenvalues are the two eigenvalues of $\tilde q$, each with multiplicity two. Those two eigenvalues are the roots of the characteristic polynomial $\lambda^2-2\operatorname{Sc}(\tilde q)\lambda+\langle\tilde q\rangle_{\natural}$ (*Split-Quaternion Spectral Theory*), whose sum is $2q_t$ and whose product is $\langle\tilde q\rangle_{\natural}$. Hence $\operatorname{tr}L_{\tilde q} = 2\cdot 2q_t = 4q_t$ and $\det L_{\tilde q} = \langle\tilde q\rangle_{\natural}^2$. Right multiplication $R_{\tilde q}$ is the transpose of $L_{\tilde q}$ with respect to the non-degenerate trace form $(\tilde q_1,\tilde q_2)\mapsto\operatorname{tr}(\tilde q_1\tilde q_2)$ on $M_2(\mathbb{R})$, hence has the same eigenvalues, trace and determinant. For invertibility, $L_{\tilde q}(1) = \tilde q$ shows that $L_{\tilde q} = 0$ only for $\tilde q = 0$; if $\langle\tilde q\rangle_{\natural}\neq0$ then $\tilde q$ is invertible and $L_{\tilde q}$ has inverse $L_{\tilde q^{-1}}$, while if $\langle\tilde q\rangle_{\natural} = 0$ and $\tilde q\neq0$ then $\tilde q$ is a zero divisor and there is $\tilde q_2\neq0$ with $\tilde q\tilde q_2 = 0$ (*Split-Quaternion Zero Divisors*), so $L_{\tilde q}$ is not invertible.

**Remark.** The doubled eigenvalues and the square $\langle\tilde q\rangle_{\natural}^2$ are the operator form of the double cover: $\tilde q$ and $-\tilde q$ induce the same adjoint action on $V$ and their multiplication operators have the same determinant.

## The Double Cover of $\mathrm{SO}^{+}(2,1)$

**Theorem (The Double Cover).** The adjoint action restricted to the norm-one group is a surjective group homomorphism

$$
\mathrm{Ad} : \mathrm{SL}_2(\mathbb{R}) \longrightarrow \mathrm{SO}^{+}(2,1)
$$

with kernel $\{\pm 1\}$. It is therefore a double cover, and it induces an isomorphism

$$
\mathrm{SL}_2(\mathbb{R})/\{\pm 1\} = \mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1).
$$

**Proof.** By the preceding theorem the homomorphism is well defined and has kernel $\{\pm 1\}$. Its differential at the identity is the representation of the Lie algebra $\mathrm{SL}_2(\mathbb{R}) = V$ with the commutator bracket (by *Split-Quaternion Algebra*, §*The Lie Algebra Structure*) on the Lie algebra $\mathrm{SO}(2,1)$ of the isometry algebra of the inertia-$(2,1)$ form; it is injective because the kernel of $\mathrm{Ad}$ is discrete, and both Lie algebras have dimension $3$, so the differential is an isomorphism, by *The Orthogonal Lie Algebra*, §*The Lie Algebra of Anti-Hermitian Transformations*. The image of a Lie group homomorphism with injective differential is an open Lie subgroup of the target; since the target $\mathrm{SO}^{+}(2,1)$ is connected, an open subgroup containing the identity is the whole group, by *The Lie Correspondence and the Adjoint Representation*. Hence $\mathrm{Ad}$ is surjective, and the first isomorphism theorem for groups gives $\mathrm{SL}_2(\mathbb{R})/\{\pm 1\} \cong \mathrm{SO}^{+}(2,1)$.

**Corollary (A Double Cover That Is Not the Universal Cover).** The group $\mathrm{SL}_2(\mathbb{R})$ is connected but not simply connected: its fundamental group is infinite cyclic. The double cover of the theorem is therefore not the universal cover of $\mathrm{SO}^{+}(2,1)$; the universal cover is the infinite cyclic cover of $\mathrm{SL}_2(\mathbb{R})$, and the intermediate cover of degree two is the object of the theorem.

**Proof.** The fundamental group of $\mathrm{SL}_2(\mathbb{R})$ is computed in *Matrix Groups and Classical Groups*, where the maximal compact subgroup $SO(2)$ is seen to generate the fundamental group; the covering theory gives the rest.

This is a structural difference from the quaternion case and it is worth naming: the quaternion unit sphere is the three-sphere, which is simply connected, so there the double cover of $SO(3)$ is the universal cover, whereas here the double cover of $\mathrm{SO}^{+}(2,1)$ sits under an infinite tower.

**Corollary (Fixed Directions).** A non-identity elliptic isometry $\mathrm{Ad}(g(\theta))$ fixes the positive-norm direction $\mathbb{R}\tilde\zeta$ and no other direction of $V$; a non-identity hyperbolic isometry $\mathrm{Ad}(h(t))$ fixes the negative-norm direction $\mathbb{R}\eta$ and the two isotropic directions of the plane $\eta^{\perp}$. Neither fixes any other direction.

**Proof.** The fixed directions of the first two kinds are computed in the two theorems below. An isometry of $V$ with three fixed directions in general position is the identity, because the form is nondegenerate and such directions span $V$; a nontrivial elliptic isometry acts on the definite plane $\tilde\zeta^{\perp}$ as a rotation by the nonzero angle $2\theta$, so it fixes no direction there, and a nontrivial hyperbolic isometry acts on the indefinite plane $\eta^{\perp}$ as a hyperbolic rotation, which is the identity only for $t = 0$.

## The Lorentz Group of Inertia $(2,1)$

**Definition.** The **Lorentz group of inertia $(2,1)$** is the isometry group $O(V,N) \cong O(2,1)$ of the form $N = q_x^2 - q_y^2 - q_z^2$ on the three-dimensional vector subspace; its **identity component** is $\mathrm{SO}^{+}(2,1)$, the group of isometries of determinant $+1$ preserving the time orientation.

**Theorem (The Structure of the Group).** The group $O(2,1)$ has four connected components, distinguished by the signs of $\det$ and of the coordinate $q_x$ of a timelike vector; the subgroup $SO(2,1)$ of determinant $+1$ has two components, and its identity component is $\mathrm{SO}^{+}(2,1)$, a three-dimensional group isomorphic to $\mathrm{PSL}_2(\mathbb{R})$. The full group of invertibles of the algebra maps onto $SO(2,1)$ with kernel $\mathbb{R}^{\times}$, and the norm-one group maps onto $\mathrm{SO}^{+}(2,1)$ with kernel $\{\pm 1\}$.

**Proof.** The components of $O(2,1)$ are described in *Isometries and Orthogonal Transformations*; the isomorphism $\mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1)$ is the double cover of the preceding section, and the statement about the images and kernels is the theorem on the adjoint representation and its corollary.

**Remark (Inertia $(2,1)$, not $(3,1)$).** The form restricted to the vector subspace has inertia $(2,1)$ by (*Split-Quaternion Norm and Invertibility*, §*The Split-Quaternion Norm*), and the group acting on the vector subspace is therefore the three-dimensional Lorentz group $\mathrm{SO}^{+}(2,1)$. The group $\mathrm{SO}^{+}(3,1)$ is the Lorentz group of four-dimensional Lorentzian space and does not occur here; the split-quaternion system carries three-dimensional Lorentzian geometry and the hyperbolic plane, not four-dimensional geometry and hyperbolic three-space.

## Elliptic and Hyperbolic One-Parameter Subgroups

The solutions of $\tilde\zeta^2 = -1$ and of $\eta^2 = +1$ generate the two kinds of one-parameter subgroup of $\mathrm{U}$.

**Theorem (Elliptic Subgroups).** Let $\tilde\zeta \in V$ with $\tilde\zeta^2 = -1$. Then the elements

$$
g(\theta) = \cos\theta + \tilde\zeta \sin\theta, \qquad \theta \in \mathbb{R},
$$

form a subgroup of $\mathrm{U}$ isomorphic to $SO(2)$, and

$$
\mathrm{Ad}(g(\theta)) \tilde\zeta = \tilde\zeta, \qquad \mathrm{Ad}(g(\theta)) : \tilde\zeta^{\perp} \to \tilde\zeta^{\perp} \text{ is a rotation by } 2\theta .
$$

The subgroups obtained from the solutions of $\tilde\zeta^2 = -1$ are the compact subgroups of $\mathrm{U}$, and they exhaust the conjugacy classes of maximal compact subgroups.

**Proof.** The split-quaternion norm is $\langle g(\theta)\rangle_{\natural} = \cos^2\theta \cdot 1 + \sin^2\theta \cdot \langle\tilde\zeta\rangle_{\natural} = \cos^2\theta + \sin^2\theta = 1$, using $\tilde\zeta^2 = -\langle\tilde\zeta\rangle_{\natural} = -1$; the addition formula for $g$ follows from $\tilde\zeta^2 = -1$. The element $g$ commutes with $\tilde\zeta$, so $\tilde\zeta$ is fixed; and $\tilde\zeta^{\perp}$ is the orthogonal plane of dimension two, which is definite because $\tilde\zeta$ has positive norm, so that conjugation by $g$ acts on it as a rotation; the explicit computation with $\tilde\zeta = \vec e_x$ in the basis $\vec e_y,\vec e_z$ gives $\mathrm{Ad}(g(\theta))\vec e_y = \cos 2\theta\, \vec e_y + \sin 2\theta\, \vec e_z$ and $\mathrm{Ad}(g(\theta))\vec e_z = -\sin 2\theta\, \vec e_y + \cos 2\theta\, \vec e_z$, a rotation by $2\theta$, as in the quaternion case of *Quaternion Rotations and Reflections*, §*The Homomorphism to SO(3)*.

**Theorem (Hyperbolic Subgroups).** Let $\eta \in V$ with $\eta^2 = +1$, that is $\langle \eta\rangle_{\natural} = -1$. Then the elements

$$
h(t) = \cosh t + \eta \sinh t, \qquad t \in \mathbb{R},
$$

form a subgroup of $\mathrm{U}$ isomorphic to $\mathbb{R}$, and

$$
\mathrm{Ad}(h(t)) \eta = \eta, \qquad \mathrm{Ad}(h(t)) : \eta^{\perp} \to \eta^{\perp}
$$

acts on the plane $\eta^{\perp}$ of inertia $(1,1)$ as a hyperbolic rotation with parameter $2t$: it fixes the two isotropic lines of that plane setwise and translates along the hyperbolas $N = \text{constant}$.

**Proof.** The split-quaternion norm is $\langle h(t)\rangle_{\natural} = \cosh^2 t + \sinh^2 t \cdot 1 = \cosh^2 t - \sinh^2 t = 1$, using $\langle \eta\rangle_{\natural} = -1$; the addition formula follows from $\eta^2 = 1$. The element $h(t)$ commutes with $\eta$, so $\eta$ is fixed; the orthogonal plane $\eta^{\perp}$ has inertia $(1,1)$ because $\eta$ is spacelike, and an isometry of a $(1,1)$ plane with a fixed nonzero vector acts as a hyperbolic rotation, fixing the two isotropic directions setwise.

**Remark (versors and hyperbolic versors).** The two families of the theorems are the two kinds of *versor* of the split-quaternion units: $\cos\theta + \tilde\zeta\sin\theta$ from a root of $-1$ is a versor, and $\cosh t + \eta\sinh t$ from an element of square $+1$ is a hyperbolic versor, an element whose earliest instances are Cockle's tessarines. On the plane $\eta^{\perp}$ of Lorentzian inertia the second family is the one-parameter group of a boost of rapidity $2t$ at the generator $\eta$, so the hyperbolic versor is the exponential form of the boost; the closed form and the naming are in *Split-Quaternion Exponential and Lie Group Structure*.

**Corollary (The Trichotomy of Subgroups).** The subgroup generated by a solution of $\tilde\zeta^2 = -1$ is compact and consists of elements without real eigenvalues; the subgroup generated by a solution of $\eta^2 = +1$ is non-compact and its non-identity elements have the two real eigenvalues $\exp(\pm t)$ of the isometry. The three families correspond to the three conjugacy classes of one-parameter subgroups of $\mathrm{U}$: the elliptic class, the hyperbolic class, and the parabolic class, the last consisting of the subgroups generated by the nilpotents of $V$ and acting by parabolic isometries fixing a single isotropic line.

**Proof.** The first two statements are the computations of the two theorems; the parabolic case uses the nilpotents of (*Split-Quaternion Zero Divisors*, §*Nonzero Nilpotents*), whose exponentials are the elements $1 + t\tilde\zeta$ with $\tilde\zeta^2 = 0$ and $\langle\tilde\zeta\rangle_{\natural} = 0$.

## The Trichotomy of Timelike, Lightlike and Spacelike Elements

The form $\langle\cdot\rangle_{\natural}$ is isotropic, so the trichotomy is real: all three classes are nonempty, unlike in the quaternion case, where the form is definite and only the analogue of the timelike class occurs.

**Definition.** A nonzero element $\vec q \in V$ is **timelike** when $\langle\vec q\rangle_{\natural} > 0$, **lightlike** when $\langle\vec q\rangle_{\natural} = 0$, and **spacelike** when $\langle\vec q\rangle_{\natural} < 0$. The lightlike elements are the nilpotents of (*Split-Quaternion Zero Divisors*, §*Nonzero Nilpotents*).

**Theorem (The Orbits).** The action of $\mathrm{SO}^{+}(2,1)$ on $V$ has the following orbits.

| Orbit | Criterion | Structure |
|---|---|---|
| $\{0\}$ | $\vec q = 0$ | one point |
| two timelike orbits | $\langle\vec q\rangle_{\natural} = 1$, the two sheets $q_x \geq 1$ and $q_x \leq -1$ | each a copy of the hyperbolic plane |
| two lightlike orbits | $\vec q \neq 0$, $\langle\vec q\rangle_{\natural} = 0$ | the two nappes of the cone, each a homogeneous space of dimension $2$ |
| one spacelike orbit | $\langle\vec q\rangle_{\natural} = -1$ | the one-sheeted hyperboloid, a homogeneous space of dimension $2$ |

Each nontrivial orbit is a level set of $\langle\cdot\rangle_{\natural}$ scaled to $\pm 1$ or $0$, and the stabiliser of a timelike point is a copy of $SO(2)$, the stabiliser of a spacelike point is a copy of $SO(1,1) \cong \mathbb{R}$, and the stabiliser of a lightlike point is the one-parameter unipotent group of null transvections, isomorphic to $\mathbb{R}$.

**Proof.** The form and its action are those of the preceding sections; the level sets are invariant because $\mathrm{Ad}$ preserves $\langle\cdot\rangle_{\natural}$, and transitivity on each level set is the standard transitivity of the Lorentz group on each hyperboloid, proved in *Isometries and Orthogonal Transformations*, together with the orbit–stabiliser theorem. The stabiliser of a timelike vector is the group of isometries of the positive-definite orthogonal complement, namely $SO(2)$; that of a spacelike vector is the group of isometries of the inertia-$(1,1)$ complement, namely $SO(1,1)$; and that of a lightlike vector preserves the radical $\mathbb{R}\vec q$ of the orthogonal complement and acts trivially on the one-dimensional quotient $\vec q^{\perp}/\mathbb{R}\vec q$, so that its Lie algebra is the line $\{X \in \mathrm{SO}(2,1) : X\vec q = 0\}$, of dimension one: every orbit in the table is two-dimensional and the group is three-dimensional, so every stabiliser is one-dimensional, the three of them being $SO(2)$, $SO(1,1)$ and the unipotent group. (The stabiliser of a lightlike *direction*, which is a point of the boundary of the hyperbolic plane rather than a vector of the cone, is the larger two-dimensional solvable group, the affine group of the line.)

**Corollary (The Two Sheets and the Hyperbolic Plane).** Each sheet of $N = 1$ is a copy of the hyperbolic plane, and the identity component of its isometry group is $\mathrm{SO}^{+}(2,1) \cong \mathrm{PSL}_2(\mathbb{R})$. The model is built on the split-quaternions in *Split-Quaternions and Hyperbolic Geometry*, which carries the geometry; the present article supplies the group action, not the model.

**Proof.** The orbit of a timelike unit vector is $\mathrm{SO}^{+}(2,1)/SO(2)$, and this quotient is a model of the hyperbolic plane by *Hyperbolic Geometry*; the identification of the sheets with the hyperboloid model is (*Split-Quaternion Norm and Invertibility*, §*Isotropy*) combined with the transitivity above.

**Corollary (The Sign of the Split-Quaternion Norm and the Fixed Vectors).** An isometry $\mathrm{Ad}(g)$ with a nonzero fixed vector of $V$ has that vector timelike, lightlike or spacelike according to its type: elliptic isometries fix a timelike vector if they are non-trivial, hyperbolic isometries fix a spacelike vector and the two lightlike directions of its orthogonal plane, and parabolic isometries fix a unique lightlike line and no other direction.

**Proof.** The fixed vectors of $g$ are the eigenvectors of $g$ in $V$, and the stated eigenvectors are those computed in the three cases of the one-parameter subgroups.

## Invariants and the Action on the Distinguished Subspaces

Conjugation by an invertible element is an automorphism of the whole algebra, not only a linear map of $V$ (*Split-Quaternion Automorphisms and Derivations*), so it preserves the two summands of $\mathbb{H}_{\mathrm{spl}} = S\oplus V$ separately and never mixes them: it acts trivially on the scalar line $S$, which it fixes pointwise, and by the Lorentz action on $V$. On the whole algebra the invariants of the adjoint action are therefore the scalar part $q_t$ and the split-quaternion norm $\langle\tilde q\rangle_{\natural}$, the first because $S$ is fixed and the second because the action is an automorphism; this is why the whole group-theoretic content of the operator sits on the vector subspace.

The adjoint action on the distinguished subspaces is as follows.

| subspace | image under $\mathrm{Ad}(g)$ | preserved? | remark |
|---|---|---|---|
| $S = \mathbb{R}\cdot 1$ | $S$ | yes, pointwise | the centre is fixed |
| $V = \operatorname{span}\{\vec e_x,\vec e_y,\vec e_z\}$ | $V$ | yes | the Lorentz action of inertia $(2,1)$ |
| a line $\mathbb{R} \vec q \subset V$ | a line $\mathbb{R}\,\mathrm{Ad}(g)\vec q$ | yes as a class | the sign of $\langle \vec q\rangle_{\natural}$ is preserved |
| $\mathbb{C}_{\mathrm{spl},2} = \operatorname{span}\{1,\vec e_y\}$ | a conjugate split-complex plane | only if $g$ normalises it | automorphisms permute the split-complex planes |
| $\mathbb{C}_{\mathrm{spl},3} = \operatorname{span}\{1,\vec e_z\}$ | a conjugate split-complex plane | only if $g$ normalises it | as above |
| $\mathbb{H}_{\mathrm{spl}} \tilde\pi_{\mathrm{id},++},\tilde\pi_{\mathrm{id},--}$ | a minimal left ideal | only if $g$ normalises it | idempotents map to idempotents |

The first three rows are the content of the preceding sections. The remaining rows record that an automorphism sends a subalgebra to a subalgebra of the same isomorphism type: the split-complex planes are permuted among their conjugates, since the split Cartan subalgebras of $M_2(\mathbb{R})$ are conjugate, and an invertible element normalises a given plane exactly when it preserves the pair of isotropic lines of that plane. The idempotents form a single orbit-like set under the automorphism group and the minimal left ideals are permuted accordingly; this is developed alongside the idempotent theory in *Split-Quaternion Ideals and Peirce Decomposition*.

## The Relation to the Polar Decomposition

Every nonzero split-quaternion has a polar decomposition $\tilde q = \rho \tilde u$ with $\rho = \sqrt{|\langle\tilde q\rangle_{\natural}|} > 0$ and $\tilde u$ a unit of norm $\pm1$ (*Split-Quaternion Polar Decomposition*). In it the operator content of $\tilde q$ splits: the positive scale contributes the scalar operator $L_\rho = \rho\,\mathrm{id}$, and the unit contributes the adjoint automorphism $\mathrm{Ad}(\tilde u)$ on $V$, which is the Lorentz transformation the element carries. Left multiplication by $\tilde q$ is therefore the composite of a scaling and an operator whose restriction to $V$ is that Lorentz transformation: $L_{\tilde q} = \rho\,L_{\tilde u}$, and the adjoint action sees only $\tilde u$. The explicit polar factor in each of the three sign cases $N>0$, $N<0$, $N=0$ is the subject of *Split-Quaternion Polar Decomposition*.

## Comparison with the Quaternion and Split-Biquaternion Cases

### The Quaternion Case

| | $\mathbb{H}$ | $\mathbb{H}_{\mathrm{spl}}$ |
|---|---|---|
| group of invertibles | $Sp(1) \cong S^3$, compact, simply connected | $\mathrm{SL}_2(\mathbb{R})$, non-compact, not simply connected |
| norm levels | $N = 1$ only | $N = \pm 1$, two components |
| isometry group produced | $SO(3)$, by the adjoint action on $\operatorname{Im}\mathbb{H}$ | $\mathrm{SO}^{+}(2,1)$, by the adjoint action on $V$ |
| cover | universal double cover | double cover, not universal |
| form on the vector part | definite, inertia $(3,0)$ | isotropic, inertia $(2,1)$ |
| trichotomy | only one class, all nonzero vectors equivalent | timelike, lightlike, spacelike, all nonempty |

The quaternion column is the classical description of the unit quaternions as the double cover of the rotation group, recorded in *Quaternion Rotations and Reflections*, §*The Double Cover of SO(3)*. The single structural cause of every difference is the sign pattern: a definite form gives a compact sphere and one class of vectors, an isotropic form gives a non-compact hyperboloid and the full trichotomy.

### The Split-Biquaternion Case

The eight-dimensional algebra $\mathbb{B}_{\mathrm{spl}}$ of the notation table is a later system of Part V, treated under Split-Biquaternions, and nothing of it is used here. The one thing worth stating from the conventions is a warning about size: the present article's isometry group is the three-dimensional $\mathrm{SO}^{+}(2,1)$ acting on the three-dimensional vector subspace of a four-dimensional algebra, and the eight-dimensional relative is a different system with its own, larger, geometry, treated later. The name *split quaternions* belongs to the four-dimensional algebra of this category and not to $\mathbb{B}_{\mathrm{spl}}$.

## Summary

The norm-one group of the split-quaternion algebra is $\mathrm{U} \cong \mathrm{SL}_2(\mathbb{R})$, connected; the group of invertibles of norm $\pm 1$ has the two components $\mathrm{U}$ and the split-quaternion norm $-1$ component interchanged by $\vec e_y$; and the full group of invertibles $\{N \neq 0\}$ has centre $\mathbb{R}^{\times}$.

Conjugation by an invertible element preserves the vector subspace and the form, giving a homomorphism from the group of invertibles onto $\mathrm{SO}(2,1) \cong \mathrm{PGL}_2(\mathbb{R})$ with kernel $\mathbb{R}^{\times}$ — onto the full group, not only its identity component, because a negative-norm unit such as $\vec e_y$ acts on $V$ as $\operatorname{diag}(-1,1,-1)$, which reverses the sheets — and a homomorphism $\mathrm{SL}_2(\mathbb{R}) \to \mathrm{SO}^{+}(2,1)$ with kernel $\{\pm 1\}$, hence a double cover and an isomorphism $\mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1)$. The double cover is not the universal cover, because $\mathrm{SL}_2(\mathbb{R})$ has infinite cyclic fundamental group. The Lorentz group of the system is the three-dimensional $\mathrm{SO}(2,1)$ of the inertia-$(2,1)$ form, with identity component $\mathrm{SO}^{+}(2,1)$, and not $\mathrm{SO}(3,1)$.

Besides conjugation, an element acts by left multiplication $L_{\tilde q}(\tilde q_2) = \tilde q\tilde q_2$ and right multiplication $R_{\tilde q}(\tilde q_2) = \tilde q_2\tilde q$, operators of trace $4q_t$ and determinant $\langle\tilde q\rangle_{\natural}^2$, with $L_{\tilde q}$ invertible exactly for an invertible element. On the whole algebra the adjoint action preserves the scalar part and the norm and never mixes $S$ with $V$, so its invariants are $q_t$ and $\langle\tilde q\rangle_{\natural}$; it fixes $S$ pointwise, preserves $V$, and permutes the split-complex planes and the minimal left ideals among their conjugates. In the polar form $\tilde q = \rho \tilde u$ the scale contributes the scalar operator $\rho\,\mathrm{id}$ and the unit the Lorentz transformation $\mathrm{Ad}(\tilde u)$, so that $L_{\tilde q} = \rho\,L_{\tilde u}$ and conjugation sees only $\tilde u$.

The roots of $\tilde\zeta^2 = -1$ generate the compact (elliptic) one-parameter subgroups, isomorphic to $SO(2)$ and fixing a timelike direction and rotating its orthogonal plane; the roots of $\eta^2 = +1$ generate the non-compact (hyperbolic) subgroups, fixing a spacelike direction and acting as hyperbolic rotations on its orthogonal plane of inertia $(1,1)$; the nilpotents generate the parabolic subgroups. Under the norm-one group $\mathrm{U} \cong \mathrm{SL}_2(\mathbb{R})$, the nonzero vectors of the vector subspace fall into two timelike orbits (the sheets of the hyperboloid $N=1$, each a hyperbolic plane), two lightlike orbits (the nappes of the cone) and one spacelike orbit; the four sheets and nappes merge in pairs under the negative-norm units, so that the full group of invertibles has one orbit of each sign type. The trichotomy is nonempty because the form is isotropic. The quaternion case has a compact simply connected unit sphere, a universal double cover of $SO(3)$, a definite vector form and a single class of vectors; the eight-dimensional relative is a later system of Part V, named here only.

## Summary of Notation

| Symbol | Meaning | Article |
|---|---|---|
| $\mathrm{U} = \{N=1\}$ | the norm-one group, $\cong \mathrm{SL}_2(\mathbb{R})$ | *Split-Quaternion Norm and Invertibility* |
| $\mathrm{U}^{\pm} = \{N = \pm 1\}$ | $\mathrm{SL}_2^{\pm}(\mathbb{R})$, two components | this article |
| ${\mathbb{H}_{\mathrm{spl}}}^{\times} = \{N \neq 0\}$ | the group of invertibles | *Split-Quaternion Norm and Invertibility* |
| $\mathrm{Ad}(\tilde u)\vec q = \tilde u\vec q\tilde u^{-1}$ | the adjoint action on $V$ | this article |
| $L_{\tilde q}(\tilde q_2) = \tilde q\tilde q_2$, $R_{\tilde q}(\tilde q_2) = \tilde q_2\tilde q$ | left and right multiplication operators; trace $4q_t$, determinant $\langle\tilde q\rangle_{\natural}^2$ | this article |
| $(V,N) \cong \mathbb{R}^{2,1}$ | the vector subspace with its inertia-$(2,1)$ form | *Split-Quaternion Algebra* |
| $O(2,1)$, $SO(2,1)$, $\mathrm{SO}^{+}(2,1)$ | the Lorentz group, its determinant-one part, its identity component | this article |
| $\mathrm{SL}_2(\mathbb{R}) \to \mathrm{SO}^{+}(2,1)$ | the double cover | this article |
| $\mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1)$ | the isomorphism induced by the cover | this article |
| $g(\theta) = \cos\theta + \tilde\zeta\sin\theta$ | the elliptic one-parameter subgroup | this article |
| $h(t) = \cosh t + \eta\sinh t$ | the hyperbolic one-parameter subgroup | this article |
| timelike, lightlike, spacelike | $N>0$, $N=0$, $N<0$ on $V$ | this article |
| nilpotents of $V$ | the lightlike elements and the parabolic generators | *Split-Quaternion Zero Divisors* |

## Further Reading

- Ian R. Porteous, *Clifford Algebras and the Classical Groups* (Cambridge University Press, 1995), for the adjoint action of a Clifford group on the vector space and the classical identifications of the low-dimensional orthogonal groups.
- Pertti Lounesto, *Clifford Algebras and Spinors*, 2nd ed. (Cambridge University Press, 2001), for the split quaternions as the even Clifford algebra $\mathrm{Cl}_{1,1}^{0}$ and their rotation and boost interpretation.
- John Stillwell, *Naive Lie Theory* (Springer, 2008), for the one-parameter subgroups, the exponential map and the relation between $\mathrm{SL}_2(\mathbb{R})$ and $\mathrm{SO}^{+}(2,1)$.
- Serge Lang, *$\mathrm{SL}_2(\mathbb{R})$* (Addison-Wesley, 1975), for the covering groups of $\mathrm{SL}_2(\mathbb{R})$ and the elliptic, hyperbolic and parabolic classifications.
- Robert Gilmore, *Lie Groups, Lie Algebras, and Some of Their Applications* (Wiley, 1974), for $\mathrm{PSL}_2(\mathbb{R}) \cong \mathrm{SO}^{+}(2,1)$ and the orbit classification of the Minkowski form.
- John H. Conway and Derek A. Smith, *On Quaternions and Octonions* (A K Peters, 2003), for the action of the coquaternion units on the split vector space.
