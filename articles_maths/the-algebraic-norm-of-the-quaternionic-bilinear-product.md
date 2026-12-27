# __The Algebraic Norm of the Quaternionic Bilinear Product__

## Introduction

The quaternionic bilinear product of *The Quaternionic Bilinear Product* has the quaternionic form
$N(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$
as its scalar part, and the **quaternionic algebraic norm** is that form read at its two equal arguments,
$N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}$.
It is the multiplicative norm of the algebra, the reduced norm and the criterion of invertibility.
The form, its Gram matrix, its inertia and the fourfold comparison are *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms*; this article owns the algebraic norm, its zero-divisor cone, its multiplicativity and its properties.
The other three are *The Algebraic Norm of the Plain Bilinear Product*, *The Algebraic Norm of the Plain Sesquilinear Product* and *The Algebraic Norm of the Quaternionic Sesquilinear Product*.

## Notational Conventions

The notation is that of *Comparison of the Four Products, Their Forms and Their Halves*, §*Notational Conventions*: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and central scalar imaginary $i$, the general element $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu\in\mathbb{C}$, the coefficientwise conjugation $\bar{\cdot}$, the quaternion conjugation ${}^{\natural}$, the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the sign vector $\varepsilon=(1,-1,-1,-1)$. The scalar part is $\mathrm{Sc}$; the centre–vector split is $\tilde Q=Q_t e_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$.

## The Algebraic Norm of an Operation

**Definition (algebraic norm).** The **algebraic norm** of a form is that form read at its two equal arguments, a function of one element. The four forms give four algebraic norms, written $P$, $N$, $H$ and $\mathrm{Kr}$.

**The value lies in the ring of the form.** It is complex for the two bilinear forms and real for the two sesquilinear ones. A form that vanishes identically gives the zero function, and that is the case of the four antisymmetric operations.

**The twelve operations carry these four and no more.** Symmetrisation keeps the scalar part of a product and antisymmetrisation kills it, so each family hands its form to two of its three operations and nothing to the third. The four are distinct as functions of one element: on $\vec e_x$, $i\vec e_x$ and $ie_t$ their value triples are $(-1,1,-1)$ for $P$, $(-1,-1,-1)$ for $N$, $(1,1,1)$ for $H$ and $(-1,-1,1)$ for $\mathrm{Kr}$.

## The Quaternionic Algebraic Norm

**The quaternionic norm, written $N$.**

$$
N(\tilde Q)=\langle\tilde Q\rangle_{\natural}=\langle\tilde Q,\tilde Q\rangle_{\natural}=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q)=\sum_\mu Q_\mu^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$

the quaternionic form read at two equal arguments. It is complex-valued, its Gram matrix is the identity $\mathrm I_4$, and its realification is of inertia $(4,4)$. It is homogeneous of degree two under complex scalars,

$$
N(\lambda\tilde Q)=\lambda^{2}N(\tilde Q)\qquad(\lambda\in\mathbb{C}),
$$

and its isometry group is $O_4(\mathbb{C})$, of real dimension $12$.

Its vanishing set is the zero-divisor cone $\mathcal N$, of real dimension six, and the norm is the reason the algebra has zero divisors at all.

**Proposition (multiplicativity).** $N$ is multiplicative:

$$
\langle\tilde Q_1\tilde Q_2\rangle_{\natural}=\langle\tilde Q_1\rangle_{\natural}\,\langle\tilde Q_2\rangle_{\natural}.
$$

*Proof.* Under the matrix representation $\mathsf{M}_2:\mathbb{B}\to M_2(\mathbb{C})$, $\mathsf{M}_2(\vec e_k)=-i\sigma_k$, the algebraic norm is the determinant, $\langle\tilde Q\rangle_{\natural}=\det\mathsf{M}_2(\tilde Q)$, as the computation of the determinant of $\mathsf{M}_2(\tilde Q)=Q_t\mathrm I-i\sum_kQ_k\sigma_k$ shows. The map $\mathsf{M}_2$ is an algebra homomorphism and the determinant is multiplicative, so $\langle\cdot\rangle_{\natural}$ is.

**Corollary (the inverse and the criterion).** For $N(\tilde Q)\neq0$,

$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)},\qquad
\tilde Q\tilde Q^{\natural}=N(\tilde Q)e_t.
$$

An element is invertible if and only if $N(\tilde Q)\neq0$; the group of invertibles is $\mathbb{B}^{\times}=\{N\neq0\}\cong GL_2(\mathbb{C})$, of real dimension $8$. The level set $N=1$ is the closed normal subgroup $\mathbb{B}^{\times}_1\cong SL_2(\mathbb{C})$, of real dimension $6$, non-compact, homotopy equivalent to $S^{3}$ (*The Biquaternion Group of Invertibles as a Topological Group*).

## The Zero-Divisor Cone

**Definition.** The **N-null set** of the quaternionic norm is the **zero-divisor cone**

$$
\mathcal N=\{\tilde Q\in\mathbb{B}:N(\tilde Q)=0\}
=\Bigl\{\tilde Q:Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}=0\Bigr\}.
$$

