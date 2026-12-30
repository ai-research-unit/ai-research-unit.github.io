# __Color Image Filtering with Reduced Biquaternions__

----> <a href="../articles_physics_simplified/color-image-filtering-with-reduced-biquaternions_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A colour pixel is three channels; a linear filter on colour applies a mask to all three at once. The **reduced biquaternion algebra** $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ has the basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ with $i^2=\vec u_{\mathrm r}^2=-1$ and $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$, so that $(i\vec u_{\mathrm r})^2=+1$; it is commutative, with the two idempotents $\Pi_{\mathrm{id},+}=\frac12(1+i\vec u_{\mathrm r})$ and $\Pi_{\mathrm{id},-}=\frac12(1-i\vec u_{\mathrm r})$. A colour pixel encoded as $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$ — the convention of *Color Video Compression and Deblurring with Reduced Biquaternion Tensors* — is one object per pixel; a real mask acts channel-wise; a complex mask acts on the two idempotent channels; and the zero divisors sit on the idempotent lines.

This article states the encoding, the idempotent coordinates, the filter and its channel-wise action, the invertibility guard and the worked denoising numbers. The tensor treatment of colour video is *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*; the algebra is *Introduction to the Algebra of the Reduced Biquaternions* and *Zero Divisors of the Algebra of the Reduced Biquaternions*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*. The reduced biquaternion filters of the signal-processing literature (Pei; Ell and Sangwine) are cited in the further reading.

## The Encoding and the Idempotents

**Definition.** A colour pixel is $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})=(ir)-b\,\vec u_{\mathrm r}+ig\,i\vec u_{\mathrm r}$ with $r,g,b\in\mathbb{R}$ the red, green and blue channels: in the element form $\breve Q=Q_t+Q_r\vec u_{\mathrm r}$ it is $Q_t=ir$ and $Q_r=-b+ig$. A general element is $\breve Q=a+b_1\,i+b_2\,\vec u_{\mathrm r}+b_3\,i\vec u_{\mathrm r}=Q_t+Q_r\vec u_{\mathrm r}$ with $Q_t=a+b_1i$, $Q_r=b_2+b_3i$; the alpha channel, when present, adds an arbitrary real $a$.

**Proposition (the idempotent coordinates).** With $\Pi_{\mathrm{id},\pm}=\frac12(1\pm i\vec u_{\mathrm r})$, every $\breve Q=a+b_1\,i+b_2\,\vec u_{\mathrm r}+b_3\,i\vec u_{\mathrm r}\in\mathbb{B}_{\mathrm{red}}$ is $\breve Q=Q_+\Pi_{\mathrm{id},+}+Q_-\Pi_{\mathrm{id},-}$ with the **complex numbers** $Q_+=(a+b_3)+i(b_1-b_2)$ and $Q_-=(a-b_3)+i(b_1+b_2)$, and the product is componentwise: $\breve Q_1\breve Q_2=(Q_{1+}Q_{2+})\Pi_{\mathrm{id},+}+(Q_{1-}Q_{2-})\Pi_{\mathrm{id},-}$.

*Proof.* $\Pi_{\mathrm{id},\pm}$ are orthogonal idempotents ($\Pi_{\mathrm{id},+}^2=\Pi_{\mathrm{id},+}$, $\Pi_{\mathrm{id},-}^2=\Pi_{\mathrm{id},-}$, $\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$ because $(i\vec u_{\mathrm r})^2=+1$); and $i\vec u_{\mathrm r}\Pi_{\mathrm{id},+}=\Pi_{\mathrm{id},+}$, $i\vec u_{\mathrm r}\Pi_{\mathrm{id},-}=-\Pi_{\mathrm{id},-}$, hence $\vec u_{\mathrm r}\Pi_{\mathrm{id},+}=-i\Pi_{\mathrm{id},+}$ and $\vec u_{\mathrm r}\Pi_{\mathrm{id},-}=i\Pi_{\mathrm{id},-}$. Therefore $\breve Q\,\Pi_{\mathrm{id},+}=(Q_t-iQ_r)\Pi_{\mathrm{id},+}=Q_+\Pi_{\mathrm{id},+}$ and $\breve Q\,\Pi_{\mathrm{id},-}=(Q_t+iQ_r)\Pi_{\mathrm{id},-}=Q_-\Pi_{\mathrm{id},-}$, and the two parts multiply componentwise because $\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=0$.

