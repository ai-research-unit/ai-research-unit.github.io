# __The Alternating Forms and the Exterior Square of the Anti-Hermitian Subspace__

## Introduction

The anti-Hermitian subspace $\mathbb{B}_{\Phi}$ is the real four-dimensional space of the elements with $\tilde Q^{*}=-\tilde Q$, with the real basis $ie_t,\vec e_x,\vec e_y,\vec e_z$ (*The Hermitian Subspace and the Anti-Hermitian Subspace*). Its alternating forms and its exterior square are real six-dimensional spaces. The algebra singles out no scalar symplectic form on the subspace; what the plain product singles out is the vector-valued alternating part, the commutator $[X,Y]=2\,\vec p\times\vec q$ of two elements $X=iq'_te_t+\vec p$ and $Y=ir'_te_t+\vec q$, which takes values in the vector carrier $\mathfrak k=\mathbb{R}^3$ and is the Hodge star of the $\Lambda^2\mathfrak k$ summand of $X\wedge Y$. This article fixes the alternating forms on the subspace, the Pfaffian and the ranks, the $3+3$ block split and the star of $\mathbb R^3$, the two components of the non-degenerate forms and their $\mathrm{GL}^+(4,\mathbb R)$ orbit, the commutator as a vector-valued $2$-form, and the bracket on the subspace.

The subspace and its basis are *The Hermitian Subspace and the Anti-Hermitian Subspace*; the complex version of the same two spaces is *The Alternating Forms and the Exterior Square of the Biquaternion Carrier*; the product is *The Plain Bilinear Product*, section *The Lie Structure of the Antisymmetric Plain Product*; the canonical alternating form of the whole algebra is in *Comparison of the Four Products, Their Forms and Their Halves*, section *The Alternating Forms on the Whole Space*. The material reading of the subspace is *The Symplectic Structure and the Exterior Square of the Material Sector*.

