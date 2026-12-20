# __The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier__

## Introduction

The biquaternion carrier carries two preferred forms: the standard Hermitian form $H$ and the standard complex-bilinear form $B_{\mathrm{std}}$. This article fixes their definitions, Gram matrices, symmetry or sesquilinearity, actions under $J$, positivity or isotropy, and isometry groups. It uses no product.

The carrier is *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the operator $J$ is *The Complex Structure $J$ of the Biquaternion Carrier*; the real and imaginary parts of the forms are computed in *The Realification of the Biquaternion Carrier*. The fuller C4 treatment is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{4}$*. The general space of sesquilinear forms on the carrier is *The Sesquilinear Forms on the Biquaternion Carrier* when present, and *The Sesquilinear Forms on $\mathbb{C}^{4}$*.

**The letter $B$.** In the biquaternion conventions $B$ is reserved for the complex modulus of the vector part and for the discriminant. The standard bilinear form is written $B_{\mathrm{std}}$ throughout this article.

In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

## The Standard Hermitian Form

**Definition.** The **standard Hermitian form** is
$$
H(\tilde Q,\tilde R)=\sum_{\mu}Q_\mu\overline{R_\mu},
\qquad Q_\mu,R_\mu\in\mathbb{C},
$$
with Gram matrix $I_4$ in the basis $e_t,\vec e_x,\vec e_y,\vec e_z$. It is linear in the first slot and conjugate-linear in the second.

**Symmetry.** $H(\tilde R,\tilde Q)=\overline{H(\tilde Q,\tilde R)}$, so $H$ is conjugate-symmetric.

**Positivity.** $H(\tilde Q,\tilde Q)=\sum_\mu|Q_\mu|^2>0$ for $\tilde Q\neq0$. Thus $H$ is positive definite; on the realification its real part has inertia $(8,0)$.

**The norm.** The associated norm is $\lVert\tilde Q\rVert=H(\tilde Q,\tilde Q)^{1/2}$.

**Action of $J$.** $H$ satisfies
$$
H(J\tilde Q,\tilde R)=i\,H(\tilde Q,\tilde R),\qquad
H(\tilde Q,J\tilde R)=-i\,H(\tilde Q,\tilde R),\qquad
H(J\tilde Q,J\tilde R)=H(\tilde Q,\tilde R).
$$
In particular $J$ is skew-Hermitian for $H$: $H(J\tilde Q,\tilde R)=-H(\tilde Q,J\tilde R)$.

**Isometry group.** The $\mathbb{C}$-linear operators preserving $H$ form the unitary group
$$
\mathrm{Isom}(H)=\{U\in\mathsf{M}_4(\mathbb{C}):U^{\dagger}U=I_4\}=\mathrm{U}(4),
$$
of real dimension $16$; the special unitary group $\mathrm{SU}(4)$ has real dimension $15$.

## The Standard Bilinear Form

**Definition.** The **standard bilinear form** is
$$
B_{\mathrm{std}}(\tilde Q,\tilde R)=\sum_{\mu}Q_\mu R_\mu,
$$
with Gram matrix $I_4$; it is complex-linear in each slot and symmetric, $B_{\mathrm{std}}(\tilde S,\tilde Q)=B_{\mathrm{std}}(\tilde Q,\tilde S)$.

**Action of $J$.**
$$
B_{\mathrm{std}}(J\tilde Q,\tilde R)=i\,B_{\mathrm{std}}(\tilde Q,\tilde R)=B_{\mathrm{std}}(\tilde Q,J\tilde R),
\qquad
B_{\mathrm{std}}(J\tilde Q,J\tilde R)=-B_{\mathrm{std}}(\tilde Q,\tilde R).
$$
Thus $J$ is $B_{\mathrm{std}}$-self-adjoint and $B_{\mathrm{std}}$ is anti-invariant under $J$: $B_{\mathrm{std}}(J\tilde Q,\tilde R)=B_{\mathrm{std}}(\tilde Q,J\tilde R)$ and $B_{\mathrm{std}}(J\tilde Q,J\tilde R)=-B_{\mathrm{std}}(\tilde Q,\tilde R)$.

**Nondegeneracy and the isotropic set.** $B_{\mathrm{std}}$ is symmetric and nondegenerate. Its isotropic set is
$$
\mathcal{Q}=\{\tilde Q\in\mathbb{C}^{4}:B_{\mathrm{std}}(\tilde Q,\tilde Q)=0\}
=\{\tilde Q:Q_t^2+Q_x^2+Q_y^2+Q_z^2=0\}.
$$
Its projectivisation is a smooth quadric in $\mathbb{CP}^{3}$, isomorphic to $\mathbb{CP}^{1}\times\mathbb{CP}^{1}$; the maximal $B_{\mathrm{std}}$-isotropic subspaces have complex dimension $2$ and form two rulings.

