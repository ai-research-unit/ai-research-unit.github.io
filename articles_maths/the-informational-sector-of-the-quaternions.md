# __The Informational Sector of the Quaternions__

## Introduction

This article computes the informational sector of the quaternion algebra $\mathbb H$ with its conjugation. It is the instance of the finite-dimensional theory at the four-dimensional real division algebra $\mathbb H$; the general definitions are in [The Informational Sector of an Algebra with Involution](the-informational-sector-of-an-algebra-with-involution.html) and [States and the Positive Cone of the Informational Sector](states-and-the-positive-cone-of-the-informational-sector.html). The algebra is [Quaternion Algebra](quaternion-algebra.html); the companion instances are [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html) and [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html); the material counterpart is [The Quaternion Material Sector](the-quaternion-material-sector.html).

## The Algebra and Its Sector

Let $\mathbb H=\mathbb R\oplus\mathbb R^{3}$ with the conjugation $q\mapsto q^{\natural}=q_t-\vec q$ as involution. Then
$$
\mathbb H^{+}=\mathbb R,\qquad \mathbb H^{-}=\operatorname{Im}\mathbb H\cong\mathbb R^{3}.
$$
The positive cone of $\mathbb H^{+}$ is $\mathbb R_{\ge0}$ and the order unit is $1$. The canonical trace is $\tau(q)=\operatorname{Re}(q)=q_t$, with $\tau(1)=1$; a state is $\rho\in\mathbb R_{\ge0}$ with $\rho=1$, so the state space is a **single point**. The only idempotents in $\mathbb H^{+}$ are $0$ and $1$, and the only spectral resolution of a state is the trivial one; the entropy vanishes on the unique state.

**Consequence.** The information theory of the quaternion algebra with its conjugation is trivial: one state, entropy $0$, and the only channel is the identity. The reason is structural: $\mathbb H$ is a division algebra, its only idempotents are $0$ and $1$, and its Hermitian sector is commutative of dimension one. The matrix-block hypothesis of the finite-dimensional theory fails: $\mathbb H$ contains no matrix block $M_n(\mathbb C)$, $M_n(\mathbb R)$ or $M_n(\mathbb H)$ with a nontrivial Hermitian sector beyond scalars. A richer theory appears only after complexification, $\mathbb H\otimes_{\mathbb R}\mathbb C=\mathbb B\cong M_2(\mathbb C)$, which is the biquaternion algebra; see [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html).

**The material complement.** The anti-fixed space $\mathbb H^{-}=\operatorname{Im}\mathbb H$ carries the cross-product Lie algebra $\mathfrak{su}(2)\cong\mathfrak{so}(3)$ and a positive definite algebra norm; its theory is [The Quaternion Material Sector](the-quaternion-material-sector.html).

**Tensor products.** $\mathbb H\otimes_{\mathbb R}\mathbb H\cong M_4(\mathbb R)$ as real algebras, so the tensor product of two quaternion algebras is not a quaternion algebra and its Hermitian sector depends on the chosen involution.

## Summary

The quaternion algebra $\mathbb H$ with its conjugation has informational sector $\mathbb H^{+}=\mathbb R$ of real dimension $1$, positive cone $\mathbb R_{\ge0}$, order unit $1$, canonical trace $q_t$, and a single state; the associated information theory is trivial because $\mathbb H$ is a division algebra with no nontrivial idempotents. The nontrivial layer appears after complexification to the biquaternion algebra $\mathbb B\cong M_2(\mathbb C)$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb H$ | the quaternion algebra |
| ${}^{\natural}$ | quaternion conjugation |
| $\mathbb H^{+}=\mathbb R$ | informational sector |
| $\mathbb H^{-}=\operatorname{Im}\mathbb H$ | material sector |
| $\tau(q)=q_t$ | canonical trace |
| $\mathbb B=\mathbb H\otimes_{\mathbb R}\mathbb C$ | the biquaternion algebra |

## Further Reading

- [Quaternion Algebra](quaternion-algebra.html). The algebra and its product.
- [The Quaternion Material Sector](the-quaternion-material-sector.html). The complementary sector $\operatorname{Im}\mathbb H$.
- [The Informational Sector of the Split Quaternions](the-informational-sector-of-the-split-quaternions.html). The split companion.
- [The Informational Sector of the Biquaternions](the-informational-sector-of-the-biquaternions.html). The complexification and the nontrivial instance.
- [The Requirements for an Algebraic Structure in Finite Dimensions to Bear a Complex Information Theory](the-requirements-for-an-algebraic-structure-in-finite-dimensions-to-bear-a-complex-information-theory.html). The structural reasons for the triviality.