**Theorem (dimension and smoothness).** The zero-divisor cone is a complex cone of complex dimension $3$ and real dimension $6$ in $\mathbb{B}\cong\mathbb{C}^{4}$. Its only singular point is its apex, the origin; the punctured cone $\mathcal N\setminus\{0\}$ is a smooth complex $3$-manifold. The cone is contractible, and it is the cone on its link.

*Proof.* $N$ is one homogeneous quadratic equation in the four complex coordinates, and its complex gradient $2(Q_t,Q_x,Q_y,Q_z)$ vanishes only at the origin. Off the origin the equation cuts a smooth complex hypersurface of complex dimension $4-1=3$ and real dimension $8-2=6$. The cone is star-shaped at the apex, hence contractible.

**Theorem (the link is $S^{2}\times S^{3}$).** The link $L=\mathcal N\cap S^{7}$ is diffeomorphic to $S^{2}\times S^{3}$, and the punctured cone $\mathcal N\setminus\{0\}$ is diffeomorphic to $S^{2}\times S^{3}\times\mathbb{R}_{>0}$; its homotopy type is that of $S^{2}\times S^{3}$.

*Proof.* This is the theorem of *The Topology of the Zero-Divisor Cone*, obtained from the rank-one matrix factorisation in the $2\times2$ model: an N-null element is a rank-one matrix $uv^{\mathsf T}$ with $v^{\mathsf T}u=0$.

**The strata of the cone.** The cone is the union of two strata:

- the **pure stratum** $\{Q_t=0,\ \vec Q^{2}=0\}=\{\vec Q\neq0,\ \tilde Q^{2}=0\}$, of complex dimension $2$ and real dimension $4$, the non-zero nilpotents of index two;
- the **non-pure stratum** $\{Q_t\neq0\}$, of complex dimension $3$ and real dimension $6$, whose elements are non-zero complex multiples of non-trivial idempotents since $\tilde Q^{2}=2Q_t\tilde Q$.

The punctured cone is the zero-divisor set $\mathcal Z=\mathbb{B}\setminus(\{0\}\cup\mathbb{B}^{\times})$, and it is stable under multiplication by non-zero complex scalars (*Introduction to the Four Strata of N-Regularity and Radiality*).

**Remark (the complement).** The complement of the zero-divisor cone is the group of invertibles $\mathbb{B}^{\times}$, open and dense in the algebra; the cone has real codimension $2$ and is the support of the non-invertible elements. Because the norm is complex-valued, there is no real sign partition of the complement; the cone is a complex hypersurface, not a real wall.

**Proposition (the cone on the real slices).** On the real quaternion subspace $\mathbb{B}_{H}$ and on the anti-quaternion subspace $\mathbb{B}_{iH}$ the norm is definite (positive and negative respectively), so the cone meets those slices only at the origin. On the Hermitian subspace $\mathbb{B}_{\Psi}$ and on the anti-Hermitian subspace $\mathbb{B}_{\Phi}$ the restriction is Lorentzian, of inertia $(1,3)$ and $(3,1)$, and the cone cuts the three-dimensional N-null cone of the slice, whose link is $S^{2}\sqcup S^{2}$.

*Proof.* The inertias are those of *Remarkable Subspaces and the Four General Products, Forms and Norms*; the real slice statement is that of *The Topology of the Zero-Divisor Cone*, §*The Real Slices*.

## The Level Sets

For a non-zero value $c$, the level set $\{N=c\}$ is a smooth complex affine quadric of complex dimension $3$ and real dimension $6$; for $c=0$ it degenerates to the zero-divisor cone. The value $c=1$ is the determinant-one group $\mathbb{B}^{\times}_1\cong SL_2(\mathbb{C})$, and the scaling action $\tilde Q\mapsto\lambda\tilde Q$ carries the level $c$ to the level $\lambda^{2}c$.

On the real quaternion subspace $\mathbb{B}_{H}$ the norm is the positive definite sum of four squares, so its level sets are the three-spheres $S^{3}_{\sqrt c}$; on the Lorentzian slices the real level sets are the hyperboloids of the corresponding indefinite form.

## The Properties of the Quaternionic Norm

**Theorem (multiplicativity and the reduced norm).** $N$ is the only multiplicative algebraic norm of the four, and it is the reduced norm of the algebra. Under the matrix model it is the determinant, and the determinant sequence

$$
1\longrightarrow\mathbb{B}^{\times}_1\longrightarrow\mathbb{B}^{\times}\xrightarrow{\ \det\ }\mathbb{C}^{\times}\longrightarrow1
$$

identifies $\{N=1\}$ with the determinant-one group.

**Remark (what the norm decides).** The quaternionic norm answers *when is the element invertible*: $N(\tilde Q)\neq0$ exactly for invertible $\tilde Q$. It does not give a distance: $N$ is complex-valued, and its realification has inertia $(4,4)$, so it is not definite and has a non-trivial N-null cone. It is not a topological norm; the topological norm is the square root of $H$.

