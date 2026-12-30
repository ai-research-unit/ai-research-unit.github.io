# __Tensor Completion in the Quaternion and Reduced-Biquaternion Frameworks__

----> <a href="../articles_physics_simplified/tensor-completion-in-the-quaternion-and-reduced-biquaternion-frameworks_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

Tensor completion fills the missing entries of a tensor from its observed entries by a low-rank model. In the quaternion and reduced-biquaternion frameworks the model is the t-product rank of *Hyperspectral Image Compression with Reduced Biquaternion Tensors* and *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*: the tubal rank of the tensor is the (quantile) rank of the slices in the Fourier domain, and the completion is the minimisation of that rank under the observed entries.

This article states the completion problem, the sample-count law for a rank-$r$ slice, the split of the reduced-biquaternion problem into two complex completions, and the zero-divisor trap. The arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*; the completion literature (the t-SVD completion and the quaternion tensor completion papers) is in the further reading.

## The Problem and the Sample Law

**Definition.** With a mask $\Omega\subset\{1,\dots,n_1\}\times\{1,\dots,n_2\}\times\{1,\dots,n_3\}$ the **completion problem** is $\min_{\operatorname{rank}(\mathcal X)\le r}\ \lVert P_\Omega(\mathcal X-Y)\rVert_F^2$ over the observed entries $Y$; the **tubal rank** is the maximum over the Fourier slices of the matrix rank.

**Proposition (the sample count).** A slice of size $n_1\times n_2$ and rank $r$ has $r(n_1+n_2-r)$ real degrees of freedom; the completion is identifiable when the number of observed entries per slice exceeds that count (with the standard incoherence proviso of the matrix completion literature).

*Proof.* The rank-$r$ factorisation $UV^{\mathsf T}$ with $U\in\mathbb R^{n_1\times r}$, $V\in\mathbb R^{n_2\times r}$ has $r(n_1+n_2)$ parameters less the $r^2$ rotation of the factorisation: $r(n_1+n_2-r)$.

**The numbers.** $n_1=n_2=4$: $r(n_1+n_2-r)=7,12,15,16$ for $r=1,2,3,4$. For the $64\times64$ slice: $4(64+64-4)=496$, $8(64+64-8)=960$, $16(64+64-16)=1792$, against $4096$ entries.

## The Split of the Reduced-Biquaternion Problem

**Proposition (two complex completions).** With the idempotent coordinates the observed reduced-biquaternion entries give the complex observations $\mathcal X_+$, $\mathcal X_-$; the tubal rank constraint is the pair of rank constraints, and the completion separates into two complex completions (with the real observations mapped to both channels by the coordinate change). **The reduced-biquaternion completion is two complex completions, not a new algorithm; the sampling mask is shared, so the effective sample count per channel is the same $|\Omega|$.**

*Proof.* The t-product and the rank act componentwise in the idempotent coordinates (the previous article), and the Frobenius norm is the sum of the two channels' norms.

**The zero-divisor trap.** If the model is parametrised multiplicatively (e.g. $\mathcal X=\mathcal A\ast\mathcal B$) then the factors can be zero divisors: a factor with a vanishing $\mathcal A_+(f)$ at a frequency makes the product's frequency slice lossy and the minimisation non-smooth. **The guard: parametrise in the idempotent coordinates (additive) or test the factors' two complex coordinates at every frequency.**

## The Quaternion Case

For a quaternion tensor the Fourier slices are quaternion matrices; $\mathbb H$ is a division algebra, so the rank is a single integer (the rank over $\mathbb H$) and the completion is the quaternion matrix completion per frequency; the arithmetic per entry is the quaternion product ($16$ real multiplications) and the SVD is over $\mathbb H$. **The contrast with the reduced case is the rank: one integer for $\mathbb H$, a pair for $\mathbb B_{\mathrm{red}}$.**

## What the Article Does Not Claim

It does not claim the reduced completion is a new algorithm (two complex ones); it does not claim the sample law is sufficient without incoherence; it does not claim the multiplicative parametrisation is safe under the zero divisors; and the numbers are the degrees-of-freedom counts.

## Summary

A tubal-rank-$r$ slice of size $n_1\times n_2$ has $r(n_1+n_2-r)$ degrees of freedom ($7,12,15,16$ for $4\times4$ at $r=1,2,3,4$; $496,960,1792$ for $64\times64$ at $r=4,8,16$); the reduced-biquaternion completion splits into two complex completions with a shared mask; the quaternion rank is one integer against the reduced pair; the guard is the zero divisor at a frequency with a vanishing idempotent coordinate.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\Omega$, $P_\Omega$ | The sampling mask and its projection |
| $\operatorname{rank}$ | The tubal rank (max over frequencies) |
| $r(n_1+n_2-r)$ | The degrees of freedom of a rank-$r$ slice |
| $\mathcal X_\pm$ | The idempotent channels |

## Further Reading

- The t-SVD tensor completion literature (K. Zhang, M. K. Ng and the LRTC papers) and the quaternion tensor completion papers.
- *Hyperspectral Image Compression with Reduced Biquaternion Tensors*, *Color Video Compression and Deblurring with Reduced Biquaternion Tensors* (this corpus).
- *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
