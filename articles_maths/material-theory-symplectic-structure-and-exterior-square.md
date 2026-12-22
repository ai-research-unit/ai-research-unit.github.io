# __The Symplectic Structure and the Exterior Square of the Material Sector__

## Introduction

The material slice is a real four-dimensional space, so its alternating forms and its exterior square are six-dimensional. The algebra does not single out a scalar symplectic form on it; what the plain product singles out is the vector-valued alternating part of the product, the commutator $[\tilde Q_1,\tilde Q_2]=2\vec q_1\times\vec q_2$, which takes values in the vector carrier $\mathfrak k$ and is the Hodge star of the $\Lambda^2\mathfrak k$ part of $\tilde Q_1\wedge \tilde Q_2$. This article fixes the alternating forms on the slice, the $3+3$ decomposition of the exterior square, the commutator as a vector-valued $2$-form, the nondegenerate forms and their Pfaffian, the exterior square of the complex carrier, the spinor case $\Lambda^2\mathbb C^2$, and the constant Poisson bracket that a choice of symplectic form provides.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the alternating forms and the exterior square of the carrier | [The Alternating Forms and the Exterior Square of the Biquaternion Carrier](the-alternating-forms-and-the-exterior-square-of-the-biquaternion-carrier.html) |
| the exterior square and the symplectic form on $\mathbb C^2$ | [The Exterior Square and the Symplectic Form on $\mathbb C^2$](the-exterior-square-and-the-symplectic-form-on-c2.html) |
| the exterior square, the splitting and the Klein quadric of $\mathbb C^4$ | [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb C^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html) |
| the antisymmetric part of the plain product | [The Lie Structure of the Antisymmetric Plain Product of the Quaternions](the-lie-structure-of-the-antisymmetric-plain-product-of-the-quaternions.html) |
| the continuous symplectic form and the Poisson bracket | [The Continuous Symplectic Form and the Poisson Bracket](the-continuous-symplectic-form-and-the-poisson-bracket.html) |

## Alternating Forms on the Real Slice

The material slice $\mathbb B_\Phi$ has the real basis $ie_t,\vec e_x,\vec e_y,\vec e_z$; write $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ with real coordinates $q'_{1t},\vec q_1$. The alternating forms on $\mathbb B_\Phi$ are $\Lambda^2\mathbb B_\Phi^*$, of real dimension $\binom{4}{2}=6$, with basis
$$
dq'_{1t}\wedge dp_x,\quad dq'_{1t}\wedge dp_y,\quad dq'_{1t}\wedge dp_z,\quad
dp_x\wedge dp_y,\quad dp_x\wedge dp_z,\quad dp_y\wedge dp_z .
$$
In the complex carrier with coordinates $Q_t,Q_x,Q_y,Q_z$ the same space is $\Lambda^2(\mathbb C^4)^*$, of complex dimension $6$, with $dQ_t$ corresponding to $i\,dq'_{1t}$ on the slice. Every alternating form has rank $0$, $2$ or $4$, and its Pfaffian is
$$
\operatorname{Pf}(\omega)=\omega_{tx}\omega_{yz}-\omega_{ty}\omega_{xz}+\omega_{tz}\omega_{xy},
\qquad
\operatorname{Pf}(\omega)^2=\det(\omega),
$$
with the ordering $(t,x,y,z)$; the form is nondegenerate exactly when $\operatorname{Pf}(\omega)\neq0$. The Pfaffian is a nondegenerate quadratic form on the six-dimensional space, and its zero locus in $\mathbb{CP}^5$ is the Klein quadric.

## The Exterior Square and the 3+3 Split

The exterior square is $\Lambda^2\mathbb B_\Phi$, of real dimension $6$. Let
$$
\ell=\mathbb R(ie_t),\qquad \mathfrak k=\mathbb R^3=\operatorname{span}_{\mathbb R}\{\vec e_x,\vec e_y,\vec e_z\},
$$
so that $\mathbb B_\Phi=\ell\oplus\mathfrak k$. Then
$$
\Lambda^2\mathbb B_\Phi
=\bigl(\ell\wedge\mathfrak k\bigr)\oplus\Lambda^2\mathfrak k,
$$
with both summands of real dimension $3$. The first is spanned by $ie_t\wedge\vec e_k$; the second by the three bivectors $\vec e_y\wedge\vec e_z$, $\vec e_z\wedge\vec e_x$, $\vec e_x\wedge\vec e_y$. Under the Hodge star of $\mathbb R^3$ the second summand is identified with $\mathfrak k$, with
$$
*(\vec e_y\wedge\vec e_z)=\vec e_x,\quad
*(\vec e_z\wedge\vec e_x)=\vec e_y,\quad
*(\vec e_x\wedge\vec e_y)=\vec e_z.
$$
On $\mathbb C^4$ the Hodge star on $\Lambda^2(\mathbb C^4)^*$ is an involution with a $3+3$ eigenspace decomposition $\Lambda^2_+\oplus\Lambda^2_-$; the real slice's decomposition above is the real form of the same dimension count.

