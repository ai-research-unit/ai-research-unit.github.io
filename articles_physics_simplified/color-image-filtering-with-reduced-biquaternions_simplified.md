# __Color Image Filtering with Reduced Biquaternions (simplified)__

----> <a href="../articles_physics/color-image-filtering-with-reduced-biquaternions.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A colour pixel is one reduced biquaternion $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$, which splits through the idempotents $\Pi_{\mathrm{id},\pm}=\frac12(1\pm i\vec u_{\mathrm r})$ into two complex channels with componentwise products; a real mask acts channel-wise with no arithmetic gain, a complex mask as two complex filters; the worked denoising goes from $24.034$ to $29.816\,\mathrm{dB}$; the invertibility guard is $Q_+\neq0$ and $Q_-\neq0$.

**Symbols:** $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ the reduced basis with $i^2=\vec u_{\mathrm r}^2=-1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$, $(i\vec u_{\mathrm r})^2=1$; $\Pi_{\mathrm{id},\pm}=\frac12(1\pm i\vec u_{\mathrm r})$ the idempotents; $Q_{\pm}$ the complex coordinates; $\breve C$ the pixel; $\digamma_{\mathrm{mask}}$ the mask.

## The Load-Bearing Ideas

### 1. The idempotent coordinates

$\breve Q=a+b_1i+b_2\vec u_{\mathrm r}+b_3i\vec u_{\mathrm r}=Q_+\Pi_{\mathrm{id},+}+Q_-\Pi_{\mathrm{id},-}$ with $Q_+=(a+b_3)+i(b_1-b_2)$, $Q_-=(a-b_3)+i(b_1+b_2)$, and $\breve Q_1\breve Q_2=(Q_{1+}Q_{2+})\Pi_{\mathrm{id},+}+(Q_{1-}Q_{2-})\Pi_{\mathrm{id},-}$.

Work check: $x=1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r}$, $y=0.5-i+2\vec u_{\mathrm r}+0.25\,i\vec u_{\mathrm r}$: $xy=-2.5-8.75i+7\vec u_{\mathrm r}+3.25\,i\vec u_{\mathrm r}$; $x_{+}y_{+}=0.75-15.75i$, $x_{-}y_{-}=-5.75-1.75i$: exact.

### 2. The colour pixel

$\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$ has $C_+=g+i(r+b)$ and $C_-=-g+i(r-b)$; the channels are $r=\operatorname{Im}(C_+ + C_-)/2$, $b=\operatorname{Im}(C_+ - C_-)/2$, $g=\operatorname{Re}C_+=-\operatorname{Re}C_-$.

### 3. The real mask

A real mask commutes with the basis: the action is $(\digamma_{\mathrm{mask}}*r,\digamma_{\mathrm{mask}}*g,\digamma_{\mathrm{mask}}*b)$, the same convolution on each channel. The packing is storage and addressing, not arithmetic.

### 4. The complex mask

$\digamma_{\mathrm{mask}}=\digamma_{\mathrm{mask},+}\Pi_{\mathrm{id},+}+\digamma_{\mathrm{mask},-}\Pi_{\mathrm{id},-}$ acts as two complex filters: the reduced filter's content is four real channels in two complex pairs (two complex FFTs in the transform).

### 5. The denoising numbers

$8\times8$ synthetic colour image, $\sigma=15$ noise: noisy $24.034\,\mathrm{dB}$, $3\times3$ box filter $29.816\,\mathrm{dB}$ ($+5.78$), the same for each channel separately.

### 6. The arithmetic and the guard

Product: $6$ real multiplications (Gauss), $8$ through the idempotent coordinates; box filter $27$ additions per pixel in the packed form. $x$ invertible iff $Q_+\neq0$ and $Q_-\neq0$; $\breve C=i+\vec u_{\mathrm r}$ has $C_+=0$, so $\breve C\,\Pi_{\mathrm{id},+}=0$; the deconvolution guard is $\digamma_{\mathrm{mask},+}\neq0$, $\digamma_{\mathrm{mask},-}\neq0$ on the spectrum's support.

## What the Article Does Not Claim

It does not claim a cheaper filter in multiplications ($6$ against three real products), nor added information, nor that the $5.78\,\mathrm{dB}$ is the algebra's gain, nor that a mask with vanishing $Q_{\pm}$ is invertible.

## Five-Sentence Summary

1. A colour pixel is $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$ in the commutative reduced algebra, splitting into two complex channels $Q_{\pm}$.
2. The componentwise check reproduces $xy=-2.5-8.75i+7\vec u_{\mathrm r}+3.25\,i\vec u_{\mathrm r}$ exactly.
3. A real mask is channel-wise (no gain), a complex mask is two complex filters.
4. The $8\times8$ denoising goes from $24.034$ to $29.816\,\mathrm{dB}$ with a $3\times3$ box.
5. One product is $6$ real multiplications and the guard is $Q_+\neq0$, $Q_-\neq0$ (zero divisors on the idempotent lines).

## One-Sentence Version

A colour pixel as a reduced biquaternion splits into two complex idempotent channels, a real mask is channel-wise, the denoising goes $24.034\to29.816\,\mathrm{dB}$, one product costs $6$ real multiplications, and the guard is $Q_{\pm}\neq0$.

## What This Simplification Omits

- The proofs of the idempotent coordinates and of the channel-wise action; the notation table; the further reading; the discussion of the reduced Fourier transform.

Kept: the claim; the symbols; the coordinates and the work check; the two mask types; the PSNR numbers; the arithmetic; the guard.
