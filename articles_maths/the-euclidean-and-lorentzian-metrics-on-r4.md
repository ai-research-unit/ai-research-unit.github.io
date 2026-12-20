# __The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$__

## Introduction

On $\mathbb{R}^{4}$ the two flat metrics of inertia $(4,0)$ and $(3,1)$ are the Euclidean metric and the Lorentzian metric of Minkowski space; their isometry groups are $\mathbb{R}^{4}\rtimes\mathrm{O}(4)$ and $\mathbb{R}^{4}\rtimes\mathrm{O}(3,1)$, with the connected rotation groups $\mathrm{SO}(4)$ and $\mathrm{SO}^{+}(3,1)$. The Lorentzian case has the null cone of the light rays, the hyperboloid model of hyperbolic $3$-space and the causality. This article treats both metrics, the isometry groups, the null cone and the geometry. The space is *The n-Dimensional Real Vector Space* at $n=4$; the two- and three-dimensional cases are *The Euclidean Plane*, *The Lorentzian Plane*, *The Euclidean Space $\mathbb{R}^{3}$*, *The Lorentzian Space $\mathbb{R}^{2,1}$*; the forms are *Bilinear Forms*.

## The Two Metrics

**Definition.** The **Euclidean metric** on $\mathbb{R}^{4}$ is the positive definite form
$$
g_E=x_1^{2}+x_2^{2}+x_3^{2}+x_4^{2},
$$
of inertia $(4,0)$. The **Lorentzian metric** of Minkowski space $\mathbb{R}^{3,1}$ is the form of inertia $(3,1)$
$$
g_M=x_1^{2}+x_2^{2}+x_3^{2}-x_4^{2};
$$
the split metric of inertia $(2,2)$ is treated with *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*. Both metrics are flat: the curvature of the Levi-Civita connection vanishes and the geodesics are the straight lines.

**The orthonormal frames.** A $g_E$-orthonormal frame is an orthonormal basis of $\mathbb{R}^{4}$; a $g_M$-orthonormal frame has three spacelike vectors of square $+1$ and one timelike vector of square $-1$. The isometry groups are the stabilisers of the form:
$$
\mathrm{O}(4)=\{P\in\mathrm{GL}_4(\mathbb{R}):P^{T}P=I\},\qquad
\mathrm{O}(3,1)=\{P:P^{T}\eta P=\eta\},\quad \eta=\operatorname{diag}(1,1,1,-1).
$$

**The homogeneous model.** The full isometry groups are the semidirect products
$$
\operatorname{Isom}(\mathbb{R}^{4},g_E)=\mathbb{R}^{4}\rtimes\mathrm{O}(4),\qquad
\operatorname{Isom}(\mathbb{R}^{3,1},g_M)=\mathbb{R}^{4}\rtimes\mathrm{O}(3,1),
$$
translations and orthogonal maps; the flat affine models of the Euclidean and Minkowski geometries.

## The Euclidean Group

**The group.** $\mathrm{O}(4)$ has two components (determinant $\pm1$): the rotations $\mathrm{SO}(4)$, the connected component of the identity, and the reflections. $\mathrm{O}(4)$ is the classical group of the Euclidean form (*Matrix Groups and Classical Groups*).

**The rotations.** $\mathrm{SO}(4)$ is compact of dimension $6$, with Lie algebra $\mathfrak{so}(4)\cong\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ (compact real form); the two factors act on the self-dual and anti-self-dual $2$-forms (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*). Every rotation of $\mathbb{R}^{4}$ is a pair of rotations in two orthogonal oriented $2$-planes, with angles $(\theta_{1},\theta_{2})$; this isoclinic decomposition has the two angles as the two factors of $\mathfrak{so}(4)$.

**The action on the sphere.** $\mathrm{SO}(4)$ acts transitively on $S^{3}$ with stabiliser $\mathrm{SO}(3)$; $\mathrm{O}(4)$ acts transitively on $S^{3}$ with stabiliser $\mathrm{O}(3)$.

**The orthogonal complex structures.** A right-angle rotation on an oriented $2$-plane and a right-angle rotation on the orthogonal $2$-plane is an orthogonal complex structure; the set of orthogonal complex structures is two copies of $S^{2}$ (*The Complex Structures on $\mathbb{R}^{4}$ and the Quaternionic Triple*).

