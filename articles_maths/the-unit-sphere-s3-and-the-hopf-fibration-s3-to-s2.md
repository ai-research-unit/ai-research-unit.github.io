# __The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$__

## Introduction

The unit sphere $S^{3}=\{z\in\mathbb{C}^{2}:|z_1|^{2}+|z_2|^{2}=1\}\subset\mathbb{R}^{4}$ is a compact connected simply connected three-manifold; it is the group of unit quaternions $\mathrm{Sp}(1)=\mathrm{SU}(2)$ and the total space of the Hopf fibration $S^{1}\to S^{3}\to S^{2}$. This article treats $S^{3}$ as a manifold and a Lie group (citing *Quaternions* for the product), the Hopf map and its fibre, the bundle structure, the quaternionic Hopf fibration cited, and the topology. The ambient space is *The Euclidean and Lorentzian Metrics on $\mathbb{R}^{4}$*; the base is *The Unit Sphere $S^{2}$*; the group actions are *The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*.

## The Sphere $S^{3}$

**Definition.** The **unit sphere** in $\mathbb{R}^{4}$ is
$$
S^{3}=\{x=(x_1,x_2,x_3,x_4)\in\mathbb{R}^{4}:x_1^{2}+x_2^{2}+x_3^{2}+x_4^{2}=1\};
$$
in complex coordinates $z=(z_1,z_2)\in\mathbb{C}^{2}$ it is $\{|z_1|^{2}+|z_2|^{2}=1\}$. It is a compact smooth manifold of dimension $3$ without boundary, embedded in $\mathbb{R}^{4}$ as the boundary of the closed unit ball.

**The charts and the metric.** The **stereographic projection** from a point gives two charts $S^{3}\setminus\{p\}\to\mathbb{R}^{3}$; the round metric of constant curvature $1$ has volume $2\pi^{2}$ and the geodesics are the great circles. The **Hopf coordinates** $(\eta,\xi_1,\xi_2)$ give
$$
ds^{2}=d\eta^{2}+\cos^{2}\eta\,d\xi_1^{2}+\sin^{2}\eta\,d\xi_2^{2},\qquad \eta\in[0,\pi/2],
$$
the coordinates adapted to the Hopf fibration.

**The Euler characteristic.** $S^{3}=e^{0}\cup e^{3}$, so $\chi(S^{3})=0$ and $S^{3}$ is parallelisable: it has a global frame of three tangent vector fields (the left-invariant fields of the group structure).

**The topology.** $S^{3}$ is simply connected, $\pi_1(S^{3})=0$; $H_0(S^{3};\mathbb{Z})=H_3(S^{3};\mathbb{Z})=\mathbb{Z}$ and $H_1=H_2=0$; $\pi_2(S^{3})=0$, $\pi_3(S^{3})=\mathbb{Z}$ (the degree), and the higher groups are those of the stable stems. By the Poincaré conjecture (the $3$-dimensional cases proved by Perelman, cited), a closed simply connected $3$-manifold is $S^{3}$.

**The antipodal map.** $x\mapsto -x$ is an isometry of degree $(-1)^{4}=-1$, orientation-reversing (the dimension is odd, $3$), and fixed-point free; the quotient is $\mathbb{RP}^{3}$ (*The Compactifications of $\mathbb{R}^{n}$*).

## The Group of Unit Quaternions

**The group structure.** The unit quaternions $\{q\in\mathbb{H}:|q|=1\}$ are closed under multiplication: they form the group
$$
S^{3}=\mathrm{Sp}(1)=\mathrm{SU}(2),
$$
of dimension $3$, compact and simply connected; the multiplication and the inverse are smooth, so $S^{3}$ is a Lie group. The quaternion algebra and its multiplication are *Quaternions*; only the group action on $S^{3}$ (by left/right translation) is used here.

**The action on $\mathbb{R}^{4}$ and on $\mathbb{R}^{3}$.** Left multiplication by $q\in S^{3}$ is an orthogonal map of $\mathbb{R}^{4}\cong\mathbb{H}$; the conjugation $x\mapsto qxq^{-1}$ on $\operatorname{Im}\mathbb{H}\cong\mathbb{R}^{3}$ is a rotation, giving the surjective homomorphism
$$
S^{3}=\mathrm{SU}(2)\to\mathrm{SO}(3),\qquad \ker=\{\pm1\},
$$
the double cover of *The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*. The Lie algebra is $\mathfrak{su}(2)\cong\mathfrak{so}(3)$.

