# __The Two Sectors of the Matrix Algebras__

## Introduction

The matrix algebras $M_n(\mathbb R)$ with the transpose and $M_n(\mathbb C)$ with the conjugate transpose are the principal matrix instances of the synthesis. Their informational sectors are the symmetric and Hermitian matrices, their material sectors are the skew-symmetric and skew-Hermitian matrices (the compact Lie algebras $\mathfrak{so}(n)$ and $\mathfrak{u}(n)$ as real vector spaces), the involution is an isometry of the trace form $N(X)=\operatorname{tr}(X^{2})$ and of the Hilbert–Schmidt form $H$, and the companion forms collapse to $\pm H$ on the two sectors. The real matrix algebra has no exchange because the sector dimensions differ; the complex matrix algebra has the central exchange $J(X)=iX$. This article records the two sectors, the forms and their inertias, the strata, the positive cone, the squaring map, the idempotents and the groups in both cases. The single-sector matrix account is [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html); the discriminant of a real matrix is [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html).

**Conventions.** $A=M_n(\mathbb R)$ with $\sigma(X)=X^{\mathsf T}$, or $A=M_n(\mathbb C)$ with $\sigma(X)=X^{*}$ (the conjugate transpose), regarded as a real algebra in the complex case. The involution is real-linear in both cases. The trace form is $N(X)=\operatorname{tr}(X^{2})$ (real-valued in the real case, complex-valued in the complex case); the positive definite form is $H(X,Y)=\operatorname{tr}(X^{\mathsf T}Y)$ in the real case and $H(X,Y)=\operatorname{Re}\operatorname{tr}(XY^{*})$ in the complex case. The cyclic functional is $\tau=\operatorname{tr}$ in the real case and $\tau=\operatorname{Re}\operatorname{tr}$ in the complex case.

## The Sectors and the Exchange

**Proposition (sectors).**
- For $A=M_n(\mathbb R)$: $A^{+}=\mathrm{Sym}_n(\mathbb R)$ of dimension $n(n+1)/2$ and $A^{-}=\mathfrak{so}(n)$ of dimension $n(n-1)/2$.
- For $A=M_n(\mathbb C)$ as a real algebra: $A^{+}=\mathrm{Herm}_n(\mathbb C)$ and $A^{-}=\{X:X^{*}=-X\}$ (the skew-Hermitian matrices), each of real dimension $n^{2}$.

*Proof.* The fixed and anti-fixed spaces of the transpose and the conjugate transpose are the symmetric/skew-symmetric and Hermitian/skew-Hermitian matrices; the dimensions are the standard ones. $\square$

**Proposition (exchange).** The real matrix algebra $M_n(\mathbb R)$ has no exchange for every $n\ge1$: for $n=1$, $A^{-}=\{0\}$; for $n\ge2$, $\dim A^{+}\ne\dim A^{-}$. The complex matrix algebra $M_n(\mathbb C)$ has the central exchange $J(X)=iX$, with $J^{2}=-\mathrm{id}$, $J\sigma=-\sigma J$, and the coordinate dictionary $X=S+K\mapsto JX=iS+iK$ with $iX$ Hermitian when $X$ is skew-Hermitian and skew-Hermitian when $X$ is Hermitian.

*Proof.* The dimension formula for the real case and the existence criterion of [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html); in the complex case $j=iI$ is central, $j^{2}=-I$, $\sigma(jI)=(-i)I=-jI$, and $(iX)^{*}=-iX^{*}$ exchanges the parities. $\square$

## The Forms and their Inertias

**Proposition (the involution is an isometry).** In both matrix algebras (N-iso) holds: $N(\sigma X)=N(X)$ in the real case and $N(\sigma X)=\overline{N(X)}$ in the complex case. Also (H-iso) and (H-compat) hold for the Hilbert–Schmidt form: $H(\sigma X,\sigma Y)=H(X,Y)$ and $H(XY,Z)=H(Y,\sigma(X)Z)$.

