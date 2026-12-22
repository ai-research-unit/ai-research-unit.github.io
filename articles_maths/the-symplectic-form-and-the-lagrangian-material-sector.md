# __The Symplectic Form and the Lagrangian Material Sector__

## Introduction

When the material and informational sectors of an algebra with involution have equal dimension, $\dim A^{-}=\dim A^{+}=\tfrac12\dim A$, a symplectic form on $A$ can be chosen so that the material sector is a Lagrangian subspace. This article states the dimension hypothesis, constructs compatible symplectic forms from complex structures that exchange the sectors, describes the Lagrangian condition and the exterior-square decomposition, and records the biquaternion instance. The general congruence action is [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html); the biquaternion exterior square is [Material Theory: The Symplectic Structure and the Exterior Square](material-theory-symplectic-structure-and-exterior-square.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $A$ is a real algebra with involution $\sigma$, $A=A^{+}\oplus A^{-}$ is the eigenspace decomposition, and $H$ is a positive definite symmetric bilinear form on $A$ for which $\sigma$ is an isometry and the decomposition is $H$-orthogonal. Put
$$
\dim A^{+}=n_{+},\qquad \dim A^{-}=n_{-},\qquad \dim A=n_{+}+n_{-}.
$$
The **balanced hypothesis** is $n_{+}=n_{-}=n$, so $\dim A=2n$.

## Symplectic Forms and Compatibility

A **symplectic form** on $A$ is a non-degenerate alternating bilinear form $\omega:A\times A\to\mathbb R$.

**Compatible with $H$.** A symplectic form $\omega$ is compatible with $H$ if there is an $H$-orthogonal complex structure $J$ (that is, $J^{2}=-\mathrm{id}$, $H(Jx,Jy)=H(x,y)$) such that
$$
\omega(x,y)=H(Jx,y).
$$
Since $J$ is also $H$-skew-adjoint ($H(Jx,y)=-H(x,Jy)$), the form $\omega$ is alternating; since $J$ is invertible, $\omega$ is non-degenerate. Conversely, every compatible symplectic form determines $J$ by $H(Jx,y)=\omega(x,y)$.

**Exchange condition.** The material subspace $A^{-}$ is Lagrangian for $\omega$ exactly when
$$
\omega|_{A^{-}\times A^{-}}=0,\qquad \dim A^{-}=\tfrac12\dim A=n.
$$
For $\omega=\omega_J$ and the $H$-orthogonality of $A^{+},A^{-}$, the first condition holds when $J(A^{-})\subseteq A^{+}$, i.e. when $J$ **exchanges** the two sectors:
$$
J(A^{-})=A^{+},\qquad J(A^{+})=A^{-}.
$$
This is equivalent to $J$ anticommuting with $\sigma$: $J\sigma=-\sigma J$. Then $J^{2}$ preserves each sector and equals $-\mathrm{id}$, so $J$ restricts to complex structures $A^{+}\leftrightarrow A^{-}$. When such a $J$ exists, $\omega_J$ makes $A^{-}$ a Lagrangian subspace and $A^{+}$ a Lagrangian subspace as well.

**Existence of $J$.** The balanced hypothesis $n_{+}=n_{-}$ is necessary but not sufficient for a canonical $H$-orthogonal complex structure anticommuting with $\sigma$; such a $J$ is an extra choice, equivalent to an isomorphism $A^{-}\cong A^{+}$ identifying the $H$-metrics and the $\sigma$-actions. If the algebra has a central element $j$ with $j^{2}=-1$ and $\sigma(j)=-j$ (the central exchange of [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html)), then $J=L_j$ anticommutes with $\sigma$; when $L_j$ also preserves $H$ (as in the biquaternion algebra), $J$ is $H$-orthogonal and $\omega_j(x,y)=H(jx,y)$ is a compatible symplectic form with $A^{-}$ Lagrangian. In the biquaternion algebra $j=i$ gives $\omega_i$; this is the canonical choice when the central element is fixed. In the split-biquaternion algebra there is no central anti-fixed $j$ with $j^{2}=-1$ (the split unit has $j^{2}=+1$), and a compatible $J$ must be chosen by hand.

## Lagrangian Subspaces and the Exterior Square

A subspace $L\subseteq A$ is **isotropic** for $\omega$ if $\omega|_{L\times L}=0$, and **Lagrangian** if in addition $\dim L=n=\tfrac12\dim A$; equivalently $L=L^{\perp_\omega}$.

- $A^{-}$ is Lagrangian precisely under the balanced hypothesis and the exchange condition above.
- A Lagrangian subspace is maximal isotropic; every isotropic subspace extends to a Lagrangian one (after a choice of complement).
- The symplectic form identifies $A$ with $A^{*}$; under this identification a Lagrangian subspace $L$ has annihilator $L^{\circ}=L$.

The exterior square $\Lambda^{2}A$ decomposes under $A=A^{+}\oplus A^{-}$ as
$$
\Lambda^{2}A
=\Lambda^{2}A^{+}\ \oplus\ (A^{+}\wedge A^{-})\ \oplus\ \Lambda^{2}A^{-},
$$
with dimensions $\tfrac{n(n-1)}{2}$, $n^{2}$ and $\tfrac{n(n-1)}{2}$; the map $A^{+}\wedge A^{-}\to A^{+}\otimes A^{-}$ is an isomorphism, and the two extreme summands are the alternating parts of the two sectors. The symplectic form $\omega\in\Lambda^{2}A^{*}$ corresponds, via the $H$-identification $A\cong A^{*}$, to a bivector $\omega^{-1}\in\Lambda^{2}A$ of rank $2n$. Wedge product with $\omega$ defines the Lefschetz operator
$$
L_{\omega}:\Lambda^{k}A\longrightarrow\Lambda^{k+2}A,
$$
and, for $0\le k\le n$, the Lefschetz decomposition
$$
\Lambda^{k}A=L_{\omega}(\Lambda^{k-2}A)\oplus P^{k}A
$$
with primitive part $P^{k}A=\ker(\Lambda_{\omega})$, where $\Lambda_{\omega}$ is the contraction adjoint to $L_{\omega}$; in all degrees the decomposition is $\Lambda^{k}A=\bigoplus_{j\ge0}L_{\omega}^{j}P^{k-2j}A$. The Lagrangian $A^{-}$ gives a polarization of $A$; $\Lambda^{2}A^{-}$ is the alternating square of the Lagrangian and pairs with $\Lambda^{2}A^{+}$ via the symplectic pairing (the two extreme summands are dual under the symplectic volume form).

**Scalar versus vector-valued forms.** The algebra with involution does not by itself single out a scalar symplectic form: $\omega_J$ depends on the choice of $J$ (or of a central anti-fixed $j$). The product of the algebra does single out a vector-valued alternating form on $A^{-}$, the commutator $[x,y]=xy-yx\in A^{-}$, which is not a scalar symplectic form when $\dim A^{-}>3$. In the biquaternion algebra $[\tilde Q_1,\tilde Q_2]=2\vec q_1\times\vec q_2$ takes values in the vector carrier, and the exterior square decomposes into the vector and scalar parts as in [Material Theory: The Symplectic Structure and the Exterior Square](material-theory-symplectic-structure-and-exterior-square.html).

## The Biquaternion Instance

For $A=\mathbb B=\mathbb C\otimes\mathbb H$ with $A^{-}=\mathbb B_\Phi$, $A^{+}=\mathbb B_\Psi$, both dimensions are $4$. The central element $i$ satisfies $i^{2}=-1$ and $\sigma(i)=-i$ for the Hermitian involution, so $J=L_i$ is an $H$-orthogonal complex structure exchanging $\mathbb B_\Phi$ and $\mathbb B_\Psi$. The compatible symplectic form is
$$
\omega_i(\tilde Q_1,\tilde Q_2)=H(i\tilde Q_1,\tilde Q_2),\qquad H(\tilde Q)=|Q_t|^{2}+|Q_x|^{2}+|Q_y|^{2}+|Q_z|^{2},
$$
and $\mathbb B_\Phi$ is Lagrangian; by construction $\omega_i(\tilde Q_1,\tilde Q_2)=0$ for $\tilde Q_1,\tilde Q_2\in\mathbb B_\Phi$ because $i\tilde Q_1\in\mathbb B_\Psi$ is $H$-orthogonal to $\mathbb B_\Phi$. The exterior square decomposes as
$$
\Lambda^{2}\mathbb B=\Lambda^{2}\mathbb B_\Psi\oplus(\mathbb B_\Psi\wedge\mathbb B_\Phi)\oplus\Lambda^{2}\mathbb B_\Phi
$$
with dimensions $6+16+6=28$. The commutator is the vector-valued alternating product $[\tilde Q_1,\tilde Q_2]=2\vec q_1\times\vec q_2$, and the scalar symplectic form $\omega_i$ is a choice of polarization, not a canonical algebra product.

## Summary

Under the balanced hypothesis $\dim A^{+}=\dim A^{-}=n$, a compatible symplectic form $\omega_J(x,y)=H(Jx,y)$ is determined by an $H$-orthogonal complex structure $J$ anticommuting with $\sigma$. Such a $J$ makes $A^{-}$ and $A^{+}$ Lagrangian subspaces; it exists canonically when the algebra has a central anti-fixed $j$ with $j^{2}=-1$. The exterior square decomposes into $\Lambda^{2}A^{+}\oplus(A^{+}\otimes A^{-})\oplus\Lambda^{2}A^{-}$ with dimensions $\tfrac{n(n-1)}{2},n^{2},\tfrac{n(n-1)}{2}$, and carries the Lefschetz decomposition by the symplectic bivector. The biquaternion algebra is the model case $n=4$ with $J=L_i$; its scalar symplectic form is a choice, while the algebra product singles out the vector-valued commutator $2\vec q_1\times\vec q_2$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $n=\dim A^{-}=\dim A^{+}$ | balanced dimension |
| $\omega_J(x,y)=H(Jx,y)$ | compatible symplectic form |
| $J$ | $H$-orthogonal complex structure, $J\sigma=-\sigma J$ |
| $\Lambda^{2}A$ | exterior square |
| $L_{\omega}$ | Lefschetz operator |

## Further Reading

- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The central anti-fixed element.
- [Material Theory: The Symplectic Structure and the Exterior Square](material-theory-symplectic-structure-and-exterior-square.html). The biquaternion exterior square.
- [The Four Forms and Their Algebraic Norms](the-four-forms-and-their-algebraic-norms.html). The forms on the biquaternion algebra.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The group preserving $N$.
- [The Signature and the Orthogonal Decomposition](the-signature-and-the-orthogonal-decomposition.html). Orthogonal complements and hyperbolic pairs.
- [The Alternating Forms and the Exterior Square of the Anti-Hermitian Subspace](the-alternating-forms-and-the-exterior-square-of-the-anti-hermitian-subspace.html). The alternating forms, the exterior square and the commutator on $\mathbb B_\Phi$.
