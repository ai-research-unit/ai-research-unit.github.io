# __The Split-Quaternion Material Sector__

## Introduction

The split-quaternion algebra is $M_2(\mathbb R)$ with the symplectic involution. Its material sector is $\mathfrak{sl}_2(\mathbb R)$ of dimension three, on which the algebra norm is the determinant of inertia $(1,2)$. Because the trace vanishes on the material sector, the discriminant is proportional to the norm, so the regularity and radiality conditions coincide on $A^{-}$: only two of the four strata are non-empty, and the non-regular stratum is the null cone with non-zero nilpotents. This is the contrast with the quaternion case and the biquaternion case.

**Conventions.** $A=M_2(\mathbb R)$, $J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, and $\sigma(X)=JX^{\mathsf T}J^{-1}$. The algebra norm is $N(X)=\det X$. Recall that for a central simple algebra the reduced norm is the determinant and the reduced trace is the trace.

## The Two Sectors

Write $X=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. A direct computation gives
$$
\sigma(X)=\begin{pmatrix}d&-b\\-c&a\end{pmatrix}.
$$
Hence
$$
A^{+}=\{aI:a\in\mathbb R\},\qquad
A^{-}=\left\{\begin{pmatrix}a&b\\c&-a\end{pmatrix}:a,b,c\in\mathbb R\right\}=\mathfrak{sl}_2(\mathbb R).
$$
Both sectors have the expected dimensions $1$ and $3$. The material sector is the trace-zero matrices; the informational sector is the scalar line.

## The Norm and the Strata

On $A^{-}$,
$$
N(X)=\det X=-a^{2}-bc,
$$
a non-degenerate quadratic form of inertia $(1,2)$ (one positive and two negative directions). Since $\operatorname{tr}X=0$, the characteristic polynomial is
$$
\chi_X(\eta)=\eta^{2}+\det X=\eta^{2}-a^{2}-bc,
$$
and its discriminant is
$$
\Delta(X)=0^{2}-4\det X=-4\det X=-4N(X).
$$
Thus $N(X)=0$ if and only if $\Delta(X)=0$. Consequently
$$
\Sigma_{11}^{-}=\{X\in\mathfrak{sl}_2(\mathbb R):\det X\neq0\},\qquad
\Sigma_{00}^{-}=\{X\in\mathfrak{sl}_2(\mathbb R):\det X=0\},\qquad
\Sigma_{10}^{-}=\Sigma_{01}^{-}=\varnothing.
$$
The non-regular stratum $\Sigma_{00}^{-}$ is the null cone of $\det$. If $X\in\Sigma_{00}^{-}$, then $\chi_X(\eta)=\eta^{2}$, so $X^{2}=0$ by Cayley–Hamilton; conversely every non-zero square-zero matrix has $\det X=0$. Hence $\Sigma_{00}^{-}$ is exactly the nilpotent cone (including $0$), and every non-zero element of it is square-zero. In particular $E_{12}=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ lies in $\Sigma_{00}^{-}$. If $X\in\Sigma_{11}^{-}$, then $\chi_X(\eta)=\eta^{2}+\det X$ has two distinct roots (their product is $\det X\neq0$), so $X$ is apotent. The classification of the four strata therefore reduces to two non-empty strata: $\Sigma_{11}^{-}$ apotent and $\Sigma_{00}^{-}$ nilpotent; the classes of scaled unipotent and scaled idempotent do not occur.

The material idempotent corollary is visible: $\mathfrak{sl}_2(\mathbb R)$ contains no non-zero idempotent, because the trace of a rank-one idempotent is $1$ and the trace of $0$ is $0$, while every element of $A^{-}$ has trace zero. The scaled idempotents are absent because $\Sigma_{01}^{-}$ is empty.

## Products and the Lie Algebra

The product of two trace-zero matrices need not be trace-zero: for $X,Y\in\mathfrak{sl}_2(\mathbb R)$,
$$
XY=\tfrac12[X,Y]+\tfrac12(XY+YX),
$$
where $[X,Y]$ is again trace-zero and the Jordan product satisfies $XY+YX=\operatorname{tr}(XY)I$. Thus the scalar part of the product lies in $A^{+}$, and the commutator lies in $A^{-}$. The Lie algebra $\mathfrak{sl}_2(\mathbb R)$ is the material sector itself; its Killing form is proportional to the trace form $\operatorname{tr}(XY)$, which is non-degenerate of signature $(2,1)$ and is not the determinant norm. The two quadratic forms $N=\det$ and the trace form are different: $N$ is the algebra norm, while the trace form is the Killing-type form of the Lie algebra.

## The Forms

The positive definite form $H$ of the algebra restricts to a positive definite form on $A^{-}$; for example the trace form $\operatorname{tr}(X^{\mathsf T}X)=2a^{2}+b^{2}+c^{2}$ is positive definite. The norm $N=\det$ is indefinite of inertia $(1,2)$. The opposite forms are $P=-H$ and $-N=-\det$; the discriminant is $\Delta=-4N=-4\det$. There is no central imaginary unit in $M_2(\mathbb R)$ (the centre is $\mathbb R$), so no central exchange and no fourth Krein form from the algebra's centre. The indefinite trace form $\operatorname{tr}(XY)$ is compatible with the multiplication and is distinct from the algebra norm; it is the subject of the matrix and sesqualgebra articles.

## Summary

For $A=M_2(\mathbb R)$ with the symplectic involution, $A^{+}=\mathbb R I$ and $A^{-}=\mathfrak{sl}_2(\mathbb R)$. On $A^{-}$ the algebra norm is $N=\det$, of inertia $(1,2)$, and the discriminant is $\Delta=-4N$; hence $N=0$ iff $\Delta=0$. Only $\Sigma_{11}^{-}$ (invertible trace-zero matrices) and $\Sigma_{00}^{-}$ (the nilpotent cone, including $0$) are non-empty. Every non-zero element of $\Sigma_{00}^{-}$ is square-zero. The product of two material elements has a scalar part in $A^{+}$ and a commutator part in $A^{-}$; the commutator gives the Lie algebra $\mathfrak{sl}_2(\mathbb R)$ with its own trace form, distinct from the algebra norm.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $J$ | $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ |
| $\sigma(X)$ | $JX^{\mathsf T}J^{-1}$ |
| $A^{-}$ | $\mathfrak{sl}_2(\mathbb R)$ |
| $N$ | $\det$, inertia $(1,2)$ |
| $\Delta$ | $-4\det$ on $A^{-}$ |

## Further Reading
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The complementary informational sector.
- [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html). The derivation of $A^{-}$ from $A^{+}$.

- [Split-Quaternion Algebra](split-quaternion-algebra.html). The algebra and its matrix model.
- [The Quaternion Material Sector](the-quaternion-material-sector.html). The definite companion.
- [The Four Strata of Regularity and Radiality](the-four-strata-of-regularity-and-radiality.html). The general definitions.
- [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html). The $M_n(\mathbb R)$ family.
