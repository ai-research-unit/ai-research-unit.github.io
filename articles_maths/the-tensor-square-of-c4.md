# __The Tensor Square of $\mathbb{C}^4$__

## Introduction

The tensor square of the complex four-dimensional space is the space
$$
V\otimes_{\mathbb{C}}V,\qquad V=\mathbb{C}^4,
$$
of complex dimension $16$. The swap $\tau(u\otimes v)=v\otimes u$ is an involution, and its eigenspaces give the canonical decomposition
$$
V\otimes V=\operatorname{Sym}^2V\oplus\Lambda^2V,
\qquad \dim_{\mathbb{C}}\operatorname{Sym}^2V=10,\quad \dim_{\mathbb{C}}\Lambda^2V=6.
$$
The article states this decomposition, the Veronese embedding $\mathbb{CP}^3\hookrightarrow\mathbb{CP}^9$ in the symmetric square, the identification $V\otimes V\cong\operatorname{End}(V)$ after a nondegenerate form, the twisted product and the rank stratification.

The space and the element are *The Complex Four-Dimensional Space*; the exterior square and the Klein quadric are *The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$*; the forms are *The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$*; the endomorphism algebra is *The Endomorphisms of $\mathbb{C}^4$*. The dimension-two analogue is *The Tensor Square of $\mathbb{C}^2$*.

**The point of the article is the distinction between what is canonical and what requires a choice.** The decomposition $10+6$ is canonical; the identification with $\operatorname{End}(V)$ requires a nondegenerate bilinear form; the identification of the summands with spaces of polynomials requires a basis.

## The Tensor Square and the Swap

**The tensor square has dimension $16$; the swap is an involution, and the symmetric and alternating squares are its two eigenspaces.**

**Definition.** The **tensor square** is $V\otimes_{\mathbb{C}}V$, with the basis $e_\mu\otimes e_\nu$ for $\mu,\nu\in\{t,x,y,z\}$. It has complex dimension $4\cdot4=16$ and real dimension $32$. The **swap** is the linear map
$$
\tau:V\otimes V\longrightarrow V\otimes V,\qquad \tau(u\otimes v)=v\otimes u.
$$

**Proposition (the swap is an involution).** The map $\tau$ is linear and $\tau^2=\mathrm{id}$; the tensor square decomposes as
$$
V\otimes V=\operatorname{Sym}^2V\oplus\Lambda^2V,
\qquad
\operatorname{Sym}^2V=\{w:\tau w=w\},\quad \Lambda^2V=\{w:\tau w=-w\}.
$$

*Proof.* On basis tensors $\tau(e_\mu\otimes e_\nu)=e_\nu\otimes e_\mu$ and $\tau^2(e_\mu\otimes e_\nu)=e_\mu\otimes e_\nu$. An involution with eigenvalues $\pm1$ splits the space into eigenspaces.

**Proposition (the dimensions).** $\dim_{\mathbb{C}}\operatorname{Sym}^2V=\binom{4+1}{2}=10$ and $\dim_{\mathbb{C}}\Lambda^2V=\binom{4}{2}=6$.

*Proof.* The symmetric tensors are spanned by $e_\mu\odot e_\nu$ with $\mu\le\nu$, of which there are $4+6=10$; the alternating tensors are spanned by $e_\mu\wedge e_\nu$ with $\mu<\nu$, of which there are $6$.

**Remark (canonical and non-canonical).** The decomposition is canonical: no basis, form or orientation enters it. **The identification of $\operatorname{Sym}^2V$ with the homogeneous quadratic polynomials in four variables, and of $\Lambda^2V$ with the exterior square, needs a basis of $V$**; with a basis the symmetric square is identified with degree-two polynomials in $Q_t,Q_x,Q_y,Q_z$.

## The Symmetric Square and the Veronese Embedding

**The symmetric square has dimension $10$; the rank-one elements are the squares $Q\odot Q$, and their projectivisation is the Veronese image of $\mathbb{CP}^3$ in $\mathbb{CP}^9$.**

**Definition.** The **symmetric product** is $u\odot v=\tfrac12(u\otimes v+v\otimes u)$.

**Proposition (the rank stratification).** An element of $\operatorname{Sym}^2V$ is a symmetric bilinear form on $V^{*}$ (or a symmetric map $V\to V^{*}$ after a basis); its rank is $4,3,2,1$ or $0$. The rank-one elements are the nonzero multiples of $Q\odot Q$, and their projectivisation is
$$
\operatorname{Ver}_2(\mathbb{CP}^3)\subset\mathbb{P}(\operatorname{Sym}^2V)\cong\mathbb{CP}^9.
$$

*Proof.* In a basis a symmetric tensor is a symmetric $4\times4$ matrix; rank one symmetric matrices are $qq^{\mathsf T}$ for a nonzero vector $q$, and $qq^{\mathsf T}$ depends only on the line $\mathbb{C}q$ up to scalar. The map $[Q]\mapsto[Q\odot Q]$ is the quadratic Veronese map.

