# __The Fourier Transform and Plancherel on a Material Sector__

## Introduction

On a material sector $V=A^{-}$ with the positive definite form $H$, the Fourier transform is the ordinary Euclidean Fourier transform in $H$-orthonormal coordinates; Plancherel holds for $H$. The quadratic form $N$, diagonalised in the same coordinates, is the symbol of the second-order wave operator, and its zero set is the degenerate set where the multiplier is not invertible. This article states the transform, Plancherel, the symbol calculus, the degenerate set and the algebra-valued case. The biquaternion instance is [Material Theory: Fourier Transform and Plancherel](material-theory-fourier-transform-and-plancherel.html), and the operator side is [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $V$ has dimension $m$, the positive definite form $H$ has orthonormal coordinates $x=(x_1,\dots,x_m)$ with Lebesgue measure $dx$, and $N(x)=\sum_{i=1}^{m}\varepsilon_i x_i^{2}$ with $p$ plus signs and $q$ minus signs. For a function $f:V\to W$ with values in a finite-dimensional real or complex inner product space $W$ (or in the algebra $A$ with the Hilbert-space structure of $H$), the **Fourier transform** is
$$
\widehat f(\xi)=\mathcal F f(\xi)=(2\pi)^{-m/2}\int_V f(x)\,e^{-i\,x\cdot\xi}\,dx,
$$
where $x\cdot\xi=\sum_i x_i\xi_i$ is the $H$-pairing and the integral is taken in the $L^{2}$ sense when $f\in L^{2}(V,W)$.

## Inversion and Plancherel

**Inversion.** For $f$ in the Schwartz class (or in the appropriate Sobolev space),
$$
f(x)=(2\pi)^{-m/2}\int_V \widehat f(\xi)\,e^{i\,x\cdot\xi}\,d\xi.
$$

**Plancherel.** The transform extends uniquely to a unitary isomorphism
$$
\mathcal F:L^{2}(V,W;dx)\longrightarrow L^{2}(V,W;d\xi),
$$
that is,
$$
\int_V |f(x)|_{H}^{2}\,dx=\int_V |\widehat f(\xi)|_{H}^{2}\,d\xi.
$$
The inner product on $W$ is the one induced by $H$; for $W=A$ it is the Hilbert-space inner product of $H$. The measure is the Euclidean measure of the $H$-orthonormal coordinates, not a measure adapted to $N$; the indefinite form $N$ is not used to define Plancherel.

**Parseval and convolution.** For $f,g\in L^{2}$,
$$
\int_V f(x)\overline{g(x)}\,dx=\int_V \widehat f(\xi)\overline{\widehat g(\xi)}\,d\xi,
$$
and the convolution $(f*g)(x)=\int_V f(x-y)g(y)\,dy$ (when defined) satisfies
$$
\widehat{f*g}=(2\pi)^{m/2}\,\widehat f\,\widehat g
$$
with the normalization above. For algebra-valued functions the product in the convolution is the algebra product, and the pointwise product of symbols is the algebra product; it need not be commutative, so the order of factors is retained.

## The Symbol of the Wave Operator and the Degenerate Set

Under the Fourier transform, $\partial/\partial x_i$ acts as multiplication by $i\xi_i$, so the wave operator $\Box_N=\sum_i\varepsilon_i\partial_i^{2}$ acts as
$$
\widehat{\Box_N f}(\xi)=-N(\xi)\,\widehat f(\xi).
$$
Thus $-\Box_N$ is the Fourier multiplier by the quadratic function $N(\xi)$; the **symbol** is $N(\xi)$ up to the conventional sign. The **degenerate set** of the multiplier is the zero set of the symbol,
$$
\Sigma_N=\{\xi\in V:N(\xi)=0\}=\mathcal N_{\mathrm{dual}},
$$
the dual null cone. If $N$ is definite, $\Sigma_N=\{0\}$; if $N$ is indefinite, $\Sigma_N$ is a cone of dimension $m-1$ and has measure zero in $V$, so $1/N(\xi)$ is defined almost everywhere but is unbounded near $\Sigma_N$ and the multiplier $N(\xi)$ has no bounded inverse on $L^{2}$.

**Inversion along the degenerate set.** Solving $N(\xi)\widehat f(\xi)=\widehat g(\xi)$ for $\widehat f$ requires:
- the equation is solvable in $L^{2}$ exactly when $\widehat g/N\in L^{2}$; the zero set has measure zero, so there is no pointwise compatibility condition in $L^{2}$, but the range of multiplication by $N$ is not closed, and if $\widehat g$ is smooth and a smooth $\widehat f$ is required, then $\widehat g$ must vanish on $\Sigma_N$;
- a choice of extension of $\widehat g/N$ across $\Sigma_N$, or a regularization (a small imaginary shift $N(\xi)+i0$, a cutoff, or a decomposition into characteristic and non-characteristic parts);
- in the hyperbolic case, the choice of a fundamental solution of $\Box_N$, whose Fourier transform is a distribution singular on $\Sigma_N$ (for the d'Alembertian, a principal-value distribution across the null cone); the wave kernel propagates along the null cone.

The characteristic set of the differential operator is the same set in the cotangent variables, [Regular Functions and the Characteristic Set](regular-functions-and-the-characteristic-set.html); the geometry of $\Sigma_N$ is [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html) and [The Topology of the N-Null Cone](the-topology-of-the-n-null-cone.html).

## Algebra-Valued Symbols

When the symbol $S(\xi)$ is an element of the algebra $A$ (or of its tensor product with the carrier of a representation), the Fourier multiplier $\widehat f\mapsto S(\xi)\widehat f$ is invertible at $\xi$ exactly when $S(\xi)$ is invertible in $A$. In the division and central simple cases this means $N(S(\xi))\neq0$, so the **degenerate set of the symbol** is
$$
\Sigma_S=\{\xi:N(S(\xi))=0\},
$$
which contains the zero set of the scalar symbol when $S(\xi)$ is a scalar multiple of $1$. In the biquaternion algebra, where $A\cong M_2(\mathbb C)$ is not a division algebra, invertibility of $S(\xi)$ is equivalent to $\det_{\mathbb C}S(\xi)=N(S(\xi))\neq0$, and off the degenerate set the inverse is the matrix inverse, while on the degenerate set one uses the Peirce idempotents (the carrier decomposition) to describe the generalized inverse rather than a scalar reciprocal. In the split-biquaternion algebra the norm is null-free but the algebra has zero divisors, so the criterion is invertibility in $\mathbb H\oplus\mathbb H$, not $N(S)\neq0$.

For a vector-valued or spinor-valued Fourier transform, Plancherel holds componentwise with the positive form on the carrier; the algebra structure enters only in the multiplication of symbols and in the degeneracy criterion.

## Summary

On $V=A^{-}$ with the positive form $H$, the Fourier transform is the Euclidean transform in $H$-orthonormal coordinates and is unitary on $L^{2}$ (Plancherel). The quadratic form $N$ is the symbol of $-\Box_N$; its zero set is the degenerate set $\{N(\xi)=0\}$, which is a genuine cone in the indefinite case and the origin in the definite case. The multiplier by $N$ is injective on the appropriate quotient but not boundedly invertible on $L^{2}$; inversion requires compatibility and a regularization or a choice of fundamental solution supported on the dual null cone. For algebra-valued symbols, the pointwise inverse exists exactly on the complement of the zero-divisor locus of the symbol; in the biquaternion algebra this locus is $N(S(\xi))=0$, where a carrier or Peirce decomposition replaces scalar inversion.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\mathcal F$ | Fourier transform |
| $x\cdot\xi$ | $H$-pairing |
| $N(\xi)$ | symbol of $-\Box_N$ |
| $\Sigma_N=\{N=0\}$ | degenerate set of the multiplier |
| $\Sigma_S$ | degenerate set of an algebra-valued symbol |

## Further Reading

- [The Derivative and the Wave Operator on a Material Sector](the-derivative-and-the-wave-operator-on-a-material-sector.html). The operator whose symbol is $N$.
- [Regular Functions and the Characteristic Set](regular-functions-and-the-characteristic-set.html). The characteristic set in the cotangent variables.
- [Material Theory: Fourier Transform and Plancherel](material-theory-fourier-transform-and-plancherel.html). The biquaternion instance and the Peirce inversion.
- [The N-Null Cone and the Level Sets of the Norm](the-n-null-cone-and-the-level-sets-of-the-norm.html). The geometry of $\{N=0\}$.
- [The Congruence Group of a Material Sector](the-congruence-group-of-a-material-sector.html). The group preserving $N$.
