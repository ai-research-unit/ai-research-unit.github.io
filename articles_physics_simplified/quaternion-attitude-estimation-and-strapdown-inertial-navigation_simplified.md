# __Quaternion Attitude Estimation and Strapdown Inertial Navigation (simplified)__

----> <a href="../articles_physics/quaternion-attitude-estimation-and-strapdown-inertial-navigation.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** The attitude $\tilde q\in S^3$ obeys $\dot \tilde q=\frac12\tilde q\vec\omega$ and integrates exactly over a step by the exponential boost $(\cos\frac\theta2,\vec u_{\omega}\sin\frac\theta2)$; the complementary filter adds the accelerometer tilt correction $k_p(\vec u_m\times\vec u_{\tilde q})$ and its integral term; the bias is traded against the accelerometer noise at $\Delta t\,b/\alpha$; the reduced biquaternion algebra cannot carry a rotation because it is commutative.

**Symbols:** $\tilde q=(q_0,q_1,q_2,q_3)$ the attitude quaternion (body to navigation); $\omega$, $\omega_c$ the body rate and the corrected rate; $\vec u_m$, $\vec u_{\tilde q}$ the measured and integrated gravity directions in body coordinates; $k_p,k_i,\vec b_{\mathrm{bias}}$ the gains and basis estimate; $\alpha$ the scalar gain per sample; $\theta$ the tilt; $b$ the gyroscope bias; $\sigma$ the accelerometer noise; $N$ the angle random walk; $\Delta t$ the step.

## The Load-Bearing Ideas

### 1. The kinematics and the exact step

$\dot \tilde q=\frac12\tilde q\vec\omega$, and over a step with constant $\omega$, $\tilde q_{k+1}=\tilde q_k(\cos\frac\theta2,\vec u_{\omega}\sin\frac\theta2)$ with $\theta=\lVert\omega\rVert\Delta t$; the norm is preserved. At $\omega=(0,0,0.1)$, $\Delta t=0.01$, $1000$ steps: angle $57.29578^\circ$ (true $1$ rad), $\tilde q=(0.877583,0,0,0.479426)$; the first-order update plus normalisation agrees to the displayed digit and differs at $O(\theta^3)$. The coning correction $\frac{\Delta t}{12}(\alpha_k\times\beta_k)$ is the non-commutativity term and is absent in a complex carrier.

### 2. The complementary filter

$\omega_c=\omega_{\mathrm{gyro}}+k_p(\vec u_m\times\vec u_{\tilde q})+\vec b_{\mathrm{bias}}$, $\dot{\vec b_{\mathrm{bias}}}=-k_i(\vec u_m\times\vec u_{\tilde q})$; the feedback corrects the two tilts, yaw is unobservable from an accelerometer. Scalar recursion $\theta_{\mathrm{est},k+1}=(1-\alpha)\theta_{\mathrm{est},k}+\alpha(\theta+\digamma_{\mathrm{noi},k})+\Delta t\,g_k$: fixed-point offset $\Delta t\,b/\alpha$, steady-state standard deviation $\sqrt{\alpha/2}\,\sigma$.

### 3. The worked numbers

Tilt $30^\circ$, $b=0.005\,\mathrm{rad/s}$, gyroscope noise $0.001\,\mathrm{rad/s}$, $\sigma=0.5^\circ$, $\alpha=0.02$ per sample, $\Delta t=0.01$, $500$ samples ($5\,\mathrm{s}$): estimate $30.148^\circ$; mean error $18.65^\circ$ over the first $50$ samples and $0.174^\circ$ over the last $50$; predicted offset $0.143^\circ$ and noise $0.071^\circ$ reproduce the residual.

### 4. The error budget

Over $T$: bias $bT$, noise $N\sqrt{T}$. With $b=0.005$, $N=0.01$: at $60\,\mathrm{s}$, $17.2^\circ$ and $4.4^\circ$; at $1\,\mathrm{s}$, $0.29^\circ$ and $0.57^\circ$; crossing at $T=(N/b)^2=4\,\mathrm{s}$.

### 5. The arithmetic and the guard

One step: one quaternion product ($16$ real multiplications in four coordinates), one exponential, one normalisation (one square root); the tilt correction $9$ multiplications per cross product. In $\mathbb{H}$ the quaternion norm of a nonzero element is nonzero, so no guard is needed. In the reduced algebra the group of invertibles is abelian: **it cannot carry $SU(2)$ or $SO(3)$**; it can carry the three-axis vector only, where the zero divisors are $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$.

## What the Article Does Not Claim

It does not claim the quaternion removes the sensor bias, nor that the yaw is observable from an accelerometer, nor that the first-order update is accurate at low rates (the exponential boost is). It does not claim the reduced algebra is an attitude carrier. It does not claim a new filter: Mahony's and Madgwick's forms are the literature's, and the numbers are one seeded simulation.

## Five-Sentence Summary

1. The kinematics $\dot \tilde q=\frac12\tilde q\vec\omega$ integrates exactly by the exponential boost; at $\omega=0.1$, $\Delta t=0.01$, $1000$ steps the angle is $57.29578^\circ$ and $\tilde q=(0.877583,0,0,0.479426)$.
2. The complementary filter adds the tilt feedback $k_p(\vec u_m\times\vec u_{\tilde q})$ and the integral term $\dot{\vec b_{\mathrm{bias}}}=-k_i(\vec u_m\times\vec u_{\tilde q})$.
3. Its scalar fixed-point offset is $\Delta t\,b/\alpha=0.143^\circ$ and its noise standard deviation $\sqrt{\alpha/2}\,\sigma=0.071^\circ$, against a measured $30.148^\circ$ from a true $30^\circ$ after $5\,\mathrm{s}$.
4. The error budget is bias $bT$ against noise $N\sqrt{T}$: $17.2^\circ$ against $4.4^\circ$ at $60\,\mathrm{s}$, crossing at $4\,\mathrm{s}$.
5. One step is $16$ real multiplications and one normalisation, and the reduced algebra cannot carry the rotation because it is commutative.

## One-Sentence Version

The quaternion attitude integrates exactly by an exponential boost, the complementary filter has fixed-point offset $\Delta t\,b/\alpha$ and noise $\sqrt{\alpha/2}\,\sigma$ (measured $30.148^\circ$ from $30^\circ$ in $5\,\mathrm{s}$), and the reduced algebra is too commutative to carry a rotation.

## What This Simplification Omits

- The proofs of the kinematics, of the exponential, of the filter's fixed point and of the error budget; the notation table; the further reading; the coning correction's derivation and the matrix-comparison arithmetic.

Kept: the claim; the symbols; the kinematics and its numbers; the filter and its numbers; the error budget; the arithmetic and the guard.
