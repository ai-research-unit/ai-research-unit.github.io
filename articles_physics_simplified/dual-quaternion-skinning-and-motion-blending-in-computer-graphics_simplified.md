# __Dual-Quaternion Skinning and Motion Blending in Computer Graphics (simplified)__

----> <a href="../articles_physics/dual-quaternion-skinning-and-motion-blending-in-computer-graphics.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Linear blend skinning averages bone matrices and is not rigid — for two rotations about one axis by $0$ and $\theta$ it compresses the radius by $\cos(\theta/2)$ and collapses it at $\theta=\pi$ — while dual-quaternion skinning averages the unit dual quaternions of the bones, normalizes the sum by $\sqrt{\langle q\rangle}$ in the dual numbers and acts by $P\mapstoq_{\mathrm{norm}}Pq_{\mathrm{norm}}^\dagger$, giving a rigid motion at every vertex with the radius preserved.

**Symbols:** $q_i=r_i+\varepsilon d_i$ the unit dual quaternion of the $i$-th bone pose with $r_i$ the rotation quaternion and $d_i=\tfrac12 t_i r_i$ the dual part; $w_i\ge0$, $\sum_i w_i=1$, the skinning weights; $q=\sum_i w_iq_i$ the blended dual quaternion; $\langle q\rangle=a+\varepsilon b$ the dual-number norm with $a=\langle r\rangle$ and $b=2B(r,d)$; $q_{\mathrm{norm}}=q/\sqrt{\langle q\rangle}$ the renormalized unit dual quaternion; $P=1+\varepsilon p$ the point representative; $\theta_{\mathrm{bl}}$ the rotation angle of the two-bone blend; $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$ the dual quaternion algebra.

## The Load-Bearing Ideas

### 1. The linear blend leaves the group

For two rotations about one axis, by $0$ and $\theta$ with equal weights, the linear blend sends a unit-radius point to $\tfrac12(p+R_\theta p)$ with norm $\cos(\theta/2)$: $0.7071067811865476$ at $\theta=90^\circ$ and $6.123233995736766\times10^{-17}$ (the floating-point zero) at $\theta=180^\circ$, where the vertex collapses onto the axis.

### 2. The dual-quaternion blend and its renormalization

The blend is $q=\sum_iw_iq_i$, and the dual-number norm is $\langle q\rangle=a+\varepsilon b$, $a=\langle r\rangle$, $b=2B(r,d)$. Dividing by $\sqrt a+\varepsilon b/(2\sqrt a)$ gives

$$
q_{\mathrm{norm}}=\frac{r}{\sqrt a}+\varepsilon\Bigl(\frac{d}{\sqrt a}-\frac{r\,B(r,d)}{a^{3/2}}\Bigr),
$$

which satisfies $\langler_{\mathrm{norm}}\rangle=1$ and $B(r_{\mathrm{norm}},d_{\mathrm{norm}})=0$: the renormalized blend is a unit dual quaternion and the vertex moves by a rigid motion. It exists whenever $a=\langle r\rangle>0$; the element with $a=0$ is a zero divisor of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and is not a pose, so the guard is the comparison $a>0$ before the square root.

### 3. The sign alignment of the double cover

$q_i$ and $-q_i$ are the same pose, so the sum depends on the representatives. The hemisphere alignment chooses the signs with $q_i\cdot q_j\ge0$, which maximizes the norm of the sum ($\lVert q_1+q_2\rVert^2=2+2q_1\cdot q_2$); the case $q_1\cdot q_2=-1$ is the ambiguity at angle $\pi$ that no blend can resolve without a reference.

### 4. The two-bone blend and the worked numbers

For $q_1=1$ and $q_2=\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\vec e_z$ with the weight $w$ on $q_2$, the normalized blend is the rotation

$$
\theta_{\mathrm{bl}}=2\operatorname{atan2}\bigl(w\sin\tfrac{\theta}{2},\;1-w+w\cos\tfrac{\theta}{2}\bigr),
$$

