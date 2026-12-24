# __The Discriminant and the Non-Radial Cone__

## Introduction

The non-radial set of the material sector is the zero set of the discriminant of the reduced polynomial. In the degree-two case the discriminant is a quadratic function, so its zero set is a cone; this article describes that cone, its degenerate and non-degenerate cases, the biquaternion instance, and the matrix case where the discriminant of the characteristic polynomial replaces the quadratic one. The four strata are [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html); the independence of the two conditions is [Regularity and Radiality: The Two Quadratic Conditions](regularity-and-radiality-the-two-quadratic-conditions.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $A^{-}$ is the material sector of $(A,\sigma)$, and $\Delta(x)$ is the discriminant of the reduced polynomial of $x$. The **non-radial set** is
$$
\mathcal D=\{x\in A^{-}:\Delta(x)=0\};
$$
its complement is the radial set. The **non-radial cone** is $\mathcal D$ when the reduced polynomial is quadratic, so that $\Delta$ is homogeneous of degree two.

## The Degree-Two Case

Let $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ with $\tau,\nu$ homogeneous of degrees one and two. Then
$$
\Delta(x)=\tau(x)^{2}-4\nu(x)
$$
is homogeneous of degree two, and $\mathcal D$ is a cone: $\lambda\in\mathbb R$, $x\in\mathcal D$ imply $\lambda x\in\mathcal D$. Depending on the algebra, $\mathcal D$ can be:

- **the whole sector**, when $\Delta$ vanishes identically (for example when the algebra is a direct sum of copies and every element has a repeated root);
- **a linear subspace**, when $\Delta$ is a square or a semidefinite quadratic form (a sum of squares, possibly with a common factor); in the biquaternion material sector $\Delta=-4|\vec q|^{2}$, so $\mathcal D=\mathbb R\,ie_t$ is a line through the origin;
- **a quadratic cone** of the usual type, with a non-empty isotropic part, when $\Delta$ is an indefinite quadratic form;
- **the origin**, when $\Delta$ is definite and vanishes only at $0$.

**Degenerate and non-degenerate cones.** If $\Delta$ has a non-zero radical (as a quadratic form in the coordinates), then $\mathcal D$ contains the radical and the cone is degenerate; otherwise it is a quadric cone with isolated vertex at the origin. In the biquaternion material sector the form $-4|\vec q|^{2}$ is degenerate on the $(q'_t,\vec q)$ coordinates because it does not involve $q'_t$; the cone is the union of the $q'_t$-axis and the origin, which is the line $\mathbb R\,ie_t$.

## The Biquaternion Instance

For $\tilde Q=iq'_te_t+\vec q$,
$$
\Delta(\tilde Q)=-4B^{2}=-4|\vec q|^{2},\qquad \mathcal D_\Phi=\{\tilde Q:\vec q=0\}=\mathbb R\,ie_t.
$$
On the full biquaternion algebra $\mathbb B=\mathbb C\otimes_{\mathbb R}\mathbb H$,
$$
\Delta(\tilde Q)=-4(Q_x^{2}+Q_y^{2}+Q_z^{2})=-4B^{2},
$$
a complex quadratic form in the four complex coordinates; its zero set is the complex non-radial cone $\{B^{2}=0\}$. In three complex variables $Q_x^{2}+Q_y^{2}+Q_z^{2}=0$ is an irreducible quadric cone; its real form restricted to the material sector is the line $\mathbb R\,ie_t$ because the vector components there are real. The full complex cone has complex dimension three and complex codimension one; its real points in $\mathbb B$ include the material line and the informational line (see [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html)).

## The Matrix Case

For $A=M_n(\mathbb R)$ with an involution and $A^{-}$ the corresponding (skew-)symmetric or symplectic subspace, the reduced polynomial is the characteristic polynomial $\chi_x(\eta)$ and its discriminant $\Delta_M(x)$ is a homogeneous polynomial of degree $n(n-1)$ in the entries of $x$; on symmetric matrices it has degree $n(n-1)$ as well. The non-radial set is the set of matrices with a repeated eigenvalue. For $n=2$, $\Delta_M=\tau^{2}-4\det$ is quadratic and the cone statements above apply; for $n\ge3$ the zero set is the discriminant hypersurface of repeated eigenvalues; it is conical (because the discriminant of $\lambda x$ scales by $\lambda^{n(n-1)}$) but is a higher-degree hypersurface, not a quadratic cone. The spectral reading of $\Delta_M$ is [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html).

## The Non-Radial Set and the Stratification

The non-radial set is the zero set of $\Delta$; the non-regular set is the zero set of $N$, which is $\mathcal N^{-}\cup\{0\}$ since the null cone $\mathcal N^{-}$ excludes the origin. Their four intersections are the four strata:
- $\Sigma_{11}=A^{-}\setminus\bigl((\mathcal N^{-}\cup\{0\})\cup\mathcal D\bigr)$,
- $\Sigma_{10}=(\mathcal N^{-}\cup\{0\})^{c}\cap\mathcal D$,
- $\Sigma_{01}=\mathcal N^{-}\cap\mathcal D^{c}$,
- $\Sigma_{00}=(\mathcal N^{-}\cup\{0\})\cap\mathcal D$.

The two zero sets meet in the non-regular non-radial stratum; in the biquaternion material sector this intersection is the origin. In general the intersection can be larger; the two cones need not be transverse.

## Summary

In the degree-two case the discriminant $\Delta=\tau^{2}-4\nu$ is homogeneous of degree two and its zero set is the non-radial cone. The cone can be the whole sector, a linear subspace, a quadratic cone or the origin; in the biquaternion material sector it is the real line $\mathbb R\,ie_t$, while on the full biquaternion algebra it is the complex quadric cone $B^{2}=0$. In the matrix case with $n\ge3$ the discriminant is the higher-degree discriminant of the characteristic polynomial and its zero set is the repeated-eigenvalue hypersurface. The non-radial and non-regular cones intersect in $\Sigma_{00}$; in the biquaternion material sector that intersection is the origin.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Delta$ | discriminant of the reduced polynomial |
| $\mathcal D$ | non-radial set $\{\Delta=0\}$ |
| $\mathcal N^{-}$ | null cone $\{N=0\}$ on the material sector |
| $\Delta_M$ | discriminant of the characteristic polynomial in the matrix case |
| $B^{2}$ | $Q_x^{2}+Q_y^{2}+Q_z^{2}$; $\Delta=-4B^{2}$ |

## Further Reading

- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The strata defined by the two cones.
- [Regularity and Radiality: The Two Quadratic Conditions](regularity-and-radiality-the-two-quadratic-conditions.html). Independence and homogeneity.
- [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). The matrix discriminant and repeated eigenvalues.
- [Quadratic Forms on a Material Sector](quadratic-forms-on-a-material-sector.html). The null cone of $N$.
