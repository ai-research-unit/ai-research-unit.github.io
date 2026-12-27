# __The Strata on a Material Sector__

## Introduction

The four strata of n-regularity and radiality are defined on an algebra with involution; this article restricts them to a material sector, records which strata can be non-empty, gives the quaternion, split-quaternion and biquaternion instances, and states the central-exchange relation between the strata of the material and informational sectors. The general definitions are [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html); the biquaternion tables are [The Four Strata in the Biquaternion Algebra](material-theory-four-strata-of-n-regularity-and-radiality.html). The material sector of the finite-dimensional wing is derived from the informational sector $A^{+}$ in [The Material Sector of a Finite-Dimensional Informational Theory](the-material-sector-of-a-finite-dimensional-informational-theory.html); the wing lead is [Finite-Dimensional Material Theory: The Material Sector, Forms and Strata](material-theory-the-material-sector-forms-and-strata.html).

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A=A^{+}\oplus A^{-}$, $N$ is the algebra norm, and for $x\in A^{-}$ the reduced quadratic polynomial (in the degree-two case) is $\eta^{2}-\tau(x)\eta+\nu(x)$ with discriminant $\Delta=\tau^{2}-4\nu$. The four strata of $A^{-}$ are
$$
\Sigma_{11}^{-}=\{x\in A^{-}:N(x)\neq0,\ \Delta(x)\neq0\},\quad
\Sigma_{10}^{-}=\{x\in A^{-}:N(x)\neq0,\ \Delta(x)=0\},
$$
$$
\Sigma_{01}^{-}=\{x\in A^{-}:N(x)=0,\ \Delta(x)\neq0\},\quad
\Sigma_{00}^{-}=\{x\in A^{-}:N(x)=0,\ \Delta(x)=0\}.
$$

## Restrictions and Non-Emptiness

The strata are simply the intersections of the four global strata with $A^{-}$. Three structural facts hold in any algebra with involution.

- **No non-zero idempotent.** $A^{-}$ contains no non-zero idempotent (proved in [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html)). Consequently a scaled idempotent in $A^{-}$ is not an idempotent of $A^{-}$; its idempotent shape $e=\alpha^{-1}x$ lies in $A$ but cannot lie in $A^{-}$ for $x\neq0$ (if $\alpha$ were real, $e$ would be a non-zero idempotent of $A^{-}$, which is impossible). In the biquaternion algebra the scalar $\alpha$ is non-real (anti-fixed), and the shape is outside the sector.
- **Nilpotents may occur but need not.** A square-zero element $x\in A^{-}$ lies in $\Sigma_{00}^{-}$. The biquaternion material sector has only $0$ in $\Sigma_{00}^{-}$; the symplectic $M_2(\mathbb R)$ material sector $\mathfrak{sl}_2(\mathbb R)$ has non-zero square-zero elements. So $\Sigma_{00}^{-}$ can be trivial or non-trivial.
- **The N-regular-radial stratum is open.** $\Sigma_{11}^{-}$ is the complement of the union of the two closed cones $\{N=0\}$ and $\{\Delta=0\}$; it is open in $A^{-}$ and dense when neither cone is all of $A^{-}$. It is the generic stratum.

When $N$ is positive definite on $A^{-}$ and $\Delta$ has no non-zero zero in $A^{-}$, only $\Sigma_{11}^{-}$ meets $A^{-}$ away from $0$, and $0\in\Sigma_{00}^{-}$. This is the quaternion case.

## Examples

**Quaternion material sector.** $A^{-}=\operatorname{Im}\mathbb H$ with $\sigma$ the quaternion conjugation, $N(x)=|x|^{2}>0$ for $x\neq0$, and the reduced polynomial has discriminant $\Delta(x)=-4|x|^{2}$, which vanishes only at $0$. Hence $\Sigma_{11}^{-}=\operatorname{Im}\mathbb H\setminus\{0\}$, $\Sigma_{00}^{-}=\{0\}$, and $\Sigma_{10}^{-}=\Sigma_{01}^{-}=\varnothing$.

**Split-quaternion material sector.** For $A=M_2(\mathbb R)$ with the symplectic involution, $A^{-}=\mathfrak{sl}_2(\mathbb R)$ has dimension three and $N=\det$ has signature $(1,2)$. Since $\operatorname{tr}X=0$ on $A^{-}$, the discriminant is $\Delta(X)=\operatorname{tr}(X)^{2}-4\det X=-4N(X)$, so $N=0$ if and only if $\Delta=0$. Hence only $\Sigma_{11}^{-}$ and $\Sigma_{00}^{-}$ are non-empty; $\Sigma_{00}^{-}$ is the null cone and contains the non-zero square-zero matrices.

