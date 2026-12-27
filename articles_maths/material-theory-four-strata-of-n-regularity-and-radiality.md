# __The Four Strata of N-Regularity and Radiality in the Material Sector__

## Introduction

Two predicates cut the material slice into four cells: N-regularity, the non-vanishing of the quaternionic norm $N$, and radiality, the vanishing of the coefficient sum $B^2=Q_x^2+Q_y^2+Q_z^2$. On the slice $B^2=|\vec q|^2$, while on the informational slice $B^2=-|\vec q'|^2$. This article defines the predicates, lists the four strata with their dimensions and components, describes their boundaries, states the two bridges to the informational slice (the stratum map by the central $i$ and the idempotent identity on the N-null cone), and then develops each of the four cells $\Sigma_{11}$, $\Sigma_{10}$, $\Sigma_{01}$ and $\Sigma_{00}$ with its level sets, spectrum, potency, orbits and boundaries.

The lead is [Material Theory on Biquaternions: The Material Sector, Forms and Strata](material-theory-on-biquaternions-the-material-sector-forms-and-strata.html). This article merges the former overview article with the four detailed single-stratum articles.

## The Source Table

| mathematical content | source article |
| --- | --- |
| the four strata of n-regularity and radiality | [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html) |
| the N-regular split of the spin-one anti-Hermitian subspace | [The Spin-One Anti-Hermitian Subspace and the N-Regular Split](the-spin-one-anti-hermitian-subspace-and-the-n-regular-split.html) |
| the radial split of the spin-one anti-Hermitian subspace | [The Spin-One Anti-Hermitian Subspace and the Radial Split](the-spin-one-anti-hermitian-subspace-and-the-radial-split.html) |
| the N-regular and radial strata | [The Spin-One Anti-Hermitian Subspace and the N-Regular and Radial Strata](the-spin-one-anti-hermitian-subspace-and-the-n-regular-and-radial-strata.html) |
| the zero divisors in the biquaternion algebra | [N-Null Elements in the Biquaternion Algebra: Zero Divisors](n-null-elements-in-the-biquaternion-algebra-zero-divisors.html) |

## The Two Predicates

For $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z\in\mathbb{B}$ put
$$
N(\tilde Q)=Q_t^2+Q_x^2+Q_y^2+Q_z^2,\qquad B^2(\tilde Q)=Q_x^2+Q_y^2+Q_z^2 .
$$
Both are complex-valued on the full algebra; only their zero and non-zero values are used to define the strata. On the material slice $\tilde Q=iq'_te_t+q_x\vec e_x+q_y\vec e_y+q_z\vec e_z$ the coefficient $Q_t=iq'_t$ and the coefficients $Q_k=q_k$ are real or purely imaginary, so
$$
N(\tilde Q)=-q'_t{}^2+|\vec q|^2,\qquad B^2(\tilde Q)=q_x^2+q_y^2+q_z^2=|\vec q|^2 .
$$
On the informational slice $\tilde Q=q_te_t+i\vec q'$ one has $N(\tilde Q)=q_t^2-|\vec q'|^2$ and $B^2(\tilde Q)=-|\vec q'|^2$.

**Marginal note on $B^2$.** $B^2$ is the sum of squares of the coefficients of $\vec e_x,\vec e_y,\vec e_z$, not the quaternion square of the vector part; the latter is $\vec Q^2=-B^2e_t$. The sign change of $B^2$ under the central $i$ refers to the coefficient sum, and is the reason the stratum indices are preserved below.

The two predicates are independent on the slice: the element $ie_t\in\Sigma_{10}$ has $N=-1$, $B^2=0$, and the element $ie_t+\vec e_x\in\Sigma_{01}$ has $N=0$, $B^2=1$.

## The Four Strata

Define the four strata by the four combinations of $N\neq0$ and $B^2\neq0$:

