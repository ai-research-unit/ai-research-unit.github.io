# __The Algebraic Norm of the Quaternionic Sesquilinear Product__

## Introduction

The quaternionic sesquilinear product of *The Quaternionic Sesquilinear Product* has the Krein form
$\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}=\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$
as its scalar part, and the **Krein algebraic norm** is that form read at its two equal arguments,
$\mathrm{Kr}(\tilde Q)=\langle\tilde Q\rangle_{\natural*}=\langle\tilde Q,\tilde Q\rangle_{\natural*}$.
It is the indefinite real norm of the algebra.
The form, its Gram matrix, its inertia and the fourfold comparison are *Comparison of the Four Products, Their Forms and Their Halves* and *The Table of the Four Algebraic Norms*; this article owns the algebraic norm, its Krein cone and its properties.
The other three are *The Algebraic Norm of the Plain Bilinear Product*, *The Algebraic Norm of the Quaternionic Bilinear Product* and *The Algebraic Norm of the Plain Sesquilinear Product*.

## Notational Conventions

The notation is that of *Comparison of the Four Products, Their Forms and Their Halves*, §*Notational Conventions*: $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ with basis $e_t,\vec e_x,\vec e_y,\vec e_z$ and central scalar imaginary $i$, the general element $\tilde Q=\sum_\mu Q_\mu e_\mu$ with $Q_\mu\in\mathbb{C}$, the coefficientwise conjugation $\bar{\cdot}$, the quaternion conjugation ${}^{\natural}$, the star ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and the sign vector $\varepsilon=(1,-1,-1,-1)$. The scalar part is $\mathrm{Sc}$; the centre–vector split is $\tilde Q=Q_t e_t+\vec Q$ with $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$.

## The Algebraic Norm of an Operation

**Definition (algebraic norm).** The **algebraic norm** of a form is that form read at its two equal arguments, a function of one element. The four forms give four algebraic norms, written $P$, $N$, $H$ and $\mathrm{Kr}$.

**The value lies in the ring of the form.** It is complex for the two bilinear forms and real for the two sesquilinear ones. A form that vanishes identically gives the zero function, and that is the case of the four antisymmetric operations.

**The twelve operations carry these four and no more.** Symmetrisation keeps the scalar part of a product and antisymmetrisation kills it, so each family hands its form to two of its three operations and nothing to the third. The four are distinct as functions of one element: on $\vec e_x$, $i\vec e_x$ and $ie_t$ their value triples are $(-1,1,-1)$ for $P$, $(-1,-1,-1)$ for $N$, $(1,1,1)$ for $H$ and $(-1,-1,1)$ for $\mathrm{Kr}$.

## The Krein Algebraic Norm

**The Krein norm, written $\mathrm{Kr}$.**

$$
\mathrm{Kr}(\tilde Q)=\langle\tilde Q\rangle_{\natural*}=\langle\tilde Q,\tilde Q\rangle_{\natural*}=\mathrm{Sc}(\tilde Q^{\natural}\tilde Q^{*})=\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^{2}=\lvert Q_t\rvert^{2}-\lvert Q_x\rvert^{2}-\lvert Q_y\rvert^{2}-\lvert Q_z\rvert^{2},
$$

the Krein form read at two equal arguments. It is real-valued and indefinite, its Gram matrix is the sign matrix $\mathrm E=\operatorname{diag}(1,-1,-1,-1)$, and its realification is of inertia $(2,6)$. In the centre–vector split $\tilde Q=c+v$ it reads

$$
\mathrm{Kr}(\tilde Q)=\lVert c\rVert^{2}-\lVert v\rVert^{2},\qquad c=Q_t e_t,\quad v=\vec Q,
$$

the difference of the squared norms of the centre and the vector part. It is homogeneous of degree two under complex scalars in the sense of the modulus,

$$
\mathrm{Kr}(\lambda\tilde Q)=\lvert\lambda\rvert^{2}\mathrm{Kr}(\tilde Q)\qquad(\lambda\in\mathbb{C}),
$$

