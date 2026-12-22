# __The Matrix Algebras Material Sector__

## Introduction

For $A=M_n(\mathbb R)$ with the transpose involution, the material sector is the space $\mathfrak{so}(n)$ of skew-symmetric matrices and the informational sector is the space $\mathrm{Sym}_n$ of symmetric matrices. The algebra norm is the determinant (degree $n$), the reduced polynomial is the characteristic polynomial, and the discriminant is the discriminant of the characteristic polynomial. This article records the two sectors, the spectral interpretation of the discriminant for skew-symmetric matrices, the strata for small $n$, and the general pattern. It is the matrix companion of the quadratic-algebra instances such as [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html).

**Conventions.** $A=M_n(\mathbb R)$, $\sigma(X)=X^{\mathsf T}$. Then
$$
A^{+}=\{X:X^{\mathsf T}=X\}=\mathrm{Sym}_n,\qquad
A^{-}=\{X:X^{\mathsf T}=-X\}=\mathfrak{so}(n),
$$
of dimensions $n(n+1)/2$ and $n(n-1)/2$. The algebra norm is $N(X)=\det X$. The reduced polynomial is the characteristic polynomial $\chi_X(\eta)=\det(\eta I-X)$ of degree $n$, and $\Delta_M(X)$ is its discriminant (the product of squared differences of the complex roots, counted with multiplicity). Regularity is $\det X\neq0$; radiality is $\Delta_M(X)\neq0$.

## The Spectral Form of a Skew-Symmetric Matrix

A real skew-symmetric matrix is normal and has purely imaginary eigenvalues. Over $\mathbb C$ it is orthogonally diagonalisable in $2\times2$ rotation blocks: for $n=2k$ there are real numbers $\mu_1,\dots,\mu_k\ge0$ with
$$
\chi_X(\eta)=\prod_{j=1}^{k}(\eta^{2}+\mu_j^{2}),
$$
and for $n=2k+1$ there is in addition one zero eigenvalue,
$$
\chi_X(\eta)=\eta\prod_{j=1}^{k}(\eta^{2}+\mu_j^{2}).
$$
The determinant is
$$
\det X=
\begin{cases}
\displaystyle\prod_{j=1}^{k}\mu_j^{2}, & n=2k,\\[2mm]
0, & n=2k+1.
\end{cases}
$$
The discriminant $\Delta_M(X)$ vanishes exactly when $\chi_X$ has a repeated root. For both parities this is equivalent to one of: some $\mu_j=0$, or $\mu_j=\mu_l$ for some $j\neq l$. Thus $\Delta_M(X)\neq0$ if and only if all $\mu_j>0$ and pairwise distinct.

## The Strata for Small n

**n=2.** $A^{-}=\mathfrak{so}(2)=\left\{\begin{pmatrix}0&a\\-a&0\end{pmatrix}:a\in\mathbb R\right\}$, dimension $1$. Here $\chi_X(\eta)=\eta^{2}+a^{2}$, $\det X=a^{2}$, $\Delta_M(X)=-4a^{2}$. Hence
$$
\Sigma_{11}^{-}=\mathfrak{so}(2)\setminus\{0\},\qquad
\Sigma_{00}^{-}=\{0\},\qquad
\Sigma_{10}^{-}=\Sigma_{01}^{-}=\varnothing.
$$
This is the same pattern as [The Quaternion Material Sector](the-quaternion-material-sector.html).

**n=3.** $A^{-}=\mathfrak{so}(3)$ has dimension $3$ and is isomorphic to $\mathbb R^3$ with the cross product as bracket; every skew matrix has $\det X=0$. With $\mu_1=|\vec v|$, $\chi_X(\eta)=\eta(\eta^{2}+\mu_1^{2})$ has roots $0,\pm i\mu_1$, which are distinct for $\mu_1>0$ and coincide at $\mu_1=0$. Hence
$$
\Sigma_{01}^{-}=\mathfrak{so}(3)\setminus\{0\},\qquad
\Sigma_{00}^{-}=\{0\},\qquad
\Sigma_{11}^{-}=\Sigma_{10}^{-}=\varnothing.
$$
This is the pattern opposite to the quaternion case: every non-zero skew matrix is non-regular but radial, and only $0$ is non-radial.

**n=4.** $A^{-}=\mathfrak{so}(4)$ has dimension $6$ and parameters $\mu_1,\mu_2\ge0$. Here $\det X=\mu_1^{2}\mu_2^{2}$ and $\chi_X=(\eta^{2}+\mu_1^{2})(\eta^{2}+\mu_2^{2})$. The strata are:
- $\Sigma_{11}^{-}$: $\mu_1,\mu_2>0$ and $\mu_1\neq\mu_2$;
- $\Sigma_{10}^{-}$: $\mu_1=\mu_2>0$ (invertible, repeated eigenvalues $\pm i\mu$);
- $\Sigma_{01}^{-}$: empty (if $\det X=0$ then some $\mu_j=0$, which is a repeated root);
- $\Sigma_{00}^{-}$: $\det X=0$, i.e. some $\mu_j=0$; this contains non-zero matrices, for example a single non-zero rotation block and a zero block.

