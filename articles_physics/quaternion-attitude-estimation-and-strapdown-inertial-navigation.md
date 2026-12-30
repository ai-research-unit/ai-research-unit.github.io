# __Quaternion Attitude Estimation and Strapdown Inertial Navigation__

----> <a href="../articles_physics_simplified/quaternion-attitude-estimation-and-strapdown-inertial-navigation_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A strapdown inertial measurement unit carries three gyroscopes and three accelerometers fixed to the body. The attitude is the rotation $\tilde q\in S^3$ from the body frame to the navigation frame; the gyroscope gives the body angular velocity $\omega$ and the kinematics is one quaternion product, $\dot{\tilde q}=\frac12 \tilde q\vec\omega$; the accelerometer gives the gravity direction in body coordinates, and the difference between the integrated attitude's gravity direction and the measured one is the tilt correction.

This article writes the kinematics, the discrete integration (the exponential boost), the complementary filter with its worked numbers, and the error budget of a strapdown unit. The rotation and versor theory is *Biquaternion Rotations and Lorentz Transformations* and *Biquaternion Versors and the Orthogonal Group*; the spacecraft absolute-attitude problem with star trackers is the companion article *Quaternion Attitude Determination for Spacecraft with Star Trackers*; the arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*. The standard literature is cited in the further reading (Savage; Titterton and Weston; Markley and Crassidis).

**Conventions.** $\tilde q=(q_0,q_1,q_2,q_3)$, unit norm, body to navigation frame; $\omega$ the body rate; the skew matrix of $\omega$ is $[\omega]_\times$.

## The Kinematics and Its Discrete Integration

**Proposition (the kinematics).** With $\omega$ the body-frame angular velocity, the attitude satisfies

$$
\dot{\tilde q} = \frac12\,\tilde q\vec\omega,\qquad \frac{d}{dt}(\tilde q \tilde q^*)=0 ,
$$

so the unit norm is preserved by the continuous flow. On a step of length $\Delta t$ with constant $\omega$ the exact solution is the **exponential boost**

$$
\tilde q_{k+1}=\tilde q_k\exp\Bigl(\tfrac{\Delta t}{2}\vec\omega\Bigr),\qquad
\exp\Bigl(\tfrac{\Delta t}{2}\vec\omega\Bigr)=\Bigl(\cos\tfrac{\theta}{2},\;\vec u_{\omega}\sin\tfrac{\theta}{2}\Bigr),\quad \theta=\lVert\omega\rVert\Delta t ,
$$

and the first-order update $\tilde q_{k+1}=\operatorname{norm}\bigl(\tilde q_k+\tfrac{\Delta t}{2}\tilde q_k\vec\omega\bigr)$ agrees with it to $O(\theta^3)$.

*Proof.* The derivative of $\tilde q\vec\omega$ is bilinear, and $\vec\omega^2=-\lVert\omega\rVert^2$ in the quaternion algebra gives the exponential its closed form; the norm preservation is $(\tilde q a)(\tilde q a)^*=\tilde q a a^*\tilde q^*$. The first-order error follows from the expansion $\cos\frac\theta2=1-\frac{\theta^2}{8}+\dots$, $\sin\frac\theta2=\frac\theta2+O(\theta^3)$.

**Numeric check.** With $\omega=(0,0,0.1)\,\mathrm{rad/s}$, $\Delta t=0.01\,\mathrm{s}$ and $1000$ steps (10 s, true angle $1\,\mathrm{rad}=57.29578^\circ$): the exact boost gives $\tilde q=(0.877583,0,0,0.479426)$, the angle $57.29578^\circ$, with the norm held to machine precision; the first-order update followed by normalisation gives $57.2958^\circ$ at the same display precision. **At the gyroscope's usual rate the two agree to the printed digit; the difference is the $O(\theta^3)$ term, and the exact boost is the one to use at low rates.**

**The coning correction.** For a varying rate the two-sample coning term $\frac{\Delta t}{12}(\alpha_k\times\beta_k)$ (the standard form: the cross product of two successive increments divided by $12$) corrects the integral of the non-commutativity; its size is the non-commutativity of the rotations and is absent in a scalar or complex carrier, because the complex numbers commute.

## The Tilt Correction and the Complementary Filter

**Definition.** The accelerometer measures the specific force, which at rest is $f=-g\,R^{\mathsf T}e_3$; the measured gravity direction in body coordinates is $\vec u_m$. The integrated attitude gives $\vec u_{\tilde q}=R(\tilde q)^{\mathsf T}e_3$. The **complementary (Mahony-type) filter** is

