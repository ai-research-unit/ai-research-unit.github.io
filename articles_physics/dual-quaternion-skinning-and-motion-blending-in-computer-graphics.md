# __Dual-Quaternion Skinning and Motion Blending in Computer Graphics__

----> <a href="../articles_physics_simplified/dual-quaternion-skinning-and-motion-blending-in-computer-graphics_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A skeletal animation deforms a mesh by a set of rigid motions, one per bone, weighted per vertex. **Linear blend skinning** averages the matrices of the bones with the vertex weights; the average of two rotations is not a rotation, and the averaged matrix shrinks the geometry, the collapse known as the candy-wrapper. **Dual-quaternion skinning** averages the unit dual quaternions of the bones and renormalizes the result to a unit dual quaternion; the result is a rigid motion at every vertex, and the blended motion lies between the bone motions in the same way the quaternion average lies between two rotations.

The algebra is the dual quaternion algebra $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}\otimes_{\mathbb{R}}\mathbb{C}_{\mathrm{dln}}$ of *Dual Quaternions in Robot Kinematics and Control*, with its unit condition, its dual conjugate and its action $P\mapsto qPq^\dagger$ on the point representative $P=1+\varepsilon p$; the rig of a skeletal mesh is the set of the bone poses, each a unit dual quaternion. The article states the blend, the renormalization, the sign alignment of the double cover, and the arithmetic against the matrix baseline; the worked example computes the collapse of the linear blend against the rigidity of the dual-quaternion blend at $90^\circ$ and $180^\circ$.

The name is not interchangeable: the carrier is the dual quaternion algebra with the nilpotent $\varepsilon$, not the quaternion algebra $\mathbb{H}$, not the biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes\mathbb{H}$ and not the reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$, which is commutative with zero divisors.

## Linear Blend Skinning

**Definition.** Let a vertex $p\in\mathbb{R}^3$ be influenced by the bone poses $q_1,\dots,q_k$ with the weights $w_1,\dots,w_k\ge0$, $\sum_i w_i=1$. Write each pose as the map $p\mapsto R_i p+t_i$. The **linear blend skinning** image of the vertex is

$$
p_{\mathrm{LBS}} = \sum_{i=1}^{k} w_i\,(R_i p + t_i) .
$$

**Proposition (the collapse).** No assumption on the poses makes the linear blend a rigid motion: $\sum_i w_i R_i$ is an average of orthogonal matrices, and it is orthogonal exactly when the average has rank one or the rotations coincide. For two rotations $R_1,R_2$ about the same axis by the angles $0$ and $\theta$, and a point at the unit distance from the axis,

$$
p_{\mathrm{LBS}} = \tfrac12\bigl(p + R_\theta p\bigr),\qquad \lVert p_{\mathrm{LBS}}\rVert = \cos\frac{\theta}{2},
$$

so the radius of the vertex is compressed by $\cos(\theta/2)$ and vanishes at $\theta=\pi$.

*Proof.* With $p=(1,0,0)$ and $R_\theta$ the planar rotation, $\tfrac12((1,0)+( \cos\theta,\sin\theta)) = \bigl((1+\cos\theta)/2,\;\sin\theta/2\bigr)$, whose Euclidean norm is $\sqrt{(1+\cos\theta)^2/4+\sin^2\theta/4} = \sqrt{(2+2\cos\theta)/4} = \cos(\theta/2)$ for $0\le\theta\le\pi$. At $\theta=\pi$ the two images are $p$ and $-p$ and their average is the axis point.

## Dual-Quaternion Skinning

### The Blend and Its Renormalization

**Definition.** Write the bone poses as the unit dual quaternions $q_i=r_i+\varepsilon d_i$ (the definition of *Dual Quaternions in Robot Kinematics and Control*: $r_i$ the rotation quaternion, $d_i=\tfrac12 t_i r_i$ the dual part). The **dual-quaternion skinning** of the vertex is

$$
q = \sum_{i=1}^{k} w_i q_i \quad\text{in }\mathbb{C}_{\mathrm{dln}}\mathbb{H},\qquad q_{\mathrm{norm}} = \frac{q}{\sqrt{\langle q\rangle}},\qquad p_{\mathrm{DQS}} = q_{\mathrm{norm}}\,P\,q_{\mathrm{norm}}^\dagger ,
$$

with $P=1+\varepsilon p$ and the square root in the dual numbers: for $a>0$ and $\varepsilon^2=0$, $\sqrt{a+\varepsilon b} = \sqrt a + \varepsilon\,b/(2\sqrt a)$.