**Isometry group.** The $\mathbb{C}$-linear operators preserving $B_{\mathrm{std}}$ form the complex orthogonal group
$$
\mathrm{Isom}(B_{\mathrm{std}})=\{A\in\mathsf{M}_4(\mathbb{C}):A^{\mathsf T}A=I_4\}=\mathrm{O}(4,\mathbb{C}),
$$
of complex dimension $6$; $\mathrm{SO}(4,\mathbb{C})$ is the determinant-one subgroup, of the same complex dimension.

**Over $\mathbb{C}$ no inertia is printed** for $B_{\mathrm{std}}$: a complex symmetric bilinear form has no real inertia. On the realification $\operatorname{Re}B_{\mathrm{std}}$ and $\operatorname{Im}B_{\mathrm{std}}$ are real symmetric forms of inertia $(4,4)$ each, as in *The Realification of the Biquaternion Carrier*.

## The Two Forms Compared

| form | slots | Gram matrix | isometry group | real dimension |
|---|---|---|---|---|
| $H$ | linear / conjugate-linear | $I_4$ | $\mathrm{U}(4)$ | $16$ |
| $B_{\mathrm{std}}$ | linear / linear | $I_4$ | $\mathrm{O}(4,\mathbb{C})$ | complex $6$ |

$H$ is sesquilinear; $B_{\mathrm{std}}$ is bilinear. They are not the same object, and a nonzero $H$ is not complex-bilinear.

## Forward Pointer to the Products

No product is defined in this article. Once the products are introduced, in the Biquaternions product articles:
- the standard Hermitian form $H$ is the scalar part of the plain sesquilinear product and is the form written $H$ or $\langle\cdot,\cdot\rangle_{*}$;
- the standard bilinear form $B_{\mathrm{std}}$ is the scalar part of the quaternionic bilinear product and is the form written $N$ or $\langle\cdot,\cdot\rangle_{\natural}$.

The other two product forms, the plain form $P$ and the Krein form $\mathrm{Kr}$, do not have identity Gram matrix; both have the sign matrix $\operatorname{diag}(1,-1,-1,-1)$. That statement belongs to the product and form comparison articles, not to this carrier article.

## Summary

- The standard Hermitian form $H(\tilde Q,\tilde R)=\sum_\mu Q_\mu\bar R_\mu$ is sesquilinear, positive definite, conjugate-symmetric, of Gram matrix $I_4$, with isometry group $\mathrm{U}(4)$ of real dimension $16$.
- The standard bilinear form $B_{\mathrm{std}}(\tilde Q,\tilde R)=\sum_\mu Q_\mu R_\mu$ is complex-bilinear, symmetric, nondegenerate, of Gram matrix $I_4$, with isometry group $\mathrm{O}(4,\mathbb{C})$ of complex dimension $6$.
- $H$ is $J$-invariant with the two complementary signs; $B_{\mathrm{std}}$ is $J$-anti-invariant.
- The isotropic set of $B_{\mathrm{std}}$ is the smooth quadric $Q_t^2+Q_x^2+Q_y^2+Q_z^2=0$ with two rulings of maximal isotropic planes.
- Once products are introduced, $H$ is the scalar part of the plain sesquilinear product and $B_{\mathrm{std}}$ that of the quaternionic bilinear product; no product is defined here.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $H(\tilde Q,\tilde R)=\sum_\mu Q_\mu\bar R_\mu$ | the standard Hermitian form |
| $B_{\mathrm{std}}(\tilde Q,\tilde R)=\sum_\mu Q_\mu R_\mu$ | the standard bilinear form; not the biquaternion $B$ |
| $\mathrm{U}(4)$ | the isometry group of $H$ |
| $\mathrm{O}(4,\mathbb{C})$ | the isometry group of $B_{\mathrm{std}}$ |
| $\mathcal{Q}$ | the isotropic cone of $B_{\mathrm{std}}$ |

Conventions follow *Algebra and Element Conventions* and *Product and Form Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier.
- [The Complex Structure $J$ of the Biquaternion Carrier](the-complex-structure-j-of-the-biquaternion-carrier.html), for the action of $J$.
- [The Realification of the Biquaternion Carrier](the-realification-of-the-biquaternion-carrier.html), for the real and imaginary parts and inertias.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{4}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the fuller C4 treatment.
- [The Plain Bilinear Product](the-plain-bilinear-product.html), for the product not defined here.
