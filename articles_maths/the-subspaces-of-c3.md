# __The Subspaces of $\mathbb{C}^{3}$__

## Introduction

This article classifies the subspaces of the complex three-dimensional space: the complex subspaces, the real subspaces, the subspaces selected by the complex structure $J$ and by the coordinate conjugation, and the Grassmannians that parametrise them.

The space and its basis are *The Complex Three-Dimensional Space*; the operator $J$ is *The Complex Structure $J$ on $\mathbb{C}^{3}$*. The forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{3}$*; the projective space of complex lines is *The Complex Projective Space $\mathbb{CP}^{2}$*. The general theory of Grassmannians is *Grassmannians and Stiefel Manifolds*.

## The Complex Subspaces

**A complex subspace of $\mathbb{C}^{3}$ has dimension $0,1,2$ or $3$.**

**Definition.** A **complex subspace** is a subset $W\subset\mathbb{C}^{3}$ closed under addition and under multiplication by complex scalars. A **complex line** has complex dimension $1$; a **complex plane** has complex dimension $2$; a **complex hyperplane** is a complex subspace of codimension one.

**Proposition (the four dimensions).** The complex subspaces are $\{0\}$, the complex lines $\mathbb{C}v$ with $v\neq0$, the complex planes, and $\mathbb{C}^{3}$.

*Proof.* A complex subspace of dimension $k$ is a $k$-dimensional complex vector space; in dimension $1$ it is spanned by one nonzero vector, in dimension $2$ by two independent vectors, and in dimension $3$ it is the whole space.

**Definition.** The **projective plane** is the set of complex lines,
$$
\mathbb{CP}^{2}=\{L\subset\mathbb{C}^{3}:\dim_{\mathbb{C}}L=1\}=\bigl(\mathbb{C}^{3}\setminus\{0\}\bigr)/\mathbb{C}^{\times},
$$
with homogeneous coordinates $[Q_1:Q_2:Q_3]$.

**Proposition (planes and hyperplanes coincide).** Every complex plane in $\mathbb{C}^{3}$ is the kernel of a nonzero complex-linear form, and every complex hyperplane has dimension $2$; a plane determines its annihilator line in the dual space.

*Proof.* A linear form $\ell\neq0$ on a three-dimensional space has a kernel of dimension $3-1=2$, and conversely a two-dimensional subspace is the kernel of any nonzero linear form vanishing on it.

**Proposition (lines and planes).** Any two distinct complex lines span a complex plane; two distinct complex planes meet in a complex line. Two complex lines in $\mathbb{C}^{3}$ need not meet: they may be skew.

*Proof.* Two independent vectors span a two-dimensional subspace. Two distinct planes have intersection of dimension at least $2+2-3=1$ and at most $2$, so exactly $1$. For skew lines take the spans of $e_x$ and of $e_y+e_z$; they have no common nonzero vector.

### The Flag and the Lattice of Subspaces

**A maximal chain is a flag $0\subset L\subset P\subset\mathbb{C}^{3}$.**

**Definition.** A **complete flag** of $\mathbb{C}^{3}$ is a chain
$$
0\subset L\subset P\subset\mathbb{C}^{3},\qquad \dim_{\mathbb{C}}L=1,\ \dim_{\mathbb{C}}P=2.
$$
The **flag variety** is the set of such chains.

**Proposition (the flag variety).** The flag variety is the set of pairs $(L,P)$ with $L\subset P$, and its complex dimension is $3$.

*Proof.* A line is a point of $\mathbb{CP}^{2}$, of complex dimension $2$; a plane containing the line corresponds to a line in $\mathbb{C}^{3}/L\cong\mathbb{C}^{2}$, that is a point of $\mathbb{CP}^{1}$, of complex dimension $1$. The total complex dimension is $2+1=3$.

**Remark (a lattice, not a chain).** The complex subspaces ordered by inclusion form a lattice of height three; the maximal chains are the flags, and the lattice is the union of all flags.

### The Dual

**The dual space has dimension $3$, and the annihilator reverses the inclusions.**

**Definition.** The **dual space** is $V^{*}=\operatorname{Hom}_{\mathbb{C}}(V,\mathbb{C})$, with dual basis $\ell^{1},\ell^{2},\ell^{3}$ defined by $\ell^{j}(Q)=Q_j$. The **annihilator** of a subspace $W$ is
$$
W^{\circ}=\{\ell\in V^{*}:\ell(w)=0\text{ for all }w\in W\}.
$$

**Proposition (the dimension formula).** For every subspace $W$, $\dim W+\dim W^{\circ}=3$, and $W^{\circ\circ}=W$ under $V^{**}=V$.

*Proof.* Extend a basis of $W$ to a basis of $V$; the dual forms vanishing on the members of that basis span exactly the annihilator, of dimension $3-\dim W$. The double annihilator has the same dimension as $W$ and contains it.

