# __The Sesquilinear Forms on the Biquaternion Carrier__

## Introduction

A **sesquilinear form** on the biquaternion carrier is a map $S$ of pairs of carrier elements to $\mathbb{C}$ that is complex-linear in the first slot and complex-conjugate-linear in the second. This article treats the space of all such forms: its matrix model, the change of basis, the adjoint form and the Hermitian and skew-Hermitian classes, nondegeneracy and the radical, orthogonal complements, the inertia of a Hermitian form, and the unitary group. The standard forms themselves and the pairings with the dual are in *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier* and *The Dual of the Biquaternion Carrier and the Pairings*; this article supplies the general vocabulary that those two articles use.

The carrier is *The Complex Four-Dimensional Space of the Biquaternion Carrier*; the operator $J$ is *The Complex Structure $J$ of the Biquaternion Carrier*; the conjugations are *The Four Conjugations of the Biquaternion Carrier*. The fuller C4 treatment is *The Sesquilinear Forms on $\mathbb{C}^{4}$*. In compact sums $e_\mu$ denotes $e_t$ at $\mu=t$ and $\vec e_k$ at $\mu=k\in\{x,y,z\}$.

**No product is used.** A sesquilinear form is not a product of two carrier elements and defines no algebra structure.

## The Forms and Their Matrices

**Definition.** A **sesquilinear form** on the carrier is a map $S:\mathbb{C}^{4}\times\mathbb{C}^{4}\to\mathbb{C}$ such that
$$
S(\lambda\tilde Q_1+\mu\tilde Q_2,\tilde R)=\lambda S(\tilde Q_1,\tilde R)+\mu S(\tilde Q_2,\tilde R),\qquad
S(\tilde Q,\lambda\tilde R_1+\mu\tilde R_2)=\bar\lambda S(\tilde Q,\tilde R_1)+\bar\mu S(\tilde Q,\tilde R_2)
$$
for all carrier elements and all $\lambda,\mu\in\mathbb{C}$. It is complex-linear in the first slot and complex-antilinear in the second.

**Proposition (the matrix).** For every sesquilinear form $S$ on the biquaternion carrier and every basis $e_\mu$ ($\mu=t,x,y,z$), there is a unique matrix $G=(G_{\mu\nu})\in\mathsf{M}_4(\mathbb{C})$ with
$$
S(\tilde Q,\tilde R)=\sum_{\mu,\nu}Q_\mu\overline{R_\nu}\,G_{\mu\nu},
\qquad G_{\mu\nu}=S(e_\mu,e_\nu),
$$
and the map $S\mapsto G$ is a complex-linear isomorphism between the space of all sesquilinear forms on the carrier and $\mathsf{M}_4(\mathbb{C})$. The space of sesquilinear forms has complex dimension $16$ and real dimension $32$.

*Proof.* The formula defines a sesquilinear form for every matrix $G$; conversely the values on the basis pairs determine $S$ on all pairs by the two linearity conditions. The correspondence is complex-linear and bijective, and the matrix has sixteen complex entries.

**Proposition (change of basis).** Let $e'_\nu=\sum_\mu P_{\mu\nu}e_\mu$ be another basis, with $P\in\mathrm{GL}_4(\mathbb{C})$. The matrix of $S$ in the new basis is
$$
G'=P^{\mathsf T}G\bar P.
$$
In particular $\det G'=\lvert\det P\rvert^{2}\det G$, so the vanishing of $\det G$ is independent of the basis.

*Proof.* $G'_{\nu\sigma}=S(e'_\nu,e'_\sigma)=\sum_{\mu,\rho}P_{\mu\nu}\overline{P_{\rho\sigma}}G_{\mu\rho}=(P^{\mathsf T}G\bar P)_{\nu\sigma}$, and taking determinants gives $\det G'=\det(P^{\mathsf T}G\bar P)=\det P\ \overline{\det P}\ \det G$.

**The four matrices in the basis.** With the sign matrix $\eta=\operatorname{diag}(1,-1,-1,-1)$ on $e_t,\vec e_x,\vec e_y,\vec e_z$, the Gram matrices of the four product forms of the Biquaternions category are:

| form | type | Gram matrix |
|---|---|---|
| standard Hermitian $H$ | sesquilinear | $I_4$ |
| standard bilinear $B_{\mathrm{std}}$ | bilinear, not sesquilinear | $I_4$ |
| plain form $P$ | bilinear, not sesquilinear | $\eta$ |
| Krein form $\mathrm{Kr}$ | sesquilinear | $\eta$ |

