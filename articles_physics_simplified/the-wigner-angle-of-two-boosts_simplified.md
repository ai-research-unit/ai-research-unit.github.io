# __The Wigner Angle of Two Boosts: Closed Form, Axis and Composition (simplified)__

----> <a href="../articles_physics/the-wigner-angle-of-two-boosts.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** Two frame changes compose to a frame change and a rotation of one angle, and it is that angle which makes the addition of velocities non-associative — the defect is exactly a rotation of the last velocity by the gyration $\operatorname{gyr}[\vec u,\vec v]$, an orthogonal matrix of determinant one about $\pm\vec u\times\vec v$, whose angle obeys one closed form and whose laws are the gyrogroup laws.

## The Load-Bearing Ideas

### 1. The failure of associativity is a rotation, not an error

Three frame changes can be grouped in two ways, and the two groupings disagree: the first applies $\vec w$ first, then $\vec v$, then $\vec u$; the second applies $\vec w$ last — different sequences of frame changes, so there is no reason for one number, and there is none. The disagreement is not a numerical accident and it is not a rotation of the result: for $\vec u=0.6\vec e_x$, $\vec v=0.6\vec e_y$, $\vec w=0.5\vec e_x$ the two groupings give $(0.792120,0.436773,0)$ and $(0.806452,0.387097,0)$, moduli $0.904558$ and $0.894544$, directions differing by $3.231224^\circ$; for $\vec w=0.3(\vec e_x+\vec e_y+\vec e_z)$ they differ by $2.849898^\circ$ — and a rotation preserves the modulus, so no rotation relates them.

The defect is in the third argument, and the law states where. Reassociating requires one operation and no approximation: rotate the last velocity by the gyration of the first two,

$$
\vec u\oplus(\vec v\oplus\vec w)=(\vec u\oplus\vec v)\oplus\operatorname{gyr}[\vec u,\vec v]\,\vec w,
$$

which holds exactly — deviation $4.4\times10^{-16}$ on a hundred random triples with moduli below $0.91$. The inverse spelling $(\vec u\oplus\vec v)\oplus\vec w=\vec u\oplus(\vec v\oplus\operatorname{gyr}[\vec u,\vec v]^{-1}\vec w)$ is the same identity read backwards, the inverse appearing because the reassociation runs the other way: one law, two spellings. And the identity is about the map and not the triple — the same matrix works for every $\vec w$, the rotation reconciling the two groupings not changing as the third velocity varies, residual $1.4\times10^{-15}$ on a hundred random values; that is what separates a gyration from a general path holonomy. The defect vanishes on the axis: for $\vec w=0.5\vec e_z$ both groupings give $(0.6,0.48,0.32)$ identically, because the gyration is a rotation about $\vec u\times\vec v=\vec e_z$ and fixes it — a check on the axis, not a coincidence.

### 2. The gyration is the compact factor of the product

$$
\tilde U_{\vec u}\,\tilde U_{\vec v}=\tilde U_{\vec u\oplus\vec v}\,\tilde U_{\mathrm{gyr}},\qquad \tilde U_{\mathrm{gyr}}=\cos\tfrac{\theta_{\mathrm{wgn}}}{2}e_t+\sin\tfrac{\theta_{\mathrm{wgn}}}{2}\vec u_{\mathrm r},
$$

with $\tilde U_{\vec u}$ the boost rotor of rapidity $\theta_{\mathrm{rap},1}=\operatorname{artanh}\lvert\vec u\rvert$ and $\tilde U_{\vec u\oplus\vec v}$ the rotor of the composed velocity — the Cartan decomposition applied to the pair, which determines $\tilde U_{\mathrm{gyr}}$ uniquely as the real unit quaternion the product contains. So the gyration is not an added convention: it is the part of the product the boost cannot account for, extracted by the polar split, and any convention for velocity addition agreeing with the group has the same product and hence the same gyration — the only freedom being the sign, fixed by the order of the two velocities.

As a matrix it acts on $\mathbb{R}^{3}$ by $\operatorname{gyr}[\vec u,\vec v]\vec h=\operatorname{Vec}(\tilde U_{\mathrm{gyr}}\vec h\tilde U_{\mathrm{gyr}}^{*})$, the congruence; on a real element the congruence and the adjoint differ by nothing, since $\tilde U_{\mathrm{gyr}}^{*}=\tilde U_{\mathrm{gyr}}^{-1}$ — which is why the material and informational readings can share one matrix.

