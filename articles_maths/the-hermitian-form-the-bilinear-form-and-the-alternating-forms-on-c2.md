# __The Hermitian Form, the Bilinear Form and the Alternating Forms on $\mathbb{C}^{2}$__

## Introduction

This article treats the three canonical forms on $\mathbb C^{2}$: the Hermitian form $H$, the complex bilinear form $B$, and the alternating forms. It records its Gram matrices, the identity $\Lambda^{2}(\mathbb C^{2})^{\ast}=(\Lambda^{2})^{\ast}$ one-dimensional, the area form $\omega=dQ_{1}\wedge dQ_{2}$ and the Pfaffian, the Hodge star, the isotropic cone of $B$, and the behaviour under $J$. The space is *The Complex Two-Dimensional Space*; the subgroups preserving the forms are *The Classical Groups of $\mathbb{C}^{2}$*; the general theory is *Hermitian Forms*, *Bilinear Forms* and *Exterior Algebra*.

**On $\mathbb C^{2}$ the Hermitian form $H$ and the bilinear form $B$ both have identity Gram matrices; the space $\Lambda^{2}(\mathbb C^{2})^{\ast}$ of alternating $2$-forms is one-dimensional, spanned by $\omega$, and the Pfaffian of an alternating form is its single coefficient. The isotropic cone of $B$ is a pair of complex lines.**

## The Hermitian and Bilinear Forms

**Both forms have standard matrix $I_{2}$; the Hermitian form is sesquilinear and the bilinear form is symmetric.**

**Definition.** For $U=(U_{1},U_{2})$ and $V=(V_{1},V_{2})$ in $\mathbb C^{2}$,
$$
H(U,V)=\sum_{j=1}^{2}U_{j}\bar V_{j},\qquad B(U,V)=\sum_{j=1}^{2}U_{j}V_{j}.
$$
Their Gram matrices in the standard basis are both $I_{2}$.

**Proposition (properties).** $H$ is $\mathbb C$-linear in the first argument and conjugate-linear in the second, Hermitian ($H(V,U)=\overline{H(U,V)}$), and positive definite ($H(U,U)=\lVert U\rVert^{2}>0$ for $U\neq0$). $B$ is symmetric and bilinear over $\mathbb C$, nondegenerate, and satisfies $B(U,U)=\sum U_{j}^{2}$. The two forms are related by $H(U,V)=B(U,\bar V)$, where the bar is coordinatewise conjugation.

*Proof.* All the assertions for $H$ are immediate from the definition and the properties of the complex modulus: $H(U,U)=U\bar U\ge0$ with equality iff $U=0$; symmetry up to conjugation is the identity $\overline{U_{j}\bar V_{j}}=V_{j}\bar U_{j}$. For $B$, symmetry and bilinearity are clear, and nondegeneracy follows from the identity matrix. The relation $H(U,V)=\sum U_{j}\bar V_{j}=B(U,\tau V)$ holds by definition.

**Proposition (isotropic lines of $B$).** The **isotropic cone** of $B$ is
$$
\{Q\in\mathbb C^{2}:Q_{1}^{2}+Q_{2}^{2}=0\}=\mathbb C(1,i)\cup\mathbb C(1,-i),
$$
the union of two distinct complex lines.

*Proof.* $Q_{1}^{2}+Q_{2}^{2}=(Q_{1}+iQ_{2})(Q_{1}-iQ_{2})$, so the zero set is the union of the two lines $Q_{1}=\mp iQ_{2}$.

## The Alternating Forms and the Pfaffian

**The space $\Lambda^{2}(\mathbb C^{2})^{\ast}$ is one-dimensional; every alternating $2$-form is a scalar multiple of the area form.**

**Definition.** A $2$-form $\alpha$ on $\mathbb C^{2}$ is **alternating** when $\alpha(U,U)=0$ for all $U$; equivalently $\alpha(U,V)=-\alpha(V,U)$. The **area form** is
$$
\omega=dQ_{1}\wedge dQ_{2},\qquad \omega(U,V)=U_{1}V_{2}-U_{2}V_{1}.
$$

**Theorem.** $\Lambda^{2}(\mathbb C^{2})^{\ast}=\mathbb C\,\omega$, so every alternating $2$-form is $c\,\omega$ for a unique $c\in\mathbb C$. The **Pfaffian** $\operatorname{Pf}(\alpha)=c$ satisfies
$$
\operatorname{Pf}(\alpha)=\alpha(e_{1},e_{2}),\qquad \operatorname{Pf}(\alpha)^{2}=\det(\alpha_{ij}),
$$
where $\alpha_{ij}=\alpha(e_{i},e_{j})$ is the skew-symmetric matrix of $\alpha$. The Hodge star computed from $H$ preserves the line $\Lambda^{2}$ and acts there by $\pm1$.

*Proof.* An alternating bilinear form on a two-dimensional space is determined by its value on the single pair $(e_{1},e_{2})$; hence $\dim\Lambda^{2}(\mathbb C^{2})^{\ast}=1$ and $\omega$ spans it. The Pfaffian identity is the $2\times2$ case of $\det A=\operatorname{Pf}(A)^{2}$ for skew-symmetric matrices. The Hodge star on a two-dimensional Hermitian space acts on $\Lambda^{2}$ by the scalar $\sqrt{\det G}=1$.

## Behaviour Under $J$

**Both the Hermitian and the alternating forms are invariant under $J$ in the appropriate sense; the bilinear form changes sign.**

**Proposition.** $H(JU,JV)=H(U,V)$; $\omega(JU,JV)=-\omega(U,V)$ and $B(JU,JV)=-B(U,V)$. On the real coordinates induced by $J$, the form $\omega$ is the Euclidean area form and $B$ is the complexification of the Euclidean quadratic form.

*Proof.* $H(iU,iV)=\sum iU_{j}(-i)\bar V_{j}=H(U,V)$; $\omega(iU,iV)=i^{2}\omega(U,V)=-\omega(U,V)$; $B(iU,iV)=i^{2}B(U,V)=-B(U,V)$.

## Summary

- $H(U,V)=\sum U_{j}\bar V_{j}$ and $B(U,V)=\sum U_{j}V_{j}$ have Gram matrices $I_{2}$; $H$ is positive definite Hermitian and $B$ is nondegenerate symmetric.
- The isotropic cone of $B$ is the union of the two complex lines $\mathbb C(1,i)$ and $\mathbb C(1,-i)$.
- $\Lambda^{2}(\mathbb C^{2})^{\ast}=\mathbb C\omega$ is one-dimensional, with $\operatorname{Pf}(c\omega)=c$ and $\operatorname{Pf}(\alpha)^{2}=\det(\alpha_{ij})$; the Hodge star is the identity on $\Lambda^{2}$.
- $H$ is invariant under $J$, while $\omega$ and $B$ change sign.

## Further Reading

- [The Complex Two-Dimensional Space](the-complex-two-dimensional-space.html), for the space.
- [The Dual of $\mathbb{C}^{2}$ and the Sesquilinear Pairing](the-dual-of-c2-and-the-sesquilinear-pairing.html), for the dual forms.
- [The Exterior Square and the Symplectic Form on $\mathbb{C}^{2}$](the-exterior-square-and-the-symplectic-form-on-c2.html), for the exterior algebra.
- *Hermitian Forms* and *Bilinear Forms*, for the general theory.
