# __Quaternion and Reduced-Biquaternion Signal Processing: Sampling, Filtering and Adaptive Systems__

----> <a href="../articles_physics_simplified/quaternion-and-reduced-biquaternion-signal-processing_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A three-axis record (a vector magnetometer, a three-channel colour, a three-component seismogram) is a sequence of vectors in $\mathbb{R}^3$; a colour record is a sequence of triples. The two algebras of this corpus carry such records with one product: the quaternion algebra $\mathbb{H}$ carries the three-axis record as a time series of pure quaternions plus a scalar channel, and the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$ carries the three channels in the three non-scalar basis directions of an element over time. This article is the applied layer: the transform, the sampling statement, the convolution and its failure for a non-commuting kernel, the adaptive filter, and the zero-divisor guard.

The transform is developed as mathematics in *Biquaternion Discrete Harmonic Analysis*, *Biquaternion Continuous Harmonic Analysis*, *Reduced Biquaternion Discrete Harmonic Analysis* and *The Fourier Transform and Conjugate Symmetry*; the three kernel placements are in *Three Kernel Placements of the Biquaternion Fourier Transform*; the degenerate set of the transform is in *Inversion of the Biquaternion Fourier Transform: Poles, Tails and the Degenerate Set*; the widely linear estimator and the augmented statistics are in *Quaternion-Augmented Statistics*. The arithmetic row is from *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

**The conventions.** For a record $x_0,\dots,x_{N-1}$ of quaternions, the **left-kernel dual transform** of this article is

$$
\tilde F_k = \sum_{n=0}^{N-1} e^{\vec u_{\mathrm{ker}} 2\pi kn/N}\, x_n ,\qquad e^{\vec u_{\mathrm{ker}}\theta}=\cos\theta\,e_t+\sin\theta\,\vec u_{\mathrm{ker}},
$$

and the **right-kernel** transform is $\tilde G_k=\sum_n x_n e^{\vec u_{\mathrm{ker}} 2\pi kn/N}$. Both are kernel placements of the corpus's three; the left-kernel form is the one used in the numeric check below.

## The Transform, Parseval and the Convolution

**Proposition (Parseval).** For the left-kernel transform, $\sum_{n=0}^{N-1}\lvert x_n\rvert^2 = \frac1N\sum_{k=0}^{N-1}\lvert F_k\rvert^2$, because $\lvert e^{\vec u_{\mathrm{ker}}\theta}\tilde x\rvert=\lvert x\rvert$ for unit quaternions and the kernel matrix is unitary.

*Proof.* The kernels $e^{\vec u_{\mathrm{ker}}\theta}$ are unit quaternions, so multiplication by them preserves the norm; the orthogonality of the kernel rows is the standard orthogonality of the roots of unity, and the double sum reduces to the diagonal.

**Numeric check.** For $x = \bigl((1,0.5,0,0),\,(0,1,-0.5,0),\,(0.5,0,1,0.25),\,(0,0,0,1)\bigr)$ the transform is

$$
F = \bigl((1.5,1.5,0.5,1.25),\,(1.5,0.5,-2.0,0.25),\,(1.5,-0.5,1.5,-0.75),\,(-0.5,0.5,0.0,-0.75)\bigr),
$$

and both sides of Parseval equal $4.8125$.

**Theorem (the convolution theorem fails for a non-commuting kernel).** Let $(a*b)_n=\sum_{m=0}^{N-1}a_m b_{n-m\bmod N}$ be the cyclic quaternion convolution and let $F$ be the left-kernel transform. Then $\tilde F(a*b)_k\neq \tilde F(a)_k\tilde F(b)_k$ in general, because the kernel commutes with $a_m$ and $b_l$ only when it lies in the intersection of their centralisers; the identity holds when the record is real, or when the kernel is scalar, or when the transform is taken with the kernel placed so that it commutes with the factor it multiplies.

*Proof.* $\tilde F(a*b)_k = \sum_m\sum_l e^{\vec u_{\mathrm{ker}}\theta_k(m+l)} a_m b_l = \sum_m\sum_l e^{\vec u_{\mathrm{ker}}\theta_km} e^{\vec u_{\mathrm{ker}}\theta_kl} a_m b_l$, while $\tilde F(a)_k\tilde F(b)_k = \sum_m\sum_l e^{\vec u_{\mathrm{ker}}\theta_km} a_m e^{\vec u_{\mathrm{ker}}\theta_kl} b_l$; the two differ by moving $e^{\vec u_{\mathrm{ker}}\theta_kl}$ past $a_m$, which is legitimate only when the kernel commutes with $a_m$.

**Numeric check.** With $y=\bigl((0,0,1,0),\,(0.5,0.5,0,0),\,(0,0,0,0.5),\,(0.25,0,0,0)\bigr)$, the left-kernel transforms of $a*b$ and of the products $\tilde F(a)_k\tilde F(b)_k$ agree at $k=0$ and $k=2$ and differ by $2.125$ at $k=1$ and $0.75$ at $k=3$; the right-kernel transform gives the same discrepancy structure ($2.5$ at $k=1$ and $k=3$). **The convolution of this article's signal processing is therefore either a componentwise convolution in the idempotent/complex coordinates, or a convolution defined with the kernel placed to commute; the untwisted quaternion convolution does not have a transform-of-products.**