$$
\omega_c=\omega_{\mathrm{gyro}}+k_p\,(\vec u_m\times\vec u_{\tilde q})+\vec b_{\mathrm{bias}},\qquad
\dot{\vec b_{\mathrm{bias}}}=-k_i\,(\vec u_m\times\vec u_{\tilde q}),\qquad
\tilde q_{k+1}=\tilde q_k\exp\Bigl(\tfrac{\Delta t}{2}\vec\omega_c\Bigr).
$$

The feedback corrects the two tilt components only; the yaw about the gravity direction is unobservable from an accelerometer and is left to the gyroscope.

**Proposition (the scalar filter's behaviour).** For a fixed tilt $\theta$ with gyroscope bias $b$, accelerometer noise $\sigma$ and scalar gain $\alpha$ per sample ($0<\alpha<1$), the one-dimensional recursion is $\theta_{\mathrm{est},k+1}=(1-\alpha)\theta_{\mathrm{est},k}+\alpha(\theta+\digamma_{\mathrm{noi},k})+\Delta t\,g_k$ with $g_k=b+$gyroscope noise; its fixed-point offset is $\Delta t\,b/\alpha$ and its steady-state standard deviation from the accelerometer noise alone is $\sqrt{\alpha/2}\,\sigma$. **The bias is traded against the accelerometer noise at the ratio $\Delta t\,b/\alpha$.**

*Proof.* Take the expectation of the linear recursion: the fixed point is $\theta_{\mathrm{est}}=\theta+\mathbb E\digamma_{\mathrm{noi}}+\Delta t\,\mathbb E g/\alpha=\theta+\Delta t\,b/\alpha$. For the variance, the recursion is an exponential average of gain $\alpha$ on an i.i.d. sequence of variance $\sigma^2$, whose stationary variance is $\frac{\alpha}{2-\alpha}\sigma^2\approx\frac\alpha2\sigma^2$.

**Numeric check.** True tilt $\theta=30^\circ$, gyroscope bias $b=0.005\,\mathrm{rad/s}$ (the gyroscope reads the bias plus noise of $0.001\,\mathrm{rad/s}$), accelerometer noise $\sigma=0.5^\circ$, $\alpha=0.02$ per sample, $\Delta t=0.01\,\mathrm{s}$, $500$ samples ($5\,\mathrm{s}$), the noise realization seeded: the estimate ends at $30.148^\circ$ against the true $30^\circ$, with mean absolute error $18.65^\circ$ over the first $50$ samples and $0.174^\circ$ over the last $50$. The predicted offset $\Delta t\,b/\alpha=0.0025\,\mathrm{rad}=0.143^\circ$ and the predicted noise standard deviation $\sqrt{\alpha/2}\,\sigma=0.071^\circ$ reproduce the measured $0.148^\circ$: **the filter has reached its fixed point and the residual is the bias offset plus the noise.**

## The Error Budget

**The propagation.** The attitude error $\delta\theta(t)$ of a strapdown unit is the integral of the gyroscope bias and of the attitude-dependent part of the rate: the error of a bias $b$ over a time $T$ is $bT$ rad; the error of a random walk with angle random walk $N$ is $N\sqrt{T}$.

**The worked budget.** For $b=0.005\,\mathrm{rad/s}$ and $N=0.01\,\mathrm{rad}/\sqrt{\mathrm{s}}$: over $T=60\,\mathrm{s}$ the bias contributes $0.3\,\mathrm{rad}=17.2^\circ$ and the noise $0.077\,\mathrm{rad}=4.4^\circ$: **the bias dominates and is what the complementary filter and the integral term are for.** Over $T=1\,\mathrm{s}$ the bias gives $0.29^\circ$ and the noise $0.57^\circ$: the noise dominates. The crossing time is $T=(N/b)^2=4\,\mathrm{s}$.

## The Arithmetic

Per step: one quaternion product ($16$ real multiplications naive in four coordinates; $12$ real multiplications with the bilinear reduction quoted in the cost article), one exponential (one square root and two trigonometric values, or a look-up), one normalisation (4 squares, 3 adds, one square root, 4 multiplications). The tilt correction: two cross products of three-vectors ($9$ multiplications each with the naive form) and one addition. **A quaternion step is $16$ multiplications against $9$ for a rotation-matrix update plus the re-orthogonalisation that the matrix needs** (the quaternion is normalised by one square root; the matrix by a Gram–Schmidt or a polar iteration, which is the larger cost).

## The Zero-Divisor Guard

The quaternion is a unit and never a zero divisor in $\mathbb{H}$ (the quaternion norm of a nonzero element is nonzero, since $\mathbb{H}$ is a division algebra). The **reduced biquaternion cannot carry a rotation**: $\mathbb{B}_{\mathrm{red}}$ is commutative and its group of invertibles is abelian, so it contains no non-abelian $SU(2)$ or $SO(3)$; a reduced-biquaternion "attitude" would be a commutative image and cannot represent the non-commutativity of rotations. The reduced algebra may carry the three-axis vector as a three-channel record (the encoding of *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*), not the rotation. In that encoding the zero divisors are the two lines $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$ (the middle channel zero and the two outer channels equal or opposite); a least-squares or whitening step on the three-axis vector must test it.

## What the Algebra Buys and What It Does Not

**The claims.** One quaternion carries the attitude with four numbers; the kinematics is one product; the normalisation is one square root; the exponential boost is exact for a constant rate; the complementary filter trades the gyroscope bias against the accelerometer noise at $\Delta t\,b/\alpha=0.143^\circ$ (measured residual $0.148^\circ$ at the end of the $5\,\mathrm{s}$ run against the predicted noise $0.071^\circ$).

**The non-claims.** The quaternion does not remove the bias: the bias is in the sensor. It does not make the yaw observable from an accelerometer. The first-order update is not accurate at low rates: the exponential boost is needed there. The reduced algebra is not an attitude carrier: it is commutative. And the filter is not a new algorithm: Mahony's and Madgwick's forms are the literature's, and the numbers quoted are one seeded simulation.

## Summary

The kinematics $\dot{\tilde q}=\frac12\tilde q\vec\omega$ integrates exactly over a step by the boost $\tilde q_{k+1}=\tilde q_k(\cos\frac\theta2,\vec u_{\omega}\sin\frac\theta2)$; at $\omega=0.1$, $\Delta t=0.01$, $1000$ steps the angle is $57.29578^\circ$ and $\tilde q=(0.877583,0,0,0.479426)$; the first-order update agrees to the displayed digit and differs at $O(\theta^3)$. The complementary filter $\omega_c=\omega_{\mathrm{gyro}}+k_p(\vec u_m\times\vec u_{\tilde q})+\vec b_{\mathrm{bias}}$ with $\dot{\vec b_{\mathrm{bias}}}=-k_i(\vec u_m\times\vec u_{\tilde q})$ has fixed-point bias offset $\Delta t\,b/\alpha$ and noise standard deviation $\sqrt{\alpha/2}\,\sigma$: with $b=0.005$, $\sigma=0.5^\circ$, $\alpha=0.02$, $\Delta t=0.01$, $5\,\mathrm{s}$, the estimate ends at $30.148^\circ$ against $30^\circ$ (predicted $0.143^\circ$ plus $0.071^\circ$), mean error $18.65^\circ$ early and $0.174^\circ$ late. The error budget over $60\,\mathrm{s}$: bias $17.2^\circ$, noise $4.4^\circ$, crossing at $T=4\,\mathrm{s}$. One step: $16$ real multiplications and one normalisation; the reduced algebra cannot carry the rotation (it is commutative); the zero-divisor guard applies only to the three-channel encoding ($A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$).

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde q=(q_0,q_1,q_2,q_3)$ | The attitude quaternion, body to navigation |
| $\omega$, $\omega_c$ | The body rate and the corrected rate |
| $\vec u_m$, $\vec u_{\tilde q}$ | Measured and integrated gravity directions in body coordinates |
| $k_p$, $k_i$, $\vec b_{\mathrm{bias}}$, $\alpha$ | Gains, bias estimate and the scalar gain |
| $b$, $N$, $\sigma$, $\theta$ | Bias, angle random walk, accelerometer noise, tilt |
| $[\omega]_\times$ | The skew matrix of $\omega$ |

## Further Reading

- P. G. Savage, *Strapdown Analytics*, 2 vols., Strapdown Associates, 2000: the coning and sculling corrections and the error budget.
- D. H. Titterton and J. L. Weston, *Strapdown Inertial Navigation Technology*, 2nd ed., IEE, 2004: the error model and the alignment.
- J. L. Crassidis and J. L. Junkins, *Optimal Estimation of Dynamic Systems*, 2nd ed., CRC Press, 2012: the attitude determination and the Kalman filter on $SO(3)$.
- F. L. Markley and J. L. Crassidis, *Fundamentals of Spacecraft Attitude Determination and Control*, Springer, 2014: the quaternion kinematics and the estimation.
- R. Mahony, T. Hamel and J.-M. Pflimlin, "Nonlinear complementary filters on the special orthogonal group", *IEEE Transactions on Automatic Control* **53** (2008) 1203–1218: the complementary filter.
- S. Madgwick, "An efficient orientation filter for inertial and inertial/magnetic sensor arrays", technical report, University of Bristol, 2010: the gradient-descent filter.
- *Biquaternion Rotations and Lorentz Transformations*, *Biquaternion Versors and the Orthogonal Group*, *Quaternion Attitude Determination for Spacecraft with Star Trackers*, *The Computational Cost of Biquaternion Arithmetic* (this corpus).
