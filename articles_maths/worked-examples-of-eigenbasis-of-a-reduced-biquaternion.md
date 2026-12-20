# __Worked Examples of Eigenbasis of a Reduced Biquaternion__

## Introduction

This article computes the eigenvalue decomposition and the eigenbasis of eight reduced biquaternions, one after another. The eight elements are those of *Worked Examples of Polar Decomposition of Reduced Biquaternions*, so that the spectral data and the polar data can be read side by side. The decomposition, the eigenprojections and the eigenbasis are those of *Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion*; no definition or proof is repeated.

Each case is read from the two complex coordinates $Q_{\mathrm{sc}}$ and $Q_{\mathrm{vect}}$ of $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$. The eigenvalues, the eigenprojections, the eigenbasis, the matrix of multiplication and its diagonal form are computed from them by the formulas of §*The Method*. The eigenbasis is checked by the two identities

$$
\breve Q\Pi_{\mathrm{id},+}=\lambda_+\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=\lambda_-\Pi_{\mathrm{id},-}.
$$

The eight cases cover the generic element, the complex scalar, the two pure phases, the boundary of the principal diamond, the hyperbolic line, the central discrete element and the zero divisor.

| Group | Case | Spectral reading |
|---|---|---|
| Generic | $3+4i+i\vec u_{\mathrm r}(1-i)$ | $\lambda_+=4+3i$, $\lambda_-=2+5i$ |
| Complex scalar | $1+i$ | $\lambda_+= \lambda_-=1+i$ |
| Central phase | $i$ | $\lambda_+=\lambda_-=i$ |
| Split phase | $-\vec u_{\mathrm r}$ | $\lambda_+=i$, $\lambda_-=-i$ |
| Boundary of the diamond | $i\vec u_{\mathrm r}$ | $\lambda_+=1$, $\lambda_-=-1$ |
| Hyperbolic line | $\exp(i\vec u_{\mathrm r}\ln2)=\tfrac54+\tfrac34i\vec u_{\mathrm r}$ | $\lambda_+=2$, $\lambda_-=\tfrac12$ |
| Central discrete | $-1$ | $\lambda_+=\lambda_-=-1$ |
| Zero divisor | $1+i\vec u_{\mathrm r}$ | $\lambda_+=2$, $\lambda_-=0$ |

**The plan.** The method is stated once (§*The Method*). The eight cases follow (§*The Eight Cases*), each with its components, its eigenvalues, its eigenprojections, its eigenbasis and its matrix. The summary collects the results in three tables and reads the patterns across the cases (§*Summary*).

## The Method

### The Coordinates and the Spectrum

For $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ the two complex coordinates are

$$
Q_{\mathrm{sc}}=q_{\mathrm{sc}}+iq'_{\mathrm{sc}},
\qquad
Q_{\mathrm{vect}}=q_{\mathrm{vect}}+iq'_{\mathrm{vect}}.
$$

The two eigenvalues are the idempotent coordinates

$$
\lambda_+=Q_{\mathrm{sc}}+Q_{\mathrm{vect}},
\qquad
\lambda_-=Q_{\mathrm{sc}}-Q_{\mathrm{vect}}.
$$

Their sum and product are

$$
\lambda_++\lambda_-=2Q_{\mathrm{sc}},
\qquad
\lambda_+\lambda_-=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2
=\langle\breve Q\rangle_{\mathrm{ts}}.
$$

The eigenvalues are distinct exactly when $Q_{\mathrm{vect}}\neq0$, because

$$
\lambda_+-\lambda_-=2Q_{\mathrm{vect}}.
$$

The characteristic polynomial is

$$
p_{\breve Q}(X)=X^2-2Q_{\mathrm{sc}}X+(Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2)
=(X-\lambda_+)(X-\lambda_-),
$$

with discriminant $4Q_{\mathrm{vect}}^2$. The element is invertible exactly when $\lambda_+\lambda_-\neq0$.

### The Eigenprojections

The two eigenprojections are the fixed idempotents

$$
\Pi_{\mathrm{id},+}=\frac12(1+i\vec u_{\mathrm r}),
\qquad
\Pi_{\mathrm{id},-}=\frac12(1-i\vec u_{\mathrm r}).
$$

They are idempotent, orthogonal and complete:

