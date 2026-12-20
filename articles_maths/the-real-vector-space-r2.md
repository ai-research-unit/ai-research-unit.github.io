# __The Real Vector Space $\mathbb{R}^{2}$__

## Introduction

The plane $\mathbb{R}^{2}$ is the set of ordered pairs of real numbers with coordinatewise addition and scalar multiplication; as a real vector space it has dimension $2$. This article fixes the space and its linear structure alone: the basis and coordinates, the dual and the pairing, the forms, the endomorphisms, the tensor and exterior powers. No product of two vectors and no complex structure is defined here; the algebra structures on the same set belong to *Split-Complex Numbers* and *Dual Numbers*, and the complex structure belongs to Part VII.

## The Space, the Basis and the Coordinates

**Definition.** $\mathbb{R}^{2}=\{(x_{1},x_{2}):x_{i}\in\mathbb{R}\}$ with
$$
(x_{1},x_{2})+(y_{1},y_{2})=(x_{1}+y_{1},x_{2}+y_{2}),\qquad \lambda(x_{1},x_{2})=(\lambda x_{1},\lambda x_{2}).
$$

**The standard basis.** $e_{1}=(1,0)$, $e_{2}=(0,1)$; every $x\in\mathbb{R}^{2}$ is uniquely $x=x_{1}e_{1}+x_{2}e_{2}$, and $x_{1},x_{2}$ are its coordinates. A basis change is a matrix $P\in\mathrm{GL}_{2}(\mathbb{R})$, and the coordinates transform by $x\mapsto P^{-1}x$.

**Dimension.** $\dim_{\mathbb{R}}\mathbb{R}^{2}=2$: every basis has two elements, and $\mathbb{R}^{2}\cong\mathbb{R}^{m}$ as real vector spaces if and only if $m=2$.

**Linear structure and no product.** $\mathbb{R}^{2}$ is an abelian group under addition and a real vector space of dimension $2$; no bilinear map $\mathbb{R}^{2}\times\mathbb{R}^{2}\to\mathbb{R}^{2}$ is part of the definition. The bilinear maps that are used are derived from forms and from the determinant: the oriented area $(u,v)\mapsto\det(u,v)$ and the wedge $u\wedge v\in\Lambda^{2}\mathbb{R}^{2}$ (*The Alternating Forms, the Determinant and the Oriented Area on $\mathbb{R}^{2}$*).

**Linear maps.** $\operatorname{End}(\mathbb{R}^{2})=M_{2}(\mathbb{R})$ of dimension $4$; the invertible ones form $\mathrm{GL}_{2}(\mathbb{R})$, with two components cut by the sign of the determinant (*The Endomorphisms of $\mathbb{R}^{2}$ and Their Canonical Forms*, *The Matrix Groups on $\mathbb{R}^{2}$*).

## The Dual, the Forms and the Endomorphisms

**The dual and the pairing.** $(\mathbb{R}^{2})^{*}=\operatorname{Hom}_{\mathbb{R}}(\mathbb{R}^{2},\mathbb{R})$ has the dual basis $e^{1},e^{2}$ with $e^{i}(e_{j})=\delta^{i}_{j}$, and every functional is $x\mapsto a_{1}x_{1}+a_{2}x_{2}$. The evaluation $(f,x)\mapsto f(x)$ is a pairing that needs no form; the identification of $(\mathbb{R}^{2})^{*}$ with $\mathbb{R}^{2}$ through a bilinear form is a choice (*The Dual Pairing and the Adjoint on $\mathbb{R}^{2}$*).

**The forms.** $\operatorname{Bil}(\mathbb{R}^{2})=M_{2}(\mathbb{R})$ of dimension $4=3+1$: the symmetric forms have dimension $3$ and are classified by the inertia $(2,0)$, $(1,1)$, $(0,2)$ (with the rank-one and zero degenerate cases); the alternating forms have dimension $1$ and are the multiples of $\det$ (*The Bilinear and Quadratic Forms on $\mathbb{R}^{2}$*, *The Alternating Forms, the Determinant and the Oriented Area on $\mathbb{R}^{2}$*).

**The endomorphisms.** The characteristic polynomial of $A\in M_{2}(\mathbb{R})$ is $t^{2}-(\operatorname{tr}A)t+\det A$; real roots give invariant lines and a diagonal or Jordan form, a non-real conjugate pair gives a rotation-dilation block with no invariant line (*The Endomorphisms of $\mathbb{R}^{2}$ and Their Canonical Forms$*).

**The tensor and exterior powers.** $\mathbb{R}^{2}\otimes\mathbb{R}^{2}$ has dimension $4$ and splits as $\operatorname{Sym}^{2}\oplus\Lambda^{2}$ of dimensions $3+1$; $\Lambda^{j}\mathbb{R}^{2}$ has dimensions $1,2,1$ for $j=0,1,2$ (*The Tensor Powers on $\mathbb{R}^{2}$*, *The Exterior Powers on $\mathbb{R}^{2}$*).

## The Involutions, the Topology and the Geometries

**The involutions.** An endomorphism $A$ with $A^{2}=I$ splits $\mathbb{R}^{2}=V_{+}\oplus V_{-}$; the types are $(2,0)$ ($I$), $(0,2)$ ($-I$) and $(1,1)$ (a splitting of the plane into two complementary lines), the orthogonal $(1,1)$ case being the reflection in a line (*The Involutions of $\mathbb{R}^{2}$*).

**The complex structure.** An endomorphism $J$ with $J^{2}=-I$ exists on $\mathbb{R}^{2}$, for instance $J(x_{1},x_{2})=(-x_{2},x_{1})$, and makes $\mathbb{R}^{2}$ a complex line; the complex study belongs to Part VII and is not developed in this category.

**The topology and the analysis.** The Euclidean topology of the norm; $\mathbb{R}^{2}$ is complete, contractible and locally compact, with unit sphere $S^{1}$ (*The Topology of $\mathbb{R}^{2}$*, *The Unit Circle $S^{1}$*); the one-point compactification is $S^{2}$ and the projective compactification is $\mathbb{RP}^{2}$ (*The Compactifications of $\mathbb{R}^{2}$*); the Fourier transform and the differential calculus on the plane are *Fourier Analysis on $\mathbb{R}^{2}$* and *Differential Calculus on $\mathbb{R}^{2}$*.

**The geometries.** The flat metrics of inertia $(2,0)$ and $(1,1)$ on $\mathbb{R}^{2}$ are *The Euclidean Plane* and *The Lorentzian Plane*.

**Summary.** $\mathbb{R}^{2}$ is the real vector space of dimension $2$, with standard basis $e_{1},e_{2}$, dual $(\mathbb{R}^{2})^{*}$ of dimension $2$, bilinear forms of dimension $4=3+1$, endomorphisms $M_{2}(\mathbb{R})$ of dimension $4$ with characteristic polynomial of degree $2$, tensor square of dimension $4=3+1$ and exterior algebra of dimension $4$; no product and no complex structure is developed here.
