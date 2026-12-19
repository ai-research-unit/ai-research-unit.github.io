# __The Subspaces of $\mathbb{C}^4$__

## Introduction

This article classifies the subspaces of the complex four-dimensional space: the complex subspaces and their Grassmannians and flags, the dual and the annihilator, the real subspaces and the two kinds of real planes, the $J$-invariant and the totally real subspaces, and the isotropic subspaces of the bilinear and of an alternating form.

The space and the element are *The Complex Four-Dimensional Space*; the operator $J$ is *The Complex Structure $J$*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the orthogonal complements and the projections are *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*; the dual is *The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing*. The general theory of Grassmannians is *Grassmannians and Stiefel Manifolds*.

**The two classifications that matter are the complex one, which has five dimensions $0,1,2,3,4$, and the real one, which has nine dimensions and the trichotomy of $J$-invariant, mixed and totally real subspaces.** The article states both, then reads the forms on them.

## The Complex Subspaces

**A complex subspace of $\mathbb{C}^4$ has dimension $0,1,2,3$ or $4$; the subspaces of a given dimension form a Grassmannian of complex dimension $k(4-k)$, and the hyperplanes are the dual projective space.**

**Definition.** A **complex subspace** is a subset $W\subset\mathbb{C}^4$ closed under addition and under multiplication by complex scalars. A **complex line** is a complex subspace of dimension $1$; a **complex hyperplane** is a complex subspace of codimension one, that is the kernel of a nonzero complex-linear form.

**Proposition (the five dimensions).** The complex subspaces are $\{0\}$ (dimension $0$), the lines (dimension $1$), the planes (dimension $2$), the hyperplanes (dimension $3$) and $\mathbb{C}^4$ (dimension $4$). For every $k$ the subspaces of dimension $k$ form the Grassmannian
$$
\operatorname{Gr}(k,4)=\{W\subset\mathbb{C}^4:\dim_{\mathbb{C}}W=k\},
$$
of complex dimension $k(4-k)$ and real dimension $2k(4-k)$.

*Proof.* A $k$-dimensional subspace is the row space of a $k\times4$ matrix of rank $k$; the parameters are $4k$ entries minus the $k^2$ parameters of the stabiliser $\mathrm{GL}_k(\mathbb{C})$, that is $k(4-k)$ complex parameters. The real dimension is twice the complex one.

**The values are:**

| $k$ | Grassmannian | complex dimension | real dimension | identification |
|---|---|---|---|---|
| $0$ | a point | $0$ | $0$ | $\{0\}$ |
| $1$ | $\operatorname{Gr}(1,4)=\mathbb{CP}^3$ | $3$ | $6$ | the space of complex lines |
| $2$ | $\operatorname{Gr}(2,4)$ | $4$ | $8$ | the Klein quadric in $\mathbb{P}^5$ |
| $3$ | $\operatorname{Gr}(3,4)\cong\mathbb{CP}^3$ | $3$ | $6$ | the space of hyperplanes, the dual projective space |
| $4$ | a point | $0$ | $0$ | $\mathbb{C}^4$ |

**Proposition (lines, hyperplanes and incidence).** A complex line is $L=\mathbb{C}v$ with $v\neq0$, and the lines form the projective space $\mathbb{CP}^3=(\mathbb{C}^4\setminus\{0\})/\mathbb{C}^{\times}$. A complex hyperplane is $H=\ker\ell$ with $\ell\in(\mathbb{C}^4)^{*}\setminus\{0\}$, and the hyperplanes form the projective space of the dual, $\mathbb{P}(V^{*})\cong\mathbb{CP}^3$. A line $L=\mathbb{C}v$ lies in the hyperplane $H=\ker\ell$ exactly when $\ell(v)=0$.

*Proof.* Two nonzero vectors span the same line exactly when each is a complex multiple of the other; two nonzero functionals have the same kernel exactly when each is a complex multiple of the other. The incidence is the definition of the kernel.

**Remark (the duality of lines and hyperplanes).** The annihilator $W^{\circ}=\{\ell:\ell(W)=0\}$ is a bijection between the $k$-dimensional subspaces and the $(4-k)$-dimensional subspaces, reversing the inclusions, and a line corresponds to a hyperplane. **There is no canonical isomorphism between the space and its dual**; the form $B$ gives a symmetric one and a nondegenerate alternating form gives a symplectic one. The annihilator and the dual are *The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing*.