$H$ and $\mathrm{Kr}$ are Hermitian forms and are in the space of this article. $B_{\mathrm{std}}$ and $P$ are complex-bilinear and are not sesquilinear, so their matrices are not a separate class of this space; they are compared in *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier*. In particular the standard bilinear form is not a sesquilinear form, and a sesquilinear form is not a product.

## The Adjoint Form and the Two Classes

**Definition.** The **adjoint form** of $S$ is the sesquilinear form
$$
S^{\dagger}(\tilde Q,\tilde R)=\overline{S(\tilde R,\tilde Q)}.
$$
The form is **Hermitian** when $S^{\dagger}=S$, and **skew-Hermitian** when $S^{\dagger}=-S$.

**Proposition (the matrix of the adjoint).** In the basis $e_\mu$, the adjoint form $S^{\dagger}$ has matrix $G^{\dagger}=\bar G^{\mathsf T}$, the conjugate transpose. The form $S$ is Hermitian exactly when $G=G^{\dagger}$, and skew-Hermitian exactly when $G=-G^{\dagger}$.

*Proof.* $S^{\dagger}(\tilde Q,\tilde R)=\overline{R^{\mathsf T}G\bar Q}=\sum_{\mu,\nu}Q_\mu\overline{R_\nu}\,\overline{G_{\nu\mu}}$, so the matrix of $S^{\dagger}$ is $G^{\dagger}$. The two conditions are the two classes.

**Proposition (the splitting).** Every sesquilinear form splits uniquely as
$$
S=\tfrac12(S+S^{\dagger})+\tfrac12(S-S^{\dagger}),
$$
a Hermitian part plus a skew-Hermitian part. The Hermitian forms and the skew-Hermitian forms are real vector spaces of real dimension $16$ each, exchanged by multiplication by $i$.

*Proof.* The map $S\mapsto S^{\dagger}$ is a conjugate-linear involution; its eigenspaces for the eigenvalues $+1$ and $-1$ are the Hermitian and skew-Hermitian forms, and the formula is the eigenspace decomposition. A Hermitian matrix has four real diagonal entries and six arbitrary complex entries above the diagonal, so $4+12=16$ real parameters; a skew-Hermitian matrix has purely imaginary diagonal entries and six arbitrary complex entries above the diagonal, also $16$ real parameters.

**The Hermitian standard forms.** The standard Hermitian form is
$$
H(\tilde Q,\tilde R)=\sum_\mu Q_\mu\overline{R_\mu},
\qquad G=I_4,
$$
and the Krein form is
$$
\mathrm{Kr}(\tilde Q,\tilde R)=\sum_\mu\varepsilon_\mu Q_\mu\overline{R_\mu}
=Q_t\overline{R_t}-Q_x\overline{R_x}-Q_y\overline{R_y}-Q_z\overline{R_z},
\qquad G=\operatorname{diag}(1,-1,-1,-1),
$$
with $\varepsilon=(1,-1,-1,-1)$. The first is positive definite, the second has inertia $(1,3)$; their Gram matrices are $I_4$ and the sign matrix $\eta$. Both are Hermitian; the other two product forms $P$ and $B_{\mathrm{std}}$ are bilinear and are not in this space.

## Nondegeneracy and the Radical

**Definition.** The **left radical** and the **right radical** of $S$ are
$$
\operatorname{rad}_L S=\{\tilde Q:S(\tilde Q,\tilde R)=0\text{ for all }\tilde R\},\qquad
\operatorname{rad}_R S=\{\tilde Q:S(\tilde R,\tilde Q)=0\text{ for all }\tilde R\}.
$$
The form is **nondegenerate** when both vanish.

**Proposition (the radicals are the kernels).** For $S$ with matrix $G$,
$$
\operatorname{rad}_L S=\ker G,\qquad \operatorname{rad}_R S=\ker G^{\dagger},
$$
so the two radicals have the same dimension. The form is nondegenerate exactly when $\det G\neq0$.

