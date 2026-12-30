# __Radar Polarimetry and Polarimetric SAR with Biquaternion and Reduced-Biquaternion Tensors__

----> <a href="../articles_physics_simplified/radar-polarimetry-and-polarimetric-sar-with-biquaternion-and-reduced-biquaternion-tensors_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A fully polarimetric radar measures, for each resolution cell, the $2\times2$ complex scattering matrix $S=\begin{pmatrix}S_{HH}&S_{HV}\\S_{VH}&S_{VV}\end{pmatrix}$ of the target in the linear (H,V) basis. The Pauli decomposition writes $S$ as a sum of four elementary scattering mechanisms, the coherency matrix $T_3$ is the incoherent average of the Pauli vector's outer product, and the Cloude–Pottier entropy and mean angle $(\mathcal H,\bar\alpha)$ are read from its eigenvalues and eigenvectors. A polarimetric SAR image is a spatial array of such data: three Pauli channels per pixel.

This article writes the Pauli channels as the three imaginary units of a reduced biquaternion tensor, computes the Cloude–Pottier numbers of a worked coherency matrix, and separates two averages that are often conflated: **the incoherent average that forms the coherency matrix** (an outer product in $\mathbb{C}^3$, the Hermitian form) and **the algebra product of the reduced biquaternion tensor** (a convolution in $\mathbb{B}_{\mathrm{red}}$). The first is the physical second-order statistics; the second is a spatial filter. The article states which is which and does not let the tensor product stand in for the coherency matrix.

**The corpus links.** *The t-Product of Reduced Biquaternion Tensors*, *The Singular Value Decomposition of a Reduced Biquaternion Tensor*, *The Rank of a Reduced Biquaternion Tensor and its Low-Rank Approximation*, *Color Video Compression and Deblurring with Reduced Biquaternion Tensors* carry the tensor side; *The Four Products, Their Forms and Their Algebraic Norms* and *The Peirce Basis of the Reduced Biquaternion Algebra* carry the algebra. The standard polarimetry is the cited literature (Sinclair 1950; Huynen 1970; Cloude and Pottier 1996; Lee and Pottier 2009). The arithmetic row is from *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

## The Pauli Decomposition

**Definition.** With reciprocity $S_{HV}=S_{VH}$ the **Pauli vector** is

$$
k=\frac1{\sqrt2}\begin{pmatrix}S_{HH}+S_{VV}\\ S_{HH}-S_{VV}\\ S_{HV}+S_{VH}\end{pmatrix}\in\mathbb{C}^3 ,
$$

and the scattering matrix is $S=\frac1{\sqrt2}\bigl(k_1\sigma_0+k_2\sigma_z+k_3\sigma_x\bigr)$ in the Pauli basis. The three components are the **odd-bounce** (surface), **even-bounce** (double-bounce) and **volume** (cross-polar) channels; without reciprocity a fourth component $i(S_{HV}-S_{VH})$ is kept and $k\in\mathbb{C}^4$.

**Proposition (the worked target).** For $S=\begin{pmatrix}1&0.2i\\0.2i&0.5\end{pmatrix}$:

$$
k=(1.0607,\;0.3536,\;0.2828i),\qquad \lVert k\rVert^2=1.33 ,
$$

so the target is dominated by the odd-bounce channel ($\lvert k_1\rvert^2=1.125$, $84.6\%$ of the power), with $12.5\%$ double bounce and $8.0\%$ volume, and the relative phase of the volume channel is $\pi/2$.

*Proof.* Substitute into the definition: $(1+0.5)/\sqrt2=1.06066$, $(1-0.5)/\sqrt2=0.35355$, $\sqrt2\,(0.2i)=0.28284i$; the squared moduli are $1.125$, $0.125$ and $0.08$, whose sum is $1.33$, the Frobenius norms of $S$ ($\lvert1\rvert^2+\lvert0.5\rvert^2+2\lvert0.2i\rvert^2=1.33$).

## The Coherency Matrix and the Entropy

