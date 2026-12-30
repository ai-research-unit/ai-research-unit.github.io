# __Jones, Mueller and Stokes Calculus in Biquaternion Form__

----> <a href="../articles_physics_simplified/jones-mueller-and-stokes-calculus-in-biquaternion-form_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The polarimetry of a light beam is a calculus of four numbers: the Stokes vector $S=(S_0,S_1,S_2,S_3)$ of a beam, the Jones matrix $J\in SL(2,\mathbb{C})$ of a lossless optical element, and the Mueller matrix $M\in\mathbb{R}^{4\times4}$ of an element that may absorb or depolarise. This article writes the Jones matrix as a biquaternion element under the isomorphism $\mathbb{B}\cong M_2(\mathbb{C})$, computes the Mueller matrix from it, and writes the measurement sequence of a Stokes polarimeter with its inversion.

The corpus carries the polarization sphere and the Jones vector in *Pancharatnam's Phase and the Polarization Sphere in Biquaternionic Form*, and the polar decomposition of a biquaternion in *The Polar Decomposition of a Biquaternion*; the boost of a plane wave as a rotation and a dilation is in *The Boost of an Electromagnetic Plane Wave as a Rotation and a Dilation*, and the local complex structure in *Electromagnetism in Media: The Local Complex Structure at Work*. The standard calculus of Jones, Mueller and Stokes is the cited literature (Jones 1941; Mueller; Stokes 1852; the modern treatment of Goldstein and of Collett); the arithmetic row is from *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*.

**Conventions.** A Jones vector is $(E_x,E_y)^{\mathsf T}\in\mathbb{C}^2$. The Stokes vector is

$$
S_0=|E_x|^2+|E_y|^2,\quad S_1=|E_x|^2-|E_y|^2,\quad S_2=2\operatorname{Re}(E_xE_y^*),\quad S_3=2\operatorname{Im}(E_xE_y^*),
$$

with $S_0^2\ge S_1^2+S_2^2+S_3^2$ and equality for a fully polarized beam. The Poincaré sphere is the unit sphere of $(S_1,S_2,S_3)/S_0$.

## The Jones Matrix as a Biquaternion Element

**Proposition (the dictionary).** Under $\mathbb{B}\cong M_2(\mathbb{C})$, a Jones matrix $J=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ is the biquaternion element with the four complex coordinates $(a,b,c,d)$ in the matrix representation; the Pauli basis $I,\sigma_x,\sigma_y,\sigma_z$ maps to the four quaternion units, and the beam's coherency matrix $\rho=\tfrac12(S_0I+S_1\sigma_z+S_2\sigma_x+S_3\sigma_y)$ is a Hermitian biquaternion element. A lossless element has $J\in SL(2,\mathbb{C})$, $\det J=1$, and acts on the Stokes vector as the rotation of the Poincaré sphere: for the retarder of phase $\delta$ about the axis $\vec u_{\mathrm{opt}}$,

$$
J = \cos\frac{\delta}{2}\,I - i\sin\frac{\delta}{2}\,\vec u_{\mathrm{opt}}\cdot\sigma,\qquad
S' = R_{\vec u_{\mathrm{opt}}}(\delta)\,S ,
$$

with $R_{\vec u_{\mathrm{opt}}}(\delta)$ the rotation by $\delta$ about $\vec u_{\mathrm{opt}}$ in the sphere's frame: **a retarder is a rotation of the Poincaré sphere and a rotator is a rotation by twice its angle.**

*Proof.* The Pauli matrices obey $\sigma_i\sigma_j=\delta_{ij}I+i\digamma_{\mathrm{lev},ijk}\sigma_k$, so $(\vec u_{\mathrm{opt}}\cdot\sigma)^2=I$ and the exponential of $-i\frac{\delta}{2}\vec u_{\mathrm{opt}}\cdot\sigma$ is the displayed matrix; its adjoint action on $\rho=\tfrac12(S_0I+\vec S\cdot\sigma)$ rotates $\vec S$ by the angle $\delta$ about $\vec u_{\mathrm{opt}}$ because the adjoint action of $SU(2)$ on the Lie algebra $\mathfrak{su}(2)$ is the rotation of $SO(3)$ by the double cover.

