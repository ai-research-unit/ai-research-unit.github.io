# __The Biquaternion Material Sector__

## Introduction

The biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with Hermitian conjugation is the principal instance of the material-sector theory. Its material sector $\mathbb B_\Phi$ has real dimension four; the algebra norm restricts to an indefinite quadratic form of signature $(3,1)$, and the discriminant restricts to a degenerate quadratic form whose zero set is a real line. All four strata are non-empty, all four potency classes occur, and the product of two material elements has components in both sectors. This article records the definitions, the forms, the strata and the products.

**Conventions.** Write $\tilde Q=Q_te_t+\vec Q$ with $Q_\mu\in\mathbb C$, $Q_\mu=q_\mu+iq'_\mu$, and $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$. The quaternion conjugation is $\tilde Q^{\natural}=Q_te_t-\vec Q$; the Hermitian conjugation is $\tilde Q^{*}=\bar Q_te_t-\overline{\vec Q}$. The algebra norm is
$$
N(\tilde Q)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$
and the scalar part is $\mathrm{Sc}(\tilde Q)=Q_t$. The material sector is the anti-Hermitian subspace
$$
\mathbb B_\Phi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=-\tilde Q\}=\{iq'_te_t+\vec q:q'_t\in\mathbb R,\ \vec q\in\mathbb R^3\},
$$
and the informational sector is the Hermitian subspace
$$
\mathbb B_\Psi=\{\tilde Q\in\mathbb B:\tilde Q^{*}=\tilde Q\}=\{q_te_t+i\vec q':q_t\in\mathbb R,\ \vec q'\in\mathbb R^3\}.
$$

## The Forms

On $\mathbb B_\Phi$ the four forms restrict as
$$
H(\tilde Q)=q'_t{}^2+|\vec q|^{2},\qquad
P(\tilde Q)=-H(\tilde Q),\qquad
N(\tilde Q)=-q'_t{}^2+|\vec q|^{2},\qquad
\mathrm{Kr}(\tilde Q)=q'_t{}^2-|\vec q|^{2}=-N(\tilde Q).
$$
Thus $N$ has signature $(3,1)$ (three positive spatial directions and one negative time direction), and the Krein form is its negative. The Krein form is the companion of $H$ under the fundamental symmetry ${}^{\natural}$, not under the sector involution ${}^{*}$; the construction is [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html).

## The Reduced Polynomial and the Discriminant

For $\tilde Q=iq'_te_t+\vec q\in\mathbb B_\Phi$,
$$
\mathrm{Sc}(\tilde Q)=iq'_t,\qquad N(\tilde Q)=-q'_t{}^2+|\vec q|^{2},
$$
so the reduced quadratic polynomial is
$$
p_{\tilde Q}(\eta)=\eta^{2}-2\mathrm{Sc}(\tilde Q)\eta+N(\tilde Q)
=\eta^{2}-2iq'_t\eta-q'_t{}^2+|\vec q|^{2}.
$$
Equivalently $\tilde Q^{2}-2iq'_t\tilde Q+N(\tilde Q)e_t=0$. The discriminant is
$$
\Delta(\tilde Q)=(2iq'_t)^{2}-4(-q'_t{}^2+|\vec q|^{2})
=-4q'_t{}^2+4q'_t{}^2-4|\vec q|^{2}
=-4|\vec q|^{2}.
$$
The square of $\tilde Q$ is
$$
\tilde Q^{2}=-H(\tilde Q)e_t+2iq'_t\vec q,\qquad H(\tilde Q)=q'_t{}^2+|\vec q|^{2},
$$
which has scalar part $-H(\tilde Q)$ and vector part $2iq'_t\vec q$; indeed $\tilde Q^{2}=-N(\tilde Q)e_t+2iq'_t\tilde Q$ and $N(\tilde Q^{2})=N(\tilde Q)^{2}$.

## The Four Strata

With $B^{2}=|\vec q|^{2}=-\Delta/4$, the four strata are:

| stratum | conditions | representative | potency |
| --- | --- | --- | --- |
| $\Sigma_{11}$ | $N\neq0$, $\vec q\neq0$ | $2ie_t+\vec e_x$ | apotent |
| $\Sigma_{10}$ | $N\neq0$, $\vec q=0$ | $ie_t$ | scaled unipotent |
| $\Sigma_{01}$ | $N=0$, $\vec q\neq0$ | $ie_t+\vec e_x$ | scaled idempotent |
| $\Sigma_{00}$ | $N=0$, $\vec q=0$ | $0$ | nilpotent |

Explicitly:
- $\Sigma_{11}$: $q'_t{}^2\neq|\vec q|^{2}$ and $\vec q\neq0$; the generic open stratum.
- $\Sigma_{10}$: $\vec q=0$ and $q'_t\neq0$; the punctured real line $\mathbb R\,ie_t\setminus\{0\}$.
- $\Sigma_{01}$: $q'_t{}^2=|\vec q|^{2}$ and $\vec q\neq0$; the light cone minus the origin.
- $\Sigma_{00}$: $q'_t=0$ and $\vec q=0$; the origin only.

The two cones are the null cone $N=0$ and the non-radial cone $\Delta=0=\mathbb R\,ie_t$. Their intersection is the origin. The detailed biquaternion potency computations are [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html); the general strata are [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html).

## Products and Squares

