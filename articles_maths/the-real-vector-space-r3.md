# __The Real Vector Space $\mathbb{R}^{3}$__

## Introduction

The space $\mathbb{R}^{3}$ is the set of ordered triples of real numbers with coordinatewise addition and scalar multiplication; as a real vector space it has dimension $3$. This article fixes the space and its linear structure alone: the basis and coordinates, the dual and the pairing, the forms, the endomorphisms, the tensor and exterior powers. No product of two vectors and no complex structure is defined here. Unlike $\mathbb{R}^{2}$ and $\mathbb{R}^{4}$, no number-system category of Part VI sits on $\mathbb{R}^{3}$.

## The Space, the Basis and the Coordinates

**Definition.** $\mathbb{R}^{3}=\{(x_{1},x_{2},x_{3}):x_{i}\in\mathbb{R}\}$ with coordinatewise addition and scalar multiplication.

**The standard basis.** $e_x=(1,0,0)$, $e_y=(0,1,0)$, $e_z=(0,0,1)$; every $x\in\mathbb{R}^{3}$ is uniquely $x=x_{1}e_x+x_{2}e_y+x_{3}e_z$; the numbers $x_{i}$ are the coordinates, and a basis change is a matrix $P\in\mathrm{GL}_{3}(\mathbb{R})$. When indices $i,j\in\{1,2,3\}$ occur, $e_i$ and $e^i$ denote the $i$-th members of the ordered basis $(e_x,e_y,e_z)$ and its dual basis $(e^x,e^y,e^z)$.

**Dimension.** $\dim_{\mathbb{R}}\mathbb{R}^{3}=3$; $\mathbb{R}^{3}\cong\mathbb{R}^{m}$ as real vector spaces iff $m=3$.

**Linear structure and no product.** $\mathbb{R}^{3}$ is a real vector space of dimension $3$; no bilinear map $\mathbb{R}^{3}\times\mathbb{R}^{3}\to\mathbb{R}^{3}$ is part of the definition, and no algebra structure on $\mathbb{R}^{3}$ is developed in this category. The bilinear maps that are used are derived: the wedge $u\wedge v\in\Lambda^{2}\mathbb{R}^{3}$, the cross product $u\times v=\star(u\wedge v)$ once a metric and an orientation are chosen, and the triple product $\det(u,v,w)$ (*The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*).

**The endomorphisms.** $\operatorname{End}(\mathbb{R}^{3})=M_{3}(\mathbb{R})$ of dimension $9$; the characteristic polynomial has degree $3$, odd, so it has a real root and $A$ has a real eigenvalue and an invariant line (*The Endomorphisms of $\mathbb{R}^{3}$ and Their Canonical Forms*).

## The Dual, the Forms and the Exterior Powers

**The dual and the pairing.** $(\mathbb{R}^{3})^{*}$ has dimension $3$ with dual basis $e^x,e^y,e^z$; every functional is $x\mapsto a_{1}x_{1}+a_{2}x_{2}+a_{3}x_{3}$; the evaluation pairing needs no form (*The Dual Pairing and the Adjoint on $\mathbb{R}^{3}$*).

**The forms.** $\operatorname{Bil}(\mathbb{R}^{3})=M_{3}(\mathbb{R})$ of dimension $9=6+3$: the symmetric forms have dimension $6$ and are classified by inertia $(3,0)$, $(2,1)$, $(1,2)$, $(0,3)$ (and the degenerate ranks); the alternating forms have dimension $3$ and are identified with the vectors through the volume form (*The Bilinear and Quadratic Forms on $\mathbb{R}^{3}$*).

**The exterior powers.** $\Lambda^{0}$, $\Lambda^{1}$, $\Lambda^{2}$, $\Lambda^{3}$ have dimensions $1,3,3,1$: the exterior algebra has dimension $8=2^{3}$, and $\Lambda^{2}\mathbb{R}^{3}$ is identified with $\mathbb{R}^{3}$ by the metric and the orientation, giving the cross product (*The Exterior Powers on $\mathbb{R}^{3}$*, *The Alternating Forms, the Volume Form and the Cross Product on $\mathbb{R}^{3}$*).

**The tensor and exterior decomposition.** $\mathbb{R}^{3}\otimes\mathbb{R}^{3}$ has dimension $9$ and splits as $\operatorname{Sym}^{2}$ of dimension $6$ plus $\Lambda^{2}$ of dimension $3$; tensor powers have dimension $3^{p}$ (*The Tensor Powers on $\mathbb{R}^{3}$*).

**The Lie algebra of the antisymmetric maps.** The skew-symmetric $3\times3$ matrices are $\mathfrak{so}(3)$, of dimension $3$, identified with $\mathbb{R}^{3}$ by $v\mapsto[v]_{\times}$; the commutator becomes the cross product and the Killing form is negative definite (*The Lie Algebra $\mathfrak{so}(3)$ and Its Identification with $\mathbb{R}^{3}$*).

## The Involutions, the Topology and the Geometries

**The involutions.** $A^{2}=I$ splits $\mathbb{R}^{3}=V_{+}\oplus V_{-}$; the types are $(3,0)$ ($I$), $(0,3)$ ($-I$), $(2,1)$ (fixed plane, negated line; the orthogonal one is the reflection in the plane), $(1,2)$ (fixed line, negated plane; the orthogonal one is the rotation by $\pi$ about the line) (*The Involutions of $\mathbb{R}^{3}$*).

**The topology and the analysis.** $\mathbb{R}^{3}$ is complete, contractible, locally compact, with unit sphere $S^{2}$ (*The Topology of $\mathbb{R}^{3}$*, *The Unit Sphere $S^{2}$*); the one-point compactification is $S^{3}$ and the projective one is $\mathbb{RP}^{3}$ (*The Compactifications of $\mathbb{R}^{3}$*); the Fourier transform and the differential calculus are *Fourier Analysis on $\mathbb{R}^{3}$* and *Differential Calculus on $\mathbb{R}^{3}$*.

**The geometries.** The flat metrics of inertia $(3,0)$ and $(2,1)$ on $\mathbb{R}^{3}$ are *The Euclidean Space $\mathbb{R}^{3}$* and *The Lorentzian Space $\mathbb{R}^{2,1}$*; the rotations form $\mathrm{SO}(3)$ (*The Rotations of $\mathbb{R}^{3}$ and the Axis–Angle Form*).

**Summary.** $\mathbb{R}^{3}$ is the real vector space of dimension $3$, with standard basis $e_x,e_y,e_z$, dual of dimension $3$, bilinear forms of dimension $9=6+3$, endomorphisms $M_{3}(\mathbb{R})$ of dimension $9$ with characteristic polynomial of degree $3$, tensor square $9=6+3$ and exterior algebra of dimension $8$; no product and no complex structure is developed here.