**Definition.** For an ensemble $\{k^{(r)}\}_{r=1}^{L}$ (the looks, or the spatial average) the **coherency matrix** is

$$
T_3=\frac1L\sum_{r=1}^{L} k^{(r)}k^{(r)\dagger}\in\mathbb{C}^{3\times3},\qquad T_3=T_3^\dagger,\quad T_3\succeq0 .
$$

Its eigenvalues $\eta_1\ge\eta_2\ge\eta_3\ge0$ give the probabilities $p_i=\eta_i/\sum_j\eta_j$; the **entropy** and the **mean angle** are

$$
\mathcal H = -\sum_{i=1}^{3}p_i\log_3 p_i\in[0,1],\qquad
\bar\alpha=\sum_{i=1}^{3}p_i\,\alpha_i,\qquad \alpha_i=\arccos\lvert u_{i1}\rvert ,
$$

with $u_i$ the normalized eigenvectors and $u_{i1}$ their first component.

**Property (scattering-type interpretation).** $\mathcal H=0$ is a deterministic target (one nonzero eigenvalue, a single scattering mechanism); $\mathcal H=1$ is a completely depolarising target (equal eigenvalues). The angle $\alpha$ runs from $0^\circ$ (surface) through $45^\circ$ to $90^\circ$ (double bounce).

**The worked ensemble.** Averaging $L=12$ scattering matrices with $S_{HH}=1$, $S_{VV}=0.5$, $S_{HV}=0.2i$ and independent Gaussian noise of standard deviation $0.15$ in each real component gives $T_3$ with eigenvalues $1.3435,\,0.1167,\,0.0251$, probabilities $0.9046,\,0.0786,\,0.0169$, entropy

$$
\mathcal H=0.3272,\qquad (\alpha_1,\alpha_2,\alpha_3)=(20.57^\circ,\,77.71^\circ,\,73.77^\circ),\qquad \bar\alpha=26.0^\circ .
$$

**The reading.** $\mathcal H=0.33$ is moderately low (a dominant mechanism with some spread) and $\bar\alpha=26^\circ$ is close to the surface-bounce angle ($0$–$45^\circ$); the dominant eigenvector's angle $20.57^\circ$ carries the interpretation, and the two secondary eigenvalues ($\mathcal H$ contributions $0.079$ and $0.017$) are the noise.

*Proof.* The eigenvalues are computed by the Hermitian Jacobi rotation (the off-diagonal element is annihilated in the complex phase, and the diagonal converges to $10^{-14}$); the probabilities, entropy and angles are the definitions above. The ensemble is a simulation with the stated seed and noise, not a measurement.

## The Reduced-Biquaternion Tensor Encoding

**Definition.** The three Pauli channels per pixel form the **reduced biquaternion tensor**

$$
A(m,n)=k_1(m,n)\,i+k_2(m,n)\,(i\vec u_{\mathrm r})+k_3(m,n)\,(-\vec u_{\mathrm r})\in\mathbb{B}_{\mathrm{red}},
$$

the encoding of *Color Video Compression and Deblurring with Reduced Biquaternion Tensors* with the three Pauli channels in place of the three colour channels. In the idempotent coordinates the two channels are

$$
A_+=k_2+i(k_1+k_3),\qquad A_-=-k_2+i(k_1-k_3),
$$

and the Pauli channels are recovered by $k_1=\frac{A_++A_-}{2i}$, $k_2=\operatorname{Re}\frac{A_+-A_-}{2}$, $k_3=\operatorname{Im}\frac{A_+-A_-}{2}$.

**Proposition (the zero-divisor set of the encoding).** A pure three-channel pixel is a zero divisor of $\mathbb{B}_{\mathrm{red}}$ exactly when one idempotent coordinate vanishes, that is

$$
k_2=0\ \text{ and }\ (k_1=k_3\ \text{ or }\ k_1=-k_3),
$$

