# __The Informational Sector of the Quaternions and Split Quaternions__

## Introduction

This article computes the informational sector of the quaternion algebra $\mathbb H$ and of the split-quaternion algebra $\mathbb H_{\mathrm{spl}}$, each with its positive involution. It is the instance of the finite-dimensional theory at the two four-dimensional real algebras; the definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html). The quaternion algebra is [Quaternion Algebra](quaternion-algebra.html) and the split-quaternion algebra is [Split-Quaternion Algebra](split-quaternion-algebra.html).

## The Quaternions

Let $\mathbb H=\mathbb R\oplus\mathbb R^{3}$ with the conjugation $q\mapsto\bar q=q_t-\vec q$ as involution. Then
$$
\mathbb H^{+}=\mathbb R,\qquad \mathbb H^{-}=\operatorname{Im}\mathbb H\cong\mathbb R^{3}.
$$
The positive cone of $\mathbb H^{+}$ is $\mathbb R_{\ge0}$ and the order unit is $1$. The canonical trace is $\tau(q)=\operatorname{Re}(q)=q_t$, with $\tau(1)=1$; a state is $\rho\in\mathbb R_{\ge0}$ with $\rho=1$, so the state space is a **single point**.

**Consequence.** The information theory of the quaternion algebra with its conjugation is trivial: one state, entropy $0$, and the only channel is the identity. The reason is structural: $\mathbb H$ is a division algebra, its only idempotents are $0$ and $1$, and its Hermitian sector is commutative of dimension one. The matrix-block hypothesis of the finite-dimensional theory fails: $\mathbb H$ contains no block $M_n(\mathbb C)$, $M_n(\mathbb R)$ or $M_n(\mathbb H)$ with a nontrivial Hermitian sector beyond scalars. A richer theory appears only after complexification, $\mathbb H\otimes_{\mathbb R}\mathbb C=\mathbb B\cong M_2(\mathbb C)$, which is the biquaternion algebra; see [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html).

**Tensor products.** $\mathbb H\otimes_{\mathbb R}\mathbb H\cong M_4(\mathbb R)$ (as real algebras), so the tensor product of two quaternion algebras is not a quaternion algebra and its Hermitian sector depends on the chosen involution.

## The Split Quaternions

Let $\mathbb H_{\mathrm{spl}}$ be the split-quaternion algebra with basis $1,\vec e_x,\vec e_y,\vec e_z$ and
$$
\vec e_x^{2}=-1,\qquad \vec e_y^{2}=+1,\qquad \vec e_z=\vec e_x\vec e_y=-\vec e_y\vec e_x.
$$
It is isomorphic as a real algebra to $M_2(\mathbb R)$. The algebra carries three involutions: the natural conjugation ${}^{\natural}$, the principal involution $\alpha$ and the reversal $\rho$; they form the Klein four-group, as in [Split-Quaternion Involution Lattice](split-quaternion-involution-lattice.html). The **positive involution is the reversal $\rho$**: its fixed space is $\operatorname{span}\{1,\vec e_x,\vec e_y\}$ of dimension $3$, its anti-fixed space is $\operatorname{span}\{\vec e_z\}$ of dimension $1$, and under $\mathbb H_{\mathrm{spl}}\cong M_2(\mathbb R)$ the reversal is the transpose. The natural conjugation has fixed space only $\operatorname{span}\{1\}$ and is not positive: it sends $\vec e_x$ to $-\vec e_x$ and $\vec e_x^{\natural}\vec e_x=(-1)$ in the natural cone.

With the positive involution $\rho$,
$$
\mathbb H_{\mathrm{spl}}^{+}\cong\mathrm{Sym}_2(\mathbb R),\qquad \dim_{\mathbb R}\mathbb H_{\mathrm{spl}}^{+}=3,
$$
the positive cone is the cone of positive semidefinite real symmetric matrices of size two, and the canonical trace is the matrix trace, with $\tau(1)=2$ and $\tau(e)=1$ for every minimal projection. A state is a $2\times2$ real symmetric positive semidefinite matrix of trace one; the state space is a disc (the real Bloch disc), the pure states are the rank-one real projections, and the entropy satisfies $0\le S(\rho)\le\log2$. This is the informational sector of the smallest real matrix algebra $M_2(\mathbb R)$; compare the complex case [The Informational Sector of the Matrix Algebras](the-informational-sector-of-the-matrix-algebras.html).

**Complexification.** $\mathbb H_{\mathrm{spl}}\otimes_{\mathbb R}\mathbb C\cong M_2(\mathbb C)\cong\mathbb B$. Thus both the quaternion algebra and the split-quaternion algebra complexify to the biquaternion algebra; the quaternion algebra complexifies the trivial sector $\mathbb R$, the split quaternion algebra complexifies the three-dimensional sector $\mathrm{Sym}_2(\mathbb R)$.

## Summary of Notation

| Algebra | Positive involution | $A^{+}$ | $\dim_{\mathbb R}A^{+}$ | States |
|---|---|---|---|---|
| $\mathbb H$ | conjugation | $\mathbb R$ | $1$ | a single point |
| $\mathbb H_{\mathrm{spl}}$ | reversal $\rho$ | $\operatorname{span}\{1,\vec e_x,\vec e_y\}$ | $3$ | positive symmetric $2\times2$ matrices of trace one |

## Further Reading

- [Quaternion Algebra](quaternion-algebra.html). The quaternion algebra.
- [Split-Quaternion Algebra](split-quaternion-algebra.html). The split-quaternion algebra.
- [Split-Quaternion Involution Lattice](split-quaternion-involution-lattice.html). The three involutions and the positive one.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The complexification of both algebras.