$$
\Pi_{\mathrm{id},+}^{2}=\Pi_{\mathrm{id},+},
\qquad
\Pi_{\mathrm{id},-}^{2}=\Pi_{\mathrm{id},-},
\qquad
\Pi_{\mathrm{id},+}\Pi_{\mathrm{id},-}=\Pi_{\mathrm{id},-}\Pi_{\mathrm{id},+}=0,
\qquad
\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}=1.
$$

For every $\breve Q$ with $Q_{\mathrm{vect}}\neq0$,

$$
\breve Q\Pi_{\mathrm{id},+}=\lambda_+\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=\lambda_-\Pi_{\mathrm{id},-},
$$

and the eigenvalue decomposition is

$$
\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}.
$$

The Peirce corners relative to $\Pi_{\mathrm{id},+}$ are

$$
\mathbb{B}_{\mathrm{red},++}=\mathbb{C}\Pi_{\mathrm{id},+},
\qquad
\mathbb{B}_{\mathrm{red},--}=\mathbb{C}\Pi_{\mathrm{id},-},
\qquad
\mathbb{B}_{\mathrm{red},+-}=\mathbb{B}_{\mathrm{red},-+}=0.
$$

The mixed corners vanish because the idempotents are central. The eigenvalue decomposition is the Peirce decomposition read on the element, and the two Peirce coordinates of $\breve Q$ are its two eigenvalues.

### The Eigenbasis

The pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is a $\mathbb{C}$-basis of $\mathbb{B}_{\mathrm{red}}$, and in this basis multiplication by $\breve Q$ is diagonal:

$$
\breve Q\Pi_{\mathrm{id},+}=\lambda_+\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=\lambda_-\Pi_{\mathrm{id},-}.
$$

A general element $\breve P=P_{\mathrm{sc}}+i\vec u_{\mathrm r}P_{\mathrm{vect}}$ has eigenbasis coordinates

$$
\breve P=(P_{\mathrm{sc}}+P_{\mathrm{vect}})\Pi_{\mathrm{id},+}+(P_{\mathrm{sc}}-P_{\mathrm{vect}})\Pi_{\mathrm{id},-},
$$

so

$$
\breve P\longleftrightarrow(P_{\mathrm{sc}}+P_{\mathrm{vect}},\,P_{\mathrm{sc}}-P_{\mathrm{vect}}).
$$

For $\breve Q$ itself the coordinates are $(\lambda_+,\lambda_-)$. The two spinor spaces are the two complex lines

$$
S_+=\mathbb{C}\Pi_{\mathrm{id},+},
\qquad
S_-=\mathbb{C}\Pi_{\mathrm{id},-},
$$

and a spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$, with coordinates $(A_1,0)$, while a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$, with coordinates $(0,A_2)$, with $A_1,A_2\in\mathbb{C}$.

When $Q_{\mathrm{vect}}\neq0$ the eigenvalues are distinct, and every eigenbasis is

$$
(\alpha\Pi_{\mathrm{id},+},\beta\Pi_{\mathrm{id},-}),
\qquad
\alpha,\beta\in\mathbb{C}^{\times}.
$$

The pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is the normalised choice $\alpha=\beta=1$.

### The Matrix Picture

In the basis $(1,\vec u_{\mathrm r})$ the matrix of multiplication by $\breve Q$ is

$$
\mathsf M(\breve Q)=
\begin{pmatrix}
Q_{\mathrm{sc}}&Q_{\mathrm{vect}}\\
Q_{\mathrm{vect}}&Q_{\mathrm{sc}}
\end{pmatrix},
$$

with trace $2Q_{\mathrm{sc}}$ and determinant $Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2=\lambda_+\lambda_-$. The change to the eigenbasis is the same fixed matrix as in the split-complex case:

$$
C=\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix},
\qquad
C^{-1}=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

Then

$$
C^{-1}\mathsf M(\breve Q)C=\operatorname{diag}(\lambda_+,\lambda_-).
$$

The two columns of $C$ are the two spinor spaces in coordinates.

### Powers, Inverse and Polynomials

The eigenbasis gives every power and every polynomial by the same rule:

$$
\breve Q^n=\lambda_+^n\Pi_{\mathrm{id},+}+\lambda_-^n\Pi_{\mathrm{id},-},
\qquad
f(\breve Q)=f(\lambda_+)\Pi_{\mathrm{id},+}+f(\lambda_-)\Pi_{\mathrm{id},-}.
$$

