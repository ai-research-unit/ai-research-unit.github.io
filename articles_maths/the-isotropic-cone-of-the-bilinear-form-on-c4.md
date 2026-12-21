# __The Isotropic Cone of the Bilinear Form on $\mathbb{C}^4$__

## Introduction

The standard bilinear form on $\mathbb{C}^4$ is
$$
B(Q,R)=\sum_\mu Q_\mu R_\mu=Q_tR_t+Q_xR_x+Q_yR_y+Q_zR_z
$$
in the basis $(e_t,e_x,e_y,e_z)$ with $b^2=+1$. The **isotropic cone** is the quadric cone
$$
\mathcal{Q}=\{Q\in\mathbb{C}^4:B(Q,Q)=Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}.
$$
It is a complex hypersurface of dimension three with an isolated singularity at the origin; its projectivisation is the smooth quadric surface
$$
Q^2=\{[Q]\in\mathbb{CP}^3:Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}\cong\mathbb{CP}^1\times\mathbb{CP}^1.
$$
The cone is the total space of a line bundle over $Q^2$ away from the vertex, and the two rulings of $Q^2$ give two families of planes on the cone.

This article treats the bilinear form, the cone and its projectivisation, the two rulings, the parametrisation by rank-one matrices, the real slice and the relation with the quadrics of the exterior square. The Hermitian form is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the exterior square and the Klein quadric are *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*; the other quadric of the space is *The Klein Quadric of $\mathbb{C}^4$*; the general projective theory is *Projective Varieties*. The dimension-two analogue is *The Isotropic Cone of the Bilinear Form on $\mathbb{C}^2$*.

**The isotropic cone in $\mathbb{C}^4$ is a three-dimensional quadric cone whose projectivisation is the smooth quadric surface $Q^2\cong\mathbb{CP}^1\times\mathbb{CP}^1$; the cone is ruled by two families of complex planes through the vertex, and it has no real nonzero points for the positive-definite real form.**

## The Bilinear Form and the Cone

**The bilinear form $B$ is symmetric and non-degenerate; its isotropic cone is a quadric cone of complex dimension three with a single singular point at the origin.**

**Definition.** The **bilinear form** is $B(Q,R)=\sum_\mu Q_\mu R_\mu$; the associated quadratic form is $q(Q)=B(Q,Q)=\sum_\mu Q_\mu^2$. The **isotropic cone** is $q^{-1}(0)$.

**Proposition (the form).** $B$ is symmetric, non-degenerate, and its matrix in the basis $(e_t,e_x,e_y,e_z)$ is the identity. Its polarisation is $B(Q,R)=\frac12(q(Q+R)-q(Q)-q(R))$.

*Proof.* The matrix is the $4\times4$ identity, hence symmetric and invertible. The polarisation identity follows by expanding $q(Q+R)$.

**Proposition (the singularity and the smooth locus).** The cone $\mathcal{Q}$ is a complex hypersurface of dimension $3$. Its singular locus is the single point $0$, and the smooth locus $\mathcal{Q}\setminus\{0\}$ is a $\mathbb{C}^\times$-bundle over the smooth projective quadric $Q^2$.

*Proof.* The gradient of $q$ is $2(Q_t,Q_x,Q_y,Q_z)$, which vanishes only at $0$; hence the only singular point is the vertex. The multiplicative group $\mathbb{C}^\times$ acts freely on $\mathcal{Q}\setminus\{0\}$ by scalar multiplication, and the quotient is the projectivised quadric $Q^2$.

**Proposition (rationality and parametrisation).** $Q^2$ is rational: projection from a point of $Q^2$ gives a birational map to $\mathbb{CP}^2$. In fact $Q^2$ is isomorphic to $\mathbb{CP}^1\times\mathbb{CP}^1$ by the Segre parametrisation, so it is rational via either ruling.

