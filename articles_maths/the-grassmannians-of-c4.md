# __The Grassmannians of $\mathbb{C}^4$__

## Introduction

The Grassmannian $\operatorname{Gr}(k,4)$ is the space of complex $k$-dimensional subspaces of $\mathbb{C}^4$. For $k=1,2,3$ these are
$$
\operatorname{Gr}(1,4)=\mathbb{CP}^3,\qquad
\operatorname{Gr}(2,4)\ \text{the Klein quadric in }\mathbb{CP}^5,\qquad
\operatorname{Gr}(3,4)\cong\mathbb{CP}^3,
$$
of complex dimensions $3,4,3$ and real dimensions $6,8,6$.

This article treats the Grassmannians, their Plücker embeddings, their Schubert cells, their Euler characteristics and their real counterparts. The space and the subspaces are *The Complex Four-Dimensional Space* and *The Subspaces of $\mathbb{C}^4$*; the projective space is *The Complex Projective Space $\mathbb{CP}^3$* and *The Compactifications of $\mathbb{C}^4$*; the Klein quadric is *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*; the general theory is *Grassmannians and Stiefel Manifolds* and *Projective Geometry*.

**The Grassmannians of $\mathbb{C}^4$ are the three homogeneous spaces of $\mathrm{GL}_4(\mathbb{C})$ of dimensions $3,4,3$.** Their Euler characteristics are the binomial coefficients $\binom{4}{k}=4,6,4$; the middle one, $\operatorname{Gr}(2,4)$, is the Klein quadric and is self-dual under the duality $W\mapsto W^{\perp}$.

## The Three Complex Grassmannians

**$\operatorname{Gr}(k,4)$ has complex dimension $k(4-k)$, real dimension $2k(4-k)$, and is the quotient $\mathrm{U}(4)/(\mathrm{U}(k)\times\mathrm{U}(4-k))$.**

**Definition.** For $0\le k\le4$, the **complex Grassmannian** is
$$
\operatorname{Gr}(k,4)=\{W\subset\mathbb{C}^4:W\text{ a complex linear subspace of dimension }k\}.
$$

**Proposition (dimensions and homogeneity).** $\operatorname{Gr}(k,4)$ is a compact complex manifold of complex dimension $k(4-k)$ and real dimension $2k(4-k)$, and
$$
\operatorname{Gr}(k,4)\cong\mathrm{U}(4)/(\mathrm{U}(k)\times\mathrm{U}(4-k))
\cong \mathrm{GL}_4(\mathbb{C})/P_k,
$$
where $P_k$ is the parabolic subgroup preserving a fixed $k$-plane.

*Proof.* A $k$-plane is determined by an orthonormal $k$-frame up to a unitary change of basis, so $\mathrm{U}(4)$ acts transitively with stabiliser $\mathrm{U}(k)\times\mathrm{U}(4-k)$. The complex dimension is the dimension of the space of $k\times(4-k)$ matrices in a chart, namely $k(4-k)$. The group $\mathrm{GL}_4(\mathbb{C})$ acts transitively with stabiliser the block upper triangular parabolic $P_k$.

**Proposition (the values).** The three nontrivial Grassmannians are
$$
\begin{array}{c|c|c|c}
k & \operatorname{Gr}(k,4) & \dim_{\mathbb{C}} & \dim_{\mathbb{R}}\\ \hline
1 & \mathbb{CP}^3 & 3 & 6\\
2 & \operatorname{Gr}(2,4) & 4 & 8\\
3 & \mathbb{CP}^3 & 3 & 6
\end{array}
$$
with $\operatorname{Gr}(3,4)$ identified with $\operatorname{Gr}(1,4)$ by the orthogonal complement $W\mapsto W^{\perp}$ with respect to the standard Hermitian form.

*Proof.* The dimensions are $k(4-k)$ for $k=1,2,3$, giving $3,4,3$. The complement $W\mapsto W^{\perp}$ is a diffeomorphism $\operatorname{Gr}(3,4)\to\operatorname{Gr}(1,4)$ because the standard Hermitian form is positive definite.

