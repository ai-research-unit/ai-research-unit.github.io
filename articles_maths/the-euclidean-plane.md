# __The Euclidean Plane__

## Introduction

The Euclidean plane is $\mathbb{R}^{2}$ with the positive definite symmetric bilinear form of inertia $(2,0)$, the inner product $\langle u,v\rangle=u_1v_1+u_2v_2$. This article treats the metric, the norm and the distance, the isometry group and the classification of its elements, the geodesics and the geometry. The space itself is *The n-Dimensional Real Vector Space* at $n=2$; the forms are *Bilinear Forms*; the area form is *The Oriented Area Form and the Cross Product on $\mathbb{R}^{2}$*; the complex structures are *The Complex Structures on $\mathbb{R}^{2}$*; the invariant metric is the companion article *The Lorentzian Plane*; the general geometry is *Euclidean Geometry*.

## The Metric

**Definition.** The **Euclidean inner product** is $\langle u,v\rangle=u_1v_1+u_2v_2$, a symmetric positive definite bilinear form of inertia $(2,0)$; the **norm** is $\lVert u\rVert=\sqrt{\langle u,u\rangle}$ and the **distance** is $d(u,v)=\lVert u-v\rVert$. The metric is flat (curvature $0$) and complete.

**The coordinates.** In the standard coordinates $(x,y)$ the metric is $g=dx^{2}+dy^{2}$. The **polar coordinates** $(r,\theta)$ have $x=r\cos\theta$, $y=r\sin\theta$, $r>0$, and $g=dr^{2}+r^{2}d\theta^{2}$. The **unit circle** $S^{1}=\{r=1\}$ is the sphere of *The Topology of $\mathbb{R}^{n}$* at $n=2$.

**The metric linear structure.** The form is a structure on the space and is not a product: no multiplication of vectors is defined. The area form $\omega(u,v)=\det(u,v)$ is the alternating companion of the metric; with the Euclidean form and the orientation, $\omega(u,v)=\langle Ju,v\rangle$ with $J$ the rotation by $\pi/2$ (*The Oriented Area Form and the Cross Product on $\mathbb{R}^{2}$*, *The Complex Structures on $\mathbb{R}^{2}$*).

## The Isometry Group

**Definition.** An **isometry** of the Euclidean plane is a map $f:\mathbb{R}^{2}\to\mathbb{R}^{2}$ preserving distances; it is then $f(x)=Ax+b$ with $A\in\mathrm{O}(2)$ and $b\in\mathbb{R}^{2}$. The group is the semidirect product
$$
E(2)=\mathbb{R}^{2}\rtimes\mathrm{O}(2),\qquad \dim E(2)=3,
$$
with $\mathrm{O}(2)=\{A:A^{\mathsf T}A=I\}$ the orthogonal group of the form; the subgroup of orientation-preserving isometries is $E^{+}(2)=\mathbb{R}^{2}\rtimes\mathrm{SO}(2)$, of index $2$.

**The point group.** $\mathrm{O}(2)$ consists of the rotations $R_\theta$ ($\theta\in\mathbb{R}$, a circle $\mathrm{SO}(2)\cong S^{1}$) and the reflections $r_\theta$ in the lines through the origin, $r_\theta=\operatorname{diag}(1,-1)$ in a suitable rotated basis; $\det R_\theta=1$, $\det r_\theta=-1$. The general isometry is a rotation or a translation composed with such an $A$; the subgroup $\mathrm{O}(2)$ fixes the origin and is the **point group** (*The Classical Groups of $\mathbb{R}^{2}$*).

**The isometries in the complex notation.** With $\mathbb{R}^{2}=\mathbb{C}$, the orientation-preserving isometries are $z\mapsto \alpha z+\beta$ with $|\alpha|=1$ ($\alpha=e^{i\theta}$); the orientation-reversing ones are $z\mapsto \alpha\bar z+\beta$ with $|\alpha|=1$. The form of the isometry is the Euclidean distance, and the similarity group (allowing dilation) is $z\mapsto \alpha z+\beta$ with $\alpha\neq0$.

## The Classification of the Isometries

**Theorem.** An orientation-preserving isometry of the Euclidean plane is a **translation**, a **rotation** about a point, or the identity; an orientation-reversing isometry is a **reflection** in a line or a **glide reflection**.

*Proof sketch.* Write $f(x)=Ax+b$ with $A\in\mathrm{SO}(2)=R_\theta$. If $\theta=0$, $f$ is the translation $x\mapsto x+b$. If $\theta\neq0$, $A-I$ is invertible and $f$ has the unique fixed point $c=(I-A)^{-1}b$; the translate $x\mapsto x-c$ puts $f$ in the form $y\mapsto Ay$, a rotation about $c$. For $A\in\mathrm{O}(2)\setminus\mathrm{SO}(2)$ the linear part is a reflection $r_\theta$; the fixed set of $f$ is a line if $f$ is a reflection (the component of $b$ along the axis vanishes) and is empty if not, in which case $f$ is the glide reflection $x\mapsto r_\theta x+b$ with a nonzero component along the axis and $f^{2}$ a translation.

**The table of the isometries.** The direct isometries: the identity; a translation (no fixed point, when $b\neq0$ and $\theta=0$); a rotation (one fixed point, angle $\theta\neq0$). The opposite isometries: a reflection (fixed line); a glide reflection (no fixed point, its square a translation).

**The conjugacy.** Two rotations with the same angle are conjugate by a translation; two reflections in lines meeting at an angle $\alpha$ compose to a rotation by $2\alpha$; a reflection and a rotation compose to a reflection.

## The Geodesics and the Geometry

**The geodesics.** The geodesics of the flat metric are the straight lines $t\mapsto x+tv$; the geodesic distance is the Euclidean distance; the geodesic spheres are the circles. The metric is flat: the Gaussian curvature is $0$, and the parallel postulate holds (*Euclidean Geometry*).

**The triangles.** The sum of the angles of a triangle is $\pi$; the Pythagorean theorem holds, $\lVert u+v\rVert^{2}=\lVert u\rVert^{2}+\lVert v\rVert^{2}$ for orthogonal $u,v$; the area of the triangle is $\tfrac12|\det(u,v)|$ (*The Oriented Area Form and the Cross Product on $\mathbb{R}^{2}$*).

**The symmetry.** The group $E(2)$ is the full isometry group; the plane is homogeneous (the translations) and isotropic (the rotations about a point); the stabiliser of a point is $\mathrm{O}(2)$ and the stabiliser of a line is the group generated by the reflection in the line and the translations along it.

**The complex structure.** The rotation $J$ by $\pi/2$ is an isometry and an orthogonal complex structure; the rotations about a point are the one-parameter group $e^{tJ}$; the conformal group of the plane is the larger Möbius group (*Conformal Geometry*), of which the Euclidean similarities are the affine part.

**Summary.** The Euclidean plane is $\mathbb{R}^{2}$ with the positive definite form of inertia $(2,0)$; its isometry group is $E(2)=\mathbb{R}^{2}\rtimes\mathrm{O}(2)$, generated by translations and the point group $\mathrm{O}(2)$; its isometries are the translations, rotations, reflections and glide reflections; its geodesics are the lines; the curvature is $0$ and the complex structure of the area form is the rotation by $\pi/2$.