**Theorem (the renormalized blend is a rigid motion).** Let $q_i=r_i+\varepsilon d_i$ be unit dual quaternions and $w_i\ge0$ with $\sum_i w_i=1$. Write $r=\sum_i w_i r_i$ and $d=\sum_i w_i d_i$; let $a=\langle r\rangle>0$ and $b=2B(r,d)$, so that the norm in the dual numbers is $\langle q\rangle = a + \varepsilon b$. Then

$$
q_{\mathrm{norm}} = \frac{q}{\sqrt{\langle q\rangle}} = \frac{r}{\sqrt a} + \varepsilon\Bigl(\frac{d}{\sqrt a}-\frac{r\,B(r,d)}{a^{3/2}}\Bigr)
$$

is a unit dual quaternion, $\langle r_{\mathrm{norm}}\rangle=1$ and $B(r_{\mathrm{norm}},d_{\mathrm{norm}})=0$; it exists whenever $\langle r\rangle>0$, and the failure $\langle r\rangle=0$ is the zero divisor at which $r$ cannot be normalized.

*Proof.* Divide $q = r+\varepsilon d$ by $\sqrt a + \varepsilon b/(2\sqrt a)$: the rotation part is $r/\sqrt a$ with norm one, and the dual part is $d/\sqrt a - r b/(2 a^{3/2}) = d/\sqrt a - r B(r,d)/a^{3/2}$. Then $B(r/\sqrt a,\; d/\sqrt a - r B(r,d)/a^{3/2}) = B(r,d)/a - \langle r\rangle B(r,d)/a^2 = 0$ because $\langle r\rangle = a$. The norm of $q$ in the dual numbers is positive in its real part exactly when $r\neq0$; the element with $r=0$ is a zero divisor of $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and has no inverse.

### The Sign Alignment

**Proposition (the double cover).** Since $q_i$ and $-q_i$ represent the same pose, the sum $\sum_i w_i q_i$ depends on the chosen representatives; the **hemisphere alignment** chooses the signs so that $q_i\cdot q_j\ge0$ pairwise (orients all the quaternions in a common hemisphere of $S^3$), after which the sum has the maximum possible norm and the blend is continuous in the weights.

*Proof.* For two unit quaternions, $\lVert q_1+q_2\rVert^2 = 2+2q_1\cdot q_2$ and $\lVert q_1-q_2\rVert^2 = 2-2q_1\cdot q_2$: the choice of sign that makes the dot product non-negative maximizes the norm of the sum; for a pair with $q_1\cdot q_2=-1$ the poses are the same point of $SO(3)$ and the two representatives are opposite, which is the ambiguity at angle $\pi$ that no blend can resolve without a reference.

### The Two-Bone Geometry

**Proposition.** For two pure rotations about the same axis, $q_1=1$ and $q_2=\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\,\vec e_z$, and the weight $w$ on the second:

$$
q = (1-w) + w\Bigl(\cos\frac{\theta}{2}+\sin\frac{\theta}{2}\vec e_z\Bigr),\qquad
q_{\mathrm{norm}} = \cos\frac{\theta_{\mathrm{bl}}}{2}+\sin\frac{\theta_{\mathrm{bl}}}{2}\,\vec e_z ,
$$
with $\tan\frac{\theta_{\mathrm{bl}}}{2} = \dfrac{w\sin(\theta/2)}{1-w+w\cos(\theta/2)}$. In particular the blend is a rotation about the same axis of the angle

$$
\theta_{\mathrm{bl}} = 2\operatorname{atan2}\bigl(w\sin\tfrac{\theta}{2},\; 1-w+w\cos\tfrac{\theta}{2}\bigr),
$$

which equals $\theta/2$ for $w=\tfrac12$ and the full $\theta$ for $w=1$; the radius of every vertex is preserved, $\lVert p_{\mathrm{DQS}}\rVert=1$.

*Proof.* The blended quaternion has the real part $1-w+w\cos(\theta/2)$ and the $\vec e_z$ part $w\sin(\theta/2)$; the normalization divides both by the same positive number, so their ratio is the tangent of $\theta_{\mathrm{bl}}/2$. The action of a unit quaternion preserves the norm of the pure quaternion $p$.

## The Worked Example

Take a vertex at $p=(1,0,0)$, two bones both pivoting about the $z$ axis at the origin, the first at the identity and the second at the rotation by $\theta$ about $z$, with the weights $w_1=w_2=\tfrac12$.