When $\breve Q$ is invertible,

$$
\breve Q^{-1}=\lambda_+^{-1}\Pi_{\mathrm{id},+}+\lambda_-^{-1}\Pi_{\mathrm{id},-}.
$$

The reduced norm reads $\langle\breve Q\rangle_{\mathrm{ts}}=\lambda_+\lambda_-$ and the trace reads $2Q_{\mathrm{sc}}=\lambda_++\lambda_-$.

### The Three Regimes

| Regime | Condition | Spectrum | Eigenbasis |
|---|---|---|---|
| Distinct | $Q_{\mathrm{vect}}\neq0$ | $\lambda_+\neq\lambda_-$ | $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, unique up to two scales |
| Scalar | $Q_{\mathrm{vect}}=0$ | $\lambda_+=\lambda_-=Q_{\mathrm{sc}}$ | every basis; $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is a choice |
| Zero divisor | $Q_{\mathrm{vect}}\neq0$, $Q_{\mathrm{sc}}^2=Q_{\mathrm{vect}}^2$ | $\{2Q_{\mathrm{sc}},0\}$ | $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ still exists |

The scalar regime is the only one in which the eigenbasis fails to be determined by $\breve Q$. The zero-divisor regime is distinct: the two eigenvalues are different, the eigenbasis exists, but one eigenvalue is zero, so $\breve Q$ is not invertible. Case 8 is this regime.

## The Eight Cases

### Case 1: A Generic Element

**Components.** For $\breve Q=3+4i+i\vec u_{\mathrm r}(1-i)$,

$$
Q_{\mathrm{sc}}=3+4i,
\qquad
Q_{\mathrm{vect}}=1-i,
\qquad
\lambda_+=4+3i,
\qquad
\lambda_-=2+5i,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=-7+26i.
$$

**Eigenprojections.** The projectors are $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$, and

$$
\breve Q\Pi_{\mathrm{id},+}=(4+3i)\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=(2+5i)\Pi_{\mathrm{id},-}.
$$

Therefore

$$
\breve Q=(4+3i)\Pi_{\mathrm{id},+}+(2+5i)\Pi_{\mathrm{id},-}.
$$

**Eigenbasis and matrix.** The eigenbasis coordinates are $(4+3i,\,2+5i)$, and

$$
\mathsf M(\breve Q)=
\begin{pmatrix}
3+4i&1-i\\
1-i&3+4i
\end{pmatrix},
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
4+3i&0\\
0&2+5i
\end{pmatrix}.
$$

The trace is $6+8i=2Q_{\mathrm{sc}}$ and the determinant is $-7+26i=(4+3i)(2+5i)$.

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=3+4i+i\vec u_{\mathrm r}(1-i)$ one has $A_1=\lambda_+=4+3i$ and $A_2=\lambda_-=2+5i$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}4+3i&0\\0&2+5i\end{pmatrix}=\begin{pmatrix}4+3i&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&2+5i\end{pmatrix}.
$$

**Consequences.** The square is

$$
\breve Q^2=(4+3i)^2\Pi_{\mathrm{id},+}+(2+5i)^2\Pi_{\mathrm{id},-}
=-7+22i+i\vec u_{\mathrm r}(14+2i),
$$

and the inverse is

$$
\breve Q^{-1}=\frac{\Pi_{\mathrm{id},+}}{4+3i}+\frac{\Pi_{\mathrm{id},-}}{2+5i}
=\frac{83-106i+i\vec u_{\mathrm r}(33+19i)}{725}.
$$

### Case 2: A Complex Scalar

**Components.** For $\breve Q=1+i$,

$$
Q_{\mathrm{sc}}=1+i,
\qquad
Q_{\mathrm{vect}}=0,
\qquad
\lambda_+=\lambda_-=1+i,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=2i.
$$

**The scalar regime.** The two eigenvalues coincide. The operator is $L_{\breve Q}=(1+i)\,\mathrm{id}$, every nonzero vector is an eigenvector, and every complex basis is an eigenbasis. The idempotent basis is a choice:

$$
\breve Q=(1+i)\Pi_{\mathrm{id},+}+(1+i)\Pi_{\mathrm{id},-}=(1+i)(\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}).
$$

