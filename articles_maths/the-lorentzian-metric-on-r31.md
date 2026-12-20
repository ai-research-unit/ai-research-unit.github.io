# __The Lorentzian Metric on $\mathbb{R}^{3,1}$__

## Introduction

The Lorentzian metric on $\mathbb{R}^{3,1}$ is the symmetric form of inertia $(3,1)$; its isometry group is the Poincaré group $\mathbb{R}^{3,1}\rtimes\mathrm{O}(3,1)$ and its rotation group is $\mathrm{SO}(3,1)$, whose Lie algebra is $\mathfrak{so}(3,1)\cong\mathfrak{sl}(2,\mathbb{C})$. This article treats the metric, the null cone, the Lorentz group and its Lie algebra. The space is *The n-Dimensional Real Vector Space* at $n=4$; the form classification is *The Bilinear and Quadratic Forms on $\mathbb{R}^{4}$*; the Euclidean case is *The Euclidean Metric on $\mathbb{R}^{4}$*; the lower-dimensional case is *The Lorentzian Space $\mathbb{R}^{2,1}$*.

## The Metric and the Null Cone

**The metric.** The **Minkowski metric** on $\mathbb{R}^{3,1}$ is
$$
\eta(x,x)=-x_{1}^{2}+x_{2}^{2}+x_{3}^{2}+x_{4}^{2},
$$
the symmetric form of inertia $(3,1)$; the bilinear form is $\langle x,y\rangle_{\eta}=-x_{1}y_{1}+x_{2}y_{2}+x_{3}y_{3}+x_{4}y_{4}$, of signature $(3,1)$. The vectors are classified as **timelike** ($\eta<0$), **lightlike** or **null** ($\eta=0$), and **spacelike** ($\eta>0$), with the reverse convention for the sign of the time coordinate.

**The null cone.** The isotropic cone $\{x:\eta(x,x)=0\}$ is the **null cone**, the union of the two nappes of the cone over $S^{2}$: the future and the past light cones; its projectivisation is the sphere $S^{2}$ in $\mathbb{RP}^{3}$.

**The hyperboloid.** The two-sheeted hyperboloid $\{x:\eta(x,x)=-1\}$ is the hyperbolic $3$-space $\mathbb{H}^{3}$; the one-sheeted hyperboloid $\{x:\eta(x,x)=1\}$ is the de Sitter space $dS^{3}$; the metric restricted to the hyperboloid is the hyperbolic metric of constant curvature $-1$.

## The Lorentz Group and Its Lie Algebra

**The orthogonal group.** $\mathrm{O}(3,1)=\{A\in\mathrm{GL}_{4}(\mathbb{R}):A^{T}\eta A=\eta\}$ has four components: the time orientation (preserving or reversing the future cone) and the spatial orientation ($\det A=\pm1$); $\mathrm{SO}^{+}(3,1)$ is the identity component, the proper orthochronous Lorentz group. The **Poincaré group** is $\mathbb{R}^{3,1}\rtimes\mathrm{O}(3,1)$, the isometry group of the metric.

**The Lie algebra.** $\mathfrak{so}(3,1)=\{X:X^{T}\eta+\eta X=0\}$ is $6$-dimensional, spanned by the three rotations $J_{i}$ and the three boosts $K_{i}$; the brackets are
$$
[J_{i},J_{j}]=\varepsilon_{ijk}J_{k},\qquad [J_{i},K_{j}]=\varepsilon_{ijk}K_{k},\qquad [K_{i},K_{j}]=-\varepsilon_{ijk}J_{k}.
$$
As a real Lie algebra $\mathfrak{so}(3,1)\cong\mathfrak{sl}(2,\mathbb{C})$, of real dimension $6$, and the complexification is
$$
\mathfrak{so}(3,1)\otimes\mathbb{C}\cong\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C}).
$$
The Killing form of $\mathfrak{so}(3,1)$ is $B(X,Y)=2\operatorname{tr}(XY)$, nondegenerate; the metric of the form is of signature $(3,3)$ on the algebra.

**The spin cover.** $\mathrm{SL}(2,\mathbb{C})\to\mathrm{SO}^{+}(3,1)$ is the double cover, acting on the Hermitian $2\times2$ matrices by $A\mapsto gAg^{*}$, with the determinant as $\eta$; the Minkowski space is identified with the space of Hermitian $2\times2$ matrices.

**Summary.** The Lorentzian metric on $\mathbb{R}^{3,1}$ is the form of inertia $(3,1)$, $\eta=-x_{1}^{2}+\sum_{i=2}^{4}x_{i}^{2}$; the null cone is the cone over $S^{2}$; the isometry group is the Poincaré group $\mathbb{R}^{3,1}\rtimes\mathrm{O}(3,1)$ and the proper orthochronous Lorentz group $\mathrm{SO}^{+}(3,1)$ has Lie algebra $\mathfrak{so}(3,1)\cong\mathfrak{sl}(2,\mathbb{C})$, with complexification $\mathfrak{sl}(2,\mathbb{C})\oplus\mathfrak{sl}(2,\mathbb{C})$; the spin cover is $\mathrm{SL}(2,\mathbb{C})\to\mathrm{SO}^{+}(3,1)$.