so the phase circle preserves it. The isometry group of the form, and hence of the norm, is $\mathrm{U}(1,3)$, of real dimension $16$.

Its vanishing set is the Krein cone $\mathcal K$ of the centre–vector split, of real dimension seven, and the identity $\mathrm{Kr}(\tilde Q)=\lVert c\rVert^{2}-\lVert v\rVert^{2}$ makes it the null cone of the indefinite metric.

## The Krein Cone

**Definition.** The **null set** of the Krein norm is the **Krein cone**

$$
\mathcal K=\{\tilde Q\in\mathbb{B}:\mathrm{Kr}(\tilde Q)=0\}
=\bigl\{\tilde Q:\lVert c\rVert=\lVert v\rVert\bigr\}.
$$

**Theorem (dimension and smoothness).** The Krein cone is a real cone of real dimension $7$ in $\mathbb{B}\cong\mathbb{R}^{8}$, of real codimension one. Its singular locus is the origin alone; off the origin it is a smooth real hypersurface. It is contractible, and it is the cone on its link $S^{1}\times S^{5}$; the punctured cone is diffeomorphic to $S^{1}\times S^{5}\times\mathbb{R}_{>0}$, and its homotopy type is that of $S^{1}\times S^{5}$.

*Proof.* $\mathrm{Kr}$ is a real quadratic function on $\mathbb{R}^{8}$ of inertia $(2,6)$, and its real gradient is $2(\Re Q_t,\Im Q_t,-\Re\vec Q,-\Im\vec Q)$, which vanishes only at the origin. The level set of a non-degenerate real quadratic form at the value zero is the null cone of the form; in the centre–vector splitting the equation is $\lVert c\rVert=\lVert v\rVert$, so the link is $S^{1}\times S^{5}$ and the cone is contractible (*The Krein Level Sets and the Hyperbolic Structure*).

**Theorem (the two sign regions).** The complement of the Krein cone has exactly two connected components:

- the **positive region** $\mathcal P=\{\mathrm{Kr}>0\}=\{\lVert c\rVert>\lVert v\rVert\}$, a cone homotopy equivalent to $S^{1}$, whose projection is $\tilde Q\mapsto c/\lVert c\rVert$;
- the **negative region** $\{\mathrm{Kr}<0\}=\{\lVert c\rVert<\lVert v\rVert\}$, homotopy equivalent to $S^{5}$, whose projection is $\tilde Q\mapsto v/\lVert v\rVert$.

The cone is their common boundary, $\partial\mathcal P=\partial\{\mathrm{Kr}<0\}=\mathcal K$, and it is closed, of empty interior and of real codimension one.

*Proof.* The complement of the zero set of a continuous function is the union of the two sets of constant sign, and each sign region is connected by the homotopy equivalences displayed; a deformation retraction of the positive region onto the circle of directions of $c$ and of the negative region onto the sphere of directions of $v$ gives the homotopy types. The boundary statement is the continuity of $\mathrm{Kr}$.

**Theorem (the closed Krein cone).** The set

$$
P_K=\{\tilde Q:\mathrm{Kr}(\tilde Q)\ge0\}=\{\tilde Q:\lVert c\rVert\ge\lVert v\rVert\}
$$

is closed, invariant under multiplication by positive real scalars and star-shaped with respect to the origin; its interior is the positive region, its boundary is the Krein cone $\mathcal K$, and it is neither convex nor pointed.

*Proof.* Closedness is the closed inequality; positive homogeneity and the straight-line homotopy give star-shapedness; the interior is the strict inequality and the boundary is the equality. For non-convexity, $e_t+\vec e_y$ and $-e_t+\vec e_y$ lie in $P_K$ with value $0$, while their midpoint $\vec e_y$ has value $-1$ and lies outside; for non-pointedness, the whole real line $\mathbb{R}e_t$ lies in $P_K$, since $\mathrm{Kr}(s e_t)=s^{2}\ge0$.

**Theorem (transitivity on the cone).** The isometry group $\mathrm{U}(1,3)$ of the Krein form acts transitively on $\mathcal K\setminus\{0\}$.

