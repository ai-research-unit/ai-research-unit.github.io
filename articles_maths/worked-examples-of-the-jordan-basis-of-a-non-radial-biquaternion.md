# __Worked Examples of the Jordan Basis of a Non-Radial Biquaternion__

## Introduction

This article computes the canonical frame, the Jordan basis, the left and right actions, the spinors and the $2\times2$ matrices of five biquaternions on the non-radial cone $B^2=0$, one after another. It is the companion of *Worked Examples of an Eigenbasis of a Biquaternion*, which treats the Radial pair $B^2\neq0$. On the non-radial cone the two eigenvalues coincide, there is no eigenbasis, and the Jordan basis of *The Jordan Basis of a Non-Radial Biquaternion* replaces it.

The five cases cover three elements in $\Sigma_{10}$ — the central element $e_t$ and two scaled unipotents — and two elements in $\Sigma_{00}$ — a non-zero nilpotent and the origin. The boundary is explicit: for a central element, $\vec Q=0$, no Jordan basis is attached to the element, and every basis is admissible. The boundary is a condition inside $\Sigma_{10}$ and $\Sigma_{00}$, not a stratum.

The coordinates, the frame, the Jordan basis, the actions and the matrix model are those of *The Jordan Basis of a Non-Radial Biquaternion*; the spectrum and the four strata are *The Spectrum of a Biquaternion* and *The Characteristic Quadratic of the Biquaternion Algebra*. No definition or proof is repeated. In the Peirce reading of *The Spectral Bases as Peirce Bases*, each computed Jordan basis is the Peirce basis of the chosen adapted pair, in the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$.

**Conventions.** Write $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, $\vec Q=Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$, with $\vec e_x\vec e_y=\vec e_z$ and $\vec e_k^2=-e_t$. Put $B^2=Q_x^2+Q_y^2+Q_z^2$ and $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$. The Hermitian conjugation is ${}^{*}$, with $\vec e_k^*=-\vec e_k$; the positive form on the vector part is $\langle\vec Q\rangle_*=\sum_k\lvert Q_k\rvert^2>0$ for $\vec Q\neq0$.

## The Method

### The Cone and the Two Conditions

On the non-radial cone $B^2=0$ the characteristic quadratic is $(X-Q_t)^2$, its discriminant vanishes, and the minimal polynomial is $X-Q_t$ when $\vec Q=0$ and $(X-Q_t)^2$ when $\vec Q\neq0$. For $\vec Q\neq0$, write $\vec Q=\vec Q_{\mathrm{nil}}$ and $\tilde Q=Q_te_t+\vec Q_{\mathrm{nil}}$ with $\vec Q_{\mathrm{nil}}^2=0$; the element is nilpotent when $Q_t=0$ and scaled unipotent ($Q_t\neq0$) otherwise.

The element is invertible exactly when $N=Q_t^2\neq0$. On $\Sigma_{10}$ one has $Q_t\neq0$; on $\Sigma_{00}$ one has $Q_t=0$.

### The Canonical Frame

For $\vec Q\neq0$ put

$$
\tilde\Pi_{\mathrm{id},++}=\frac{\vec Q\vec Q^*}{2\langle\vec Q\rangle_*},\qquad
\tilde\Pi_{\mathrm{id},--}=\frac{\vec Q^*\vec Q}{2\langle\vec Q\rangle_*},\qquad
\vec\Pi_{\mathrm{nil},+-}=\vec Q,\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{\vec Q^*}{2\langle\vec Q\rangle_*}.
$$

These are the support idempotents and the two mixed generators; they satisfy

$$
\tilde\Pi_{\mathrm{id},++}^2=\tilde\Pi_{\mathrm{id},++},\quad
\tilde\Pi_{\mathrm{id},--}^2=\tilde\Pi_{\mathrm{id},--},\quad
\tilde\Pi_{\mathrm{id},++}\tilde\Pi_{\mathrm{id},--}=\tilde\Pi_{\mathrm{id},--}\tilde\Pi_{\mathrm{id},++}=0,\quad
\tilde\Pi_{\mathrm{id},++}+\tilde\Pi_{\mathrm{id},--}=e_t,
$$

$$
\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++},\qquad
\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--},\qquad
\vec\Pi_{\mathrm{nil},+-}^2=\vec\Pi_{\mathrm{nil},-+}^2=0.
$$

