# __The Lorentzian Space $\mathbb{R}^{2,1}$__

## Introduction

The Lorentzian space $\mathbb{R}^{2,1}$ is $\mathbb{R}^{3}$ with the indefinite symmetric bilinear form of inertia $(2,1)$, $g(u,v)=u_1v_1+u_2v_2-u_3v_3$. It is the index form of the hyperbolic plane $\mathbb{H}^{2}$ (the sheet $\{Q=-1\}$ is a model of the hyperbolic plane) and the space of the three-dimensional Lorentz group $\mathrm{O}(2,1)$. This article treats the form, the causal types, the hyperboloid, the isometry group, the relation to $\mathrm{SL}_2(\mathbb{R})$ and to the hyperbolic geometry; the two-dimensional companion is *The Lorentzian Plane*; the Euclidean companion is *The Euclidean Space $\mathbb{R}^{3}$*; the four-dimensional case is *The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$*.

## The Metric and the Causal Types

**Definition.** The **Lorentzian form** on $\mathbb{R}^{3}$ is
$$
g(u,v)=u_1v_1+u_2v_2-u_3v_3,\qquad Q(u)=u_1^{2}+u_2^{2}-u_3^{2},
$$
a symmetric nondegenerate form of inertia $(2,1)$; the group of linear maps preserving it is $\mathrm{O}(2,1)$. The space is also denoted $\mathbb{R}^{2,1}$ to record the signature $(2,1)$.

**The causal types.** A vector $u\neq0$ is
- **spacelike** if $Q(u)>0$;
- **null** (or **lightlike**) if $Q(u)=0$;
- **timelike** if $Q(u)<0$.

**The null cone.** The **null cone** $Q=0$ is the pair of circular cones
$$
u_3=+\sqrt{u_1^{2}+u_2^{2}},\qquad u_3=-\sqrt{u_1^{2}+u_2^{2}},
$$
meeting at $0$; it separates the **spacelike** region $Q>0$ (outside the cone) from the two **timelike** regions $Q<0$ (the future and the past cones). The **causal** vectors are the timelike or null ones; the future cone is the upper sheet of $Q<0$.

**The null directions.** A null ray $(\cos\theta_{\mathrm{azm}},\sin\theta_{\mathrm{azm}},1)$ with $\theta_{\mathrm{azm}}\in[0,2\pi)$ is a future null direction; the set of future null directions is the circle $S^{1}$, the **celestial circle** of $\mathbb{R}^{2,1}$, and $\mathrm{SO}^{+}(2,1)\cong\mathrm{PSL}_2(\mathbb{R})$ acts on it by the Möbius transformations of the circle. In complex coordinates $z=u_1+iu_2$ the null cone is $|z|=|u_3|$.

## The Hyperboloid and the Hyperbolic Plane

**The hyperboloid.** The set $\{Q=-1\}$ is the **two-sheeted hyperboloid**; the component $\{Q=-1,\ u_3>0\}$ is the **upper hyperboloid** $\mathbb{H}^{2}$. The form restricted to its tangent planes is positive definite (the tangent plane is spacelike), so $\mathbb{H}^{2}$ is a Riemannian manifold: the **hyperbolic plane** of constant curvature $-1$, area (in the metric of curvature $-1$) infinite, and geodesics the intersections with planes through $0$.

**The model.** With the projection to the unit disk, $\mathbb{H}^{2}$ is the **Klein model** of the hyperbolic plane: the disk with the projective metric; the **Poincaré disk** and the **upper half-plane** are the conformal models (*The Hyperbolic Plane*). The isometry group of $\mathbb{H}^{2}$ is $\mathrm{PO}(2,1)\cong\mathrm{PSL}_2(\mathbb{R})$.

**Both signs.** The set $\{Q=+1\}$ is the **one-sheeted hyperboloid** of the spacelike unit vectors, a connected cylinder-like surface; the set $\{Q=-1\}$ is the **two-sheeted hyperboloid**; its upper sheet is $\mathbb{H}^{2}$ and its lower sheet is the past hyperboloid.

**The difference from the plane.** In *The Lorentzian Plane* the hyperbola $Q=1$ is one-dimensional; here the hyperboloid $Q=-1$ is two-dimensional and is a genuine model of the hyperbolic plane. The dimension count is $2+1=3$: the hyperbolic plane needs one more ambient dimension than its own.

## The Isometry Group

**Definition.** The **Lorentz group** of $\mathbb{R}^{2,1}$ is
$$
\mathrm{O}(2,1)=\{A\in\mathrm{GL}_3(\mathbb{R}):A^{\mathsf T}GA=G\},\qquad G=\operatorname{diag}(1,1,-1),
$$
of dimension $3$; it has four components, classified by $\det A$ and by the time orientation (preservation or reversal of the future cone). The identity component is $\mathrm{SO}^{+}(2,1)$.