## The Lorentzian Group

**The group $\mathrm{O}(3,1)$.** The full Lorentz group has four components, labelled by the determinant and the time-orientation sign; the **proper orthochronous Lorentz group** $\mathrm{SO}^{+}(3,1)$ is the connected component of the identity, preserving the orientation and the future timelike vectors. The dimension is $6$, as for $\mathrm{O}(4)$.

**The Lie algebra.** $\mathfrak{so}(3,1)$ consists of the endomorphisms skew for $\eta$; the **Killing form** is $B(X,Y)=(n-2)\operatorname{tr}(XY)=2\operatorname{tr}(XY)$ for $n=4$, nondegenerate (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*). As real Lie algebras
$$
\mathfrak{so}(3,1)\cong\mathfrak{su}(2)\oplus\mathfrak{sl}(2,\mathbb{C}),\qquad
\mathfrak{so}(3,1)\otimes\mathbb{C}\cong\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C}),
$$
the two spinor factors of the Lorentz group.

**The null cone.** The set of nonzero null vectors is
$$
\mathcal{N}=\{x\in\mathbb{R}^{4}:x\neq0,\ g_M(x,x)=0\}=\{x:x_1^{2}+x_2^{2}+x_3^{2}=x_4^{2}\},
$$
the **light cone**, of dimension $3$, with two components, the future cone $x_4>0$ and the past cone $x_4<0$, meeting at the vertex $0$. The null **directions** form the **celestial sphere**
$$
\mathcal{N}/\mathbb{R}_{>0}\cong S^{2},
$$
the two-sphere of directions of light rays (the projective null cone $\mathcal{N}/\mathbb{R}^{\times}$ is the same $S^{2}$).

**The hyperboloid model of hyperbolic $3$-space.** The set
$$
\mathbb{H}^{3}=\{x\in\mathbb{R}^{4}:g_M(x,x)=-1,\ x_4>0\}
$$
is the upper sheet of the two-sheeted hyperboloid, a model of hyperbolic $3$-space of curvature $-1$; $\mathrm{SO}^{+}(3,1)$ acts transitively with stabiliser $\mathrm{SO}(3)$, and the induced metric is Riemannian of constant curvature $-1$. The Klein model of hyperbolic $3$-space is the projection from the origin onto $\{x_4=1,\ x_1^{2}+x_2^{2}+x_3^{2}<1\}$.

**The causality.** The nonzero vectors are spacelike ($g_M>0$), timelike ($g_M<0$) or null ($g_M=0$); the timelike vectors split into the future and the past. Under $\mathrm{SO}^{+}(3,1)$ the orbits on $\mathbb{R}^{3,1}\setminus\{0\}$ are five: future timelike, past timelike, spacelike, future null, past null.

## The Comparison

**Flatness.** Both metrics are flat, with vanishing scalar curvature; they are the flat models of the pseudo-Riemannian geometry of inertias $(4,0)$ and $(3,1)$.

**The level sets.** For the Euclidean metric the level set $g_E=1$ is the compact sphere $S^{3}$; for the Lorentzian metric the level set $g_M=-1$ is the non-compact hyperboloid $\mathbb{H}^{3}$ and the level set $g_M=0$ the light cone.

**The real forms.** $\mathrm{SO}(4)$ and $\mathrm{SO}^{+}(3,1)$ are the compact and the non-compact real forms of $\mathrm{SO}(4,\mathbb{C})$.

**Summary.** On $\mathbb{R}^{4}$ the Euclidean metric of inertia $(4,0)$ has isometry group $\mathbb{R}^{4}\rtimes\mathrm{O}(4)$, rotation group $\mathrm{SO}(4)$ with Lie algebra $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ and unit sphere $S^{3}$; the Lorentzian metric of inertia $(3,1)$ has isometry group $\mathbb{R}^{4}\rtimes\mathrm{O}(3,1)$, proper orthochronous group $\mathrm{SO}^{+}(3,1)$ with Lie algebra $\mathfrak{so}(3,1)\cong\mathfrak{su}(2)\oplus\mathfrak{sl}(2,\mathbb{C})$, null cone with direction sphere $S^{2}$ and hyperboloid model $\mathbb{H}^{3}$ of hyperbolic $3$-space; both are flat.