**Eigenbasis and matrix.** In the chosen eigenbasis the coordinates are $(1+i,\,1+i)$, and

$$
\mathsf M(\breve Q)=(1+i)I_2,
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
1+i&0\\
0&1+i
\end{pmatrix}.
$$

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=1+i$ one has $A_1=\lambda_+=1+i$ and $A_2=\lambda_-=1+i$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}1+i&0\\0&1+i\end{pmatrix}=\begin{pmatrix}1+i&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&1+i\end{pmatrix}.
$$ The two eigenvalues coincide: the two spinor lines carry the same scale, and the pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is a choice.

**Consequences.** $\breve Q^2=2i$ and $\breve Q^{-1}=\tfrac{1-i}{2}$. The two spinor spaces are the two coordinate lines, and $\breve Q$ acts on both by the same complex scalar.

### Case 3: The Central Phase

**Components.** For $\breve Q=i$,

$$
Q_{\mathrm{sc}}=i,
\qquad
Q_{\mathrm{vect}}=0,
\qquad
\lambda_+=\lambda_-=i,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=-1.
$$

**The scalar regime.** Again every basis is an eigenbasis, and the idempotent pair is a choice:

$$
\breve Q=i\Pi_{\mathrm{id},+}+i\Pi_{\mathrm{id},-}=i(\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}).
$$

**Eigenbasis and matrix.** In the chosen eigenbasis the coordinates are $(i,i)$, and

$$
\mathsf M(\breve Q)=iI_2,
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
i&0\\
0&i
\end{pmatrix}.
$$

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=i$ one has $A_1=\lambda_+=i$ and $A_2=\lambda_-=i$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}i&0\\0&i\end{pmatrix}=\begin{pmatrix}i&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&i\end{pmatrix}.
$$ The two eigenvalues coincide: the two spinor lines carry the same scale, and the pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is a choice.

**Consequences.** $\breve Q^2=-1$ and $\breve Q^{-1}=-i$. The element is the central complex phase of angle $\pi/2$.

### Case 4: The Split Phase

**Components.** For $\breve Q=-\vec u_{\mathrm r}$,

$$
Q_{\mathrm{sc}}=0,
\qquad
Q_{\mathrm{vect}}=i,
\qquad
\lambda_+=i,
\qquad
\lambda_-=-i,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=1.
$$

**Eigenprojections.** The action is

$$
\breve Q\Pi_{\mathrm{id},+}=i\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=-i\Pi_{\mathrm{id},-},
$$

so

$$
\breve Q=i\Pi_{\mathrm{id},+}-i\Pi_{\mathrm{id},-}.
$$

**Eigenbasis and matrix.** The eigenbasis coordinates are $(i,-i)$, and

$$
\mathsf M(\breve Q)=
\begin{pmatrix}
0&i\\
i&0
\end{pmatrix},
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
i&0\\
0&-i
\end{pmatrix}.
$$

The trace is $0=i-i$ and the determinant is $1=i(-i)$.

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=-\vec u_{\mathrm r}$ one has $A_1=\lambda_+=i$ and $A_2=\lambda_-=-i$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}i&0\\0&-i\end{pmatrix}=\begin{pmatrix}i&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&-i\end{pmatrix}.
$$

**Consequences.** The element is a square root of $-1$:

$$
\breve Q^2=-1,
\qquad
\breve Q^{-1}=-\breve Q=+\vec u_{\mathrm r}.
$$

The eigenvalues are the two imaginary units, and the eigenbasis separates them.

### Case 5: The Boundary of the Diamond

**Components.** For $\breve Q=i\vec u_{\mathrm r}$,

$$
Q_{\mathrm{sc}}=0,
\qquad
Q_{\mathrm{vect}}=1,
\qquad
\lambda_+=1,
\qquad
\lambda_-=-1,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=-1.
$$

**Eigenprojections.** The action is

$$
\breve Q\Pi_{\mathrm{id},+}=\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=-\Pi_{\mathrm{id},-},
$$

so

$$
\breve Q=\Pi_{\mathrm{id},+}-\Pi_{\mathrm{id},-}.
$$

**Eigenbasis and matrix.** The eigenbasis coordinates are $(1,-1)$, and

$$
\mathsf M(\breve Q)=
\begin{pmatrix}
0&1\\
1&0
\end{pmatrix},
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
1&0\\
0&-1
\end{pmatrix}.
$$