The axis is normal to the plane of the two velocities: on fifty random pairs the eigenvector of eigenvalue one agrees with $\pm\vec u\times\vec v$ to $5.0\times10^{-15}$, and the determinant is one to $3.3\times10^{-16}$; the axis is defined up to sign by the geometry and fixed by the order — exchanging $\vec u$ and $\vec v$ inverts the gyration, to $2.1\times10^{-15}$.

### 3. The closed form

With $\theta_{\mathrm{rap},1},\theta_{\mathrm{rap},2}$ the rapidities of the two velocities and $\theta_{\mathrm{btw}}$ the angle between their directions,

$$
\tan\frac{\theta_{\mathrm{wgn}}}{2}=\frac{\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\sin\theta_{\mathrm{btw}}}{\cosh\frac{\theta_{\mathrm{rap},1}}{2}\cosh\frac{\theta_{\mathrm{rap},2}}{2}+\sinh\frac{\theta_{\mathrm{rap},1}}{2}\sinh\frac{\theta_{\mathrm{rap},2}}{2}\cos\theta_{\mathrm{btw}}},
$$

verified against the matrix arccosine on two hundred random pairs, worst deviation of the two sides $5.6\times10^{-14}$. At $\theta_{\mathrm{btw}}=\pi/2$ the right side is $\tanh^{2}(\theta_{\mathrm{rap}}/2)$, so $\theta_{\mathrm{wgn}}=2\arctan(\tanh^{2}\tfrac{\theta_{\mathrm{rap}}}{2})$. At $\lvert\vec u\rvert=\lvert\vec v\rvert=0.6$ the rapidity has $\tanh\theta_{\mathrm{rap}}=3/5$, hence $\tanh(\theta_{\mathrm{rap}}/2)=1/3$ and $\tan\tfrac{\theta_{\mathrm{wgn}}}{2}=1/9$: the gyration is the rational rotation of the $9$–$40$–$41$ triangle,

$$
\operatorname{gyr}[0.6\vec e_x,0.6\vec e_y]=\frac{1}{41}\begin{pmatrix}40 & 9 & 0\\ -9 & 40 & 0\\ 0 & 0 & 41\end{pmatrix},
$$

with $\cos\theta_{\mathrm{wgn}}=40/41$, $\sin\theta_{\mathrm{wgn}}=9/41$, an angle of $12.680383^\circ$.

At fixed speeds the angle depends on the angle between them and on nothing else; with both speeds at $0.6$:

| $\theta_{\mathrm{btw}}$ | $\theta_{\mathrm{wgn}}$ |
| --- | --- |
| $0$ | $0.000000^\circ$ |
| $30^\circ$ | $5.802418^\circ$ |
| $60^\circ$ | $10.417438^\circ$ |
| $90^\circ$ | $12.680383^\circ$ |
| $120^\circ$ | $11.635051^\circ$ |
| $180^\circ$ | $0.000000^\circ$ |

The angle vanishes at both ends and peaks near the right angle: parallel velocities gyrate by nothing, because the boosts commute, and antiparallel ones gyrate by nothing, because they compose along one axis. For equal speeds the maximum is $12.7589^\circ$, reached at $\theta_{\mathrm{btw}}=96.38^\circ$ and not at $90^\circ$ — the asymmetry is small and it is real.

At small speeds the angle is the area of the parallelogram: for $\lvert\vec u\rvert=\lvert\vec v\rvert=\epsilon$ at a right angle the ratio of $\theta_{\mathrm{wgn}}$ to $\lvert\vec u\times\vec v\rvert/2$ is $1.020479$ at $\epsilon=0.2$, $1.005029$ at $\epsilon=0.1$ and $1.001252$ at $\epsilon=0.05$, so the leading term is the cross product over two and the correction is quadratic: the Wigner angle is the curvature of velocity space seen at first order, and the closed form is the exact statement.

### 4. The gyrogroup laws

Gyroassociativity is the law above — the right side is the left with the third velocity rotated, the only compensation available, and the law also fixes what the defect is not: not a failure of the addition to be well defined, not a failure of the grouping to be lawful — both groupings are lawful, of different maps. Gyrocommutativity: two velocities compose to the same speed in either order but not the same direction, $\vec u\oplus\vec v=\operatorname{gyr}[\vec u,\vec v](\vec v\oplus\vec u)$, verified to $1.1\times10^{-16}$ on fifty pairs. The two loop properties $\operatorname{gyr}[\vec u,\vec v]=\operatorname{gyr}[\vec u\oplus\vec v,\vec v]$ and $\operatorname{gyr}[\vec u,\vec v]=\operatorname{gyr}[\vec u,\vec v\oplus\vec u]$, verified to $1.2\times10^{-14}$ and $8.8\times10^{-15}$: the gyration is not an independent datum attached to a pair but the same datum attached to a family of pairs. The inverse law $\operatorname{gyr}[\vec v,\vec u]=\operatorname{gyr}[\vec u,\vec v]^{-1}$ to $2.1\times10^{-15}$ — reversing the order reverses the angle and keeps the axis up to sign, which is what a rotation about a line does.

