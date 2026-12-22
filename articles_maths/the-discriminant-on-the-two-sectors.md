# __The Discriminant on the Two Sectors__

## Introduction

For a degree-two element $x$ the discriminant is $\Delta(x)=\tau(x)^{2}-4\nu(x)$; its vanishing is the non-radial condition of Material Theory. This article compares the non-radial set on the two sectors, computes the effect of a central exchange, relates the discriminant to regularity in the real case, and records the double-root loci of the biquaternion and low-dimensional instances. The single-sector theory is [The Discriminant and the Non-Radial Cone](the-discriminant-and-the-non-radial-cone.html); the strata are [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html); the matrix generalisation is [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html) and [The Element: Rank, Trace, Determinant, Characteristic Polynomial over R](the-element-rank-trace-determinant-characteristic-polynomial-over-r.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is positive definite. The reduced polynomial of a degree-two element is $\eta^{2}-\tau(x)\eta+\nu(x)$ and $\Delta(x)=\tau(x)^{2}-4\nu(x)$. The non-radial set of the sector $A^{s}$ is
$$
\mathcal D^{s}=\{x\in A^{s}:\Delta(x)=0\},\qquad s=+1,-1.
$$

## The Discriminant and the Real Case

**Proposition (real coefficients).** Assume the reduced coefficients of a degree-two element $x\in A$ are real scalars, hence fixed by $\sigma$. If $x\in A^{-}$ then
$$
\tau(x)=0,\qquad \Delta(x)=-4\nu(x).
$$
If in addition $\nu(x)=N(x)$ on $A^{-}$, then
$$
\Delta(x)=-4N(x),
$$
and the non-radial set of the material sector coincides with its null cone:
$$
\mathcal D^{-}=\{x\in A^{-}:N(x)=0\}.
$$
On such a material sector the two mixed strata $\Sigma^{-}_{10}$ and $\Sigma^{-}_{01}$ are empty.

*Proof.* The vanishing of $\tau$ on degree-two elements of $A^{-}$ is [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). Substituting $\tau(x)=0$ gives $\Delta(x)=-4\nu(x)$; if $\nu=N$ then $\Delta=-4N$. The four strata are defined by $N\ne0$ or $N=0$ and $\Delta\ne0$ or $\Delta=0$; when $\Delta=-4N$ the two conditions are equivalent, so only $\Sigma^{-}_{11}$ (regular and radial) and $\Sigma^{-}_{00}$ (non-regular and non-radial) can be non-empty. $\square$

The proposition is the explanation of the sparse strata of the quaternion and split-quaternion algebras on their material sectors: in both, the reduced polynomial is quadratic with real coefficients and $\nu$ is the norm, so $\Delta=\pm4N$ and the strata collapse to two. In the complexified biquaternion instance the coefficient $\tau$ is non-zero on a part of $\mathbb B_\Phi$, the relation $\Delta=-4N$ fails, and all four strata can be non-empty. On the informational sector $A^{+}$ no relation between $\Delta$ and $N$ holds in general even with real coefficients: $\tau$ need not vanish there.

## The Action of the Exchange

**Proposition (central exchange).** Let $j\in Z(A)$ with $j^{2}=-1$, $\sigma(j)=-j$, and let $J=L_j$ be the central exchange. For a degree-two element $x$ with central coefficients,
$$
\Delta(Jx)=-\Delta(x).
$$
Hence $J$ maps $\mathcal D^{-}$ bijectively onto $\mathcal D^{+}$ and $\mathcal D^{+}$ onto $\mathcal D^{-}$; the non-radial sets of the two sectors are exchanged.

*Proof.* The reduced polynomial of $Jx$ is $\eta^{2}-j\tau(x)\eta-\nu(x)$. Hence
$$
\Delta(Jx)=(j\tau(x))^{2}-4(-\nu(x))=j^{2}\tau(x)^{2}+4\nu(x)=-\tau(x)^{2}+4\nu(x)=-\Delta(x).
$$
Since $J$ is a bijection exchanging the sectors, the zero sets are exchanged. $\square$

**A general exchange.** For a linear exchange that is not multiplicative there is no such calculation: the discriminant is defined from the reduced polynomial, and a general linear map does not carry the reduced polynomial to the reduced polynomial of the image. A linear exchange is a nonsingular map of $A$ and maps the set $\mathcal D$ of the whole algebra onto itself, but it need not map the non-radial set of one sector into that of the other unless it respects the algebra structure or the polynomial data. The statement for the central exchange is special only in the sense that the exchange is then an algebra-compatible map (left multiplication by a central unit), which is enough to transform the minimal relation.

## The Strata on the Two Sectors

On each sector define the four strata by the two predicates:
$$
\Sigma^{s}_{11}=\{x\in A^{s}:N(x)\ne0,\ \Delta(x)\ne0\},\quad
\Sigma^{s}_{10}=\{x\in A^{s}:N(x)\ne0,\ \Delta(x)=0\},
$$
$$
\Sigma^{s}_{01}=\{x\in A^{s}:N(x)=0,\ \Delta(x)\ne0\},\quad
\Sigma^{s}_{00}=\{x\in A^{s}:N(x)=0,\ \Delta(x)=0\}.
$$
The material strata $\Sigma^{-}_{ij}$ are those of [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html); the informational strata $\Sigma^{+}_{ij}$ are defined by the same formulas with $A^{+}$ in place of $A^{-}$. The two families need not have the same non-emptiness pattern. In the real quadratic algebras with $\nu=N$ on $A^{-}$ the material family collapses to $\Sigma^{-}_{11}$ and $\Sigma^{-}_{00}$; on the informational sector the coefficient $\tau$ can be non-zero, so the discriminant need not be proportional to the norm and the mixed strata can be non-empty. In the biquaternion instance the material sector $\mathbb B_\Phi$ has all four strata non-empty; on the informational sector $\mathbb B_\Psi$, $\Delta(\tilde Q)=4|\vec q'|^{2}$ is non-negative and vanishes on the scalar line, while $N(\tilde Q)=q_t^{2}-|\vec q'|^{2}$ vanishes on the light cone, so the strata $\Sigma^{+}_{10}$ and $\Sigma^{+}_{01}$ are non-empty too (the scalar line and the light cone away from the axis are distinct subsets).

## The Double-Root Loci and the Instances

**Definition.** The **double-root locus** of the sector $A^{s}$ is $\mathcal D^{s}=\{\Delta=0\}$. It is the set of elements whose reduced polynomial has a repeated root (or is a square); for a degree-two element with two distinct roots the element is radial.

**Quaternions.** $A^{-}=\operatorname{Im}\mathbb H$: $\tau=0$, $\nu=|x|^{2}=N$, $\Delta=-4|x|^{2}$; $\mathcal D^{-}=\{0\}$ only (since $N$ is positive definite). On $A^{+}=\mathbb R$, every element is scalar and the reduced polynomial is linear, so the degree-two discriminant does not apply.

**Split quaternions.** $A^{-}=\mathfrak{sl}_2(\mathbb R)$: $\tau=0$, $\nu=N=\det$, $\Delta=-4\det$; $\mathcal D^{-}$ is the nilpotent cone $\{X:\det X=0\}$, which contains the non-zero square-zero matrices.

**Matrices.** For $A=M_n(\mathbb R)$ with the transpose, the spectrum of a skew matrix has imaginary pairs $\pm i\lambda_k$; the reduced (characteristic) polynomial is not quadratic for $n\ge3$, and the discriminant is the discriminant of the characteristic polynomial. For $n=2$, $X\in\mathfrak{so}(2)$ has $X^{2}=-a^{2}I$, $\Delta=-4a^{2}$, and $\mathcal D^{-}=\{0\}$. The general matrix discriminant and its strata are [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html).

**Biquaternion.** On $\mathbb B_\Phi$: $\Delta=-4|\vec q|^{2}$; $\mathcal D^{-}=\{iq'_te_t:q'_t\in\mathbb R\}=\mathbb R\,i e_t$, the material scalar line. On $\mathbb B_\Psi$: $\Delta=4|\vec q'|^{2}$; $\mathcal D^{+}=\{q_te_t:q_t\in\mathbb R\}=\mathbb R\,e_t$, the informational scalar line. The central exchange $J=L_{ie_t}$ maps $\mathbb R\,i e_t$ to $\mathbb R\,e_t$ and satisfies $\Delta(J\tilde Q)=-\Delta(\tilde Q)$, so it exchanges the two scalar lines and preserves the property of being non-radial. The four strata of $\mathbb B_\Phi$ are non-empty; the material non-radial set consists of elements with $\vec q=0$, and the radial set of $\vec q\ne0$ is where the discriminant is non-zero.

## Summary

For a degree-two element the discriminant is $\Delta=\tau^{2}-4\nu$ and its zero set is the non-radial set of the sector. In the real standing setting, the material coefficient $\tau$ vanishes and $\Delta=-4\nu$; when $\nu=N$ the material non-radial set coincides with the material null cone and the material mixed strata are empty. A central exchange satisfies $\Delta(Jx)=-\Delta(x)$ and exchanges the non-radial sets of the two sectors; a general linear exchange does not. The double-root locus is the scalar line on each biquaternion sector, the nilpotent cone in the split quaternions, and $\{0\}$ in the quaternions.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Delta(x)=\tau(x)^{2}-4\nu(x)$ | discriminant of the reduced polynomial |
| $\mathcal D^{s}$ | non-radial set (double-root locus) of the sector $A^{s}$ |
| $\Sigma^{s}_{ij}$ | the four strata of the sector $A^{s}$ |
| $J=L_j$ | central exchange |

## Further Reading

- [The Discriminant and the Non-Radial Cone](the-discriminant-and-the-non-radial-cone.html). The single-sector discriminant and its zero set.
- [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). The matrix case.
- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The strata on the material sector.
- [The Element: Rank, Trace, Determinant, Characteristic Polynomial over R](the-element-rank-trace-determinant-characteristic-polynomial-over-r.html). The polynomial and its discriminant.
- [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). The coefficients and the roots.
- [The Exchange Between the Two Sectors](the-exchange-between-the-two-sectors.html). The scaling of the coefficients under the central exchange.