**Conventions.** An element of the subspace is
$$
X=iq'_te_t+\vec p,\qquad Y=ir'_te_t+\vec q,\qquad q'_t,r'_t,p_k,q_k\in\mathbb R,
$$
with $\vec p=p_x\vec e_x+p_y\vec e_y+p_z\vec e_z$ and $\vec q$ likewise. The scalar line and the vector carrier are
$$
\ell=\mathbb R(ie_t),\qquad
\mathfrak k=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\}=\mathbb R^3,\qquad
\mathbb B_\Phi=\ell\oplus\mathfrak k .
$$
The Hermitian form
$$
H(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\operatorname{Sc}(\tilde Q_1\tilde Q_2^{*})=\sum_\mu Q_{1\mu}\overline{Q_{2\mu}}
$$
is complex-valued on $\mathbb B$ and conjugate-symmetric; on the real subspace $\mathbb B_\Phi$ it is real-valued and positive definite, $H(X,Y)=q'_tr'_t+\vec p\cdot\vec q$. Its real and imaginary parts $\operatorname{Re}H$ and $\operatorname{Im}H$ are real forms on the whole algebra.

## The Alternating Forms on the Subspace

**Definition.** An **alternating form** on $\mathbb B_\Phi$ is a real-bilinear form $\omega$ on $\mathbb B_\Phi$ with $\omega(X,X)=0$ for all $X$, equivalently $\omega(Y,X)=-\omega(X,Y)$. The space is $\Lambda^2\mathbb B_\Phi^{*}$, of real dimension $\binom{4}{2}=6$.

**A basis.** With $dq'_t$ the coordinate functional dual to $ie_t$ and $dp_k$ dual to $\vec e_k$, a basis is
$$
dq'_t\wedge dp_x,\quad dq'_t\wedge dp_y,\quad dq'_t\wedge dp_z,\quad
dp_x\wedge dp_y,\quad dp_x\wedge dp_z,\quad dp_y\wedge dp_z .
$$
Every alternating form is
$$
\omega=\sum_{\mu<\nu}\omega_{\mu\nu}\,d\xi_\mu\wedge d\xi_\nu,\qquad \omega_{\mu\nu}=-\omega_{\nu\mu},
$$
with six independent real entries; the coordinates $\xi=(q'_t,p_x,p_y,p_z)$ are ordered $(t,x,y,z)$, so that $\omega_{tx}$ is the coefficient of $dq'_t\wedge dp_x$, $\omega_{xy}$ that of $dp_x\wedge dp_y$, and so on.

**The Pfaffian.** Since the space is four-dimensional,
$$
\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy},
\qquad
\operatorname{Pf}(\omega)^2=\det(\omega).
$$
An alternating form on a four-dimensional real space has rank $0$, $2$ or $4$: rank $0$ is $\omega=0$; rank $2$ is $\omega\neq0$ with $\operatorname{Pf}(\omega)=0$, equivalently $\omega=\alpha\wedge\beta$ for two independent linear forms; rank $4$ is $\operatorname{Pf}(\omega)\neq0$, the non-degenerate case. The zero locus $\operatorname{Pf}(\omega)=0$ in $\mathbb{RP}^5$ is the real Klein quadric, the Grassmannian of real lines in $\mathbb{RP}^3$; its smooth points are the rank-$2$ forms.

**The sign of the Pfaffian.** Under a change of basis $g\in\mathrm{GL}(4,\mathbb R)$ the pullback $(g^{*}\omega)(X,Y)=\omega(gX,gY)$ satisfies
$$
\operatorname{Pf}(g^{*}\omega)=\det(g)\operatorname{Pf}(\omega).
$$
The sign of the Pfaffian of a non-degenerate form is therefore an orientation datum, invariant exactly under the identity component $\mathrm{GL}^{+}(4,\mathbb R)=\{g:\det g>0\}$.

## The Exterior Square and the $3+3$ Split

**Definition.** The **exterior square** is $\Lambda^2\mathbb B_\Phi$, the quotient of $\mathbb B_\Phi\otimes\mathbb B_\Phi$ by the span of $X\otimes X$. It has real dimension $6$, with basis $ie_t\wedge\vec e_x$, $ie_t\wedge\vec e_y$, $ie_t\wedge\vec e_z$, $\vec e_x\wedge\vec e_y$, $\vec e_x\wedge\vec e_z$, $\vec e_y\wedge\vec e_z$. It is not the space of alternating forms: $\Lambda^2\mathbb B_\Phi^{*}$ is its dual, and the standard bilinear form of the complex carrier is not used on the subspace to identify the two.

**The $3+3$ block split.** With $\ell$ and $\mathfrak k$ as in the conventions,
$$
\boxed{\;\Lambda^2\mathbb B_\Phi=(\ell\wedge\mathfrak k)\oplus\Lambda^2\mathfrak k\;}
$$
with both summands of real dimension $3$. The first is spanned by $ie_t\wedge\vec e_k$; the second by $\vec e_y\wedge\vec e_z$, $\vec e_z\wedge\vec e_x$, $\vec e_x\wedge\vec e_y$. The two summands are the blocks $A_2\wedge B_1$ and $\Lambda^2B_1$ of the block decomposition of *The Hermitian Subspace and the Anti-Hermitian Subspace*.

**The Hodge star of $\mathbb R^3$.** On the oriented Euclidean $\mathfrak k$ the Hodge star is the map $\Lambda^2\mathfrak k\to\mathfrak k$
$$
*(\vec e_y\wedge\vec e_z)=\vec e_x,\qquad
*(\vec e_z\wedge\vec e_x)=\vec e_y,\qquad
*(\vec e_x\wedge\vec e_y)=\vec e_z,
$$
an isomorphism of the second summand with the vector carrier, sending $\vec p\wedge\vec q$ to $\vec p\times\vec q$. It is not an endomorphism of $\Lambda^2\mathbb B_\Phi$: the complementary summand $\ell\wedge\mathfrak k$ has no star.

**The two $3+3$ splits are different.** The $3+3$ split of the complex carrier is the $\pm1$ eigenspace split of the Hodge star of the four-dimensional volume form on $\Lambda^2\mathbb C^4$, an endomorphism of that complex six-dimensional space with $*^2=I$ (*The Alternating Forms and the Exterior Square of the Biquaternion Carrier*). The split above is the block split of the exterior square of the real subspace, and the star of $\mathbb R^3$ is a different operator. The two splits agree in the dimension count and in nothing else.

## Symplectic Forms: Two Components and Their Orbits

**Definition.** A **symplectic form** on the subspace is a non-degenerate alternating form, an element of $\Lambda^2\mathbb B_\Phi^{*}$ with $\operatorname{Pf}(\omega)\neq0$.

**Theorem (the Pfaffian has signature $(3,3)$).** The Pfaffian is a non-degenerate quadratic form of signature $(3,3)$ on the six-dimensional space $\Lambda^2\mathbb B_\Phi^{*}$. Its non-zero set is the disjoint union of two connected components,
$$
\{\operatorname{Pf}>0\}\sqcup\{\operatorname{Pf}<0\}.
$$

*Proof.* In the coefficient ordering $(\omega_{tx},\omega_{yz},\omega_{ty},\omega_{xz},\omega_{tz},\omega_{xy})$ the Pfaffian reads
$$
\operatorname{Pf}=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy},
$$
a sum of three hyperbolic pairs, each of signature $(1,1)$; the total signature is $(3,3)$. For a non-degenerate quadratic form of signature $(p,q)$ on $\mathbb R^{p+q}$ the sets $\{Q>0\}$ and $\{Q<0\}$ are homotopy equivalent to $S^{p-1}$ and $S^{q-1}$ respectively; here both are $S^2$, hence connected, and the two sets are disjoint. Verified on the diagonalisation of the six-coefficient form.

