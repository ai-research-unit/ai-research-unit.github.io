# __The Four Sector Invariants and the Two Norms__

## Introduction

For a cyclic trace $\tau$ and a multiplicative norm $N$ the involution group $U_\sigma$ fixes both functions, and the restrictions of the two functions to the two sectors give four invariant functions. This article isolates that count, states that the four are two readings on two sectors and not four independent numbers, distinguishes the invariant norm $N$ of the identity from the positive definite norm $H$ of the standing setting, and records which of the two groups $U_\sigma$ and $G_N$ fixes which reading. The four invariants use $\tau$ and $N$ only; neither $H$ nor the companions $P$, $\mathrm{Kr}$ enter them.

**Conventions.** $(A,\sigma)$ is a finite-dimensional unital associative real algebra with involution, $A^{\pm}$ are its sectors, $N$ is a non-degenerate quadratic form and $H$ is a positive definite quadratic form. The reduced polynomial of a degree-two element is $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$, with $\nu(x)=N(x)$ when the reduced norm is the multiplicative form $N$. Under (trace) $\tau$ is a cyclic linear functional with companion $P(x,y)=\tau(xy)$; under (N-mult) $N(xy)=N(x)N(y)$ with $N(1)=1$; under (H-iso) $\sigma$ is an isometry of $H$, and under (H-compat) $H(xy,z)=H(y,\sigma(x)z)$. The groups are $U_\sigma=\{u\in A^{\times}:u\sigma(u)=1\}$ and $G_N=\{g\in A^{\times}:|N(g)|=1\}$.

## The Four Functions

**Proposition (the four sector invariants).** Suppose (trace) and (N-mult) hold with $N(1)=1$. For $u\in U_\sigma$ the similarity $\mathrm{Ad}_u(x)=ux\sigma(u)$ fixes the sectors and
$$
\tau(\mathrm{Ad}_u x)=\tau(x),\qquad N(\mathrm{Ad}_u x)=N(x)\qquad(x\in A).
$$
Hence the four restrictions
$$
\tau|_{A^{+}},\qquad \tau|_{A^{-}},\qquad N|_{A^{+}},\qquad N|_{A^{-}}
$$
are invariant under every $\mathrm{Ad}_u$.

*Proof.* Sector preservation, the cyclic identity and the norm identity are those of [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html); the restriction of an invariant function to an invariant subspace is invariant. $\square$

**The count.** The word *four* counts two functions on two sectors. The reduced polynomial of a degree-two element has two coefficients, $\tau$ and $\nu$; the characteristic polynomial of a degree-$d$ element has $d$ coefficients, and a conjugation preserves all of them. The count in degree $d$ is therefore $2d$ functions, and *four* is the degree-two value. Nor are the four independent numbers: two functions are read on the same element on two subspaces that decompose $A$, and when the reduced norm is the multiplicative $N$ the second reading is fixed by a larger group than the first.

**The two readings.** The two functions are of different kinds. $\tau$ is linear in the element, additive for a sum, and reads the trace coefficient; $N$ is quadratic, multiplicative for a product, and reads the product of the spectrum. In the degree-two case with $\nu=N$ they are the two coefficients of $p_x(\eta)$, the sum and the product of the two roots. In the real standing setting, with the reduced coefficients central and fixed by $\sigma$, the trace coefficient vanishes on $A^{-}$, so the trace reading degenerates there; in a complexified centre such as $\mathbb C$ with conjugation the trace coefficient can be real on $A^{+}$ and purely imaginary on $A^{-}$, and both readings survive on both sectors.

## The Two Norms

The standing setting carries two quadratic forms, the non-degenerate $N$ and the positive definite $H$. They are different data with different roles:

| form | assumptions | role | what it is not assumed to be |
| --- | --- | --- | --- |
| $N$ | non-degenerate; multiplicative under (N-mult) | the norm of the invariant identity, of the spectrum and of the four sector invariants | positive definite; real-valued; free of a null set |
| $H$ | positive definite; $\sigma$-invariant under (H-iso); compatible under (H-compat) | the positive definite norm: distance, topology, Cauchy–Schwarz | multiplicative; the function fixed by the invariant identity |

**Proposition (the two norms are separate data).** The general theory assumes neither that $H$ is multiplicative, nor that $N$ is positive definite, nor that $H$ is a function of $N$. If $N$ takes non-real values on real elements or vanishes at a non-zero element, then $N$ is not a norm in the sense of the topology and no positive distance is built from it; the positive definite norm of the theory is the square root of $H$.

*Proof.* If $N(x)$ is not real and non-negative for every $x$, its square root is not a real norm; if $N(x_0)=0$ for some $x_0\ne0$, no function of $N$ vanishing there is positive definite, and none defines a distance. The positive definite form of the standing setting is $H$, and the reading of $N$ as a norm is the algebraic reading, not the topological one. $\square$

**What the invariants use.** The four functions above use $\tau$ and $N$ only; they need neither $H$ nor the companions $P$ and $\mathrm{Kr}$. The word *norm* in *the four sector invariants* is the algebraic norm $N$; it is not the positive definite norm $H$, and the two are not interchanged.

