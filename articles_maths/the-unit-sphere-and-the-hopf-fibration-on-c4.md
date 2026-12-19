# __The Unit Sphere and the Hopf Fibration on $\mathbb{C}^4$__

## Introduction

This article treats the unit sphere $S^7\subset\mathbb{C}^4$ and the **Hopf map**
$$
h:S^7\longrightarrow\mathbb{CP}^3,\qquad h(Q)=[Q_t:Q_x:Q_y:Q_z],
$$
which sends a unit vector to the complex line it spans. The map is a principal circle bundle with fibre $S^1$, base $\mathbb{CP}^3$ and total space $S^7$, and it is the boundary map of the projective compactification of $\mathbb{C}^4$.

The article computes the bundle, the homotopy exact sequence, the first Chern class and Euler class; the quaternionic Hopf fibration $S^3\to S^7\to S^4$; the twistor fibration $\mathbb{CP}^3\to S^4$; and the CR structure of $S^7$. The topology of the space is *The Topology of $\mathbb{C}^4$*; the compactifications are *The Compactifications of $\mathbb{C}^4$*; the projective space is *The Complex Projective Space $\mathbb{CP}^3$*; the general theory is *Homotopy Groups and Fibrations* and *Characteristic Classes*.

**The Hopf map is the circle bundle whose total space is the sphere $S^7$ and whose base is $\mathbb{CP}^3$.** Its characteristic class is the first Chern class of the tautological line bundle $\mathcal{O}(-1)$; the total space is simply connected, the base has $\pi_2=\mathbb{Z}$, and the bundle is non-trivial because its first Chern class is $-H\neq0$.

## The Unit Sphere

**$S^7$ is a compact, connected, simply connected seven-dimensional manifold; it is not a Lie group.**

**Definition.** The **unit sphere** is
$$
S^7=\{Q\in\mathbb{C}^4:\lVert Q\rVert=1\}.
$$

**Proposition (the manifold and its invariants).** $S^7$ is a compact, connected, simply connected smooth manifold of dimension $7$, with
$$
H_0(S^7;\mathbb{Z})=H_7(S^7;\mathbb{Z})=\mathbb{Z},\qquad H_k(S^7;\mathbb{Z})=0\quad(0<k<7),
$$
and
$$
\pi_1(S^7)=\cdots=\pi_6(S^7)=0,\qquad \pi_7(S^7)=\mathbb{Z}.
$$

*Proof.* $S^7$ is closed and bounded in $\mathbb{R}^8$, hence compact; it is connected and simply connected for dimension at least $2$; the cell decomposition $S^7=e^0\cup e^7$ gives the homology; Hurewicz gives $\pi_7(S^7)\cong H_7(S^7)=\mathbb{Z}$.

**Proposition (the unitary action).** $\mathrm{U}(4)$ acts transitively on $S^7$ by $A\cdot Q=AQ$; the stabiliser of $e_t=(1,0,0,0)$ is
$$
\left\{\begin{pmatrix}1&0\\0&B\end{pmatrix}:B\in\mathrm{U}(3)\right\}\cong\mathrm{U}(3).
$$
Hence $S^7\cong\mathrm{U}(4)/\mathrm{U}(3)$ as a homogeneous space. The special unitary group $\mathrm{SU}(4)$ acts transitively with stabiliser $\mathrm{SU}(3)$, and $S^7\cong\mathrm{SU}(4)/\mathrm{SU}(3)$.

*Proof.* Every unit vector is the first column of a unitary matrix; a unitary matrix fixing $e_t$ has first column $e_t$ and its remaining block unitary. The same for determinant one, where the stabiliser is the block $\operatorname{diag}(1,B)$ with $\det B=1$.

**Remark (not a Lie group).** The sphere $S^7$ is parallelizable, but it is not a Lie group: the only spheres that are Lie groups are $S^0$, $S^1$ and $S^3$. **The complex structure on $\mathbb{C}^4$ does not give a multiplication on $S^7$; the octonion multiplication on $\mathbb{R}^8$ is not associative and does not descend to a group structure on $S^7$.**

## The Hopf Map

**The Hopf map $h:S^7\to\mathbb{CP}^3$ is a principal $S^1$-bundle; its fibre over a line is the circle of unit vectors on that line.**

**Definition.** For $Q\in S^7$, the **Hopf map** is
$$
h(Q)=[Q_t:Q_x:Q_y:Q_z]\in\mathbb{CP}^3.
$$