| $\theta$ | $p_{\mathrm{LBS}}$ | $\lVert p_{\mathrm{LBS}}\rVert$ | $p_{\mathrm{DQS}}$ | $\lVert p_{\mathrm{DQS}}\rVert$ | rotation of the blend |
|---|---|---|---|---|---|
| $90^\circ$ | $(0.5,\;0.5,\;0)$ | $0.7071067811865476$ | $(0.7071067811865475,\;0.7071067811865475,\;0)$ | $1.0$ | $45^\circ$ |
| $180^\circ$ | $(0,\;6.1\times10^{-17},\;0)$ | $6.1\times10^{-17}$ | $(0,\;1.0,\;0)$ | $1.0$ | $90^\circ$ |

At $\theta=90^\circ$ the linear blend has shrunk the vertex to $1/\sqrt2$ of its radius and the dual-quaternion blend has rotated it by $45^\circ$ at unit radius; at $\theta=180^\circ$ the linear blend has collapsed the vertex onto the axis (radius $6.1\times10^{-17}$, the floating-point zero) while the dual-quaternion blend has rotated it by $90^\circ$ to $(0,1,0)$ at unit radius.

For the weight $w=0.25$ on the second bone at $\theta=90^\circ$, the linear blend gives $(0.75,0.25,0)$ with radius $0.7905694150420949$, while the dual-quaternion blend gives $(0.9297883010624304,\;0.36809470956187273,\;0)$ with radius $1.0$; at $w=0.75$ the values are the mirror images, $(0.25,0.75,0)$ with the same radius and $(0.3680947095618729,\;0.9297883010624302,\;0)$ at unit radius. The angle of the dual-quaternion blend at $w=0.25$ is $2\operatorname{atan2}(0.25\sin45^\circ,\,0.75+0.25\cos45^\circ) = 21.6^\circ$ against the linear blend's angle $18.4^\circ$: **the two blends differ in the path, not only in the radius**.

## Motion Blending

**Proposition (the blend of two poses with translation).** For $q_i=r_i+\varepsilon d_i$ and the weights $w_i$, the blended dual quaternion has the dual part $\sum w_i d_i$; the normalization subtracts the component of $d$ along $r$ (the proposition above), so the blend of two translated poses has the translation of the blend linear in the weights, corrected by the rotation. For the two poses $q_1=1$ and $q_2$ a screw of angle $\theta$ and pitch $h$, the blend is a screw of the angle $\theta_{\mathrm{bl}}$ above and the pitch $h\theta_{\mathrm{bl}}/\theta$ to first order in the displacement; the exponential blend $\exp(s\log q_r)q_1$ is the exact geodesic and differs from the normalized linear blend at second order.

**Remark (the cost of the exact geodesic).** The normalized linear blend is one addition per bone and one renormalization per vertex; the exponential blend requires a logarithm and an exponential per sample, and it is the rigid-motion geodesic of *Dual Quaternions in Robot Kinematics and Control*. In a real-time skinning shader the normalized blend is the practical choice; the geodesic is used where the interpolation must be exact, as in the path planning of the tool.

## The Arithmetic Against the Matrix Baseline

The baseline is the linear blend of $3\times3$ rotations plus translation, one rigid motion per bone. Counts are real multiplications and additions per bone and per vertex; $k$ is the number of bones influencing the vertex.

| operation | linear blend skinning | dual-quaternion skinning |
|---|---|---|
| per bone, transform of the vertex | $9$ mults, $9$ adds ($R_ip+t_i$) | $32$ mults, $22$ adds ($q_iPq_i^\dagger$), or a matrix conversion once per bone |
| accumulation | $3$ mults per bone | $8$ mults per bone (the eight components) |
| renormalization | none | $\langle r\rangle$: $4$ mults; dual-number square root: $1$ division; $10$ mults |
| result | not rigid | rigid whenever $\langle r\rangle>0$ |

The dual-quaternion route costs about $40$ multiplications per bone plus about $14$ per vertex for the renormalization, against about $12$ per bone for the matrix route, and the matrix route is the cheaper. **The dual-quaternion blend is not cheaper; it is the blend that stays on the group.** The sign alignment costs one dot product per bone pair and the zero-divisor check one comparison of $\langle r\rangle$ with zero.

## The Zero-Divisor Guard

