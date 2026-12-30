# __Quaternion and Reduced-Biquaternion Signal Processing (simplified)__

----> <a href="../articles_physics/quaternion-and-reduced-biquaternion-signal-processing.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A three-axis record carried as a quaternion time series has a left-kernel transform that is unitary (Parseval holds) but whose cyclic convolution theorem fails for a non-commuting kernel; the quaternion least-mean-squares filter $w_{n+1}=w_n+\digamma_{\mathrm{step}} e_nx_n^*$ converges for $0<\digamma_{\mathrm{step}}<2/\sigma_x^2$ and reaches its planted multiplier; the reduced-biquaternion case is two complex channels with no kernel-placement question; the zero-divisor guard is the non-vanishing of the kernel's norm or of the two idempotent coordinates.

**Symbols:** $x_n$ the quaternion sample; $F_k=\sum_{n=0}^{N-1}e^{i2\pi kn/N}x_n$ the left-kernel transform with $e^{i\theta}=\cos\theta+i\sin\theta$; $w_n,y_n,e_n$ weight, output and error of the QLMS filter; $\digamma_{\mathrm{step}}$ the step; $\tilde q_0$ the planted multiplier; $Q_+=Q_t-iQ_r$, $Q_-=Q_t+iQ_r$ the idempotent coordinates of a reduced element.

## The Load-Bearing Ideas

### 1. Parseval holds

For the record $x=\bigl((1,0.5,0,0),(0,1,-0.5,0),(0.5,0,1,0.25),(0,0,0,1)\bigr)$ the transform is $F=\bigl((1.5,1.5,0.5,1.25),(1.5,0.5,-2.0,0.25),(1.5,-0.5,1.5,-0.75),(-0.5,0.5,0.0,-0.75)\bigr)$, and $\sum_n\lvert x_n\rvert^2=\tfrac1N\sum_k\lvert F_k\rvert^2=4.8125$ because the kernels are unit quaternions.

### 2. The convolution theorem fails for a non-commuting kernel

$F(a*b)_k=\sum_{m,l}e^{i\theta_k(m+l)}a_mb_l$ while $F(a)_kF(b)_k=\sum_{m,l}e^{i\theta_km}a_m\,e^{i\theta_kl}b_l$; the two differ by moving the kernel past $a_m$. With $y=\bigl((0,0,1,0),(0.5,0.5,0,0),(0,0,0,0.5),(0.25,0,0,0)\bigr)$ the discrepancy is $0$ at $k=0,2$ and $2.125$ at $k=1$, $0.75$ at $k=3$ (right-kernel: $2.5$ at $k=1,3$). The fix: a componentwise convolution in the idempotent/complex coordinates, or a kernel placed to commute.

### 3. The reduced case is two complex channels

$\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$: the transform is two complex transforms of the two channels, the convolution is componentwise cyclic, and the theorem holds in each channel; there is no kernel-placement question.

### 4. Sampling and the degenerate set

The Shannon interpolation of a band-limited record is the corpus's sampling statement; the transform is invertible exactly when the kernel does not meet the zero-divisor cone on the frequency support — for $\mathbb{H}$ the null cone of the quaternion norm, for $\mathbb{B}_{\mathrm{red}}$ the two punctured idempotent lines (one channel lost).

### 5. The adaptive filter

$y_n=w_nx_n$, $e_n=d_n-y_n$, $w_{n+1}=w_n+\digamma_{\mathrm{step}} e_nx_n^*$: steepest descent on $\lvert e_n\rvert^2$, mean contraction $1-\digamma_{\mathrm{step}}\sigma_x^2$. Numerically, with $\tilde q_0=(0.9233805168766387,0.20519567041703082,-0.3077935056255462,0.10259783520851541)$, $\digamma_{\mathrm{step}}=0.05$, Gaussian $x_n$, $200$ samples, $w_0=1$: mean error $0.3333$ over the first ten samples, $0.0$ over the last ten, $\lvert w_{200}-\tilde q_0\rvert=0.0$ in double precision. Per tap per sample: $48$ real multiplications in the quaternion carrier against $72$ in the $2\times2$ complex matrix carrier; the reduced case is two complex filters at $6$ multiplications per tap per channel.

## What the Article Does Not Claim

It does not claim the quaternion convolution theorem: the numbers $2.125$ and $0.75$ refute it for a non-commuting kernel. It does not claim the adaptive filter is a new algorithm: its mean contraction is the classical LMS contraction. It does not claim the reduced carrier adds channels: it is two complex channels. It does not claim the transform's invertibility is a property of the data: it is the kernel's non-degeneracy. It does not claim the QLMS filter is globally convergent: the condition given is the mean contraction $0<\digamma_{\mathrm{step}}<2/\sigma_x^2$.

## Five-Sentence Summary

1. The left-kernel quaternion transform is unitary, with both sides of Parseval equal to $4.8125$ on the worked record.
2. Its cyclic convolution does not satisfy the transform-of-products identity for a non-commuting kernel: discrepancy $2.125$ at $k=1$ and $0.75$ at $k=3$.
3. The reduced-biquaternion transform is two complex transforms with the convolution theorem holding in each channel separately.
4. The QLMS filter $w_{n+1}=w_n+\digamma_{\mathrm{step}} e_nx_n^*$ converges for $0<\digamma_{\mathrm{step}}<2/\sigma_x^2$ and reaches $\tilde q_0$ to $0.0$ in $200$ samples at $\digamma_{\mathrm{step}}=0.05$ with error $0.3333\to0.0$, at $48$ multiplications per tap per sample against $72$ in the matrix carrier.
5. The zero-divisor guard is the non-vanishing of the kernel's norm (quaternion) or of $Q_+,Q_-$ (reduced).

## One-Sentence Version

The quaternion transform is unitary but does not turn cyclic convolution into a product unless the kernel commutes, the reduced transform is two complex transforms, and the QLMS filter converges to its planted multiplier under $0<\digamma_{\mathrm{step}}<2/\sigma_x^2$ with the zero-divisor guard stated.

## What This Simplification Omits

- The proofs of Parseval, of the convolution failure, of the convergence condition and of the sampling statement; the notation table and the further reading; the discussion of the analytic signal and the degenerate set's derivation.

Kept: the claim; the symbols; the transform record and its numbers; the discrepancy numbers; the trajectory numbers; the arithmetic counts; the guard.