**The colour pixel in the two coordinates.** For $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$, $(a,b_1,b_2,b_3)=(0,r,-b,g)$, so

$$
C_+=C_+=g+i(r+b),\qquad C_-=C_-=-g+i(r-b),
$$

and the channels are recovered by

$$
\boxed{\; r=\operatorname{Im}\frac{C_+ + C_-}{2},\qquad b=\operatorname{Im}\frac{C_+ - C_-}{2},\qquad g=\operatorname{Re}C_+=-\operatorname{Re}C_-.\;}
$$

**The work check.** $x=1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r}$, $y=0.5-i+2\vec u_{\mathrm r}+0.25\,i\vec u_{\mathrm r}$: the algebra product is $xy=-2.5-8.75i+7\vec u_{\mathrm r}+3.25\,i\vec u_{\mathrm r}$; the coordinates are $x_{+}=5-i$, $y_{+}=0.75-3i$ with product $0.75-15.75i$, and $x_{-}=-3+5i$, $y_{-}=0.25+i$ with product $-5.75-1.75i$: **the componentwise product reproduces the algebra product exactly.**

## The Filter

**Proposition (the real mask).** For a mask $\digamma_{\mathrm{mask}}$ with real coefficients the action $\breve C\mapsto \digamma_{\mathrm{mask}}*\breve C$ (linear or cyclic convolution) is channel-wise: $(\digamma_{\mathrm{mask}}*r,\digamma_{\mathrm{mask}}*g,\digamma_{\mathrm{mask}}*b)$, because a real scalar commutes with $i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ in the commutative reduced algebra. **A real filter applies the same real convolution to each of the three channels: the packing is in the storage and the address arithmetic, not in the arithmetic.**

*Proof.* A real $\digamma_{\mathrm{mask}}$ scales each of the four coordinates by the same coefficient; the sum of scaled pixels is the channel-wise convolution.

**The complex (idempotent) mask.** A mask $\digamma_{\mathrm{mask}}=\digamma_{\mathrm{mask},+}\Pi_{\mathrm{id},+}+\digamma_{\mathrm{mask},-}\Pi_{\mathrm{id},-}$ acts as $\digamma_{\mathrm{mask},+}C_+\Pi_{\mathrm{id},+}+\digamma_{\mathrm{mask},-}C_-\Pi_{\mathrm{id},-}$: the two idempotent channels are filtered by two (possibly different) complex masks. **That is the reduced biquaternion filter's real content: four real channels in two complex pairs, i.e. the same as two complex filters**, the gain being the packing in the transform (the reduced Fourier transform is two complex FFTs).

**The worked denoising.** An $8\times8$ synthetic colour image (three sinusoids in the channels), Gaussian noise $\sigma=15$ (seeded): the noisy PSNR is $24.034\,\mathrm{dB}$; the $3\times3$ box filter (a real mask, channel-wise) gives $29.816\,\mathrm{dB}$. **The $5.78\,\mathrm{dB}$ gain is the box filter's: the same for each channel processed separately.**

## The Arithmetic

Per pixel, the encoding writes three numbers into three coordinates; one reduced-biquaternion product is $6$ real multiplications (Gauss) or $16$ naive; the idempotent coordinates cost $4$ additions to form and give two complex products ($4$ real multiplications each $=8$) against the $6$ of the Gauss form. The box filter per pixel: $9$ additions and one division per channel, $27$ additions in the packed form. **The packing saves the address arithmetic, not the arithmetic.**

## The Zero-Divisor Guard

