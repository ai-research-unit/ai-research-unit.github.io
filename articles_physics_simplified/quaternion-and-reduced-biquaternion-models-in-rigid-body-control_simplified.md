# __Quaternion and Reduced-Biquaternion Models in Rigid-Body Control (simplified)__

----> <a href="../articles_physics/quaternion-and-reduced-biquaternion-models-in-rigid-body-control.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** With the error quaternion $\tilde q_e=\tilde q^* \tilde q_d=(e_0,e_v)$, the PD law $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ is Lyapunov for $V=\frac12\omega^{\mathsf T}J\omega+2k_p(1-e_0)$ with $\dot V=-k_d\lVert\omega\rVert^2$; the worked maneuver settles to $<0.1^\circ$ in $2.36$–$4.73\,\mathrm{s}$ with peak torque $k_p/2$; the reduced biquaternion algebra is commutative and cannot carry the attitude.

**Symbols:** $\tilde q,\tilde q_d$ attitude and desired attitude (body to inertial); $\tilde q_e=(e_0,e_v)=\tilde q^* \tilde q_d$ the error quaternion and its scalar and vector parts; $J=\operatorname{diag}(J_1,J_2,J_3)$ the body inertia; $\omega,\vec\digamma_{\mathrm{trq}}$ body rate and torque; $k_p,k_d$ the gains; $V$ the Lyapunov function.

## The Load-Bearing Ideas

### 1. The model

$J\dot\omega=\vec\digamma_{\mathrm{trq}}-\omega\times J\omega$ and $\dot \tilde q=\frac12\tilde q\vec\omega$. With $\tilde q_e=\tilde q^* \tilde q_d$: $\dot \tilde q_e=-\frac12\vec\omega \tilde q_e$, so $\dot e_0=+\frac12\omega\cdot e_v$.

### 2. The law and the Lyapunov proof

$V=\frac12\omega^{\mathsf T}J\omega+2k_p(1-e_0)$; $\dot V=\omega^{\mathsf T}\vec\digamma_{\mathrm{trq}}-k_p\omega\cdot e_v$; with $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ this is $\dot V=-k_d\lVert\omega\rVert^2\le0$, and the limit set is $\omega=0$, $e_v=0$ ($\tilde q=\pm \tilde q_d$, the same rotation). The reader must keep the convention $\tilde q_e=\tilde q^* \tilde q_d$: the sign of the law is tied to it.

### 3. The worked maneuver

$J=\operatorname{diag}(1,2,3)$, $\tilde q_d=(\cos30^\circ,0,0,\sin30^\circ)=(0.866025,0,0,0.5)$, $\tilde q_0=(1,0,0,0)$, $\omega_0=0$, Euler on $\omega$ at $0.001\,\mathrm{s}$, exact exponential boost on $\tilde q$, $20\,\mathrm{s}$:

| $k_p$ | $k_d$ | peak torque | settling $<0.1^\circ$ | error at $20\,\mathrm{s}$ |
|---|---|---|---|---|
| $2.0$ | $2.0$ | $1.000$ | $4.726\,\mathrm{s}$ | $0.0741^\circ$ |
| $4.0$ | $2.5$ | $2.000$ | $3.056\,\mathrm{s}$ | $0.0105^\circ$ |
| $6.0$ | $3.0$ | $3.000$ | $2.463\,\mathrm{s}$ | $0.0016^\circ$ |
| $8.0$ | $4.0$ | $4.000$ | $2.362\,\mathrm{s}$ | $9.4\times10^{-5}{}^\circ$ |

Peak torque $=k_p\sin30^\circ=k_p/2$; closed-loop frequency $\sqrt{k_p/J_3}$, damping ratio $k_d/(2\sqrt{k_pJ_3})$.

### 4. The reduced algebra and the guards

$\mathbb{B}_{\mathrm{red}}$ is commutative, its invertibles are abelian, it contains no $SU(2)$ or $SO(3)$: it cannot carry the attitude or the law. It carries the three-axis vector only, in the encoding $i$, $i\vec u_{\mathrm r}$, $-\vec u_{\mathrm r}$, with zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$. A unit quaternion is never a zero divisor in $\mathbb{H}$: no guard in the attitude update.

### 5. The arithmetic

Per step: one quaternion product for the error ($16$ real multiplications in four coordinates), the law (three products and three subtractions), the Euler cross product ($9$ multiplications) and the boost plus normalisation. A reduced three-channel product costs $6$ real multiplications (idempotent, Gauss).

## What the Article Does Not Claim

It does not claim the quaternion makes the inertia isotropic: the Euler cross term remains. It does not claim the torque limit is removed: the peak is $k_p e_v(0)=k_p/2$. It does not claim the reduced algebra is a rotation group. It does not claim a new law: the quaternion PD law on $SO(3)$ is Wen and Kreutz-Delgado's.

## Five-Sentence Summary

1. The dynamics is $J\dot\omega=\vec\digamma_{\mathrm{trq}}-\omega\times J\omega$ with $\dot \tilde q=\frac12\tilde q\vec\omega$ and the error $\tilde q_e=\tilde q^* \tilde q_d$.
2. With $V=\frac12\omega^{\mathsf T}J\omega+2k_p(1-e_0)$, the law $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ gives $\dot V=-k_d\lVert\omega\rVert^2\le0$ and convergence to $\tilde q=\pm \tilde q_d$.
3. For $J=\operatorname{diag}(1,2,3)$ and $60^\circ$ about $z$, peak torques are $1,2,3,4$ and settling times $4.726,3.056,2.463,2.362\,\mathrm{s}$, with errors at $20\,\mathrm{s}$ from $0.0741^\circ$ down to $9.4\times10^{-5}{}^\circ$.
4. The reduced algebra is commutative and cannot carry the attitude; its three-channel encoding has zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$.
5. One step is one quaternion product for the error plus the body dynamics.

## One-Sentence Version

The quaternion PD law $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ with $V=\frac12\omega^{\mathsf T}J\omega+2k_p(1-e_0)$ is Lyapunov, settles $60^\circ$ in $2.36$–$4.73\,\mathrm{s}$ with peak torque $k_p/2$, and the reduced algebra is too commutative to carry the attitude.

## What This Simplification Omits

- The proofs of the error kinematics and of the Lyapunov derivative; the notation table; the further reading; the comparison with the imaging, graphics and machining articles.

Kept: the claim; the symbols; the model; the table of gains with every number; the guard; the arithmetic.