The pair is the adapted frame with the definite Hermitian form fixing the parameter; the arbitrary adapted frames are the affine family $\tilde\Pi_{\mathrm{id},++}(b)=\tilde\Pi_{\mathrm{id},++}+b\vec Q$. In Peirce terms these four elements are the Peirce basis of the chosen adapted pair (*The Spectral Bases as Peirce Bases*), and the coefficient matrix of $\tilde Q$ is $J_2(Q_t)$.

### The Jordan Basis and the Two Actions

The **Jordan basis** is

$$
\mathcal{J}(\tilde Q)=(\vec\Pi_{\mathrm{nil},+-},\ \tilde\Pi_{\mathrm{id},--},\ \tilde\Pi_{\mathrm{id},++},\ \vec\Pi_{\mathrm{nil},-+}),
$$

listed chain by chain. The corner order is $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},+-},\vec\Pi_{\mathrm{nil},-+},\tilde\Pi_{\mathrm{id},--})$. Put $J_2(Q_t)=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$. In the chain order

$$
L_{\tilde Q}=\operatorname{diag}\bigl(J_2(Q_t),J_2(Q_t)\bigr),
\qquad
R_{\tilde Q}=\begin{pmatrix}Q_t&0&1&0\\0&Q_t&0&1\\0&0&Q_t&0\\0&0&0&Q_t\end{pmatrix},
$$

and in the corner order the left action is the same six entries transposed. The four vectors are the matrix units, and the coordinate model sends

$$
\tilde\Pi_{\mathrm{id},++}\mapsto E_{11},\quad
\vec\Pi_{\mathrm{nil},+-}\mapsto E_{12},\quad
\vec\Pi_{\mathrm{nil},-+}\mapsto E_{21},\quad
\tilde\Pi_{\mathrm{id},--}\mapsto E_{22},
$$

so $\mathsf M_2^{\tilde Q}(\tilde Q)=J_2(Q_t)$.

### Powers, Exponential and the Boundary

For $\tilde Q=Q_te_t+\vec Q$ with $\vec Q^2=0$,

$$
\tilde Q^n=Q_t^n\left(e_t+\frac{n}{Q_t}\vec Q\right)\ \ (Q_t\neq0),\qquad
e^{\theta\tilde Q}=e^{\theta Q_t}\left(e_t+\theta\vec Q\right).
$$

For a central element, $\vec Q=0$, the minimal polynomial is $X-Q_t$, the matrix of left multiplication is $Q_t\,\mathrm{id}$, every basis is admissible, and no Jordan basis is attached to the element: the support idempotents are undefined because $\langle\vec Q\rangle_*=0$.

## The Five Cases

### Case 1: The Central Element $e_t$ in $\Sigma_{10}$

**Coordinates.**

$$
Q_t=1,
\qquad
Q_x=Q_y=Q_z=0,
\qquad
B^2=0,
\qquad
N=1.
$$

**The central boundary.** Here $\vec Q=0$: the element is the scalar $1$ and commutes with everything. The minimal polynomial is $X-1$, the only eigenvalue is $1$, and $L_{\tilde Q}=\mathrm{id}$. No Jordan basis is attached: every basis is admissible, and the frame is the trivial $\{e_t\}$. The fixed matrix is

$$
\mathsf M_2(\tilde Q)=I_2,
\qquad
\mathrm{tr}\,\mathsf M_2(\tilde Q)=2,
\qquad
\det=1.
$$

**Consequences.** $\tilde Q^2=e_t$, $\tilde Q^{-1}=e_t$, $e^{\theta\tilde Q}=e^\theta e_t$. The element is invertible but it selects no frame.

### Case 2: A Scaled Unipotent with a Real Scalar Part

**Coordinates.** For

$$
\tilde Q=e_t+\vec e_y+\frac{i}{\sqrt2}\vec e_x+\frac{i}{\sqrt2}\vec e_z,
$$

the coordinates are

$$
Q_t=1,
\qquad
Q_x=\frac{i}{\sqrt2},
\qquad
Q_y=1,
\qquad
Q_z=\frac{i}{\sqrt2},
\qquad
B^2=0,
\qquad
N=1.
$$

The vector part is null:

