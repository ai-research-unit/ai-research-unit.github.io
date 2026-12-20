# __The Grassmannians of $\mathbb{C}^{3}$__

## Introduction

This article treats the Grassmannians of the complex three-dimensional space: the complex Grassmannians $\operatorname{Gr}(k,3)$ for $k=0,1,2,3$, their identifications $\operatorname{Gr}(1,3)=\mathbb{CP}^{2}$ and $\operatorname{Gr}(2,3)=\mathbb{CP}^{2}$ through the dual, the real Grassmannians, the Schubert cells, the Euler characteristics, and the flag manifold.

The space is *The Complex Three-Dimensional Space*; the subspaces are *The Subspaces of $\mathbb{C}^{3}$*; the projective space is *The Complex Projective Space $\mathbb{CP}^{2}$*; the exterior square is *The Tensor Square of $\mathbb{C}^{3}$*. The general theory is *Grassmannians*, *Schubert Varieties* and *Flag Manifolds*.

**The dimensions and the two spaces are the main facts.** The complex Grassmannian $\operatorname{Gr}(k,3)$ has complex dimension $k(3-k)$: $\operatorname{Gr}(1,3)$ and $\operatorname{Gr}(2,3)$ both have complex dimension $2$, real dimension $4$, and both are isomorphic to $\mathbb{CP}^{2}$. The real Grassmannians of $\mathbb{R}^{3}$ are $\operatorname{Gr}(1,\mathbb{R}^{3})=\mathbb{RP}^{2}$ and $\operatorname{Gr}(2,\mathbb{R}^{3})=\mathbb{RP}^{2}$ by orthogonality. The full flag manifold $\mathrm{Fl}(1,2;3)$ has complex dimension $3$ and Euler characteristic $6$.

## The Complex Grassmannians

**$\operatorname{Gr}(k,3)$ is the set of $k$-dimensional complex subspaces of $\mathbb{C}^{3}$; it is a smooth projective variety of complex dimension $k(3-k)$.**

**Definition.** For $k=0,1,2,3$, the **complex Grassmannian** is
$$
\operatorname{Gr}(k,3)=\{W\subset\mathbb{C}^{3}:\dim_{\mathbb{C}}W=k\}.
$$

**Theorem (the elementary cases and the dimensions).** The Grassmannians are
$$
\operatorname{Gr}(0,3)=\{\{0\}\},\qquad
\operatorname{Gr}(1,3)=\mathbb{CP}^{2},\qquad
\operatorname{Gr}(2,3)=\mathbb{CP}^{2},\qquad
\operatorname{Gr}(3,3)=\{\mathbb{C}^{3}\},
$$
with complex dimensions $0,2,2,0$; the formula $k(3-k)$ gives these values.

*Proof.* $\operatorname{Gr}(0,3)$ and $\operatorname{Gr}(3,3)$ are single points. A one-dimensional subspace of $\mathbb{C}^{3}$ is a complex line, hence a point of $\mathbb{CP}^{2}$, by the definition of projective space. A two-dimensional subspace is a complex hyperplane, which determines a unique one-dimensional subspace of the dual $(\mathbb{C}^{3})^{\ast}$ (its annihilator), giving a bijection $\operatorname{Gr}(2,3)\cong\operatorname{Gr}(1,3)=\mathbb{CP}^{2}$; using the standard Hermitian form, the map $W\mapsto W^{\perp}$ is also a homeomorphism onto $\operatorname{Gr}(1,3)$. The dimension of $\operatorname{Gr}(k,n)$ is $k(n-k)$ over $\mathbb{C}$, since the open chart of matrices of rank $k$ in an adapted block has $k(n-k)$ free entries; for $n=3$ this gives $2$ for $k=1,2$.

**Proposition (the duality).** The map $W\mapsto W^{\circ}=\{\ell\in(\mathbb{C}^{3})^{\ast}:\ell|_W=0\}$ is a bijection $\operatorname{Gr}(k,3)\to\operatorname{Gr}(3-k,3)$; it is a homeomorphism and, with the projective structures, an isomorphism of complex algebraic varieties. The orthogonal complement $W\mapsto W^{\perp}$ relative to $H$ is a homeomorphism with the same source and target.

*Proof.* The annihilator has dimension $3-k$; the bidual identifies $W^{\circ\circ}=W$, so the map is bijective, and the Plücker coordinates below show it is algebraic of degree $1$. The orthogonal complement is complex-linear in character and yields a continuous inverse $W\mapsto W^{\perp}$.

**Remark (the Plücker embedding).** For $k=1$, the Plücker map sends $[Q]\in\operatorname{Gr}(1,3)$ to the line $\mathbb{C}Q\subset\mathbb{C}^{3}$, already the identity. For $k=2$, the Plücker map sends $W=\mathbb{C}u\oplus\mathbb{C}v$ to the line $\mathbb{C}(u\wedge v)\subset\Lambda^{2}\mathbb{C}^{3}\cong\mathbb{C}^{3}$. This gives the Plücker embedding
$$
\operatorname{Gr}(2,3)\hookrightarrow\mathbb{P}(\Lambda^{2}\mathbb{C}^{3})=\mathbb{CP}^{2}.
$$
Both sides are irreducible of complex dimension $2$ and the map is a bijection on the open chart of the standard flag, hence an isomorphism; it is the identification $\operatorname{Gr}(2,3)\cong\mathbb{CP}^{2}$ via the annihilator.