## Flags and the Lattice of Subspaces

**The complex subspaces form a lattice of height four; a maximal chain is a complete flag, and the complete flags have complex dimension $6$.**

**Definition.** A **flag** of $\mathbb{C}^4$ is a chain of complex subspaces
$$
0\subset W_1\subset W_2\subset\cdots\subset W_k\subset\mathbb{C}^4,\qquad \dim_{\mathbb{C}}W_j=j.
$$
A **complete flag** has $k=3$ and dimensions $1,2,3$; a **partial flag** of type $(d_1,\dots,d_k)$ has $\dim W_j=d_j$ with $0<d_1<\cdots<d_k<4$.

**Proposition (the dimensions of the flag varieties).** The complete flag variety has complex dimension $6$ and real dimension $12$. A partial flag variety of type $(d_1,\dots,d_k)$ has complex dimension
$$
\sum_{j=1}^{k}(d_{j+1}-d_j)(4-d_{j+1})\quad\text{with }d_0=0,\ d_{k+1}=4,
$$
equivalently the number of pairs $(a,b)$ with $1\leq a\neq b\leq4$ separated by the flag; in particular the flag variety of type $(1,2)$ has complex dimension $5$ and that of type $(2)$ is $\operatorname{Gr}(2,4)$ of complex dimension $4$.

*Proof.* Choose successively a line in $\mathbb{C}^4$ ($3$ parameters), a line in the $3$-dimensional quotient ($2$ parameters), a line in the $2$-dimensional quotient ($1$ parameter): the sum is $3+2+1=6$. For a partial flag, the same successive choice gives the product of the Grassmannian dimensions of the successive quotients; for the type $(1,2)$ the sum is $3+2=5$.

**Proposition (the lattice).** The set of complex subspaces ordered by inclusion is a bounded lattice of height $4$: the meet is the intersection, the join is the sum, the least element is $\{0\}$ and the greatest is $\mathbb{C}^4$. **It is not a chain**: two distinct lines are incomparable, and their join is a plane. A complete flag is a maximal chain, and every maximal chain is complete.

*Proof.* The intersection and the sum of subspaces are subspaces, and they are the meet and the join for inclusion. The dimension formula $\dim(W_1+W_2)+\dim(W_1\cap W_2)=\dim W_1+\dim W_2$ gives the lattice laws. Two distinct lines have zero intersection and span a plane, so they are incomparable; a maximal chain must increase the dimension by one at each step.

**Remark (the flag variety and the unitary group).** A complete flag is the same thing as a chain of orthogonal projections $0=P_0\leq P_1\leq P_2\leq P_3\leq P_4=I$ with $\operatorname{rank}P_j=j$, and the unitary group $\mathrm{U}(4)$ acts transitively on the flags with stabiliser the diagonal torus $\mathrm{U}(1)^4$; the flag variety is $\mathrm{U}(4)/\mathrm{U}(1)^4$, of real dimension $16-4=12$. The projections are *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*.

## The Real Subspaces

**A real subspace of $\mathbb{C}^4$ has real dimension $0$ to $8$; the $J$-invariant ones are the complex subspaces, the totally real ones have dimension at most $4$, and in even dimensions there are mixed subspaces.**

**Definition.** A **real subspace** is a subset closed under addition and under multiplication by real scalars; its **real dimension** is written $\dim_{\mathbb{R}}W$. The real Grassmannian $\operatorname{Gr}_k(\mathbb{R}^8)$ of real $k$-planes has real dimension $k(8-k)$.

**Proposition (the real dimensions).** The real subspaces of $\mathbb{C}^4$ have real dimensions $0,1,\dots,8$, and the real Grassmannian $\operatorname{Gr}_k(\mathbb{R}^8)$ has dimension $k(8-k)$, with values $0,7,12,15,16,15,12,7,0$.

*Proof.* The dimension formula for a real Grassmannian is the same as the complex one: $8k-k^2$.

**Definition.** A real subspace $W$ is **$J$-invariant** when $JW=W$, and **totally real** when $W\cap JW=\{0\}$.

**Proposition ($J$-invariant is complex).** A real subspace is $J$-invariant exactly when it is a complex subspace; in particular its real dimension is even and equals $2\dim_{\mathbb{C}}W$.