*Proof.* This is the theorem of *Kr-Regularity and Degeneracy in the Biquaternion Algebra*: first transitivity on the isotropic complex lines by Witt's extension theorem, then rescaling along a line by the stabiliser.

**Remark (the cone meets units and zero divisors alike).** The Krein cone is not the algebraic null cone: it contains the unit $e_t+\vec e_x$ with value $0$ and the zero divisor $e_t+i\vec e_x$ with value $0$. The positive region contains only invertible elements, and the zero-divisor set is contained in the closed set $\{\mathrm{Kr}\le0\}$, but neither inclusion is an equality: there are negative units, negative zero divisors, null units and null zero divisors. On the null set the algebraic norm $N$ is onto $\mathbb{C}$ (and onto $\mathbb{C}^{\times}$ on the punctured null set), so $N$ is not a function of $\mathrm{Kr}$ (*Kr-Regularity and Degeneracy in the Biquaternion Algebra*).

## The Level Sets and the Hyperbolic Structure

**Theorem (the three non-zero level sets).** For the three values $1$, $-1$ and $0$,

$$
\{\mathrm{Kr}=1\}\cong S^{1}\times\mathbb{R}^{6},\qquad
\{\mathrm{Kr}=-1\}\cong S^{5}\times\mathbb{R}^{2},\qquad
\{\mathrm{Kr}=0\}=\mathcal K=C(S^{1}\times S^{5}).
$$

All three have real dimension $7$; the positive level set is homotopy equivalent to $S^{1}$, the negative level set to $S^{5}$, and the cone is contractible. The same holds for every non-zero value $c$, by real scaling.

*Proof.* A positive element satisfies $\lVert c\rVert^{2}=c+\lVert v\rVert^{2}$ with $c>0$, so $c$ is determined by its direction in $S^{1}$ and its modulus is determined by $v\in\mathbb{R}^{6}$; the pair $(c/\lVert c\rVert,v)$ identifies the set with $S^{1}\times\mathbb{R}^{6}$. For a negative value, $\lVert v\rVert^{2}=\lvert c\rvert+\lVert c\rVert^{2}$ determines $v$ by its direction in $S^{5}$ and its modulus by $c\in\mathbb{R}^{2}$, giving $S^{5}\times\mathbb{R}^{2}$. The zero level is the cone of §*The Krein Cone*.

**Theorem (the positive lines are the complex hyperbolic ball).** The positive complex lines are exactly the lines $\mathbb{C}(e_t+\tilde Q_1)$ with $\lVert\tilde Q_1\rVert<1$; the assignment $\tilde Q_1\mapsto\mathbb{C}(e_t+\tilde Q_1)$ identifies the open unit ball of $\mathbb{V}_{\mathbb{B}}\cong\mathbb{C}^{3}$ with the set of positive lines, the complex hyperbolic space

$$
\mathbb{CH}^{3}=\mathrm{U}(1,3)\,/\,\bigl(\mathrm{U}(1)\times\mathrm{U}(3)\bigr).
$$

The phase circle acts freely on the positive level set, and its quotient is $\mathbb{CH}^{3}$; the isotropic boundary of the ball is the copy of $S^{5}$ of isotropic lines.

*Proof.* For the representative $e_t+\tilde Q_1$, $\mathrm{Kr}(e_t+\tilde Q_1)=1-\lVert\tilde Q_1\rVert^{2}$, so positivity is exactly $\lVert\tilde Q_1\rVert<1$; the boundary is $\lVert\tilde Q_1\rVert=1$, a copy of $S^{5}$ in $\mathbb{C}^{3}$; the stabiliser of the line $\mathbb{C}e_t$ is $\mathrm{U}(1)\times\mathrm{U}(3)$, giving the homogeneous space (*The Krein Level Sets and the Hyperbolic Structure*).

