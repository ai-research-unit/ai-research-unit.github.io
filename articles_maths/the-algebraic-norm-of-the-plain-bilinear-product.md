# __The Algebraic Norm of the Plain Bilinear Product__

## Introduction

The plain bilinear product of *The Plain Bilinear Product* has the plain form
$P(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle=\mathrm{Sc}(\tilde Q_1\tilde Q_2)$
as its scalar part, and the **plain algebraic norm** is that form read at its two equal arguments,
$P(\tilde Q)=\langle\tilde Q\rangle=\langle\tilde Q,\tilde Q\rangle$.
The form, its Gram matrix, its inertia and the fourfold comparison are *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms*; this article owns the algebraic norm, its complex cone and its properties.
The other three are *The Algebraic Norm of the Quaternionic Bilinear Product*, *The Algebraic Norm of the Plain Sesquilinear Product* and *The Algebraic Norm of the Quaternionic Sesquilinear Product*.

## Notational Conventions

The notation is that of *Comparison of the Four Products, Their Forms and Their Halves*, §*Notational Conventions*: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and central scalar imaginary $i$, the general element $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu\in\mathbb{C}$, the coefficientwise conjugation $\bar{\cdot}$, the quaternion conjugation ${}^{\natural}$, the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the sign vector $\varepsilon=(1,-1,-1,-1)$. The scalar part is $\mathrm{Sc}$; the centre–vector split is $\tilde Q=Q_t e_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$.

## The Algebraic Norm of an Operation

**Definition (algebraic norm).** The **algebraic norm** of a form is that form read at its two equal arguments, a function of one element. The four forms give four algebraic norms, written $P$, $N$, $H$ and $\mathrm{Kr}$.

**The value lies in the ring of the form.** It is complex for the two bilinear forms and real for the two sesquilinear ones. A form that vanishes identically gives the zero function, and that is the case of the four antisymmetric operations.

**The twelve operations carry these four and no more.** Symmetrisation keeps the scalar part of a product and antisymmetrisation kills it, so each family hands its form to two of its three operations and nothing to the third. The four are distinct as functions of one element: on $\vec e_x$, $i\vec e_x$ and $ie_t$ their value triples are $(-1,1,-1)$ for $P$, $(-1,-1,-1)$ for $N$, $(1,1,1)$ for $H$ and $(-1,-1,1)$ for $\mathrm{Kr}$.

## The Plain Algebraic Norm

**The plain norm, written $P$.**

$$
P(\tilde Q)=\langle\tilde Q\rangle=\langle\tilde Q,\tilde Q\rangle=\mathrm{Sc}(\tilde Q^{2})=\sum_\mu\varepsilon_\mu Q_\mu^{2}=Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2},
$$

the plain form read at two equal arguments. It is complex-valued and $\mathbb{C}$-quadratic, its Gram matrix on the coefficient basis is the sign matrix $\mathrm E=\operatorname{diag}(1,-1,-1,-1)$, and its realification is of inertia $(4,4)$. It is homogeneous of degree two under complex scalars,

$$
P(\lambda\tilde Q)=\lambda^{2}P(\tilde Q)\qquad(\lambda\in\mathbb{C}),
$$

so the centre acts by the square of the scalar and the phase circle by the square of the phase. The isometry group of the form, and hence of the norm, is $O_4(\mathbb{C})$, of real dimension $12$.

On the real quaternion subspace $\mathbb{B}_{H}$ the restriction is the Lorentz quadratic form $q_t^{2}-q_x^{2}-q_y^{2}-q_z^{2}$ of inertia $(1,3)$; on the two four-real-dimensional sectors the norm is definite, positive on $\mathbb{B}_{\Psi}$ and negative on $\mathbb{B}_{\Phi}$ (*Remarkable Subspaces and the Four General Products, Forms and Norms*). On the complex space as a whole it is neither positive nor negative, and its null set is the complex cone.

## The Complex Cone

**Definition.** The **null set** of the plain norm is the **complex cone**

$$
\mathcal C_P=\{\tilde Q\in\mathbb{B}:P(\tilde Q)=0\}
=\Bigl\{\tilde Q:Q_t^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}\Bigr\}.
$$

**Theorem (dimension and smoothness).** The complex cone is a complex cone of complex dimension $3$ and real dimension $6$ in $\mathbb{B}\cong\mathbb{C}^{4}$. Its singular locus is the origin alone; off the origin it is a smooth complex hypersurface. It is contractible, and its link in the Euclidean unit sphere $S^{7}$ is a compact smooth $5$-manifold.

*Proof.* $P$ is one homogeneous quadratic equation in the four complex coordinates, and its complex gradient $\nabla P=2(Q_t,-Q_x,-Q_y,-Q_z)$ vanishes exactly at the origin. Off the origin the equation cuts a smooth complex hypersurface of complex dimension $4-1=3$ and real dimension $8-2=6$. The cone is star-shaped at the origin, hence contractible, and it is the cone on its intersection with the unit sphere, which is therefore a smooth $5$-manifold.

**Theorem (the complex cone is the complex-linear image of the zero-divisor cone).** The complex-linear map