The trace is $0$ and the determinant is $-1$.

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=i\vec u_{\mathrm r}$ one has $A_1=\lambda_+=1$ and $A_2=\lambda_-=-1$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}1&0\\0&-1\end{pmatrix}=\begin{pmatrix}1&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&-1\end{pmatrix}.
$$

**Consequences.** The element is an involution,

$$
\breve Q^2=\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}=1,
\qquad
\breve Q^{-1}=\breve Q=i\vec u_{\mathrm r}.
$$

The eigenbasis is the pair of null lines spanned by $\Pi_{\mathrm{id},+}$ and $\Pi_{\mathrm{id},-}$.

### Case 6: The Hyperbolic Line

**Components.** For $\breve Q=\exp(i\vec u_{\mathrm r}\ln2)=\tfrac54+\tfrac34i\vec u_{\mathrm r}$,

$$
Q_{\mathrm{sc}}=\tfrac54,
\qquad
Q_{\mathrm{vect}}=\tfrac34,
\qquad
\lambda_+=2,
\qquad
\lambda_-=\tfrac12,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=1.
$$

**Eigenprojections.** The action is

$$
\breve Q\Pi_{\mathrm{id},+}=2\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=\tfrac12\Pi_{\mathrm{id},-},
$$

so

$$
\breve Q=2\Pi_{\mathrm{id},+}+\tfrac12\Pi_{\mathrm{id},-}.
$$

**Eigenbasis and matrix.** The eigenbasis coordinates are $(2,\tfrac12)$, and

$$
\mathsf M(\breve Q)=
\begin{pmatrix}
\tfrac54&\tfrac34\\
\tfrac34&\tfrac54
\end{pmatrix},
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
2&0\\
0&\tfrac12
\end{pmatrix}.
$$

The trace is $\tfrac52=2+\tfrac12$ and the determinant is $1=2\cdot\tfrac12$.

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=\exp(i\vec u_{\mathrm r}\ln2)=\tfrac54+\tfrac34i\vec u_{\mathrm r}$ one has $A_1=\lambda_+=2$ and $A_2=\lambda_-=\tfrac12$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}2&0\\0&\tfrac12\end{pmatrix}=\begin{pmatrix}2&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&\tfrac12\end{pmatrix}.
$$

**Consequences.** The square is

$$
\breve Q^2=4\Pi_{\mathrm{id},+}+\tfrac14\Pi_{\mathrm{id},-}=\tfrac{17}{8}+\tfrac{15}{8}i\vec u_{\mathrm r},
$$

and the inverse is

$$
\breve Q^{-1}=\tfrac12\Pi_{\mathrm{id},+}+2\Pi_{\mathrm{id},-}=\tfrac54-\tfrac34i\vec u_{\mathrm r}.
$$

### Case 7: The Central Discrete Element

**Components.** For $\breve Q=-1$,

$$
Q_{\mathrm{sc}}=-1,
\qquad
Q_{\mathrm{vect}}=0,
\qquad
\lambda_+=\lambda_-=-1,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=1.
$$

**The scalar regime.** Every basis is an eigenbasis, and the idempotent pair is a choice:

$$
\breve Q=-\Pi_{\mathrm{id},+}-\Pi_{\mathrm{id},-}=-(\Pi_{\mathrm{id},+}+\Pi_{\mathrm{id},-}).
$$

**Eigenbasis and matrix.** In the chosen eigenbasis the coordinates are $(-1,-1)$, and

$$
\mathsf M(\breve Q)=-I_2,
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
-1&0\\
0&-1
\end{pmatrix}.
$$

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=-1$ one has $A_1=\lambda_+=-1$ and $A_2=\lambda_-=-1$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}=\begin{pmatrix}-1&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&-1\end{pmatrix}.
$$ The two eigenvalues coincide: the two spinor lines carry the same scale, and the pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$ is a choice.

**Consequences.** $\breve Q^2=1$ and $\breve Q^{-1}=-1$. The element is the central discrete element of order two.

### Case 8: The Zero Divisor

**Components.** For $\breve Q=1+i\vec u_{\mathrm r}$,

$$
Q_{\mathrm{sc}}=1,
\qquad
Q_{\mathrm{vect}}=1,
\qquad
\lambda_+=2,
\qquad
\lambda_-=0,
\qquad
\langle\breve Q\rangle_{\mathrm{ts}}=0.
$$

