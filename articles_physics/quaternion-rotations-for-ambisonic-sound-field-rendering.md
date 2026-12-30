# __Quaternion Rotations for Ambisonic Sound-Field Rendering__

----> <a href="../articles_physics_simplified/quaternion-rotations-for-ambisonic-sound-field-rendering_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A first-order ambisonic signal is a four-number record per sample: the pressure $W$ and the three velocity components $(X,Y,Z)$. A plane wave from the direction $\vec u_{\mathrm{src}}$ carries the coefficient vector $(1,\vec u_{\mathrm{src}})$; a rotation of the whole sound field is a rotation of the four-vector, and for a rotation about one axis it is a $2\times2$ block of cosines and sines. The quaternion $\tilde q$ carries the rotation and the map on the coefficients is the quaternion conjugation $v\mapsto \tilde q v \tilde q^*$ on $v=(w,x,y,z)\in\mathbb H$.

This article verifies the conjugation, gives the matrices for the axis rotations, states the higher-order statement (order $L$: $(L+1)^2$ real coefficients and the Wigner-$D$ block), and separates what the quaternion buys (one representation, one composition, no gimbal, the same object as the scene rotation) from what it does not (the order-$L$ cost is the block's, not the algebra's). The rotation and versor algebra is *Biquaternion Rotations and Lorentz Transformations* and *Biquaternion Versors and the Orthogonal Group*; the audio convention is the AmbiX/SN3D literature in the further reading.

## The Encoding and the Conjugation

**Definition.** The first-order ambisonic coefficients of a plane wave from the unit vector $\vec u_{\mathrm{src}}=(\sin\theta_{\mathrm{ele}}\cos\theta_{\mathrm{azi}},\sin\theta_{\mathrm{ele}}\sin\theta_{\mathrm{azi}},\cos\theta_{\mathrm{ele}})$ (azimuth $\theta_{\mathrm{azi}}$, elevation $\theta_{\mathrm{ele}}$) in the SN3D normalisation are

$$
b=(1,\;\vec u_{\mathrm{src}})= (1,\;u_x,\;u_y,\;u_z)\in\mathbb H .
$$

**Proposition (the rotation).** For a unit quaternion $\tilde q$ the map $b\mapsto \tilde q b \tilde q^*$ is the pair $(\mathrm{id},\;R(\tilde q))$ on $(w,\vec v)$: the pressure coefficient is unchanged and the velocity vector is rotated by $R(\tilde q)$. Hence the ambisonic rotation matrix for a rotation of angle $\theta$ about $z$ is

$$
\begin{pmatrix}1&0&0&0\\0&\cos\theta&-\sin\theta&0\\0&\sin\theta&\cos\theta&0\\0&0&0&1\end{pmatrix},
$$

the block $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ coming from $\tilde q=\cos\frac\theta2+\sin\frac\theta2\,\vec e_z$.

*Proof.* $\tilde q(w+\vec v) \tilde q^*$ has scalar part $w$ (the conjugation preserves the scalar part) and vector part $R(\tilde q)\vec v$ (the classical double-cover action of *Biquaternion Rotations and Lorentz Transformations*); for $\tilde q$ about $z$, $R$ is the displayed plane rotation.

**The worked numbers.** $\tilde q=\cos45^\circ+\sin45^\circ\,\vec e_z$: the matrix entries on the $(x,y)$ block are $\cos90^\circ=0$, $\sin90^\circ=1$; the source at azimuth $0$, elevation $0$ with $b=(1,1,0,0)$ rotates to $(1,0,1,0)$ (a source at azimuth $90^\circ$); a $30^\circ$ rotation gives the block rows $(0.866025,-0.5)$ and $(0.5,0.866025)$; a $180^\circ$ rotation gives the block $-I$ and $(1,1,0,0)\mapsto(1,-1,0,0)$.

**The general axis.** For $\tilde q=(\cos\frac\theta2,\vec u_{\mathrm{rot}}\sin\frac\theta2)$ the $4\times4$ matrix is $I_4$ on the scalar and $R(\tilde q)=\cos\theta\,I+(1-\cos\theta)\vec u_{\mathrm{rot}}\vec u_{\mathrm{rot}}^{\mathsf T}+\sin\theta\,[\vec u_{\mathrm{rot}}]_\times$ on the vector; the scalar row and column are $(1,0,0,0)$.

## The Higher Orders

**Definition.** At order $L$ the signal has $(L+1)^2$ real coefficients (the real spherical harmonics $Y_{L}^{m}$ in the SN3D normalisation) and the rotation of the sound field is the orthogonal block $\mathrm{diag}(D^{0},D^{1},\dots,D^{L})$ with $D^{L}$ of size $(2L+1)\times(2L+1)$, the real Wigner-$D$ matrix.

**Proposition (what the quaternion supplies).** The quaternion supplies the rotation, not the matrix: for each $L$, the entries of $D^{L}$ are the matrix elements of the spin-$L$ representation of $SU(2)$, and the quaternion $\tilde q$ is the $L=\frac12$ case; the real basis is obtained by a fixed basis change from the complex one. **The cost of order $L$ is the $(2L+1)$-dimensional block's: $(2L+1)^2$ real multiplications per sample at order $L$ (a structured product can use the recurrence), not a quaternion product.**

