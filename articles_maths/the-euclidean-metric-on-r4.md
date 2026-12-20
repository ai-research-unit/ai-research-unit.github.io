# __The Euclidean Metric on $\mathbb{R}^{4}$__

## Introduction

The Euclidean metric on $\mathbb{R}^{4}$ is the positive definite symmetric form of inertia $(4,0)$; its isometry group is the Euclidean group $\mathbb{R}^{4}\rtimes\mathrm{O}(4)$ and its rotation group is $\mathrm{SO}(4)$, whose Lie algebra is $\mathfrak{so}(3)\oplus\mathfrak{so}(3)$. This article treats the metric, the orthogonal group, the rotations and the isometry group. The space is *The n-Dimensional Real Vector Space* at $n=4$; the form classification is *The Bilinear and Quadratic Forms on $\mathbb{R}^{4}$*; the hyperbolic case is *The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*; the Lorentzian metric is *The Lorentzian Metric on $\mathbb{R}^{3,1}$*.

## The Metric and the Orthogonal Group

**The metric.** The **Euclidean inner product** on $\mathbb{R}^{4}$ is
$$
\langle x,y\rangle=x_{1}y_{1}+x_{2}y_{2}+x_{3}y_{3}+x_{4}y_{4},
$$
the symmetric form $I_{4}$ of inertia $(4,0)$; the **norm** is $\|x\|=\sqrt{\langle x,x\rangle}$, and $(\mathbb{R}^{4},\langle\cdot,\cdot\rangle)$ is the flat Euclidean space of dimension $4$.

**The orthogonal group.** $\mathrm{O}(4)=\{A\in\mathrm{GL}_{4}(\mathbb{R}):A^{T}A=I\}$ is the isometry group of the form, a compact Lie group of dimension $6$ with two components given by $\det A=\pm1$; $\mathrm{SO}(4)=\{A:\det A=1\}$ is the identity component, the group of rotations, dimension $6$, connected.

**The Lie algebra.** $\mathfrak{so}(4)=\{X:X^{T}=-X\}$ is $6$-dimensional; the Killing form is $B(X,Y)=2\operatorname{tr}(XY)$, negative definite on the compact form. The identification with $\Lambda^{2}(\mathbb{R}^{4})^{*}$ through the metric gives the split into the self-dual and anti-self-dual halves:
$$
\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3),
$$
the compact real form of the complexification $\mathfrak{so}(4)\otimes\mathbb{C}\cong\mathfrak{so}(3,\mathbb{C})\oplus\mathfrak{so}(3,\mathbb{C})$ (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

**The universal cover.** $\mathrm{Spin}(4)=\mathrm{SU}(2)\times\mathrm{SU}(2)\to\mathrm{SO}(4)$ is the double cover; a rotation is a pair $(q_{1},q_{2})$ of unit quaternions acting by $x\mapsto q_{1}x q_{2}^{-1}$, and the pairs $(q_{1},q_{2})$ and $(-q_{1},-q_{2})$ give the same rotation. The isoclinic rotations are those with $q_{1}=q_{2}$ or $q_{1}=q_{2}^{-1}$ (or the left and right actions): the two families of planes.

## The Rotations and the Isometry Group

**The rotations.** An element of $\mathrm{SO}(4)$ has two rotation angles $\theta_{1},\theta_{2}$ (in the two invariant planes); the rotation is **isoclinic** when $|\theta_{1}|=|\theta_{2}|$. The rotations by the two angles act independently on the two self-dual and anti-self-dual $3$-spaces of $\Lambda^{2}(\mathbb{R}^{4})$.

**The isometry group.** The full isometry group of the Euclidean $\mathbb{R}^{4}$ is the semidirect product
$$
\mathrm{Isom}(\mathbb{R}^{4})=\mathbb{R}^{4}\rtimes\mathrm{O}(4),
$$
translations and orthogonal maps; the orientation-preserving isometries are $\mathbb{R}^{4}\rtimes\mathrm{SO}(4)$.

**The metric facts.** The geodesics are the straight lines; the distance is $\sqrt{\sum(x_{i}-y_{i})^{2}}$; the sphere $S^{3}$ of radius $1$ has volume $2\pi^{2}$ and the unit ball $\pi^{2}/2$; the isometry group acts transitively on the spheres and on the orthonormal frames (*The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*).

**Summary.** The Euclidean metric on $\mathbb{R}^{4}$ is the positive definite form of inertia $(4,0)$; the isometry group is $\mathbb{R}^{4}\rtimes\mathrm{O}(4)$, the rotation group $\mathrm{SO}(4)$ of dimension $6$ with Lie algebra $\mathfrak{so}(4)=\mathfrak{so}(3)\oplus\mathfrak{so}(3)$ and universal cover $\mathrm{SU}(2)\times\mathrm{SU}(2)$; a rotation has two angles, with the isoclinic case when they are equal in absolute value.