Thus for $n=4$ the strata $\Sigma_{11}^{-},\Sigma_{10}^{-},\Sigma_{00}^{-}$ are non-empty and $\Sigma_{01}^{-}$ is empty.

## The General Pattern

- For odd $n$, every skew-symmetric matrix is singular, so $N=0$ on all of $A^{-}$. Therefore $\Sigma_{11}^{-}=\Sigma_{10}^{-}=\varnothing$, and the two non-regular strata $\Sigma_{01}^{-}$ and $\Sigma_{00}^{-}$ partition $A^{-}$. For $n=3$ only $0$ lies in $\Sigma_{00}^{-}$; for odd $n\ge5$ the condition $\Delta_M=0$ is non-trivial (some $\mu_j=0$ or two $\mu_j$ equal), so $\Sigma_{00}^{-}$ is larger than $\{0\}$.
- For even $n=2k$, $\det X=\prod\mu_j^{2}$ can be non-zero. Then $\Sigma_{01}^{-}$ is empty (singularity forces some $\mu_j=0$, hence a repeated root and $\Delta_M=0$), while $\Sigma_{11}^{-}$, $\Sigma_{10}^{-}$ and $\Sigma_{00}^{-}$ are non-empty for $k\ge2$; for $k=1$ ($n=2$) the stratum $\Sigma_{10}^{-}$ is empty because there is only one $\mu$.
- The material sector contains no non-zero idempotent, by the general corollary [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). It contains no non-zero nilpotent: a skew-symmetric matrix is normal over $\mathbb C$ with purely imaginary eigenvalues, so $X^{m}=0$ forces $X=0$. Nevertheless $\Sigma_{00}^{-}$ can contain non-zero elements that are not nilpotent (for even $n\ge4$ with $\det X=0$, or for odd $n\ge5$ with repeated non-zero $\mu_j$); outside the degree-two case the non-regular non-radial stratum is not the nilpotent cone.

## Norm, Discriminant and the Quadratic Case

For $n\ge3$ the determinant is a homogeneous polynomial of degree $n$, not a quadratic form, and the discriminant $\Delta_M$ is a homogeneous polynomial of degree $n(n-1)$ in the entries. The four strata are still defined by the two predicates $N=\det\neq0$ and $\Delta_M\neq0$; the quadratic-form language of inertia and null cone applies only at $n=2$, where $\det$ is a quadratic form of inertia $(2,2)$ on $M_2(\mathbb R)$ and restricts to the positive definite form $a^{2}$ on $\mathfrak{so}(2)$. The general matrix discriminant and its spectral strata are [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html); the matrix forms and their inertias are [The Four Forms and Their Algebraic Norms over R](the-four-forms-and-their-algebraic-norms-over-r.html).

## Summary

For $A=M_n(\mathbb R)$ with the transpose involution, $A^{+}=\mathrm{Sym}_n$ and $A^{-}=\mathfrak{so}(n)$. The norm is $N=\det$ and the reduced polynomial is the characteristic polynomial; radiality is the non-vanishing of its discriminant. A skew-symmetric matrix has purely imaginary eigenvalues $\pm i\mu_j$ (and $0$ if $n$ is odd). For odd $n$, $\det=0$ identically, so only the two non-regular strata occur; for $n=3$, $\Sigma_{01}^{-}=\mathfrak{so}(3)\setminus\{0\}$ and $\Sigma_{00}^{-}=\{0\}$. For even $n$, $\Sigma_{01}^{-}$ is empty; for $n=4$ the strata $\Sigma_{11}^{-},\Sigma_{10}^{-},\Sigma_{00}^{-}$ are non-empty. There are no non-zero idempotents and no non-zero nilpotents in $\mathfrak{so}(n)$, but $\Sigma_{00}^{-}$ can contain non-nilpotent elements for $n\ge4$ (even) or $n\ge5$ (odd).

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $A^{-}=\mathfrak{so}(n)$ | skew-symmetric matrices |
| $A^{+}=\mathrm{Sym}_n$ | symmetric matrices |
| $N=\det$ | algebra norm |
| $\chi_X$ | characteristic polynomial |
| $\Delta_M$ | discriminant of $\chi_X$ |
| $\mu_j$ | rotation-block parameters, eigenvalues $\pm i\mu_j$ |

## Further Reading
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The complementary informational sector.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.

- [The Discriminant and the Spectral Strata of a Real Matrix](the-discriminant-and-the-spectral-strata-of-a-real-matrix.html). The matrix discriminant and repeated eigenvalues.
- [The Four Forms and Their Algebraic Norms over R](the-four-forms-and-their-algebraic-norms-over-r.html). The matrix forms and their inertias.
- [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html). The case $n=2$ with a different involution.
- [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). No idempotent in $A^{-}$.
