# __The Complex Four-Dimensional Space: Results Used in the Biquaternion Algebra__

## Introduction

The biquaternion algebra is built on the four-dimensional complex space $\mathbb{C}^4$ with basis $e_t,e_x,e_y,e_z$ and the complex scalar $i$. This article collects, in one place, the results of the category *The Space $\mathbb{C}^{4}$* that the biquaternion articles use. It states them without proof and refers to the C4 articles for the proofs and the developments.

The space itself is *The Complex Four-Dimensional Space*; the operator is *The Complex Structure $J$*; the four involutions are *The Four Conjugations*; the real reading is *The Realification of $\mathbb{C}^4$*; the endomorphism vocabulary is *The Endomorphisms of $\mathbb{C}^4$*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$* and *The Sesquilinear Forms on $\mathbb{C}^4$*; the dual is *The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing*. The products themselves are not defined in this category; they belong to the Biquaternions articles.

**The category before Biquaternions supplies the carrier, its complex and real structures, its conjugations, its endomorphisms and its forms. Every product of the biquaternion algebra is a product on this carrier; none is used to define the carrier.**

## The Space and the Coordinates

**The carrier is $\mathbb{C}^4$ with basis $e_t,e_x,e_y,e_z$; the generic element is a quadruple of complex numbers, equivalently eight real numbers, with a scalar–vector split.**
The basis is $(e_t,e_x,e_y,e_z)$ and the scalar is $i$; the generic element is
$$
\tilde Q=Q_t e_t+Q_x e_x+Q_y e_y+Q_z e_z,\qquad Q_\mu\in\mathbb{C}.
$$
The four complex coordinates and the eight real coordinates $q_\mu,q'_\mu$ with $Q_\mu=q_\mu+iq'_\mu$ are the two coordinate systems. The scalar–vector split is $\tilde Q=Q_t e_t+\vec Q$. The labels $t,x,y,z$ are fixed; the scalar direction $t$ is distinguished, and the three vector directions $x,y,z$ carry the cyclic order and the orientation used by the products.

## The Complex Structure $J$

**$J$ is multiplication by $i$; $J^2=-I$; the real-linear maps split into complex-linear maps satisfying $TJ=JT$ and antilinear maps satisfying $TJ=-JT$.**
For $\tilde Q=\sum Q_\mu e_\mu$,
$$
J\tilde Q=i\tilde Q,\qquad J^2=-I.
$$
A real-linear map $T:\mathbb{C}^4\to\mathbb{C}^4$ is complex-linear exactly when $TJ=JT$ and antilinear exactly when $TJ=-JT$; the two subspaces have real dimensions $32$ and $32$ and decompose $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$. The real reading of the space is $\mathbb{R}^8$, with $J$ the orthogonal complex structure of the standard Euclidean metric.

## The Four Conjugations

**The four maps ${}^{\natural}$, $\bar{\cdot}$, ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and $\flat=-{}^{*}$ form the Klein four-group; their sign patterns on the eight real coordinates give the three splittings of the space.**
The conjugation $\bar{\cdot}$ is complex conjugation on the coordinates; ${}^{\natural}$ is the scalar–vector conjugation that fixes the scalar direction and negates the three vector directions; ${}^{*}=\bar{\cdot}\circ{}^{\natural}$ and $\flat=-{}^{*}$ are the composites. The four maps are involutions and, together with the identity, form $V_4$. The sign patterns on the eight real coordinates $q_t,q'_t,q_x,q'_x,q_y,q'_y,q_z,q'_z$ determine the four maps and their action on the scalar–vector split. The full tables and orbit structure are in *The Four Conjugations*.

## The Real Reading and the Inertias

**The realification is $\mathbb{C}^4\cong\mathbb{R}^8$; the real and imaginary parts of the Hermitian, bilinear and alternating forms give the real forms and their inertias.**
The standard realification of a complex-linear map $A$ is a real $8\times8$ matrix commuting with $J$; the real dimension of $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)$ is $32$ inside $\operatorname{End}_{\mathbb{R}}(\mathbb{C}^4)$ of dimension $64$. The real and imaginary parts of the forms are:
- $\operatorname{Re}H$ positive definite of inertia $(8,0)$;
- $\operatorname{Im}H$ a symplectic form of rank $8$;
- $\operatorname{Re}B$ and $\operatorname{Im}B$ symmetric of inertia $(4,4)$;
- the alternating forms of rank $8$.
The Inertias and the dictionary between the complex and real statements are in *The Realification of $\mathbb{C}^4$*.