$$
\vec Q=\vec e_y+\frac{i}{\sqrt2}\vec e_x+\frac{i}{\sqrt2}\vec e_z,
\qquad
\vec Q^2=-\frac12+1-\frac12=0,
\qquad
\langle\vec Q\rangle_*=\frac12+1+\frac12=2.
$$

The element is a scaled unipotent in $\Sigma_{10}$: $Q_t=1\neq0$ and $\vec Q\neq0$.

**The canonical frame.** With $\vec Q^*=\frac{i}{\sqrt2}\vec e_x-\vec e_y+\frac{i}{\sqrt2}\vec e_z$,

$$
\tilde\Pi_{\mathrm{id},++}=\frac12\left(e_t+\frac{i}{\sqrt2}(\vec e_x-\vec e_z)\right),\qquad
\tilde\Pi_{\mathrm{id},--}=\frac12\left(e_t-\frac{i}{\sqrt2}(\vec e_x-\vec e_z)\right),
$$

$$
\vec\Pi_{\mathrm{nil},+-}=\frac{i}{\sqrt2}\vec e_x+\vec e_y+\frac{i}{\sqrt2}\vec e_z,\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac{i}{4\sqrt2}\vec e_x-\frac14\vec e_y+\frac{i}{4\sqrt2}\vec e_z.
$$

The checks are $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$, $\vec\Pi_{\mathrm{nil},-+}\vec\Pi_{\mathrm{nil},+-}=\tilde\Pi_{\mathrm{id},--}$, and $\tilde\Pi_{\mathrm{id},\pm\pm}^2=\tilde\Pi_{\mathrm{id},\pm\pm}$.

**The Jordan basis.** In the chain order $\mathcal{J}(\tilde Q)=(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--},\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$,

$$
L_{\tilde Q}=\operatorname{diag}\bigl(J_2(1),J_2(1)\bigr),
\qquad
\mathsf M_2^{\tilde Q}(\tilde Q)=J_2(1)=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
$$

The expansion is $\tilde Q=\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}+\tilde\Pi_{\mathrm{id},--}$. The left action is $Q_t$ on the two eigenlines $\mathbb{C}\tilde\Pi_{\mathrm{id},++}$ and $\mathbb{C}\vec\Pi_{\mathrm{nil},+-}$, and the two chains are $(\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ and $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--})$.

**Spinors.** The first spinor space is $S_+=\operatorname{span}\{\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+}\}$ and the second $S_-=\operatorname{span}\{\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--}\}$; the left action is $J_2(1)$ on each. In the coordinate model the two columns of a general element are its two spinors.

**Matrix.** In the fixed model,

$$
\mathsf M_2(\tilde Q)=
\begin{pmatrix}
1+\frac{1}{\sqrt2}&\frac{1}{\sqrt2}-1\\[2pt]
1+\frac{1}{\sqrt2}&1-\frac{1}{\sqrt2}
\end{pmatrix},
\qquad
\mathrm{tr}=2,
\qquad
\det=1.
$$

**Consequences.** $\tilde Q^n=e_t+n\vec Q$, $\tilde Q^{-1}=e_t-\vec Q$, $e^{\theta\tilde Q}=e^\theta(e_t+\theta\vec Q)$. The element is invertible and of norm one, although its vector part is null.

### Case 3: A Scaled Unipotent with a Complex Scalar Part

**Coordinates.** For

$$
\tilde Q=(1+i)e_t+\vec e_x+i\vec e_y,
$$

the coordinates are

$$
Q_t=1+i,
\qquad
Q_x=1,
\qquad
Q_y=i,
\qquad
Q_z=0,
\qquad
B^2=0,
\qquad
N=2i.
$$

The vector part is null:

$$
\vec Q=\vec e_x+i\vec e_y,
\qquad
\vec Q^2=-e_t+e_t=0,
\qquad
\langle\vec Q\rangle_*=2.
$$

**The canonical frame.** Since $\vec Q^*=-\vec e_x+i\vec e_y$,

$$
\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+i\vec e_z),\qquad
\tilde\Pi_{\mathrm{id},--}=\frac12(e_t-i\vec e_z),
$$

$$
\vec\Pi_{\mathrm{nil},+-}=\vec e_x+i\vec e_y,\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac14(-\vec e_x+i\vec e_y).
$$