*Proof.* If $JW=W$, then multiplication by $i$ preserves $W$, so $W$ is closed under complex scalars. Conversely a complex subspace is closed under $J$. The real dimension is twice the complex one.

**Proposition (the trichotomy).** For every real subspace $W$, the intersection $W\cap JW$ is $J$-invariant, hence a complex subspace of $W$. There are three cases:
- if $W\cap JW=W$, then $W$ is complex (its real dimension is even);
- if $W\cap JW=\{0\}$, then $W$ is totally real and $\dim_{\mathbb{R}}W\leq4$;
- otherwise $W$ is **mixed**, containing the complex subspace $W\cap JW$ of positive even dimension and not contained in it.

*Proof.* The intersection is $J$-invariant because $J(W\cap JW)\subset JW\cap J^2W=JW\cap W$. The three cases are exhaustive by the two equalities. If $W\cap JW=\{0\}$, the sum $W+JW$ has dimension $2\dim_{\mathbb{R}}W\leq8$, hence $\dim_{\mathbb{R}}W\leq4$.

**Proposition (the low dimensions).** In real dimension $2$ a subspace is either a complex line or a totally real plane. In real dimension $3$ a subspace is either totally real or contains a unique complex line (the case $W\cap JW$ of real dimension $2$). In real dimension $4$ a subspace is one of three kinds: $W\cap JW$ of dimension $4$ (a complex plane), of dimension $2$ (mixed, containing a unique complex line), or of dimension $0$ (totally real).

*Proof.* In dimension $2$, $W\cap JW$ is a $J$-invariant subspace of the real $2$-plane, hence has real dimension $0$ or $2$; the two cases are the two kinds. In dimension $3$, a $J$-invariant subspace has even real dimension, so $0$ or $2$; $2$ gives a complex line $W\cap JW$. In dimension $4$, the even dimension of $W\cap JW$ is $0,2,4$, giving the three cases.

**Remark (the totally real $4$-planes).** A totally real $4$-plane $W$ satisfies $V=W\oplus JW$, so the map $w_1+Jw_2\mapsto w_1\otimes1+w_2\otimes i$ is an isomorphism of $W\otimes_{\mathbb{R}}\mathbb{C}$ with $V$; such a plane is a **real form** of $V$. The set of real forms is the space of antilinear involutions of *The Antilinear Maps on $\mathbb{C}^4$*; it is the homogeneous space $\mathrm{GL}_4(\mathbb{C})/\mathrm{GL}_4(\mathbb{R})$, of real dimension $32-16=16$. **The real span of the four basis vectors is one of them.**

## The Isotropic Subspaces

**The isotropic subspaces of $B$ have dimension at most $2$ and come in two families; the isotropic subspaces of a nondegenerate alternating form have dimension at most $2$ and are the Lagrangian subspaces.**

**Definition.** Let $B$ be the standard bilinear form $B(Q,R)=\sum_\mu Q_\mu R_\mu$. A subspace $W$ is **$B$-isotropic** when $B(Q,R)=0$ for all $Q,R\in W$; equivalently $B(Q,Q)=0$ for all $Q\in W$.

*Proof of the equivalence.* In characteristic not two, $B(Q,R)=\tfrac12\bigl(B(Q+R,Q+R)-B(Q,Q)-B(R,R)\bigr)$ for the symmetric form $B$.

**Theorem (the isotropic subspaces of $B$).** The maximal $B$-isotropic subspaces have complex dimension $2$. They form two families, each parametrised by $\mathbb{CP}^1$; a subspace of one family meets every subspace of the other in a complex line, and two distinct subspaces of the same family meet only at the origin. Every isotropic subspace of dimension at most $2$ is contained in a maximal one; there are no isotropic subspaces of dimension $3$ or $4$.

*Proof.* An isotropic subspace of dimension $k$ is a totally isotropic subspace of a nondegenerate symmetric form of rank $4$; by Witt's theorem the maximal dimension is the Witt index $2$. The two families and the incidence are computed in *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*, where the isotropic cone is the smooth quadric $\mathbb{CP}^1\times\mathbb{CP}^1$ and the two families are its two rulings.

**Definition.** Let $\omega$ be a nondegenerate alternating form on $V$. A subspace $W$ is **$\omega$-isotropic** when $\omega(Q,R)=0$ for all $Q,R\in W$; a maximal isotropic subspace is a **Lagrangian** subspace.

