# __The n-Dimensional Real Vector Space__

## Introduction

The space $\mathbb{R}^{n}$ is the set of ordered $n$-tuples of real numbers with coordinatewise addition and scalar multiplication. This article fixes the space and its linear structure alone. No product of two elements is defined here, and no algebra structure on the underlying set is developed: the algebras that live on $\mathbb{R}$, $\mathbb{R}^{2}$ and $\mathbb{R}^{4}$ belong to their own categories, and the three real space categories $\mathbb{R}^{2}$ Space, $\mathbb{R}^{3}$ Space and $\mathbb{R}^{4}$ Space cite this article at $n=2,3,4$.

## The Space and Its Basis

**Definition.** For $n\ge1$ the **$n$-dimensional real vector space** is the set
$$
\mathbb{R}^{n}=\{(x_1,\dots,x_n):x_i\in\mathbb{R}\},
$$
with addition $x+y=(x_1+y_1,\dots,x_n+y_n)$ and scalar multiplication $\lambda x=(\lambda x_1,\dots,\lambda x_n)$.

**The standard basis.** The vectors $e_1,\dots,e_n$, with $e_i$ the $n$-tuple whose $i$-th coordinate is $1$ and the others $0$, form a basis: the $e_i$ span, and $\sum_i \lambda_i e_i=0$ implies $\lambda_i=0$ for each $i$.

**The generic element.** Every $x\in\mathbb{R}^{n}$ is written uniquely as
$$
x=\sum_{i=1}^{n}x_i e_i,\qquad x_i\in\mathbb{R}.
$$
The numbers $x_i$ are the **coordinates** of $x$ in the standard basis. The map $\mathbb{R}^{n}\to\mathbb{R}^{n}$ that sends $x$ to its coordinate vector is the identity in the standard basis; in any other basis the coordinates are related by the change-of-basis matrix, an element of $\mathrm{GL}_n(\mathbb{R})$ (*Linear Maps and Matrices*, *The General Linear Group*).

**Dimension.** $\mathbb{R}^{n}$ has dimension $n$ over $\mathbb{R}$: any basis has $n$ elements, and $\mathbb{R}^{n}\cong\mathbb{R}^{m}$ as real vector spaces if and only if $n=m$. Over $\mathbb{Q}$ the same set is a vector space of infinite dimension (it contains $\mathbb{R}$ itself); the dimension statement is over $\mathbb{R}$ and the scalar field is always named.

**The trivial cases.** $\mathbb{R}^{0}=\{0\}$ is the zero space; $\mathbb{R}^{1}=\mathbb{R}$ is the real line (*The Real Numbers*). The space $\mathbb{R}^{n}$ for $n=2,3,4$ is the object of the categories $\mathbb{R}^{2}$ Space, $\mathbb{R}^{3}$ Space and $\mathbb{R}^{4}$ Space.

## Linear Structure and No Product

**Addition and scaling.** $\mathbb{R}^{n}$ is an abelian group under addition, with zero $0$ and inverse $-x$; the scalar multiplication is a group action of $(\mathbb{R},+)$ by group endomorphisms of the additive group, and it distributes over both operations. The eight vector-space axioms are those of *Vector Spaces: A General Introduction*.

**No multiplication.** No bilinear map $\mathbb{R}^{n}\times\mathbb{R}^{n}\to\mathbb{R}^{n}$ is part of the definition, and no unital associative algebra structure is developed in this article or in the three R categories. The algebras over $\mathbb{R}$ that exist on the same underlying sets are cited to their categories: $\mathbb{R}$ (*Real Numbers*), $\mathbb{C}$, $\mathbb{C}^{\mathrm{spl}}$, $\mathbb{C}^{\mathrm{dln}}$ on $\mathbb{R}^{2}$ (*Complex Numbers*, *Split-Complex Numbers*, *Dual Numbers*), $\mathbb{H}$ and $\mathbb{H}^{\mathrm{spl}}$ on $\mathbb{R}^{4}$ (*Quaternions*, *Split-Quaternions*). Bilinear maps derived from forms, an orientation, a metric or a bracket — the area form, the cross product, the wedge, the Lie bracket — are structure on the space and not algebras in the sense of Part I.

**Subspaces.** A **subspace** is a subset closed under addition and scalar multiplication; the subspaces ordered by inclusion form a lattice under intersection and sum, with $\dim(U+W)+\dim(U\cap W)=\dim U+\dim W$ (*The Subspaces of $\mathbb{R}^{n}$*).

## The Dual and the Pairing

**The dual space.** The **dual** $(\mathbb{R}^{n})^{*}=\operatorname{Hom}_{\mathbb{R}}(\mathbb{R}^{n},\mathbb{R})$ has the dual basis $e^1,\dots,e^n$ with $e^i(e_j)=\delta^i_j$. Every functional is $x\mapsto\sum_i a_i x_i$ for a unique $a\in\mathbb{R}^{n}$, so $(\mathbb{R}^{n})^{*}\cong\mathbb{R}^{n}$.