*Proof.* For the real case, $N(X^{\mathsf T})=\operatorname{tr}((X^{\mathsf T})^{2})=\operatorname{tr}((X^{2})^{\mathsf T})=\operatorname{tr}(X^{2})$; for the complex case, $N(X^{*})=\operatorname{tr}((X^{*})^{2})=\operatorname{tr}((X^{2})^{*})=\overline{\operatorname{tr}(X^{2})}$. The Hilbert–Schmidt identities are
$$
H(X^{\mathsf T},Y^{\mathsf T})=\operatorname{tr}(XY^{\mathsf T})=H(X,Y),\qquad
H(XY,Z)=\operatorname{tr}(Y^{\mathsf T}X^{\mathsf T}Z)=H(Y,X^{\mathsf T}Z),
$$
and in the complex case the same two identities hold with the conjugate transpose and with $\operatorname{Re}\operatorname{tr}$ in place of $\operatorname{tr}$. $\square$

**Proposition (inertias and orthogonality).** The sectors are orthogonal for $H$ and for $N$ (in the real case) and for $\operatorname{Re}N$ (in the complex case).
- $A=M_n(\mathbb R)$: $H=N$ on $A^{+}=\mathrm{Sym}_n$ (both equal $\operatorname{tr}(X^{\mathsf T}X)$) and $N=-H$ on $A^{-}=\mathfrak{so}(n)$ (since $X^{\mathsf T}=-X$ gives $\operatorname{tr}(X^{2})=-\operatorname{tr}(X^{\mathsf T}X)$). Inertias: $N^{+}$ is $(n(n+1)/2,0)$, $N^{-}$ is $(0,n(n-1)/2)$; the ambient inertia of $N=\operatorname{tr}(X^{2})$ is $(n(n+1)/2,n(n-1)/2)$.
- $A=M_n(\mathbb C)$: $N$ is positive real on the Hermitian sector ($N(X)=\operatorname{tr}(XX^{*})>0$ for $X\ne0$) and negative real on the skew-Hermitian sector ($N(X)=-\operatorname{tr}(XX^{*})<0$). Inertias: $N^{+}$ is $(n^{2},0)$, $N^{-}$ is $(0,n^{2})$; the real form $\operatorname{Re}N$ has inertia $(n^{2},n^{2})$.

*Proof.* On symmetric $X$ one has $X^{\mathsf T}=X$, hence $\operatorname{tr}(X^{2})=\operatorname{tr}(X^{\mathsf T}X)$ positive definite; on skew $X$ one has $X^{\mathsf T}=-X$, hence $\operatorname{tr}(X^{2})=-\operatorname{tr}(X^{\mathsf T}X)$ negative definite. In the complex case, on Hermitian $X$, $\operatorname{tr}(X^{2})=\operatorname{tr}(XX^{*})$, and on skew-Hermitian $X$, $\operatorname{tr}(X^{2})=-\operatorname{tr}(XX^{*})$; for $X=S+K$ decomposed into Hermitian and skew-Hermitian parts, $\operatorname{Re}\operatorname{tr}(X^{2})=\operatorname{tr}(S^{2})-\operatorname{tr}(KK^{*})$ because $\operatorname{Re}\operatorname{tr}(SK)=0$ (the trace of a product of a Hermitian and a skew-Hermitian matrix is purely imaginary). $\square$

**Proposition (the companion forms).** In both matrix algebras $\tau$ is cyclic and real-valued and $H(X,Y)=\tau(X\sigma(Y))$, so the collapse of [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html) holds:
$$
P^{+}=H^{+},\qquad P^{-}=-H^{-}.
$$
With $J_{0}=\sigma$ (the involution as a fundamental symmetry) the companion $\mathrm{Kr}$ also collapses: $\mathrm{Kr}(X,Y)=H(\sigma X,Y)$ equals $P(X,Y)$ on the whole algebra and equals $sH(X,Y)$ on the sector $A^{s}$.