**Theorem (the Lagrangian subspaces).** For a nondegenerate alternating form $\omega$ on $\mathbb{C}^4$, every isotropic subspace has complex dimension at most $2$, and the Lagrangian subspaces have complex dimension $2$. They form the Lagrangian Grassmannian
$$
\Lambda(2,4)=\{W:\dim_{\mathbb{C}}W=2,\ \omega(W,W)=0\},
$$
of complex dimension $3$; the symplectic group $\mathrm{Sp}_4(\mathbb{C})$ acts transitively on it.

*Proof.* In a symplectic basis $\omega=\sum_{j=1}^2 df_j\wedge dg_j$, a Lagrangian subspace projects isomorphically onto the span of the $f$'s, and it is the graph of a symmetric linear map from that space to its dual; the space of symmetric $2\times2$ matrices has complex dimension $3$. The transitivity is the Witt extension theorem for symplectic forms.

**Proposition (the Hermitian orthogonal complement).** For the standard Hermitian form $H$ and a complex subspace $W$, the orthogonal complement $W^{\perp}=\{Q:H(Q,R)=0\ \forall R\in W\}$ is a complex subspace with
$$
\dim_{\mathbb{C}}W+\dim_{\mathbb{C}}W^{\perp}=4,\qquad W^{\perp\perp}=W.
$$
The form $H$ is positive definite, so $W\cap W^{\perp}=\{0\}$ and $V=W\oplus W^{\perp}$; the orthogonal projection $P_W$ has range $W$ and kernel $W^{\perp}$.

*Proof.* This is *The Sesquilinear Forms on $\mathbb{C}^4$* and *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$*. Positivity gives $W\cap W^{\perp}=\{0\}$: if $Q$ is in both, $H(Q,Q)=0$ with $Q\in W$, hence $Q=0$.

**Remark (three notions of isotropic).** The three are not the same: $B$-isotropic refers to the symmetric form and gives the quadric of the previous paragraph; $\omega$-isotropic refers to a chosen alternating form; $H$-orthogonality is a positive definite complement and has no isotropic vectors. **A complex subspace can be $B$-isotropic and not $\omega$-isotropic for a chosen $\omega$**, and conversely; the two spaces of forms are linked only by the Hodge star and the Pfaffian.

## Summary

- The complex subspaces have dimensions $0,1,2,3,4$; the Grassmannian $\operatorname{Gr}(k,4)$ has complex dimension $k(4-k)$ and real dimension $2k(4-k)$; lines and hyperplanes both form a $\mathbb{CP}^3$.
- The complex subspaces form a lattice of height four; complete flags have complex dimension $6$, and a complete flag is a chain of orthogonal projections; the flag variety is $\mathrm{U}(4)/\mathrm{U}(1)^4$.
- A real subspace is $J$-invariant exactly when complex, totally real when $W\cap JW=\{0\}$ (dimension at most $4$), and mixed otherwise; in real dimension $2$ there are two kinds, in dimension $3$ two kinds, in dimension $4$ three kinds.
- The totally real $4$-planes are the real forms, forming $\mathrm{GL}_4(\mathbb{C})/\mathrm{GL}_4(\mathbb{R})$ of real dimension $16$.
- The maximal $B$-isotropic subspaces have complex dimension $2$ and form two families of $\mathbb{CP}^1$; the Lagrangian subspaces of a nondegenerate alternating form have dimension $2$ and form a complex threefold.
- The $H$-orthogonal complement has dimension $4-\dim W$ and $V=W\oplus W^{\perp}$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\operatorname{Gr}(k,4)$ | the complex Grassmannian, complex dimension $k(4-k)$ |
| $W^{\circ}$ | the annihilator in the dual |
| $W^{\perp}$ | the orthogonal complement for $H$ |
| $W\cap JW$ | the complex part of a real subspace |
| $\operatorname{Fl}(d_1,\dots,d_k;4)$ | the flag variety of type $(d_1,\dots,d_k)$ |
| $\Lambda(2,4)$ | the Lagrangian Grassmannian, complex dimension $3$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Complex Structure $J$](the-complex-structure-j.html), for the commutation rule and the real forms.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the isotropic cone and the Lagrangian subspaces.
- [The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing](the-dual-of-c4-and-the-sesquilinear-pairing.html), for the annihilator and the dual.
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^4$](the-adjoint-and-the-spectral-theorem-on-c4.html), for the orthogonal projections.
