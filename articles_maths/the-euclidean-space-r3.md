# __The Euclidean Space $\mathbb{R}^{3}$__

## Introduction

The Euclidean space $\mathbb{R}^{3}$ is $\mathbb{R}^{3}$ with the positive definite form of inertia $(3,0)$, $g=dx^{2}+dy^{2}+dz^{2}$. This article treats the metric, the isometry group and its classification of elements, the geodesics, the volume and the geometry; the slightly smaller companions are *The Euclidean Plane* and *The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$*; the metric of other signature is *The Lorentzian Space $\mathbb{R}^{2,1}$*.

## The Metric

**Definition.** The **Euclidean inner product** on $\mathbb{R}^{3}$ is $\langle u,v\rangle=u_1v_1+u_2v_2+u_3v_3$, a symmetric positive definite bilinear form of inertia $(3,0)$; the norm, the distance and the balls are the standard ones. The metric is flat, complete, and has curvature $0$; the **volume form** is $\operatorname{vol}=dx\wedge dy\wedge dz$ and the volume of the unit ball is $\tfrac{4\pi}{3}$.

**The coordinates.** The **spherical coordinates** $(r,\theta,\theta_{\mathrm{azm}})$ give
$$
ds^{2}=dr^{2}+r^{2}(d\theta^{2}+\sin^{2}\theta\,d\theta_{\mathrm{azm}}^{2}),
$$
the geodesic spheres are the spheres of radius $r$ of area $4\pi r^{2}$, and the geodesic ball of radius $r$ has volume $\tfrac{4\pi}{3}r^{3}$.

**The metric and the orientation.** The metric and the orientation are the data of the volume form and the Hodge star; the cross product of *The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$* is the metric-and-orientation structure. The metric alone defines lengths, angles, areas of tangent planes, but no orientation and no cross product.

## The Isometry Group

**Definition.** The **isometry group** of $\mathbb{R}^{3}$ is
$$
E(3)=\mathbb{R}^{3}\rtimes\mathrm{O}(3),\qquad \dim E(3)=6,
$$
with orientation-preserving subgroup $E^{+}(3)=\mathbb{R}^{3}\rtimes\mathrm{SO}(3)$, of index $2$. A general isometry is $x\mapsto Ax+b$ with $A\in\mathrm{O}(3)$; the subgroup fixing the origin is the point group $\mathrm{O}(3)$ (*The Classical Groups of $\mathbb{R}^{3}$*).

**The classification of the direct isometries.** The orientation-preserving isometries are: the identity; a **translation** (no fixed point); a **rotation about an axis** (a line of fixed points); a **screw motion** (a translation along the axis composed with a rotation about it, no fixed point). The axis of a rotation is the fixed line; the angle is the angle of the rotation.

**The classification of the opposite isometries.** The orientation-reversing isometries are: a **reflection in a plane** (a plane of fixed points); a **glide reflection** (reflection in a plane composed with a translation in the plane, no fixed point); a **rotoreflection** (a rotation composed with a reflection in a plane perpendicular to the axis of the rotation); and the central inversion $-I$ (the case of the reflection composed with the rotation by $\pi$).

**The structure.** The translations form a normal abelian subgroup; $E(3)$ is the symmetry group of Euclidean geometry, homogeneous and null; the stabiliser of the origin is $\mathrm{O}(3)$, and the homogeneous space is $E(3)/\mathrm{O}(3)=\mathbb{R}^{3}$.

## The Geodesics, the Spheres and the Geometry

**The geodesics and the curvature.** The geodesics are the straight lines; the curvature is $0$; the exponential map at a point is a diffeomorphism and the parallel postulate holds (*Euclidean Geometry*). The geodesic spheres are the round spheres of *The Unit Sphere $S^{2}$*.

**The solids.** The unit sphere of area $4\pi$, the unit ball of volume $\tfrac{4\pi}{3}$; the regular polyhedra and their duals; the Gauss–Bonnet theorem for a convex polyhedron (Descartes): $\sum_v\bigl(2\pi-\sum_{\text{angles at }v}\alpha\bigr)=4\pi$; the solid angle of a cone is the area of its intersection with the unit sphere.

**The symmetry of the spheres.** $\mathrm{SO}(3)$ acts transitively on $S^{2}$ with stabiliser $\mathrm{SO}(2)$; the group $\mathrm{O}(3)$ preserves the Euclidean form and is the point group; the conformal group of the sphere $S^{3}$ (the one-point compactification of $\mathbb{R}^{3}$) is $\mathrm{O}(4,1)$.

**The lattice and the crystallographic groups.** The discrete subgroups of $E(3)$ are the crystallographic groups; the point groups are the finite subgroups of $\mathrm{O}(3)$, and the space groups are the extensions by the translations of a lattice. The three-dimensional lattices are classified by the Bravais lattices; this is the geometry of the crystals and of the discrete symmetries.

## The Analysis and the Comparison

**The analysis.** The differential, the gradient, the divergence, the curl and the Laplacian $\Delta=\partial_x^{2}+\partial_y^{2}+\partial_z^{2}$; the harmonic functions (the spherical harmonics of degrees $l$ on $S^{2}$); the Fourier transform (*Analysis on Linear Spaces*, *Fourier Analysis on Euclidean Spaces*).

**The Lorentzian comparison.** Replacing the form of inertia $(3,0)$ by that of inertia $(2,1)$ gives *The Lorentzian Space $\mathbb{R}^{2,1}$*; the same dimension with the signature $(3,1)$ is *The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$*.

**Summary.** $\mathbb{R}^{3}$ with the positive definite form of inertia $(3,0)$ is the flat complete simply connected space of curvature $0$; the isometry group is $E(3)=\mathbb{R}^{3}\rtimes\mathrm{O}(3)$ of dimension $6$; its direct isometries are translations, rotations and screws, its opposite isometries reflections, glide reflections, rotoreflections and the central inversion; its geodesics are the lines, its geodesic spheres are round spheres of area $4\pi r^{2}$.
