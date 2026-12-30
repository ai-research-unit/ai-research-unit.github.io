# __Jones, Mueller and Stokes Calculus in Biquaternion Form (simplified)__

----> <a href="../articles_physics/jones-mueller-and-stokes-calculus-in-biquaternion-form.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Under $\mathbb{B}\cong M_2(\mathbb{C})$ a Jones matrix is a biquaternion element and a retarder is the exponential $\cos\frac{\delta}{2}I-i\sin\frac{\delta}{2}\vec u_{\mathrm{opt}}\cdot\sigma$, rotating the Poincaré sphere by $\delta$; the Mueller matrix is $M_{ij}=\tfrac12\operatorname{tr}(\sigma_iJ\sigma_jJ^\dagger)$; the six-setting Stokes polarimeter inverts with $\mathcal{M}^{\mathsf T}\mathcal{M}=\operatorname{diag}(6,2,2,2)$ and condition number $3$; the zero-divisor guard is $\det J\neq0$, with the polariser the explicit zero divisor.

**Symbols:** $S=(S_0,S_1,S_2,S_3)$ the Stokes vector; $J$ the Jones matrix, $J\in SL(2,\mathbb{C})$ for a lossless element; $M$ the Mueller matrix; $\rho=\tfrac12(S_0I+S_1\sigma_z+S_2\sigma_x+S_3\sigma_y)$ the coherency matrix (Hermitian biquaternion element); $\mathcal{M}$ the polarimeter's measurement matrix; $\delta,\vec u_{\mathrm{opt}}$ the phase and axis of a retarder.

## The Load-Bearing Ideas

### 1. The dictionary

The quaternion units map to the Pauli basis $I,\sigma_x,\sigma_y,\sigma_z$; the beam's coherency matrix is $\rho=\tfrac12(S_0I+\vec S\cdot\sigma)$; the Jones matrix is the $2\times2$ complex matrix, which is the biquaternion element. A retarder: $J=\cos\frac{\delta}{2}I-i\sin\frac{\delta}{2}\vec u_{\mathrm{opt}}\cdot\sigma$, and $S'=R_{\vec u_{\mathrm{opt}}}(\delta)S$; a rotator rotates by twice its angle.

### 2. The Mueller matrices of the elements

| element | Jones | effect on $(S_1,S_2,S_3)$ |
|---|---|---|
| quarter-wave, fast $x$ | $\mathrm{diag}(1,i)$ | $(S_1,\,S_3,\,-S_2)$ |
| quarter-wave, fast $y$ | $\mathrm{diag}(i,1)$ | $(S_1,\,-S_3,\,S_2)$ |
| $x$-polariser | $\mathrm{diag}(1,0)$ | $\tfrac12(S_0+S_1,\;S_0+S_1,\;0,\;0)$, $S_0'=\tfrac12(S_0+S_1)$ |
| $45^\circ$-polariser | $\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $\tfrac12(S_0+S_2,\;0,\;S_0+S_2,\;0)$ |

### 3. The worked state and the plates

Input $S=(1,0.6,0,0.8)$ has the Jones vector $E_x=\sqrt{0.8}$, $E_y=-0.4\,i/\sqrt{0.8}$; the fast-$x$ plate gives $(1,0.6,0.8,0)$ and the fast-$y$ plate $(1,0.6,-0.8,0)$: the plates turn the linear/circular plane in opposite senses and leave $S_1$.

### 4. The polarimeter

Rows $(1,1,0,0)$, $(1,0,1,0)$, $(1,-1,0,0)$, $(1,0,-1,0)$, $(1,0,0,1)$, $(1,0,0,-1)$ at $0,45,90,135,R,L$; $\mathcal{M}^{\mathsf T}\mathcal{M}=\operatorname{diag}(6,2,2,2)$; the estimate is $S_{\mathrm{est}}=(\mathcal{M}^{\mathsf T}I/6,\;(I_0-I_{90})/2,\;(I_{45}-I_{135})/2,\;(I_R-I_L)/2)$; the consistency check is $I_0+I_{90}=I_{45}+I_{135}=I_R+I_L$; the condition number is $6/2=3$. For $(1.5,1.1,0.5,0.9,0.6,1.4)$ the estimate is $(2,1,0.2,-0.8)$, degree $\sqrt{1.76}/2=0.648$, residual zero.

### 5. The arithmetic and the guard

A Jones application: $4$ complex products $=12$ real multiplications (Gauss); a Mueller application: $16$ real multiplications; a product of two Jones matrices: $24$ real multiplications (the ledger's biquaternion row) against $64$ for a product of two real $4\times4$ Mueller matrices. The guard: $\det J\neq0$; a polariser has $\det J=0$ and is a zero divisor, which is why it cannot be undone.

## What the Article Does Not Claim

It does not claim a new arithmetic: the biquaternion Jones calculus is the complex $2\times2$ calculus by isomorphism. It does not claim the Mueller calculus comes out of the biquaternion element: the Mueller matrix is the real adjoint action ($16$ entries) and the biquaternion element has $8$ real entries. It does not claim a polariser is invertible: $\det J=0$. It does not re-derive the polar decomposition of a Jones matrix (a non-public reserve note and the standard literature).

## Five-Sentence Summary

1. Under $\mathbb{B}\cong M_2(\mathbb{C})$ a Jones matrix is a biquaternion element, the coherency matrix is Hermitian, and a retarder is $\cos\frac{\delta}{2}I-i\sin\frac{\delta}{2}\vec u_{\mathrm{opt}}\cdot\sigma$ rotating the Poincaré sphere by $\delta$.
2. The Mueller matrix $M_{ij}=\tfrac12\operatorname{tr}(\sigma_iJ\sigma_jJ^\dagger)$ sends a fast-$x$ quarter-wave plate to $(S_1,S_3,-S_2)$ and a fast-$y$ plate to $(S_1,-S_3,S_2)$, and the polarisers to the fully polarized transmitted state at half intensity.
3. $S=(1,0.6,0,0.8)$ goes to $(1,0.6,0.8,0)$ and $(1,0.6,-0.8,0)$ under the two plates.
4. The six-setting polarimeter has $\mathcal{M}^{\mathsf T}\mathcal{M}=\operatorname{diag}(6,2,2,2)$, estimate $(2,1,0.2,-0.8)$, degree $0.648$, condition number $3$, residual zero.
5. The Jones form is cheaper per application ($12$ against $16$ real multiplications) and per product ($24$ against $64$), and the guard is $\det J\neq0$ with the polariser the explicit zero divisor.

## One-Sentence Version

The Jones matrix is a biquaternion element by $\mathbb{B}\cong M_2(\mathbb{C})$, a retarder is a Poincaré-sphere rotation, the Mueller matrix is the real adjoint action, the six-setting polarimeter inverts with normal matrix $\operatorname{diag}(6,2,2,2)$ and condition number $3$, and the polariser is the zero divisor $\det J=0$.

## What This Simplification Omits

- The proofs of the dictionary, of the Mueller table and of the normal-matrix inversion; the notation table, the further reading and the differential Mueller decomposition; the discussion of depolarisation and the polar decomposition.

Kept: the claim; the symbols; the four element effects; the worked state and the plate outputs; the polarimeter numbers; the arithmetic and the guard.