**Remark (the reduced case).** For $\mathbb{B}_{\mathrm{red}}$ the isomorphism $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\oplus\mathbb{C}$ settles the question: the transform in the idempotent coordinates is two complex transforms of the two complex channels, the convolution is the componentwise cyclic convolution of the two complex channels, and the convolution theorem holds in each channel separately. **A reduced-biquaternion transform is two complex transforms; it has no kernel-placement question.**

## Sampling and Reconstruction

**Proposition (the band-limited statement).** If the record of a real band-limited three-axis signal has its spectrum $\tilde F_k$ supported in $\lvert k\rvert\le K$ and the kernel is invertible on the support (the kernel not a zero divisor there), then the Shannon interpolation $x(t)=\sum_n x_n\,\operatorname{sinc}(t-n)$ of the quaternion transform reconstructs it from the samples at the Nyquist rate; the statement is the sampling theorem of *Biquaternion Continuous Harmonic Analysis*, quoted here.

**The degenerate set.** In the quaternion algebra $\mathbb{H}$ the kernel $e^{\vec u_{\mathrm{ker}} 2\pi f t}$ is a unit for every $t$ and $\mathbb{H}$ has no zero divisors; in the biquaternion algebra $\mathbb{B}$ the kernel of the general two-sided placement, a biquaternion, can take values on the zero-divisor cone of $\mathbb{B}$ (the zero set of the indefinite biquaternion norm); the transform is then not invertible there. *Inversion of the Biquaternion Fourier Transform: Poles, Tails and the Degenerate Set* gives the set and the criterion: **the transform is invertible exactly when the kernel does not meet the zero-divisor cone on the frequency support**. In the reduced case the zero-divisor set is the two punctured idempotent lines of *Zero Divisors of the Algebra of the Reduced Biquaternions*: a reduced-biquaternion transform with a kernel meeting those lines loses one idempotent channel and is not invertible.

## The Adaptive Filter

**Definition.** For a quaternion-valued reference $x_n$ and desired signal $d_n$, the **quaternion least-mean-squares** (QLMS) filter of this article is the one-tap left-multiplier

$$
y_n = w_n\,x_n,\qquad e_n = d_n - y_n,\qquad w_{n+1} = w_n + \digamma_{\mathrm{step}}\, e_n\,x_n^* ,
$$

with the step $\digamma_{\mathrm{step}}>0$. The update is the steepest-descent step on $\lvert e_n\rvert^2$ in the quaternion variable $w$: the direction of the conjugate gradient is $e_nx_n^*$, because $\partial\lvert d-wx\rvert^2/\partial w$ along $\delta w$ is $2\operatorname{Re}(\delta w\,(\cdot))$ and $\delta w=-2\digamma_{\mathrm{step}} e x^*$ is the descent direction.

**Proposition (the condition and the limit).** For the model $d_n = \tilde q_0 x_n$ with $x_n$ white of variance $\sigma_x^2$, the mean weight obeys $\mathbb{E}[w_{n+1}] = \mathbb{E}[w_n] + \digamma_{\mathrm{step}}(\dots)$ with the error quaternion $\tilde w_n = w_n-\tilde q_0$ contracting as $1-\digamma_{\mathrm{step}}\sigma_x^2$; the filter converges in the mean when $0<\digamma_{\mathrm{step}}<2/\sigma_x^2$, and the fixed point is $\tilde q_0$.

**Numeric check.** With $\tilde q_0=(0.9233805168766387,\,0.20519567041703082,\,-0.3077935056255462,\,0.10259783520851541)$ (normalized from $(0.9,0.2,-0.3,0.1)$), $\digamma_{\mathrm{step}}=0.05$, $x_n$ standard Gaussian in four coordinates, $200$ samples and $w_0=1$: the mean error falls from $0.3333$ over the first ten samples to $0.0$ (below $10^{-15}$) over the last ten, and the final weight equals $\tilde q_0$ to the displayed digits: $\lvert w_{200}-\tilde q_0\rvert=0.0$ in double precision. **The filter reaches the planted multiplier and stays there.**

## The Arithmetic