**Proposition (well defined and surjective).** The map $h$ is well defined, smooth and surjective; the fibre over a line $L\subset\mathbb{C}^4$ is $L\cap S^7$, a circle.

*Proof.* If $Q$ and $Q'$ are unit vectors on the same complex line, $Q'=\lambda Q$ with $\lvert\lambda\rvert=1$, so they define the same projective point; every projective point has a unit representative, so $h$ is surjective. The unit vectors on a complex line form a circle.

**Theorem (the bundle).** $h:S^7\to\mathbb{CP}^3$ is a locally trivial principal bundle with structure group $S^1$ acting by scalar multiplication. The associated complex line bundle is the tautological bundle $\mathcal{O}(-1)\to\mathbb{CP}^3$, and the fibration is classified by its first Chern class $c_1(\mathcal{O}(-1))=-H$, where $H$ generates $H^2(\mathbb{CP}^3;\mathbb{Z})\cong\mathbb{Z}$.

*Proof.* Local sections are given by choosing unit representatives in a chart; the transition functions are the ratios of the coordinates, which are $S^1$-valued and give the tautological line bundle. The first Chern class of the tautological bundle on $\mathbb{CP}^n$ is $-H$, the negative of the hyperplane class; see *Characteristic Classes*.

**Proposition (the long exact sequence).** The homotopy exact sequence of the fibration gives
$$
\pi_k(S^1)\longrightarrow\pi_k(S^7)\longrightarrow\pi_k(\mathbb{CP}^3)\longrightarrow\pi_{k-1}(S^1),
$$
hence
$$
\pi_2(\mathbb{CP}^3)\cong\mathbb{Z},\qquad \pi_3(\mathbb{CP}^3)\cong\pi_3(S^7)=0,\qquad
\pi_k(\mathbb{CP}^3)\cong\pi_k(S^7)\quad(k\ge4),
$$
with $\pi_1(\mathbb{CP}^3)=0$.

*Proof.* $\pi_k(S^1)=0$ for $k\ge2$ and $\pi_1(S^1)=\mathbb{Z}$; $\pi_1(S^7)=0$ and $\pi_2(S^7)=0$; the sequence gives $\pi_2(\mathbb{CP}^3)\cong\pi_1(S^1)=\mathbb{Z}$ and the stated isomorphisms for $k\ge3$.

**Remark (the Hopf invariant and the Euler class).** The bundle has a non-trivial Euler class $e=-H\in H^2(\mathbb{CP}^3;\mathbb{Z})$; its restriction to a projective line $\mathbb{CP}^1\subset\mathbb{CP}^3$ is $-1$, so the bundle is non-trivial. **This is the obstruction to a continuous choice of a unit vector on every complex line.**

## The Quaternionic Hopf Fibration

**Under $\mathbb{C}^4\cong\mathbb{H}^2$, the sphere $S^7$ is the unit sphere of $\mathbb{H}^2$, and the quaternionic Hopf map $S^7\to\mathbb{HP}^1=S^4$ has fibre $S^3$.**

**Proposition (the quaternionic reading).** Write a vector $Q\in\mathbb{C}^4$ as a pair $(q_1,q_2)\in\mathbb{H}^2$ using the identification $\mathbb{C}^4\cong\mathbb{H}^2$ as real vector spaces, with $\mathbb{H}=\mathbb{C}\oplus j\mathbb{C}$ and $j$ the quaternionic antilinear structure of *The Quaternionic Structure on $\mathbb{C}^4$*. Then the quaternionic Hopf map
$$
h_{\mathbb{H}}:S^7\longrightarrow\mathbb{HP}^1\cong S^4,\qquad (q_1,q_2)\longmapsto[q_1:q_2],
$$
is a principal $S^3$-bundle with fibre $S^3$ and base $S^4$.

*Proof.* The group $\mathrm{Sp}(2)$ acts transitively on the unit sphere of $\mathbb{H}^2$ with stabiliser $\mathrm{Sp}(1)=S^3$, so the quotient is $\mathbb{HP}^1\cong S^4$; the map is the quotient by right quaternionic scalar multiplication. The total space is $S^7$.

**Remark (two fibrations on $S^7$).** The same sphere carries the circle bundle $S^1\to S^7\to\mathbb{CP}^3$ and the three-sphere bundle $S^3\to S^7\to S^4$. **The first is the complex Hopf fibration; the second is the quaternionic Hopf fibration, and the second factors through the first by the fibration $\mathbb{CP}^3\to S^4$ with fibre $\mathbb{CP}^1$.**

## The Twistor Fibration and the CR Structure