**Biquaternion material sector.** $A^{-}=\mathbb B_\Phi$ of dimension four, $N=-q'_t{}^2+|\vec q|^{2}$ of signature $(3,1)$, $\Delta=-4|\vec q|^{2}$. The four strata are non-empty:
- $\Sigma_{11}^{-}$: $q'_t{}^2\neq|\vec q|^{2}$ and $\vec q\neq0$;
- $\Sigma_{10}^{-}$: $\vec q=0$, $q'_t\neq0$ (the line $\mathbb R\,ie_t$ minus the origin);
- $\Sigma_{01}^{-}$: $q'_t{}^2=|\vec q|^{2}$ and $\vec q\neq0$ (the light cone minus the origin);
- $\Sigma_{00}^{-}$: $q'_t=0$ and $\vec q=0$ (the origin).

This is the biquaternion table of [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html), restricted to the material sector.

## The Central Exchange and the Two Sectors

Let $j\in Z(A)$ satisfy $j^{2}=-1$ and $\sigma(j)=-j$, as in the biquaternion algebra with $j=i e_t$. Then left multiplication $L_j$ maps $A^{-}$ isomorphically onto $A^{+}$ and $A^{+}$ onto $A^{-}$. For $x\in A^{-}$ and $y=L_jx\in A^{+}$, write $p_x(\eta)=\eta^{2}-\tau(x)\eta+N(x)$. Since $j^{2}=-1$ and $x=-jy$, one obtains $y^{2}=\tau(x)jy+N(x)$, so the reduced polynomial of $y$ is $\eta^{2}-(j\tau(x))\eta-N(x)$. Hence
$$
N(y)=-N(x),\qquad \Delta(y)=-\Delta(x).
$$
In the biquaternion algebra $j=ie_t$ gives the same signs directly: $N(j)=-1$ and $\Delta(jx)=-\Delta(x)$. The vanishing of $N$ and of $\Delta$ is therefore preserved, and the exchange carries the strata of $A^{-}$ to the strata of $A^{+}$ with the labels preserved. The exchange is a linear isomorphism, not an algebra isomorphism, so it does not identify the products or the associativity of the two sectors. The details are [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html).

## The General Picture

The four strata of a material sector are the four possible combinations of the vanishing of two quadratic conditions: the norm cone and the discriminant cone. Their non-emptiness is governed by the signature of $N$ and by the zero set of $\Delta$; the material sector has no non-zero idempotents, may or may not have non-zero nilpotents, and its generic stratum is the open N-regular-radial set. The central exchange identifies the stratum pattern of $A^{-}$ with that of $A^{+}$ when a central anti-fixed square root of $-1$ exists with $|N(j)|=1$.

## Summary

On a material sector $A^{-}$ the four strata are the intersections of $A^{-}$ with the global strata. $\Sigma_{11}^{-}$ is open and generically non-empty; $\Sigma_{00}^{-}$ contains $0$ and may be larger; $A^{-}$ has no non-zero idempotent but may have non-zero nilpotents. The quaternion material sector has only $\Sigma_{11}^{-}$ and $\Sigma_{00}^{-}=\{0\}$; the biquaternion material sector has all four, with $\Sigma_{10}^{-}$ the punctured line $\mathbb R\,ie_t$, $\Sigma_{01}^{-}$ the punctured light cone, and $\Sigma_{00}^{-}=\{0\}$. A central anti-fixed $j$ with $j^{2}=-1$ and $|N(j)|=1$ exchanges the material and informational sectors and preserves the stratum labels.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\Sigma_{ij}^{-}$ | the four strata restricted to $A^{-}$ |
| $N$ | algebra norm; $\mathcal N^{-}=\{N=0\}$ |
| $\Delta$ | discriminant; $\mathcal D^{-}=\{\Delta=0\}$ |
| $j$ | central element with $j^{2}=-1$, $\sigma(j)=-j$ |

## Further Reading

- [The Four Strata of N-Regularity and Radiality](the-four-strata-of-n-regularity-and-radiality.html). The definitions and the partition.
- [The Four Strata in the Biquaternion Algebra](material-theory-four-strata-of-n-regularity-and-radiality.html). The complete biquaternion table.
- [The Potencies of the Four Strata](the-potencies-of-the-four-strata.html). The shape classification.
- [The Product Split between the Two Sectors](the-product-split-between-the-two-sectors.html). No idempotent in $A^{-}$.
- [The Sector Exchange by a Central Element](the-sector-exchange-by-a-central-element.html). The exchange $x\mapsto jx$.
