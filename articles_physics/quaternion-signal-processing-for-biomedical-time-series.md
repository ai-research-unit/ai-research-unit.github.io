# __Quaternion Signal Processing for Biomedical Time Series__

----> <a href="../articles_physics_simplified/quaternion-signal-processing-for-biomedical-time-series_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A four-channel EEG, a two-lead ECG with its derivative, a three-axis accelerometer with a pressure channel: the channels are recorded together and the question is whether one algebraic object per sample carries them with a transform that keeps their joint spectral power. The quaternion record $x_n=a_n+b_n\,i+c_n\,j+d_n\,k$ carries four channels; the quaternion Fourier transform $X_k=\sum_n x_n e^{-i2\pi kn/N}$ is unitary; the quaternion coherence between two records measures their joint alignment in one number.

This article states the transform, verifies Parseval on a four-sample record, computes the coherence of a two-channel pair, and states what the algebra does not do (it does not decide, and the clinical layer is untouched). The general transform theory is *Quaternion and Reduced-Biquaternion Signal Processing*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Quaternion Record and the Transform

**Definition.** A four-channel record is the quaternion time series $x_n=(a_n,b_n,c_n,d_n)$; the **left-sided quaternion Fourier transform** is

$$
X_k=\sum_{n=0}^{N-1}x_n\,e^{-i\,2\pi kn/N},\qquad X_k\in\mathbb H ,
$$

with the complex exponential on the right (the "left" kernel; the right-sided and the two-sided transforms are the companions).

**Proposition (Parseval).** $\sum_k|X_k|^2=N\sum_n|x_n|^2$ with $|q|^2=q q^*$.

*Proof.* Expand and use $\sum_ke^{i2\pi k(n-m)/N}=N\delta_{nm}$; the kernel is complex, so it commutes with the $i$ component of $x_n$ but not with $j,k$, and the cross terms of $x_n e^{-i\theta}$ are exactly the product $x_n x_n^*=|x_n|^2$ when the orthogonality in $n$ is applied.

**The worked record.** $x_n=a_n+j\,b_n$ with $a=(1,1,2,-1)$, $b=(0.5,-1,0,1)$ over $N=4$: the spectrum is

$$
X=(3+0.5j,\;-1-2i+0.5j-2k,\;3+0.5j,\;-1+2i+0.5j+2k),
$$

the middle bins carrying all four quaternion components; $\sum_k|X_k|^2=37.0=N\sum_n|x_n|^2=4\times9.25$. **The transform is unitary: the four-channel energy is the four-channel spectral energy.**

**The two-channel real case.** For a record with only $a,j$ channels and a real kernel, $X_k$ stays in the $(1,j)$ plane (the transform is two real transforms); the genuinely quaternionic bin appears only when the kernel's $i$ multiplies the $j$ channel: the $k$ component of $X_1$ ($-2$) is that coupling.

## The Quaternion Coherence

**Definition.** For two records $u$, $v$ the **quaternion coherence** is

$$
\gamma_{uv}=\frac{\bigl|\sum_n u_n v_n^*\bigr|}{\bigl(\sum_n|u_n|^2\bigr)^{1/2}\bigl(\sum_n|v_n|^2\bigr)^{1/2}}\in[0,1],
$$

and the **phase** is the argument of $\sum_n u_nv_n^*$ in its polar decomposition.

**Proposition (the Cauchy–Schwarz bound).** $0\le\gamma\le1$, with equality iff $\tilde u=\digamma_{\mathrm{prm}}\tilde v$ for a single quaternion $\digamma_{\mathrm{prm}}$ (up to a common right factor).

*Proof.* The quaternion Cauchy–Schwarz inequality for the inner product $\langle u,v\rangle=\sum u_nv_n^*$; equality iff $u$ and $v$ are right-proportional.

**The worked pair.** $u$ as above and $v=(0.8+0.3j,\;1.1-0.9j,\;1.7+0.2j,\;-0.7+1.2j)$: $\sum u_nv_n^*=8.25$, $|u|=3.0414$, $|v|=2.7586$, so $\gamma=0.9833$: the two records are almost right-proportional ($|u||v|=8.3904$ against the numerator $8.25$). The phase is $0$ (the correlation is real and positive): the two records are in phase.

