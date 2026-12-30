# __Quaternion Signal Processing for Biomedical Time Series (simplified)__

----> <a href="../articles_physics/quaternion-signal-processing-for-biomedical-time-series.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A four-channel record is one quaternion series $x_n$; the left-kernel quaternion Fourier transform $\sum_nx_ne^{-i2\pi kn/N}$ is unitary (Parseval $\sum|X_k|^2=N\sum|x_n|^2$); the quaternion coherence is a single number in $[0,1]$; the cost equals four real transforms; the reduced carrier needs the zero-divisor guard.

**Symbols:** $x_n=(a_n,b_n,c_n,d_n)$ the four-channel record; $X_k$ the transform; $\gamma_{uv}$ the coherence; $|q|^2=qq^*$.

## The Load-Bearing Ideas

### 1. The transform

$X_k=\sum_{n=0}^{N-1}x_n\,e^{-i2\pi kn/N}\in\mathbb H$; Parseval $\sum_k|X_k|^2=N\sum_n|x_n|^2$.

Worked record $N=4$: $x_n=a_n+j b_n$ with $a=(1,1,2,-1)$, $b=(0.5,-1,0,1)$:
$X=(3+0.5j,\;-1-2i+0.5j-2k,\;3+0.5j,\;-1+2i+0.5j+2k)$; $\sum|X|^2=37.0=4\times9.25$. The $k$ component ($-2$ at $k=1$) is the kernel's $i$ coupling the $j$ channel.

### 2. The coherence

$\gamma_{uv}=|\sum u_nv_n^*|/\bigl(\sum|u|^2\bigr)^{1/2}\bigl(\sum|v|^2\bigr)^{1/2}\in[0,1]$, equal to $1$ iff right-proportional. Worked: $v=(0.8+0.3j,1.1-0.9j,1.7+0.2j,-0.7+1.2j)$: numerator $8.25$, $|u|=3.0414$, $|v|=2.7586$, $\gamma=0.9833$, phase $0$.

### 3. The arithmetic

Dense transform: $N^2$ quaternion–complex products of $16$ real multiplications; written in the four components, the transform is two complex transforms pairing $(a,b)$ and $(c,d)$: no gain, no loss against four real transforms. Coherence: one product per sample plus two norms.

### 4. The guard

$\mathbb H$: no zero divisors, $|q|^2=0\Rightarrow q=0$, so the coherence is defined whenever a record is nonzero. The reduced carrier: $|q|^2=0$ on the idempotent lines ($A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$) so a nonzero record can have zero reduced energy: **test the reduced norm before the division**.

## What the Article Does Not Claim

It does not claim a cheaper transform (four real channels packed). It does not claim diagnostic information: the clinical layer is untouched. It does not claim the coherence replaces per-channel spectra. The numbers are one synthetic record.

## Five-Sentence Summary

1. A four-channel record is one quaternion series and the left-kernel transform is unitary.
2. On the worked record the spectrum is $(3+0.5j,\;-1-2i+0.5j-2k,\;3+0.5j,\;-1+2i+0.5j+2k)$ with $\sum|X|^2=37.0=4\times9.25$.
3. The coherence of the worked pair is $0.9833$ with numerator $8.25$ and $|u||v|=8.3904$, phase $0$.
4. The transform costs the same as four real transforms and the coherence one product per sample.
5. In the reduced carrier the reduced norm must be tested before dividing (zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$).

## One-Sentence Version

A four-channel record as a quaternion series has a unitary Fourier transform ($\sum|X|^2=37.0=4\times9.25$ on the worked record) and a single coherence number ($0.9833$), at the cost of four real transforms, with the reduced-norm guard in the reduced carrier.

## What This Simplification Omits

- The proofs of Parseval and of the Cauchy–Schwarz bound; the notation table; the further reading; the discussion of the right-sided and two-sided variants.

Kept: the claim; the symbols; the transform with the worked spectrum; the coherence with its numbers; the arithmetic; the guard.