*Proof.* The spin-$L$ representation is $\rho_L(\tilde q)$ with $\tilde q\in SU(2)$; its matrix elements in the complex basis are the Wigner-$D$ functions $D^L_{m'm}(\tilde q)$, and $D^1$ in the real basis is the $4\times4$ block of the proposition above (the vector representation).

**The numbers.** Order $L$: the coefficient count $(L+1)^2$ is $4, 9, 16, 25$ for $L=1,2,3,4$; the block's multiplication count $(2L+1)^2$ is $9, 25, 49, 81$ per sample per order (the block is dense); the full rotation through order $L$ is $\sum_{\ell=0}^{L}(2\ell+1)^2=\frac{(L+1)(2L+1)(2L+3)}{3}$: $10$, $35$, $84$, $165$ for $L=1,2,3,4$ (the $\ell\ge1$ blocks alone: $9,34,83,164$).

## The Arithmetic

Per sample, first order: the conjugation is one quaternion product with $\tilde q$ and one with $\tilde q^*$ — $16+16=32$ real multiplications naive, or $12$ multiplications per product with the bilinear reduction (the ledger), $24$ total; the explicit $4\times4$ matrix is $8$ real multiplications for the $(x,y)$ block of a single-axis rotation and $16$ for a general rotation on the vector (plus the block's structure). **At one axis the matrix block is cheaper ($8$ against $24$); the quaternion's gain is composition ($12$ multiplications for two rotations against $27$ for the $3\times3$ blocks and no re-orthogonalisation) and the single representation of the scene rotation.**

## The Zero-Divisor Guard

The first-order rotation matrix is orthogonal: $\det = 1$, and $\tilde q$ is a unit quaternion ($\mathbb H$ is a division algebra: no zero divisors, no guard). A reduced-biquaternion carrier for the four coefficients would be commutative; the rotation group $SO(3)$ is not abelian, so a reduced-biquaternion "rotation" of the sound field cannot be a group action of the rotation group: **the carrier can hold the four coefficients as a record but cannot carry the rotation; the guard of the four-channel record is the reduced norm (zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$).**

## What the Algebra Buys and What It Does Not

**The claims.** The conjugation $\tilde q b \tilde q^*$ rotates the field with the pressure invariant; the $4\times4$ matrix about $z$ is the displayed block ($90^\circ$: $(1,1,0,0)\mapsto(1,0,1,0)$; $30^\circ$: $0.866025$ and $0.5$); order $L$ costs $(2L+1)^2$ multiplications per block ($9,25,49,81$) and $\frac{(L+1)(2L+1)(2L+3)}{3}=10,35,84,165$ cumulatively through $L=1,2,3,4$; the reduced algebra cannot carry the rotation.

**The non-claims.** The quaternion does not supply a cheaper higher-order rotation: the block is $(2L+1)^2$. It does not change the ambisonic encoding: the normalisation and the channel order are the format's. It does not remove the need for the basis change between the complex and the real spherical harmonic bases. And the rotation of a first-order field is a $4\times4$ matrix regardless of the carrier.

## Summary

The first-order coefficient $(1,\vec u_{\mathrm{src}})\in\mathbb H$ transforms by $b\mapsto \tilde q b \tilde q^*$, keeping the pressure and rotating $\vec u_{\mathrm{src}}$ by $R(\tilde q)$: about $z$ the matrix is $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ on $(x,y)$, giving $(1,1,0,0)\mapsto(1,0,1,0)$ at $90^\circ$ and the block $(0.866025,-0.5)$, $(0.5,0.866025)$ at $30^\circ$. Order $L$ has $(L+1)^2$ coefficients ($4,9,16,25$) and a $(2L+1)^2$ block ($9,25,49,81$), cumulative $\frac{(L+1)(2L+1)(2L+3)}{3}$ $(10,35,84,165)$. The conjugation costs $24$ real multiplications (bilinear), the single-axis matrix $8$; the quaternion's gain is composition ($12$ against $27$) and a single representation of the scene rotation. The reduced algebra is too commutative for $SO(3)$: it holds the record, not the rotation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $b=(w,x,y,z)$ | The first-order ambisonic coefficient record |
| $\vec u_{\mathrm{src}}=(\sin\theta_{\mathrm{ele}}\cos\theta_{\mathrm{azi}},\sin\theta_{\mathrm{ele}}\sin\theta_{\mathrm{azi}},\cos\theta_{\mathrm{ele}})$ | Source direction |
| $\tilde q$ | The unit quaternion of the scene rotation |
| $R(\tilde q)$ | The rotation matrix of $\tilde q$ |
| $L$, $D^L$ | The order and the Wigner-$D$ block |

## Further Reading

- M. A. Gerzon, "Periphony: with-height sound reproduction", *Journal of the Audio Engineering Society* **21** (1973) 2–10: the first-order ambisonic encoding.
- R. Duraiswami, D. N. Zotkin and N. A. Gumerov, and the ambisonic rotation literature (the AmbiX/SN3D and the Wigner-$D$ formulation, e.g. the *libspatialaudio* implementations): the higher-order rotation.
- A. R. Edmonds, *Angular Momentum in Quantum Mechanics*, Princeton, 1957: the Wigner-$D$ functions and the real basis changes.
- *Biquaternion Rotations and Lorentz Transformations*, *Biquaternion Versors and the Orthogonal Group*, *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms* (this corpus).