**The dictionary is a carrier, not a new calculus.** The biquaternion form of a Jones matrix is the complex $2\times2$ matrix; the isomorphism is the reason a biquaternion optical calculus has exactly the arithmetic of the Jones calculus and no other.

## The Mueller Matrix

**Definition.** For a Jones matrix $J$ the **Mueller matrix** is the real $4\times4$ matrix of the map $\rho\mapsto J\rho J^\dagger$ on the Stokes vector:

$$
(S_0',S_1',S_2',S_3')^{\mathsf T} = M\,(S_0,S_1,S_2,S_3)^{\mathsf T},\qquad
M_{ij}=\tfrac12\operatorname{tr}\bigl(\sigma_i\,J\,\sigma_j\,J^\dagger\bigr),
$$

with $\sigma_0=I$. For an element that is not a single Jones matrix (absorption, depolarisation) the Mueller matrix is any real matrix mapping Stokes vectors to Stokes vectors with $S_0'\ge0$ and the output on or inside the Poincaré sphere.

**Proposition (the worked matrices).** With the convention above:

| element | Jones matrix | Mueller matrix |
|---|---|---|
| quarter-wave plate, fast axis $x$ | $\mathrm{diag}(1,i)$ | $\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}$ |
| quarter-wave plate, fast axis $y$ | $\mathrm{diag}(i,1)$ | $\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&-1\\0&0&1&0\end{pmatrix}$ |
| $x$-polariser | $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $\dfrac12\begin{pmatrix}1&1&0&0\\1&1&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$ |
| $45^\circ$-polariser | $\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $\dfrac12\begin{pmatrix}1&0&1&0\\0&0&0&0\\1&0&1&0\\0&0&0&0\end{pmatrix}$ |

The quarter-wave plate fast-$x$ row is the rotation $S_1'=S_1$, $S_2'=S_3$, $S_3'=-S_2$; both polarisers halve $S_0$ for an unpolarised input and transmit the aligned state fully.

*Proof.* Substitute $J$ into $M_{ij}=\tfrac12\operatorname{tr}(\sigma_iJ\sigma_jJ^\dagger)$ and use the Pauli algebra; or act with $J$ on the four density matrices of the basis Stokes vectors and read the output components, which is the computation that confirms the table.

**The worked state.** For the fully polarized input $S=(1,0.6,0,0.8)$ the Jones vector is $E_x=\sqrt{0.8}$, $E_y=-0.4\,i/\sqrt{0.8}$ (check: $S_1=0.8-0.2=0.6$, $S_2=2\operatorname{Re}(E_xE_y^*)=0$, $S_3=2\operatorname{Im}(E_xE_y^*)=0.8$). The fast-$x$ quarter-wave plate gives $S'=(1,0.6,0.8,0)$ and the fast-$y$ plate gives $S'=(1,0.6,-0.8,0)$: **the two plates rotate the linear/circular plane in opposite senses and leave $S_1$ untouched.**

**Depolarisation and the polar decomposition.** A depolarising element has $M$ with $S_0' < S_0$ for some inputs; the **differential Mueller decomposition** writes $M=M_D M_R M_P$ into a diattenuator $M_D$, a retarder $M_R$ and a depolariser $M_P$ (standard literature, the polar decomposition of the Mueller matrix). In the biquaternion form the same decomposition is the polar decomposition of the complex matrix: $J=U\lvert J\rvert$ with $U$ unitary and $\lvert J\rvert$ Hermitian positive. *The Polar Decomposition of a Biquaternion* carries the algebra; this article uses it and does not re-derive it.

## The Stokes Polarimeter

**The measurement sequence.** Six intensities at the analyser settings $0^\circ,45^\circ,90^\circ,135^\circ$ (linear) and right/left circular: $I_0,I_{45},I_{90},I_{135},I_R,I_L$. The measurement matrix is