**The reading.** The single number $\gamma$ is the quaternion analogue of the complex coherence: it uses all four channels at once, and its phase gives the joint lag. It does not replace the per-channel spectrograms: a pair of records with $\gamma$ near $1$ can still have any per-channel spectral shape.

## The Arithmetic

The transform: $N$ quaternion–complex products per output bin, i.e. $N^2$ products for the dense transform; one product of a quaternion with a complex number is $16$ real multiplications naive, or the bilinear form; the fast transform is the complex FFT on the four real channels (the quaternion transform is two complex transforms when written in the $1,i,j,k$ basis: $x e^{-i\theta}=(a+bi+cj+dk)(\cos\theta-i\sin\theta)$, the $(a,b)$ pair and the $(c,d)$ pair rotate together). **The cost is the same as four real transforms up to the packing: no gain, no loss.** The coherence: one quaternion product per sample ($16$ real multiplications) plus two norms ($4$ squares each); the complex coherence would use two channels only.

## The Zero-Divisor Guard

In $\mathbb H$ the Cauchy–Schwarz bound is strict: $\gamma=1$ iff right-proportional, because there are no zero divisors and $|q|^2=0$ iff $q=0$. In the reduced-biquaternion carrier the norm is degenerate: $|q|^2=0$ on the two lines, so a denominator $\sum|q_n|^2$ can vanish for a nonzero record, and the coherence is undefined on the idempotent cone; **the guard is the same as in the tensor section: test the reduced norm before the division, i.e. test $A_{\mathfrak g}=0$ and $A_{\mathrm R}=\pm A_{\mathrm B}$ in the colour channels of the encoding.** The quaternion's guard is trivial.

## What the Algebra Buys and What It Does Not

**The claims.** One record per sample carries four channels; the transform is unitary ($\sum|X|^2=37.0=N\sum|x|^2=4\times9.25$ on the worked record, with the all-four-component bin $X_1=-1-2i+0.5j-2k$); the coherence is $0.9833$ on the worked pair; the transform costs the same as four real transforms; the reduced carrier needs the zero-divisor guard.

**The non-claims.** The quaternion does not reduce the transform's cost: it is four real channels packed. It does not add diagnostic information: the clinical layer is untouched. It does not make the coherence a substitute for the per-channel spectra. And the worked numbers are one synthetic record, not clinical data.

## Summary

A four-channel record is the quaternion series $x_n$; $X_k=\sum_nx_ne^{-i2\pi kn/N}$ with $|X_k|^2$ summing to $37.0=N\sum|x_n|^2$ on the record $a=(1,1,2,-1)$, $b=(0.5,-1,0,1)$; the spectrum $X=(3+0.5j,-1-2i+0.5j-2k,3+0.5j,-1+2i+0.5j+2k)$ shows the $i$-kernel coupling the $j$ channel into $k$. The quaternion coherence $\gamma=0.9833$ (numerator $8.25$, $|u||v|=8.3904$) with phase $0$. The cost is four real transforms; the guard in the reduced carrier is the reduced norm, with zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $x_n=(a_n,b_n,c_n,d_n)$ | Four-channel quaternion record |
| $X_k$ | Quaternion Fourier transform, left kernel |
| $\gamma_{uv}$ | Quaternion coherence |
| $|q|^2=qq^*$ | Quaternion norm |

## Further Reading

- T. Bülöw, M. Felsberg and G. Sommer, "Non-commutative hypercomplex Fourier transforms of multidimensional signals", in *Geometric Computing with Clifford Algebras*, Springer, 2001: the quaternion Fourier transforms.
- T. A. Ell and S. J. Sangwine, "Hypercomplex Fourier transforms of color images", *IEEE Transactions on Image Processing* **16** (2007) 22–35: the transform's properties and the colour application.
- The quaternion EEG and the multivariate coherence literature (e.g. the four-channel EEG papers): the biomedical application.
- *Quaternion and Reduced-Biquaternion Signal Processing*, *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