**The Jordan basis.** The expansion is $\tilde Q=(1+i)\tilde\Pi_{\mathrm{id},++}+\vec\Pi_{\mathrm{nil},+-}+(1+i)\tilde\Pi_{\mathrm{id},--}$, so

$$
L_{\tilde Q}=\operatorname{diag}\bigl(J_2(1+i),J_2(1+i)\bigr),
\qquad
\mathsf M_2^{\tilde Q}(\tilde Q)=J_2(1+i)=\begin{pmatrix}1+i&1\\0&1+i\end{pmatrix}.
$$

**Spinors.** As in Case 2, $S_+$ and $S_-$ are the two minimal left ideals, and the left action is $J_2(1+i)$ on each.

**Matrix.** In the fixed model,

$$
\mathsf M_2(\tilde Q)=\begin{pmatrix}1+i&-2i\\0&1+i\end{pmatrix},
\qquad
\mathrm{tr}=2+2i,
\qquad
\det=2i.
$$

**Consequences.** $\tilde Q^n=(1+i)^n\left(e_t+\frac{n}{1+i}\vec Q\right)$ and

$$
\tilde Q^{-1}=\frac{1-i}{2}e_t+\frac{i}{2}\vec e_x-\frac12\vec e_y,
\qquad
e^{\theta\tilde Q}=e^{\theta(1+i)}(e_t+\theta\vec Q).
$$

The vector part is null, but $N=2i\neq0$: the element is invertible. A null vector part is not a null element.

### Case 4: A Non-Zero Nilpotent in $\Sigma_{00}$

**Coordinates.**

$$
\tilde Q=\vec e_x+i\vec e_y,
\qquad
Q_t=0,
\qquad
Q_x=1,
\qquad
Q_y=i,
\qquad
Q_z=0,
\qquad
B^2=0,
\qquad
N=0.
$$

The vector part is null, $\vec Q^2=0$, and the element is nilpotent: $Q_t=0$, $\vec Q\neq0$.

**The canonical frame.** The frame depends only on $\vec Q$, so it is the frame of Case 3:

$$
\tilde\Pi_{\mathrm{id},++}=\frac12(e_t+i\vec e_z),\qquad
\tilde\Pi_{\mathrm{id},--}=\frac12(e_t-i\vec e_z),
$$

$$
\vec\Pi_{\mathrm{nil},+-}=\vec e_x+i\vec e_y,\qquad
\vec\Pi_{\mathrm{nil},-+}=\frac14(-\vec e_x+i\vec e_y).
$$

**The Jordan basis.** Here $\tilde Q=\vec\Pi_{\mathrm{nil},+-}$, so

$$
L_{\tilde Q}=\operatorname{diag}\bigl(J_2(0),J_2(0)\bigr),
\qquad
\mathsf M_2^{\tilde Q}(\tilde Q)=J_2(0)=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$

**Spinors.** The two spinor spaces are $S_+$ and $S_-$ as in Case 2; the left action is $J_2(0)$ on each, and the eigenline in each spinor space is the line of the idempotent.

**Matrix.** In the fixed model,

$$
\mathsf M_2(\tilde Q)=\begin{pmatrix}0&-2i\\0&0\end{pmatrix},
\qquad
\mathrm{tr}=0,
\qquad
\det=0.
$$

**Consequences.** $\tilde Q^2=0$, so $\tilde Q^n=0$ for $n\ge2$, and $e^{\theta\tilde Q}=e_t+\theta\vec Q$. The element is a non-zero nilpotent of index two.

### Case 5: The Origin, the Nilpotent Boundary in $\Sigma_{00}$

**Coordinates.**

$$
Q_t=Q_x=Q_y=Q_z=0,
\qquad
B^2=0,
\qquad
N=0.
$$

**The central boundary.** Here $\vec Q=0$ and $\tilde Q=0$: the origin is central, the minimal polynomial is $X$, every basis is admissible, and no Jordan basis is attached. The frame is the trivial $\{e_t\}$ and

$$
\mathsf M_2(\tilde Q)=0_2,
\qquad
\mathrm{tr}=0,
\qquad
\det=0.
$$

**Consequences.** $\tilde Q^n=0$ for every $n\ge1$ and $e^{\theta\tilde Q}=e_t$. The origin is the unique element that is both central and nilpotent.

## Summary

### Main Results