$$
L:\mathbb{B}\longrightarrow\mathbb{B},\qquad (Q_t,Q_x,Q_y,Q_z)\longmapsto(Q_t,iQ_x,iQ_y,iQ_z),
$$

carries the zero-divisor cone $\mathcal N=\{N=0\}$ onto the complex cone $\mathcal C_P$, and $P(L\tilde Q)=N(\tilde Q)$. Consequently $\mathcal C_P$ is diffeomorphic to the zero-divisor cone, and its link in the sphere is diffeomorphic to $S^{2}\times S^{3}$.

*Proof.* $P(Q_t,iQ_x,iQ_y,iQ_z)=Q_t^{2}-(iQ_x)^{2}-(iQ_y)^{2}-(iQ_z)^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=N(\tilde Q)$, and $L$ is a complex-linear automorphism of $\mathbb{C}^{4}$. The link of $\mathcal N$ is $S^{2}\times S^{3}$ (*The Topology of the Zero-Divisor Cone*); a complex-linear automorphism carries the cone and its link onto the cone and its link, and radial normalisation gives the diffeomorphism of the links.

**Remark (the projectivisation).** The complex cone is a cone over its projectivisation, the smooth quadric surface in $\mathbb{CP}^{3}$ cut by $Q_t^{2}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, which is isomorphic to $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$. The two rulings of the quadric surface are the two families of complex planes through the apex of the cone; the link $S^{2}\times S^{3}$ is a circle bundle over the projective quadric.

**Remark (the complement has no sign partition).** The plain norm is complex-valued, so it does not divide the complement of its null set by sign. The zero set is a complex hypersurface, of real codimension $2$ in the real eight-dimensional algebra, and its complement is the connected open dense set $\{\tilde Q:P(\tilde Q)\neq0\}$. The sign partition appears only on real slices: on the real quaternion subspace $\mathbb{B}_{H}$, where $P$ is real with inertia $(1,3)$, the complement is the union of the two open sets $\{P>0\}$ and $\{P<0\}$.

**Proposition (the cone on the real slices).** The complex cone meets a real slice of definite sign only at the origin; on the real quaternion subspace $\mathbb{B}_{H}$ it cuts the Lorentzian null cone of inertia $(1,3)$, of real dimension $3$, whose link in the unit sphere $S^{3}$ is $S^{2}\sqcup S^{2}$. On the vector subspace $\mathbb{B}_{V}=\mathbb{C}^{3}$ it cuts the isotropic cone $Q_x^{2}+Q_y^{2}+Q_z^{2}=0$, of complex dimension $2$ and real dimension $4$.

*Proof.* On $\mathbb{B}_{\Psi}$ the norm is positive definite and on $\mathbb{B}_{\Phi}$ it is negative definite, so the zero set there is the origin. On $\mathbb{B}_{H}$ the equation is the quadratic cone of Lorentz signature $(1,3)$. On $\mathbb{B}_{V}$ the scalar coordinate is absent and the equation is the isotropic cone of $\mathbb{C}^{3}$.

## The Level Sets

For a non-zero value $c$, the level set $\{P=c\}$ is a smooth complex affine quadric of complex dimension $3$ and real dimension $6$, a complex hyperboloid; the scaling action of $\mathbb{C}^{\times}$ carries one non-zero level onto another, since $P(\lambda\tilde Q)=\lambda^{2}P(\tilde Q)$.

On the real quaternion subspace $\mathbb{B}_{H}$ the level sets are the real hyperboloids of the Lorentz form of inertia $(1,3)$: for $c>0$ the two-sheeted hyperboloid with two contractible sheets, for $c<0$ the one-sheeted hyperboloid with the homotopy type of $S^{2}$, and for $c=0$ the double cone; the sheets of $P=1$ carry the hyperbolic three-space and the level $P=-1$ the de Sitter three-space (*The P Level Sets and the Hyperbolic Structure of the Quaternion Algebra*).

## The Properties of the Plain Norm

**Proposition (the plain norm is not multiplicative).** There are $\tilde Q_1,\tilde Q_2$ with $P(\tilde Q_1\tilde Q_2)\neq P(\tilde Q_1)P(\tilde Q_2)$. With $\tilde Q_1=\vec e_x$ and $\tilde Q_2=\vec e_y$,

$$
P(\vec e_x\vec e_y)=P(\vec e_z)=-1,\qquad P(\vec e_x)P(\vec e_y)=(-1)(-1)=1.
$$

*Proof.* $\vec e_x\vec e_y=\vec e_z$ and the three squares are $-e_t$, whose scalar part is $-1$.

**Proposition (the plain norm decides neither invertibility nor zero-divisorhood).** The unit $e_t+\vec e_x$ is non-zero and has $P(e_t+\vec e_x)=1-1=0$; the zero divisor $e_t+i\vec e_x$ has $P(e_t+i\vec e_x)=1-i^{2}=2$. Hence neither vanishing nor non-vanishing of $P$ decides the algebraic status of the element.

**Remark (the relation to the quaternionic norm).** The plain norm and the quaternionic norm differ only by the sign of the vector part,

