# __Quaternion-State Tomography and Frame Operators__

----> <a href="../articles_physics_simplified/quaternion-state-tomography-and-frame-operators_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

A tomography reconstructs a state from measurements; the finite-dimensional linear problem is $y=A x+\digamma_{\mathrm{noi}}$ with the measurement matrix $A$ and the **frame operator** $S=A^{\mathsf T}A$. The quaternion (or reduced-biquaternion) state $x\in\mathbb H$ has four real components; the measurements are projections along directions $a_j$ (the measurement vectors), and the design question is the invertibility of $S$.

This article states the frame operator, the reconstruction, the invertibility criterion and the worked numbers; the signal-processing background is *Quaternion and Reduced-Biquaternion Signal Processing*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Frame Operator

**Definition.** With the measurement vectors $a_1,\dots,a_K\in\mathbb R^4$ the **frame operator** is $S=\sum_{j=1}^Ka_ja_j^{\mathsf T}$; the **least-squares reconstruction** is $x_{\mathrm{est}}=S^{-1}\sum_ja_jy_j$.

**Proposition (the invertibility criterion).** $S$ is invertible iff the $a_j$ span $\mathbb R^4$; with $K=8$ directions $\pm e_1,\dots,\pm e_4$ ($e_i$ the quaternion basis), $S=2I_4$; the reconstruction is $x_{\mathrm{est},i}=(y_{+i}-y_{-i})/2$ with variance $\sigma^2/2$ per component.

*Proof.* $\sum_{j=1}^K a_ja_j^{\mathsf T}$ has the eigenvectors of the $a_j$ with eigenvalues $\sum_j(a_j\cdot u)^2$; the span condition makes it positive definite. For the $\pm e_i$ design, each pair contributes $2e_ie_i^{\mathsf T}$, hence $2I_4$.

**The numbers.** $S=2I_4$: $x_{\mathrm{est},i}=(y_{+i}-y_{-i})/2$, variance $\sigma^2/2$; the $K=4$ design $e_1,\dots,e_4$ gives $S=I_4$, variance $\sigma^2$; the design $\pm e_i$ halves the variance at twice the settings. **The gain of the $\pm$ design is $2\times$ in settings against $\sqrt2$ in the error.**

**The reduced carrier.** For the reduced-biquaternion state the measurement directions live in the four-dimensional space with the degenerate form: the vectors $a$ on the idempotent lines $a_+=0$ (the zero divisors of the reduced algebra) give a rank-deficient $S$ (the measurement does not see the $x_+$ channel). **The guard: the design must span the four-dimensional space, which is the statement that $S$ is invertible; on the idempotent lines the operator is a projection.**

## The Reconstruction's Arithmetic

Per component: two measurements, one subtraction, one divide; the full state: $K=8$ projections of $4$ components ($32$ real products, or the quaternion products $16$ each); the linear solve $S^{-1}$ is $O(K\cdot 16)$; for the diagonal $S=2I_4$ the solve is four divisions.

## What the Article Does Not Claim

It does not claim the frame operator is the quantum-mechanical Fisher information (it is the linear-inversion matrix); it does not claim the design is optimal beyond the $\pm e_i$ comparison; and the variance numbers are the Gaussian-noise ones.

## Summary

The frame operator $S=\sum_ja_ja_j^{\mathsf T}$ is invertible iff the $a_j$ span $\mathbb R^4$; the $\pm e_i$ design gives $S=2I_4$ with $x_{\mathrm{est},i}=(y_{+i}-y_{-i})/2$ and variance $\sigma^2/2$, the $e_i$ design $S=I_4$ and variance $\sigma^2$; the reduced carrier's idempotent-line directions give a rank-deficient $S$ (guard: the design's span).

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $a_j$ | The measurement vector |
| $S=\sum_ja_ja_j^{\mathsf T}$ | The frame operator |
| $x_{\mathrm{est}}$ | The least-squares reconstruction |

## Further Reading

- The linear-inversion tomography literature (the frame operator and the least-squares estimator).
- *Quaternion and Reduced-Biquaternion Signal Processing*, *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
