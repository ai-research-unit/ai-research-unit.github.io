# __Quaternion Rotations for Ambisonic Sound-Field Rendering (simplified)__

----> <a href="../articles_physics/quaternion-rotations-for-ambisonic-sound-field-rendering.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A first-order ambisonic record $b=(1,\vec u_{\mathrm{src}})\in\mathbb H$ rotates by the conjugation $b\mapsto \tilde q b \tilde q^*$, which keeps the pressure and rotates $\vec u_{\mathrm{src}}$ by $R(\tilde q)$; at order $L$ the rotation is the $(2L+1)^2$ Wigner-$D$ block, not a quaternion product; the reduced algebra cannot carry the rotation because $SO(3)$ is not abelian.

**Symbols:** $b=(w,x,y,z)$ the coefficient record; $\vec u_{\mathrm{src}}=(\sin\theta_{\mathrm{ele}}\cos\theta_{\mathrm{azi}},\sin\theta_{\mathrm{ele}}\sin\theta_{\mathrm{azi}},\cos\theta_{\mathrm{ele}})$ the source direction; $\tilde q$ the scene rotation; $R(\tilde q)$ its matrix; $L$ the order; $D^L$ the $(2L+1)$ block.

## The Load-Bearing Ideas

### 1. The conjugation is the rotation

$\tilde q(w+\vec v) \tilde q^*=(w,R(\tilde q)\vec v)$: the scalar part is preserved; the vector part is rotated. For a rotation about $z$ the matrix is $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ on $(x,y)$, the scalar row and column $(1,0,0,0)$.

### 2. The numbers

$90^\circ$: $(1,1,0,0)\mapsto(1,0,1,0)$; $30^\circ$: block rows $(0.866025,-0.5)$ and $(0.5,0.866025)$; $180^\circ$: block $-I$, $(1,1,0,0)\mapsto(1,-1,0,0)$. General axis: $R(\tilde q)=\cos\theta I+(1-\cos\theta)\vec e_{\mathrm{axis}}\vec e_{\mathrm{axis}}^{\mathsf T}+\sin\theta[\vec e_{\mathrm{axis}}]_\times$.

### 3. Higher orders

Coefficient count $(L+1)^2=4,9,16,25$; block multiplication count $(2L+1)^2=9,25,49,81$; cumulative through $L$: $\sum_{l=0}^L(2l+1)^2=\frac{(L+1)(2L+1)(2L+3)}{3}=10,35,84,165$ for $L=1,2,3,4$ ($9,34,83,164$ for the $l\ge1$ blocks).

### 4. The arithmetic

Conjugation: $24$ real multiplications (two bilinear quaternion products of $12$); single-axis matrix block: $8$; a general vector rotation $16$; composition: $12$ for two quaternions against $27$ for two $3\times3$ blocks, without re-orthogonalisation.

### 5. The guard

$\tilde q$ is unit, $\mathbb H$ has no zero divisors: no guard. A reduced-biquaternion carrier is commutative and cannot be a group action of $SO(3)$: it holds the record only, and its reduced-norm guard is $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$.

## What the Article Does Not Claim

It does not claim a cheaper higher-order rotation: the block is $(2L+1)^2$. It does not change the encoding or the channel order. It does not remove the basis change between complex and real harmonics.

## Five-Sentence Summary

1. The first-order record $(1,\vec u_{\mathrm{src}})\in\mathbb H$ rotates by $\tilde q b \tilde q^*$, pressure invariant.
2. About $z$ the $(x,y)$ block is a plane rotation: $90^\circ$ sends $(1,1,0,0)$ to $(1,0,1,0)$; $30^\circ$ gives $0.866025$ and $0.5$.
3. Order $L$ has $(L+1)^2$ coefficients and a $(2L+1)^2$ block ($9,25,49,81$), cumulative $10,35,84,165$.
4. The conjugation is $24$ real multiplications, the single-axis matrix $8$, and the quaternion's gain is composition ($12$ against $27$).
5. The reduced algebra is too commutative for $SO(3)$: it holds the record, not the rotation.

## One-Sentence Version

First-order ambisonics rotate by the quaternion conjugation $qbq^*$ (about $z$ a plane rotation: $90^\circ$ sends $(1,1,0,0)$ to $(1,0,1,0)$), order $L$ costs the $(2L+1)^2$ Wigner block, and the reduced algebra is too commutative for $SO(3)$.

## What This Simplification Omits

- The proofs of the conjugation and of the spin-$L$ statement; the notation table; the further reading; the normalisation and channel-order conventions.

Kept: the claim; the symbols; the conjugation; the numbers; the higher orders; the arithmetic; the guard.