| Case | $\tilde Q$ | $Q_t$ | $\vec Q$ | $N$ | Stratum | Jordan basis |
|---|---|---|---|---|---|---|
| $1$ | $e_t$ | $1$ | $0$ | $1$ | $\Sigma_{10}$ | none: every basis |
| $2$ | $e_t+\vec e_y+\frac{i}{\sqrt2}\vec e_x+\frac{i}{\sqrt2}\vec e_z$ | $1$ | $\frac{i}{\sqrt2}\vec e_x+\vec e_y+\frac{i}{\sqrt2}\vec e_z$ | $1$ | $\Sigma_{10}$ | yes |
| $3$ | $(1+i)e_t+\vec e_x+i\vec e_y$ | $1+i$ | $\vec e_x+i\vec e_y$ | $2i$ | $\Sigma_{10}$ | yes |
| $4$ | $\vec e_x+i\vec e_y$ | $0$ | $\vec e_x+i\vec e_y$ | $0$ | $\Sigma_{00}$ | yes |
| $5$ | $0$ | $0$ | $0$ | $0$ | $\Sigma_{00}$ | none: every basis |

### The Frames and the Jordan Bases

| Case | $\tilde\Pi_{\mathrm{id},++}$ | $\vec\Pi_{\mathrm{nil},-+}$ | $\vec\Pi_{\mathrm{nil},+-}$ | $\mathsf M_2^{\tilde Q}(\tilde Q)$ |
|---|---|---|---|---|
| $1$ | trivial frame | — | — | $I_2$ |
| $2$ | $\frac12\bigl(e_t+\frac{i}{\sqrt2}(\vec e_x-\vec e_z)\bigr)$ | $\frac{i}{4\sqrt2}\vec e_x-\frac14\vec e_y+\frac{i}{4\sqrt2}\vec e_z$ | $\frac{i}{\sqrt2}\vec e_x+\vec e_y+\frac{i}{\sqrt2}\vec e_z$ | $J_2(1)$ |
| $3$ | $\frac12(e_t+i\vec e_z)$ | $\frac14(-\vec e_x+i\vec e_y)$ | $\vec e_x+i\vec e_y$ | $J_2(1+i)$ |
| $4$ | $\frac12(e_t+i\vec e_z)$ | $\frac14(-\vec e_x+i\vec e_y)$ | $\vec e_x+i\vec e_y$ | $J_2(0)$ |
| $5$ | trivial frame | — | — | $0_2$ |

In every case $\tilde\Pi_{\mathrm{id},--}=e_t-\tilde\Pi_{\mathrm{id},++}$ and $\vec\Pi_{\mathrm{nil},+-}\vec\Pi_{\mathrm{nil},-+}=\tilde\Pi_{\mathrm{id},++}$.

### The Fixed Matrices

| Case | $\mathsf M_2(\tilde Q)$ | $\mathrm{tr}$ | $\det$ |
|---|---|---|---|
| $1$ | $I_2$ | $2$ | $1$ |
| $2$ | $\begin{pmatrix}1+\frac{1}{\sqrt2}&\frac{1}{\sqrt2}-1\\1+\frac{1}{\sqrt2}&1-\frac{1}{\sqrt2}\end{pmatrix}$ | $2$ | $1$ |
| $3$ | $\begin{pmatrix}1+i&-2i\\0&1+i\end{pmatrix}$ | $2+2i$ | $2i$ |
| $4$ | $\begin{pmatrix}0&-2i\\0&0\end{pmatrix}$ | $0$ | $0$ |
| $5$ | $0_2$ | $0$ | $0$ |

### What the Cases Show

