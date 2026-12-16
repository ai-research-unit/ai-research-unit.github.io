# __No-Cloning, No-Deleting and Quantum Teleportation in Finite Dimensions (simplified)__

----> <a href="../articles_physics/no-cloning-no-deleting-and-quantum-teleportation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On a finite-dimensional complex Hilbert space $H$ of dimension $d\ge2$, no linear map clones every unit vector, no isometry deletes one copy of every pure tensor, and a maximally entangled vector together with an orthonormal basis of $H\otimes H$ expands every $\psi\otimes\Phi$ into $d^2$ equally weighted terms carrying unitary images of $\psi$ in the third factor.

## Symbols

- $H$: complex Hilbert space of dimension $d\ge2$; $e_0,\dots,e_{d-1}$ an orthonormal basis indexed by $\mathbb Z/d\mathbb Z$.
- $\omega=e^{2\pi i/d}$: the $d$-th root of unity.
- $X_a e_k=e_{k+a}$ (shift), $Z_b e_k=\omega^{bk}e_k$ (phase), $T_{a,b}=X_aZ_b$.
- $\Phi=d^{-1/2}\sum_{k=0}^{d-1}e_k\otimes e_k$: the maximally entangled vector; $\Phi_{a,b}=(T_{a,b}\otimes I_H)\Phi$.

## The Load-Bearing Ideas

### 1. No linear cloning map

**Theorem.** There is no linear map $L:H\to H\otimes H$ such that $L\psi=\psi\otimes\psi$ for every unit vector $\psi\in H$.

Choose orthogonal unit vectors $x,y$ and put $z=(x+y)/\sqrt2$. Then linearity gives

$$
Lz=\frac1{\sqrt2}\bigl(x\otimes x+y\otimes y\bigr),
$$

while the cloning condition gives

$$
Lz=z\otimes z=\frac12\bigl(x\otimes x+x\otimes y+y\otimes x+y\otimes y\bigr).
$$

Comparing the coefficient of $x\otimes x$ gives $1/\sqrt2=1/2$, a contradiction. In particular no linear isometry clones every unit vector: if $V$ is an isometry with $Vx=x\otimes x$ and $Vy=y\otimes y$, then $\langle Vx,Vy\rangle=\langle x,y\rangle=t$ while $\langle x\otimes x,y\otimes y\rangle=t^2$, so $t=t^2$ for every occurring $t$; $t=1/\sqrt2$ contradicts this. A linear map can clone a fixed orthonormal basis, $V_{\mathrm{basis}}e_i=e_i\otimes e_i$, but not its superpositions.

### 2. No isometric deleting map

**Theorem.** There is no linear isometry $W:H\otimes H\to H$ such that $W(\psi\otimes\psi)=\psi$ for every unit vector $\psi\in H$.

For unit $x,y$ with $\langle x,y\rangle=t=1/\sqrt2$, the isometry property gives

$$
\langle W(x\otimes x),W(y\otimes y)\rangle=\langle x\otimes x,y\otimes y\rangle=t^2,
$$

while $W(x\otimes x)=x$ and $W(y\otimes y)=y$ give $\langle x,y\rangle=t$. Hence $t=t^2$, contradicting $t=1/\sqrt2$. A superposition computation also rules out any linear map $W:H\otimes H\to H$ with $W(\psi\otimes\psi)=\psi$ for all unit vectors: applying the condition to $(x+y)/\sqrt2$ and $(x-y)/\sqrt2$ for orthogonal $x,y$ gives two different values for the same sum $W(x\otimes y)+W(y\otimes x)$.

### 3. The Weyl basis

The operators $X_a$ and $Z_b$ satisfy $T_{a,b}=X_aZ_b$, with each $T_{a,b}$ unitary and $T_{a,b}^*=T_{a,b}^{-1}$. They form an orthogonal basis of the operator space $L(H)$:

$$
\operatorname{tr}\bigl(T_{a,b}^*T_{a',b'}\bigr)=d\,\delta_{aa'}\delta_{bb'}.
$$

