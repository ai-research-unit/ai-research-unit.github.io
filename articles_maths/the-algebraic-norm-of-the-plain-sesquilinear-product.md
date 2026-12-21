# __The Algebraic Norm of the Plain Sesquilinear Product__

## Introduction

The plain sesquilinear product of *The Plain Sesquilinear Product* has the Hermitian form
$H(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$
as its scalar part, and the **Hermitian algebraic norm** is that form read at its two equal arguments,
$H(\tilde Q)=\langle\tilde Q\rangle_{*}=\langle\tilde Q,\tilde Q\rangle_{*}$.
It is the positive definite norm of the algebra and the square of the Euclidean norm.
The form, its Gram matrix, its inertia and the fourfold comparison are *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms*; this article owns the algebraic norm, its sphere and its properties.
The other three are *The Algebraic Norm of the Plain Bilinear Product*, *The Algebraic Norm of the Quaternionic Bilinear Product* and *The Algebraic Norm of the Quaternionic Sesquilinear Product*.

## Notational Conventions

The notation is that of *Comparison of the Four Products, Their Forms and Their Halves*, §*Notational Conventions*: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and central scalar imaginary $i$, the general element $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu\in\mathbb{C}$, the coefficientwise conjugation $\bar{\cdot}$, the quaternion conjugation ${}^{\natural}$, the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the sign vector $\varepsilon=(1,-1,-1,-1)$. The scalar part is $\mathrm{Sc}$; the centre–vector split is $\tilde Q=Q_t e_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$.

## The Algebraic Norm of an Operation

**Definition (algebraic norm).** The **algebraic norm** of a form is that form read at its two equal arguments, a function of one element. The four forms give four algebraic norms, written $P$, $N$, $H$ and $\mathrm{Kr}$.

**The value lies in the ring of the form.** It is complex for the two bilinear forms and real for the two sesquilinear ones. A form that vanishes identically gives the zero function, and that is the case of the four antisymmetric operations.

**The twelve operations carry these four and no more.** Symmetrisation keeps the scalar part of a product and antisymmetrisation kills it, so each family hands its form to two of its three operations and nothing to the third. The four are distinct as functions of one element: on $\vec e_x$, $i\vec e_x$ and $ie_t$ their value triples are $(-1,1,-1)$ for $P$, $(-1,-1,-1)$ for $N$, $(1,1,1)$ for $H$ and $(-1,-1,1)$ for $\mathrm{Kr}$.

## The Hermitian Algebraic Norm

**The Hermitian norm, written $H$.**

$$
H(\tilde Q)=\langle\tilde Q\rangle_{*}=\langle\tilde Q,\tilde Q\rangle_{*}=\mathrm{Sc}(\tilde Q\tilde Q^{*})=\sum_\mu\lvert Q_\mu\rvert^{2}=\lvert Q_t\rvert^{2}+\lvert Q_x\rvert^{2}+\lvert Q_y\rvert^{2}+\lvert Q_z\rvert^{2},
$$

the Hermitian form read at two equal arguments. It is real-valued, $\mathbb{R}$-quadratic and positive definite, $\langle\tilde Q\rangle_{*}>0$ for $\tilde Q\neq0$; its Gram matrix is $\mathrm I_4$ and its realification is of inertia $(8,0)$.

It is homogeneous of degree two under complex scalars in the sense of the modulus,

$$
H(\lambda\tilde Q)=\lvert\lambda\rvert^{2}H(\tilde Q)\qquad(\lambda\in\mathbb{C}),
$$

so the phase circle $\lambda\in S^{1}$ preserves $H$ and the real scaling acts by the square of the positive scalar. The isometry group of the form, and hence of the norm, is the compact group $\mathrm{U}(4)$, of real dimension $16$.

Its vanishing set is the origin alone: $H(\tilde Q)=0$ if and only if $\tilde Q=0$. Its square root is the Euclidean norm $\lVert\tilde Q\rVert$ of $\mathbb{B}\cong\mathbb{R}^{8}$.

## The Positive Definite Norm and Its Sphere

**Theorem (the Hermitian norm is the Euclidean square).** For every $\tilde Q$,

$$
H(\tilde Q)=\lVert\tilde Q\rVert^{2}=\sum_\mu\lvert Q_\mu\rvert^{2},
$$

where $\lVert\cdot\rVert$ is the Euclidean norm of $\mathbb{B}\cong\mathbb{R}^{8}$ (*The Euclidean Topology of the Biquaternion Algebra*). The Hermitian norm is the square of the topological norm, and it defines the topology of the algebra.

*Proof.* The Euclidean norm is the square root of the sum of the squares of the eight real coordinates $q_\mu,q'_\mu$, and $\lvert Q_\mu\rvert^{2}=q_\mu^{2}+q'_\mu{}^{2}$. The equality is term by term.

**Theorem (the sphere and the level sets).** For $c>0$, the level set $\{H=c\}$ is the sphere $S^{7}_{\sqrt c}$ of radius $\sqrt c$ in $\mathbb{R}^{8}$; for $c=0$ it is the origin; for $c<0$ it is empty. In particular $H=1$ is the Euclidean unit sphere $S^{7}_{E}$. The group $\mathrm{U}(4)$ acts transitively on each sphere $\{H=c\}$ for $c>0$, with stabiliser $\mathrm{U}(3)$; the phase circle acts freely on $S^{7}$ and the orbit space is $\mathbb{CP}^{3}$.

*Proof.* $H(\tilde Q)=\lvert\tilde Q\rvert_{\mathbb{R}}^{2}$ is the squared radius; the level sets of the radius are the spheres, empty for negative squared radius. A unitary matrix preserves the Hermitian inner product and acts transitively on the vectors of a fixed norm with stabiliser the unitary group of the orthogonal complement; the quotient of the unit sphere by the scalar phase is the complex projective space.

**Proposition (there is no Hermitian null cone).** The null set of the Hermitian norm is $\{0\}$ alone; there is no non-zero isotropic vector and no null cone. The complement $\{\tilde Q:H(\tilde Q)\neq0\}$ is the punctured space $\mathbb{B}\setminus\{0\}$, connected, and the positive region is the whole of it.

*Proof.* $H$ is a sum of non-negative squares, and a vanishing sum of squares forces every coefficient to vanish; so the zero set is the origin. The punctured real eight-dimensional space is connected.

**Theorem (the Cauchy–Schwarz inequality).** For all $\tilde Q_1,\tilde Q_2$,

$$
\lvert H(\tilde Q_1,\tilde Q_2)\rvert\le H(\tilde Q_1)^{1/2}H(\tilde Q_2)^{1/2},
$$

with equality exactly when the two vectors are proportional by a complex scalar.

*Proof.* $H(\cdot,\cdot)$ is a positive definite Hermitian form on $\mathbb{C}^{4}$; the inequality is the Cauchy–Schwarz inequality for that inner product. The equality case is the standard one: the discriminant of the quadratic in $t$ vanishes.

**Remark (the form and the norm).** The Hermitian form is the unique sesquilinear inner product of the algebra with Gram matrix $\mathrm I_4$; its diagonal is the Hermitian norm, its real part is the Euclidean inner product, and its imaginary part is the standard symplectic form. It is the Hermitian form of the plain sesquilinear product, and it is the one that carries the topology and reads the distance.

## The Properties of the Hermitian Norm

**Proposition (the Hermitian norm is not multiplicative).** There are $\tilde Q_1,\tilde Q_2$ with $H(\tilde Q_1\tilde Q_2)\neq H(\tilde Q_1)H(\tilde Q_2)$. With $\tilde Q=e_t+i\vec e_x$,

$$
H(\tilde Q)=2,\qquad \tilde Q^{2}=2\tilde Q,\qquad H(\tilde Q^{2})=8\neq4=H(\tilde Q)^{2}.
$$

*Proof.* $(e_t+i\vec e_x)^{2}=e_t+2i\vec e_x+(i\vec e_x)^{2}=e_t+2i\vec e_x+e_t=2\tilde Q$, since $(i\vec e_x)^{2}=+e_t$; then $H(2\tilde Q)=4H(\tilde Q)=8$.

**Proposition (the Hermitian norm is the unique definite one and is definite on every remarkable subspace).** Among the four algebraic norms only $H$ is real-valued and positive definite on the whole algebra, and its restriction is positive definite on each of the six remarkable subspaces (*Remarkable Subspaces and the Four General Products, Forms and Norms*). It is preserved by $\mathrm{U}(4)$, not by the whole $O_4(\mathbb{C})$ of the bilinear forms, and it is the norm that gives the metric and the distance $\lVert\tilde Q_1-\tilde Q_2\rVert$.

**Remark (what the norm answers).** The Hermitian norm answers *what is the distance*: its square root is the Euclidean norm of the eight-dimensional real space and the norm of the underlying metric space. It is not multiplicative and does not decide invertibility: every non-zero element is Hermitian-regular, including the zero divisors, since $H(\tilde Q)>0$ for every $\tilde Q\neq0$.

**Remark (the relation to the Krein norm).** The Hermitian and Krein norms differ by the sign of the vector part,

$$
H(\tilde Q)=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2},\qquad
\mathrm{Kr}(\tilde Q)=\lvert Q_t\rvert^{2}-\lvert\vec Q\rvert^{2},
$$

