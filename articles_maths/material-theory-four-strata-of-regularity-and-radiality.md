# __The Four Strata of Regularity and Radiality in the Material Sector__

## Introduction

Two predicates cut the material slice into four cells: regularity, the non-vanishing of the quaternionic norm $N$, and radiality, the vanishing of the coefficient sum $B^2=Q_x^2+Q_y^2+Q_z^2$. On the slice $B^2=|\vec p|^2$, while on the informational slice $B^2=-|\vec s|^2$. This article defines the predicates, lists the four strata with their dimensions and components, describes their boundaries, and states the two bridges to the informational slice: the stratum map by the central $i$ and the idempotent identity on the null cone.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html).

## The Source Table

| mathematical content | source article |
| --- | --- |
| the four strata of regularity and radiality | [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html) |
| the regular split of the spin-one anti-Hermitian subspace | [The Spin-One Anti-Hermitian Subspace and the Regular Split](the-spin-one-anti-hermitian-subspace-and-the-regular-split.html) |
| the radial split of the spin-one anti-Hermitian subspace | [The Spin-One Anti-Hermitian Subspace and the Radial Split](the-spin-one-anti-hermitian-subspace-and-the-radial-split.html) |
| the regular and radial strata | [The Spin-One Anti-Hermitian Subspace and the Regular and Radial Strata](the-spin-one-anti-hermitian-subspace-and-the-regular-and-radial-strata.html) |
| the zero divisors in the biquaternion algebra | [Non-Regular Elements in the Biquaternion Algebra: Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html) |

## The Two Predicates

For $Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}$ put
$$
N(Q)=Q_t^2+Q_x^2+Q_y^2+Q_z^2,\qquad B^2(Q)=Q_x^2+Q_y^2+Q_z^2 .
$$
Both are complex-valued on the full algebra; only their zero and non-zero values are used to define the strata. On the material slice $X=ip_0e_t+p_x\vec e_x+p_y\vec e_y+p_z\vec e_z$ the coefficient $Q_t=ip_0$ and the coefficients $Q_k=p_k$ are real or purely imaginary, so
$$
N(X)=-p_0^2+|\vec p|^2,\qquad B^2(X)=p_x^2+p_y^2+p_z^2=|\vec p|^2 .
$$
On the informational slice $Q=te_t+i\vec s$ one has $N(Q)=t^2-|\vec s|^2$ and $B^2(Q)=-|\vec s|^2$.

**Marginal note on $B^2$.** $B^2$ is the sum of squares of the coefficients of $\vec e_x,\vec e_y,\vec e_z$, not the quaternion square of the vector part; the latter is $\vec Q^2=-B^2e_t$. The sign change of $B^2$ under the central $i$ refers to the coefficient sum, and is the reason the stratum indices are preserved below.

The two predicates are independent on the slice: the element $ie_t\in\Sigma_{10}$ has $N=-1$, $B^2=0$, and the element $ie_t+\vec e_x\in\Sigma_{01}$ has $N=0$, $B^2=1$.

## The Four Strata

Define the four strata by the four combinations of $N\neq0$ and $B^2\neq0$:

| stratum | condition on $(p_0,\vec p)$ | real dimension | components |
|---|---|---:|---|
| $\Sigma_{11}$ regular radial | $N\neq0,\ \vec p\neq0$ | $4$ | $N<0$ with $p_0>0$, $N<0$ with $p_0<0$, and $N>0$ |
| $\Sigma_{10}$ regular non-radial | $p_0\neq0,\ \vec p=0$ | $1$ | the two half-lines of $i\mathbb{R}e_t$ |
| $\Sigma_{01}$ non-regular radial | $p_0^2=\lvert\vec p\rvert^2,\ \vec p\neq0$ | $3$ | the two sheets of $\mathcal{N}_\Phi$ |
| $\Sigma_{00}$ non-regular non-radial | $p_0=0,\ \vec p=0$ | $0$ | the origin |

These are the regular radial, regular non-radial, non-regular radial and non-regular non-radial cells. Each is a semialgebraic set; together they partition $\mathbb{B}_\Phi$.

## Dimensions and Components

- $\Sigma_{11}$ is open in $\mathbb{R}^4$ (the complement of the cone and the scalar line), has dimension $4$, and has three connected components: the two timelike regions $\{N<0,p_0>0\}$ and $\{N<0,p_0<0\}$, and the connected spacelike region $\{N>0\}$.
- $\Sigma_{10}$ is the punctured scalar line $i\mathbb{R}^{\times}e_t$, has dimension $1$, and has two components, the positive and negative half-lines.
- $\Sigma_{01}$ is the cone minus its apex, has dimension $3$, and has two components, the future sheet $\{p_0=|\vec p|>0\}$ and the past sheet $\{p_0=-|\vec p|<0\}$, each homeomorphic to $\mathbb{R}_{>0}\times S^2$.
- $\Sigma_{00}$ is the origin, of dimension $0$.

## Boundaries and Closures

The walls between the cells are the two zero sets. The cone $\{N=0\}$ separates the timelike region $\{N<0\}$ from the spacelike region $\{N>0\}$; the scalar line $\{B^2=0\}$ is the set $\{\vec p=0\}$, the zero wall of radiality. The closures are
$$
\overline{\Sigma_{11}}=\mathbb{B}_\Phi,\qquad
\overline{\Sigma_{10}}=\Sigma_{10}\cup\{0\},\qquad
\overline{\Sigma_{01}}=\mathcal{N}_\Phi\cup\{0\},\qquad
\overline{\Sigma_{00}}=\{0\}.
$$
Every point of the scalar line is a limit of points of $\Sigma_{11}$ (perturb $\vec p\neq0$), every non-zero point of the cone is a limit of points of $\Sigma_{11}$ (perturb $p_0$ away from the cone), and the origin is a limit of all four cells. The partition is therefore not a manifold stratification; it is the algebraic partition of the general strata article read on the material slice.