**Proposition (the Veronese embedding).** The map
$$
\mathbb{CP}^3\longrightarrow\mathbb{CP}^9,\qquad [Q]\longmapsto[Q\odot Q],
$$
is an embedding; its image is the variety of symmetric rank-one tensors, cut out by the quadratic equations $X_{\mu\nu}X_{\rho\sigma}=X_{\mu\rho}X_{\nu\sigma}$ in the ten coordinates.

*Proof.* If $Q\odot Q=\lambda R\odot R$ with nonzero vectors $Q,R$ and $\lambda\neq0$, then the corresponding rank-one symmetric matrices have the same image line, hence $Q$ and $R$ span the same line. The equations are the vanishing of the $2\times2$ minors of the symmetric matrix, which characterise rank at most one; the map is injective and proper, hence an embedding.

**Remark (the degree).** The Veronese variety has dimension $3$ in $\mathbb{CP}^9$; it is not contained in a hyperplane. **The space $\operatorname{Sym}^2V$ is the space of quadratic forms on $V^{*}$, and the Veronese is the variety of the forms that are squares of linear forms**.

## The Alternating Square

**The alternating square has dimension $6$; it is the space of the alternating forms, with the Klein quadric and the Pfaffian of *The Exterior Square*.**

**Proposition (the dimension and the identification).** $\Lambda^2V$ has basis $e_\mu\wedge e_\nu$ ($\mu<\nu$) and dimension $6$. Under the basis, an element is a skew-symmetric $4\times4$ matrix, and the Pfaffian is the quadratic form
$$
\operatorname{Pf}(w)=w_{tx}w_{yz}-w_{ty}w_{xz}+w_{tz}w_{xy}.
$$

*Proof.* The basis and the dimension are binomial; the identification with skew matrices is the usual one, and the Pfaffian expansion is the same as for the alternating forms.

**Remark (no canonical element).** The space $\Lambda^2V$ has dimension $6$, but **there is no volume class in it selected by the space alone**; the element $e_t\wedge e_x+e_y\wedge e_z$ depends on the basis and on the pairing of the labels. The decomposable locus is the Klein quadric, and the Lagrangian splitting of an alternating form is a choice.

## The Isomorphism with the Endomorphism Algebra

**The tensor square is canonically $V\otimes V^{*}\cong\operatorname{End}(V)$; identifying $V\otimes V$ with $\operatorname{End}(V)$ needs a nondegenerate bilinear form.**

**Theorem (the canonical isomorphism).** There is a canonical isomorphism
$$
V\otimes V^{*}\longrightarrow\operatorname{End}(V),\qquad u\otimes\ell\longmapsto\bigl(w\mapsto \ell(w)u\bigr),
$$
which sends a simple tensor to a rank-one operator.

*Proof.* The map is well defined and linear; in a basis it sends $e_\mu\otimes \ell^\nu$ to the matrix unit $E_{\mu\nu}$, hence is an isomorphism.

**Theorem (the identification with a form).** Let $F$ be a nondegenerate bilinear form on $V$, and let $F^{\flat}:V\to V^{*}$ be $v\mapsto F(v,\cdot)$. Then
$$
V\otimes V\xrightarrow{\ \mathrm{id}\otimes F^{\flat}\ }V\otimes V^{*}\cong\operatorname{End}(V)
$$
is an isomorphism depending on $F$.

*Proof.* The first factor is the identity and the second is an isomorphism because $F$ is nondegenerate; compose with the canonical isomorphism. Different forms give different identifications.

**Corollary (the symmetric case).** If $F$ is symmetric, the isomorphism sends $\operatorname{Sym}^2V$ onto the $F$-symmetric operators $\{T:F(TQ,R)=F(Q,TR)\}$, of dimension $10$, and $\Lambda^2V$ onto the $F$-skew-symmetric operators, of dimension $6$.

*Proof.* The transpose with respect to $F$ of the operator $w\mapsto F(u,w)v$ is $w\mapsto F(v,w)u$; the fixed and anti-fixed spaces of the transpose are the images of the symmetric and alternating tensors since the transpose is the transport of the swap. The dimensions are those of the two summands.

**Remark (the alternating form).** For an alternating form $F$, the induced identification has a different interpretation: the $F$-skew-symmetric operators form the symplectic Lie algebra $\mathfrak{sp}_4(\mathbb{C})$ of dimension $10$, and the alternating tensors correspond to the remaining part of the endomorphisms. **The decomposition $10+6$ is the same, but its interpretation as symmetric and anti-self-adjoint operators depends on the symmetry of the form**.

## The Twisted Product

**A nondegenerate bilinear form puts an associative product on $V\otimes V$; with the identity form the algebra is $\mathsf{M}_4(\mathbb{C})$.**