and the sign flip carries the positive definite Hermitian norm into the indefinite Krein norm. The same centre–vector split is the one the Krein cone uses.

**Summary of the properties.** The Hermitian norm is real-valued, positive definite, $\mathbb{R}$-quadratic, homogeneous of complex degree two, of Gram matrix $\mathrm I_4$ and realification of inertia $(8,0)$, preserved by the compact group $\mathrm{U}(4)$; it is the square of the Euclidean norm and carries the topology and the distance; it is not multiplicative. Its null set is the origin alone, there is no null cone, and its positive level sets are the spheres $S^{7}_{\sqrt c}$.

## Matrix Readings

Let $A=\mathsf M_2(\tilde Q)$, $L(\tilde Q)=\mathrm I_2\otimes A$ and $M=L_{\mathrm{axf}}(\tilde Q)$. The Hermitian norm is the Hilbert–Schmidt square:
$$
H(\tilde Q)=\tfrac12\operatorname{Tr}(A^{\dagger}A)=\tfrac12\lVert A\rVert^2_{\mathrm{HS}}
=\tfrac14\operatorname{Tr}(L^{\dagger}L)=\tfrac14\lVert M\rVert^2_{\mathrm{HS}}.
$$
It is positive definite because $A^{\dagger}A$ is positive semidefinite and vanishes only at $A=0$; the word is not a scalar matrix, and $H$ is not multiplicative. The witness is $\tilde Q=\vec e_x+i\vec e_y$, of block
$$
A=\begin{pmatrix}0&-2i\\0&0\end{pmatrix},\qquad H(\tilde Q)=2,\qquad \tilde Q^2=0,
$$
so $H(\tilde Q^2)=0\neq4=H(\tilde Q)^2$. The norm decides nothing about invertibility: every non-zero element has $H>0$, the zero divisors included.