two real lines in $\mathbb{R}^3$. **A pixel on one of those lines annihilates one idempotent channel; a t-SVD or a tensor equation over $\mathbb{B}_{\mathrm{red}}$ that divides by the pixel's reduced norm fails there.** The reduced norm is $\langle A\rangle_{\mathrm{ts}}=(ik_1)^2+(ik_2-k_3)^2=-(k_1^2+k_2^2-k_3^2)-2ik_2k_3$, which equals $A_+A_-$; its modulus vanishes on the two lines, and its real part is minus the Lorentzian quadratic form of the three channels.

*Proof.* $A_+=0$ gives $k_2=0$ and $k_1+k_3=0$; $A_-=0$ gives $k_2=0$ and $k_1-k_3=0$. The reduced norm is the determinant of multiplication, and the inverse exists exactly when both idempotent coordinates are nonzero (*Introduction to the Algebra of the Reduced Biquaternions*). The expansion of the product is the multiplication table.

**The distinction stated once (the two averages).**

1. **The coherency matrix** $T_3=\frac1L\sum_r k^{(r)}k^{(r)\dagger}$ is an average of outer products in $\mathbb{C}^3$, i.e. of the *Hermitian* form $\langle\cdot,\cdot\rangle$ of the Pauli space; it is the object the physical polarimetry defines, and the $(\mathcal H,\bar\alpha)$ numbers are read from it. The average is incoherent: the phases between the channels are destroyed by the sum over looks.
2. **The algebra product of the tensor** $A_1*A_2$ is a convolution in $\mathbb{B}_{\mathrm{red}}$, a *bilinear* product; its idempotent coordinates multiply the two channels componentwise. It is a spatial filter or an approximation, not the second-order statistics.

**A tensor t-SVD of $A$ is therefore not a substitute for $T_3$.** It is a low-rank approximation of the Pauli field: a speckle filter, a compression, or an anomaly detector. The numbers $(\mathcal H,\bar\alpha)$ remain the coherency matrix's.

**The bilinear count.** One algebra product of two pixels costs $6$ real multiplications in the idempotent coordinates (Gauss) and $16$ real multiplications in the four real coordinates (the ledger); the outer product $kk^\dagger$ is a Hermitian form, $9$ complex multiplications per pixel ($27$ real multiplications in the Gauss form) and $12$ real additions.

## The Arithmetic Against the Baselines

For a $n_1\times n_2$ image with three Pauli channels:

| operation | per pixel | baseline |
|---|---|---|
| one Pauli vector and its norm | $3$ complex squares $(9$ real mults, $4$ adds), $1$ real square | same in the $3$-channel real store |
| one pixel product $\mathbb{B}_{\mathrm{red}}$ | $6$ real mults (Gauss), $10$ adds | same as pair of complex products |
| one pixel product in four real coordinates | $16$ real mults, $12$ adds | the first row of the ledger |
| one Hermitian form $kk^\dagger$ | $9$ complex products ($27$ real mults Gauss), $6$ complex adds | the coherency matrix of the polarimetry literature |
| the $(\mathcal H,\bar\alpha)$ of one $T_3$ | a $3\times3$ Hermitian eigenproblem, $\sim 30$ complex products | the Cloude–Pottier implementation |

**The reading of the table.** The tensor algebra is cheaper per element than the coherency matrix; it also says something else. The comparison is not one of cost but of object: $A$ is a field of first-order scattering vectors, $T_3$ is a second-order statistic.

## What the Reduced-Biquaternion Form Buys and What It Does Not

**The claims.** One $\mathbb{B}_{\mathrm{red}}$ element carries the three Pauli channels per pixel and one idempotent pair encodes them as two complex images; a spatial filter is a t-product; the zero-divisor set of the encoding is the two lines $k_2=0$, $k_1=\pm k_3$ with the reduced norm $\langle A\rangle_{\mathrm{ts}}=-(k_1^2+k_2^2-k_3^2)-2ik_2k_3$.