*Proof.* $H(X,Y)=\tau(X\sigma(Y))$ is the identity checked above; the collapse is the proposition of the forms article; for $J_{0}=\sigma$, on a sector $A^{s}$ one has $H(\sigma X,Y)=\tau((\sigma X)(\sigma Y))=\tau(XY)$ because $(\sigma X)(\sigma Y)=s^{2}XY=XY$, and this equals $P(X,Y)=sH(X,Y)$ on $A^{s}$. $\square$

## The Reduced Polynomial and the Strata

For $n\ge2$ a general matrix has characteristic polynomial of degree $n$, which is quadratic only for $n=2$; the general matrix discriminant is the discriminant of the characteristic polynomial and radiality is the simplicity of the spectrum. For $n=2$:
- $X\in\mathfrak{so}(2)$: $X=\begin{pmatrix}0&a\\-a&0\end{pmatrix}$, $X^{2}=-a^{2}I$, reduced polynomial $\eta^{2}+a^{2}$, $\nu=a^{2}$, $N(X)=-2a^{2}$, $\Delta=-4a^{2}$; the nonzero elements are radial and regular, and the origin is neither.
- On $A^{-}=\mathfrak{so}(n)$ in general $N$ is negative definite, so $N(X)\ne0$ for $X\ne0$: every non-zero skew matrix is regular. Every real skew matrix is normal (commutes with its transpose), hence diagonalisable over $\mathbb C$ with purely imaginary eigenvalues in pairs $\pm i\lambda_k$. Thus $X\in A^{-}$ has a non-zero nilpotent only if $X=0$; and $\Delta=0$ occurs exactly when the characteristic polynomial has repeated roots, that is when two rotation angles coincide up to sign or one vanishes. For $n=2$ and $n=3$ the nonzero skew matrices have distinct roots (for $n=3$: $0,\pm i\lambda$ with $\lambda\ne0$), so no nonzero non-radial elements occur; for $n\ge4$ nonzero non-radial elements occur (for example equal rotation angles in two planes).

The material strata are therefore: the regular elements are the non-zero elements of $A^{-}$; the non-radial set is the zero matrix together with the skew matrices with repeated rotation angles. For the complex matrix algebra the analogous statements hold with the eigenvalues of the skew-Hermitian sector (purely imaginary, in conjugate pairs) and the Hermitian sector (real).

## The Cone, the Squaring Map and the Idempotents

**Positive cone.** In both matrix algebras $C_+$ is the cone of positive semidefinite matrices: positive semidefinite symmetric matrices in $M_n(\mathbb R)$, positive semidefinite Hermitian matrices in $M_n(\mathbb C)$. It is pointed because $\operatorname{tr}(XX^{*})=0$ implies $X=0$. For $n=2$ and $M_2(\mathbb C)$ it is the Lorentz cone of the biquaternion informational sector.

**Squaring map.** On $M_n(\mathbb R)$ with $X\in\mathfrak{so}(n)$, $S(X)=X^{2}=-X^{\mathsf T}X$ is negative semidefinite symmetric, and its image is contained in $-C_+$. The derivative is $dS_{X}(H)=XH+HX$ for $H\in\mathfrak{so}(n)$; the kernel is $\{H\in\mathfrak{so}(n):XH+HX=0\}$. On $M_n(\mathbb C)$ with $K$ skew-Hermitian, write $K=iH$ with $H$ Hermitian; then $K^{2}=-H^{2}$ is negative semidefinite Hermitian, and every negative semidefinite Hermitian matrix is of the form $-H^{2}$ with $H$ positive semidefinite Hermitian, so the image of the squaring map is exactly $-C_+$. The differential is $dS_{K}(L)=KL+LK$ for $L$ skew-Hermitian.