$x$ is invertible in $\mathbb{B}_{\mathrm{red}}$ exactly when both complex coordinates are nonzero: $x_{+}\neq0$ and $x_{-}\neq0$, i.e. the zero divisors are the idempotent lines $x_{+}=0$ ($a+b_3=0$, $b_1=b_2$) and $x_{-}=0$ ($a=b_3$, $b_1=-b_2$). In the colour channels the two lines are $g=0$, $r=-b$ and $g=0$, $r=b$: the green channel zero and the red and blue channels equal or opposite. For example $c=i+\vec u_{\mathrm r}$ ($r=1$, $g=0$, $b=-1$) has $C_+=0$ and $C_-=2i$, so $c\,\Pi_{\mathrm{id},+}=0$ with $\Pi_{\mathrm{id},+}\neq0$: $c$ cannot be cancelled. **The deconvolution's guard is $\digamma_{\mathrm{mask},+}\neq0$ and $\digamma_{\mathrm{mask},-}\neq0$ on the support of the image's spectrum (the inverse is $\digamma_{\mathrm{mask},+}^{-1}\Pi_{\mathrm{id},+}+\digamma_{\mathrm{mask},-}^{-1}\Pi_{\mathrm{id},-}$); the same guard as *Zero Divisors of the Algebra of the Reduced Biquaternions* and the tensor article, whose colour-channel lines are $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$.**

## What the Algebra Buys and What It Does Not

**The claims.** A colour pixel is one commutative record; a real mask acts channel-wise; a complex mask acts as two complex filters; the idempotent coordinates are $Q_+=(a+b_3)+i(b_1-b_2)$, $Q_-=(a-b_3)+i(b_1+b_2)$; the componentwise check reproduces $xy=-2.5-8.75i+7\vec u_{\mathrm r}+3.25\,i\vec u_{\mathrm r}$; the denoising goes from $24.034$ to $29.816\,\mathrm{dB}$; the zero divisors are $Q_+=0$ or $Q_-=0$.

**The non-claims.** The reduced algebra does not make a colour filter cheaper in multiplications ($6$ against three real products); it does not add information; the denoising gain is the box filter's; and a mask whose $Q_+$ or $Q_-$ vanishes has no inverse.

## Summary

A colour pixel is $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$ in $\mathbb{B}_{\mathrm{red}}$ (basis $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ with $i^2=\vec u_{\mathrm r}^2=-1$, $(i\vec u_{\mathrm r})^2=1$); $\Pi_{\mathrm{id},\pm}=\frac12(1\pm i\vec u_{\mathrm r})$ split it into two complex channels $Q_+=(a+b_3)+i(b_1-b_2)$, $Q_-=(a-b_3)+i(b_1+b_2)$ with componentwise products, verified on $x=1+2i+3\vec u_{\mathrm r}+4i\vec u_{\mathrm r}$, $y=0.5-i+2\vec u_{\mathrm r}+0.25\,i\vec u_{\mathrm r}$ ($xy=-2.5-8.75i+7\vec u_{\mathrm r}+3.25\,i\vec u_{\mathrm r}$). A real mask acts channel-wise with no arithmetic gain, a complex mask as two complex filters; the $8\times8$ denoising goes from $24.034$ to $29.816\,\mathrm{dB}$ with a $3\times3$ box; one product costs $6$ real multiplications (Gauss); the invertibility guard is $Q_+\neq0$ and $Q_-\neq0$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $1,i,\vec u_{\mathrm r},i\vec u_{\mathrm r}$ | The reduced basis: $i^2=\vec u_{\mathrm r}^2=-1$, $i\vec u_{\mathrm r}=\vec u_{\mathrm r}i$, $(i\vec u_{\mathrm r})^2=1$ |
| $\Pi_{\mathrm{id},\pm}=\frac12(1\pm i\vec u_{\mathrm r})$ | The two idempotents |
| $Q_{\pm}$ | The idempotent (complex) coordinates |
| $\breve C=r\,i+g\,(i\vec u_{\mathrm r})+b\,(-\vec u_{\mathrm r})$ | The colour pixel |
| $\digamma_{\mathrm{mask}}$ | The filter mask |

## Further Reading

- S.-C. Pei, J.-H. Chang and J.-J. Ding, "Commutative reduced biquaternions and their Fourier transform for signal and image processing", *IEEE Transactions on Signal Processing* **52** (2004) 2012–2031: the reduced biquaternion algebra and its transform.
- T. A. Ell and S. J. Sangwine, "Hypercomplex Fourier transforms of color images", *IEEE Transactions on Image Processing* **16** (2007) 22–35: the colour-image transform.
- *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*, *Introduction to the Algebra of the Reduced Biquaternions*, *Zero Divisors of the Algebra of the Reduced Biquaternions* (this corpus).