**Definition.** Let $F$ be nondegenerate. The **twisted product** on $V\otimes V$ is defined by transporting the composition of endomorphisms through the identification:
$$
(u\otimes v)\cdot_F(u'\otimes v')=F(u',v)\,u\otimes v'.
$$

**Theorem (the algebra structure).** The product $\cdot_F$ is complex-bilinear and associative, with identity the inverse form
$$
\mathbf{1}_F=\sum_{\mu,\nu}F^{-1}_{\mu\nu}e_\mu\otimes e_\nu.
$$
With $F=I_4$ the identity is $\sum_\mu e_\mu\otimes e_\mu$, and $(V\otimes V,\cdot_F)\cong\mathsf{M}_4(\mathbb{C})$.

*Proof.* Associativity and the unit follow from the composition of operators under the isomorphism of the previous section; for $F=I_4$ the isomorphism sends $e_\mu\otimes e_\nu$ to $E_{\mu\nu}$, so the product is the matrix product. The identity matrix corresponds to $\sum_\mu e_\mu\otimes e_\mu$.

**Corollary (the summands are not subalgebras).** The symmetric square and the alternating square are not closed under the twisted product; the product of two symmetric tensors is symmetric only when the corresponding symmetric matrices commute.

*Proof.* Under $F=I_4$ the symmetric tensors correspond to symmetric matrices; the product of two symmetric matrices is symmetric exactly when they commute, and it is in general not symmetric.

**Remark (the matrix reading).** With the standard form the twisted algebra $(V\otimes V,\cdot_F)$ is $\mathsf{M}_4(\mathbb{C})$, of complex dimension $16$. It is the full endomorphism algebra of $\mathbb{C}^4$; the biquaternion algebra $\mathbb{B}\cong\mathsf{M}_2(\mathbb{C})$ has complex dimension $4$ and is not this algebra. **The tensor square here is a matrix algebra of size four; its relation to the biquaternions is through the carrier $\mathbb{C}^4$ and the actions of *The Endomorphisms of $\mathbb{C}^4$*, not through an identity of the two algebras.**

## The Decomposition under the Groups

**The decomposition is invariant under $\mathrm{GL}_4(\mathbb{C})$; the symmetric square is the Sym² representation of dimension $10$, and the alternating square the exterior square of dimension $6$.**

**Proposition (the action).** The group $\mathrm{GL}_4(\mathbb{C})$ acts on $V\otimes V$ by $g\cdot(u\otimes v)=gu\otimes gv$, preserving the decomposition; on $\operatorname{Sym}^2V$ the representation has highest weight $2\omega_1$ and dimension $10$, and on $\Lambda^2V$ highest weight $\omega_2$ and dimension $6$.

*Proof.* The swap commutes with the diagonal action, so the eigenspaces are invariant. The dimensions are those computed above; the highest weights are the standard ones for the symmetric and exterior powers of the defining representation.

**Remark (the quadratic invariants).** The two spaces carry the invariant pairings induced by the standard bilinear form $B$: on $\operatorname{Sym}^2$ the form is nondegenerate of dimension $10$, and on $\Lambda^2$ the Pfaffian is a nondegenerate quadratic form of dimension $6$. **The Pfaffian is the invariant quadratic form of the exterior square; on the symmetric square the invariant is the trace form of symmetric matrices.**

## Summary

- $V\otimes V$ has complex dimension $16$ and decomposes canonically as $\operatorname{Sym}^2V\oplus\Lambda^2V$, of dimensions $10+6$, the eigenspaces of the swap.
- The symmetric square is the space of symmetric matrices/quadratic forms; the rank-one elements form the Veronese variety $\operatorname{Ver}_2(\mathbb{CP}^3)\subset\mathbb{CP}^9$.
- The alternating square has dimension $6$, with the Pfaffian and the decomposable locus of *The Exterior Square*.
- $V\otimes V^{*}\cong\operatorname{End}(V)$ canonically; a nondegenerate form identifies $V\otimes V$ with $\operatorname{End}(V)$, sending symmetric tensors to symmetric operators and alternating tensors to skew operators when the form is symmetric.
- The twisted product is associative with identity the inverse form; with the identity form the algebra is $\mathsf{M}_4(\mathbb{C})$.
- The decomposition is $\mathrm{GL}_4(\mathbb{C})$-invariant; the two summands are the representations of dimensions $10$ and $6$.

## Summary of Notation

| symbol | meaning |
|---|---|
| $V\otimes V$ | the tensor square, complex dimension $16$ |
| $\tau$ | the swap, $\tau(u\otimes v)=v\otimes u$ |
| $\operatorname{Sym}^2V,\Lambda^2V$ | the symmetric and alternating squares, dimensions $10,6$ |
| $u\odot v$ | the symmetric product |
| $\operatorname{Ver}_2$ | the quadratic Veronese embedding $\mathbb{CP}^3\hookrightarrow\mathbb{CP}^9$ |
| $\cdot_F$ | the twisted product for a form $F$ |

Conventions follow *Algebra and Element Conventions* and *Operator and Calculus Conventions*.

## Further Reading

- [The Complex Four-Dimensional Space](the-complex-four-dimensional-space.html), for the space and the element.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html), for the alternating square.
- [The Endomorphisms of $\mathbb{C}^4$](the-endomorphisms-of-c4.html), for $\operatorname{End}(V)$.
- [The Tensor Square of $\mathbb{C}^2$](the-tensor-square-of-c2.html), for the dimension-two analogue.
- [The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^4$](the-hermitian-form-the-bilinear-form-and-the-alternating-forms-on-c4.html), for the forms used in the twisted product.