The product of two material elements $\tilde Q_1=iq'_{1t}e_t+\vec q_1$, $\tilde Q_2=iq'_{2t}e_t+\vec q_2$ is
$$
\tilde Q_1\tilde Q_2=(-q'_{1t}q'_{2t}-\vec q_1\cdot\vec q_2)e_t+\vec q_1\times\vec q_2+i(q'_{1t}\vec q_2+q'_{2t}\vec q_1).
$$
Its informational part is $(-q'_{1t}q'_{2t}-\vec q_1\cdot\vec q_2)e_t+i(q'_{1t}\vec q_2+q'_{2t}\vec q_1)\in\mathbb B_\Psi$, and its material part is the real vector $\vec q_1\times\vec q_2\in\mathbb B_\Phi$. Thus the product of two material elements has components in both sectors and is generally neither material nor informational; in particular $\mathbb B_\Phi$ is not a subalgebra. The full decomposition of products is [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html).

## No Idempotents and No Nilpotents

The material sector contains no non-zero idempotent, by the general corollary [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). It contains no non-zero square-zero element: if $\tilde Q^{2}=0$, then $N(\tilde Q)=0$ and $2iq'_t\vec q=0$, so either $q'_t=0$ and then $|\vec q|^{2}=0$ (giving $\tilde Q=0$), or $\vec q=0$ and then $N=-q'_t{}^2=0$ (again $\tilde Q=0$). Thus $\Sigma_{00}=\{0\}$.

The scaled idempotents of $\Sigma_{01}$ are not idempotents of $\mathbb B_\Phi$: for $\tilde Q\in\Sigma_{01}$ one has $Q_t=iq'_t\neq0$ and $e=\tilde Q/(2Q_t)$ is an idempotent of $\mathbb B$; when $q'_t\neq0$ the scalar $1/(2Q_t)=-i/(2q'_t)$ is not real, so $e\notin\mathbb B_\Phi$.

The statement is about idempotents belonging to $\mathbb B_\Phi$: an orthogonal decomposition *inside* the material sector does not exist. The ambient spectral resolution does exist and is borrowed: an anti-Hermitian element is $K=U(i\Theta)U^{*}=i\sum_j\theta_jP_j$ with $\theta_j\in\mathbb R$ and projectors $P_j\in\mathbb B_\Psi$ (see [The Spectral Theorem: the Anti-Hermitian Case and the Reality of the Spectrum](the-spectral-theorem-the-anti-hermitian-case-and-the-reality-of-the-spectrum.html)). The projectors are Hermitian elements of the other sector and the coefficients are purely imaginary, so the resolution carries no real probabilities.

## The Central Exchange

The central element $j=ie_t$ satisfies $j^{2}=-1$, $j^{*}=-j$, and $N(j)=-1$. Left multiplication $\tilde Q\mapsto j\tilde Q$ maps $\mathbb B_\Phi$ onto $\mathbb B_\Psi$:
$$
j(iq'_te_t+\vec q)=-q'_te_t+i\vec q.
$$
If $\tilde Q\in\mathbb B_\Phi$ and $\tilde Q_\Psi=j\tilde Q\in\mathbb B_\Psi$, then $N(\tilde Q_\Psi)=N(j)N(\tilde Q)=-N(\tilde Q)$ and $\Delta(\tilde Q_\Psi)=-\Delta(\tilde Q)$; the vanishing loci are preserved, so the strata correspond with their labels. The exchange is a real-linear isomorphism, not an algebra isomorphism. The details are [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html).

## Summary

For $\mathbb B$ with Hermitian conjugation, $A^{+}=\mathbb B_\Psi$ and $A^{-}=\mathbb B_\Phi$ are the Hermitian and anti-Hermitian subspaces of real dimension $4$ each. On $\mathbb B_\Phi$, $N=-q'_t{}^2+|\vec q|^{2}$ has signature $(3,1)$, $\Delta=-4|\vec q|^{2}$, and the four strata are $\Sigma_{11}$ generic, $\Sigma_{10}$ the punctured real line $\mathbb R\,ie_t$, $\Sigma_{01}$ the punctured light cone, and $\Sigma_{00}=\{0\}$. The product of two material elements has an informational and a material part; the material sector is not a subalgebra. There are no non-zero idempotents and no non-zero nilpotents in $\mathbb B_\Phi$. Left multiplication by $j=ie_t$ exchanges the two sectors, changes the signs of $N$ and $\Delta$, and preserves the stratum labels.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B$ | $\mathbb C\otimes_{\mathbb R}\mathbb H$ |
| $^{*}$ | Hermitian conjugation |
| ${}^{\natural}$ | quaternion conjugation |
| $\mathbb B_\Phi$ | material sector $\{iq'_te_t+\vec q\}$ |
| $\mathbb B_\Psi$ | informational sector $\{q_te_t+i\vec q'\}$ |
| $N$ | quaternion norm extended to $\mathbb B$ |
| $\Delta$ | reduced discriminant, $\Delta=-4|\vec q|^{2}$ on $\mathbb B_\Phi$ |

## Further Reading
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The complementary informational sector.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The complementary sector.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.

- [The Four Forms and Their Algebraic Norms](the-four-forms-and-their-algebraic-norms.html). The four forms on $\mathbb B$.
- [The Four Strata in the Biquaternion Algebra](material-theory-four-strata-of-regularity-and-radiality.html). The complete biquaternion strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The biquaternion potency classification.
- [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). Products of material elements.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The map $\tilde Q\mapsto i\tilde Q$.
