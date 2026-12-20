# __The Real Vector Space $\mathbb{R}^{4}$__

## Introduction

The space $\mathbb{R}^{4}$ is the set of ordered quadruples of real numbers with coordinatewise addition and scalar multiplication; as a real vector space it has dimension $4$. This article fixes the space and its linear structure alone: the basis and coordinates, the dual and the pairing, the forms, the endomorphisms, the tensor and exterior powers. No product of two vectors and no complex or quaternionic structure is defined here; the algebra structures on the same set belong to *Quaternions*, *Split-Quaternions*, *Split-Biquaternions* and *Matrix Algebras*.

## The Space, the Basis and the Coordinates

**Definition.** $\mathbb{R}^{4}=\{(x_{1},x_{2},x_{3},x_{4}):x_{i}\in\mathbb{R}\}$ with coordinatewise addition and scalar multiplication.

**The standard basis.** $e_t=(1,0,0,0)$, $e_x=(0,1,0,0)$, $e_y=(0,0,1,0)$, $e_z=(0,0,0,1)$; every $x\in\mathbb{R}^{4}$ is uniquely $x=x_{1}e_t+x_{2}e_x+x_{3}e_y+x_{4}e_z$; the $x_{i}$ are the coordinates, and a basis change is a matrix $P\in\mathrm{GL}_{4}(\mathbb{R})$. When indices $i,j\in\{1,2,3,4\}$ occur, $e_i$ and $e^i$ denote the $i$-th members of the ordered basis $(e_t,e_x,e_y,e_z)$ and its dual basis $(e^t,e^x,e^y,e^z)$.

**Dimension.** $\dim_{\mathbb{R}}\mathbb{R}^{4}=4$; $\mathbb{R}^{4}\cong\mathbb{R}^{m}$ as real vector spaces iff $m=4$.

**Linear structure and no product.** $\mathbb{R}^{4}$ is a real vector space of dimension $4$; no bilinear map $\mathbb{R}^{4}\times\mathbb{R}^{4}\to\mathbb{R}^{4}$ is part of the definition, and no algebra structure on $\mathbb{R}^{4}$ is developed in this category. The bilinear maps that are used are derived: the wedge $u\wedge v\in\Lambda^{2}\mathbb{R}^{4}$, the Plücker form on $\Lambda^{2}$, the Hodge star and the self-dual split once a metric and a volume form are chosen (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*, *The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

**The endomorphisms.** $\operatorname{End}(\mathbb{R}^{4})=M_{4}(\mathbb{R})$ of dimension $16$; the characteristic polynomial has degree $4$; the real eigenvalues give invariant lines, a conjugate pair gives invariant planes with rotation-dilation blocks (*The Endomorphisms of $\mathbb{R}^{4}$ and Their Canonical Forms*).

## The Dual, the Forms and the Exterior Square

**The dual and the pairing.** $(\mathbb{R}^{4})^{*}$ has dimension $4$ with dual basis $e^t,e^x,e^y,e^z$; every functional is $x\mapsto\sum a_{i}x_{i}$; the evaluation pairing needs no form (*The Dual Pairing and the Adjoint on $\mathbb{R}^{4}$*).

**The forms.** $\operatorname{Bil}(\mathbb{R}^{4})=M_{4}(\mathbb{R})$ of dimension $16=10+6$: the symmetric forms have dimension $10$ and are classified by inertia $(4,0)$, $(3,1)$, $(2,2)$, $(1,3)$, $(0,4)$ (and the degenerate ranks); the alternating forms have dimension $6$ (*The Bilinear and Quadratic Forms on $\mathbb{R}^{4}$*).

**The exterior square.** $\Lambda^{2}\mathbb{R}^{4}$ has dimension $6$; it carries the metric-independent Plücker quadratic form of signature $(3,3)$, and its decomposable elements satisfy $\omega\wedge\omega=0$; the Grassmannian $\operatorname{Gr}(2,4)$ embeds in $\mathbb{P}(\Lambda^{2}\mathbb{R}^{4})=\mathbb{P}^{5}$ as the Klein quadric (*The Exterior Square of $\mathbb{R}^{4}$, the Plücker Form and the Klein Quadric*).

**The exterior powers.** $\Lambda^{0},\Lambda^{1},\Lambda^{2},\Lambda^{3},\Lambda^{4}$ have dimensions $1,4,6,4,1$: the exterior algebra has dimension $16=2^{4}$; the top part is one-dimensional and gives the determinant and the volume form (*The Exterior Powers on $\mathbb{R}^{4}$*).

**The tensor and exterior decomposition.** $\mathbb{R}^{4}\otimes\mathbb{R}^{4}$ has dimension $16$ and splits as $\operatorname{Sym}^{2}$ of dimension $10$ plus $\Lambda^{2}$ of dimension $6$; tensor powers have dimension $4^{p}$ (*The Tensor Powers on $\mathbb{R}^{4}$*).

**The Hodge star and the self-dual split.** Given a metric of inertia $(p,q)$ and a volume form, the star on $\Lambda^{2}(\mathbb{R}^{4})^{*}$ satisfies $\star^{2}=(-1)^{q}$; at $(4,0)$ and $(2,2)$ it gives the real split $3+3$ into self-dual and anti-self-dual $2$-forms, at $(3,1)$ it is a complex structure (*The Alternating Forms, the Hodge Star and the Self-Dual Split on $\mathbb{R}^{4}$*).

## The Involutions, the Topology and the Geometries

**The involutions.** $A^{2}=I$ splits $\mathbb{R}^{4}=V_{+}\oplus V_{-}$; the types are $(4,0)$ ($I$), $(0,4)$ ($-I$), $(3,1)$ (fixed hyperplane, negated line; the orthogonal one is the reflection in the hyperplane), $(1,3)$ (fixed line, negated hyperplane), $(2,2)$ (two complementary planes) (*The Involutions of $\mathbb{R}^{4}$*).

**The topology and the analysis.** $\mathbb{R}^{4}$ is complete, contractible, locally compact, with unit sphere $S^{3}$ (*The Topology of $\mathbb{R}^{4}$*, *The Unit Sphere $S^{3}$ and the Hopf Fibration $S^{3}\to S^{2}$*); the one-point compactification is $S^{4}$ and the projective one is $\mathbb{RP}^{4}$ (*The Compactifications of $\mathbb{R}^{4}$*); the Fourier transform and the differential calculus are *Fourier Analysis on $\mathbb{R}^{4}$* and *Differential Calculus on $\mathbb{R}^{4}$*.

**The geometries.** The flat metrics of inertia $(4,0)$ and $(3,1)$ are *The Euclidean Metric on $\mathbb{R}^{4}$* and *The Lorentzian Metric on $\mathbb{R}^{3,1}$*; the star split of the $2$-forms and the planes it selects are *The Self-Dual and Anti-Self-Dual Geometry of $\mathbb{R}^{4}$*.

**Summary.** $\mathbb{R}^{4}$ is the real vector space of dimension $4$, with standard basis $e_t,e_x,e_y,e_z$, dual of dimension $4$, bilinear forms of dimension $16=10+6$, endomorphisms $M_{4}(\mathbb{R})$ of dimension $16$ with characteristic polynomial of degree $4$, tensor square $16=10+6$ and exterior algebra of dimension $16$; no product and no complex or quaternionic structure is developed here.