*Proof.* The quadric $Q^2$ is smooth of dimension two; the Segre embedding $\mathbb{CP}^1\times\mathbb{CP}^1\to\mathbb{CP}^3$ has image a quadric of equation $\det=0$, which is equivalent over $\mathbb{C}$ to $q=0$ by a linear change of coordinates. Hence $Q^2\cong\mathbb{CP}^1\times\mathbb{CP}^1$.

## The Two Rulings

**The smooth quadric surface $Q^2$ carries two rulings by projective lines; on the cone they lift to two families of complex planes through the vertex.**

**Proposition (the rulings).** Through every point of $Q^2$ pass exactly two projective lines contained in $Q^2$, one from each of two families; each family is parametrised by $\mathbb{CP}^1$, and two lines from the same family are disjoint while two lines from different families meet in one point.

*Proof.* Under $Q^2\cong\mathbb{CP}^1\times\mathbb{CP}^1$, the two families are the fibres of the two projections $\operatorname{pr}_1,\operatorname{pr}_2$; the fibres of a projection are disjoint and meet the fibres of the other projection in one point, since $\mathbb{CP}^1\times\mathbb{CP}^1$ is a product.

**Definition.** A **ruling plane** of the cone is the inverse image in $\mathcal{Q}$ of a projective line of one of the two rulings of $Q^2$; it is a two-dimensional complex linear subspace of $\mathbb{C}^4$ contained in $\mathcal{Q}$.

**Proposition (the planes).** Every projective line $L\subset Q^2$ lifts to a complex plane $\widetilde L\subset\mathbb{C}^4$ with $B|_{\widetilde L}=0$; conversely every two-dimensional subspace $\mathcal{S}\subset\mathbb{C}^4$ contained in $\mathcal{Q}$ is of this form. There are two families of such planes through the vertex.

*Proof.* The inverse image of a projective point is the line through the origin; the inverse image of the projective line is a two-dimensional linear subspace because the cone is invariant under scalars. The equation $q=0$ on $\mathcal{S}$ is the vanishing of the restriction of the quadratic form to $\mathcal{S}$.

**Remark (the difference from the Klein quadric).** The Klein quadric of *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$* is the smooth quadric $Q^4\subset\mathbb{P}(\Lambda^2\mathbb{C}^4)\cong\mathbb{CP}^5$ of lines in $\mathbb{CP}^3$. **The isotropic cone of this article is a different quadric: it lives in $\mathbb{C}^4$ (projectively in $\mathbb{CP}^3$) and parametrises the isotropic vectors of the bilinear form, not the lines of projective space.** The two are related by the duality between points and planes in $\mathbb{CP}^3$, but they are distinct varieties.

## The Rank-One Parametrisation

**The isotropic cone is the variety of rank-one $2\times2$ matrices under the determinant parametrisation; the two rulings are the two factorisations of a rank-one matrix.**

**Definition.** Let
$$
M(Q)=\begin{pmatrix}
Q_t+iQ_y & Q_x+iQ_z\\
-Q_x+iQ_z & Q_t-iQ_y
\end{pmatrix}.
$$

**Proposition (the determinant).** $\det M(Q)=-Q_t^2-Q_x^2-Q_y^2-Q_z^2=-q(Q)$; hence $Q\in\mathcal{Q}$ exactly when $M(Q)$ has rank at most one.

*Proof.* Compute the determinant:
$$
\det M=(Q_t+iQ_y)(Q_t-iQ_y)-(Q_x+iQ_z)(-Q_x+iQ_z)
=Q_t^2+Q_y^2-( -Q_x^2-Q_z^2)=-\sum_\mu Q_\mu^2.
$$
The determinant vanishes exactly when the two rows are linearly dependent, i.e. when the rank is at most one.