## The Two Groups

**Proposition (which group fixes which reading).** Assume (N-mult) with $N(1)=1$ and the matching (N-iso). Then $U_\sigma\subseteq G_N$. Every $g\in G_N$ preserves $N$ and the two restrictions $N^{\pm}$; the trace $\tau$ is preserved by the congruence $C_g(x)=gx\sigma(g)$ exactly when $\tau(zh)=\tau(z)$ for all $z$, where $h=\sigma(g)g$, and in the non-degenerate trace pairing exactly when $g\in U_\sigma$.

*Proof.* [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html). $\square$

The two readings therefore differ in the group that fixes them: the trace reading is fixed by the smaller group $U_\sigma$, the norm reading by the larger group $G_N$. The difference uses no positive form and no companion; it is a statement about $\tau$, $N$ and the two groups.

## What the Four Do Not Give

- **No four independent numbers.** The four are two functions on two sectors; a statement that needs a value must name the function and the sector.
- **No positive distance** when $N$ is indefinite or complex-valued: the distance is the one from $H$.
- **No additivity of the norm.** $\tau$ is additive for a sum and $N$ is multiplicative for a product, so $N(x+y)=N(x)+N(y)+2b_N(x,y)$: a norm of a sum carries a cross term.
- **No companion.** $P$ and $\mathrm{Kr}$ are separate companions, present under (trace) and (fs); they are not part of the four functions.

## Instances

**The matrix algebra.** For $A=M_2(\mathbb C)$ with $\sigma$ the conjugate transpose, $\tau=\operatorname{tr}$ and $N=\det$; the centre is $\mathbb C$ with conjugation, so the trace reading is real on the Hermitian sector and purely imaginary on the skew-Hermitian sector, and both readings survive on both sectors. The positive definite form is $H(X,Y)=\operatorname{tr}(X^{*}Y)$.

**The real quaternion algebra.** For $A=\mathbb H$ with $\sigma$ the quaternion conjugation, $A^{+}=\mathbb R$ and $A^{-}=\operatorname{Im}\mathbb H$; $\tau(x)=2\operatorname{Re}x$ vanishes on $A^{-}$, so only the norm reading survives there, and $N=\operatorname{nr}$ is positive definite on the whole of $\mathbb H$.

**The biquaternion algebra.** For $A=\mathbb B$ with $\sigma={}^{*}$, $N=\langle\cdot\rangle_\natural$ and $H=\langle\cdot\rangle_*$; the instance is [The Four Sector Invariants and the Two Norms on Biquaternions](synthesis-the-four-sector-invariants-and-the-two-norms.html).

## Summary

For $u\in U_\sigma$ the similarity $\mathrm{Ad}_u$ fixes $\tau$ and $N$; when both restrict to both sectors, the two functions on the two sectors give the four functions $\tau|_{A^\pm}$, $N|_{A^\pm}$. The four are two readings on two sectors, the degree-two value of the count $2d$; the linear reading $\tau$ is fixed by the smaller group $U_\sigma$ and the quadratic reading $N$ by the larger group $G_N$. The standing setting carries two quadratic forms as separate data: the non-degenerate, possibly indefinite or complex, $N$ of the invariant identity, and the positive definite $H$ that carries the distance and the topology. The four functions use $\tau$ and $N$ only and need neither $H$ nor the companions; when $N$ is indefinite or complex it supplies no distance, and the positive distance is the one from $H$.

## Summary of Notation

| symbol | meaning |
| --- | --- |
| $\tau$, $N$ | the cyclic trace and the multiplicative norm; the two functions of the four invariants |
| $\nu$ | the reduced norm, equal to $N$ when the reduced norm is multiplicative |
| $H$ | the positive definite form, separate from $N$ |
| $p_x(\eta)=\eta^{2}-\tau(x)\eta+\nu(x)$ | reduced polynomial of a degree-two element |
| $U_\sigma=\{u:u\sigma(u)=1\}$ | the involution group |
| $G_N=\{g:|N(g)|=1\}$ | the unit-norm congruence group |
| $\tau|_{A^\pm},N|_{A^\pm}$ | the four sector invariants |

## Further Reading

- [The Invariant Identity and the Two Sectors](the-invariant-identity-and-the-two-sectors.html). The identity and its four sector invariants.
- [The Spectrum and the Symmetric Functions on the Two Sectors](the-spectrum-and-symmetric-functions-on-the-two-sectors.html). The reduced polynomial and its two coefficients.
- [The Forms and Norms of the Two Sectors Compared](the-forms-and-norms-of-the-two-sectors-compared.html). The restrictions of $N$ and $H$ and the companions.
- [Unitary Similarity and Congruence on the Two Sectors](unitary-similarity-and-congruence-on-the-two-sectors.html). The two groups and the preservation table.
- [The Standing Hypotheses](the-standing-hypotheses.html). (N-mult), (H-iso), (H-compat), (trace) and (fs).
- [The Four Sector Invariants and the Two Norms on Biquaternions](synthesis-the-four-sector-invariants-and-the-two-norms.html). The biquaternion instance.