## Endomorphisms and Sesquilinear Forms

**The endomorphism algebra is $\mathsf{M}_4(\mathbb{C})$, of complex dimension $16$ and real dimension $32$; the standard Hermitian form identifies endomorphisms with sesquilinear forms; the adjoint and the unitary group are the vocabulary used by the operator articles.**
The complex-linear maps form $\operatorname{End}_{\mathbb{C}}(\mathbb{C}^4)\cong\mathsf{M}_4(\mathbb{C})$, with basis $E_{ij}$, trace, determinant, characteristic polynomial, and the groups $\mathrm{GL}_4(\mathbb{C})$ and $\mathrm{SL}_4(\mathbb{C})$. The antilinear maps are $SJ$ with $S$ complex-linear; the real-linear endomorphisms decompose as $\operatorname{End}_{\mathbb{C}}\oplus\operatorname{Hom}_{\bar{\mathbb{C}}}$, of real dimensions $32+32=64$. The standard Hermitian form $H(Q,R)=\sum_\mu Q_\mu\overline{R_\mu}$ identifies a sesquilinear form with a matrix, defines the adjoint $A^{\dagger}$ and the unitary group $\mathrm{U}(4)$; the spectral theorem for normal operators and the singular value decomposition are stated in *The Adjoint and the Spectral Theorem on $\mathbb{C}^4$* and *The Singular Value Decomposition of the Operators on $\mathbb{C}^4$*. The bilinear form $B(Q,R)=\sum_\mu Q_\mu R_\mu$ and the six-dimensional space of alternating forms $\Lambda^2(\mathbb{C}^4)^*$ are in *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the general sesquilinear vocabulary is in *The Sesquilinear Forms on $\mathbb{C}^4$*.

## The Dual and the Pairings

**The dual is the space of complex-linear functionals on $\mathbb{C}^4$; the Hermitian form identifies it with $\mathbb{C}^4$ anti-linearly; the natural pairing and the bilinear pairing are the two pairings used in the algebra.**
The dual $(\mathbb{C}^4)^*$ has the dual basis $(e^t,e^x,e^y,e^z)$ and the natural pairing $\langle\lambda,Q\rangle=\lambda(Q)$. The Hermitian form gives the anti-linear isomorphism $Q\mapsto\langle\cdot,Q\rangle$ from $\mathbb{C}^4$ to the dual; the bilinear form gives the linear isomorphism $Q\mapsto B(\cdot,Q)$. The transpose, the adjoint, the conjugate dual and the matrix of a sesquilinear form with respect to the dual basis are in *The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing*.

## What This Category Does Not Do

**No product of two elements of $\mathbb{C}^4$ is defined here; the biquaternion algebra and its four products are the subject of the following articles.**
The category uses no product and prints no sixteen-entry table. The four scalar-valued forms that are the scalar parts of the products, the algebraic norms and the products read as operations stay in the Biquaternions category. The link from this summary to the products is *Introduction to the Products, Their Forms and Their Halves* and the four product articles.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html)
- [The Complex Structure $J$](the-complex-structure-j.html)
- [The Four Conjugations](the-four-conjugations.html)
- [The Realification of $\mathbb{C}^4$](the-realification-of-c4.html)
- [The Endomorphisms of $\mathbb{C}^4$](the-endomorphisms-of-c4.html)
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html)
- [The Dual of $\mathbb{C}^4$ and the Sesquilinear Pairing](the-dual-of-c4-and-the-sesquilinear-pairing.html)
- [The Sesquilinear Forms on $\mathbb{C}^4$](the-sesquilinear-forms-on-c4.html)
- [The Adjoint and the Spectral Theorem on $\mathbb{C}^4$](the-adjoint-and-the-spectral-theorem-on-c4.html)
- [The Singular Value Decomposition of the Operators on $\mathbb{C}^4$](the-singular-value-decomposition-of-the-operators-on-c4.html)