Indeed, if $a\ne a'$ the product is a shift times a diagonal operator and has trace zero; if $a=a'$ it equals $Z_{b'-b}$, whose trace is $d$ when $b=b'$ and $0$ otherwise.

### 4. A basis of maximally entangled vectors

The vector $\Phi=d^{-1/2}\sum_k e_k\otimes e_k$ has $\|\Phi\|=1$ and reduced operator $I_H/d$ on either factor. The $d^2$ vectors

$$
\Phi_{a,b}=(T_{a,b}\otimes I_H)\Phi
$$

form an orthonormal basis of $H\otimes H$, because

$$
\langle\Phi_{a,b},\Phi_{a',b'}\rangle
=\frac1d\sum_k\langle T_{a,b}e_k,T_{a',b'}e_k\rangle
=\frac1d\operatorname{tr}(T_{a,b}^*T_{a',b'})
=\delta_{aa'}\delta_{bb'}.
$$

Each has reduced operator $T_{a,b}(I/d)T_{a,b}^*=I/d$, hence is maximally entangled.

### 5. Teleportation as a tensor identity

**Theorem.** For every unit vector $\psi\in H_A$,

$$
\psi\otimes\Phi
=\frac1d\sum_{a,b\in\mathbb Z/d\mathbb Z}\Phi_{a,b}\otimes\bigl(T_{a,b}^{*}\psi\bigr),
$$

where the left $\Phi$ lies in $H_{A'}\otimes H_B$ and the right $\Phi_{a,b}$ lies in $H_A\otimes H_{A'}$.

Expanding the left side in the orthonormal basis $\{\Phi_{a,b}\}$ of the first two factors gives the coefficient

$$
\bigl(\langle\Phi_{a,b}|_{AA'}\otimes I_B\bigr)(\psi\otimes\Phi)
=\frac1d\,T_{a,b}^{*}\psi,
$$

using $\langle\Phi_{a,b}|=\langle\Phi|(T_{a,b}^{*}\otimes I)$ and $\bigl(\langle\Phi|_{AA'}\otimes I_B\bigr)(\psi\otimes\Phi)=\frac1d\psi$.

Consequently the expansion has $d^2$ equally weighted terms: each coefficient vector has squared norm $\|T_{a,b}^{*}\psi\|^2/d^2=1/d^2$, and the sum of the $d^2$ squared norms is one. Since $T_{a,b}$ is unitary, applying $T_{a,b}$ to the third factor of the term with label $(a,b)$ recovers $\psi$. This is the complete linear-algebraic content: no choice of measurement, no probability rule and no dynamics beyond unitary operators occurs.

## Five-Sentence Summary

1. No linear map $H\to H\otimes H$ sends every unit vector $\psi$ to $\psi\otimes\psi$; in particular no isometry clones every unit vector, because an isometry forces $\langle x,y\rangle=\langle x,y\rangle^2$ for all unit $x,y$.
2. No isometry $H\otimes H\to H$ sends $\psi\otimes\psi$ to $\psi$ for every unit $\psi$; the same inner-product argument gives $t=t^2$, contradicting $t=1/\sqrt2$.
3. The Weyl operators $T_{a,b}=X_aZ_b$ satisfy $\operatorname{tr}(T_{a,b}^*T_{a',b'})=d\,\delta_{aa'}\delta_{bb'}$, so they form an orthogonal basis of $L(H)$.
4. The vectors $\Phi_{a,b}=(T_{a,b}\otimes I)\Phi$ form an orthonormal basis of $H\otimes H$ consisting of maximally entangled vectors.
5. For every unit $\psi$, $\psi\otimes\Phi=(1/d)\sum_{a,b}\Phi_{a,b}\otimes(T_{a,b}^*\psi)$; the expansion has $d^2$ equally weighted terms, each a unitary image of $\psi$ in the third factor.

## One-Sentence Version

Linearity forbids exact cloning and isometric deletion of an unknown vector, while the Weyl orthonormal basis of maximally entangled vectors turns $\psi\otimes\Phi$ into a $d^2$-term expansion of unitary images of $\psi$.

## What This Simplification Omits

- The introductory pointers to *Biquaternion Information Protocols: No-Cloning, Teleportation and Error Correction* and the biquaternion $d=2$ case; the detailed proofs of the Weyl orthogonality and teleportation identity; the relation-with-other-articles section; the summary of notation and further reading. Kept: both no-go theorems with their arguments, the $t=t^2$ contradiction at $t=1/\sqrt2$, the Weyl basis, the $\Phi_{a,b}$ orthonormality, the teleportation identity with its $d^2$ equally weighted terms, and the qualification that no measurement, probability rule or dynamics beyond unitaries occurs.
