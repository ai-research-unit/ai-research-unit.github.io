# __The Informational Sector of the Split Quaternions__

## Introduction

This article computes the informational sector of the split-quaternion algebra $\mathbb H_{\mathrm{spl}}$ with its positive involution. It is the instance of the finite-dimensional theory at the split-quaternion algebra, equivalently the real matrix algebra $M_2(\mathbb R)$; the general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html). The algebra is [Split-Quaternion Algebra](split-quaternion-algebra.html) and its three involutions are [Split-Quaternion Involution Lattice](split-quaternion-involution-lattice.html). The companions are [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html), [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html) and [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html); the material counterpart is [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html).

## The Algebra and Its Positive Involution

Let $\mathbb H_{\mathrm{spl}}$ be the split-quaternion algebra with basis $1,\vec e_x,\vec e_y,\vec e_z$ and
$$
\vec e_x^{2}=-1,\qquad \vec e_y^{2}=+1,\qquad \vec e_z=\vec e_x\vec e_y=-\vec e_y\vec e_x.
$$
It is isomorphic as a real algebra to $M_2(\mathbb R)$. The algebra carries three involutions: the natural conjugation ${}^{\natural}$, the principal involution $\alpha$ and the reversal $\rho$; they form the Klein four-group, as in [Split-Quaternion Involution Lattice](split-quaternion-involution-lattice.html). The **positive involution is the reversal $\rho$**: its fixed space is $\operatorname{span}\{1,\vec e_x,\vec e_y\}$ of dimension $3$, its anti-fixed space is $\operatorname{span}\{\vec e_z\}$ of dimension $1$, and under $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ the reversal is the transpose. The natural conjugation has fixed space only $\operatorname{span}\{1\}$ and is not positive: it sends $\vec e_x$ to $-\vec e_x$ and $\vec e_x^{\natural}\vec e_x=(-1)$ in the natural cone.

With the positive involution $\rho$,
$$
\mathbb H_{\mathrm{spl}}^{+}\cong\mathrm{Sym}_2(\mathbb R),\qquad \dim_{\mathbb R}\mathbb H_{\mathrm{spl}}^{+}=3,
$$
the positive cone is the cone of positive semidefinite real symmetric matrices of size two, and the canonical trace is the matrix trace, with $\tau(1)=2$ and $\tau(e)=1$ for every minimal projection. A state is a $2\times2$ real symmetric positive semidefinite matrix of trace one; the state space is a disc (the real Bloch disc), the pure states are the rank-one real projections $vv^{\mathsf T}$ for unit $v\in\mathbb R^2$, and the entropy is $S(\rho)=-\operatorname{tr}(\rho\log\rho)$, with $0\le S(\rho)\le\log2$. This is the informational sector of the smallest real matrix algebra $M_2(\mathbb R)$; compare the complex case [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html).

## Complexification

$\mathbb H_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb B$. Thus both the quaternion algebra and the split-quaternion algebra complexify to the biquaternion algebra. The complexification of the real vector space $\mathbb H_{\mathrm{spl}}^{+}=\mathrm{Sym}_2(\mathbb R)$ is $\mathrm{Sym}_2(\mathbb C)$ of complex dimension $3$; it is not the biquaternion Hermitian sector $\mathrm{Herm}_2(\mathbb C)$ of real dimension $4$, which is the fixed space of the conjugate-transpose involution on $M_2(\mathbb C)$. The real-type sector and the complex Hermitian sector are distinct instances.

## Summary

The split-quaternion algebra $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ with the positive involution $\rho$ (the reversal, the transpose in the matrix model) has informational sector $\mathbb H_{\mathrm{spl}}^{+}\cong\mathrm{Sym}_2(\mathbb R)$ of real dimension $3$, positive cone the positive semidefinite real symmetric matrices, canonical trace the matrix trace with $\tau(1)=2$, and state space the real Bloch disc with pure states $vv^{\mathsf T}$ and entropy $0\le S\le\log2$. It is the minimal real-type algebra with a nontrivial quantum layer. The split-quaternion algebra complexifies to the biquaternion algebra, but $\mathrm{Sym}_2(\mathbb R)\otimes_{\mathbb R}\mathbb C=\mathrm{Sym}_2(\mathbb C)$ is not the biquaternion Hermitian sector.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb H_{\mathrm{spl}}$ | split-quaternion algebra, $\cong M_2(\mathbb R)$ |
| $\rho$ | the reversal, the positive involution |
| $\mathbb H_{\mathrm{spl}}^{+}=\operatorname{span}\{1,\vec e_x,\vec e_y\}$ | informational sector, $\cong\mathrm{Sym}_2(\mathbb R)$ |
| $\mathbb H_{\mathrm{spl}}^{-}=\operatorname{span}\{\vec e_z\}$ | material sector |
| $\tau$ | matrix trace, $\tau(1)=2$ |
| $S(\rho)=-\operatorname{tr}(\rho\log\rho)$ | entropy, $0\le S\le\log2$ |

## Further Reading

- [Split-Quaternion Algebra](split-quaternion-algebra.html). The algebra and its matrix model.
- [Split-Quaternion Involution Lattice](split-quaternion-involution-lattice.html). The three involutions and the positive one.
- [The Split-Quaternion Material Sector](the-split-quaternion-material-sector.html). The material sector for the symplectic involution, $\mathfrak{sl}_2(\mathbb R)$; under the positive involution used here the anti-fixed space is $\operatorname{span}\{\vec e_z\}$ of dimension one.
- [The Informational Sector of the Quaternions](the-informational-sector-of-the-quaternions.html). The division-algebra companion.
- [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html). The matrix family, including $M_2(\mathbb R)$.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The complexification.
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The real-type comparison.
