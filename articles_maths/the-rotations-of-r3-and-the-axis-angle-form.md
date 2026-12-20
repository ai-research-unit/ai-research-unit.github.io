# __The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form__

## Introduction

The rotation group $\mathrm{SO}(3)$ is the group of orientation-preserving linear isometries of $\mathbb{R}^{3}$. Every element other than the identity fixes a line, the axis, and is a rotation about it by an angle; this is the axis–angle form. This article treats the group, the axis–angle parametrisation, the Rodrigues formula, the conjugacy classes, the topology and the double cover by the unit quaternions. The space is *The n-Dimensional Real Vector Space* at $n=3$; the Lie algebra is *The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*; the metric is *The Euclidean Space $\mathbb{R}^{3}$*; the algebra on $\mathbb{R}^{4}$ is *Quaternions*.

## The Group

**Definition.** The rotation group is
$$
\mathrm{SO}(3)=\{R\in M_3(\mathbb{R}):R^{\mathsf T}R=I,\ \det R=1\}.
$$
It is the group of isometries of the Euclidean space $\mathbb{R}^{3}$ fixing the origin and preserving the orientation. It is a compact, connected Lie group of dimension $3$; it is isometric to $\mathbb{RP}^{3}$ and has $\pi_1=\mathbb{Z}/2$.

**The invariants.** Every $R\in\mathrm{SO}(3)$ has $\det R=1$, so its eigenvalues are $1$ and a pair $e^{\pm i\theta}$ (or $1,1,1$ for $R=I$ or $\theta=0$). The **angle** $\theta\in[0,\pi]$ is determined by
$$
\operatorname{tr}R=1+2\cos\theta .
$$

**Theorem (the axis).** Every $R\in\mathrm{SO}(3)$ has a fixed line: $Rv=v$ for some $v\neq0$.

*Proof.* The characteristic polynomial of $R$ has odd degree $3$, so it has a real root $\lambda$. Since $R$ is orthogonal, $|\lambda|=1$, so $\lambda=\pm1$. The product of the three eigenvalues is $\det R=1$; if $\lambda=-1$ were the only real root, the remaining pair would be $e^{\pm i\theta}$ and the determinant would be $-1$, a contradiction. Hence $1$ is an eigenvalue, and its eigenspace is the axis.

## The Axis–Angle Form

**The parametrisation.** A rotation is specified by a **unit axis** $n\in S^{2}$ and an **angle** $\theta\in[0,\pi]$, with the identifications $(n,0)\sim(n',0)$ (the identity) and $(n,\pi)\sim(-n,\pi)$ (a half-turn); the space of rotations is
$$
\mathrm{SO}(3)\cong\bigl(S^{2}\times[0,\pi]\bigr)/\sim\ \cong\ \mathbb{RP}^{3},
$$
the closed ball of radius $\pi$ with antipodal boundary identification.

**The Rodrigues formula.** For a unit vector $n$ and an angle $\theta$,
$$
R(n,\theta)=\exp(\theta[n]_{\times})=I+\sin\theta\,[n]_{\times}+(1-\cos\theta)[n]_{\times}^{2}
=\cos\theta\,I+(1-\cos\theta)\,nn^{\mathsf T}+\sin\theta\,[n]_{\times}.
$$
The formula gives the matrix of the rotation about $n$ by $\theta$ in the standard orientation; the sign of $\theta$ records the orientation.

**The quaternion form.** In the unit quaternions $S^{3}=\mathrm{SU}(2)$, a rotation is $q=\cos\tfrac\theta2+n\sin\tfrac\theta2$, and $q$ and $-q$ give the same rotation: the map
$$
\mathrm{SU}(2)\to\mathrm{SO}(3),\qquad q\mapsto\bigl(x\mapsto qxq^{-1}\bigr),
$$
is a surjective homomorphism of kernel $\{\pm1\}$, the **double cover**. The quaternion product is the multiplication in $\mathbb{H}$, cited to *Quaternions* and not developed here.

## Conjugacy and the Structure

**The conjugacy classes.** Two rotations are conjugate in $\mathrm{SO}(3)$ exactly when they have the same angle $\theta\in[0,\pi]$: the conjugation $R\mapsto SRS^{-1}$ rotates the axis, and the axes are all on one orbit under $\mathrm{SO}(3)$. The class of the angle $\theta$ is a two-sphere for $\theta\in(0,\pi)$ and a point for $\theta=0,\pi$. The class function is $\operatorname{tr}R=1+2\cos\theta$.

**The composition of rotations.** The product of two rotations is a rotation; the Euler angles give a chart of $\mathrm{SO}(3)$ on an open dense set, and the Haar measure in the axis–angle coordinates has density proportional to $\sin^{2}(\theta/2)$ times the spherical measure $d\sigma(n)$ on $S^{2}$. The group is not abelian: rotations about different axes do not commute, and $\mathrm{SO}(3)$ is simple (its Lie algebra simple, no nontrivial connected normal subgroup).

**The subgroups.** The rotations about a fixed axis form a subgroup $\mathrm{SO}(2)\subset\mathrm{SO}(3)$; the stabiliser of a point of $S^{2}$ under the action is a conjugate of $\mathrm{SO}(2)$; the homogeneous spaces are $\mathrm{SO}(3)/\mathrm{SO}(2)\cong S^{2}$ and $\mathrm{SO}(3)/I=\mathrm{SO}(3)$ (*The Unit Sphere $S^{2}$*).

## The Topology

**$\mathrm{SO}(3)\cong\mathbb{RP}^{3}$.** The map $S^{3}\to\mathrm{SO}(3)$, $q\mapsto$ the rotation, is a twofold cover and $q$ and $-q$ give the same rotation; hence $\mathrm{SO}(3)\cong S^{3}/\{\pm1\}=\mathbb{RP}^{3}$. The fundamental group is $\pi_1(\mathrm{SO}(3))=\mathbb{Z}/2$, and the universal cover is $S^{3}=\mathrm{SU}(2)$ (*The Compactifications of $\mathbb{R}^{n}$*, *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*).

**The consequences.** A loop in $\mathrm{SO}(3)$ representing the nontrivial element of $\pi_1$ is the path from $q$ to $-q$ in $S^{3}$, the full turn of a body about an axis; it is not contractible in $\mathrm{SO}(3)$, while its square is.

**The tangent space.** The tangent space at the identity is $\mathfrak{so}(3)$, identified with $\mathbb{R}^{3}$ by $v\mapsto[v]_{\times}$; the rotation group is the compact form of the simple Lie group of dimension $3$, with Killing form negative definite (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*).

**Summary.** $\mathrm{SO}(3)$ is the connected compact $3$-dimensional group of orientation-preserving isometries of $\mathbb{R}^{3}$; every element is $R(n,\theta)$ and fixes the axis $n$; the Rodrigues formula and the quaternion parametrisation $q=\cos\tfrac\theta2+n\sin\tfrac\theta2$ give the axis–angle form; the conjugacy classes are the spheres of the angles; the group is $\mathbb{RP}^{3}$ with $\pi_1=\mathbb{Z}/2$, covered twofold by $S^{3}=\mathrm{SU}(2)$.