## The Map by the Central i

Multiplication by the central $i$ maps $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$: for $X=ip_0e_t+\vec p$,
$$
iX=-p_0e_t+i\vec p,
$$
so the informational coordinates are $t=-p_0$ and $\vec s=\vec p$. Since
$$
N(iX)=t^2-|\vec s|^2=p_0^2-|\vec p|^2=-N(X),\qquad
B^2(iX)=\sum_k(ip_k)^2=-|\vec p|^2=-B^2(X),
$$
both predicates are negated. Their zero and non-zero values are therefore preserved, and the map sends each stratum to the stratum of the same indices:
$$
i\,\Sigma_{11}=\Sigma_{11}^{\Psi},\quad
i\,\Sigma_{10}=\Sigma_{10}^{\Psi},\quad
i\,\Sigma_{01}=\Sigma_{01}^{\Psi},\quad
i\,\Sigma_{00}=\Sigma_{00}^{\Psi}.
$$
In particular the material null cone minus the origin is carried to the informational null cone minus the origin, the cone over the pure-state sphere, and the cone cell to the cone cell.

## The Bridge Identity

Let $\vec n\in S^2$ and define
$$
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12\bigl(e_t-i\vec n\bigr) .
$$
Its square is $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$ because $(i\vec n)^2=e_t$, so it is a rank-one Hermitian idempotent. For $p_0\ne0$ and $\vec p=p_0\vec n$ (so $p_0=\pm|\vec p|$ on the cone),
$$
X=2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n)=2ip_0\cdot\tfrac12(e_t-i\vec n)=ip_0e_t+p_0\vec n .
$$
Hence
$$
\mathcal{N}_\Phi=\{2ip_0\,\tilde\Pi_{\mathrm{id},--}(\vec n):p_0\in\mathbb{R}^{\times},\ \vec n\in S^2\},
$$
and the non-zero lightlike material elements are exactly the imaginary multiples of the rank-one Hermitian idempotents: the two sheets are covered by $p_0>0$ and $p_0<0$ respectively. This identity is the sharpest link between the two series and is stated here rather than in the lead because it needs both the cone and the idempotent normalization.

## Comparison with the Informational Strata

The informational slice has the same four indices with $N=t^2-|\vec s|^2$ and $B^2=-|\vec s|^2$. The comparison is:

| index | material cell | informational cell |
|---|---|---|
| $11$ | $N\neq0$, $\vec p\neq0$ | $N\neq0$, $\vec s\neq0$ |
| $10$ | $p_0\neq0$, $\vec p=0$ | $t\neq0$, $\vec s=0$ |
| $01$ | cone minus origin | cone minus origin |
| $00$ | origin | origin |

On the material slice $N$ has inertia $(3,1)$ and $B^2$ is positive on the vector block; on the informational slice $N$ has inertia $(1,3)$ and $B^2$ is negative on the vector block. The central $i$ exchanges the two signs and no other change is made.

## Limits

The four cells are an algebraic partition of the slice by two quadratic predicates; no dynamics, no metric distance and no physical interpretation of the cells is used. The names "regular" and "radial" are the names of the predicates of the general strata article, restricted to the slice, and carry no further meaning here. The bridge identity is an identity in the algebra; it does not endow $\Sigma_{01}$ with a positive cone or a state.

## Summary

With $N=-p_0^2+|\vec p|^2$ and $B^2=|\vec p|^2$, the material slice splits into $\Sigma_{11}$ (dimension $4$, three components), $\Sigma_{10}$ (dimension $1$, two half-lines), $\Sigma_{01}$ (dimension $3$, two cone sheets) and $\Sigma_{00}$ (the origin). The cone separates $N<0$ from $N>0$, the scalar line is the $B^2=0$ wall, and the closure of $\Sigma_{11}$ is the whole slice. Multiplication by the central $i$ negates both predicates and preserves the stratum indices. On the cone $X=2ip_0\tilde\Pi_{\mathrm{id},--}(\vec n)$ with $p_0=\pm|\vec p|$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $N$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2$; on the slice $-p_0^2+\lvert\vec p\rvert^2$ |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$; on the slice $\lvert\vec p\rvert^2$ |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | the four strata |
| $\tilde\Pi_{\mathrm{id},--}(\vec n)$ | $\tfrac12(e_t-i\vec n)$, rank-one Hermitian idempotent |
| $i\Sigma$ | stratum map to $\mathbb{B}_\Psi$ |

## Further Reading

- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html). The predicates and the partition in the algebra.
- [Non-Regular Elements in the Biquaternion Algebra: Zero Divisors](non-regular-elements-in-the-biquaternion-algebra-zero-divisors.html). The cone and its elements.
- [The Biquaternion Eigenvalue Decomposition](the-biquaternion-eigenvalue-decomposition.html). The rank-one idempotents $\tilde\Pi_{\mathrm{id},\pm\pm}(\vec n)$.
- [The Squaring Map and the Level Sets of $N$ in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The level sets whose walls these strata follow.