## The Real Grassmannians

**The real Grassmannians of $\mathbb{R}^{3}$ are the real projective plane in the cases $k=1,2$.**

**Definition.** The **real Grassmannian** $\operatorname{Gr}(k,\mathbb{R}^{3})$ is the set of $k$-dimensional real subspaces of $\mathbb{R}^{3}$.

**Proposition.** For $k=1$, $\operatorname{Gr}(1,\mathbb{R}^{3})=\mathbb{RP}^{2}$, the real projective plane, of real dimension $2$, nonorientable, with Euler characteristic $\chi(\mathbb{RP}^{2})=1$. For $k=2$, the orthogonal complement gives a homeomorphism
$$
\operatorname{Gr}(2,\mathbb{R}^{3})\cong\operatorname{Gr}(1,\mathbb{R}^{3})=\mathbb{RP}^{2}.
$$
The two Grassmannians $\operatorname{Gr}(0,\mathbb{R}^{3})$ and $\operatorname{Gr}(3,\mathbb{R}^{3})$ are single points.

*Proof.* A real line in $\mathbb{R}^{3}$ is a point of $\mathbb{RP}^{2}$; a real plane has a unique one-dimensional orthogonal complement, giving the bijection for $k=2$. The projective plane is a closed nonorientable surface with one cell in dimensions $0,1,2$, so $\chi=1$.

**Remark (the complex versus the real).** The complex Grassmannian $\operatorname{Gr}(1,3)=\mathbb{CP}^{2}$ has real dimension $4$ and Euler characteristic $3$; the real Grassmannian $\operatorname{Gr}(1,\mathbb{R}^{3})=\mathbb{RP}^{2}$ has real dimension $2$ and Euler characteristic $1$. The real points of $\operatorname{Gr}(k,3)$ form the real Grassmannian, and the complex Grassmannian is the complexification of the real one in the sense of algebraic groups $\mathrm{GL}_{3}(\mathbb{C})$ versus $\mathrm{GL}_{3}(\mathbb{R})$.

## Schubert Cells

**The Schubert decomposition of $\operatorname{Gr}(k,3)$ has one cell for each partition inside a $k\times(3-k)$ rectangle; for $k=1,2$ this gives cells in real dimensions $0,2,4$.**