*Proof.* The condition $S(\tilde Q,\tilde R)=0$ for all $\tilde R$ is $Q^{\mathsf T}G=0$, which is $Q\in\ker G$ (read on the row vector $Q^{\mathsf T}$); the condition $S(\tilde R,\tilde Q)=0$ for all $\tilde R$ is $\bar Q\in\ker G$, that is $Q\in\ker G^{\dagger}$. The matrices $G$ and $G^{\dagger}$ have the same rank. If $G$ is invertible, both radicals vanish; if $\det G=0$, the kernels are nonzero.

**Remark (the two radicals).** For a Hermitian or skew-Hermitian form the two radicals coincide, since $G^{\dagger}=\pm G$. For a general sesquilinear form they need not coincide; they always have the same dimension.

**Proposition (the orthogonal complement).** Let $S$ be a nondegenerate sesquilinear form and $W\subset\mathbb{C}^{4}$ a complex subspace. The **orthogonal complement**
$$
W^{\perp}=\{\tilde Q\in\mathbb{C}^{4}:S(\tilde Q,\tilde R)=0\text{ for all }\tilde R\in W\}
$$
satisfies
$$
\dim_{\mathbb{C}}W+\dim_{\mathbb{C}}W^{\perp}=4,\qquad W^{\perp\perp}=W.
$$

*Proof.* $W^{\perp}$ is the kernel of the restriction map $\mathbb{C}^{4}\to W^{*}$, $\tilde Q\mapsto S(\tilde Q,\cdot)|_W$; by nondegeneracy this map has rank $\dim_{\mathbb{C}}W$, so the kernel has dimension $4-\dim_{\mathbb{C}}W$. The double complement has the same dimension as $W$ and contains $W$, hence equals it.

**The identification with the conjugate dual.** The map $\mathbb{C}^{4}\to\overline{(\mathbb{C}^{4})^{*}}$ given by $\tilde Q\mapsto S(\tilde Q,\cdot)$ is complex-linear and lands in the space of conjugate-linear functionals; the form is nondegenerate exactly when this map is an isomorphism. The conjugate dual is treated in *The Dual of the Biquaternion Carrier and the Pairings*. For the standard Hermitian form $H$ this map is the identification $\flat_H$ of that article.

## Hermitian Forms and Inertia

**Definition.** A Hermitian form $H$ is **positive definite** when $H(\tilde Q,\tilde Q)>0$ for every $\tilde Q\neq0$, **negative definite** when $H(\tilde Q,\tilde Q)<0$ for every $\tilde Q\neq0$, and **definite** when it is one of the two.

**Theorem (the diagonal form and the inertia).** Every Hermitian form on the biquaternion carrier is equivalent under a change of basis to
$$
\operatorname{diag}(\underbrace{1,\dots,1}_{p},\underbrace{-1,\dots,-1}_{q}),\qquad p+q=4,
$$
with $p,q\geq0$. The pair $(p,q)$ is uniquely determined by the form and independent of the basis; it is the **inertia** of the form. The form is positive definite exactly when $(p,q)=(4,0)$.

*Proof.* The matrix is Hermitian, so it is diagonalised by a unitary change of basis, $G=U\Lambda U^{\dagger}$ with $U$ unitary and $\Lambda$ diagonal real (the spectral theorem for Hermitian matrices, as in *The Endomorphisms of the Biquaternion Algebra* and *The Sesquilinear Forms on $\mathbb{C}^{4}$*). Rescaling each basis vector by $\lvert\lambda_\mu\rvert^{-1/2}$ turns every nonzero diagonal entry into $\pm1$; a nondegenerate form has no zero entry. The numbers $p$ and $q$ of positive and negative entries are the invariants of Sylvester's law of inertia for Hermitian forms.

**Corollary (the five inertias).** The nondegenerate Hermitian forms on the carrier have the five inertias $(4,0)$, $(3,1)$, $(2,2)$, $(1,3)$, $(0,4)$; the form and its negative exchange $p$ and $q$. The standard Hermitian form $H$ has inertia $(4,0)$; the Krein form $\mathrm{Kr}$ has inertia $(1,3)$.

**Remark (inertia and realification).** The inertia printed above is the inertia of the Hermitian form over $\mathbb{C}$. The real and imaginary parts of $H$ and $\mathrm{Kr}$ are real forms on the realification $\mathbb{R}^{8}$, with their own real inertias and ranks; these are computed in *The Realification of the Biquaternion Carrier*. In particular the real part of a positive definite Hermitian form has inertia $(8,0)$ on $\mathbb{R}^{8}$, while a complex-bilinear form such as $B_{\mathrm{std}}$ has no inertia at the complex level and gives two real forms of inertia $(4,4)$ after realification.