**Eigenprojections.** The eigenvalues are distinct, because $Q_{\mathrm{vect}}=1\neq0$, and the fixed projectors are the eigenprojections:

$$
\breve Q\Pi_{\mathrm{id},+}=2\Pi_{\mathrm{id},+},
\qquad
\breve Q\Pi_{\mathrm{id},-}=0.
$$

Therefore

$$
\breve Q=2\Pi_{\mathrm{id},+}.
$$

The element is a zero divisor, yet it has an eigenbasis. The two properties are independent: diagonalisability is not invertibility.

**Eigenbasis and matrix.** The eigenbasis coordinates are $(2,0)$, and

$$
\mathsf M(\breve Q)=
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix},
\qquad
C^{-1}\mathsf M(\breve Q)C=
\begin{pmatrix}
2&0\\
0&0
\end{pmatrix}.
$$

The matrix has rank one and determinant zero. Its image is the line of $\Pi_{\mathrm{id},+}$ and its kernel is the line of $\Pi_{\mathrm{id},-}$.

**Spinors.** A spinor of the first Peirce copy is $\zeta_+=A_1\Pi_{\mathrm{id},+}$ with $A_1\in\mathbb{C}$, and a spinor of the second Peirce copy is $\zeta_-=A_2\Pi_{\mathrm{id},-}$ with $A_2\in\mathbb{C}$. A general element is $\breve Q_2=A_1\Pi_{\mathrm{id},+}+A_2\Pi_{\mathrm{id},-}$, with matrix
$$
\mathsf M(\breve Q_2)=\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix}
$$
in the eigenbasis $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$, so the two spinors have the matrices
$$
\mathsf M(\zeta_+)=\begin{pmatrix}A_1&0\\0&0\end{pmatrix},
\qquad
\mathsf M(\zeta_-)=\begin{pmatrix}0&0\\0&A_2\end{pmatrix};
$$
the first column is $\zeta_+$ and the second is $\zeta_-$. Multiplication by $\breve Q=\lambda_+\Pi_{\mathrm{id},+}+\lambda_-\Pi_{\mathrm{id},-}$ acts on the two columns by
$$
\mathsf M(\breve Q\breve Q_2)=\begin{pmatrix}\lambda_+&0\\0&\lambda_-\end{pmatrix}\begin{pmatrix}A_1&0\\0&A_2\end{pmatrix},
$$
that is $A_1\mapsto\lambda_+A_1$ and $A_2\mapsto\lambda_-A_2$. In the special case $\breve Q=1+i\vec u_{\mathrm r}$ one has $A_1=\lambda_+=2$ and $A_2=\lambda_-=0$, so
$$
\mathsf M(\breve Q)=\begin{pmatrix}2&0\\0&0\end{pmatrix}=\begin{pmatrix}2&0\\0&0\end{pmatrix}+\begin{pmatrix}0&0\\0&0\end{pmatrix}.
$$ The second spinor vanishes, its column is zero, and the matrix has rank one.

**Consequences.** The powers are

$$
\breve Q^n=2^n\Pi_{\mathrm{id},+}=2^{n-1}\breve Q,
\qquad n\geq1,
$$

and in particular $\breve Q^2=2\breve Q=2+2i\vec u_{\mathrm r}$. There is no inverse. The two spinor spaces read the element exactly: $\breve Q$ acts on $S_+$ by the scalar $2$ and kills $S_-$.

## Summary

### Main Results

| Case | $\breve Q$ | $Q_{\mathrm{sc}}$ | $Q_{\mathrm{vect}}$ | $\lambda_+$ | $\lambda_-$ | $\langle\breve Q\rangle_{\mathrm{ts}}$ | Eigenbasis |
|---|---|---|---|---|---|---|---|
| $1$ | $3+4i+i\vec u_{\mathrm r}(1-i)$ | $3+4i$ | $1-i$ | $4+3i$ | $2+5i$ | $-7+26i$ | yes |
| $2$ | $1+i$ | $1+i$ | $0$ | $1+i$ | $1+i$ | $2i$ | every basis |
| $3$ | $i$ | $i$ | $0$ | $i$ | $i$ | $-1$ | every basis |
| $4$ | $-\vec u_{\mathrm r}$ | $0$ | $i$ | $i$ | $-i$ | $1$ | yes |
| $5$ | $i\vec u_{\mathrm r}$ | $0$ | $1$ | $1$ | $-1$ | $-1$ | yes |
| $6$ | $\tfrac54+\tfrac34i\vec u_{\mathrm r}$ | $\tfrac54$ | $\tfrac34$ | $2$ | $\tfrac12$ | $1$ | yes |
| $7$ | $-1$ | $-1$ | $0$ | $-1$ | $-1$ | $1$ | every basis |
| $8$ | $1+i\vec u_{\mathrm r}$ | $1$ | $1$ | $2$ | $0$ | $0$ | yes |

