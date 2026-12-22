# __The Alternating Forms and the Exterior Square of the Biquaternion Carrier__

## Introduction

The biquaternion carrier carries two dual six-dimensional spaces: the alternating forms $\Lambda^{2}(\mathbb{C}^{4})^{*}$ and the exterior square $\Lambda^{2}\mathbb{C}^{4}$. This article fixes both spaces, the standard bilinear form's identification of them, the Pfaffian and the ranks, the Hodge star, the $3+3$ split and the Klein quadric. No product is used; brackets and commutators are vector-valued operations of the product articles and are not alternating forms.

The carrier is *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the standard bilinear form is *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier*; the real and imaginary parts are *The Realification of the Biquaternion Carrier*. The fuller C4 treatment is *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{4}$* and *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^{4}$*. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

## The Alternating Forms

**Definition.** Let $\mathbb{C}^{4}$ be the biquaternion carrier with basis $e_t,\vec e_x,\vec e_y,\vec e_z$. An **alternating form** is a complex-bilinear form $\omega$ on $\mathbb{C}^{4}$ with
$$
\omega(\tilde Q,\tilde Q)=0\quad\text{for all }\tilde Q,
$$
equivalently $\omega(\tilde R,\tilde Q)=-\omega(\tilde Q,\tilde R)$. The space is $\Lambda^{2}(\mathbb{C}^{4})^{*}$, of complex dimension $\binom{4}{2}=6$.

**A basis.** With $dQ_\mu$ the coordinate functional dual to $e_\mu$, a basis is
$$
dQ_t\wedge dQ_x,\quad dQ_t\wedge dQ_y,\quad dQ_t\wedge dQ_z,\quad
dQ_x\wedge dQ_y,\quad dQ_x\wedge dQ_z,\quad dQ_y\wedge dQ_z .
$$
Every alternating form is
$$
\omega=\sum_{\mu<\nu}\omega_{\mu\nu}\,dQ_\mu\wedge dQ_\nu,
\qquad \omega_{\mu\nu}=-\omega_{\nu\mu},
$$
with a skew-symmetric matrix of six independent complex entries.

## The Exterior Square

**Definition.** The **exterior square** is $\Lambda^{2}\mathbb{C}^{4}$, the quotient of $\mathbb{C}^{4}\otimes\mathbb{C}^{4}$ by the span of $v\otimes v$. It has complex dimension $6$, with basis $e_\mu\wedge e_\nu$ for $\mu<\nu$ (with the declared shorthand $e_\mu$). It is not the alternating-form space: $\Lambda^{2}(\mathbb{C}^{4})^{*}$ is its dual.

**The standard bilinear form.** The nondegenerate symmetric form $B_{\mathrm{std}}$ gives an isomorphism
$$
\mathbb{C}^{4}\longrightarrow(\mathbb{C}^{4})^{*},\qquad \tilde Q\longmapsto B_{\mathrm{std}}(\tilde Q,\cdot),
$$
and hence an identification $\Lambda^{2}\mathbb{C}^{4}\cong\Lambda^{2}(\mathbb{C}^{4})^{*}$. Once $B_{\mathrm{std}}$ is fixed, exterior-square and alternating-form statements may be read through it.

## The Pfaffian, Ranks and the Klein Quadric

**Volume.** The volume form is
$$
\mathrm{vol}=dQ_t\wedge dQ_x\wedge dQ_y\wedge dQ_z\in\Lambda^{4}(\mathbb{C}^{4})^{*},
$$
a basis of the one-dimensional top exterior power.

**The square and the Pfaffian.** For every $\omega\in\Lambda^{2}(\mathbb{C}^{4})^{*}$,
$$
\omega\wedge\omega=2\,\operatorname{Pf}(\omega)\,\mathrm{vol},
\qquad
\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}.
$$
The Pfaffian is a nondegenerate quadratic form on the six-dimensional space; $\omega$ is nondegenerate exactly when $\operatorname{Pf}(\omega)\neq0$.

**The ranks.** An alternating form on $\mathbb{C}^{4}$ has rank $0$, $2$ or $4$:
- rank $0$ is $\omega=0$;
- rank $2$ is $\det\omega=0$ with $\omega\neq0$, equivalently $\omega=\alpha\wedge\beta$ for two independent linear forms;
- rank $4$ is $\operatorname{Pf}(\omega)\neq0$, the nondegenerate case.