**Theorem (the real hyperboloids and the hyperbolic sheet).** On the Lorentzian slices $\mathbb{B}_{\Psi}$ and $\mathbb{B}_{H}$ the Krein norm is the Lorentz quadratic form $q_t^{2}-q_x^{2}-q_y^{2}-q_z^{2}$. Its positive level set is the two-sheeted hyperboloid, whose sheet $q_t>0$ is $\mathbb{R}^{3}$ and carries the hyperboloid model of real hyperbolic three-space $H^{3}$; its negative level set is the one-sheeted hyperboloid $S^{2}\times\mathbb{R}$; its null set is the double cone of the Lorentzian slice.

*Proof.* On those slices the coefficients are real and the form has inertia $(1,3)$; solving $q_t^{2}-\lVert\vec q\rVert^{2}=1$ gives the two sheets parametrised by $\vec q\in\mathbb{R}^{3}$, and solving $q_t^{2}-\lVert\vec q\rVert^{2}=-1$ gives $\lVert\vec q\rVert\ge1$ with $q_t$ free, hence $S^{2}\times\mathbb{R}$ (*The Krein Level Sets and the Hyperbolic Structure*).

## The Properties of the Krein Norm

**Theorem (the Krein norm is not multiplicative).** There are $\tilde Q_1,\tilde Q_2$ with $\mathrm{Kr}(\tilde Q_1\tilde Q_2)\neq\mathrm{Kr}(\tilde Q_1)\mathrm{Kr}(\tilde Q_2)$. With $\tilde Q_2=e_t+\vec e_x$ and $\tilde Q=e_t-\vec e_x$,

$$
\mathrm{Kr}(\tilde Q_2)=\mathrm{Kr}(\tilde Q)=0,\qquad \tilde Q_2\tilde Q=2e_t,\qquad \mathrm{Kr}(\tilde Q_2\tilde Q)=4.
$$

*Proof.* $\tilde Q_2\tilde Q=e_t^{2}-\vec e_x^{2}=2e_t$; the values are $1-1=0$ and $\lvert 2\rvert^{2}=4$. The product of two null elements is regular in the Krein norm, and the product of two regular elements can be null, so no multiplicative law survives in either direction.

**Theorem (what the Krein norm decides).** The Krein norm does not decide invertibility: the positive region is contained in the invertible group and the zero-divisor set in $\{\mathrm{Kr}\le0\}$, but the cones overlap the two algebraic classes, as the examples of §*The Krein Cone* show. It is not definite and is not the topological norm; the topological norm is the square root of $H$. It is the indefinite real norm whose level sets carry the complex hyperbolic geometry and the Lorentzian hyperboloids.

**Remark (the relation to the Hermitian norm).** The Krein and Hermitian norms differ by the sign of the vector part,

$$
\mathrm{Kr}(\tilde Q)=\lvert Q_t\rvert^{2}-\lvert\vec Q\rvert^{2},\qquad
H(\tilde Q)=\lvert Q_t\rvert^{2}+\lvert\vec Q\rvert^{2},
$$

and the sign flip carries the indefinite Krein cone into the positive definite Hermitian sphere. The Hermitian norm is definite and has no null cone; the Krein norm has codimension-one cone $\mathcal K$ and the two hyperbolic regions.

**Summary of the properties.** The Krein norm is real-valued, indefinite, $\mathbb{R}$-quadratic, homogeneous of complex degree two, of Gram matrix $\mathrm E$ and realification of inertia $(2,6)$, preserved by $\mathrm{U}(1,3)$; it is not multiplicative and does not decide invertibility. Its null set is the Krein cone, of real dimension $7$ and real codimension $1$, smooth off the apex, contractible, with link $S^{1}\times S^{5}$; its complement has two components homotopy equivalent to $S^{1}$ and $S^{5}$; its positive lines form $\mathbb{CH}^{3}$ and its real slice is the Lorentzian hyperboloid model of $H^{3}$.

## Matrix Readings

