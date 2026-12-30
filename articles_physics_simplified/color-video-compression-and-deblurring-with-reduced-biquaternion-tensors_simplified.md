# __Color Video Compression and Deblurring with Reduced Biquaternion Tensors (simplified)__

----> <a href="../articles_physics/color-video-compression-and-deblurring-with-reduced-biquaternion-tensors.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A color video is one reduced biquaternion tensor — the three color channels are the three imaginary units of its entries — and the t-SVD of that tensor compresses the video by rank-$k$ truncation and deblurs it by solving the tensor equation $H\ast X=B$, all in closed form through the two complex idempotent coordinates.

**Symbols:** $\mathbb{B}_{\mathrm{red}}$ the reduced biquaternion algebra, with the three imaginary units $i$, $i\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$; $A_{\mathrm C}=A_{\mathrm R}i+A_{\mathfrak g}i\vec u_{\mathrm r}+A_{\mathrm B}(-\vec u_{\mathrm r})$ the color video tensor (a third-order tensor of $n_1\times n_2$ pixels by $n_3$ frames); $A_{\mathrm R},A_{\mathfrak g},A_{\mathrm B}$ the red, green and blue channels; $A_{(1)}=A_{\mathfrak g}+i(A_{\mathrm R}+A_{\mathrm B})$ and $A_{(2)}=-A_{\mathfrak g}+i(A_{\mathrm R}-A_{\mathrm B})$ the two complex idempotent coordinates; $A_{\mathrm C,k}$ the rank-$k$ reconstruction; $\ast$ the t-product (the product of third-order tensors that convolves along the third mode); $H$ the blur tensor and $B$ the observed video in $B=H\ast X+N$ ($X$ the clean video, $N$ noise); $H^\dagger$ the Moore–Penrose inverse of $H$; $\digamma_{\mathrm{reg}}>0$ the Tikhonov regularization parameter; $\mathrm{PSNR}$ the peak signal-to-noise ratio; $\lVert C\rVert_\infty$ the largest absolute value of a channel sample of a frame; $\langle C-C_k\rangle_*$ the sum of the squared errors over all pixels and all three channels of a frame.

## The Load-Bearing Ideas

### 1. The encoding

Each pixel is a pure reduced biquaternion with no real part: $A_{\mathrm C}(m,n,t)=A_{\mathrm R}(m,n,t)i+A_{\mathfrak g}(m,n,t)i\vec u_{\mathrm r}+A_{\mathrm B}(m,n,t)(-\vec u_{\mathrm r})$, and the $t$-th frontal slice is the $t$-th frame. In the two complex idempotent coordinates $A_{\mathrm C}$ is the pair of complex tensors above, and the channels are recovered by $A_{\mathrm R}=(A_{(1)}+A_{(2)})/(2i)$, $A_{\mathfrak g}=\operatorname{Re}(A_{(1)}-A_{(2)})/2$, $A_{\mathrm B}=\operatorname{Im}(A_{(1)}-A_{(2)})/2$. The real part is a residual of the product and of the approximation, not a color channel: the reconstruction reads the coefficients of $i$, $i\vec u_{\mathrm r}$ and $-\vec u_{\mathrm r}$ and discards the real part. The t-product convolves the third mode circularly, so the video is treated as periodic in time; this is the modeling assumption of the t-product, not a property of the video.

### 2. Compression and its ratio

Compression is the rank-$k$ truncation of the t-SVD $A_{\mathrm C}=U\ast S\ast V^{\mathsf H}$, keeping the first $k$ diagonal tubes: $A_{\mathrm C,k}=\sum_{i=1}^{k}U(:,i,:)\ast S(i,i,:)\ast V(:,i,:)^{\mathsf H}$. The stored factors $U_k$ ($n_1\times k\times n_3$), $S_k$ ($k\times k\times n_3$, f-diagonal) and $V_k$ ($n_2\times k\times n_3$) hold $n_3k(n_1+n_2+1)$ reduced biquaternion entries, that is $4n_3k(n_1+n_2+1)$ real scalars, against $3n_1n_2n_3$ real scalars for the original RGB video and $4n_1n_2n_3$ for the encoded tensor (one coefficient, the real part, is zero at every pixel).

| Quantity | Value |
| --- | --- |
| Compression ratio against the encoded tensor | $\rho_{\mathrm{tensor}}=n_1n_2/[k(n_1+n_2+1)]$ |
| Compression ratio against the original RGB video | $\rho_{\mathrm{RGB}}=3n_1n_2/[4k(n_1+n_2+1)]$ |
| At $n_1=n_2=256$, $n_3=100$, $k=20$ | $6.39$ and $4.79$ |
| Small synthetic video ($4\times4$ pixels, $2$ frames, $32$ tensor entries, $96$ color samples), $k=1$ | $1.78$ and $1.33$ |

The ratio grows linearly in the spatial size and inversely in the rank; the frame count cancels because the original and the factors carry the same third mode.

### 3. The PSNR and what it does not see

The error is measured by the per-frame $\mathrm{PSNR}=10\log_{10}\bigl(3n_1n_2\lVert C\rVert_\infty^2/\langle C-C_k\rangle_*\bigr)$, averaged over the frames; $3n_1n_2$ is the number of channel samples in a frame. The PSNR is a global mean of the squared error and measures neither temporal flicker, nor motion, nor perceptual quality. The t-SVD truncation couples the frames through the transform, so a low-rank approximation can smooth a moving object across frames while keeping a good PSNR. **The PSNR is a necessary check, not a sufficient one.**