## The Unitary Group

**Definition.** Let $H$ be a nondegenerate Hermitian form. Its **unitary group** is
$$
\mathrm{U}(H)=\{T\in\mathrm{GL}_4(\mathbb{C}):H(T\tilde Q,T\tilde R)=H(\tilde Q,\tilde R)\text{ for all }\tilde Q,\tilde R\},
$$
and its **special unitary group** is $\mathrm{SU}(H)=\mathrm{U}(H)\cap\mathrm{SL}_4(\mathbb{C})$.

**Proposition (the standard groups).** For the standard Hermitian form $H$,
$$
\mathrm{U}(4)=\{U\in\mathsf{M}_4(\mathbb{C}):U^{\dagger}U=I_4\},
$$
of real dimension $16$, and
$$
\mathrm{SU}(4)=\{U\in\mathrm{U}(4):\det U=1\},
$$
of real dimension $15$, compact and connected. The centre of $\mathrm{U}(4)$ is the circle of scalar unitaries $e^{i\theta}I_4$; the centre of $\mathrm{SU}(4)$ is the group $\mu_4$ of the fourth roots of unity.

*Proof.* The condition $H(U\tilde Q,U\tilde R)=H(\tilde Q,\tilde R)$ in coordinates is $Q^{\mathsf T}U^{\dagger}U\bar R=Q^{\mathsf T}\bar R$ for all $Q,R$, which is $U^{\dagger}U=I_4$. The unitary group is the compact real form of $\mathrm{GL}_4(\mathbb{C})$, of real dimension $4^{2}=16$; the condition $\det U=1$ removes one real parameter, giving dimension $15$. Compactness follows because the columns of a unitary matrix have norm one; connectedness follows by diagonalising a unitary matrix and joining its diagonal entries to $1$ along the unit circle. The centres are the scalar unitaries, with $e^{4i\theta}=1$ in the special group.