### The Eigenbasis Table

| Case | $\Pi_{\mathrm{id},+}$ coordinate | $\Pi_{\mathrm{id},-}$ coordinate | $\breve Q\Pi_{\mathrm{id},+}$ | $\breve Q\Pi_{\mathrm{id},-}$ | Diagonal form |
|---|---|---|---|---|---|
| $1$ | $4+3i$ | $2+5i$ | $(4+3i)\Pi_{\mathrm{id},+}$ | $(2+5i)\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(4+3i,2+5i)$ |
| $2$ | $1+i$ | $1+i$ | $(1+i)\Pi_{\mathrm{id},+}$ | $(1+i)\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(1+i,1+i)$ |
| $3$ | $i$ | $i$ | $i\Pi_{\mathrm{id},+}$ | $i\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(i,i)$ |
| $4$ | $i$ | $-i$ | $i\Pi_{\mathrm{id},+}$ | $-i\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(i,-i)$ |
| $5$ | $1$ | $-1$ | $\Pi_{\mathrm{id},+}$ | $-\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(1,-1)$ |
| $6$ | $2$ | $\tfrac12$ | $2\Pi_{\mathrm{id},+}$ | $\tfrac12\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(2,\tfrac12)$ |
| $7$ | $-1$ | $-1$ | $-\Pi_{\mathrm{id},+}$ | $-\Pi_{\mathrm{id},-}$ | $\operatorname{diag}(-1,-1)$ |
| $8$ | $2$ | $0$ | $2\Pi_{\mathrm{id},+}$ | $0$ | $\operatorname{diag}(2,0)$ |

### Powers, Inverses and Matrices

| Case | $\breve Q^2$ | $\breve Q^{-1}$ | $\mathsf M(\breve Q)$ | $\mathrm{tr}\,\mathsf M(\breve Q)$ | $\det$ |
|---|---|---|---|---|---|
| $1$ | $-7+22i+i\vec u_{\mathrm r}(14+2i)$ | $\dfrac{83-106i+i\vec u_{\mathrm r}(33+19i)}{725}$ | $\begin{pmatrix}3+4i&1-i\\1-i&3+4i\end{pmatrix}$ | $6+8i$ | $-7+26i$ |
| $2$ | $2i$ | $\dfrac{1-i}{2}$ | $(1+i)I_2$ | $2+2i$ | $2i$ |
| $3$ | $-1$ | $-i$ | $iI_2$ | $2i$ | $-1$ |
| $4$ | $-1$ | $+\vec u_{\mathrm r}$ | $\begin{pmatrix}0&i\\i&0\end{pmatrix}$ | $0$ | $1$ |
| $5$ | $1$ | $i\vec u_{\mathrm r}$ | $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | $0$ | $-1$ |
| $6$ | $\tfrac{17}{8}+\tfrac{15}{8}i\vec u_{\mathrm r}$ | $\tfrac54-\tfrac34i\vec u_{\mathrm r}$ | $\begin{pmatrix}\tfrac54&\tfrac34\\\tfrac34&\tfrac54\end{pmatrix}$ | $\tfrac52$ | $1$ |
| $7$ | $1$ | $-1$ | $-I_2$ | $-2$ | $1$ |
| $8$ | $2+2i\vec u_{\mathrm r}$ | none | $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $2$ | $0$ |

### What the Cases Show