**Remark (the relation to the plain norm).** The quaternionic and plain norms differ by the sign of the vector part,

$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},\qquad
P(\tilde Q)=Q_t^{2}-Q_x^{2}-Q_y^{2}-Q_z^{2},
$$

and the complex-linear substitution $(Q_t,Q_x,Q_y,Q_z)\mapsto(Q_t,iQ_x,iQ_y,iQ_z)$ exchanges the two norms and their cones. The sign alone decides multiplicativity and invertibility.

**Summary of the properties.** The quaternionic norm is complex-valued, $\mathbb{C}$-quadratic, homogeneous of degree two, of Gram matrix $\mathrm I_4$ and realification of inertia $(4,4)$, preserved by $O_4(\mathbb{C})$; it is multiplicative and is the reduced norm and the criterion of invertibility; it is not definite. Its N-null set is the zero-divisor cone, of complex dimension $3$ and real dimension $6$, smooth off the apex, with link $S^{2}\times S^{3}$, two strata and real slice the Lorentzian double cone on $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{\Phi}$.

## Matrix Readings

Let $A=\mathsf M_2(\tilde Q)$, $L(\tilde Q)=\mathrm I_2\otimes A$ and $M=L_{\mathrm{axf}}(\tilde Q)$. The quaternionic norm is the determinant and a trace word:
$$
N(\tilde Q)=\det A=\tfrac12\operatorname{tr}(A^{\natural}A)=\tfrac14\operatorname{tr}(L^{\mathsf T}L)=\tfrac14\operatorname{tr}(M^{\mathsf T}M),
$$
where $A^{\natural}=\sigma_2A^{\mathsf T}\sigma_2=\operatorname{adj}A$ and $M^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural})$.

**The word is a scalar matrix.** $A^{\natural}A=N(\tilde Q)\mathrm I_2$ and $L^{\mathsf T}L=M^{\mathsf T}M=N(\tilde Q)\mathrm I_4$, so the quaternionic norm is the only one of the four that is an eigenvalue of its word. At the regular size $\det L=\det M=N(\tilde Q)^2$, and the square root is taken by the block.

**Multiplicativity.** $\det(A_1A_2)=\det A_1\det A_2$ gives $N(\tilde Q_1\tilde Q_2)=N(\tilde Q_1)N(\tilde Q_2)$, exact at the element size.

**The singular locus.** $\operatorname{rank}A=2,1,0$ according as $N\neq0$, $N=0$ with $A\neq0$, and $A=0$; $\operatorname{rank}L=\operatorname{rank}M\in\{0,2,4\}$. The N-null cone $N=0$ is the singular locus of all three displays.

## Summary

The quaternionic algebraic norm is the quaternionic form read at two equal arguments,
$N(\tilde Q)=\sum_\mu Q_\mu^{2}=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2}$.
It is complex-valued, of Gram matrix $\mathrm I_4$ and realification of inertia $(4,4)$, and its vanishing set is the zero-divisor cone $\mathcal N$, of complex dimension $3$ and real dimension $6$; the cone is smooth off the apex, contractible, with link $S^{2}\times S^{3}$, and its two strata are the nilpotents and the idempotent multiples.
It is the only multiplicative one of the four algebraic norms, the reduced norm of the algebra: an element is invertible if and only if $N(\tilde Q)\neq0$, the invertibles form $GL_2(\mathbb{C})$ and the norm-one group $\{N=1\}$ is $SL_2(\mathbb{C})$.
It is not definite; no algebraic norm is both definite and multiplicative, because of the zero divisors.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $N(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural}$ | the quaternionic bilinear form, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2)$ |
| $N(\tilde Q)=\langle\tilde Q\rangle_{\natural}$ | the quaternionic algebraic norm, $\sum_\mu Q_\mu^2$ |
| $\mathrm I_4$ | its Gram matrix |
| $(4,4)$ | the inertia of its realification |
| $\mathcal N$ | its N-null set, the zero-divisor cone, of complex dimension $3$ and real dimension $6$ |
| $S^{2}\times S^{3}$ | the link of the zero-divisor cone in the unit sphere $S^{7}$ |
| $O_4(\mathbb{C})$ | the isometry group of the quaternionic form, of real dimension $12$ |
| $\mathbb{B}^{\times}_1\cong SL_2(\mathbb{C})$ | the norm-one group $\{N=1\}$ |

## Further Reading

- [The Quaternionic Bilinear Product](the-quaternionic-bilinear-product.html), for the product whose scalar part is the quaternionic form.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the quaternionic form and the fourfold comparison.
- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html) and [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the other three algebraic norms.
- [The Topology of the Zero-Divisor Cone](the-topology-of-the-zero-divisor-cone.html), for the link $S^{2}\times S^{3}$, the strata and the real slices of the cone.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the invertibility criterion read on the elements.
- [The Biquaternion Group of Invertibles as a Topological Group](the-biquaternion-group-of-invertibles-as-a-topological-group.html), for the group of invertibles and the determinant-one group.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html), for the comparison of the four N-null sets.
