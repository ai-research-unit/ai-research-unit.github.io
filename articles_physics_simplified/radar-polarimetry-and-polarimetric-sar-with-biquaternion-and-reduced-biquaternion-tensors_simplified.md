# __Radar Polarimetry and Polarimetric SAR with Biquaternion and Reduced-Biquaternion Tensors (simplified)__

----> <a href="../articles_physics/radar-polarimetry-and-polarimetric-sar-with-biquaternion-and-reduced-biquaternion-tensors.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A fully polarimetric image is a field of Pauli vectors $k\in\mathbb{C}^3$; its coherency matrix $T_3=\frac1L\sum_r k^{(r)}k^{(r)\dagger}$ is the physical second-order object from which the Cloude–Pottier entropy $\mathcal H$ and mean angle $\bar\alpha$ are read; the three Pauli channels carried as one reduced biquaternion per pixel give a tensor whose t-product is a spatial filter, not the coherency average; the zero-divisor set of the encoding is the two lines $k_2=0$, $k_1=\pm k_3$.

**Symbols:** $S$ the $2\times2$ complex scattering matrix, $S_{HH},S_{HV},S_{VH},S_{VV}$ its linear-basis elements; $k=\frac1{\sqrt2}(S_{HH}+S_{VV},\,S_{HH}-S_{VV},\,S_{HV}+S_{VH})$ the Pauli vector; $T_3$ the coherency matrix; $\eta_i$, $p_i=\eta_i/\sum\eta$; $\mathcal H=-\sum p_i\log_3 p_i$; $\alpha_i=\arccos\lvert u_{i1}\rvert$; $A\in\mathbb{B}_{\mathrm{red}}$ the pixel with idempotent coordinates $A_{(1)},A_{(2)}$ and reduced norm $\langle A\rangle_{\mathrm{ts}}$.

## The Load-Bearing Ideas

### 1. The Pauli channels

Three channels per pixel: odd-bounce (surface), even-bounce (double bounce), volume (cross-polar). Worked target $S=\begin{pmatrix}1&0.2i\\0.2i&0.5\end{pmatrix}$: $k=(1.0607,\,0.3536,\,0.2828i)$, $\lVert k\rVert^2=1.33$, i.e. $84.6\%$ surface, $12.5\%$ double bounce, $8.0\%$ volume.

### 2. The coherency matrix and its numbers

$T_3=\frac1L\sum_r k^{(r)}k^{(r)\dagger}$ (Hermitian, positive semidefinite); eigenvalues $\eta_1\ge\eta_2\ge\eta_3$, probabilities $p_i$, entropy $\mathcal H\in[0,1]$ ($0$: single mechanism, $1$: complete depolarisation), mean angle $\bar\alpha$ ($0^\circ$ surface, $90^\circ$ double bounce). For the $L=12$ ensemble with $S_{HH}=1$, $S_{VV}=0.5$, $S_{HV}=0.2i$ and Gaussian noise $0.15$: eigenvalues $1.3435,0.1167,0.0251$, $p=(0.9046,0.0786,0.0169)$, $\mathcal H=0.3272$, $\alpha=(20.57^\circ,77.71^\circ,73.77^\circ)$, $\bar\alpha=26.0^\circ$.

### 3. The reduced-biquaternion encoding

$A=k_1i+k_2(i\vec u_{\mathrm r})+k_3(-\vec u_{\mathrm r})\in\mathbb{B}_{\mathrm{red}}$; idempotent coordinates $A_{(1)}=k_2+i(k_1+k_3)$, $A_{(2)}=-k_2+i(k_1-k_3)$; recovery $k_1=\frac{A_{(1)}+A_{(2)}}{2i}$, $k_2=\operatorname{Re}\frac{A_{(1)}-A_{(2)}}{2}$, $k_3=\operatorname{Im}\frac{A_{(1)}-A_{(2)}}{2}$; reduced norm $\langle A\rangle_{\mathrm{ts}}=(ik_1)^2+(ik_2-k_3)^2=-(k_1^2+k_2^2-k_3^2)-2ik_2k_3$; zero divisors: $k_2=0$ with $k_1=\pm k_3$ (two real lines).

### 4. The two averages are not the same

- $T_3=\frac1L\sum_r k^{(r)}k^{(r)\dagger}$: incoherent average of Hermitian outer products in $\mathbb{C}^3$; the physical second-order statistic; the $(\mathcal H,\bar\alpha)$ object.
- $A_1*A_2$ (the t-product): a bilinear convolution in $\mathbb{B}_{\mathrm{red}}$, componentwise in the idempotent coordinates; a spatial filter, compression or detector.

**A tensor t-SVD of $A$ is not a substitute for $T_3$.**

### 5. The arithmetic

One $\mathbb{B}_{\mathrm{red}}$ product: $6$ real multiplications (idempotent, Gauss), $10$ additions; in four real coordinates $16$ multiplications. One Hermitian form $kk^\dagger$: $9$ complex products $=27$ real multiplications (Gauss), $6$ complex additions. The tensor algebra is cheaper and answers a different question.

## What the Article Does Not Claim

It does not claim the tensor product is the coherency average, nor that $\mathcal H$ and $\bar\alpha$ are defined on $A$: they are defined on $T_3$ alone. It does not claim the reduced norm is the scattered power: the power is $k_1^2+k_2^2+k_3^2$, while the reduced norm is $-(k_1^2+k_2^2-k_3^2)-2ik_2k_3$. It does not claim a zero divisor of the carrier is a zero divisor of the scattering: the physical data are three real channels. It does not use $\mathbb{B}$ here: the Pauli space is $\mathbb{C}^3$, not eight-real-dimensional.

## Five-Sentence Summary

1. The Pauli vector $k=\frac1{\sqrt2}(S_{HH}+S_{VV},S_{HH}-S_{VV},S_{HV}+S_{VH})$ carries the three scattering mechanisms; for the worked target it is $(1.0607,0.3536,0.2828i)$ with $\lVert k\rVert^2=1.33$.
2. The coherency matrix averages Hermitian outer products; for the $12$-look ensemble its eigenvalues give $\mathcal H=0.3272$ and $\bar\alpha=26.0^\circ$.
3. Carried as a reduced biquaternion, the three channels give the idempotent coordinates $A_{(1)}=k_2+i(k_1+k_3)$, $A_{(2)}=-k_2+i(k_1-k_3)$ and the reduced norm $-(k_1^2+k_2^2-k_3^2)-2ik_2k_3$.
4. The encoding's zero divisors are the two lines $k_2=0$, $k_1=\pm k_3$.
5. The t-product is a bilinear spatial filter, the coherency matrix is the physical second-order statistic, and the two must not be conflated.

## One-Sentence Version

The Pauli vector and the coherency matrix give the polarimetric physics ($\mathcal H=0.3272$, $\bar\alpha=26.0^\circ$ in the worked ensemble), the reduced biquaternion carries the three channels as a tensor whose t-product is a filter and whose zero divisors are $k_2=0$, $k_1=\pm k_3$.

## What This Simplification Omits

- The proofs of the worked Pauli vector, of the zero-divisor lines and of the normalisation; the notation table; the further reading; the discussion of the non-reciprocal fourth channel.

Kept: the claim; the symbols; the numbers; the distinction of the two averages; the arithmetic; the non-claims.