which is $\theta/2$ at $w=\tfrac12$ and $\theta$ at $w=1$. At $\theta=90^\circ$, $w=\tfrac12$: linear blend $(0.5000000000000001,0.5,0)$ with radius $0.7071067811865476$, dual-quaternion blend $(0.7071067811865475,0.7071067811865475,0)$ with radius $0.9999999999999999$, rotation $45^\circ$ (normalized quaternion $(0.9238795325112867,0,0,0.3826834323650897)$). At $\theta=180^\circ$, $w=\tfrac12$: linear blend $(0,6.123233995736766\times10^{-17},0)$, dual-quaternion blend $(0,0.9999999999999998,0)$ with radius $0.9999999999999998$, rotation $90^\circ$ (normalized quaternion $(0.7071067811865475,0,0,0.7071067811865475)$). At $w=0.25$, $\theta=90^\circ$: linear blend $(0.75,0.25,0)$ with radius $0.7905694150420949$ at $18.4^\circ$; dual-quaternion blend $(0.9297883010624304,0.36809470956187273,0)$ at unit radius and $21.6^\circ$.

### 5. The cost against the matrix baseline

Per bone: $9$ multiplications and $9$ additions for $R_ip+t_i$, $3$ for the accumulation, against $32$ multiplications and $22$ additions for $q_iPq_i^\dagger$, $8$ for the accumulation and about $14$ per vertex for the renormalization. The dual-quaternion route is the more expensive one; **it is the blend that stays on the rigid-motion group**, and that is what it is for. The blend of two translated poses keeps the translation linear in the weights up to the rotation; the normalized linear blend is not the exact screw geodesic $\exp(s\log q_r)q_1$, which costs a logarithm and an exponential per sample.

## What the Article Does Not Claim

It does not claim dual-quaternion skinning is cheaper than the matrix blend: it costs about $40$ multiplications per bone plus $14$ per vertex against $12$ per bone. It does not claim the normalized blend equals the geodesic screw motion: it differs at second order in the displacement and is chosen for cost. It does not claim the blend can always be normalized: the test $a=\langle r\rangle>0$ precedes the square root, and $a=0$ is a zero divisor. It does not claim the blend is independent of the sign choice: the hemisphere alignment is part of the definition. It does not claim the carrier is a biquaternion or a reduced biquaternion: it is the dual quaternion algebra $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$.

## Five-Sentence Summary

1. Linear blend skinning averages bone matrices and compresses the radius of a vertex by $\cos(\theta/2)$ for two rotations about one axis by $0$ and $\theta$, collapsing it at $\theta=\pi$ ($6.123233995736766\times10^{-17}$ at $\theta=180^\circ$).
2. Dual-quaternion skinning averages the unit dual quaternions, normalizes the sum by the dual-number square root of $\langle q\rangle=a+\varepsilon b$ with $a=\langle r\rangle>0$, and acts by $P\mapstoq_{\mathrm{norm}}Pq_{\mathrm{norm}}^\dagger$.
3. The renormalized blend satisfies $\langler_{\mathrm{norm}}\rangle=1$ and $B(r_{\mathrm{norm}},d_{\mathrm{norm}})=0$, so the result is rigid; the sign alignment $q_i\cdot q_j\ge0$ fixes the double cover.
4. For two pure rotations the blend rotates by $\theta_{\mathrm{bl}}=2\operatorname{atan2}(w\sin\frac{\theta}{2},1-w+w\cos\frac{\theta}{2})$, which is $\theta/2$ at equal weights: $45^\circ$ at $\theta=90^\circ$ and $90^\circ$ at $\theta=180^\circ$, with radius $1$.
5. The dual-quaternion route costs about $40$ multiplications per bone plus $14$ per vertex against $12$ per bone for the matrix route, and buys rigidity, not speed.

## One-Sentence Version

Dual-quaternion skinning replaces the matrix average by the normalized average of the bone unit dual quaternions, $q/\sqrt{\langle q\rangle}$ with $\langle q\rangle=a+\varepsilon b$, keeping every vertex on the rigid-motion group at the price of about $40$ multiplications per bone.

## What This Simplification Omits

- The proofs of the collapse, of the renormalization, of the sign alignment and of the two-bone geometry; the full motion-blending proposition with the pitch; the notation table and the further reading; the discussion of the shader implementation.

Kept: the claim; the symbol list; the collapse formula and its numbers; the renormalization formula and the guard; the sign alignment; the two-bone formula and all the worked numbers: $0.7071067811865476$, $0.7071067811865475$, $0.9999999999999999$, $6.123233995736766\times10^{-17}$, $0.9999999999999998$, $0.7905694150420949$, $0.9297883010624304$, $0.36809470956187273$, $18.4^\circ$, $21.6^\circ$, $45^\circ$, $90^\circ$, the normalized quaternions; the cost table in words.
