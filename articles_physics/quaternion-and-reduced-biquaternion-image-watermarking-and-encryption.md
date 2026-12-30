# __Quaternion and Reduced-Biquaternion Image Watermarking and Encryption__

----> <a href="../articles_physics_simplified/quaternion-and-reduced-biquaternion-image-watermarking-and-encryption_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->


## Introduction

A watermark is a low-amplitude modification of the carrier, and the design question is the trade-off between the watermark's amplitude (its survival) and the carrier's distortion (its invisibility). In a quaternion image (a colour pixel as $r\vec e_x+g\vec e_y+b\vec e_z$ or, in the reduced algebra, $r i+g\,i\vec u_{\mathrm r}-b\vec u_{\mathrm r}$) the modification is a quaternion addition; a spread-spectrum watermark multiplies a keyed quaternion sequence by an amplitude and adds it; the embedding's distortion is measured by the PSNR of the four components. Encryption is a separate layer: the multiplicative cipher $\tilde x\mapsto\tilde q\tilde x$ for a secret unit quaternion is not a secure cipher (the group of units is $SU(2)$ up to scale, and the cryptanalysis is the conjugacy search of *Quaternion and Reduced-Biquaternion Cryptography*).

This article states the embedding, the distortion ledger (the PSNR as a function of the amplitude), the spread-spectrum detectability (the correlation), and the zero-divisor trap of the reduced carrier. The signal-processing background is *Quaternion and Reduced-Biquaternion Signal Processing*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Embedding and Its Distortion

**Definition.** The **additive watermark** is $\tilde p'_n=\tilde p_n+\alpha\,\tilde w_n$ with $\tilde w_n$ a keyed sequence of unit quaternions and $\alpha>0$; the **PSNR** is $10\log_{10}\bigl(255^2/\mathrm{MSE}\bigr)$ with the MSE over the four components.

**Proposition (the distortion).** For an additive change of amplitude $\alpha$ on a fraction $f$ of the pixels, uniform on the components, $\mathrm{MSE}=f\alpha^2/3$ per component and

$$
\mathrm{PSNR}=10\log_{10}\frac{255^2}{f\alpha^2/3}.
$$

*Proof.* The modification's second moment on the affected pixels is $\alpha^2$ spread over three (or four) components; the average over the fraction $f$ is $f\alpha^2/3$ for three components, and the PSNR is the definition.

**The numbers.** All pixels changed ($f=1$): $\alpha=1\to 52.90\,\mathrm{dB}$, $2\to 46.88$, $4\to 40.86$, $8\to 34.84$. One coefficient per $8\times8$ block ($f=1/64$): $\alpha=4\to 58.92\,\mathrm{dB}$. **Each doubling of the amplitude costs $6\,\mathrm{dB}$; the block embedding trades the capacity for the distortion.**

**The detectability.** The detectability of the additive watermark is the correlation $\rho=\sum_n \tilde p_n\tilde w_n^*$: its mean under the watermark is $\alpha N$ and its standard deviation is $\sigma_c\sqrt N$; the detectability index is $\alpha\sqrt N/\sigma_c$. **The block law is the same as the amplitude law: at $\alpha=4$ and $\sigma_c=15$, $N=4096$: $\alpha\sqrt N/\sigma_c=17.1$, detected at any reasonable threshold.**

## The Encryption Layer

**Proposition (the cipher's group).** The map $\tilde x\mapsto\tilde q\tilde x$ with a secret unit $\tilde q$ is a left multiplication by an element of $SU(2)$ (up to the norm): the cipher's keyspace is 3-dimensional, and the cipher is broken by two known plaintext–ciphertext pairs ($\tilde q=\tilde x'\tilde x^{*}/\lVert\cdot\rVert$ in a division algebra). **The quaternion cipher is a multiplicative one-time-pad with a 3-parameter key; it is not secure without a per-sample fresh key.** The non-commutative schemes of *Quaternion and Reduced-Biquaternion Cryptography* (the conjugacy search in $GL_2(\mathbb F_q)$) are a different, finite-field construction.

*Proof.* $\tilde x'=\tilde q\tilde x$ gives $\tilde q=\tilde x'\tilde x^{-1}$ from one known pair since $\mathbb H$ is a division algebra; the key has three real degrees of freedom (a point of $S^3$ up to the sign, a point of $\mathbb{RP}^3$).

## The Zero-Divisor Trap of the Reduced Carrier

In $\mathbb B_{\mathrm{red}}$ the multiplicative cipher $\tilde x\mapsto\breve h\tilde x$ loses information when $\breve h$ is a zero divisor: $\breve h_+=0$ erases the $\tilde x_+$ channel ($\breve h\tilde x$ has only the $\tilde x_-$ coordinate). **A reduced-biquaternion cipher is a two-channel cipher, and a key with $\breve h_+=0$ or $\breve h_-=0$ is a projection, not a permutation.** The guard: the key must satisfy $\breve h_+\neq0$ and $\breve h_-\neq0$ (the same guard as the deconvolution of *Color Image Filtering with Reduced Biquaternions*).

## What the Article Does Not Claim

It does not claim the watermark is invisible at any amplitude (it is $6\,\mathrm{dB}$ per doubling); it does not claim the cipher's security (a 3-parameter key falls to two known pairs); it does not claim the correlation's detectability independent of the carrier's statistics; the numbers are the additive Gaussian model's.

## Summary

An additive quaternion watermark $\tilde p'_n=\tilde p_n+\alpha\tilde w_n$ has $\mathrm{MSE}=f\alpha^2/3$ and $\mathrm{PSNR}=10\log_{10}(255^2/(f\alpha^2/3))$: with $f=1$, $\alpha=1,2,4,8$ give $52.90,46.88,40.86,34.84\,\mathrm{dB}$; with $f=1/64$ and $\alpha=4$, $58.92\,\mathrm{dB}$. Detectability $\alpha\sqrt N/\sigma_c=17.1$ at $\alpha=4$, $\sigma_c=15$, $N=4096$. The multiplicative cipher $\tilde x\mapsto\tilde q\tilde x$ has a 3-parameter key and falls to two known pairs; the reduced-algebra key must satisfy $\breve h_+\neq0$, $\breve h_-\neq0$ or it erases a channel.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde p_n$, $\tilde w_n$ | Carrier pixel and keyed watermark sequence |
| $\alpha$, $f$ | Amplitude and affected fraction |
| $\rho=\sum_n\tilde p_n\tilde w_n^*$ | The correlation |
| $\tilde q$, $\breve h$ | Cipher keys in $\mathbb H$ and in $\mathbb B_{\mathrm{red}}$ |

## Further Reading

- The quaternion watermarking literature (e.g. the quaternion DWT and the reduced-biquaternion colour watermarking papers).
- *Quaternion and Reduced-Biquaternion Cryptography*, *Color Image Filtering with Reduced Biquaternions*, *Quaternion and Reduced-Biquaternion Signal Processing* (this corpus).