**Theorem (the parametrisation).** Every matrix $M$ with $\det M=0$ is of the form $M=uv^{T}$ for columns $u,v\in\mathbb{C}^2$, unique up to $(u,v)\mapsto(\lambda u,\lambda^{-1}v)$; hence
$$
\mathcal{Q}\setminus\{0\}\cong\{(u,v)\in\mathbb{C}^2\times\mathbb{C}^2:u\neq0,\ v\neq0\}/\mathbb{C}^\times,
$$
and the projectivisation is
$$
Q^2\cong\bigl(\mathbb{CP}^1\times\mathbb{CP}^1\bigr).
$$

*Proof.* A rank-one matrix is an outer product $uv^T$; the only ambiguity is scaling $u$ and $v$ inversely. Passing to projective classes of $u$ and $v$ gives the product $\mathbb{CP}^1\times\mathbb{CP}^1$, and the two rulings correspond to fixing $[u]$ or $[v]$.

**Remark (the two rulings via the parametrisation).** Fixing the projective class $[u]$ and varying $[v]$ gives one ruling; fixing $[v]$ and varying $[u]$ gives the other. **Thus the two families of planes on the isotropic cone are the scrolls of the two projections of the Segre quadric.**

## The Real Slice

**For the real form with $B$ positive definite, the real isotropic cone consists only of the origin; the complex cone has no real nonzero isotropic vectors, while real forms of other signatures have real cones.**

**Proposition (the positive-definite real slice).** On $\mathbb{R}^4\subset\mathbb{C}^4$, $q(Q)=\sum x_\mu^2>0$ for every nonzero real vector; hence $\mathcal{Q}\cap\mathbb{R}^4=\{0\}$.

*Proof.* The sum of squares of real numbers vanishes only when all are zero.

**Remark (the split real forms).** A real form of signature $(2,2)$ or $(1,3)$ admits a cone of real isotropic vectors, of real dimension three; the complex cone is the complexification of these real cones. **The choice $b^2=+1$ with positive-definite real part gives the complex cone with only the vertex on the real subspace; the other real forms show the real isotropy.** The general classification of the real forms and their cones is in *Projective Varieties* and *Several Complex Variables*.

## Summary

- The bilinear form $B(Q,R)=\sum_\mu Q_\mu R_\mu$ defines the isotropic cone $\mathcal{Q}=\{q=0\}\subset\mathbb{C}^4$, a three-dimensional quadric cone with singular locus $\{0\}$.
- Away from the vertex, $\mathcal{Q}$ is a $\mathbb{C}^\times$-bundle over the smooth quadric surface $Q^2\subset\mathbb{CP}^3$, and $Q^2\cong\mathbb{CP}^1\times\mathbb{CP}^1$.
- The quadric surface has two rulings by projective lines; their inverse images are two families of complex planes through the vertex, parametrised by $\mathbb{CP}^1$.
- Under the determinant parametrisation, $\mathcal{Q}$ is the variety of rank-one $2\times2$ matrices $uv^T$, and the two rulings are the two factorisations.
- For the positive-definite real form, $\mathcal{Q}\cap\mathbb{R}^4=\{0\}$; other real forms have nonzero real isotropic cones.
- The isotropic cone is distinct from the Klein quadric $Q^4\subset\mathbb{CP}^5$ of lines in $\mathbb{CP}^3$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $B(Q,R)=\sum_\mu Q_\mu R_\mu$ | the bilinear form on $\mathbb{C}^4$ |
| $q(Q)=B(Q,Q)$ | the quadratic form |
| $\mathcal{Q}=\{q=0\}$ | the isotropic cone in $\mathbb{C}^4$ |
| $Q^2\subset\mathbb{CP}^3$ | the smooth projective quadric, $\cong\mathbb{CP}^1\times\mathbb{CP}^1$ |
| $M(Q)$ | the $2\times2$ determinant matrix |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the bilinear form.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html), for the Klein quadric.
- [Projective Varieties](projective-geometry.html), for quadrics and their rulings.
- [The Isotropic Cone of the Bilinear Form on $\mathbb{C}^2$](the-isotropic-cone-of-the-bilinear-form-on-c2.html), for the dimension-two analogue.