**The isomorphism with $\mathrm{SL}_2(\mathbb{R})$.** The symmetric square $\operatorname{Sym}^{2}(\mathbb{R}^{2})$ of the standard representation of $\mathrm{SL}_2(\mathbb{R})$ is the $3$-dimensional irreducible representation; the determinant is a quadratic form of inertia $(2,1)$ on it, preserved by $\mathrm{SL}_2(\mathbb{R})$:
$$
\mathrm{PSL}_2(\mathbb{R})\cong\mathrm{SO}^{+}(2,1),\qquad \dim=3,
$$
and the double cover $\mathrm{SL}_2(\mathbb{R})\to\mathrm{SO}^{+}(2,1)$ has kernel $\{\pm1\}$. The Lie algebra is $\mathfrak{sl}_2(\mathbb{R})$, of dimension $3$, the split real form of the compact $\mathfrak{so}(3)$ (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*).

**The adjoint action and the Killing form.** The Killing form of $\mathfrak{sl}_2(\mathbb{R})$ is $B(X,Y)=4\operatorname{tr}(XY)$ and has signature $(2,1)$; the adjoint representation of $\mathrm{SO}^{+}(2,1)$ on its Lie algebra is the standard representation of $\mathrm{SO}(2,1)$ on $\mathbb{R}^{2,1}$. The Lie algebra is simple of dimension $3$ and of rank $1$.

**The Lorentz group and the rotations.** $\mathrm{SO}(2)\subset\mathrm{SO}^{+}(2,1)$ is the stabiliser of the timelike axis $e_z$; the boosts mix $e_z$ with the spacelike plane $\mathbb{R}^{2}$. The group $\mathrm{SO}^{+}(2,1)$ acts transitively on the spacelike unit hyperboloid $\{Q=1\}$ with stabiliser $\mathrm{SO}(2)$; on the future timelike hyperboloid $\mathbb{H}^{2}$ with stabiliser $\mathrm{SO}(2)$; on the null cone with stabiliser a semidirect product.

## The Relation to the Complex Numbers

**The form in the coordinates.** Complex coordinates $z=u_1+iu_2$, $t=u_3$: $Q=|z|^{2}-t^{2}$; the null condition $|z|=|t|$ is the Riemann sphere, and the group $\mathrm{PSL}_2(\mathbb{C})$ acts on the null directions.

**The symmetric matrices.** The space $\operatorname{Sym}_2(\mathbb{R})$ of real symmetric $2\times2$ matrices is $3$-dimensional; the determinant is a quadratic form of signature $(2,1)$ and the action $X\mapsto AXA^{\mathsf T}$ of $\mathrm{SL}_2(\mathbb{R})$ preserves it. This is the identification of $\mathbb{R}^{2,1}$ with $\operatorname{Sym}_2(\mathbb{R})$; its complex analogue is the space of $2\times2$ complex Hermitian matrices of *The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$*.

**The complexification.** $\mathbb{R}^{2,1}\otimes\mathbb{C}=\mathbb{C}^{3}$ with the complex form of inertia $(2,1)$, the complexification of the Euclidean $\mathbb{R}^{3}$: the real forms of the complex form are the Euclidean $(3,0)$ and the Lorentzian $(2,1)$. The group $\mathrm{SO}(3,\mathbb{C})$ contains both real forms $\mathrm{SO}(3)$ and $\mathrm{SO}(2,1)$.

## The Hyperbolic Geometry and the Sphere

**The hyperbolic plane.** The upper sheet $\mathbb{H}^{2}=\{Q=-1,\ u_3>0\}$ with the induced metric is the hyperbolic plane of curvature $-1$; the distance is the hyperbolic distance; the geodesics are the intersections with planes through the origin; the isometry group is $\mathrm{PO}(2,1)\cong\mathrm{PSL}_2(\mathbb{R})$; the boundary at infinity is the circle of null directions (*The Hyperbolic Plane*).

**The boundary circle.** The future null directions form the circle $S^{1}$ of *The null directions* above; $\mathrm{SO}^{+}(2,1)\cong\mathrm{PSL}_2(\mathbb{R})$ acts on it by Möbius transformations, and this is the boundary at infinity of the hyperbolic plane $\mathbb{H}^{2}$.

**The wave operator.** The d'Alembertian $\square=\partial_{u_1}^{2}+\partial_{u_2}^{2}-\partial_{u_3}^{2}$; the wave equation $\square f=0$ in the space; the causal propagator is supported on the null cone; the strong Huygens principle fails in $2+1$ dimensions: the fundamental solution is not supported on the null cone and the wave has a tail (in contrast with $3+1$ dimensions). The analysis on the space is *Analysis on Linear Spaces*; the harmonic analysis of the Lorentzian group is the spherical analysis on the hyperboloid.

**Summary.** $\mathbb{R}^{2,1}$ is $\mathbb{R}^{3}$ with the form of inertia $(2,1)$; its causal types are spacelike, null, timelike, with the null cone and the future and past cones; the upper hyperboloid $\{Q=-1,\ u_3>0\}$ is the hyperbolic plane of curvature $-1$; the Lorentz group is $\mathrm{O}(2,1)$ of dimension $3$ and four components with $\mathrm{SO}^{+}(2,1)\cong\mathrm{PSL}_2(\mathbb{R})$, the complexification is $\mathbb{C}^{3}$ with the complex form, and the future null directions form the circle $S^{1}$ with the Möbius action of $\mathrm{PSL}_2(\mathbb{R})$.