**Remark (the symmetry).** The duality $W\mapsto W^{\perp}$ exchanges $\operatorname{Gr}(1,4)$ and $\operatorname{Gr}(3,4)$ and preserves $\operatorname{Gr}(2,4)$; on $\operatorname{Gr}(2,4)$ it is the Hodge star on $\Lambda^2\mathbb{C}^4$ from *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*.

## The Plücker Embeddings

**$\operatorname{Gr}(k,4)$ embeds in $\mathbb{P}(\Lambda^k\mathbb{C}^4)$; for $k=1$ this is the identity on $\mathbb{CP}^3$, for $k=2$ it is the Klein quadric in $\mathbb{CP}^5$, and for $k=3$ it is dual to $k=1$.**

**Theorem (the Plücker map).** The map
$$
\operatorname{Gr}(k,4)\longrightarrow\mathbb{P}(\Lambda^k\mathbb{C}^4),\qquad
W=\langle w_1,\dots,w_k\rangle\longmapsto[w_1\wedge\cdots\wedge w_k],
$$
is well defined and injective; its image is the closed subvariety cut out by the Plücker relations. It is an embedding.

*Proof.* Changing the basis of $W$ multiplies the wedge by $\det g\neq0$, so the projective class depends only on $W$; if $w_1\wedge\cdots\wedge w_k$ and $w'_1\wedge\cdots\wedge w'_k$ are proportional, the two spans coincide. The Plücker relations are the quadratic equations expressing the decomposability of a $k$-vector; the map is continuous and injective from a compact space to a Hausdorff space, hence an embedding.

**Corollary (the dimensions of the ambient spaces).** For $k=1,2,3$ the ambient projective spaces have dimensions
$$
\binom{4}{1}-1=3,\qquad \binom{4}{2}-1=5,\qquad \binom{4}{3}-1=3.
$$
Thus $\operatorname{Gr}(1,4)=\mathbb{CP}^3$ and $\operatorname{Gr}(3,4)=\mathbb{CP}^3$ fill their ambient spaces, while $\operatorname{Gr}(2,4)$ is a quadric hypersurface in $\mathbb{CP}^5$.

**Theorem (the middle Grassmannian is the Klein quadric).** Under the identification $\Lambda^2\mathbb{C}^4\cong\mathbb{C}^6$, the Plücker image of $\operatorname{Gr}(2,4)$ is the Klein quadric
$$
\mathcal{K}=\{[w]\in\mathbb{CP}^5:\operatorname{Pf}(w)=0\},
$$
a smooth quadric of complex dimension $4$. The two families of maximal isotropic $2$-planes of the quadratic form on $\mathbb{C}^6$ give the two rulings of $\mathcal{K}$.

*Proof.* A decomposable $w=u\wedge v$ satisfies $w\wedge w=0$, equivalently $\operatorname{Pf}(w)=0$, and conversely every nonzero decomposable $2$-vector is of this form. The Plücker relation for $\Lambda^2$ is the single Pfaffian equation. The smoothness and the rulings are computed in *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*.

**Remark (the two projective lines).** Under $\operatorname{Gr}(2,4)\cong\mathcal{K}$, a $2$-plane in $\mathbb{C}^4$ is a point of the Klein quadric, and a line in $\operatorname{Gr}(2,4)$ corresponds to a pencil of $2$-planes in a fixed $3$-space or containing a fixed line. **The two families of lines on $\mathcal{K}$ correspond to the two types of pencils of planes.**

## Schubert Cells and the Euler Characteristic

**The Grassmannian has a cell decomposition with cells indexed by partitions inside a $k\times(4-k)$ rectangle; the number of cells is $\binom{4}{k}$, which is also its Euler characteristic.**

**Definition.** Fix a complete flag $0=F_0\subset F_1\subset F_2\subset F_3\subset F_4=\mathbb{C}^4$. For a partition $\lambda=(\lambda_1\ge\dots\ge\lambda_k\ge0)$ with $\lambda_1\le4-k$, the **Schubert cell** is
$$
C_\lambda=\{W\in\operatorname{Gr}(k,4):\dim(W\cap F_{4-k+i-\lambda_i})=i\ \text{for }1\le i\le k\}.
$$