- Case 1 is the generic element. Its two eigenvalues are distinct complex numbers, and the eigenbasis is the fixed pair $(\Pi_{\mathrm{id},+},\Pi_{\mathrm{id},-})$. The matrix is symmetric in the complex sense, and its two eigenvalues are the diagonal entries of the diagonal form.
- Cases 2, 3 and 7 are the scalar regime. The two eigenvalues coincide, every complex basis is an eigenbasis, and the idempotent pair is a choice. The spectral data carry only the common scalar.
- Cases 4 and 5 are the two pure phases. Their eigenvalues are $(\pm i)$ and $(\pm1)$, and both are square roots of $\pm1$, with squares $-1$ and $+1$. The eigenbasis separates the two signs.
- Case 6 is the hyperbolic line. Its eigenvalues are $2$ and $\tfrac12$, reciprocal to each other, and the element is the exponential of $i\vec u_{\mathrm r}\ln2$. The product of the eigenvalues is $1$, so the element is invertible in reduced norm one.
- Case 8 is the zero divisor. The eigenvalues are distinct, the eigenbasis exists, and one eigenvalue is zero. This is the case in which the eigenbasis exists while the polar word of the companion article does not. The element is the projection $2\Pi_{\mathrm{id},+}$ onto the first spinor space, with kernel the second.
- The eigenbasis depends only on $i\vec u_{\mathrm r}$, not on $\breve Q$, in every non-scalar case. The element enters only through the two eigenvalues.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}_{\mathrm{red}}$ | the reduced biquaternion algebra, $\mathbb{B}_{\mathrm{red}}\cong\mathbb{C}\times\mathbb{C}$ |
| $\breve Q=Q_{\mathrm{sc}}+i\vec u_{\mathrm r}Q_{\mathrm{vect}}$ | a reduced biquaternion |
| $\lambda_\pm=Q_{\mathrm{sc}}\pm Q_{\mathrm{vect}}$ | the two eigenvalues |
| $\Pi_{\mathrm{id},\pm}=\tfrac12(1\pm i\vec u_{\mathrm r})$ | the two eigenprojections |
| $\mathbb{B}_{\mathrm{red},\sigma\tau}$ | the Peirce corners |
| $S_\pm=\mathbb{C}\Pi_{\mathrm{id},\pm}$ | the two spinor spaces |
| $\mathsf M(\breve Q)$ | the matrix of multiplication by $\breve Q$ in the basis $(1,\vec u_{\mathrm r})$ |
| $C$ | the change to the eigenbasis |
| $\langle\breve Q\rangle_{\mathrm{ts}}=Q_{\mathrm{sc}}^2-Q_{\mathrm{vect}}^2$ | the reduced norm |

## Further Reading

- [Eigenvalue Decomposition and Eigenbasis of a Reduced Biquaternion](eigenvalue-decomposition-and-eigenbasis-of-a-reduced-biquaternion.html), for the eigenvalue decomposition, the Peirce decomposition and the eigenbasis.
- [$M_2(\mathbb{C})$ Reduced Representation](m2c-reduced-representation.html), for the matrix models, the spectral projectors and the change of basis.
- [Worked Examples of Polar Decomposition of Reduced Biquaternions](worked-examples-of-polar-decomposition-of-reduced-biquaternions.html), for the same eight elements read through the polar word.
- [Worked Examples of Polar Decomposition with Eigenbasis of Reduced Biquaternions](worked-examples-of-polar-decomposition-with-eigenbasis-of-reduced-biquaternions.html), for the same eight cases read in the eigenbasis, with the idempotents and the spinors.
- [Worked Examples of Eigenbasis of a Split-Complex Number](worked-examples-of-eigenbasis-of-a-split-complex-number.html), for the two-dimensional commutative companion.
- [Worked Examples of an Eigenbasis of a Biquaternion](worked-examples-of-an-eigenbasis-of-a-biquaternion.html), for the noncommutative companion with nilpotents.
- [Ideals and Peirce Decomposition of the Algebra of the Reduced Biquaternions](ideals-and-peirce-decomposition-of-the-algebra-of-the-reduced-biquaternions.html), for the ideals and the Peirce corners.
- [Reduced Biquaternion Elementary Functions](reduced-biquaternion-elementary-functions.html), for the exponential and the logarithm built on the decomposition.
- G. Baley Price, *An Introduction to Multicomplex Spaces and Functions* (Marcel Dekker, 1991), for the idempotent decomposition and the coordinatewise product.
- [Conventions in Mathematics](algebra-and-element-conventions.html), for the notation used throughout.
