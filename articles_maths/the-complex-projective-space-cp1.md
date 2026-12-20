# __The Complex Projective Space $\mathbb{CP}^{1}$__

## Introduction

This article treats the complex projective line $\mathbb{CP}^{1}$: homogeneous coordinates, the two affine charts, the identification with $\operatorname{Gr}(1,2)$ and with the Riemann sphere $S^{2}$, the cell decomposition and homology, the tautological line bundle and the Hopf fibration $S^{1}\to S^{3}\to\mathbb{CP}^{1}$, the Fubini–Study metric, and the Möbius transformations $\mathrm{PSL}_{2}(\mathbb C)$. The space is *The Complex Two-Dimensional Space*; the sphere is *The Unit Sphere and the Hopf Fibration*; the Grassmannian is *The Grassmannians of $\mathbb{C}^{2}$*. The general theory is *Projective Geometry*, *The Riemann Sphere* and *Möbius Transformations*.

**$\mathbb{CP}^{1}$ is the space of complex lines in $\mathbb C^{2}$, a compact Riemann surface of genus $0$, diffeomorphic to $S^{2}$; its holomorphic automorphism group is $\mathrm{PSL}_{2}(\mathbb C)$.**

## Homogeneous Coordinates and Charts

**Two affine charts $\mathbb C$ cover $\mathbb{CP}^{1}$, and their intersection is $\mathbb C^{*}$.**

**Definition.** The **complex projective line** is
$$
\mathbb{CP}^{1}=(\mathbb C^{2}\setminus\{0\})/\mathbb C^{*}=\{[Q_{1}:Q_{2}]\}.
$$
The affine charts are $U_{1}=\{[Q]:Q_{1}\neq0\}\cong\mathbb C$ with coordinate $z=Q_{2}/Q_{1}$, and $U_{2}=\{[Q]:Q_{2}\neq0\}\cong\mathbb C$ with coordinate $w=Q_{1}/Q_{2}=1/z$; the transition is $w=1/z$ on $\mathbb C^{*}$.

**Proposition.** $\mathbb{CP}^{1}$ is covered by $U_{1}\cong\mathbb C$ and $U_{2}\cong\mathbb C$, and is the one-point compactification of $\mathbb C$: the point $[1:0]$ is the point at infinity, and $\mathbb{CP}^{1}=\mathbb C\cup\{\infty\}$.

*Proof.* Every point with $Q_{1}\neq0$ is uniquely $[1:Q_{2}/Q_{1}]$; every point with $Q_{2}\neq0$ and $Q_{1}=0$ is $[0:1]$, the single point added to $U_{1}$. The transition $w=1/z$ is holomorphic on $\mathbb C^{*}$.

## Topology and the Hopf Fibration

**$\mathbb{CP}^{1}$ is homeomorphic to $S^{2}$, with cells in real dimensions $0$ and $2$; the Hopf fibration $S^{1}\to S^{3}\to\mathbb{CP}^{1}$ exhibits $S^{3}$ as a circle bundle over the sphere.**

**Theorem (topology).** There is a cell decomposition $\mathbb{CP}^{1}=\mathbb C^{0}\sqcup\mathbb C^{1}$ with cells in real dimensions $0$ and $2$; hence
$$
H_{k}(\mathbb{CP}^{1};\mathbb Z)=\begin{cases}\mathbb Z,&k=0,2,\\0,&\text{otherwise},\end{cases}
\qquad \chi(\mathbb{CP}^{1})=2.
$$
As a topological space $\mathbb{CP}^{1}\cong S^{2}$, by stereographic projection from the point at infinity.

*Proof.* The decomposition is the one-point compactification of $\mathbb C$: one point and one $2$-cell, giving the homology and Euler characteristic. Stereographic projection identifies the one-point compactification of $\mathbb C$ with $S^{2}$.