## Summary

The Hermitian algebraic norm is the Hermitian form read at two equal arguments,
$H(\tilde Q)=\sum_\mu\lvert Q_\mu\rvert^2=\lvert Q_t\rvert^2+\lvert Q_x\rvert^2+\lvert Q_y\rvert^2+\lvert Q_z\rvert^2$.
It is real-valued, positive definite, of Gram matrix $\mathrm I_4$ and realification of inertia $(8,0)$, and its vanishing set is the origin alone: there is no null cone.
Its square root is the Euclidean norm $\lVert\tilde Q\rVert$ of $\mathbb{B}\cong\mathbb{R}^8$; its level sets are the spheres $S^{7}_{\sqrt c}$, its isometry group is $\mathrm{U}(4)$, and it is not multiplicative.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{*}$ | the Hermitian form, $\mathrm{Sc}(\tilde Q_1\tilde Q_2^{*})$ |
| $H(\tilde Q)=\langle\tilde Q\rangle_{*}$ | the Hermitian algebraic norm, $\sum_\mu\lvert Q_\mu\rvert^2$ |
| $\mathrm I_4$ | its Gram matrix |
| $(8,0)$ | the inertia of its realification |
| $\lVert\tilde Q\rVert$ | the Euclidean norm, the square root of $H$ |
| $S^{7}_{\sqrt c}$ | the level set $H=c$ for $c>0$ |
| $\mathrm{U}(4)$ | the isometry group of the Hermitian form, of real dimension $16$ |

## Further Reading

- [The Plain Sesquilinear Product](the-plain-sesquilinear-product.html), for the product whose scalar part is the Hermitian form.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the Hermitian form and the fourfold comparison.
- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) and [The Algebraic Norm of the Quaternionic Sesquilinear Product](the-algebraic-norm-of-the-quaternionic-sesquilinear-product.html), for the other three algebraic norms.
- [The Euclidean Topology of the Biquaternion Algebra](the-euclidean-topology-of-the-biquaternion-algebra.html), for the Euclidean norm at whose square the Hermitian norm is read.
- [Remarkable Subspaces and the Four General Products, Forms and Norms](remarkable-subspaces-and-the-four-general-products-forms-and-norms.html), for the definiteness of the Hermitian norm on every remarkable subspace.
- [The Norm Defined by a Form](the-norm-defined-by-a-form.html), for the topological norm.
