# __The Biquaternion Material Sector__

## Introduction

The biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$ with Hermitian conjugation is the principal instance of the material-sector theory. Its material sector $\mathbb B_\Phi$ has real dimension four; the algebra norm restricts to an indefinite quadratic form of signature $(3,1)$, and the discriminant restricts to a degenerate quadratic form whose zero set is a real line. All four strata are non-empty, all four potency classes occur, and the product of two material elements has components in both sectors. This article records the definitions, the forms, the strata and the products.

**Conventions.** Write $X=Q_te_t+\vec Q$ with $Q_\mu\in\mathbb C$, $Q_\mu=q_\mu+iq'_\mu$, and $\vec Q=Q_xe_x+Q_ye_y+Q_ze_z$. The quaternion conjugation is $X^{\natural}=Q_te_t-\vec Q$; the Hermitian conjugation is $X^{*}=\bar Q_te_t-\overline{\vec Q}$. The algebra norm is
$$
N(X)=Q_t^{2}+Q_x^{2}+Q_y^{2}+Q_z^{2},
$$
and the scalar part is $\mathrm{Sc}(X)=Q_t$. The material sector is the anti-Hermitian subspace
$$
\mathbb B_\Phi=\{X\in\mathbb B:X^{*}=-X\}=\{ip_0e_t+\vec p:p_0\in\mathbb R,\ \vec p\in\mathbb R^3\},
$$
and the informational sector is the Hermitian subspace
$$
\mathbb B_\Psi=\{X\in\mathbb B:X^{*}=X\}=\{te_t+i\vec s:t\in\mathbb R,\ \vec s\in\mathbb R^3\}.
$$

## The Forms

On $\mathbb B_\Phi$ the four forms restrict as
$$
H(X)=p_0^{2}+|\vec p|^{2},\qquad
P(X)=-H(X),\qquad
N(X)=-p_0^{2}+|\vec p|^{2},\qquad
\mathrm{Kr}(X)=p_0^{2}-|\vec p|^{2}=-N(X).
$$
Thus $N$ has signature $(3,1)$ (three positive spatial directions and one negative time direction), and the Krein form is its negative. The Krein form is the companion of $H$ under the fundamental symmetry ${}^{\natural}$, not under the sector involution ${}^{*}$; the construction is [The Krein Form and the Fundamental Symmetry](the-krein-form-and-the-fundamental-symmetry.html).

## The Reduced Polynomial and the Discriminant

For $X=ip_0e_t+\vec p\in\mathbb B_\Phi$,
$$
\mathrm{Sc}(X)=ip_0,\qquad N(X)=-p_0^{2}+|\vec p|^{2},
$$
so the reduced quadratic polynomial is
$$
p_X(\eta)=\eta^{2}-2\mathrm{Sc}(X)\eta+N(X)
=\eta^{2}-2ip_0\eta-p_0^{2}+|\vec p|^{2}.
$$
Equivalently $X^{2}-2ip_0X+N(X)e_t=0$. The discriminant is
$$
\Delta(X)=(2ip_0)^{2}-4(-p_0^{2}+|\vec p|^{2})
=-4p_0^{2}+4p_0^{2}-4|\vec p|^{2}
=-4|\vec p|^{2}.
$$
The square of $X$ is
$$
X^{2}=-H(X)e_t+2ip_0\vec p,\qquad H(X)=p_0^{2}+|\vec p|^{2},
$$
which has scalar part $-H(X)$ and vector part $2ip_0\vec p$; indeed $X^{2}=-N(X)e_t+2ip_0X$ and $N(X^{2})=N(X)^{2}$.

## The Four Strata

With $B^{2}=|\vec p|^{2}=-\Delta/4$, the four strata are:

| stratum | conditions | representative | potency |
| --- | --- | --- | --- |
| $\Sigma_{11}$ | $N\neq0$, $\vec p\neq0$ | $2ie_t+e_x$ | apotent |
| $\Sigma_{10}$ | $N\neq0$, $\vec p=0$ | $ie_t$ | scaled unipotent |
| $\Sigma_{01}$ | $N=0$, $\vec p\neq0$ | $ie_t+e_x$ | scaled idempotent |
| $\Sigma_{00}$ | $N=0$, $\vec p=0$ | $0$ | nilpotent |

Explicitly:
- $\Sigma_{11}$: $p_0^{2}\neq|\vec p|^{2}$ and $\vec p\neq0$; the generic open stratum.
- $\Sigma_{10}$: $\vec p=0$ and $p_0\neq0$; the punctured real line $\mathbb R\,ie_t\setminus\{0\}$.
- $\Sigma_{01}$: $p_0^{2}=|\vec p|^{2}$ and $\vec p\neq0$; the light cone minus the origin.
- $\Sigma_{00}$: $p_0=0$ and $\vec p=0$; the origin only.

