# __Spin-Velocity Locking on the N-Regular Non-Radial Stratum (simplified)__

----> <a href="../articles_physics/spin-velocity-locking-on-the-n-regular-non-radial-stratum.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** On the Non-Radial stratum ($B^{2}=0$ with $N\neq0$) the fluid's speed is a function of its spin angle and nothing else — $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\varepsilon=\pm1$, so a field that fixes its spin angle has no freedom left in its rapidity — and the lock is not a choice but the condition that the element be Non-Radial ($B^2=0$), its sharpest consequence being that the fully helical state sits at a Lorentz factor of exactly three.

**The potency name.** The stratum is the **scaled unipotent** class, on its scalar face and on its Jordan face alike.

## The Load-Bearing Ideas

### 1. The stratum: two conditions on eight parameters, hence six dimensions

The stratum is the set of elements that are invertible and Non-Radial: $\Sigma_{10}$ is the set with $N\neq0$ and $B^{2}=0$ (the norm does not vanish, the two eigenvalues coincide). The conditions are independent: since $N=Q_t^{2}+B^{2}$, a vanishing $B^{2}$ with non-vanishing $N$ requires a non-vanishing $Q_t$ — the element is invertible whose vector part is nilpotent — while $N=0$ with $B^{2}=0$ is the origin, the doubly N-null stratum, a different object. The two real conditions are $\kappa=\vec u_{\mathrm{b}}\cdot\vec u_{\mathrm r}=0$ (axes orthogonal: one equation on the pair of unit vectors) and the locking identity (one equation on the two angles).

| parameter | generic element | on $\Sigma_{10}$ |
|---|---|---|
| scale $\varrho$ | free | free |
| phase $\theta_{\mathrm{pha}}$ | free | free |
| rapidity $\theta_{\mathrm{rap}}$ | free | a function of $\theta_{\mathrm{rot}}$ |
| boost axis $\vec u_{\mathrm{b}}$ | free unit vector | free unit vector |
| rotor angle $\theta_{\mathrm{rot}}$ | free | the independent one |
| rotor axis $\vec u_{\mathrm r}$ | free unit vector | orthogonal to $\vec u_{\mathrm{b}}$ |
| total | $8$ | $6$ |

Six real parameters, of which scale and phase use no motion, leave four for the motion: one angle, one direction, and the two components of the transverse rotor axis that orthogonality leaves.

### 2. The lemma and the theorem

With $c_b=\cosh\frac{\theta_{\mathrm{rap}}}{2}$, $s_b=\sinh\frac{\theta_{\mathrm{rap}}}{2}$, $c_a=\cos\frac{\theta_{\mathrm{rot}}}{2}$, $s_a=\sin\frac{\theta_{\mathrm{rot}}}{2}$:

$$
\frac{B^{2}}{\varrho^{2}e^{2i\theta_{\mathrm{pha}}}}=1-\lvert\varepsilon\rvert^{2}+2i\kappa c_bc_as_bs_a,\qquad \lvert\varepsilon\rvert^{2}=c_b^{2}c_a^{2}+\kappa^{2}s_b^{2}s_a^{2},
$$

obtained by multiplying the units out: with $\vec u_{\mathrm{b}}=\vec u$, $\vec u_{\mathrm r}=\vec v$, $\vec w=\vec u\times\vec v$,

$$
\tilde U_{\Psi,\mathrm{b}}\tilde u_{\mathrm r}=\bigl(c_bc_a-i\kappa s_bs_a\bigr)e_t+c_bs_a\vec v+is_bc_a\vec u+is_bs_a\vec w,
$$