Let $A=\mathsf M_2(\tilde Q)$, $L(\tilde Q)=\mathrm I_2\otimes A$ and $M=L_{\mathrm{axf}}(\tilde Q)$. The Krein norm pairs the adjugate with the adjoint:
$$
\mathrm{Kr}(\tilde Q)=\tfrac12\operatorname{Tr}(A^{\natural}A^{\dagger})
=\tfrac14\operatorname{Tr}(L^{\mathsf T}L^{\dagger})=\tfrac14\operatorname{Tr}(M^{\mathsf T}M^{\dagger}),
$$
with $A^{\natural}=\operatorname{adj}A=\sigma_2A^{\mathsf T}\sigma_2$ and $M^{\mathsf T}=L_{\mathrm{axf}}(\tilde Q^{\natural})$. It is the Hermitian word with the first slot read through the conjugation, and it is of inertia $(2,6)$. The witness of non-multiplicativity is $\tilde Q=e_t+\vec e_x$, of block
$$
A=\begin{pmatrix}1&-i\\-i&1\end{pmatrix},\qquad \det A=2,\qquad \mathrm{Kr}(\tilde Q)=0.
$$

## Summary

The Krein algebraic norm is the Krein form read at two equal arguments,
$\mathrm{Kr}(\tilde Q)=\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^2=\lvert Q_t\rvert^2-\lvert Q_x\rvert^2-\lvert Q_y\rvert^2-\lvert Q_z\rvert^2$.
It is real-valued and indefinite, of Gram matrix $\mathrm E$ and realification of inertia $(2,6)$.
Its vanishing set is the Krein cone $\mathcal K$, of real dimension seven and real codimension one, smooth off the origin, contractible, with link $S^{1}\times S^{5}$; its complement has two components homotopy equivalent to $S^{1}$ and $S^{5}$, and its positive lines form the complex hyperbolic ball $\mathbb{CH}^{3}$.
It is not multiplicative, it does not decide invertibility, and its isometry group is $\mathrm{U}(1,3)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathrm{Kr}(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{\natural*}$ | the Krein form, $\mathrm{Sc}(\tilde Q_1^{\natural}\tilde Q_2^{*})$ |
| $\mathrm{Kr}(\tilde Q)=\langle\tilde Q\rangle_{\natural*}$ | the Krein algebraic norm, $\sum_\mu\varepsilon_\mu\lvert Q_\mu\rvert^2$ |
| $\mathrm E$ | its Gram matrix |
| $(2,6)$ | the inertia of its realification |
| $\mathcal K$ | its null set, the Krein cone, of real dimension $7$ |
| $S^{1}\times S^{5}$ | the link of the Krein cone in the unit sphere $S^{7}$ |
| $P_K=\{\mathrm{Kr}\ge0\}$ | the closed Krein cone |
| $\mathrm{U}(1,3)$ | the isometry group of the Krein form, of real dimension $16$ |
| $\mathbb{CH}^{3}$ | the space of positive lines, the complex hyperbolic ball |

## Further Reading

- [The Quaternionic Sesquilinear Product](the-quaternionic-sesquilinear-product.html), for the product whose scalar part is the Krein form.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html) and [The Table of the Four Algebraic Norms](the-table-of-the-four-algebraic-norms.html), for the Krein form and the fourfold comparison.
- [The Algebraic Norm of the Plain Bilinear Product](the-algebraic-norm-of-the-plain-bilinear-product.html), [The Algebraic Norm of the Quaternionic Bilinear Product](the-algebraic-norm-of-the-quaternionic-bilinear-product.html) and [The Algebraic Norm of the Plain Sesquilinear Product](the-algebraic-norm-of-the-plain-sesquilinear-product.html), for the other three algebraic norms.
- [Kr-Regularity and Degeneracy in the Biquaternion Algebra](kr-regularity-and-degeneracy-in-the-biquaternion-algebra.html), for the Krein norm and its strata.
- [The Krein Level Sets and the Hyperbolic Structure](the-krein-level-sets-and-the-hyperbolic-structure.html), for the level sets, the ball $\mathbb{CH}^{3}$ and the hyperbolic metric.
- [The Krein Isometry Group and Its Cartan Decomposition](the-krein-isometry-group-and-its-cartan-decomposition.html), for the group $\mathrm{U}(1,3)$.