**The non-claims.** The tensor product is not the coherency average, and $(\mathcal H,\bar\alpha)$ is defined on $T_3$ alone. The reduced norm is not the total scattered power (the power is $k_1^2+k_2^2+k_3^2$, the Euclidean norm of the three channels, and the reduced norm is the Lorentzian form $(k_1^2+k_2^2-k_3^2)$ plus a cross term). A zero divisor of the encoding is not a zero divisor of the physical scattering: it is a zero divisor of the chosen carrier, and the physical data remain three real channels. The biquaternion algebra $\mathbb{B}$ is not used here: the Pauli space is complex three-dimensional, not eight-real-dimensional; its Hermitian form is the coherency matrix, not a biquaternion norm.

## Summary

The Pauli decomposition $k=\frac1{\sqrt2}(S_{HH}+S_{VV},\,S_{HH}-S_{VV},\,S_{HV}+S_{VH})$ gives for $S=\begin{pmatrix}1&0.2i\\0.2i&0.5\end{pmatrix}$ the vector $(1.0607,0.3536,0.2828i)$, $\lVert k\rVert^2=1.33$ ($84.6\%$ surface, $12.5\%$ double bounce, $8.0\%$ volume). The coherency matrix of a $12$-look ensemble has eigenvalues $1.3435,0.1167,0.0251$, entropy $\mathcal H=0.3272$, angles $(20.57^\circ,77.71^\circ,73.77^\circ)$ and mean $\bar\alpha=26.0^\circ$. The three channels carried as a reduced biquaternion give the idempotent coordinates $A_+=k_2+i(k_1+k_3)$, $A_-=-k_2+i(k_1-k_3)$, the reduced norm $-(k_1^2+k_2^2-k_3^2)-2ik_2k_3$, and the zero-divisor set $k_2=0$, $k_1=\pm k_3$ (two real lines). **The coherency matrix is the physical second-order object; the reduced-biquaternion tensor is a first-order field and its t-product a spatial filter; the two must not be conflated.**

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S$, $S_{HH},S_{HV},S_{VH},S_{VV}$ | The scattering matrix and its linear-basis elements |
| $k=\frac1{\sqrt2}(S_{HH}+S_{VV},S_{HH}-S_{VV},S_{HV}+S_{VH})$ | The Pauli (scattering) vector |
| $T_3=\frac1L\sum_r k^{(r)}k^{(r)\dagger}$ | The coherency matrix |
| $\eta_i$, $p_i$ | Eigenvalues and probabilities |
| $\mathcal H$, $\bar\alpha$, $\alpha_i=\arccos\lvert u_{i1}\rvert$ | Entropy, mean angle, eigenvector angle |
| $A\in\mathbb{B}_{\mathrm{red}}$ | The reduced-biquaternion pixel carrying the three Pauli channels |
| $A_+,A_-$, $\langle A\rangle_{\mathrm{ts}}$ | Idempotent coordinates and reduced norm |

## Further Reading

- J. R. Huynen, "Phenomenological theory of radar targets", PhD thesis, Delft University of Technology, 1970: the target decomposition.
- S. R. Cloude and E. Pottier, "A review of target decomposition theorems in radar polarimetry", *IEEE Transactions on Geoscience and Remote Sensing* **34** (1996) 498–518: the entropy/angle decomposition of $T_3$.
- J. S. Lee and E. Pottier, *Polarimetric Radar Imaging: From Basics to Applications*, CRC Press, 2009: the coherency matrix, speckle filter and polarimetric SAR.
- S. R. Cloude, *Polarisation: Applications in Remote Sensing*, Oxford University Press, 2009: the Pauli decomposition and the $(\mathcal H,\bar\alpha)$ plane.
- *The t-Product of Reduced Biquaternion Tensors*, *The Singular Value Decomposition of a Reduced Biquaternion Tensor*, *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*, *The Peirce Basis of the Reduced Biquaternion Algebra* (this corpus).
- Cui-E Yu, X. Liu, H. Luo and Y. Zhang, "Reduced biquaternion tensors and applications in color video processing": the reduced-biquaternion tensor product.