**The subgroups.** The circle subgroup $\{e^{it}\}\subset S^{3}$ ($t\in\mathbb{R}$); the stabiliser of a point of $S^{2}$ under the conjugation action is a circle; $S^{3}$ acts transitively on $S^{2}$ with stabiliser $S^{1}$, so $S^{2}\cong S^{3}/S^{1}$.

## The Hopf Fibration

**The Hopf map.** Define
$$
h:S^{3}\longrightarrow S^{2}\subset\mathbb{R}^{3},\qquad
h(z_1,z_2)=\bigl(2\operatorname{Re}(z_1\bar z_2),\ 2\operatorname{Im}(z_1\bar z_2),\ |z_1|^{2}-|z_2|^{2}\bigr),
$$
equivalently, in quaternion notation, $h(x)=xix^{-1}$ for $x\in S^{3}\subset\mathbb{H}$ (an imaginary unit). The map is well defined and continuous, and $|h(z)|=1$ since $|h(z)|^{2}=(|z_1|^{2}+|z_2|^{2})^{2}=1$.

**Proposition (a fibre bundle with fibre $S^{1}$).** For every point $y\in S^{2}$ the fibre $h^{-1}(y)$ is a circle, and $h$ is a locally trivial bundle with fibre $S^{1}$:
$$
S^{1}\to S^{3}\xrightarrow{\ h\ }S^{2}.
$$

*Proof.* The map is the quotient by the circle action $\lambda\cdot(z_1,z_2)=(\lambda z_1,\lambda z_2)$ of $\lambda\in S^{1}\subset\mathbb{C}$: $h$ is invariant under the action, and the orbit of every point is the fibre. The action is free (if $\lambda z=z$ with $z\neq0$ then $\lambda=1$) and proper, so the quotient is a manifold and $h$ is a principal $S^{1}$-bundle; via stereographic projection over the two hemispheres the bundle is trivialised by $(z_1,z_2)\mapsto$ (direction, fibre phase).

**The Euler class and the Chern number.** The bundle $S^{3}\to S^{2}$ is the unit sphere bundle of the tautological line bundle over $S^{2}=\mathbb{CP}^{1}$; its Euler class (first Chern class) is the generator of $H^{2}(S^{2};\mathbb{Z})=\mathbb{Z}$, with first Chern number $\pm1$; the Hopf map has Hopf invariant $1$.

**The nontriviality.** The bundle is not trivial: $\pi_1(S^{3})=0$ while $\pi_1(S^{2}\times S^{1})=\mathbb{Z}$, so $S^{3}$ is not homeomorphic to $S^{2}\times S^{1}$; the Hopf fibration is the basic example of a nontrivial principal $S^{1}$-bundle.

## The Quaternionic and Complex Hopf Fibrations

**The quaternionic Hopf fibration.** The same construction with $\mathbb{H}$ and $\mathbb{HP}^{1}\cong S^{4}$ gives the fibration $S^{3}\to S^{7}\to S^{4}$, with fibre the unit sphere of $\mathbb{H}$ and total space $S^{7}$; the base is the quaternionic projective line $\mathbb{HP}^{1}=S^{4}$, cited (*Quaternions*, *Projective Spaces over the Division Algebras*).

**The family.** With $\mathbb{C}$ (dimension $1$) the Hopf bundle is $S^{1}\to S^{3}\to S^{2}=\mathbb{CP}^{1}$; with $\mathbb{H}$ (dimension $2$) it is $S^{3}\to S^{7}\to S^{4}=\mathbb{HP}^{1}$; the real case $S^{0}\to S^{1}\to S^{1}$ is the double cover of the circle of *The Double Cover $S^{1}\to\mathbb{RP}^{1}$*; the octonionic case $S^{7}\to S^{15}\to S^{8}=\mathbb{OP}^{1}$ is cited. These are the four Hopf fibrations of the normed division algebras.

**The Euler characteristic.** For any fibration by $S^{1}$ the Euler characteristic is multiplicative: $\chi(S^{3})=\chi(S^{1})\chi(S^{2})=0$, consistent with $\chi(S^{3})=0$.

**Summary.** $S^{3}\subset\mathbb{R}^{4}$ is the compact simply connected parallelisable $3$-manifold with the homology of the $3$-sphere, the unit quaternion group $\mathrm{Sp}(1)=\mathrm{SU}(2)$; it is the total space of the Hopf fibration $S^{1}\to S^{3}\to S^{2}$, the quotient by the diagonal circle action with Hopf invariant $1$; the same construction gives the quaternionic Hopf fibration $S^{3}\to S^{7}\to S^{4}$; $S^{3}$ covers $\mathrm{SO}(3)$ twofold.