| stratum | condition on $(q'_t,\vec q)$ | real dimension | components |
|---|---|---:|---|
| $\Sigma_{11}$ N-regular radial | $N\neq0,\ \vec q\neq0$ | $4$ | $N<0$ with $q'_t>0$, $N<0$ with $q'_t<0$, and $N>0$ |
| $\Sigma_{10}$ N-regular non-radial | $q'_t\neq0,\ \vec q=0$ | $1$ | the two half-lines of $i\mathbb{R}e_t$ |
| $\Sigma_{01}$ N-null radial | $q'_t{}^2=\lvert\vec q\rvert^2,\ \vec q\neq0$ | $3$ | the two sheets of $\mathcal{N}_\Phi$ |
| $\Sigma_{00}$ N-null non-radial | $q'_t=0,\ \vec q=0$ | $0$ | the origin |

These are the N-regular radial, N-regular non-radial, N-null radial and N-null non-radial cells. Each is a semialgebraic set; together they partition $\mathbb{B}_\Phi$.

## Dimensions and Components

- $\Sigma_{11}$ is open in $\mathbb{R}^4$ (the complement of the cone and the scalar line), has dimension $4$, and has three connected components: the two timelike regions $\{N<0,q'_t>0\}$ and $\{N<0,q'_t<0\}$, and the connected spacelike region $\{N>0\}$.
- $\Sigma_{10}$ is the punctured scalar line $i\mathbb{R}^{\times}e_t$, has dimension $1$, and has two components, the positive and negative half-lines.
- $\Sigma_{01}$ is the cone minus its apex, has dimension $3$, and has two components, the future sheet $\{q'_t=|\vec q|>0\}$ and the past sheet $\{q'_t=-|\vec q|<0\}$, each homeomorphic to $\mathbb{R}_{>0}\times S^2$.
- $\Sigma_{00}$ is the origin, of dimension $0$.

## Boundaries and Closures

The walls between the cells are the two zero sets. The cone $\{N=0\}$ separates the timelike region $\{N<0\}$ from the spacelike region $\{N>0\}$; the scalar line $\{B^2=0\}$ is the set $\{\vec q=0\}$, the zero wall of radiality. The closures are
$$
\overline{\Sigma_{11}}=\mathbb{B}_\Phi,\qquad
\overline{\Sigma_{10}}=\Sigma_{10}\cup\{0\},\qquad
\overline{\Sigma_{01}}=\mathcal{N}_\Phi\cup\{0\},\qquad
\overline{\Sigma_{00}}=\{0\}.
$$
Every point of the scalar line is a limit of points of $\Sigma_{11}$ (perturb $\vec q\neq0$), every non-zero point of the cone is a limit of points of $\Sigma_{11}$ (perturb $q'_t$ away from the cone), and the origin is a limit of all four cells. The partition is therefore not a manifold stratification; it is the algebraic partition of the general strata article read on the material slice.

## The Map by the Central i

Multiplication by the central $i$ maps $\mathbb{B}_\Phi$ onto $\mathbb{B}_\Psi$: for $\tilde Q=iq'_te_t+\vec q$,
$$
i\tilde Q=-q'_te_t+i\vec q,
$$
so the informational coordinates are $q_t=-q'_t$ and $\vec q'=\vec q$. Since
$$
N(i\tilde Q)=q_t^2-|\vec q'|^2=q'_t{}^2-|\vec q|^2=-N(\tilde Q),\qquad
B^2(i\tilde Q)=\sum_{k\in\{x,y,z\}}(iq_k)^2=-|\vec q|^2=-B^2(\tilde Q),
$$
both predicates are negated. Their zero and non-zero values are therefore preserved, and the map sends each stratum to the stratum of the same indices:
$$
i\,\Sigma_{11}=\Sigma_{11}^{\Psi},\quad
i\,\Sigma_{10}=\Sigma_{10}^{\Psi},\quad
i\,\Sigma_{01}=\Sigma_{01}^{\Psi},\quad
i\,\Sigma_{00}=\Sigma_{00}^{\Psi}.
$$
In particular the material N-null cone minus the origin is carried to the informational N-null cone minus the origin, the cone over the pure-state sphere, and the cone cell to the cone cell.

## The Bridge Identity

Let $\vec n\in S^2$ and define
$$
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12\bigl(e_t-i\vec n\bigr) .
$$
Its square is $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$ because $(i\vec n)^2=e_t$, so it is a rank-one Hermitian idempotent. For $q'_t\ne0$ and $\vec q=q'_t\vec n$ (so $q'_t=\pm|\vec q|$ on the cone),
$$
\tilde Q=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n)=2iq'_t\cdot\tfrac12(e_t-i\vec n)=iq'_te_t+q'_t\vec n .
$$
Hence
$$
\mathcal{N}_\Phi=\{2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n):q'_t\in\mathbb{R}^{\times},\ \vec n\in S^2\},
$$
and the non-zero lightlike material elements are exactly the imaginary multiples of the rank-one Hermitian idempotents: the two sheets are covered by $q'_t>0$ and $q'_t<0$ respectively. This identity is the sharpest link between the two series and is stated here rather than in the lead because it needs both the cone and the idempotent normalization.

## Comparison with the Informational Strata

The informational slice has the same four indices with $N=q_t^2-|\vec q'|^2$ and $B^2=-|\vec q'|^2$. The comparison is:

| index | material cell | informational cell |
|---|---|---|
| $11$ | $N\neq0$, $\vec q\neq0$ | $N\neq0$, $\vec q'\neq0$ |
| $10$ | $q'_t\neq0$, $\vec q=0$ | $q_t\neq0$, $\vec q'=0$ |
| $01$ | cone minus origin | cone minus origin |
| $00$ | origin | origin |

On the material slice $N$ has inertia $(3,1)$ and $B^2$ is positive on the vector block; on the informational slice $N$ has inertia $(1,3)$ and $B^2$ is negative on the vector block. The central $i$ exchanges the two signs and no other change is made.
## The Four Strata in Detail

The four cells are treated one by one. The predicates are those of the overview above; the topology of the zero set $\Sigma_{00}$ and of the cone $\Sigma_{01}$ is in the squaring-and-topology article [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html); only the boundary and apex facts needed for the stratum partition are repeated here.



## The N-Regular Radial Stratum $\Sigma_{11}$

### Components and Level Sets

The equation $N(\tilde Q)=-q'_t{}^2+|\vec q|^2$ gives the three components.

- $N=-m^2<0$ with $q'_t>0$: the future sheet of the two-sheeted hyperboloid $q'_t=\sqrt{m^2+|\vec q|^2}$, $m>0$.
- $N=-m^2<0$ with $q'_t<0$: the past sheet $q'_t=-\sqrt{m^2+|\vec q|^2}$.
- $N=s^2>0$: the one-sheeted hyperboloid $|\vec q|=\sqrt{s^2+q'_t{}^2}$, $s>0$, connected across $q'_t=0$.

The level sets of $H=q'_t{}^2+|\vec q|^2$ are the three-spheres $H=r^2$. The map
$$
(q'_t,\vec q)\longmapsto \bigl(H,N,\vec n,\operatorname{sgn}q'_t\bigr),
\qquad \vec n=\vec q/|\vec q|\in S^2,
$$
is a diffeomorphism from the two timelike components and from each of the halves $q'_t>0$ and $q'_t<0$ of the spacelike component onto its image in $\{(H,N):H>|N|\}\times S^2\times\{\pm1\}$, with $H+N=2|\vec q|^2$ and $H-N=2q'_t{}^2$ when $H>|N|$; the locus $q'_t=0$ is the single two-sphere $H=N$ with $\vec n\in S^2$.

### Spectrum and Potency

For $\tilde Q=iq'_te_t+\vec q$ the characteristic polynomial has the roots
$$
\eta_\pm=i\bigl(q'_t\pm|\vec q|\bigr).
$$
On $\Sigma_{11}$ the two roots are distinct and non-zero: distinct because $|\vec q|\neq0$, non-zero because $N(\tilde Q)\neq0$. The element is apotent: no non-zero complex multiple is idempotent, unipotent or nilpotent.

The inverse is
$$
\tilde Q^{-1}=\frac{\tilde Q^{\natural}}{N(\tilde Q)}
=\frac{iq'_te_t-\vec q}{-q'_t{}^2+|\vec q|^2},
$$
with $N(\tilde Q)\neq0$ on the stratum.

### Orbits and Boundaries

The congruence group $\mathrm{Sd}_{\tilde Q}(\tilde Q_1)=\tilde Q\tilde Q_1\tilde Q^*$ with $|N(\tilde Q)|=1$ preserves $N$, hence the three components and each level set of $N$; the unitary subgroup preserves $H$. The boundary of $\Sigma_{11}$ in $\mathbb{B}_\Phi$ is the union of the N-null cone $\mathcal{N}_\Phi$ and the imaginary scalar line:
$$
\partial\Sigma_{11}=(\mathcal{N}_\Phi\cup\{0\})\cup i\mathbb{R}e_t,
\qquad
\overline{\Sigma_{11}}=\mathbb{B}_\Phi.
$$

## The N-Regular Non-Radial Stratum $\Sigma_{10}$

### The Line and Its Spectrum

For $\tilde Q=iq'_te_t$ one has
$$
N(\tilde Q)=-q'_t{}^2,\qquad B^2(\tilde Q)=0,\qquad H(\tilde Q)=q'_t{}^2.
$$
The element is invertible exactly when $q'_t\neq0$, with
$$
\tilde Q^{-1}=-\frac{i}{q'_t}e_t.
$$
The characteristic polynomial has the double root
$$
\eta_+=\eta_-=iq'_t.
$$
The element is $iq'_t$ times the identity $e_t$; it is a scaled unipotent with rescaling scalar $1/(iq'_t)$, since $e_t$ is unipotent. The spectrum is non-zero and the element is semisimple, with a repeated root.

### The Double Eigenvalue

The eigenvalue formula $\eta_\pm=i(q'_t\pm|\vec q|)$ collapses on $\Sigma_{10}$ because $|\vec q|=0$: the two roots coincide. The two spectral modes of the N-regular radial cell become one, and the element lies in the centre $\mathbb{C}e_t$ of the algebra. The central line is fixed by the vector conjugations and is the kernel of the antisymmetric plain product: $[\tilde Q,\tilde Q_1]=0$ for every $\tilde Q_1$ when $\tilde Q$ is central.

### Orbits and Boundary

Under the congruence, for $\tilde Q\in\mathbb{B}$,
$$
\mathrm{Sd}_{\tilde Q}(iq'_te_t)=\tilde Q(iq'_te_t)\tilde Q^*=iq'_t\,\tilde Q\tilde Q^*,
$$
which need not lie on the scalar line. When $|N(\tilde Q)|=1$, the orbit of $iq'_te_t$ is the timelike level $N=-q'_t{}^2$: the future sheet for $q'_t>0$ and the past sheet for $q'_t<0$. The unitary subgroup $\tilde Q^*\tilde Q=e_t$ has $\tilde Q\tilde Q^*=e_t$ and fixes the line pointwise. The two half-lines are the two signs of $q'_t$. The boundary in $\mathbb{B}_\Phi$ is the single point $0$:
$$
\partial\Sigma_{10}=\{0\},\qquad \overline{\Sigma_{10}}=\Sigma_{10}\cup\{0\}.
$$

## The N-Null Radial Stratum $\Sigma_{01}$

### The Idempotent Form

For $\tilde Q=iq'_te_t+\vec q$ on the cone with $\vec q\neq0$, put $\vec n=\vec q/q'_t\in S^2$. Then $q'_t=\pm|\vec q|$ and $\vec q=q'_t\vec n$, so
$$
\tilde Q=2iq'_t\,\tilde\Pi_{\mathrm{id},--}(\vec n),
\qquad
\tilde\Pi_{\mathrm{id},--}(\vec n)=\tfrac12(e_t-i\vec n).
$$
The idempotent $\tilde\Pi_{\mathrm{id},--}$ satisfies $\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--}$ and $N(\tilde\Pi_{\mathrm{id},--})=0$; it is rank one and Hermitian. The two sheets differ by the sign of $q'_t$, and $\vec n$ runs over $S^2$.

### The Pure Stratum Is Absent

On the full complex algebra the zero-divisor cone has a pure stratum $Q_t=0$, consisting of square-zero elements. On the material slice $Q_t=iq'_t$, so $Q_t=0$ forces $q'_t=0$, and then $N(\tilde Q)=|\vec q|^2$; the equation $N=0$ forces $\vec q=0$. Hence the pure stratum meets the slice only at the origin, and every non-zero material zero divisor is of idempotent type. There is no non-zero square-zero material element.

### Annihilators and Rank

For $\tilde Q\in\Sigma_{01}$ the left and right annihilators are distinct complex planes with two-sided intersection $\mathbb{C}\tilde Q^{\natural}$. The element has rank one in the matrix image and $N(\tilde Q)=0$; it is not invertible. The congruence action with $|N(\tilde Q)|=1$ preserves each sheet and is transitive on it; the induced action on the direction sphere is the Möbius action of $\mathrm{PSL}_2(\mathbb{C})$. Thus each sheet is a single orbit.

## The N-Null Non-Radial Stratum $\Sigma_{00}$

### The Apex

At $\tilde Q=0$ one has $N(0)=0$, $B^2(0)=0$, $H(0)=0$ and $\mathrm{Kr}(0)=0$. The characteristic polynomial is $\eta^2=0$ with the double root $0$; the element is nilpotent and is the only nilpotent element of the material slice. It is not invertible, its annihilator is the whole algebra, and every congruence operator fixes it.

### The Intersection of the Two Zero Sets

The two walls of the partition are the cone $\{N=0\}$ and the scalar line $\{B^2=0\}$:
$$
\{N=0\}\cap\mathbb{B}_\Phi=\mathcal{N}_\Phi\cup\{0\},
\qquad
\{B^2=0\}\cap\mathbb{B}_\Phi=i\mathbb{R}e_t.
$$
Their intersection is
$$
(\mathcal{N}_\Phi\cup\{0\})\cap i\mathbb{R}e_t=\{0\},
$$
so the apex is the unique point where an N-null radial direction meets the N-regular non-radial line.

### Topology at the Apex

The apex is the only singular point of the material N-null cone: the gradient of $N$ vanishes there and nowhere else on the cone. The link of the cone at the apex is two copies of $S^2$; the complement $\mathbb{B}_\Phi\setminus\{0\}$ is connected, while the cone minus the apex has two components. The apex is a limit of all four strata, and its removal separates the two sheets of $\Sigma_{01}$.

## Limits

The four cells are an algebraic partition of the slice by two quadratic predicates; no dynamics, no metric distance and no physical interpretation of the cells is used. The names "N-regular" and "radial" are the names of the predicates of the general strata article, restricted to the slice, and carry no further meaning here. The bridge identity is an identity in the algebra; it does not endow $\Sigma_{01}$ with a positive cone or a state. The strata are described as semialgebraic subsets of the real slice; the parameters $q'_t$ are not named as energies, frames, masses or times. The topology of the cone and of the apex is in the squaring-and-topology article.

## Summary

With $N=-q'_t{}^2+|\vec q|^2$ and $B^2=|\vec q|^2$, the material slice splits into $\Sigma_{11}$ (dimension $4$, three components), $\Sigma_{10}$ (dimension $1$, two half-lines), $\Sigma_{01}$ (dimension $3$, two cone sheets) and $\Sigma_{00}$ (the origin). Multiplication by the central $i$ negates both predicates and preserves the stratum indices, and on the cone $\tilde Q=2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$ with $q'_t=\pm|\vec q|$.

- $\Sigma_{11}$ is the open dense complement of the N-null cone and the scalar line. It has three components (the two sheets of $N=-m^2<0$ and the one-sheeted hyperboloid $N=s^2>0$), the chart $(H,N,\vec n,\operatorname{sgn}q'_t)$ on each half $q'_t>0$ and $q'_t<0$, and invertible apotent elements with distinct non-zero eigenvalues $\eta_\pm=i(q'_t\pm|\vec q|)$ and inverse $\tilde Q^{\natural}/N(\tilde Q)$.
- $\Sigma_{10}$ is the punctured line $i\mathbb{R}^{\times}e_t$, two half-lines, with $N=-q'_t{}^2$, $H=q'_t{}^2$, $B^2=0$, inverse $-iq'_t{}^{-1}e_t$, double eigenvalue $iq'_t$. It is central and scaled unipotent; the unitary subgroup fixes it and the full congruence orbit is the timelike sheet of $N=-q'_t{}^2$.
- $\Sigma_{01}$ is the material N-null cone minus the apex, two sheets $\mathbb{R}_{>0}\times S^2$. Every point is $2iq'_t\tilde\Pi_{\mathrm{id},--}(\vec n)$, has $N=0$, rank one, zero divisor, two-sided annihilator $\mathbb{C}\tilde Q^{\natural}$; there is no non-zero square-zero element in the slice. The congruence action with $|N(\tilde Q)|=1$ is transitive on each sheet.
- $\Sigma_{00}=\{0\}$ is the origin, the unique nilpotent element and the unique singular apex, with double eigenvalue $0$; it is the intersection of the two zero walls.

## Summary of Notation

| symbol | meaning |
|---|---|
| $N$ | $Q_t^2+Q_x^2+Q_y^2+Q_z^2$; on the slice $-q'_t{}^2+|\vec q|^2$ |
| $B^2$ | $Q_x^2+Q_y^2+Q_z^2$; on the slice $|\vec q|^2$ |
| $\Sigma_{11},\Sigma_{10},\Sigma_{01},\Sigma_{00}$ | the four strata |
| $H$ | $q'_t{}^2+|\vec q|^2$ |
| $\eta_\pm$ | the roots $i(q'_t\pm|\vec q|)$ on $\Sigma_{11}$; $iq'_t$ on $\Sigma_{10}$; $0$ on $\Sigma_{00}$ |
| $\tilde\Pi_{\mathrm{id},--}(\vec n)$ | $\tfrac12(e_t-i\vec n)$, rank-one Hermitian idempotent |
| $i\Sigma$ | stratum map to $\mathbb{B}_\Psi$ |

## Further Reading

- [Material Theory: The Material Sector of a General Algebra](material-theory-the-material-sector-of-a-general-algebra.html). The general wing whose finite-dimensional sector theory this series instantiates.
- [Introduction to the Four Strata of N-Regularity and Radiality](introduction-to-the-four-strata-of-n-regularity-and-radiality.html). The predicates and the partition in the algebra.
- [The Spin-One Anti-Hermitian Subspace and the N-Regular Split](the-spin-one-anti-hermitian-subspace-and-the-n-regular-split.html). The N-regular split.
- [The Spin-One Anti-Hermitian Subspace and the Radial Split](the-spin-one-anti-hermitian-subspace-and-the-radial-split.html). The radial split.
- [The Spin-One Anti-Hermitian Subspace and the N-Regular and Radial Strata](the-spin-one-anti-hermitian-subspace-and-the-n-regular-and-radial-strata.html). The N-regular and radial strata.
- [N-Null Elements in the Biquaternion Algebra: Zero Divisors](n-null-elements-in-the-biquaternion-algebra-zero-divisors.html). The cone and its elements.
- [The Scalar $N$ and the Annihilators in the Biquaternion Algebra](the-scalar-n-and-the-annihilators-in-the-biquaternion-algebra.html). The annihilators of the cone.
- [The Congruence Group, the Operators and the Orbits of the Material Sector](material-theory-congruence-group-operators-and-orbits.html). The group action on the components.
- [The Squaring Map, the Level Sets of $N$ and the Topology of the N-Null Cone in the Material Sector](material-theory-squaring-map-and-level-sets-of-n.html). The level sets and the topology of the cone.
- [The N-Regular Radial Stratum in the Material Sector: Apotent Elements](the-n-regular-radial-stratum-in-the-material-sector-apotent-elements.html). The detailed article for the cell $\Sigma_{11}$: the three components, the sign split and the congruence.
- [The N-Regular Non-Radial Stratum in the Material Sector: Scaled Unipotent Elements](the-n-regular-non-radial-stratum-in-the-material-sector-scaled-unipotent-elements.html). The detailed article for the cell $\Sigma_{10}$: the punctured imaginary scalar line.
- [The N-Null Radial Stratum in the Material Sector: Scaled Idempotent Elements](the-n-null-radial-stratum-in-the-material-sector-scaled-idempotent-elements.html). The detailed article for the cell $\Sigma_{01}$: the punctured N-null cone and the rank-one idempotents.
- [The N-Null Non-Radial Stratum in the Material Sector: Nilpotent Elements](the-n-null-non-radial-stratum-in-the-material-sector-nilpotent-elements.html). The detailed article for the cell $\Sigma_{00}$: the origin.