so the vector part is $\vec Q=c_bs_a\vec v+is_bc_a\vec u+is_bs_a\vec w$ and $\vec Q\cdot\vec Q=c_b^{2}s_a^{2}-s_b^{2}c_a^{2}-s_b^{2}s_a^{2}\lvert\vec u\times\vec v\rvert^{2}+2i\kappa c_bs_as_bc_a$ with $\lvert\vec u\times\vec v\rvert^{2}=1-\kappa^{2}$. Checked on six random configurations with $\vec u_{\mathrm{b}}=\vec e_x$: two of them $0.004741+0.137403i$ at $(\theta_{\mathrm{rap}},\theta_{\mathrm{rot}},\kappa)=(0.971,0.935,0.302)$ and $0.992595+0.005292i$ at $(0.217,3.322,-0.269)$.

$B^{2}=0$ needs both parts to vanish. The imaginary part $2\kappa c_bc_as_bs_a$ vanishes (with $c_b>0$ always) exactly when $\kappa=0$, $s_a=0$ or $s_b=0$. In the first case the real part is $1-c_b^{2}c_a^{2}$, so $B^{2}=0$ is the identity $c_b^{2}c_a^{2}=1$; in the second ($\theta_{\mathrm{rot}}=0$ or $\pi$) the real part is $1-c_b^{2}=-s_b^{2}$, vanishing only at $\theta_{\mathrm{rap}}=0$; in the third ($\theta_{\mathrm{rap}}=0$) it is $1-c_a^{2}=s_a^{2}$, vanishing only at $\theta_{\mathrm{rot}}=0$ — and both of those are the scalar line, one point of the first case. So off the scalar line the imaginary part forces $\kappa=0$ and then the real part the identity:

$$
\text{Theorem. }\tilde\Xi\in\Sigma_{10}\iff\kappa=0\text{ and }c_b^{2}c_a^{2}=1.
$$

The stratum has no anti-Hermitian configurations: a Non-Radial unit cannot have two frames whose axes are at any angle but a right angle. That is what makes the stratum a two-parameter rather than a four-parameter family.

The identity's two branches: since $c_b\ge1$ and $\lvert c_a\rvert\le1$, $\lvert c_a\rvert$ is exactly $1/c_b$, so the spin angle and rapidity are tied monotonically on each sheet — $c_a>0$ on $\theta_{\mathrm{rot}}\in[0,\pi)$, $c_a<0$ on $(\pi,2\pi]$ — the two signs of $\varepsilon$, not related by any symmetry of the algebra, covering different halves of the spin angle and giving the same speed.

### 3. The kinematics: speed is a function of the spin angle

From $c_bc_a=\pm1$: $c_b=1/\lvert c_a\rvert$ and $\cosh\theta_{\mathrm{rap}}=2c_b^{2}-1$, so

$$
\gamma=2\sec^{2}\frac{\theta_{\mathrm{rot}}}{2}-1,\qquad v=\tanh\theta_{\mathrm{rap}},\qquad \beta=\sqrt{1-\frac{1}{\gamma^{2}}}.
$$

| $\theta_{\mathrm{rot}}$ | $\cos\frac{\theta_{\mathrm{rot}}}{2}$ | $\theta_{\mathrm{rap}}$ | $\gamma$ | $v$ |
|---|---|---|---|---|
| $0$ | $1$ | $0$ | $1$ | $0$ |
| $\pi/2$ | $0.707107$ | $1.76275$ | $3$ | $0.942809$ |
| $2\pi/3$ | $0.5$ | $2.63392$ | $7$ | $0.989743$ |
| $5\pi/6$ | $0.258819$ | $4.05518$ | $28.8564$ | $0.999399$ |
| $\pi$ | $0$ | $\infty$ | $\infty$ | $1$ |

The numbers are exact where they look exact: the factors $1$, $3$, $7$ are $2\sec^{2}-1$ at cosines $1$, $2^{-1/2}$, $1/2$, and the speeds are $0$, $2\sqrt{2}/3$, $10\sqrt{2}/7$. Checked against the word: at $\theta_{\mathrm{rot}}=\pi/2$ the computed $B^{2}$ is $4.4\times10^{-16}$ with $\varepsilon=1.000000$, and at $2\pi/3$ they are $2.2\times10^{-16}$ and $1.000000$ — the identity holds to machine zero. Speed rises with the spin's rotation angle, from rest at zero to the speed of light at the half turn, without bound in the rapidity: a stratum field cannot be fast and slowly spinning.