**The Klein quadric.** The zero locus $\operatorname{Pf}(\omega)=0$ in $\mathbb{CP}^{5}$ is the Klein quadric, the Grassmannian of lines in $\mathbb{CP}^{3}$. Its smooth points are the rank-$2$ nonzero alternating forms, equivalently the decomposable forms $\alpha\wedge\beta$; its two families of maximal linear subspaces correspond to the points and the planes of $\mathbb{CP}^{3}$. The smooth quadric of isotropic vectors in $\mathbb{CP}^{3}$ from *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier* is a different quadric and is not this one.

## The Hodge Star and the $3+3$ Split

Let $B_{\mathrm{std}}$ and the volume form be fixed. The **Hodge star** on $\Lambda^{2}\mathbb{C}^{4}$ is the complex-linear map characterized by
$$
B_{\mathrm{std}}\bigl(*\,(v\wedge w),\,x\wedge y\bigr)=\det(v,w,x,y),
$$
with the sign convention of the volume form. On $\Lambda^{2}\mathbb{C}^{4}$ it satisfies $*^{2}=I$. Its $+1$ and $-1$ eigenspaces are the **self-dual** and **anti-self-dual** (or anti-invariant) spaces:
$$
\Lambda^{2}\mathbb{C}^{4}=\Lambda^{2}_{+}\oplus\Lambda^{2}_{-},
\qquad \dim_{\mathbb{C}}\Lambda^{2}_{\pm}=3.
$$
In the basis adapted to $t,x,y,z$, the star exchanges $e_t\wedge\vec e_x$ with $\vec e_y\wedge\vec e_z$ and cyclically. Hence the combinations
$$
e_t\wedge\vec e_x\pm\vec e_y\wedge\vec e_z,\quad
e_t\wedge\vec e_y\pm\vec e_z\wedge\vec e_x,\quad
e_t\wedge\vec e_z\pm\vec e_x\wedge\vec e_y
$$
are self-dual or anti-self-dual according to the sign, with the convention fixed by $*$. The split is a complex splitting into two complex subspaces of dimension $3$ each.

**Over $\mathbb{R}$.** On the realification, the real and imaginary parts of an alternating form are real alternating $2$-forms on $\mathbb{R}^{8}$; the star and the split may be read on the real forms as in *The Realification of the Biquaternion Carrier*. No real inertia is assigned to a complex alternating form.

## Forward Pointers

**No product is defined.** The complex cross product, contractions, four product operations and their commutators belong to the product articles. At carrier level this article supplies only the exterior and alternating-form vocabulary; a product bracket is a vector-valued operation, not an alternating form.

The relation to the products is stated in *The Plain Bilinear Product* and the four product articles; the form lattice is in *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{4}$*.

## Summary

- The alternating forms form the complex six-dimensional space $\Lambda^{2}(\mathbb{C}^{4})^{*}$, with skew-symmetric matrices; the exterior square $\Lambda^{2}\mathbb{C}^{4}$ is its dual and is identified with it by $B_{\mathrm{std}}$.
- Every alternating form has rank $0$, $2$ or $4$; the nondegenerate forms are those with nonzero Pfaffian $\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}$.
- The Hodge star on $\Lambda^{2}\mathbb{C}^{4}$ is an involution with $3+3$ eigenspaces $\Lambda^{2}_{+}\oplus\Lambda^{2}_{-}$.
- The rank-$2$ alternating forms give the Klein quadric in $\mathbb{CP}^{5}$; the nondegenerate forms are its open complement, and the quadric of $B_{\mathrm{std}}$ in $\mathbb{CP}^{3}$ is a different quadric.
- No product, bracket or cross product is defined in this article.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Lambda^{2}(\mathbb{C}^{4})^{*}$ | alternating forms, complex dimension $6$ |
| $\Lambda^{2}\mathbb{C}^{4}$ | exterior square, complex dimension $6$ |
| $dQ_\mu$ | coordinate functional dual to $e_\mu$ |
| $\operatorname{Pf}(\omega)$ | the Pfaffian of an alternating form |
| $*$ | the Hodge star on $\Lambda^{2}\mathbb{C}^{4}$ |
| $\Lambda^{2}_{\pm}$ | self-dual and anti-self-dual eigenspaces |

Conventions follow *Algebra and Element Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier.
- [The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier](the-standard-hermitian-and-bilinear-forms-on-the-biquaternion-carrier.html), for $B_{\mathrm{std}}$ and its quadric.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{4}$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the C4 treatment.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^{4}$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html), for the exterior-square decomposition.
- [The Alternating Forms and the Exterior Square of the Anti-Hermitian Subspace](the-alternating-forms-and-the-exterior-square-of-the-anti-hermitian-subspace.html), for the real subspace $\mathbb B_\Phi$ and its $3+3$ block split.