### 5. Relational, not absolute

The angle is frame-dependent and therefore relational: the pair $(0.6\vec e_x,0.6\vec e_y)$ reads $12.680383^\circ$, and after a boost of rapidity $0.8$ along $\vec e_x$ the transported pair reads $16.018431^\circ$. The angle is a function of a pair of frames and transforms as such, and a relational quantity is not a defect: the invariants of the group are the norm and the bracket, the angle is not one, and the article claims for it only what a relation can carry. The gyration is the price of forgetting that the group product is associative: it is the compact factor of an associative product, appearing in the addition law because the addition law records only the velocity, and the velocity is one coordinate of a Lorentz transformation that also carries a rotation — the defect is of the coordinate, not of the world, and it is measurable in the coordinate, Thomas precession being the measurement and the triangle's holonomy its finite form.

## What the Article Does Not Claim

- It does not give a dynamics: the gyration is kinematic, and Thomas precession requires an orbit and an acceleration, neither of which is supplied.
- It does not say the two readings (material and informational) are two physical effects — they are one matrix read through two families of observables, and counting them as two results double-counts.
- It does not claim a frame change is a channel: one factor of a product of two frame changes is, the other is not, with $2\operatorname{Sc}$ as the test.
- It does not prove the closed form; it verifies it independently at $5.6\times10^{-14}$ and uses it. What it proves is the reassociation identity and the channel status of the compact factor.
- It does not claim the angle is a fact independent of frame: $12.680383^\circ$ becomes $16.018431^\circ$ under a boost.

## Five-Sentence Summary

1. Two groupings of three frame changes disagree in modulus and direction, so the disagreement is not any rotation of the result, but the defect is exactly a rotation of the third velocity.
2. That rotation, the gyration, is the compact factor of the product of two boost rotors, an orthogonal matrix of determinant one about $\pm\vec u\times\vec v$, fixed by the pair alone.
3. Its angle obeys one closed form, verified to $5.6\times10^{-14}$, which at equal speeds $0.6$ and a right angle gives the $9$–$40$–$41$ rotation of $12.680383^\circ$ and at small speeds gives half the cross product.
4. The gyroassociative, gyrocommutative, loop and inverse laws hold to between $1.1\times10^{-16}$ and $1.2\times10^{-14}$, making the gyration a function of the pair rather than an independent datum.
5. The angle is relational — $12.680383^\circ$ in one frame, $16.018431^\circ$ after a boost of rapidity $0.8$ — and that is not a defect, since only the norm and the bracket are invariants.

## One-Sentence Version

Velocity addition fails to be associative by a single rotation of the third velocity — the gyration about $\pm\vec u\times\vec v$ with the closed-form angle — and that rotation is the compact factor of an associative group product, not an error.

## What This Simplification Omits

- The derivations in the §*Definition from the group*, the objection-and-answer passages in full, the pointers to the two companion readings, and the Summary of Notation and Further Reading.

Kept: both groupings and their order of application; the $0.6$/$0.5$ modulus-and-angle numbers for both third velocities; the no-rotation argument from the modulus; the gyroassociative law in both spellings with $4.4\times10^{-16}$ and the hundred-triple sample; the map-not-triple residual $1.4\times10^{-15}$; the axis case with the identical triple and the fixing of $\vec e_z$; the product splitting with both rotors, the uniqueness and the not-a-convention statement; the sign freedom and the congruence/adjoint coincidence; the axis, determinant and inverse checks with $5.0\times10^{-15}$, $3.3\times10^{-16}$, $2.1\times10^{-15}$; the closed form with the whole fraction and the $5.6\times10^{-14}$ verification; the right-angle specialisation; the $0.6$/$3/5$/$1/3$/$1/9$ computation and the $9$–$40$–$41$ matrix with both cosine and sine; the six-row angle table; both vanishing cases; the $12.7589^\circ$ maximum at $96.38^\circ$; the three small-speed ratios with the area reading; the gyrocommutative, loop and inverse laws with all four tolerances; the frame-dependence pair of angles; the associative-product answer; and every item in "what is not claimed".