### 4. Helicity: maximum at $\gamma=3$, not at the speed of light

Take $\vec e_z\perp\vec u_{\mathrm r}$, so $\vec u_s=\cos\theta_{\mathrm{rot}}\vec e_z+\sin\theta_{\mathrm{rot}}\vec u_{\mathrm r}\times\vec e_z$, and in the configuration where $\vec u_{\mathrm r}\times\vec e_z=\vec u_{\mathrm{b}}$:

$$
\frac{\vec u_s\cdot\vec v}{\lvert\vec v\rvert}=\sin\theta_{\mathrm{rot}},\qquad \lvert\vec u_{s,\perp}\rvert=\lvert\cos\theta_{\mathrm{rot}}\rvert.
$$

Checked on three stratum elements: at $\theta_{\mathrm{rot}}=0.5$ the spin is $(0.4794,0,0.8776)$ with $\vec u_s\cdot\vec u_{\mathrm{rap}}=+0.479426$; at $\pi/2$ it is $(1,0,0)$ with $+1.000000$; at $2.0$ it is $(0.9093,0,-0.4161)$ with $+0.909297$ — $\sin\theta_{\mathrm{rot}}$ in each case. So the fully helical state is at $\gamma=3$, not at the speed of light: at $\theta_{\mathrm{rot}}=\pi/2$ the spin is entirely along the motion and the speed is $0.9428$ — on this stratum the maximum helicity is attained at a definite subluminal speed, because higher speeds belong to larger spin angles whose spin turns back out of alignment. Without $\vec e_z\perp\vec u_{\mathrm r}$ the helicity is $\cos\theta_{\mathrm{rot}}(\vec e_z\cdot\vec u_{\mathrm{rap}})+\sin\theta_{\mathrm{rot}}((\vec u_{\mathrm r}\times\vec e_z)\cdot\vec u_{\mathrm{rap}})$, weighted by the frame's orientation, so the maximum is not at $\pi/2$; the lock on the speed is unaffected because it does not involve the declared axis.

### 5. The antipode: a divergence in the chart, not a massless element

At $\theta_{\mathrm{rot}}=\pi$ the second factor is zero while the first is at least one, so no rapidity satisfies the identity. The failure is a divergence and not a jump: as the spin angle approaches $\pi$ the rapidity grows without bound and the velocity tends to $1$; checked directly on $B^{2}$, at $\theta_{\mathrm{rot}}=\pi$ with orthogonal axes the value is $+1$ at $\theta_{\mathrm{rap}}=2$, $+1$ at $8$ and $+1$ at $20$ — the element moves further from the stratum as the rapidity grows, $B^{2}$ staying at $1-c_b^{2}c_a^{2}=1$ as the theorem predicts. The limit is null in the motion and not in the element: the norm is $\varrho^{2}e^{2i\theta_{\mathrm{pha}}}$ at every rapidity, so it is the *velocity* that becomes null, not the field — the stratum's far end is a massless limit of the motion at a fixed element, not a massless element. What sits there is a transverse spin at the speed of light: at $\theta_{\mathrm{rot}}=\pi$ the spin is $-\vec e_z$, orthogonal to the motion, with helicity zero. A standard massless particle has helicity $\pm1$, so the stratum's far end is not the standard massless state; it is the chart's degeneracy.

### 6. What the locking does not give