**Idempotents.** In both cases $A^{-}$ has no non-zero idempotent (an idempotent matrix is diagonalisable with eigenvalues $0,1$, so it is not skew-symmetric or skew-Hermitian unless it is $0$). The idempotents of $A^{+}$ are the orthogonal projections: symmetric idempotents in $M_n(\mathbb R)$ and Hermitian idempotents in $M_n(\mathbb C)$. There are no non-zero scaled idempotents with a real scalar; in the complex matrix algebra any $\lambda\in i\mathbb R\setminus\{0\}$ is anti-fixed central, and $\lambda e$ is skew-Hermitian and satisfies $(\lambda e)^{2}=\lambda(\lambda e)$.

**Groups.** Since the trace form $N(X)=\operatorname{tr}(X^{2})$ is not multiplicative for $n\ge2$, the multiplicativity hypothesis (N-mult) and hence the unit-norm congruence group $G_N$ of the present synthesis are not attached to this $N$; the group $U_\sigma$ is the orthogonal group $O(n)$ in the real case and the unitary group $U(n)$ in the complex case, acting by similarity on the matrices and preserving $H$, $\tau$, the spectrum, $P$ and $\mathrm{Kr}$. The classical congruence group of a matrix algebra is built from the determinant norm $\det$ of degree $n$, which is a quadratic form only for $n=2$; the $n=2$ cases are the split-quaternion and biquaternion instances.

## Summary

For $M_n(\mathbb R)$ with the transpose: sectors $\mathrm{Sym}_n$ and $\mathfrak{so}(n)$ of dimensions $n(n+1)/2$ and $n(n-1)/2$; no exchange; $N=\operatorname{tr}(X^{2})$ with inertias $(n(n+1)/2,0)$ and $(0,n(n-1)/2)$, ambient $(n(n+1)/2,n(n-1)/2)$; $P^{+}=H^{+}$ and $P^{-}=-H^{-}$; every non-zero skew matrix is regular, no non-zero nilpotent; $C_+$ is the positive semidefinite cone; $S(X)=X^{2}\in-C_+$; $U_\sigma=O(n)$. For $M_n(\mathbb C)$ with the conjugate transpose: sectors Hermitian and skew-Hermitian of real dimension $n^{2}$ each; central exchange $J(X)=iX$; $N$ complex with real restrictions of inertias $(n^{2},0)$ and $(0,n^{2})$, $\operatorname{Re}N$ of inertia $(n^{2},n^{2})$; $P=\pm H$ on the sectors; $C_+$ the positive semidefinite Hermitian cone, pointed; the squaring map has image $-C_+$; $U_\sigma=U(n)$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A^{+},A^{-}$ | symmetric/skew-symmetric or Hermitian/skew-Hermitian matrices |
| $N(X)=\operatorname{tr}(X^{2})$ | trace form (quadratic) |
| $H(X,Y)=\operatorname{tr}(X^{\mathsf T}Y)$ or $\operatorname{Re}\operatorname{tr}(XY^{*})$ | Hilbert–Schmidt form |
| $J(X)=iX$ | central exchange of $M_n(\mathbb C)$ |
| $-C_+$ | negative of the positive semidefinite cone |

## Further Reading

- [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html). The single-sector account of the real matrix algebra.
- [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). The matrix discriminant.
- [The Four Forms and Their Algebraic Norms over R](the-four-forms-and-their-algebraic-norms-over-r.html). The matrix forms and their inertias.
- [The Positive Cone of the Informational Sector](the-positive-cone-of-the-informational-sector.html). The positive semidefinite cone.
- [The Two Sectors of the Quaternion and Split-Quaternion Algebras](the-two-sectors-of-the-quaternion-and-split-quaternion-algebras.html). The low-dimensional instances.
- [The Biquaternion Sectors as an Instance of the Synthesis](the-biquaternion-sectors-as-an-instance-of-the-synthesis.html). The $n=2$ complex matrix instance.