### 4. Deblurring is the tensor equation $H\ast X=B$

If $H$ is invertible in the tensor algebra, $X=H^{-1}\ast B$; the inverse exists exactly when no transform slice is singular in either idempotent coordinate, and is computed by transforming $H$, inverting every slice in both coordinates, and inverting the transform, at cost $O(n_1n_2n_3\log n_3+n_3n_1^3)$ for square tensors. If $H$ is not invertible, take the minimum-norm least-squares solution $X=H^\dagger\ast B$, or the Tikhonov solution $X=(H^{\mathsf H}\ast H+\digamma_{\mathrm{reg}}\mathrm I)^{-1}\ast H^{\mathsf H}\ast B$, all slicewise in the Fourier domain. A blur tensor with a zero idempotent coordinate is a zero divisor and has no inverse; the t-determinant decides which case applies before any solve is attempted.

### 5. The cost against the quaternion algorithms

Both algorithms carry four real coordinates per entry; the reduced biquaternion algorithm decomposes them as two complex coordinates and uses two complex SVDs per transform slice in place of one quaternion SVD. The asymptotic cost is the same, $O\bigl(n_1n_2n_3\log n_3+n_3\min(n_1^2n_2,n_1n_2^2)\bigr)$, plus $O(n_3k(n_1+n_2))$ for the reconstruction, but the constants are smaller: a complex FFT on the two coordinates and a pair of complex SVDs, with no quaternion iteration. The source reports a lower running time and a PSNR comparable to the quaternion methods on the same videos.

### 6. The verification numbers

The encoding and decoding of the synthetic video were inverse to $1.1\times10^{-16}$; its tubal rank was $3$; the per-frame PSNR of the rank-$k$ reconstruction, averaged over the two frames, was $25.6$ dB at $k=1$, $36.2$ dB at $k=2$ and $70.9$ dB at $k=3$ (the last is the roundoff of the exact reconstruction). With an invertible blur tensor of cyclic shift strength $0.15$, the exact deblurring reproduced the clean video to $3.4\times10^{-16}$; with $1\%$ noise, the pseudoinverse reconstruction had relative error $8.0\times10^{-3}$ and a per-frame PSNR of $49.7$ dB.

## What the Article Does Not Claim

It does not claim the compression is best for perceptual quality, nor for a prescribed CP or tensor-ring rank: **the truncation is optimal for the tubal rank** (the Frobenius norm among tensors of tubal rank at most $k$). It does not claim the PSNR is a sufficient measure. It does not claim the video is periodic in time: that is the t-product's assumption, and a non-periodic treatment needs a different transform or a boundary extension. It does not claim the encoding is exact: the real part is discarded. It does not claim the reduced biquaternion and quaternion approximations coincide: the two algebras differ and the two truncations need not agree.

## Five-Sentence Summary

1. A color video with $n_3$ frames of $n_1\times n_2$ pixels is encoded as one reduced biquaternion tensor, its three imaginary units carrying the red, green and blue channels, and the real part of the reconstruction is a residual that is discarded.
2. The rank-$k$ t-SVD truncation stores $n_3k(n_1+n_2+1)$ reduced biquaternion entries, giving compression ratio $n_1n_2/[k(n_1+n_2+1)]$ against the encoded tensor and $3n_1n_2/[4k(n_1+n_2+1)]$ against RGB — $6.39$ and $4.79$ at $256\times256$ pixels, $100$ frames and $k=20$.
3. The error is the per-frame PSNR $10\log_{10}(3n_1n_2\lVert C\rVert_\infty^2/\langle C-C_k\rangle_*)$, averaged over frames, and it is necessary but not sufficient for quality.
4. Deblurring solves $H\ast X=B$ by the inverse when $H$ is invertible, by the pseudoinverse $X=H^\dagger\ast B$ or the Tikhonov solution otherwise, slicewise in the Fourier domain, at the cost of the t-SVD.
5. The reduced biquaternion algorithms are the pair of complex algorithms of the two idempotent coordinates, with the same asymptotic cost and smaller constants than the quaternion tensor algorithms.

## One-Sentence Version

A color video is one reduced biquaternion tensor whose t-SVD rank-$k$ truncation compresses it — optimal for the tubal rank, at ratio $n_1n_2/[k(n_1+n_2+1)]$ against the encoded tensor — and whose tensor equation $H\ast X=B$ deblurs it, all in closed form through the two complex idempotent coordinates.

## What This Simplification Omits

- The proofs and the full derivations of the trilinearity, the algebra of the t-product, the t-SVD, the rank and the tensor equations; the full algorithm steps and the intermediate transform computation; the notation table and the further reading.

Kept: the claim; the symbol list; the encoding and its two idempotent coordinates against the channels; the compression ratio with the verification values $6.39$, $4.79$ and the small-video $1.78$, $1.33$; the PSNR formula and its caveat; the deblurring cases $H^{-1}$, $H^\dagger$, Tikhonov and the $O$-costs; the quaternion-cost comparison; every verification number: $1.1\times10^{-16}$, tubal rank $3$, $25.6$, $36.2$, $70.9$ dB, cyclic shift strength $0.15$, $3.4\times10^{-16}$, $1\%$ noise, $8.0\times10^{-3}$, $49.7$ dB.