- Cases 2 and 3 are the two non-central halves of $\Sigma_{10}$: both are scaled unipotents with a real and a complex scalar part, and both have the canonical frame and the Jordan basis with $J_2(Q_t)$.
- Cases 2 and 3 have different frames although the same construction applies: the frame depends on the vector part $\vec Q$, not on $Q_t$.
- Case 4 is the non-central half of $\Sigma_{00}$: the same frame as Case 3 (same $\vec Q$), with $J_2(0)$ and the truncated exponential $e_t+\theta\vec Q$.
- Cases 1 and 5 are the boundary: a central element has $\vec Q=0$, no Jordan basis, every basis admissible, and the matrix $Q_t\,\mathrm{id}$ and $0_2$.
- The invertibility is read from $Q_t$: Cases 1 to 3 lie in $\Sigma_{10}$ and are invertible, Cases 4 and 5 lie in $\Sigma_{00}$ and are not.
- Every computed Jordan basis is a Peirce basis of the chosen adapted pair, with the normalisation $\vec\Pi_{\mathrm{nil},+-}=\vec Q$; a frame rescaling changes the Peirce generators but not the Jordan form.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ | the biquaternion algebra |
| $\tilde Q=Q_te_t+Q_x\vec e_x+Q_y\vec e_y+Q_z\vec e_z$ | a biquaternion |
| $B^2=Q_x^2+Q_y^2+Q_z^2$ | the square of the vector part; $B^2=0$ is the non-radial cone |
| $N=\langle\tilde Q\rangle_{\natural}=Q_t^2+B^2$ | the norm |
| $\langle\vec Q\rangle_*=\sum_k\lvert Q_k\rvert^2$ | the positive form on the vector part |
| $\tilde\Pi_{\mathrm{id},\pm\pm}$ | the support idempotents of the canonical frame |
| $\vec\Pi_{\mathrm{nil},\pm\mp}$ | the two mixed generators, $\vec\Pi_{\mathrm{nil},+-}=\vec Q$ |
| $\mathcal{J}(\tilde Q)$ | the Jordan basis $(\vec\Pi_{\mathrm{nil},+-},\tilde\Pi_{\mathrm{id},--},\tilde\Pi_{\mathrm{id},++},\vec\Pi_{\mathrm{nil},-+})$ |
| $J_2(Q_t)=\begin{pmatrix}Q_t&1\\0&Q_t\end{pmatrix}$ | the Jordan block |
| $L_{\tilde Q},R_{\tilde Q}$ | left and right multiplication by $\tilde Q$ |
| $\mathsf M_2$ | the fixed $2\times2$ matrix model |
| $\mathsf M_2^{\tilde Q}$ | the Jordan basis matrix model |
| $S_\pm$ | the two spinor spaces, the minimal left ideals |

## Further Reading

- [The Characteristic Quadratic of the Biquaternion Algebra](the-characteristic-quadratic-of-the-biquaternion-algebra.html), for the quadratic, its roots and the four strata.
- [The Spectrum of a Biquaternion](the-spectrum-of-a-biquaternion.html), for the spectral criterion, the four minimal polynomials and the two spectral groups.
- [The Eigenbasis of a Radial Biquaternion](the-eigenbasis-of-a-radial-biquaternion.html), for the construction that replaces the Jordan basis off the cone.
- [The Spectral Bases as Peirce Bases](the-spectral-bases-as-peirce-bases.html), for the Jordan basis as the Peirce basis of a chosen adapted pair and the comparison with the eigenbasis.
- [The Peirce Basis of a Peirce Decomposition of the Biquaternion Algebra](the-peirce-basis-of-the-biquaternion-algebra.html), for the Peirce basis and the matrix-unit reading.
- [The Jordan Basis of a Non-Radial Biquaternion](the-jordan-basis-of-a-non-radial-biquaternion.html), for the frame, the Jordan basis, the actions, the expansion and the exponential.
- [Worked Examples of an Eigenbasis of a Biquaternion](worked-examples-of-an-eigenbasis-of-a-biquaternion.html), for the six-case Radial companion.
- [The Regular Non-Radial Stratum: Scaled Unipotent Elements](the-regular-non-radial-stratum-scaled-unipotent-elements.html), for the stratum $\Sigma_{10}$.
- [The Non-Regular Non-Radial Stratum: Nilpotent Elements](the-non-regular-non-radial-stratum-nilpotent-elements.html), for the stratum $\Sigma_{00}$.
- [Introduction to the Four Strata of Regularity and Radiality](introduction-to-the-four-strata-of-regularity-and-radiality.html), for the two cones and the four strata.
- [Nilpotent Elements and the Jordan–Chevalley Decomposition](nilpotent-elements-and-the-jordan-chevalley-decomposition.html), for the general Jordan–Chevalley theorem.
- [Biquaternion Elementary Functions](biquaternion-elementary-functions.html), for the exponential and the logarithm.
- [Conventions in Mathematics](algebra-and-element-conventions.html), for the notation used throughout.
