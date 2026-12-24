# __The Informational Sector of the Matrix Algebras__

## Introduction

This article is the instance of the finite-dimensional theory at the matrix algebras $M_n(\mathbb C)$, $M_n(\mathbb R)$ and $M_n(\mathbb H)$. It records the informational sector, the positive cone, the trace and the state space in each case and points to the matrix-algebra articles of the corpus. The general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html).

## The Complex Matrix Algebra

Let $A=M_n(\mathbb C)$ with the conjugate-transpose involution $a^{*}=a^{\dagger}$. Then
$$
A^{+}=\mathrm{Herm}_n(\mathbb C),\qquad \dim_{\mathbb R}A^{+}=n^{2},\qquad \dim_{\mathbb C}A=n^{2},
$$
the positive cone $C_+$ is the cone of positive semidefinite Hermitian matrices, and the canonical trace is $\tau(a)=\operatorname{tr}(a)$, with $\tau(1)=n$. A state is a **density matrix**: $\rho\in\mathrm{Herm}_n(\mathbb C)$, $\rho\ge0$, $\operatorname{tr}\rho=1$. The pure states are the rank-one projections $|\psi\rangle\langle\psi|$; the minimal projections are all rank-one projections, and $\tau(e)=1$ for each. The spectral theorem is the unitary diagonalisation of Hermitian matrices. The entropy is $S(\rho)=-\operatorname{tr}(\rho\log\rho)$ with $0\le S(\rho)\le\log n$. The quantum layer is present for $n\ge2$.

**Tensor products.** $M_n(\mathbb C)\otimes_{\mathbb C}M_m(\mathbb C)\cong M_{nm}(\mathbb C)$, and the Hermitian slice of the complex tensor product is the real tensor product of the Hermitian slices: $\mathrm{Herm}_{nm}(\mathbb C)=\mathrm{Herm}_n(\mathbb C)\otimes_{\mathbb R}\mathrm{Herm}_m(\mathbb C)$.

## The Real Matrix Algebra

Let $A=M_n(\mathbb R)$ with the transpose involution $a^{*}=a^{\mathsf T}$. Then
$$
A^{+}=\mathrm{Sym}_n(\mathbb R),\qquad \dim_{\mathbb R}A^{+}=\frac{n(n+1)}2,
$$
$C_+$ is the cone of positive semidefinite real symmetric matrices, and the canonical trace is the matrix trace, with $\tau(1)=n$. A state is a real symmetric positive semidefinite matrix of trace one; the pure states are $vv^{\mathsf T}$ for unit vectors $v\in\mathbb R^{n}$. The entropy is $S(\rho)=-\operatorname{tr}(\rho\log\rho)$, with $0\le S(\rho)\le\log n$. The quantum layer is present for $n\ge2$, the smallest case being $M_2(\mathbb R)$, the split-quaternion algebra with its positive involution (see [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html)).

**Tensor products.** $M_n(\mathbb R)\otimes_{\mathbb R}M_m(\mathbb R)\cong M_{nm}(\mathbb R)$. The Hermitian slice of a real tensor product is not the tensor product of the slices:
$$
(A\otimes_{\mathbb R}B)^{+}=(A^{+}\otimes_{\mathbb R}B^{+})\oplus(A^{-}\otimes_{\mathbb R}B^{-}),
$$
because the involution of the product is $\sigma\otimes\sigma$ and not $\sigma\otimes\operatorname{id}$.

## The Quaternionic Matrix Algebra

Let $A=M_n(\mathbb H)$ with the conjugate-transpose involution $a^{*}=a^{\dagger}$ (quaternionic conjugation of the entries). As a real algebra, $M_n(\mathbb H)$ is a simple finite-dimensional real $\mathrm{C}^{*}$-algebra with one irreducible module $\mathbb H^{n}$. Then
$$
A^{+}=\mathrm{Herm}_n(\mathbb H),\qquad \dim_{\mathbb R}A^{+}=n(2n-1),
$$
the positive cone is the cone of quaternionic Hermitian positive semidefinite matrices, and the canonical trace is $\tau(a)=\sum_i\operatorname{Re}(a_{ii})$, with $\tau(1)=n$ and $\tau(e)=1$ for every minimal projection (a rank-one quaternionic projection). A state is a quaternionic Hermitian positive semidefinite matrix of trace one. The spectral theorem holds for quaternionic Hermitian matrices (the eigenvalues are real and may be taken in a canonical form; the diagonalisation uses unitary quaternionic matrices). The entropy is $-\tau(\rho\log\rho)$ with $0\le S(\rho)\le\log n$.

**Complexification.** $M_n(\mathbb H)\otimes_{\mathbb R}\mathbb C\cong M_{2n}(\mathbb C)$ as complex algebras. The involution complexifies as well and becomes a positive involution on $M_{2n}(\mathbb C)$, conjugate to the conjugate-transpose involution; its fixed space is $\mathrm{Herm}_{2n}(\mathbb C)$ up to that conjugation, of real dimension $4n^{2}$. The complexification of the Hermitian slice $\mathrm{Herm}_n(\mathbb H)$ is the proper complex subspace $\mathrm{Herm}_n(\mathbb H)\otimes_{\mathbb R}\mathbb C$ of complex dimension $n(2n-1)$, and it is not $\mathrm{Herm}_{2n}(\mathbb C)$.

## The Minimal Case

Among the complex matrix algebras, $M_2(\mathbb C)$ is the smallest with the quantum layer ($n\ge2$). Its informational sector $\mathrm{Herm}_2(\mathbb C)$ has real dimension $4$ and is the sector of the biquaternion algebra; see [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The general requirements, the classification and the minimality statement are in [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html).

## Summary of Notation

| Algebra | Involution | $A^{+}$ | $\dim_{\mathbb R}A^{+}$ | Trace |
|---|---|---|---|---|
| $M_n(\mathbb C)$ | conjugate transpose | $\mathrm{Herm}_n(\mathbb C)$ | $n^{2}$ | matrix trace |
| $M_n(\mathbb R)$ | transpose | $\mathrm{Sym}_n(\mathbb R)$ | $n(n+1)/2$ | matrix trace |
| $M_n(\mathbb H)$ | quaternionic conjugate transpose | $\mathrm{Herm}_n(\mathbb H)$ | $n(2n-1)$ | real part of the matrix trace |

## Further Reading

- [The Matrix Algebras Material Sector](the-matrix-algebras-material-sector.html). The complementary material sector of the matrix algebras.
- [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The general definitions.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The case $n=2$.
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html). The case $\mathbb H$.
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The case $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$.