**The natural pairing.** The evaluation $(f,x)\mapsto f(x)$ is a bilinear map $(\mathbb{R}^{n})^{*}\times\mathbb{R}^{n}\to\mathbb{R}$ that needs no form. The identification of $(\mathbb{R}^{n})^{*}$ with $\mathbb{R}^{n}$ through a bilinear form is a choice made in *Bilinear Forms*: the Euclidean form gives $a\mapsto a^{\mathsf T}$, and a change of basis transforms the dual basis by the inverse transpose.

**The transpose.** A linear map $T:\mathbb{R}^{n}\to\mathbb{R}^{n}$ has the transpose $T^{\mathsf T}:(\mathbb{R}^{n})^{*}\to(\mathbb{R}^{n})^{*}$, $f\mapsto f\circ T$, with matrix the transpose of that of $T$ in the dual bases. The adjoint $T^{*}$ relative to a form requires the form and is defined in *The Adjoint of an Endomorphism*.

## Forms, Groups, Topology, Analysis

**The forms.** A bilinear form on $\mathbb{R}^{n}$ is a matrix $G\in M_n(\mathbb{R})$; the symmetric ones are classified over $\mathbb{R}$ by their inertia $(p,q)$, $p+q=\operatorname{rank} G$ (*Bilinear Forms*, *Quadratic Forms and Polarisation*). The Euclidean form of inertia $(n,0)$ and the Lorentzian forms of inertia $(n-1,1)$ are the two that the three R categories use; the Euclidean form is positive definite.

**The endomorphisms and the classical groups.** $\operatorname{End}_{\mathbb{R}}(\mathbb{R}^{n})\cong M_n(\mathbb{R})$ of dimension $n^{2}$ (*Endomorphisms of a Linear Space*, *The Matrix Algebra $M_n(\mathbb{R})$*). The invertible endomorphisms form $\mathrm{GL}_n(\mathbb{R})$, with two components cut by the sign of the determinant; $\mathrm{O}(n)$ and $\mathrm{SO}(n)$ are the subgroups preserving the Euclidean form; $\mathrm{SL}_n(\mathbb{R})$ is the kernel of the determinant and is not defined by a form (*Matrix Groups and Classical Groups*).

**The tensor and exterior powers.** $\mathbb{R}^{n}\otimes\mathbb{R}^{n}$ has dimension $n^{2}$ and splits as $\operatorname{Sym}^{2}\oplus\Lambda^{2}$ of dimensions $\frac{n(n+1)}{2}$ and $\frac{n(n-1)}{2}$; $\Lambda^{k}\mathbb{R}^{n}$ has dimension $\binom{n}{k}$ (*Tensor Powers and the Free Algebra*, *Exterior Powers*).

**Topology.** $\mathbb{R}^{n}$ carries the Euclidean topology of the norm $\lVert x\rVert=\bigl(\sum_i x_i^{2}\bigr)^{1/2}$; all norms on $\mathbb{R}^{n}$ are equivalent, so the topology is canonical. $\mathbb{R}^{n}$ is contractible, complete, locally compact and second countable, with unit sphere $S^{n-1}$ (*The Topology of $\mathbb{R}^{n}$*).

**Analysis.** Vector-valued functions on intervals, the differential, the inverse and implicit function theorems in $n$ variables, the Laplacian and the Fourier transform are *Analysis on Linear Spaces* and *Fourier Analysis on Euclidean Spaces*.

## The Involutions and the Complexifications

**The involutions.** An endomorphism $A$ with $A^{2}=I$ splits the space as $V=V_+\oplus V_-$ with $V_\pm=\ker(A\mp I)$; the classification by $(\dim V_+,\dim V_-)$ is *The Involutions of $\mathbb{R}^{n}$ and Their Fixed Spaces*.

**The complex structure.** An endomorphism $J$ with $J^{2}=-I$ exists if and only if $n$ is even, since it makes $\mathbb{R}^{n}$ a complex vector space of dimension $n/2$; for odd $n$ none exists (*The Absence of a Complex Structure on $\mathbb{R}^{3}$*).

**The complexification.** The complexification is $\mathbb{R}^{n}\otimes_{\mathbb{R}}\mathbb{C}\cong\mathbb{C}^{n}$, of real dimension $2n$ and complex dimension $n$ (*Extension of Scalars*). The realification of $\mathbb{C}^{n}$ is $\mathbb{R}^{2n}$; the space $\mathbb{C}^{4}$ as a space belongs to Part VII (*$\mathbb{C}^{4}$ Space*).