**Theorem (the cell decomposition).** The Schubert cells $C_\lambda$ are disjoint, cover $\operatorname{Gr}(k,4)$, and $C_\lambda\cong\mathbb{C}^{\lvert\lambda\rvert}$, where $\lvert\lambda\rvert=\sum_i\lambda_i$. The number of cells is
$$
\sum_{\lambda\subset k\times(4-k)}1=\binom{4}{k}.
$$

*Proof.* In a chart adapted to the flag, a generic $k$-plane is the graph of a $k\times(4-k)$ matrix; the rank conditions defining $C_\lambda$ are that certain minors vanish while others do not, leaving $\lvert\lambda\rvert$ free entries. The partitions in the rectangle count the cells; the count is the binomial coefficient.

**Corollary (homology and Euler characteristic).** The Grassmannian has only even-dimensional cells, so
$$
H_{2j}(\operatorname{Gr}(k,4);\mathbb{Z})\cong\mathbb{Z}^{b_{2j}},\qquad H_{\text{odd}}=0,
$$
with Poincaré polynomial obtained from the Gaussian binomial coefficient by replacing $q$ with $q^2$ (the complex cell dimension is $\lvert\lambda\rvert$, the real dimension $2\lvert\lambda\rvert$), and
$$
\chi(\operatorname{Gr}(k,4))=\binom{4}{k}.
$$
Thus $\chi(\mathbb{CP}^3)=4$, $\chi(\operatorname{Gr}(2,4))=6$, $\chi(\mathbb{CP}^3)=4$.

*Proof.* The cells are even-dimensional, so the cellular boundary maps vanish and the cellular chain complex has zero differential; the number of $2j$-cells gives the Betti numbers. The total number of cells is the Euler characteristic.

**Remark (the Poincaré polynomial).** The Poincaré polynomials are
$$
P(\operatorname{Gr}(1,4);q)=1+q^2+q^4+q^6,\qquad
P(\operatorname{Gr}(2,4);q)=1+q^2+2q^4+q^6+q^8,
$$
with $\operatorname{Gr}(3,4)$ dual to $\operatorname{Gr}(1,4)$. **The middle Grassmannian has $H_4=\mathbb{Z}^2$; the two classes may be represented by the lines contained in a fixed projective plane in $\mathbb{CP}^3$ and by the lines through a fixed point of $\mathbb{CP}^3$.**

## The Real Grassmannians

**The real Grassmannians $\operatorname{Gr}(k,\mathbb{R}^8)$ have real dimension $k(8-k)$; their mod-$2$ cohomology is described by the same Schubert cells without the cell dimensions being even.**

**Proposition (the real dimensions).** For $k=1,2,3,4$, $\dim_{\mathbb{R}}\operatorname{Gr}(k,\mathbb{R}^8)=k(8-k)$, giving $7,12,15,16$. In particular $\operatorname{Gr}(1,\mathbb{R}^8)=\mathbb{RP}^7$.

*Proof.* A real $k$-plane in $\mathbb{R}^8$ has dimension $k(8-k)$ as a manifold; for $k=1$ it is the space of real lines, which is the real projective space $\mathbb{RP}^7$.

**Remark (the mod-$2$ Schubert calculus).** Over $\mathbb{R}$, the Schubert cells are indexed by partitions in the $k\times(8-k)$ rectangle and their dimensions are the same integer $\lvert\lambda\rvert$, but the complex structure is absent. The mod-$2$ cohomology has a basis of Schubert classes and the Stiefel–Whitney classes of the tautological bundle are the Schubert classes of the first row; see *Grassmannians and Stiefel Manifolds*.

**Remark (the real forms of the complex Grassmannians).** The complex Grassmannians of $\mathbb{C}^4$ have real points $\operatorname{Gr}(k,\mathbb{R}^4)$ and other real forms; **the real Grassmannians are not the realification of the complex ones**. The realification of $\operatorname{Gr}(k,4)$ is a complex manifold of twice the real dimension and is not a real Grassmannian.

## The Unitary and General Linear Actions