$$
\mathcal{M} = \begin{pmatrix}
1&1&0&0\\ 1&0&1&0\\ 1&-1&0&0\\ 1&0&-1&0\\ 1&0&0&1\\ 1&0&0&-1
\end{pmatrix},\qquad
\mathcal{M}^{\mathsf T}\mathcal{M} = \operatorname{diag}(6,2,2,2) ,
$$

so the least-squares estimate is

$$
S_{\mathrm{est}} = (\mathcal{M}^{\mathsf T}\mathcal{M})^{-1}\mathcal{M}^{\mathsf T} I
= \Bigl(\frac{\mathcal{M}^{\mathsf T} I}{6},\;\frac{I_0-I_{90}}{2},\;\frac{I_{45}-I_{135}}{2},\;\frac{I_R-I_L}{2}\Bigr)^{\mathsf T}.
$$

**The consistency check.** For a valid measurement $I_0+I_{90}=I_{45}+I_{135}=I_R+I_L$, and the residual of that equality is the instrument's check. The inversion's condition number is $6/2=3$ (the ratio of the normal matrix's diagonal entries), fixed by the design and independent of the beam.

**The worked sequence.** With $(I_0,I_{45},I_{90},I_{135},I_R,I_L)=(1.5,\,1.1,\,0.5,\,0.9,\,0.6,\,1.4)$: $I_0+I_{90}=2.0$, $I_{45}+I_{135}=2.0$, $I_R+I_L=2.0$; the estimate is $S_{\mathrm{est}}=(2,\,1,\,0.2,\,-0.8)$, of degree of polarization $\sqrt{1+0.04+0.64}/2 = 0.648$ (partially polarized), and the least-squares residual vanishes because the data are consistent.

*Proof.* The normal matrix is the displayed diagonal (every row has one nonzero per block), and $\mathcal{M}^{\mathsf T}I$ is the vector of sums and differences displayed; the inverse of a diagonal matrix is the diagonal of reciprocals.

## The Arithmetic

Per element: a Jones map is a $2\times2$ complex matrix-vector product, $4$ complex products ($12$ real multiplications with Gauss's rule) and $2$ complex additions; the same map as a Mueller matrix is a real $4\times4$ matrix-vector product, $16$ real multiplications. **The Jones form is the cheaper per application ($12$ against $16$), while the Mueller form carries depolarisation and the Jones form does not.** A product of two Jones matrices costs $24$ real multiplications in the matrix carrier (the ledger's biquaternion row, $2\times2$ complex, Gauss) against $64$ real multiplications for a product of two real $4\times4$ Mueller matrices. **A product of Jones matrices is cheaper than a product of Mueller matrices**, and an application to a beam is $12$ against $16$. The polarimeter inversion is the four scalar combinations above: $4$ additions and $4$ multiplications by constants ($1/6$ and three halves).

## The Zero-Divisor Guard

The Jones matrix is a biquaternion element; a general biquaternion element is not invertible when its complex determinant vanishes — the singular $2\times2$ complex matrices are the zero-divisor set of $\mathbb{B}$. A lossless element has $\det J=1$ and is invertible; a polariser has $\det J=0$ and is a zero divisor, which is why a polariser cannot be undone. In the reduced-biquaternion display (the idempotent coordinates of the two circular channels) a polariser has one zero coordinate. **The guard is the non-vanishing of $\det J$ before any inversion; the polariser is the explicit zero divisor of the calculus.**

## What the Biquaternion Form Makes Compact and What It Merely Re-names

**The claim.** The biquaternion form writes the four Jones entries as one element of $\mathbb{B}$, the coherency matrix as one Hermitian element, and the retarder as the exponential of one imaginary element (the versor form of the rotation); the Poincaré sphere action is the $SU(2)$ rotation by the double cover.

**The non-claims.** It does not change the arithmetic: the biquaternion Jones calculus is the complex $2\times2$ Jones calculus by the isomorphism. It does not supply the Mueller calculus: the Mueller matrix is the real adjoint action, $16$ entries, and the biquaternion element has $8$ real entries; the two are different carriers. It does not make a polariser invertible: $\det J=0$ is the zero-divisor set. It does not re-derive the polar decomposition of a Jones matrix, which is the subject of a non-public reserve note and of the standard literature.

## Summary

Under $\mathbb{B}\cong M_2(\mathbb{C})$ a Jones matrix is a biquaternion element, the coherency matrix $\rho=\tfrac12(S_0I+S_1\sigma_z+S_2\sigma_x+S_3\sigma_y)$ is Hermitian, and a retarder of phase $\delta$ about $\vec u_{\mathrm{opt}}$ is $J=\cos\frac{\delta}{2}I-i\sin\frac{\delta}{2}\vec u_{\mathrm{opt}}\cdot\sigma$, rotating the Poincaré sphere by $\delta$; a rotator rotates by twice its angle. The Mueller matrix $M_{ij}=\tfrac12\operatorname{tr}(\sigma_iJ\sigma_jJ^\dagger)$: quarter-wave fast $x$ sends $(S_1,S_2,S_3)\mapsto(S_1,S_3,-S_2)$, fast $y$ to $(S_1,-S_3,S_2)$, and the polarisers to $\tfrac12(S_0\pm\ldots)$ with the transmitted state fully polarized. The input $S=(1,0.6,0,0.8)$ goes to $(1,0.6,0.8,0)$ and $(1,0.6,-0.8,0)$ under the two plates. The six-setting polarimeter has $\mathcal{M}^{\mathsf T}\mathcal{M}=\operatorname{diag}(6,2,2,2)$, estimate $(2,1,0.2,-0.8)$ for the worked intensities, degree $0.648$, consistency residual zero, condition number $3$; a Jones product costs $12$ real multiplications (Gauss) against $16$ for a Mueller product, and the zero-divisor guard is $\det J\neq0$ with the polariser the explicit zero divisor.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $S=(S_0,S_1,S_2,S_3)$ | The Stokes vector |
| $J\in SL(2,\mathbb{C})$ | The Jones matrix of a lossless element |
| $M$, $M_{ij}=\tfrac12\operatorname{tr}(\sigma_iJ\sigma_jJ^\dagger)$ | The Mueller matrix |
| $\mathcal{M}$ | The measurement matrix of the six-setting polarimeter |
| $\rho=\tfrac12(S_0I+\vec S\cdot\sigma)$ | The coherency matrix, a Hermitian biquaternion element |
| $\delta$, $\vec u_{\mathrm{opt}}$ | Phase and axis of a retarder |

## Further Reading

- *Pancharatnam's Phase and the Polarization Sphere in Biquaternionic Form*, *The Polar Decomposition of a Biquaternion*, *The Boost of an Electromagnetic Plane Wave as a Rotation and a Dilation*, *Electromagnetism in Media: The Local Complex Structure at Work* (this corpus).
- R. C. Jones, "A new calculus for the treatment of optical systems", *Journal of the Optical Society of America* **31** (1941) 488–493: the Jones calculus.
- H. Mueller, "The foundation of optics", *Journal of the Optical Society of America* **38** (1948) 661: the Mueller calculus.
- G. G. Stokes, "On the composition and resolution of streams of polarized light from different sources", *Transactions of the Cambridge Philosophical Society* **9** (1852) 399–416: the Stokes parameters.
- D. Goldstein, *Polarized Light*, 3rd ed., CRC Press, 2010: the Mueller matrices and the polar decomposition.
- E. Collett, *Polarized Light in Fiber Optics*, SPIE Press, 2003: the Stokes polarimeter and its inversion.
- J. M. P. van der Veen, "Polarimetric radar" (the coherency matrix), and S. R. Cloude, *Polarisation: Applications in Remote Sensing*, Oxford University Press, 2009: the coherency matrix used in the radar article of this category.