$$
P(\tilde Q)=Q_t^{2}-\lvert\vec Q\rvert^{2}_{\mathrm{alg}},\qquad
N(\tilde Q)=Q_t^{2}+\lvert\vec Q\rvert^{2}_{\mathrm{alg}},
$$

with $\lvert\vec Q\rvert^{2}_{\mathrm{alg}}=Q_x^{2}+Q_y^{2}+Q_z^{2}$, and the complex-linear substitution $L$ of §*The Complex Cone* exchanges the two. The quaternionic norm is multiplicative and decides invertibility; the plain norm is not multiplicative and decides nothing. The difference is the sign of the vector part alone, and the two bilinear norms are the two sign choices.

**Summary of the properties.** The plain norm is complex-valued, $\mathbb{C}$-quadratic, homogeneous of degree two, of Gram matrix $\mathrm E$ and realification of inertia $(4,4)$, preserved by $O_4(\mathbb{C})$; it is not multiplicative and decides neither invertibility nor zero-divisorhood; its null set is the complex cone, of complex dimension $3$ and real dimension $6$, smooth off the apex, with link $S^{2}\times S^{3}$ and real slice the Lorentzian double cone on $\mathbb{B}_{H}$.

## Matrix Readings

Let $A=\mathsf M_2(\tilde Q)$ be the Pauli block of *$M_2(\mathbb{C})$ Pauli Representation*, $L(\tilde Q)=\mathrm I_2\otimes A$ and $M=L_{\mathrm{axf}}(\tilde Q)$ the left matrix of *$M_4(\mathbb{C})$ Axis-Free Representation*. The plain norm is the trace word
$$
P(\tilde Q)=\tfrac12\operatorname{tr}(A^2)=\tfrac14\operatorname{tr}(L^2)=\tfrac14\operatorname{tr}(M^2).
$$

**The square is not a scalar matrix.** With $A=Q_t\mathrm I_2-iW(\tilde Q)$ and $W(\tilde Q)^2=B^2\mathrm I_2$,
$$
A^2=(Q_t^2-B^2)\mathrm I_2-2iQ_tW(\tilde Q),
$$
so the traceless part $-2iQ_tW(\tilde Q)$ is the obstruction: $P$ is a trace and not an eigenvalue.

**The norm decides neither invertibility nor rank.** The block $A$ is singular exactly when $N(\tilde Q)=0$, so the rank of the matrix is blind to $P$: the unit $e_t+\vec e_x$ has $P=0$, and the zero divisor $e_t+i\vec e_x$ has $P=2$.

**The defect in matrix form.** The failure of multiplicativity reads
$$
\tfrac12\operatorname{tr}\bigl((A_1A_2)^2\bigr)\neq P(\tilde Q_1)P(\tilde Q_2),
$$
with the difference $-2(\vec Q_1\times\vec Q_2,\vec Q_1\times\vec Q_2)-4Q_{1t}Q_{2t}(\vec Q_1,\vec Q_2)$.

## Summary

The plain algebraic norm is the plain form read at two equal arguments,
$P(\tilde Q)=\sum_\mu\varepsilon_\mu Q_\mu^{2}=Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2}$.
It is complex-valued and $\mathbb{C}$-quadratic, its Gram matrix is the sign matrix $\mathrm E$ and its realification is of inertia $(4,4)$.
Its null set is the complex cone, of complex dimension $3$ and real dimension $6$, smooth off the origin, with link $S^{2}\times S^{3}$ and real slice the Lorentzian double cone.
It is not multiplicative: $P(\vec e_x\vec e_y)=-1\neq1=P(\vec e_x)P(\vec e_y)$; and it decides neither invertibility nor zero-divisorhood: the unit $e_t+\vec e_x$ has norm zero and the zero divisor $e_t+i\vec e_x$ has norm $2$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $P(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle$ | the plain bilinear form, $\mathrm{Sc}(\tilde Q_1\tilde Q_2)$ |
| $P(\tilde Q)=\langle\tilde Q\rangle=\langle\tilde Q,\tilde Q\rangle$ | the plain algebraic norm, $\sum_\mu\varepsilon_\mu Q_\mu^2$ |
| $\mathrm E=\operatorname{diag}(1,-1,-1,-1)$ | its Gram matrix |
| $(4,4)$ | the inertia of its realification |
| $\mathcal C_P$ | the complex cone, its null set, of complex dimension $3$ and real dimension $6$ |
| $S^{2}\times S^{3}$ | the link of the complex cone in the unit sphere $S^{7}$ |
| $O_4(\mathbb{C})$ | the isometry group of the plain form, of real dimension $12$ |

## Further Reading

- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product whose scalar part is the plain form.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the plain form and the fourfold comparison.
- [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html), [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html) and [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the other three algebraic norms.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html), for the cone $\mathcal N$ whose complex-linear image is the complex cone.
- [The P Level Sets and the Hyperbolic Structure of the Quaternion Algebra](the-p-level-sets-and-the-hyperbolic-structure-of-the-quaternion-algebra.html), for the hyperboloids on the real quaternion subspace.
- [The Norm Defined by a Form](the-norm-defined-by-a-form.html), for the distinction between the algebraic norm and the topological norm.