**$\mathrm{U}(4)$ and $\mathrm{GL}_4(\mathbb{C})$ act transitively on each Grassmannian; the compact group alone already acts transitively, and the invariant Kähler forms are the restrictions of the Fubini–Study forms of the Plücker embeddings.**

**Proposition (the actions).** $\mathrm{U}(4)$ acts transitively on $\operatorname{Gr}(k,4)$ with stabiliser $\mathrm{U}(k)\times\mathrm{U}(4-k)$; $\mathrm{GL}_4(\mathbb{C})$ acts transitively with stabiliser the parabolic $P_k$. The centre acts trivially on the Grassmannian, so the effective groups are $\mathrm{PU}(4)$ and $\mathrm{PGL}_4(\mathbb{C})$.

*Proof.* A unitary matrix sends any orthonormal $k$-frame to any other, and a general linear matrix sends any $k$-plane to any other; the stabiliser is the subgroup preserving a fixed plane, which is block diagonal in the unitary case and block upper triangular in the general case. Scalars act trivially on subspaces.

**Remark (the Plücker and Fubini–Study forms).** Pulling back the Fubini–Study symplectic form from $\mathbb{P}(\Lambda^k\mathbb{C}^4)$ gives a Kähler form on $\operatorname{Gr}(k,4)$ called the **Plücker form**; its cohomology class is the generator of $H^2(\operatorname{Gr}(k,4);\mathbb{Z})$ in the cases where this group is $\mathbb{Z}$. For $k=1$ it is the Fubini–Study form of $\mathbb{CP}^3$; for $k=2$ it is the restriction of the Fubini–Study form of $\mathbb{CP}^5$ to the Klein quadric. **The Plücker form is invariant under $\mathrm{U}(4)$ and is the Kähler form of the Grassmannian as a symmetric space.**

## Summary

- $\operatorname{Gr}(k,4)$ has complex dimension $k(4-k)$ and real dimension $2k(4-k)$: dimensions $3,4,3$ for $k=1,2,3$.
- $\operatorname{Gr}(1,4)\cong\operatorname{Gr}(3,4)\cong\mathbb{CP}^3$; $\operatorname{Gr}(2,4)$ is the Klein quadric in $\mathbb{CP}^5$, of complex dimension $4$.
- The Plücker map embeds $\operatorname{Gr}(k,4)$ in $\mathbb{P}(\Lambda^k\mathbb{C}^4)$; for $k=1,3$ it is an isomorphism onto $\mathbb{CP}^3$, for $k=2$ it is the quadric $\operatorname{Pf}=0$.
- The Schubert cells are indexed by partitions in a $k\times(4-k)$ rectangle; there are $\binom{4}{k}$ of them, all even-dimensional, and $\chi(\operatorname{Gr}(k,4))=\binom{4}{k}$.
- The real Grassmannians $\operatorname{Gr}(k,\mathbb{R}^8)$ have dimensions $7,12,15,16$ for $k=1,2,3,4$.
- $\mathrm{U}(4)$ acts transitively with stabiliser $\mathrm{U}(k)\times\mathrm{U}(4-k)$; $\mathrm{GL}_4(\mathbb{C})$ with parabolic stabiliser; the Plücker form is the invariant Kähler form.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{Gr}(k,4)$ | the complex Grassmannian of $k$-planes in $\mathbb{C}^4$ |
| $\operatorname{Gr}(k,\mathbb{R}^8)$ | the real Grassmannian of $k$-planes in $\mathbb{R}^8$ |
| $C_\lambda$ | the Schubert cell of partition $\lambda$ |
| $\mathcal{K}$ | the Klein quadric $\operatorname{Gr}(2,4)\subset\mathbb{CP}^5$ |
| $P_k$ | the parabolic stabiliser of a $k$-plane in $\mathrm{GL}_4(\mathbb{C})$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space.
- [The Subspaces of $\mathbb{C}^4$](the-subspaces-of-c4.html), for the subspaces.
- [The Complex Projective Space $\mathbb{CP}^3$](the-complex-projective-space-cp3.html), for $\operatorname{Gr}(1,4)$.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html), for $\operatorname{Gr}(2,4)$.
- [Grassmannians and Stiefel Manifolds](grassmannians-and-stiefel-manifolds.html), for the general theory.