## The Commutator as a Vector-Valued 2-Form

For $\tilde Q_1=iq'_{1t}e_t+\vec q_1$ and $\tilde Q_2=iq'_{2t}e_t+\vec q_2$ the two halves of the plain product are
$$
\frac12(\tilde Q_1\tilde Q_2+\tilde Q_2\tilde Q_1)=-(q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2)e_t+i(q'_{1t}\vec q_2+q'_{2t}\vec q_1),\qquad
\frac12(\tilde Q_1\tilde Q_2-\tilde Q_2\tilde Q_1)=\vec q_1\times\vec q_2 .
$$
The alternating part
$$
\alpha(\tilde Q_1,\tilde Q_2)=\tfrac12[\tilde Q_1,\tilde Q_2]=\vec q_1\times\vec q_2\in\mathfrak k\subseteq\mathbb R^3
$$
is a vector-valued alternating bilinear form, $\alpha:\Lambda^2\mathbb B_\Phi\to\mathfrak k$. It ignores the scalar coordinate $q'_{1t}$, and on the vector carrier it is the cross product. In terms of the exterior square, $\tilde Q_1\wedge \tilde Q_2=(ie_t)\wedge(q'_{1t}\vec q_2-q'_{2t}\vec q_1)+\vec q_1\wedge\vec q_2$ splits as $\ell\wedge\mathfrak k\oplus\Lambda^2\mathfrak k$, and
$$
\alpha(\tilde Q_1,\tilde Q_2)=*\bigl((\tilde Q_1\wedge \tilde Q_2)_{\Lambda^2\mathfrak k}\bigr),
$$
so the commutator is exactly the Hodge star of the $\Lambda^2\mathfrak k$ part of the wedge and vanishes on the $\ell\wedge\mathfrak k$ part. The scalar part of the plain product, $\mathrm{Sc}(\tilde Q_1\tilde Q_2)=-(q'_{1t}q'_{2t}+\vec q_1\cdot\vec q_2)$, is the symmetric form $-H(\tilde Q_1,\tilde Q_2)$ and carries no alternating part.

## The $\ell\wedge\mathfrak k$ Summand

