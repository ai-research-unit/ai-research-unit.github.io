# __Hyperspectral Image Compression with Reduced Biquaternion Tensors (simplified)__

----> <a href="../articles_physics/hyperspectral-image-compression-with-reduced-biquaternion-tensors.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** Grouping bands in triples makes a hyperspectral cube a reduced-biquaternion tensor whose t-product splits into two complex t-products; the tubal rank is a pair; the compression ratio is $n_1n_2/[k(n_1+n_2+1)]$; the guard is the transform-domain zero divisor.

**Symbols:** $\mathcal X\in\mathbb B_{\mathrm{red}}^{n_1\times n_2\times n_3}$ the packed cube; $\ast$ the t-product; $\mathcal X_\pm$ the idempotent channels; $k$ the truncation rank.

## The Load-Bearing Ideas

### 1. The split

$\mathcal X=\mathcal X_+e_+ +\mathcal X_-e_-$ and $(\mathcal X\ast\mathcal Y)_\pm=\mathcal X_\pm\ast\mathcal Y_\pm$: two complex t-SVDs; the tubal rank is the pair of ranks; truncate both.

### 2. The ratio

$n_1n_2/[k(n_1+n_2+1)]$: for $n_1=n_2=64$, $4096/(129k)=7.94$, $3.97$, $1.99$ at $k=4,8,16$. Dense array $n_1n_2n_3$ entries against $k(n_1+n_2+1)$ per frequency.

### 3. The guard

At a frequency with $\mathcal X_+(f)=0$ the slice is a zero divisor: the rank is not a single matrix's rank, and a truncation on the sum can drop a channel.

### 4. The arithmetic

Per slice: the SVD $O(n^3)$ in each complex channel; per pixel one reduced product $6$ real multiplications against $3$ per complex channel.

## What the Article Does Not Claim

It does not claim a compression gain from the algebra (the rank is the pair), nor that the band correlation is created by the packing, nor that the truncation is optimal for the spectral fidelity.

## Five-Sentence Summary

1. The reduced-biquaternion t-product splits into two complex t-products, so the tubal rank is a pair.
2. The compression ratio $n_1n_2/[k(n_1+n_2+1)]$ gives $7.94$, $3.97$, $1.99$ for $n_1=n_2=64$ and $k=4,8,16$.
3. The gain comes from the band-to-band correlation (small rank), not from the algebra.
4. The guard is the transform-domain zero divisor $\mathcal X_+(f)=0$.
5. One reduced product costs $6$ real multiplications against $3$ per complex channel.

## One-Sentence Version

The packed hyperspectral tensor splits into two complex t-SVDs with a paired tubal rank and ratio $n_1n_2/[k(n_1+n_2+1)]$ ($7.94,3.97,1.99$ at $k=4,8,16$, $64\times64$), the gain being the bands' correlation, the guard the frequency zero divisor.

## What This Simplification Omits

- The proof of the componentwise t-product; the notation table; the further reading; the SVD cost discussion.

Kept: the claim; the symbols; the split; the ratio numbers; the guard; the arithmetic.