Not the Frenkel condition. The lock says nothing about the spin's transversality to the flow, and on this stratum the spin is generally not transverse. The corpus's Frenkel condition is about the spin tensor, $\sum_{\jmath}S_{\imath\jmath}v_{\Phi,\jmath}=0$, and it is automatic for a spin carried by a real vector: it constrains the tensor, not the vector. A different condition — that the spin vector be orthogonal to the four-velocity — is sometimes given the same name and is not the corpus's; under it the stratum would be almost empty, since at $\theta_{\mathrm{rot}}=\pi/2$ the spin is parallel to the velocity, so it would exclude every element except $\theta_{\mathrm{rot}}=0$ and $\pi$. The stratum's existence depends on which condition is meant.

Not the connection. The lock fixes the values of rapidity and spin angle and leaves their gradients free. The four brackets of the polar derivative are still four, constrained jointly and not closed; on the stratum they collapse by one, since

$$
\frac{\partial\theta_{\mathrm{rap}}}{\partial R_{\imath}}=\pm\sec\frac{\theta_{\mathrm{rot}}}{2}\frac{\partial\theta_{\mathrm{rot}}}{\partial R_{\imath}},
$$

with the branch's sign, so the velocity's transport is tied to the spin's — but the spin's transport equation is still missing. The lock is a constraint on the state and not a dynamics: it reduces the number of independent fields and does not close the system.

## What the Article Does Not Claim

- It does not claim the stratum is realised by any solution of the Dirac equation: it describes the stratum and leaves the dynamics aside.
- It does not claim the lock extends off the stratum, nor that it follows from the field equation: it is a consequence of the algebraic condition $B^{2}=0$.
- It does not claim the fully helical speed of $0.9428$ is a prediction: no solution is known to lie on the stratum.
- It does not claim the antipode's null velocity is a massless particle.
- It does not claim to impose the Frenkel condition or to supply the spin's transport.

**The reading.** The probability fluid (as well as the pilot wave) is a reading — an optional approach, and there is nothing wrong with an optional approach. The locking is anatomy of the word; the reading neither needs it nor changes it. See [The Relativistic Quantum Space as a Fluid](../articles_physics/the-relativistic-quantum-space-as-a-fluid.html), §*The Probability Fluid and the Pilot Wave*.

## Five-Sentence Summary

1. The stratum needs $N\neq0$ and $B^{2}=0$, which is two real conditions on eight parameters, giving six dimensions and, after scale and phase, one internal angle plus a direction and a transverse axis.
2. The lemma splits $B^{2}$ into $1-\lvert\varepsilon\rvert^{2}$ plus an imaginary orientation term, and the theorem makes the stratum exactly the orthogonal locus with $c_b^{2}c_a^{2}=1$.
3. Eliminating the rapidity gives $\gamma=2\sec^{2}(\theta_{\mathrm{rot}}/2)-1$, so speed, Lorentz factor and helicity are functions of the spin angle, monotone from rest to the speed of light.
4. The fully helical state sits at $\theta_{\mathrm{rot}}=\pi/2$, $\gamma=3$, $v=0.9428$, the article's sharpest physical statement.
5. At the antipode the rapidity diverges while the element stays invertible, and the lock supplies neither the Frenkel condition nor the spin's transport.

## One-Sentence Version

In biquaternion form Non-Radiality ties the rapidity to the spin angle by $\cosh(\theta_{\mathrm{rap}}/2)\cos(\theta_{\mathrm{rot}}/2)=\pm1$, so a stratum field's speed, Lorentz factor and helicity are all functions of its spin angle, maximal helicity occurring at $\gamma=3$.

## What This Simplification Omits

- The introduction's framing, the proof's full case list (condensed here), and the summary, notation and further reading.

Kept: the stratum definition with the $N=Q_t^{2}+B^{2}$ argument; the eight-to-six parameter table; the lemma with its expansion and both verification samples; the theorem with its three cases; the branch structure; the kinematics display and table with exact fractions; the machine-zero checks; the helicity formula with three checks; the antipode's three $B^{2}=+1$ values and the massless-element distinction; and both "does not give" items.