**Corollary (the Grassmannian duality).** The annihilator is a bijection $\operatorname{Gr}(1,3)\to\operatorname{Gr}(2,3)$ and identifies the projective plane with the dual projective plane:
$$
\operatorname{Gr}(1,3)=\mathbb{CP}^{2},\qquad \operatorname{Gr}(2,3)\cong\mathbb{CP}^{2}.
$$
Under the standard Hermitian form the identification reverses the inclusion.

## The Real Subspaces

**The real subspaces are the $\mathbb{R}$-linear subspaces of $\mathbb{R}^{6}$; two kinds are selected by $J$.**

**Definition.** Let $W\subset\mathbb{C}^{3}$ be a real subspace. It is **$J$-invariant** when $J(W)=W$, and **totally real** when $W\cap J(W)=\{0\}$.

**Proposition ($J$-invariant means complex).** A real subspace is $J$-invariant if and only if it is a complex subspace; such a subspace has even real dimension $2k$ with $k=0,1,2,3$.

*Proof.* If $W$ is complex, multiplication by $i$ preserves it. Conversely, if $J(W)=W$, then for $w\in W$ and $\lambda=a+ib$ one has $\lambda w=aw+bJ(w)\in W$, so $W$ is complex. A complex basis of $W$ is also a real basis paired as $v_j,iv_j$, hence the real dimension is even.

**Proposition (totally real subspaces).** A totally real subspace has real dimension at most $3$, and every subspace of the real form $\mathbb{R}^{3}=\{q_1e_x+q_2e_y+q_3e_z:q_j\in\mathbb{R}\}$ is totally real.

*Proof.* If $W\cap J(W)=0$, then $W$ and $J(W)$ are independent real subspaces of the same dimension, so $2\dim_{\mathbb{R}}W\le 6$. The real form satisfies $J(W)\cap W=0$ because its vectors have real coordinates and its $J$-images have pure imaginary coordinates.

**Remark (the intersection with the real form).** A complex subspace $W$ has $W\cap\mathbb{R}^{3}=\{0\}$ unless it contains a nonzero real vector. The real and imaginary parts of a complex basis give the two real subspaces $W_{\mathbb{R}}$ and $JW_{\mathbb{R}}$ when $W$ is defined over $\mathbb{R}$.

## The Grassmannians

**The complex Grassmannians of $\mathbb{C}^{3}$ are two copies of $\mathbb{CP}^{2}$ and a flag manifold.**

- $\operatorname{Gr}(1,3)=\mathbb{CP}^{2}$, of real dimension $4$.
- $\operatorname{Gr}(2,3)\cong\mathbb{CP}^{2}$ through the annihilator, of real dimension $4$.
- The flag manifold $\operatorname{Fl}(1,2;\mathbb{C}^{3})$ is the total space of the bundle over $\mathbb{CP}^{2}$ with fibre $\mathbb{CP}^{1}$, of real dimension $6$.

The real Grassmannians $\operatorname{Gr}(k,6)$ of the underlying $\mathbb{R}^{6}$ carry the restrictions of these varieties; they are *Grassmannians and Stiefel Manifolds*. The Klein quadric $\operatorname{Gr}(2,4)$ is a dimension-four object and does not occur in odd dimension; its place is taken here by the duality between $\operatorname{Gr}(1,3)$ and $\operatorname{Gr}(2,3)$.

## Summary

- The complex subspaces of $\mathbb{C}^{3}$ have dimensions $0,1,2,3$; lines form $\mathbb{CP}^{2}$, and planes form the dual $\mathbb{CP}^{2}$.
- The annihilator reverses inclusions and gives the dimension formula $\dim W+\dim W^{\circ}=3$.
- A real subspace is $J$-invariant exactly when it is complex; a totally real subspace has real dimension at most $3$; the real form has real dimension $3$ and is totally real.
- Two complex lines in $\mathbb{C}^{3}$ may be skew; the flag manifold has complex dimension $3$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb{CP}^{2}$ | the space of complex lines in $\mathbb{C}^{3}$ |
| $W^{\circ}$ | the annihilator of $W$ in $(\mathbb{C}^{3})^{*}$ |
| $J$-invariant | $J(W)=W$, equivalently $W$ is a complex subspace |
| totally real | $W\cap J(W)=\{0\}$ |
| $\mathbb{R}^{3}$ | the real form $\{q_1e_x+q_2e_y+q_3e_z\}$ |

## Further Reading

- [The Complex Three-Dimensional Space](the-complex-three-dimensional-space.html), for the space and the basis.
- [The Complex Structure $J$ on $\mathbb{C}^{3}$](the-complex-structure-j-on-c3.html), for $J$ and the real reading.
- [The Complex Projective Space $\mathbb{CP}^{2}$](the-complex-projective-space-cp2.html), for the space of complex lines.
- [The Grassmannians of $\mathbb{C}^{3}$](the-grassmannians-of-c3.html), for the Grassmannian description.