**The projective space $\mathbb{CP}^3$ fibres over $S^4$ with fibre $\mathbb{CP}^1$; the sphere $S^7$ is the boundary of the ball and carries the CR structure induced by its complex tangencies.**

**Theorem (the twistor fibration).** There is a fibration
$$
\mathbb{CP}^3\longrightarrow S^4=\mathbb{HP}^1
$$
with fibre $\mathbb{CP}^1=S^2$, the twistor fibration. Its total space is the projectivisation of the quaternionic rank-two space; the fibre over a quaternionic line is the complex projective line of complex lines inside it.

*Proof.* A quaternionic line in $\mathbb{H}^2$ is a complex two-dimensional subspace of $\mathbb{C}^4$ stable under the quaternionic structure $j$; the complex lines inside it form a $\mathbb{CP}^1$. The map is the quotient by the right quaternionic scalar action, and local triviality follows from the local sections of the quaternionic Hopf bundle. See *Twistor Spaces and the Hermitian Structure of a Conformal Manifold*.

**Proposition (the CR structure).** The sphere $S^7=\partial B^4$ has a distinguished complex distribution
$$
\xi_q=(T_qS^7)\cap J(T_qS^7),
$$
of real dimension $6$ (the complex tangencies), with the Levi form induced by the defining function $\rho(Q)=\lVert Q\rVert^2-1$. The Levi form is positive definite on $\xi$, so $S^7$ is strictly pseudoconvex.

*Proof.* The complex tangent space at $q\in S^7$ is the largest $J$-invariant subspace of $T_qS^7$; for the sphere it has complex dimension $3$ (real dimension $6$), equal to the kernel of the contact form $\alpha=\operatorname{Im}\sum_\mu\bar Q_\mu\,dQ_\mu$. The Levi form is the restriction of the Kähler form of $\mathbb{C}^4$ to $\xi$, hence positive definite.

**Remark (the Hopf bundle as a contact fibration).** The Hopf fibration $S^1\to S^7\to\mathbb{CP}^3$ is the Reeb fibration of the contact form $\alpha$; its fibres are the orbits of the $S^1$-action, and the quotient $\mathbb{CP}^3$ inherits the Fubini–Study Kähler form as $d\alpha$. **The CR structure of $S^7$ and the symplectic structure of $\mathbb{CP}^3$ are two readings of the same contact form.**

## Summary

- $S^7$ is a compact simply connected seven-manifold, with $\pi_7=\mathbb{Z}$, not a Lie group, and $S^7\cong\mathrm{U}(4)/\mathrm{U}(3)\cong\mathrm{SU}(4)/\mathrm{SU}(3)$.
- The Hopf map $h:S^7\to\mathbb{CP}^3$ is a principal $S^1$-bundle, the unit circle bundle of $\mathcal{O}(-1)$, with $\pi_2(\mathbb{CP}^3)=\mathbb{Z}$ and $c_1=-H$.
- Under $\mathbb{C}^4\cong\mathbb{H}^2$, there is a quaternionic Hopf fibration $S^3\to S^7\to S^4$.
- $\mathbb{CP}^3$ fibres over $S^4$ with fibre $\mathbb{CP}^1$ (the twistor fibration).
- $S^7$ has the CR structure of the strictly pseudoconvex boundary of the ball, with contact form $\alpha=\operatorname{Im}\sum_\mu\bar Q_\mu dQ_\mu$ and Reeb fibration the Hopf bundle.

## Summary of Notation

| symbol | meaning |
|---|---|
| $h:S^7\to\mathbb{CP}^3$ | the complex Hopf map, $h(Q)=[Q]$ |
| $h_{\mathbb{H}}:S^7\to S^4$ | the quaternionic Hopf map |
| $\mathcal{O}(-1)$ | the tautological line bundle, first Chern class $-H$ |
| $\xi$ | the complex tangency distribution of $S^7$ |
| $\alpha$ | the contact form on $S^7$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Topology of $\mathbb{C}^4$](the-topology-of-c4.html), for the sphere and the ball.
- [The Compactifications of $\mathbb{C}^4$](the-compactifications-of-c4.html), for the role of the Hopf map in the projective compactification.
- [The Complex Projective Space $\mathbb{CP}^3$](the-complex-projective-space-cp3.html), for the base of the Hopf map.
- [The Quaternionic Structure on $\mathbb{C}^4$](the-quaternionic-structure-on-c4.html), for the quaternionic fibration.
- [The Unit Sphere and the Hopf Fibration](the-unit-sphere-and-the-hopf-fibration.html), for the dimension-two analogue.