The complementary summand $\ell\wedge\mathfrak k$ has the basis $ie_t\wedge\vec e_x$, $ie_t\wedge\vec e_y$, $ie_t\wedge\vec e_z$. Writing $\tilde Q_1\wedge \tilde Q_2$ as above, the $\ell\wedge\mathfrak k$ component is
$$
(\tilde Q_1\wedge \tilde Q_2)_{\ell\wedge\mathfrak k}=\sum_{k=x,y,z}(q'_{1t}q_k-q'_{2t}p_k)\,(ie_t\wedge\vec e_k),
$$
and it vanishes exactly when $q'_{1t}\vec q_2=q'_{2t}\vec q_1$, that is, when both elements lie in $\mathfrak k$ or the two elements are proportional. The two summands separate the translational data $(q'_{1t},\vec q_1)$ of a bivector $\tilde Q_1\wedge \tilde Q_2$ from its spatial rotation data $\vec q_1\times\vec q_2$.

## Symplectic Forms and Nondegeneracy

A symplectic form on the slice is a nondegenerate alternating form, i.e. an element of $\Lambda^2\mathbb B_\Phi^*$ with $\operatorname{Pf}\neq0$; the nondegenerate forms form the open complement of the Pfaffian quadric. The algebra does not single one out. An example in the coordinates $(q'_{1t},q_{1x},q_{1y},q_{1z})$ is
$$
\omega=dq'_{1t}\wedge dp_x+dp_y\wedge dp_z,\qquad \operatorname{Pf}(\omega)=1.
$$
Under the same convention on $\mathbb C^4$ the form $\omega=dQ_t\wedge dQ_x+dQ_y\wedge dQ_z$ is a complex symplectic form, with $\operatorname{Pf}=1$. A symplectic form on a four-dimensional space determines a Lagrangian splitting of $\mathbb B_\Phi$ into two real planes; the algebra's own bilinear product supplies not a scalar symplectic form but the vector-valued commutator $\alpha$ above. The two are different objects: $\omega$ is an element of $\Lambda^2\mathbb B_\Phi^*$ (six coefficients), $\alpha$ takes values in $\mathfrak k$ (three components).

## The Exterior Square of the Complex Carrier

On the complex carrier $\mathbb C^4$ the exterior square $\Lambda^2\mathbb C^4$ has dimension $6$, dual to $\Lambda^2(\mathbb C^4)^*$ via the standard bilinear form; the zero locus of the Pfaffian, $\operatorname{Pf}=0$ in $\mathbb{CP}^5$, is the Klein quadric, the Grassmannian of lines in $\mathbb{CP}^3$. The rank-two forms are the decomposable forms $\alpha\wedge\beta$ and correspond to the lines; the rank-four forms are the open complement. The $3+3$ Hodge splitting separates the self-dual and anti-self-dual alternating forms; in the real slice's notation these are the two three-dimensional summands of the exterior square and of its dual. The biquaternion carrier therefore carries two dual six-dimensional spaces, $\Lambda^2(\mathbb C^4)^*\cong\Lambda^2\mathbb C^4$ under the standard bilinear form, and the algebra's exterior square is the dual of its alternating forms.

## The Spinor Case $\Lambda^2\mathbb C^2$

For $\mathbb C^2$ the exterior square is one-dimensional, spanned by $e_1\wedge e_2$: for $U=U_1e_1+U_2e_2$ and $V=V_1e_1+V_2e_2$,
$$
U\wedge V=(U_1V_2-U_2V_1)e_1\wedge e_2 .
$$
Every linear operator $T$ acts on $\Lambda^2\mathbb C^2$ by $\det T$, and the unique alternating form up to scalar is $\omega_{2}(U,V)=U_1V_2-U_2V_1$, preserved by $\mathrm{SL}_2(\mathbb C)$. The congruence group of article 5 carries the determinant $N(\tilde Q)$; on the spinor factor $\mathbb C^2$ its action on the top exterior power is multiplication by $\det \tilde Q$, so the invariant symplectic form on $\mathbb C^2$ is preserved by the group with $\det \tilde Q=1$. Multiplication by $i$ changes the sign of the $2$-form, since $\omega_2(iU,iV)=-\omega_2(U,V)$.

## Constant Poisson Brackets

Given a symplectic form $\omega$ on the four-dimensional slice, its inverse is a constant bivector $\omega^{-1}\in\Lambda^2\mathbb B_\Phi$, and for smooth functions $f,g$ the Poisson bracket
$$
\{f,g\}=\omega^{-1}(df,dg)
$$
is a constant-coefficient first-order bracket. Like $\omega$ itself it is a choice, not an output of the algebra; the algebra supplies the commutator $\alpha$, not a Poisson bracket. The continuous symplectic form and the Poisson bracket on the full carrier are treated in [The Continuous Symplectic Form and the Poisson Bracket](the-continuous-symplectic-form-and-the-poisson-bracket.html); nothing in this article assumes a Hamiltonian or a physical phase space.

## Limits

The article is linear algebra on the four-dimensional slice plus the alternating part of the plain product. No symplectic form is claimed to be canonical on the slice, and no phase space, Poisson structure or dynamics is assumed. The two spaces $\Lambda^2\mathbb B_\Phi$ and $\Lambda^2\mathbb B_\Phi^*$ are distinct; the standard bilinear form identifies them in the complex carrier and is not used to identify them in the real slice. The Pfaffian quadric is quoted from the alternating-forms article.

## Summary

Alternating forms and the exterior square on the material slice both have dimension six and split as $\ell\wedge\mathfrak k\oplus\Lambda^2\mathfrak k$ with two three-dimensional summands. The alternating part of the plain product is $\frac12[\tilde Q_1,\tilde Q_2]=\vec q_1\times\vec q_2\in\mathfrak k$, which is the Hodge star of the $\Lambda^2\mathfrak k$ part of $\tilde Q_1\wedge \tilde Q_2$. Nondegenerate alternating forms are characterized by $\operatorname{Pf}\neq0$ and are a choice, not canonical; $\omega=dq'_{1t}\wedge dp_x+dp_y\wedge dp_z$ is an example. On $\mathbb C^4$ the exterior square has the $3+3$ Hodge splitting and the Klein quadric $\operatorname{Pf}=0$; on $\mathbb C^2$ it is one-dimensional and the alternating form is the determinant, preserved by $\mathrm{SL}_2(\mathbb C)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Lambda^2\mathbb B_\Phi$ | the exterior square, real dimension $6$ |
| $\ell$ | $\mathbb R(ie_t)$ |
| $\mathfrak k$ | the vector carrier $\mathbb R^3$ |
| $\alpha(\tilde Q_1,\tilde Q_2)=\frac12[\tilde Q_1,\tilde Q_2]$ | the vector-valued alternating part of the plain product |
| $\operatorname{Pf}(\omega)$ | the Pfaffian, $\operatorname{Pf}^2=\det$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [The Alternating Forms and the Exterior Square of the Biquaternion Carrier](the-alternating-forms-and-the-exterior-square-of-the-biquaternion-carrier.html). The forms, the Pfaffian, the Hodge star and the Klein quadric.
- [The Exterior Square, the Splitting and the Klein Quadric of $\mathbb C^4$](the-exterior-square-the-splitting-and-the-klein-quadric-of-c4.html). The complex exterior square.
- [The Exterior Square and the Symplectic Form on $\mathbb C^2$](the-exterior-square-and-the-symplectic-form-on-c2.html). The one-dimensional spinor case.
- [The Lie Structure of the Antisymmetric Plain Product of the Quaternions](the-lie-structure-of-the-antisymmetric-plain-product-of-the-quaternions.html). The commutator in the algebra.
- [The Alternating Forms and the Exterior Square of the Anti-Hermitian Subspace](the-alternating-forms-and-the-exterior-square-of-the-anti-hermitian-subspace.html). The same material in the Algebra subcategory.