**Definition.** Fix the standard flag $0\subset F_{1}\subset F_{2}\subset\mathbb{C}^{3}$ with $F_{1}=\operatorname{span}(e_x)$ and $F_{2}=\operatorname{span}(e_x,e_y)$. For an increasing sequence $a=(1\le a_{1}<\cdots<a_{k}\le3)$, the **Schubert cell** is
$$
\Omega_{a}=\{W\in\operatorname{Gr}(k,3):\dim(W\cap F_{j})=\#\{i:a_{i}\le j\}\text{ for }j=1,2,3\},
$$
equivalently the set of $W$ whose pivot positions in row echelon form are $a_{1}<\cdots<a_{k}$. Its complex dimension is
$$
\sum_{i=1}^{k}(3-k+i-a_{i}).
$$

**Proposition (the decomposition and the cells).** The Schubert cells partition $\operatorname{Gr}(k,3)$:
$$
\operatorname{Gr}(k,3)=\bigsqcup_{a}\Omega_{a},\qquad
\dim_{\mathbb{C}}\Omega_{a}=\sum_{i=1}^{k}(3-k+i-a_{i}).
$$
For $k=1$ the sequences are $a=1,2,3$, with complex dimensions $2,1,0$; for $k=2$ the sequences are $(1,2),(1,3),(2,3)$, with complex dimensions $2,1,0$.

*Proof.* Put $W$ in reduced row echelon form with pivots in columns $a_{1}<\cdots<a_{k}$. The free entries in the $i$-th row are those to the right of the pivot $a_i$ that lie in non-pivot columns; their number is $(3-a_i)-(k-i)=3-k+i-a_i$. Summing over the $k$ rows gives the dimension. Counting for $k=1$ gives $3-1+1-a_1=3-a_1\in\{2,1,0\}$; for $k=2$ gives $(2-a_1)+(3-a_2)\in\{2,1,0\}$.

**Corollary (the Euler characteristics and the Betti numbers).** The integral homology of $\operatorname{Gr}(k,3)$ is free, with one generator in each real dimension $2\sum_i(3-k+i-a_i)$. For $k=1,2$, the Betti numbers are $1,1,1$ in real degrees $0,2,4$, and
$$
\chi(\operatorname{Gr}(k,3))=\binom{3}{k}=3\quad(k=1,2).
$$
The number of Schubert cells is $3$.

*Proof.* The cells are even-dimensional, so the cellular boundary maps vanish and the cellular chain complex has zero differential; the homology has one generator in each cell dimension. For $k=1,2$ there are three cells and the alternating sum is $1+1+1=3$; the number of $k$-element subsets of $\{1,2,3\}$ is $\binom{3}{k}=3$.

## The Flag Manifold

**The full flag variety $\mathrm{Fl}(1,2;3)$ of pairs $L\subset P\subset\mathbb{C}^{3}$ has complex dimension $3$, six Schubert cells and Euler characteristic $6$.**

**Definition.** The **full flag manifold** is
$$
\mathrm{Fl}(1,2;3)=\{(L,P):L\subset P\subset\mathbb{C}^{3},\ \dim L=1,\ \dim P=2\},
$$
or equivalently the set of flags $0\subset F_{1}\subset F_{2}\subset\mathbb{C}^{3}$ with $\dim F_{i}=i$.

**Theorem (the dimension and the fibration).** The projection $(L,P)\mapsto P$ realizes $\mathrm{Fl}(1,2;3)$ as a fibre bundle over $\operatorname{Gr}(2,3)=\mathbb{CP}^{2}$ with fibre $\operatorname{Gr}(1,2)=\mathbb{CP}^{1}$. Hence
$$
\dim_{\mathbb{C}}\mathrm{Fl}(1,2;3)=2+1=3,\qquad \dim_{\mathbb{R}}=6.
$$
The projection $(L,P)\mapsto L$ realizes it as a $\mathbb{CP}^{1}$-bundle over $\mathbb{CP}^{2}$ as well.

*Proof.* For a fixed plane $P$, the possible flags with top plane $P$ are the lines $L\subset P$, forming $\mathbb{CP}^{1}$; the base $\operatorname{Gr}(2,3)$ has complex dimension $2$, so the total complex dimension is $2+1=3$. For a fixed line $L$, the planes containing $L$ correspond to lines in the quotient $\mathbb{C}^{3}/L\cong\mathbb{C}^{2}$, again $\mathbb{CP}^{1}$.

**Proposition (the Schubert cells and the Euler characteristic).** The full flag manifold has $3!=6$ Schubert cells, indexed by the permutations of $\{1,2,3\}$, with complex dimensions equal to the inversion numbers $0,1,1,2,2,3$; hence
$$
\chi(\mathrm{Fl}(1,2;3))=6.
$$
In real dimensions the cells have dimensions $0,2,2,4,4,6$.

*Proof.* In a full flag $0\subset F_{1}\subset F_{2}\subset\mathbb{C}^{3}$, the pivots are a permutation of the three columns of the echelon matrix; the free entries of the echelon matrix are counted by the inversions of that permutation. Each permutation occurs once, giving $6$ cells of complex dimensions $0,1,1,2,2,3$. All cells have even real dimension, so the Euler characteristic equals the number of cells, $6$.

## Summary

- $\operatorname{Gr}(1,3)=\mathbb{CP}^{2}$ and $\operatorname{Gr}(2,3)=\mathbb{CP}^{2}$ by the annihilator and the orthogonal complement; both have complex dimension $2$, real dimension $4$, and Euler characteristic $3$.
- The real Grassmannians of $\mathbb{R}^{3}$ are $\operatorname{Gr}(1,\mathbb{R}^{3})=\operatorname{Gr}(2,\mathbb{R}^{3})=\mathbb{RP}^{2}$, of real dimension $2$ and Euler characteristic $1$.
- The Schubert cells of $\operatorname{Gr}(k,3)$ are indexed by sequences $a$, with complex dimension $\sum_i(3-k+i-a_i)$; for $k=1,2$ there are three cells in real dimensions $0,2,4$, so the homology is free in degrees $0,2,4$.
- $\mathrm{Fl}(1,2;3)$ has complex dimension $3$, six Schubert cells of complex dimensions $0,1,1,2,2,3$, and Euler characteristic $6$; it is a $\mathbb{CP}^{1}$-bundle over $\mathbb{CP}^{2}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{Gr}(k,3)$ | $k$-dimensional complex subspaces of $\mathbb{C}^{3}$ |
| $\Omega_{a}$ | the Schubert cell with pivot sequence $a$ |
| $\operatorname{Gr}(k,\mathbb{R}^{3})$ | $k$-dimensional real subspaces of $\mathbb{R}^{3}$ |
| $\mathrm{Fl}(1,2;3)$ | the full flag manifold of $L\subset P\subset\mathbb{C}^{3}$ |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the subspaces.
- [The Subspaces of $\mathbb{C}^{3}$](the-subspaces-of-c3.html), for the lattice of subspaces.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for $\operatorname{Gr}(1,3)$.
- [The Tensor Square of $\mathbb{C}^{3}$](the-tensor-square-of-c3.html), for the exterior square and the Plücker map.