**Proposition (the equivalence of the forms).** Every nondegenerate Hermitian form $H'$ of inertia $(p,q)$ is of the form $H'(\tilde Q,\tilde R)=H(P\tilde Q,P\tilde R)$ for some $P\in\mathrm{GL}_4(\mathbb{C})$, and then $\mathrm{U}(H')=P^{-1}\mathrm{U}(4)P$. In particular every unitary group of a nondegenerate Hermitian form on the carrier is conjugate to $\mathrm{U}(4)$.

*Proof.* By the inertia theorem there is a basis in which $H'$ has matrix $\operatorname{diag}(I_p,-I_q)$; the same basis puts $H$ in that form after rescaling. The change-of-basis matrix $P$ carries one form to the other, and conjugation by $P$ carries isometries to isometries.

## The Bijection with Endomorphisms

**Proposition.** Via the standard Hermitian form $H$, every sesquilinear form $S$ is uniquely
$$
S(\tilde Q,\tilde R)=H(A\tilde Q,\tilde R)
$$
for a matrix $A\in\mathsf{M}_4(\mathbb{C})$, and the map $S\mapsto A$ is a complex-linear isomorphism between the sesquilinear forms and the endomorphisms of the carrier, both of complex dimension $16$. Under this map:
- $S$ is Hermitian exactly when $A$ is Hermitian;
- $S$ is positive definite exactly when $A$ is positive definite;
- $S$ is nondegenerate exactly when $A$ is invertible;
- the adjoint form $S^{\dagger}$ corresponds to $A^{\dagger}$.

*Proof.* The standard Hermitian form is nondegenerate, so for each $S$ and each $\tilde Q$ the functional $\tilde R\mapsto S(\tilde Q,\tilde R)$ is of the form $H(A\tilde Q,\tilde R)$ for a unique $A\tilde Q$; the dependence on $\tilde Q$ is complex-linear because $S$ is complex-linear in the first slot and $H$ is linear in its first slot. The statements follow by taking the adjoint with respect to $H$.

**The two spaces.** The Hermitian sesquilinear forms and the Hermitian endomorphisms on the carrier are the same real vector space of real dimension $16$; the skew-Hermitian forms and the skew-Hermitian endomorphisms are the same real space, the Lie algebra $\mathfrak{u}(4)$. In the coefficient basis the Gram matrix of $S$ is $G=A^{\mathsf T}$, the transpose of the matrix of $A$; for Hermitian $A$ this is $\bar A$, which is why the Hermitian endomorphisms and the Hermitian forms are the same space without any further identification.

## Forward Pointers

No product is defined in this article. In the Biquaternions product articles, the full table of the four product forms is given: $H$ is the scalar part of the plain sesquilinear product and the form written $\langle\cdot,\cdot\rangle_{*}$; $B_{\mathrm{std}}$ is the scalar part of the quaternionic bilinear product and the form written $N$ or $\langle\cdot,\cdot\rangle_{\natural}$; the plain form $P$ and the Krein form $\mathrm{Kr}$ have the sign matrix $\operatorname{diag}(1,-1,-1,-1)$. This article supplies the general matrix theory for those four forms but does not define any product.

## Summary

- A sesquilinear form on the biquaternion carrier is complex-linear in the first slot and complex-antilinear in the second; it is determined by a $4\times4$ complex matrix $G$, and the space of all forms has complex dimension $16$ and real dimension $32$.
- A change of basis sends $G$ to $P^{\mathsf T}G\bar P$; the adjoint form has matrix $G^{\dagger}$, the Hermitian class $G=G^{\dagger}$ and the skew-Hermitian class $G=-G^{\dagger}$, each of real dimension $16$.
- A form is nondegenerate exactly when $\det G\neq0$; then the radical vanishes and $\dim W+\dim W^{\perp}=4$, $W^{\perp\perp}=W$.
- Every Hermitian form is equivalent to $\operatorname{diag}(I_p,-I_q)$ with inertia $(p,q)$, $p+q=4$; $H$ has inertia $(4,0)$ and the Krein form $(1,3)$.
- The unitary group of the standard form is $\mathrm{U}(4)$, of real dimension $16$, with $\mathrm{SU}(4)$ of real dimension $15$; every nondegenerate Hermitian form has a conjugate unitary group.
- Via $H$, sesquilinear forms correspond to endomorphisms, Hermitian forms to Hermitian endomorphisms; the spaces are of complex dimension $16$ and the Hermitian subspaces of real dimension $16$.
- No product is defined; the form letters and signs are fixed in *The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier*.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S(\tilde Q,\tilde R)=\sum_{\mu,\nu}Q_\mu\bar R_\nu\,G_{\mu\nu}$ | a sesquilinear form and its matrix |
| $S(\tilde Q,\tilde R)=H(A\tilde Q,\tilde R)$ | the endomorphism representing $S$; then $G=A^{\mathsf T}$ |
| $S^{\dagger}(\tilde Q,\tilde R)=\overline{S(\tilde R,\tilde Q)}$ | the adjoint form |
| $G^{\dagger}=\bar G^{\mathsf T}$ | the matrix of the adjoint form |
| $H,\mathrm{Kr}$ | the standard Hermitian and Krein forms, matrices $I_4$ and $\eta$ |
| $\eta=\operatorname{diag}(1,-1,-1,-1)$ | the sign matrix |
| $\operatorname{rad}_L S,\operatorname{rad}_R S$ | the left and right radicals |
| $W^{\perp}$ | the orthogonal complement |
| $(p,q)$ | the inertia of a Hermitian form, $p+q=4$ |
| $\mathrm{U}(4),\mathrm{SU}(4)$ | the unitary and special unitary groups of $H$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space of the Biquaternion Carrier](the-complex-four-dimensional-space-of-the-biquaternion-carrier.html), for the carrier and the element.
- [The Standard Hermitian and Bilinear Forms on the Biquaternion Carrier](the-standard-hermitian-and-bilinear-forms-on-the-biquaternion-carrier.html), for $H$ and $B_{\mathrm{std}}$ and their forward pointer to the products.
- [The Dual of the Biquaternion Carrier and the Pairings](the-dual-of-the-biquaternion-carrier-and-the-pairings.html), for the dual, the adjoint and the conjugate dual.
- [The Realification of the Biquaternion Carrier](the-realification-of-the-biquaternion-carrier.html), for the real and imaginary parts and their inertias.
- [The Sesquilinear Forms on $\mathbb{C}^{4}$](the-sesquilinear-forms-on-c4.html), for the fuller C4 treatment.
- [The Endomorphisms of the Biquaternion Algebra](the-endomorphisms-of-the-biquaternion-algebra.html), for the endomorphisms and the matrix spaces of the algebra.
