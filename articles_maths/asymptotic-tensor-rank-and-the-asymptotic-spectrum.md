# __Asymptotic Tensor Rank and the Asymptotic Spectrum__

## Introduction

Tensor rank is not multiplicative: the rank of $X\otimes Y$ can be much smaller than the product of the ranks. Asymptotic rank and the asymptotic spectrum package the stable multiplicative behaviour of rank and its relatives. Following Strassen, a spectral point is a real-valued function on tensors that is monotone under restriction, multiplicative under tensor products, additive on direct sums and normalised; the asymptotic spectrum is the set of all such points, and it controls asymptotic rank. This article sets up the definitions used by the shared-index and arithmetic tensor-geometry articles.

## Tensor powers and rank

Let $F$ be a field and let $V_1,\dots,V_k$ be finite-dimensional $F$-vector spaces. A **tensor** is an element $T\in V_1\otimes\cdots\otimes V_k$, and the **rank** $R(T)$ is the least $r$ such that $T=\sum_{i=1}^r v_{1,i}\otimes\cdots\otimes v_{k,i}$. A **flattening** is the linear map obtained by grouping some factors into a bipartite tensor; its matrix rank gives a lower bound on $R(T)$.

**Definition.** The **asymptotic rank** of $T$ is

$$
\underline R(T)=\lim_{n\to\infty}R(T^{\otimes n})^{1/n},
$$

the limit existing because $R$ is submultiplicative under tensor products. A **restriction** $S\le T$ is a linear map of tensor spaces sending $S$ to $T$ under tensor products of linear maps; restriction is a preorder.

**Example.** For the matrix multiplication tensor and the little Coppersmith–Winograd tensor, the asymptotic rank determines the exponent of matrix multiplication; the rank itself is not multiplicative, which is why the asymptotic version is the invariant of interest.

## The asymptotic spectrum

**Definition.** A **spectral point** on the tensor space at a finite point set is a map $\varphi$ from tensors to $\mathbb R_{\ge0}$ such that:

1. $\varphi(0)=0$, $\varphi(1)=1$ and $\varphi$ is monotone under restriction;
2. $\varphi(S\otimes T)=\varphi(S)\varphi(T)$;
3. $\varphi(S\oplus T)=\varphi(S)+\varphi(T)$ for direct sums;
4. $\varphi$ is normalised on the unit tensor.

Equivalently $\varphi$ is a monotone semiring homomorphism into $\mathbb R_{\ge0}$. The **asymptotic spectrum** is the set of all such spectral points; the **spectral functional** of scale $\Delta>0$ is $H=\Delta\log_2\varphi$. A point is a **spectral point** of the tensor semiring, and Strassen's theorem identifies the asymptotic rank with the supremum of the spectral points.

**Theorem (Strassen).** For tensors in a finite tensor semiring, the asymptotic rank is the infimum over spectral points of the spectral value, and the asymptotic spectrum is a compact Hausdorff space. The proof uses the prime spectrum of the semiring and the multiplicativity of rank; the details are in the literature.

## Why cut ranks do not suffice

A single flattening or cut rank is a spectral point in the restricted sense on a bipartite tensor, but the maximum over cuts is not multiplicative and the cut integral need not satisfy the sum rule. On the unit equilateral triangle, the diagonal $Y=D_{\{x,w,y\}}(d)$ and the little Coppersmith–Winograd tensor have equal rank across every cut, while their geometric half-perimeter values differ linearly in $\log d$; the construction is in *Wire Capacity and the Two-Error Bound*. The resolution is to take the supremum over all spectral functionals that are additive on direct sums, which gives the sum rule

$$
P\Bigl(\sum_{j=1}^mV_j\Bigr)\le\Delta(S)\log_2\Bigl(\sum_{j=1}^m2^{P(V_j)/\Delta(S)}\Bigr)
\le\max_jP(V_j)+\Delta(S)\log_2m
$$

used by the field-trace argument.

## Summary

Tensor rank is submultiplicative and its asymptotic version is captured by spectral points: monotone, multiplicative, additively normalised semiring homomorphisms. The asymptotic spectrum controls asymptotic rank. Cut ranks alone are not enough because they fail the sum rule; the spectral functionals used in arithmetic tensor geometry are chosen to satisfy additivity and multiplicativity and give the geometric half-perimeter on shared indices.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $R(T)$ | Tensor rank |
| $\underline R(T)$ | Asymptotic rank |
| $\varphi$ | Spectral point |
| $\Delta(S)$ | Half-perimeter of the convex hull |
| $P$ | Pointwise supremum of spectral functionals |
| $D_I(d)$ | Shared index/diagonal on $I$ |

## Further Reading

- Volker Strassen, "The asymptotic spectrum of tensors", *Journal für die reine und angewandte Mathematik* 384 (1988), 102–152.
- Volker Strassen, "Degeneration and complexity of bilinear maps", *Journal of the American Mathematical Society* 1 (1988), 413–432.
- J. M. Landsberg, *Tensors: Geometry and Applications* (American Mathematical Society, 2012).
- The corpus article *Spectral Points and the Restriction Order*.