**Proposition (the orbits).** $\mathrm{GL}^{+}(4,\mathbb R)$ acts transitively on each component $\{\operatorname{Pf}>0\}$ and $\{\operatorname{Pf}<0\}$; $\mathrm{GL}(4,\mathbb R)$ is transitive on the union, and $\mathrm{GL}(4,\mathbb C)$ on the non-degenerate complex forms. The stabiliser of a non-degenerate form is the real symplectic group $\mathrm{Sp}(4,\mathbb R)$, of real dimension $10$; the orbit has dimension $16-10=6$, the dimension of $\Lambda^2\mathbb B_\Phi^{*}$.

*Proof.* Every non-degenerate alternating form on $\mathbb R^4$ admits a symplectic basis $e_1,f_1,e_2,f_2$ with $\omega(e_i,f_j)=\delta_{ij}$ and $\omega(e_i,e_j)=\omega(f_i,f_j)=0$: choose $e_1,f_1$ with $\omega(e_1,f_1)=1$, then choose $e_2,f_2$ in the $\omega$-orthogonal complement of their span with $\omega(e_2,f_2)=1$. In that basis the matrix of $\omega$ is the standard $J$ with $\operatorname{Pf}(J)=1$; if $A$ is the matrix of $\omega$ in an arbitrary basis and $P$ the change of basis with columns the symplectic basis, then $P^{\mathsf T}AP=J$ and, taking Pfaffians, $\det(P)\operatorname{Pf}(\omega)=1$: the sign of $\det P$ is the sign of $\operatorname{Pf}(\omega)$. Hence a $g$ carrying $\omega_1$ to $\omega_2$ obeys $\operatorname{Pf}(\omega_2)=\det(g)\operatorname{Pf}(\omega_1)$, and lies in $\mathrm{GL}^{+}(4,\mathbb R)$ exactly when the two forms have the same sign; this gives the transitivity. A symplectic $g$ has $\det(g)=1$, since $\operatorname{Pf}(g^{*}\omega)=\det(g)\operatorname{Pf}(\omega)=\operatorname{Pf}(\omega)\neq0$; the stabiliser is $\mathrm{Sp}(4,\mathbb R)$, of dimension $n(2n+1)=10$ at $n=2$, and $\dim\mathrm{GL}(4,\mathbb R)=16$. Verified: $\operatorname{Pf}(g^{*}\omega)=\det(g)\operatorname{Pf}(\omega)$ on random $g$, and the change of basis of two random forms of the same sign has a determinant of sign equal to their Pfaffian ratio.

