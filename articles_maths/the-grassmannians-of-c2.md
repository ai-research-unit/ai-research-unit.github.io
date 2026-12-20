# __The Grassmannians of $\mathbb{C}^{2}$__

## Introduction

This article treats the Grassmannians of $\mathbb C^{2}$: the complex Grassmannian $\operatorname{Gr}(1,2)$ of complex lines, the dual identification with the space of hyperplanes, its identification with the projective line $\mathbb{CP}^{1}$, the real Grassmannians, and the Schubert cells and Euler characteristic. The space is *The Complex Two-Dimensional Space*; the projective line is *The Complex Projective Space $\mathbb{CP}^{1}$*; the general theory is *Grassmannians and Stiefel Manifolds* and *Projective Geometry*.

**$\operatorname{Gr}(1,2)=\mathbb{CP}^{1}$ is a complex projective line, hence a copy of the sphere $S^{2}$ as a real manifold; it parametrises the complex lines in $\mathbb C^{2}$. The real Grassmannians are $\operatorname{Gr}(1,2;\mathbb R)=\mathbb{RP}^{1}\cong S^{1}$ and $\operatorname{Gr}(2,2;\mathbb R)=\{\mathrm{pt}\}$.**

## Complex Grassmannians and Duality

**The complex lines in $\mathbb C^{2}$ form $\operatorname{Gr}(1,2)=\mathbb{CP}^{1}$, dually the hyperplanes form the dual line.**

**Definition.** For $k=1,2$ the **complex Grassmannian** is
$$
\operatorname{Gr}(k,2)=\{V\subset\mathbb C^{2}:V\text{ a complex subspace of dimension }k\}.
$$

**Proposition.** $\operatorname{Gr}(1,2)=\mathbb{CP}^{1}$ via $L\mapsto[L]$, and $\operatorname{Gr}(2,2)=\{\mathbb C^{2}\}$ is a point. The annihilator map
$$
\operatorname{Gr}(1,2)\longrightarrow\operatorname{Gr}(1,2)^{\ast},\qquad L\longmapsto \operatorname{Ann}(L),
$$
is an isomorphism onto the dual projective line; the Hermitian orthogonal complement $L\mapsto L^{\perp}$ is an anti-holomorphic bijection.

*Proof.* A one-dimensional subspace is determined by a nonzero vector up to scalar, giving $\mathbb{CP}^{1}$. The annihilator of a line is a line in the dual, giving the isomorphism. In coordinates $[a:b]\mapsto[-b:a]$ for the annihilator and $[a:b]\mapsto[-\bar b:\bar a]$ for the Hermitian complement, the first is holomorphic and the second conjugate-holomorphic.

## Real Grassmannians

**Over $\mathbb R$ the Grassmannians are $\mathbb{RP}^{1}\cong S^{1}$ and a point.**

**Proposition.** The real Grassmannians are
$$
\operatorname{Gr}(1,2;\mathbb R)=\mathbb{RP}^{1}\cong S^{1},\qquad
\operatorname{Gr}(2,2;\mathbb R)=\{\mathrm{pt}\}.
$$
The real lines in $\mathbb C^{2}$ that are complex lines are parametrised by the projective line; the isotropic real lines of the Hermitian form are none.

*Proof.* A real line in $\mathbb R^{2}$ is determined by a direction, giving $\mathbb{RP}^{1}\cong S^{1}$; the whole plane is the only real $2$-plane. A complex line has real dimension $2$ and is never a real line.

## Schubert Cells and Euler Characteristic

**The Schubert decomposition of $\operatorname{Gr}(1,2)=\mathbb{CP}^{1}$ has one cell in real dimensions $0$ and $2$; the Euler characteristic is $2$.**

**Theorem.** Fix the standard flag $0\subset\langle e_{1}\rangle\subset\mathbb C^{2}$. The Schubert cells
$$
\Omega_{0}=\{\langle e_{1}\rangle\},\qquad
\Omega_{1}=\{\mathbb C(a e_{1}+b e_{2}):b\neq0\}
$$
have real dimensions $0$ and $2$ and partition $\operatorname{Gr}(1,2)$; hence
$$
H_{k}(\mathbb{CP}^{1};\mathbb Z)=\begin{cases}\mathbb Z,&k=0,2,\\0,&\text{otherwise},\end{cases}
\qquad \chi(\mathbb{CP}^{1})=2.
$$

*Proof.* A line has a representative $(a,b)$; if $b=0$ it is $\langle e_{1}\rangle$, and if $b\neq0$ it is uniquely $\mathbb C(ae_{1}+e_{2})$ with $a\in\mathbb C$, a $2$-dimensional cell. The cell decomposition gives the homology and Euler characteristic.

## Summary

- $\operatorname{Gr}(1,2)=\mathbb{CP}^{1}$, $\operatorname{Gr}(2,2)=\{\mathrm{pt}\}$; the annihilator gives the isomorphism onto the dual line.
- The real Grassmannians are $\mathbb{RP}^{1}\cong S^{1}$ and a point.
- The Schubert decomposition has cells in dimensions $0$ and $2$, giving $H_{0}=H_{2}=\mathbb Z$ and $\chi=2$.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space.
- [The Complex Projective Space $\mathbb{CP}^{1}$](the-complex-projective-space-cp1.html), for the projective line.
- [The Subspaces of $\mathbb{C}^{2}$](the-subspaces-of-c2.html), for the subspace lattice.
- *Grassmannians and Stiefel Manifolds*, for the general theory.