The dual quaternion algebra has the zero divisors with $r=0$; the blend $q=\sum w_i q_i$ can have $\langle r\rangle = 0$ only when the rotation parts cancel exactly, which the hemisphere alignment prevents for a pair of poses with $q_1\cdot q_2>-1$ and the weights bounded. The renormalization test is $\langle r\rangle>0$ before the square root; the element with $\langle r\rangle=0$ is not a pose and has no inverse, and the blending routine returns the identity or the reference pose rather than dividing by zero.

## Verification

The numbers of the worked example were recomputed in floating point: the linear blend at $\theta=90^\circ$ gave $(0.5000000000000001,0.5,0)$ with radius $0.7071067811865476$ and the dual-quaternion blend gave $(0.7071067811865475,0.7071067811865475,0)$ with radius $0.9999999999999999$; at $\theta=180^\circ$ the linear blend gave $(0.0,6.123233995736766\times10^{-17},0)$ with radius $6.123233995736766\times10^{-17}$ and the dual-quaternion blend gave $(0.0,0.9999999999999998,0)$ with radius $0.9999999999999998$, the normalized quaternion being $(0.7071067811865475,0.0,0.0,0.7071067811865475)$; at $w=0.25$ and $\theta=90^\circ$ the linear blend radius was $0.7905694150420949$ and the dual-quaternion radius $1.0$. The normalized quaternion at $\theta=90^\circ$, $w=\tfrac12$ was $(0.9238795325112867,0,0,0.3826834323650897)$, the rotation by $45^\circ$.

## Summary

A skeletal mesh is a set of bone poses in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ and per-vertex weights. Linear blend skinning averages the matrices and is not rigid: for two rotations about one axis by $0$ and $\theta$ it compresses the radius by $\cos(\theta/2)$ and collapses it at $\theta=\pi$ ($6.1\times10^{-17}$ at $p=(1,0,0)$, weights $\tfrac12$). Dual-quaternion skinning averages the unit dual quaternions, normalizes by $\sqrt{\langle q\rangle}=\sqrt a+\varepsilon b/(2\sqrt a)$ with $a=\langle r\rangle>0$, and acts by $P\mapstoq_{\mathrm{norm}}Pq_{\mathrm{norm}}^\dagger$; the result is a unit dual quaternion and the vertex stays at unit radius, at the rotation $\theta_{\mathrm{bl}}=2\operatorname{atan2}(w\sin\frac{\theta}{2},1-w+w\cos\frac{\theta}{2})$, which is $\theta/2$ at equal weights. The hemisphere alignment of the double cover and the test $a>0$ are the two guards; the dual-quaternion route costs about $40$ multiplications per bone plus $14$ per vertex against $12$ per bone for the matrix route and is not cheaper: it is the blend that stays on the rigid-motion group.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q_i=r_i+\varepsilon d_i$ | The unit dual quaternion of the $i$-th bone pose |
| $w_i$ | The skinning weight of the $i$-th bone, $\sum_i w_i=1$ |
| $q=\sum_i w_iq_i$ | The blended dual quaternion |
| $\langle q\rangle=a+\varepsilon b$ | The dual-number norm, $a=\langle r\rangle$, $b=2B(r,d)$ |
| $q_{\mathrm{norm}}$ | The renormalized unit dual quaternion |
| $P=1+\varepsilon p$ | The point representative |
| $\theta_{\mathrm{bl}}$ | The rotation angle of the two-bone blend |

## Further Reading

- L. Kavan, S. Collins, J. Žára and C. O'Sullivan, "Skinning with dual quaternions", *Proceedings of the 2007 Symposium on Interactive 3D Graphics and Games* (I3D 2007) 39–46. The dual-quaternion skinning and the collapse of the linear blend.
- L. Kavan, S. Collins, C. O'Sullivan and J. Žára, "Dual quaternions for rigid transformation blending", Technical Report TCD-CS-2006-46, Trinity College Dublin, 2006. The blending and the normalization.
- J. M. P. van Waveren, "Dual quaternion transformations", in *Game Programming Gems 7*, Charles River Media, 2008. The shader implementation and the sign alignment.
- J. M. Selig, *Geometric Fundamentals of Robotics*, 2nd ed., Springer, 2005. The unit dual quaternions and the screw motion.
- B. Kenwright, "Dual-quaternion surfaces and curves", arXiv:1802.05423 (2018). The blended surfaces and the antipodal problem.
- F. Thomas, "Approaching dual quaternions from matrix algebra", *IEEE Transactions on Robotics* **30** (2014) 1037–1048. The dual quaternion blend from the matrix side.