Per tap per sample the QLMS step is two quaternion products and one conjugate-product update: $3$ products of $16$ real multiplications each (naive quaternion rule) $=48$ multiplications and $36$ additions; in the complex $2\times2$ matrix carrier the same is $3$ products of $24$ multiplications (the ledger's Gauss row) $=72$ multiplications. **The quaternion carrier is cheaper than its matrix carrier for the one-tap update** because the update is a single quaternion product and the matrix form must multiply $2\times2$ matrices; the balance changes for a multi-tap filter, where the matrix form and the quaternion form cost the same per tap by the ledger.

For the reduced-biquaternion channel the filter is two independent complex filters (the idempotent coordinates), $6$ real multiplications per tap per channel at the Gauss count, and the two channels share the same step if the step is scalar.

## The Zero-Divisor Guard

A filter whose weight $w$ is a reduced biquaternion divides by nothing, so no guard is needed in the update; a **normalising step** $w/\sqrt{\langle w\rangle_{\mathrm{ts}}}$ needs the reduced norm $\langle w\rangle_{\mathrm{ts}}=Q_t^2+Q_r^2=Q_+Q_-$ (the product of the idempotent coordinates), which vanishes exactly on the two punctured idempotent lines. The guard is $Q_+\neq0$ and $Q_-\neq0$ before the division; a quaternion normalisation needs $\lvert w\rvert^2\neq0$, which fails only at $w=0$ because $\mathbb{H}$ is a division algebra.

## What the Algebra Buys and What It Does Not

**The claims.** One quaternion carries the three-axis sample and its scalar channel; the transform and the adaptive filter are written in one product; the QLMS update reaches the planted multiplier to the displayed digits and its condition is $\digamma_{\mathrm{step}}<2/\sigma_x^2$.

**The non-claims.** The quaternion transform does not preserve the convolution-of-products identity for a non-commuting kernel (the numbers $2.125$ and $0.75$); a paper that states the convolution theorem for a left kernel must place the kernel to commute or use the reduced/complex coordinates. The adaptive filter is not a new algorithm: its mean contraction is the classical LMS contraction with the quaternion variance. The reduced-biquaternion carrier does not add channels: it is two complex channels, and its transform is two complex transforms. And the transform's invertibility is the kernel's non-degeneracy, not a property of the data.

## Summary

The left-kernel quaternion transform $\tilde F_k=\sum_n e^{\vec u_{\mathrm{ker}}2\pi kn/N}\tilde x_n$ is unitary (Parseval $4.8125$ on the worked record) and its cyclic convolution does **not** satisfy $\tilde F(a*b)=\tilde F(a)\tilde F(b)$ for a non-commuting kernel ($2.125$ and $0.75$ discrepancy); the reduced algebra is two complex transforms with no kernel-placement question. The QLMS filter $w_{n+1}=w_n+\digamma_{\mathrm{step}} e_nx_n^*$ with $y_n=w_nx_n$ converges for $0<\digamma_{\mathrm{step}}<2/\sigma_x^2$ and reaches $\tilde q_0=(0.9233805168766387,0.20519567041703082,-0.3077935056255462,0.10259783520851541)$ to $0.0$ in $200$ samples at $\digamma_{\mathrm{step}}=0.05$, error $0.3333\to0.0$; the update costs $48$ real multiplications per tap and sample against $72$ in the matrix carrier; the zero-divisor guard is the non-vanishing of the kernel's norm (quaternion) or of the two idempotent coordinates (reduced).

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $x_n$ | The quaternion-valued sample |
| $\tilde F_k=\sum_n e^{\vec u_{\mathrm{ker}}2\pi kn/N}\tilde x_n$ | The left-kernel quaternion transform |
| $w_n$, $y_n$, $e_n$ | Weight, output, error of the QLMS filter |
| $\digamma_{\mathrm{step}}$ | The QLMS step |
| $\tilde q_0$ | The planted multiplier of the model |
| $Q_+,Q_-$ | The idempotent coordinates of a reduced element |

## Further Reading

- *Biquaternion Continuous Harmonic Analysis*, *Biquaternion Discrete Harmonic Analysis*, *Reduced Biquaternion Discrete Harmonic Analysis*, *Three Kernel Placements of the Biquaternion Fourier Transform*, *Inversion of the Biquaternion Fourier Transform: Poles, Tails and the Degenerate Set*, *Quaternion-Augmented Statistics* (this corpus).
- S. J. Sangwine and T. A. Ell, "Hypercomplex Fourier transforms of color images", *IEEE Transactions on Image Processing* **16** (2007) 22–35: the kernel placements and the colour-image transform.
- T. Bülow and G. Sommer, "Hypercomplex signals — a novel extension of the analytic signal to the multidimensional case", *IEEE Transactions on Signal Processing* **49** (2001) 2844–2852: the quaternion analytic signal.
- C. C. Took and D. P. Mandic, "The quaternion LMS algorithm for adaptive filtering of hypercomplex processes", *IEEE Transactions on Signal Processing* **57** (2009) 1316–1327: the QLMS filter and its step condition.
- B. C. Ujang, C. C. Took and D. P. Mandic, "Quaternion-valued nonlinear adaptive filtering", *IEEE Transactions on Neural Networks* **22** (2011) 1193–1206: the nonlinear extension.
- A. V. Oppenheim and R. W. Schafer, *Discrete-Time Signal Processing*, 3rd ed., Pearson, 2010: the sampling theorem and the convolution theorem in the complex case.