**The Lagrangian planes.** A maximal isotropic subspace of a symplectic form on the four-dimensional subspace is a real $2$-plane; the form determines a Lagrangian splitting into two complementary $2$-planes, and the two planes are not distinguished by the form.

**Example.** In the coordinates $(q'_t,p_x,p_y,p_z)$,
$$
\omega=dq'_t\wedge dp_x+dp_y\wedge dp_z,\qquad \operatorname{Pf}(\omega)=1,
$$
and $\operatorname{span}\{ie_t,\vec e_y\}$ is a Lagrangian plane for it. Under the convention of the complex carrier $\omega=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z$ is a complex symplectic form with the same Pfaffian.

**No canonical form on the subspace.** The algebra singles out no element of $\Lambda^2\mathbb B_\Phi^{*}$. The forms at hand restrict to real values on the subspace: $H(X,Y)=q'_tr'_t+\vec p\cdot\vec q$ is symmetric, and its alternating companion $\operatorname{Im}H$ vanishes on $\mathbb B_\Phi\times\mathbb B_\Phi$. The alternating half of the product is the vector-valued $\alpha$ of the next section, not a scalar form. The scalar symplectic forms on the subspace are a choice.

**The canonical form of the whole algebra.** By contrast, on the whole algebra the alternating form
$$
\omega_{*}(\tilde Q_1,\tilde Q_2)=\operatorname{Im}\langle\tilde Q_1,\tilde Q_2\rangle_{*}=\operatorname{Im}H(\tilde Q_1,\tilde Q_2)
$$
is determined by the Hermitian form. It is alternating of rank $8$, with real isometry group $\mathrm{Sp}(8,\mathbb R)$ of real dimension $36$, and it vanishes identically on $\mathbb B_\Phi\times\mathbb B_\Phi$ and on $\mathbb B_\Psi\times\mathbb B_\Psi$; the two subspaces are therefore its Lagrangian planes, of real dimensions $4+4$ in $\mathbb R^8$. With $\omega_i(X,Y)=\operatorname{Re}H(iX,Y)$ one has
$$
\omega_i=-\operatorname{Im}H,\qquad \omega_{*}=-\omega_i\quad\text{on all of }\mathbb B;
$$
*The Symplectic Form and the Lagrangian Material Sector* writes the same form as $H(i\tilde Q_1,\tilde Q_2)$, with $H$ read as the real form on the real space. The contrast is structural: $\omega_{*}$ is a canonical element of $\Lambda^2\mathbb B^{*}$ on the eight-dimensional algebra, and the subspace carries no canonical scalar alternating form of its own.

## The Commutator as a Vector-Valued $2$-Form

For $X=iq'_te_t+\vec p$ and $Y=ir'_te_t+\vec q$ the two halves of the plain product are
$$
\tfrac12(XY+YX)=-(q'_tr'_t+\vec p\cdot\vec q)e_t+i(q'_t\vec q+r'_t\vec p),\qquad
\tfrac12(XY-YX)=\vec p\times\vec q .
$$
The symmetric half is Hermitian (real scalar, imaginary vector) and has scalar part $-H(X,Y)$; the alternating half is
$$
\alpha(X,Y)=\tfrac12[X,Y]=\vec p\times\vec q\in\mathfrak k,
$$
which is the antisymmetric plain product $X\wedge Y$ of *The Plain Bilinear Product*. Thus $\alpha:\Lambda^2\mathbb B_\Phi\to\mathfrak k$ is a vector-valued alternating bilinear form. It ignores the scalar coordinates, and on the vector carrier it is the cross product.

**The wedge and the identity.** The product of the two scalar terms vanishes and the mixed terms give
$$
X\wedge Y=(ie_t)\wedge\bigl(q'_t\vec q-r'_t\vec p\bigr)+\vec p\wedge\vec q,
$$
the decomposition $\Lambda^2\mathbb B_\Phi=(\ell\wedge\mathfrak k)\oplus\Lambda^2\mathfrak k$ of the exterior square. Hence
$$
\boxed{\;\alpha(X,Y)=*\bigl((X\wedge Y)_{\Lambda^2\mathfrak k}\bigr)\;}
$$
the commutator is exactly the Hodge star of the $\Lambda^2\mathfrak k$ summand, and it vanishes on the $\ell\wedge\mathfrak k$ summand: $\alpha$ factors through the projection $\Lambda^2\mathbb B_\Phi\to\Lambda^2\mathfrak k$.

**The $\ell\wedge\mathfrak k$ summand.** The component
$$
(X\wedge Y)_{\ell\wedge\mathfrak k}=(ie_t)\wedge\bigl(q'_t\vec q-r'_t\vec p\bigr)
=\sum_{k=x,y,z}(q'_tq_k-r'_tp_k)\,ie_t\wedge\vec e_k
$$
vanishes exactly when $q'_t\vec q=r'_t\vec p$. When at least one of $q'_t,r'_t$ is nonzero this is equivalent to $X$ and $Y$ being proportional; when $q'_t=r'_t=0$, that is when both elements lie in $\mathfrak k$, it vanishes automatically and no proportionality follows: $X=\vec e_x$ and $Y=\vec e_y$ are not proportional, the component is zero, and $\alpha(X,Y)=\vec e_z$ is nonzero.

**The translational and the rotational data.** The two summands separate the translational data $(q'_t,\vec p)$ of the bivector $X\wedge Y$ from its rotation data $\vec p\times\vec q$.

**The bracket on the subspace.** On the basis $ie_t,\vec e_x,\vec e_y,\vec e_z$ the antisymmetric plain product $\wedge$ is the table of *The Plain Bilinear Product* with $e_t$ replaced by $ie_t$:

| $\wedge$ | $ie_t$ | $\vec e_x$ | $\vec e_y$ | $\vec e_z$ |
|---|---|---|---|---|
| $ie_t$ | $0$ | $0$ | $0$ | $0$ |
| $\vec e_x$ | $0$ | $0$ | $\vec e_z$ | $-\vec e_y$ |
| $\vec e_y$ | $0$ | $-\vec e_z$ | $0$ | $\vec e_x$ |
| $\vec e_z$ | $0$ | $\vec e_y$ | $-\vec e_x$ | $0$ |

**Corollary (the subspace is $\mathfrak{so}(3)\oplus\mathbb R\cong\mathfrak u(2)$).** The line $\mathbb R(ie_t)$ is the centre; the derived subalgebra is the vector carrier $\mathfrak k$ under the cross product, which is $\mathfrak{so}(3)\cong\mathfrak{su}(2)$; the bracket is the direct sum of the zero bracket on $\ell$ and the cross product on $\mathfrak k$. The commutator $[\ ,\ ]=2\wedge$ has the doubled table, $[\vec e_x,\vec e_y]=2\vec e_z$, and gives the same Lie algebra: the scaling $X\mapsto 2X$ is an isomorphism from the commutator bracket to $\wedge$. With the commutator bracket the subspace is the Lie algebra $\mathfrak u(2)$ of $\mathrm{U}(2)$ (*The Hermitian Subspace and the Anti-Hermitian Subspace*).

## Limits

The article is linear algebra on the real four-dimensional subspace together with the alternating part of the plain product. No symplectic form is canonical on the subspace, and no phase space, Poisson bracket or dynamics is assumed. The two spaces $\Lambda^2\mathbb B_\Phi$ and $\Lambda^2\mathbb B_\Phi^{*}$ are distinct; the standard bilinear form identifies them on the complex carrier and is not used on the real subspace. The star of $\mathbb R^3$ is not the Hodge star of the complex carrier, and the $3+3$ block split is not the Hodge $\pm1$ eigenspace split. The canonical form $\omega_{*}$ is a form on the whole algebra, not on the subspace. The two-component statement is a proof from the signature of the Pfaffian, not a sampling count.

## Summary

The alternating forms and the exterior square of the anti-Hermitian subspace both have real dimension six; the exterior square splits as $\ell\wedge\mathfrak k\oplus\Lambda^2\mathfrak k$ with two three-dimensional summands, $\ell=\mathbb R(ie_t)$ and $\mathfrak k=\mathbb R^3$, and the Hodge star of $\mathbb R^3$ identifies $\Lambda^2\mathfrak k$ with $\mathfrak k$. The Pfaffian is a quadratic form of signature $(3,3)$ whose non-zero set has two connected components, the orbits of $\mathrm{GL}^{+}(4,\mathbb R)$, with stabiliser $\mathrm{Sp}(4,\mathbb R)$ of dimension $10$ and orbit dimension $6$; the algebra singles out no form on the subspace. The antisymmetric plain product is $\alpha(X,Y)=\tfrac12[X,Y]=\vec p\times\vec q$, the star of the $\Lambda^2\mathfrak k$ summand of $X\wedge Y$; the $\ell\wedge\mathfrak k$ summand $ie_t\wedge(q'_t\vec q-r'_t\vec p)$ vanishes if and only if $q'_t\vec q=r'_t\vec p$, which is proportionality only when at least one scalar coordinate is nonzero. On the whole algebra the canonical form is $\omega_{*}=\operatorname{Im}H=-\omega_i$, of rank $8$, with $\mathbb B_\Phi$ and $\mathbb B_\Psi$ as Lagrangian planes.

## Summary of Notation

| symbol | meaning |
|---|---|
| $\mathbb B_\Phi$ | the anti-Hermitian subspace, basis $ie_t,\vec e_x,\vec e_y,\vec e_z$ |
| $X=iq'_te_t+\vec p$ | a general element, $q'_t,p_k\in\mathbb R$ |
| $\ell,\mathfrak k$ | $\mathbb R(ie_t)$ and $\mathbb R^3$; $\mathbb B_\Phi=\ell\oplus\mathfrak k$ |
| $\Lambda^2\mathbb B_\Phi^{*}$, $\Lambda^2\mathbb B_\Phi$ | the alternating forms and the exterior square, real dimension $6$ each |
| $\operatorname{Pf}(\omega)$ | $\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy}$, $\operatorname{Pf}^2=\det$ |
| $*$ | the Hodge star of $\mathbb R^3$, $\Lambda^2\mathfrak k\to\mathfrak k$ |
| $\alpha(X,Y)=\tfrac12[X,Y]=\vec p\times\vec q$ | the vector-valued alternating part of the plain product |
| $H(\tilde Q_1,\tilde Q_2)=\langle\tilde Q_1,\tilde Q_2\rangle_{*}$ | the Hermitian form; on $\mathbb B_\Phi$ it is $q'_tr'_t+\vec p\cdot\vec q$ |
| $\omega_{*}=\operatorname{Im}H$, $\omega_i=\operatorname{Re}H(i\cdot,\cdot)$ | the canonical alternating form on $\mathbb B$ and its negative |

## Further Reading

- [The Hermitian Subspace and the Anti-Hermitian Subspace](the-hermitian-subspace-and-the-anti-hermitian-subspace.html). The subspace, its basis, its blocks and the closure under the commutator.
- [The Alternating Forms and the Exterior Square of the Biquaternion Carrier](the-alternating-forms-and-the-exterior-square-of-the-biquaternion-carrier.html). The complex carrier version: the forms, the Pfaffian, the Hodge star and the Klein quadric.
- [The Plain Bilinear Product](the-plain-bilinear-product.html). The product, the commutator and the bracket table on the whole algebra.
- [Comparison of the Four Products, Their Forms and Their Halves](comparison-of-the-four-products-their-forms-and-their-halves.html). The canonical forms $\omega_{*}$ and $\omega_{\natural*}$ on the whole algebra, rank $8$, and their Lagrangian planes.
- [The Symplectic Structure and the Exterior Square of the Material Sector](material-theory-symplectic-structure-and-exterior-square.html). The same subspace read as the material sector.
- [The Realification of the Biquaternion Carrier](the-realification-of-the-biquaternion-carrier.html). $\operatorname{Im}H=-\Omega$ of rank $8$ on the realification.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb{C}^{4}$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html). The complex exterior square and its Hodge splitting.
- [The Exterior Square and the Symplectic Form on $\mathbb{C}^{2}$](the-exterior-square-and-the-symplectic-form-on-c2.html). The one-dimensional spinor case.
