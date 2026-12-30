# __Hyperspectral Image Compression with Reduced Biquaternion Tensors__

----> <a href="../articles_physics_simplified/hyperspectral-image-compression-with-reduced-biquaternion-tensors_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

A hyperspectral cube of $n_1\times n_2$ pixels and $B$ bands carries $B$ channels per pixel: three channels per reduced-biquaternion object packs the bands in triples, into $\lceil B/3\rceil$ reduced-biquaternion slots per "vector pixel", and the three-band packing of *Color Video Compression and Deblurring with Reduced Biquaternion Tensors* extends to the cube. The tensor t-product diagonalises in the Fourier domain along the third mode; the rank-$k$ truncation gives the compression ratio $n_1n_2/[k(n_1+n_2+1)]$, and the per-band reconstruction error is the truncation's.

This article states the packing, the t-SVD compression count, the spectral-band correlation argument for the gain, and the limits (the algebra does not make a band's correlation appear). The colour-video article is the three-channel case; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Packing and the t-Product

**Definition.** With the bands grouped in triples, the cube is a tensor $\mathcal X\in\mathbb B_{\mathrm{red}}^{n_1\times n_2\times \lceil B/3\rceil}$; the t-product is $\mathcal X\ast\mathcal Y=\operatorname{fold}(\operatorname{bcirc}(\mathcal X)\cdot\operatorname{unfold}(\mathcal Y))$, diagonalised by the DFT along the third mode.

**Proposition (the transform's channels).** In the idempotent coordinates $\mathcal X=\mathcal X_{+}\Pi_{\mathrm{id},+}+\mathcal X_{-}\Pi_{\mathrm{id},-}$ with $\mathcal X_{+},\mathcal X_{-}$ complex tensors (written $\mathcal X_\pm$); the t-product is componentwise: $(\mathcal X\ast\mathcal Y)_\pm=\mathcal X_\pm\ast\mathcal Y_\pm$. **The reduced-biquaternion t-SVD is two complex t-SVDs: the tubal rank is the pair (rank of $\mathcal X_+$, rank of $\mathcal X_-$) and the truncation must be applied to both.**

*Proof.* The idempotent coordinates multiply componentwise (*Color Image Filtering with Reduced Biquaternions*), and the t-product is defined by the algebra's multiplication and additions.

**The zero divisors in the transform domain.** In the Fourier domain a slice's reducibility is the pair of its complex coordinates; a slice with $\mathcal X_+(f)=0$ is a zero divisor at the frequency $f$, and the tubal rank is not the rank of a single matrix. **The guard: the rank is a pair, and a truncation that keeps the union of both is safe; a truncation that keeps the largest singular values of the sum can drop a channel.**

## The Compression Count

**The numbers.** For $n_1=n_2=64$ the ratio $n_1n_2/[k(n_1+n_2+1)]=4096/[129k]$: $k=4\to 7.94$, $k=8\to 3.97$, $k=16\to 1.99$. For the colour-video case the same count holds with the third mode collapsed.

**The reading.** The ratio is the t-SVD's storage count against the dense tensor's: the dense array has $n_1n_2n_3$ entries and the rank-$k$ factorisation $k(n_1+n_2+1)$ per frequency, hence the ratio. **The gain is the low tubal rank of the spectral bands: the band-to-band correlation is what makes the rank small, and the algebra only carries the three-band packing.**

## The Arithmetic

Per frequency slice: the t-SVD's SVD costs $O(n^3)$ in the complex channel (two channels); the reduced-biquaternion product per pixel costs $6$ real multiplications against $3$ per complex channel — the packing's arithmetic neutrality. The transform along the third mode: one reduced Fourier transform per pixel, two complex FFTs.

## What the Article Does Not Claim

It does not claim the reduced algebra increases the compression: the rank is the pair of the two channels' ranks; it does not claim the band correlation is created by the packing; it does not claim the truncation is optimal for the spectral fidelity (it is optimal for the Frobenius norm per channel); the ratio numbers are the count's.

## Summary

Grouping bands in triples makes the hyperspectral cube a reduced-biquaternion tensor whose t-product splits into two complex t-products ($\mathcal X_\pm$), the tubal rank is a pair, and the truncation must keep both; the compression ratio $n_1n_2/[k(n_1+n_2+1)]$ is $7.94$, $3.97$, $1.99$ for $n_1=n_2=64$ and $k=4,8,16$; the guard is the zero divisor at a frequency with $\mathcal X_+(f)=0$; one reduced product is $6$ real multiplications.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathcal X\in\mathbb B_{\mathrm{red}}^{n_1\times n_2\times n_3}$ | The packed cube |
| $\ast$ | The t-product |
| $\mathcal X_\pm$ | The idempotent (complex) channels |
| $k$ | The tubal-rank truncation |

## Further Reading

- K. Zhang, M. K. Ng and the t-SVD literature (*IEEE Transactions on Signal Processing*, the t-product and the tensor SVD).
- The reduced-biquaternion colour-video article, *Color Video Compression and Deblurring with Reduced Biquaternion Tensors* (this corpus).
- *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