The two cones are the null cone $N=0$ and the non-radial cone $\Delta=0=\mathbb R\,ie_t$. Their intersection is the origin. The detailed biquaternion potency computations are [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html); the general strata are [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html).

## Products and Squares

The product of two material elements $X=ip_0e_t+\vec p$, $Y=iq_0e_t+\vec q$ is
$$
XY=(-p_0q_0-\vec p\cdot\vec q)e_t+\vec p\times\vec q+i(p_0\vec q+q_0\vec p).
$$
Its informational part is $(-p_0q_0-\vec p\cdot\vec q)e_t+i(p_0\vec q+q_0\vec p)\in\mathbb B_\Psi$, and its material part is the real vector $\vec p\times\vec q\in\mathbb B_\Phi$. Thus the product of two material elements has components in both sectors and is generally neither material nor informational; in particular $\mathbb B_\Phi$ is not a subalgebra. The full decomposition of products is [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html).

## No Idempotents and No Nilpotents

The material sector contains no non-zero idempotent, by the general corollary [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). It contains no non-zero square-zero element: if $X^{2}=0$, then $N(X)=0$ and $2ip_0\vec p=0$, so either $p_0=0$ and then $|\vec p|^{2}=0$ (giving $X=0$), or $\vec p=0$ and then $N=-p_0^{2}=0$ (again $X=0$). Thus $\Sigma_{00}=\{0\}$.

The scaled idempotents of $\Sigma_{01}$ are not idempotents of $\mathbb B_\Phi$: for $X\in\Sigma_{01}$ one has $Q_t=ip_0\neq0$ and $e=X/(2Q_t)$ is an idempotent of $\mathbb B$; when $p_0\neq0$ the scalar $1/(2Q_t)=-i/(2p_0)$ is not real, so $e\notin\mathbb B_\Phi$.

## The Central Exchange

The central element $j=ie_t$ satisfies $j^{2}=-1$, $j^{*}=-j$, and $N(j)=-1$. Left multiplication $X\mapsto jX$ maps $\mathbb B_\Phi$ onto $\mathbb B_\Psi$:
$$
j(ip_0e_t+\vec p)=-p_0e_t+i\vec p.
$$
If $X\in\mathbb B_\Phi$ and $Y=jX\in\mathbb B_\Psi$, then $N(Y)=N(j)N(X)=-N(X)$ and $\Delta(Y)=-\Delta(X)$; the vanishing loci are preserved, so the strata correspond with their labels. The exchange is a real-linear isomorphism, not an algebra isomorphism. The details are [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html).

## Summary

For $\mathbb B$ with Hermitian conjugation, $A^{+}=\mathbb B_\Psi$ and $A^{-}=\mathbb B_\Phi$ are the Hermitian and anti-Hermitian subspaces of real dimension $4$ each. On $\mathbb B_\Phi$, $N=-p_0^{2}+|\vec p|^{2}$ has signature $(3,1)$, $\Delta=-4|\vec p|^{2}$, and the four strata are $\Sigma_{11}$ generic, $\Sigma_{10}$ the punctured real line $\mathbb R\,ie_t$, $\Sigma_{01}$ the punctured light cone, and $\Sigma_{00}=\{0\}$. The product of two material elements has an informational and a material part; the material sector is not a subalgebra. There are no non-zero idempotents and no non-zero nilpotents in $\mathbb B_\Phi$. Left multiplication by $j=ie_t$ exchanges the two sectors, changes the signs of $N$ and $\Delta$, and preserves the stratum labels.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathbb B$ | $\mathbb C\otimes_{\mathbb R}\mathbb H$ |
| $^{*}$ | Hermitian conjugation |
| ${}^{\natural}$ | quaternion conjugation |
| $\mathbb B_\Phi$ | material sector $\{ip_0e_t+\vec p\}$ |
| $\mathbb B_\Psi$ | informational sector $\{te_t+i\vec s\}$ |
| $N$ | quaternion norm extended to $\mathbb B$ |
| $\Delta$ | reduced discriminant, $\Delta=-4|\vec p|^{2}$ on $\mathbb B_\Phi$ |

## Further Reading

- [The Four Forms and Their Algebraic Norms](the-four-forms-and-their-algebraic-norms.html). The four forms on $\mathbb B$.
- [The Four Strata in the Biquaternion Algebra](material-theory-four-strata-of-regularity-and-radiality.html). The complete biquaternion strata.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The biquaternion potency classification.
- [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). Products of material elements.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The map $X\mapsto iX$.