**Theorem (the Hopf fibration).** The quotient of the unit sphere $S^{3}\subset\mathbb C^{2}$ by the free circle action $e^{i\theta}\cdot Q=e^{i\theta}Q$ is $\mathbb{CP}^{1}$:
$$
S^{1}\longrightarrow S^{3}\longrightarrow\mathbb{CP}^{1}.
$$
The unit circle bundle of the tautological line bundle $\mathcal O(-1)$ is $S^{3}$, and $c_{1}(\mathcal O(-1))=-1$.

*Proof.* Two unit vectors span the same complex line iff they differ by a phase, giving the base $\mathbb{CP}^{1}=\operatorname{Gr}(1,2)$; the unit vectors in the tautological fibre form $S^{3}$. The Chern class is the negative of the hyperplane class by the standard normalisation.

## Fubini–Study Metric and Möbius Transformations

**The Fubini–Study metric is the round metric of curvature $1$ up to scale; the holomorphic automorphisms are the Möbius transformations.**

**Theorem (Fubini–Study metric).** The **Fubini–Study metric** on $\mathbb{CP}^{1}$ has Kähler form
$$
\omega_{\mathrm{FS}}=\frac{i}{2\pi}\partial\bar\partial\log(\lvert Q_{1}\rvert^{2}+\lvert Q_{2}\rvert^{2});
$$
in the chart $z=Q_{2}/Q_{1}$ it is
$$
\frac{\lvert dz\rvert^{2}}{2\pi(1+\lvert z\rvert^{2})^{2}},
$$
a metric of constant curvature proportional to $1$ on $S^{2}$.

*Proof.* Compute $\partial\bar\partial\log(1+\lvert z\rvert^{2})=(1+\lvert z\rvert^{2})^{-2}\,dz\wedge d\bar z$; the resulting Hermitian metric is the round metric of $S^{2}$ in stereographic coordinates.

**Theorem (automorphisms).** The holomorphic automorphisms of $\mathbb{CP}^{1}$ are the Möbius transformations
$$
z\longmapsto\frac{az+b}{cz+d},\qquad \begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{GL}_{2}(\mathbb C),
$$
with the matrix taken up to scalar; hence the automorphism group is $\mathrm{PSL}_{2}(\mathbb C)$. It acts triply transitively on $\mathbb{CP}^{1}$ and preserves the Fubini–Study metric only for the unitary subgroup $\mathrm{PSU}(2)\cong\mathrm{SO}(3)$.

*Proof.* A holomorphic map of $\mathbb{CP}^{1}$ of degree $1$ lifts to a linear map of $\mathbb C^{2}$ up to scalar, giving the displayed formula; the converse is direct. A Möbius map is an isometry of the round metric iff its matrix is unitary up to scalar.

## Summary

- $\mathbb{CP}^{1}=(\mathbb C^{2}\setminus\{0\})/\mathbb C^{*}$ is covered by two charts $\mathbb C$ with transition $w=1/z$; it is $\mathbb C\cup\{\infty\}$.
- $\mathbb{CP}^{1}\cong S^{2}$ has cells in real dimensions $0,2$, with $H_{0}=H_{2}=\mathbb Z$ and $\chi=2$; the Hopf fibration $S^{1}\to S^{3}\to\mathbb{CP}^{1}$ is the unit circle bundle of $\mathcal O(-1)$.
- The Fubini–Study metric is the round metric on $S^{2}$, and $\operatorname{Aut}(\mathbb{CP}^{1})=\mathrm{PSL}_{2}(\mathbb C)$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space of lines.
- [The Grassmannians of $\mathbb{C}^{2}$](the-grassmannians-of-c2.html), for $\mathbb{CP}^{1}=\operatorname{Gr}(1,2)$.
- [The Unit Sphere and the Hopf Fibration](the-unit-sphere-and-the-hopf-fibration.html), for $S^{3}\to S^{2}$.
- *Projective Geometry*, for the general theory.
