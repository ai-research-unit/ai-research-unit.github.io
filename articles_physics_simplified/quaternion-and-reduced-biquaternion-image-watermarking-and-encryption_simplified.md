# __Quaternion and Reduced-Biquaternion Image Watermarking and Encryption (simplified)__

----> <a href="../articles_physics/quaternion-and-reduced-biquaternion-image-watermarking-and-encryption.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->


**Claim.** An additive quaternion watermark $c'_n=c_n+\alpha w_n$ has $\mathrm{MSE}=f\alpha^2/3$ and $\mathrm{PSNR}=10\log_{10}(255^2/(f\alpha^2/3))$; the detectability is $\alpha\sqrt N/\sigma_c$; the multiplicative cipher $x\mapsto qx$ has a 3-parameter key and falls to two known pairs; the reduced carrier's key must satisfy $h_+\neq0$, $h_-\neq0$.

**Symbols:** $c_n$ carrier, $w_n$ keyed watermark sequence, $\alpha$ amplitude, $f$ affected fraction, $\rho=\sum c_nw_n^*$, $q$ and $h$ the keys.

## The Load-Bearing Ideas

### 1. The distortion law

$\mathrm{PSNR}=10\log_{10}(255^2/(f\alpha^2/3))$. Numbers ($f=1$): $\alpha=1\to52.90$, $2\to46.88$, $4\to40.86$, $8\to34.84\,\mathrm{dB}$; $f=1/64$, $\alpha=4\to58.92\,\mathrm{dB}$: each doubling of $\alpha$ costs $6\,\mathrm{dB}$.

### 2. Detectability

$\rho=\sum c_nw_n^*$ has mean $\alpha N$ and standard deviation $\sigma_c\sqrt N$, index $\alpha\sqrt N/\sigma_c=17.1$ at $\alpha=4$, $\sigma_c=15$, $N=4096$.

### 3. The cipher

$x'=qx$ gives $q=x'x^{-1}$ in the division algebra: a 3-parameter key, broken by two known pairs. Security needs the finite-field constructions of *Quaternion and Reduced-Biquaternion Cryptography*.

### 4. The reduced-algebra trap

$h x$ with $h_+=0$ erases the $x_+$ channel: a projection, not a permutation. Guard: $h_+\neq0$, $h_-\neq0$.

## What the Article Does Not Claim

It does not claim invisibility at any amplitude ($6\,\mathrm{dB}$ per doubling), nor security of the multiplicative cipher, nor detectability independent of carrier statistics.

## Five-Sentence Summary

1. An additive watermark has $\mathrm{MSE}=f\alpha^2/3$ and $\mathrm{PSNR}=10\log_{10}(255^2/(f\alpha^2/3))$.
2. At $f=1$ the amplitudes $1,2,4,8$ give $52.90,46.88,40.86,34.84\,\mathrm{dB}$; at $f=1/64$, $\alpha=4$ gives $58.92\,\mathrm{dB}$.
3. Detectability $\alpha\sqrt N/\sigma_c=17.1$ at $\alpha=4$, $\sigma_c=15$, $N=4096$.
4. The cipher $x\mapsto qx$ has a 3-parameter key and falls to two known pairs.
5. In the reduced algebra the key must have $h_+\neq0$, $h_-\neq0$.

## One-Sentence Version

An additive quaternion watermark trades $6\,\mathrm{dB}$ per doubling of amplitude ($52.90\to34.84\,\mathrm{dB}$ at $\alpha=1\dots8$), the cipher is a 3-parameter key broken by two known pairs, and the reduced key must avoid the idempotent zero divisors.

## What This Simplification Omits

- The proofs of the distortion law and of the cipher's key size; the notation table; the further reading; the spread-spectrum discussion.

Kept: the claim; the symbols; the distortion numbers; detectability; the cipher; the reduced trap.
