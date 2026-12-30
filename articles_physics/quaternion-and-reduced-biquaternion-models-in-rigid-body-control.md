# __Quaternion and Reduced-Biquaternion Models in Rigid-Body Control__

----> <a href="../articles_physics_simplified/quaternion-and-reduced-biquaternion-models-in-rigid-body-control_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A rigid body's pose is a rotation $\tilde q\in S^3$ and its motion is the Euler equation $\mathsf I_{\mathrm{ine}}\dot\omega=\vec\digamma_{\mathrm{trq}}-\omega\times \mathsf I_{\mathrm{ine}}\omega$ coupled to the quaternion kinematics. The attitude control problem is the choice of the torque $\vec\digamma_{\mathrm{trq}}$ that drives $\tilde q$ to a desired $\tilde q_d$; the quaternion error $\tilde q_e=\tilde q^* \tilde q_d$ is the error signal, and the proportional–derivative law $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ on the vector part $e_v$ of $\tilde q_e$ has the Lyapunov function $V=\frac12\omega^{\mathsf T}\mathsf I_{\mathrm{ine}}\omega+2k_p(1-e_0)$.

This article writes the control law, proves its Lyapunov stability, gives the worked settling numbers for a rest-to-rest maneuver and states what the reduced biquaternion algebra contributes and does not contribute. The rotation and versor theory is *Biquaternion Rotations and Lorentz Transformations*; the kinematics and the inertial estimation are the companion article *Quaternion Attitude Estimation and Strapdown Inertial Navigation*; the verification arithmetic is *The Arithmetic Ledger of Biquaternion and Reduced-Biquaternion Algorithms*. The standard literature (Wen and Kreutz-Delgado; Bullo and Lewis; the PD law on $SO(3)$) is cited in the further reading.

## The Model

**Definition.** The state is $(\tilde q,\omega)\in S^3\times\mathbb{R}^3$ with $\tilde q$ the body-to-inertial attitude; the dynamics is

$$
\mathsf I_{\mathrm{ine}}\dot\omega=\vec\digamma_{\mathrm{trq}}-\omega\times \mathsf I_{\mathrm{ine}}\omega,\qquad \dot{\tilde q}=\tfrac12\,\tilde q\vec\omega,
$$

with $\mathsf I_{\mathrm{ine}}=\operatorname{diag}(I_1,I_2,I_3)\succ0$ the inertia in the body frame. For the desired attitude $\tilde q_d$ and the error $\tilde q_e=\tilde q^* \tilde q_d=(e_0,e_v)$, the **quaternion PD law** is

$$
\vec\digamma_{\mathrm{trq}}=k_p\,e_v-k_d\,\omega ,\qquad k_p>0,\;k_d>0 .
$$

**Proposition (Lyapunov stability).** With $V(\tilde q,\omega)=\tfrac12\omega^{\mathsf T}\mathsf I_{\mathrm{ine}}\omega+2k_p(1-e_0)$ the dynamics with the PD law satisfies

$$
\dot V=-k_d\,\lVert\omega\rVert^2\le0 ,
$$

and every trajectory converges to a state with $\omega=0$ and $e_v=0$, i.e. $\tilde q=\pm \tilde q_d$, the same rotation. The equilibria are $\tilde q=\tilde q_d$ and $\tilde q=-\tilde q_d$ (the double cover).

*Proof.* For $\tilde q_e=\tilde q^* \tilde q_d$ and $\dot{\tilde q}=\tfrac12\tilde q\vec\omega$ one has $(\tilde q^*)^\cdot=-\tfrac12\vec\omega \tilde q^*$, hence

$$
\dot{\tilde q}_e=-\tfrac12\vec\omega \tilde q_e ,
$$

and in components $\dot e_0=+\tfrac12\,\omega\cdot e_v$. The inertial term of $\dot V$ is $\omega^{\mathsf T}\mathsf I_{\mathrm{ine}}\dot\omega=\omega^{\mathsf T}\vec\digamma_{\mathrm{trq}}-\omega^{\mathsf T}(\omega\times \mathsf I_{\mathrm{ine}}\omega)=\omega^{\mathsf T}\vec\digamma_{\mathrm{trq}}$, because $\omega\cdot(\omega\times \mathsf I_{\mathrm{ine}}\omega)=0$; the potential term is $-2k_p\dot e_0=-k_p\,\omega\cdot e_v$. With $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ the sum is $k_p\,\omega\cdot e_v-k_d\lVert\omega\rVert^2-k_p\,\omega\cdot e_v=-k_d\lVert\omega\rVert^2$. The limit set is $\omega=0$, $e_v=0$, i.e. $\tilde q=\pm \tilde q_d$.

## The Worked Maneuver

**The setup.** $\mathsf I_{\mathrm{ine}}=\operatorname{diag}(1,2,3)$; the desired attitude is a rotation of $60^\circ$ about $z$, $\tilde q_d=(\cos30^\circ,0,0,\sin30^\circ)=(0.866025,0,0,0.5)$; the initial attitude is $\tilde q=(1,0,0,0)$ and $\omega=0$; the integration is Euler on $\omega$ with the step $0.001\,\mathrm{s}$ and the exact exponential boost on $\tilde q$, over $20\,\mathrm{s}$; the initial error quaternion has $e_v=\sin30^\circ\,(0,0,1)=0.5\,(0,0,1)$, so the initial torque is $k_p\times0.5$.

**The numbers.**

| $k_p$ | $k_d$ | peak torque | settling to $<0.1^\circ$ | error at $20\,\mathrm{s}$ |
|---|---|---|---|---|
| $2.0$ | $2.0$ | $1.000$ | $4.726\,\mathrm{s}$ | $0.0741^\circ$ |
| $4.0$ | $2.5$ | $2.000$ | $3.056\,\mathrm{s}$ | $0.0105^\circ$ |
| $6.0$ | $3.0$ | $3.000$ | $2.463\,\mathrm{s}$ | $0.0016^\circ$ |
| $8.0$ | $4.0$ | $4.000$ | $2.362\,\mathrm{s}$ | $9.4\times10^{-5}{}^\circ$ |

**The readings.** The peak torque is $k_p\sin30^\circ=k_p/2$, exact: the maneuver starts at zero rate and the initial torque is the whole of the demand. The settling time is set by the closed-loop frequency $\sqrt{k_p/\mathsf I_{\mathrm{ine},3}}$ and the damping ratio $k_d/(2\sqrt{k_p\mathsf I_{\mathrm{ine},3}})$; for the last row $\sqrt{8/3}=1.63\,\mathrm{rad/s}$ and $\zeta=4/(2\sqrt{24})=0.41$. **The gains buy speed with torque; the torque is the machine's limit, not the algebra's.**

## The Reduced-Biquaternion Question

**The claim.** The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}$ is commutative: its invertibles form an abelian group, and it contains no $SU(2)$, hence no $SO(3)$. It cannot carry the attitude or the control law of this article. It can carry, in the three-channel encoding of *Color Video Compression and Deblurring with Reduced Biquaternion Tensors*, the three-axis torque or rate as one object per sample; the encoding's zero divisors are $A_{\mathfrak g}=0$ and $A_{\mathrm R}=\pm A_{\mathrm B}$ (in the basis $i$, $i\vec u_{\mathrm r}$, $-\vec u_{\mathrm r}$), and a controller that normalises the three-axis vector by its reduced norm must test them.

**The guard for the quaternion.** A unit quaternion is never a zero divisor in $\mathbb{H}$; the normalisation needs $\lVert \tilde q\rVert^2>0$, which holds for every nonzero $\tilde q$. No guard is needed in the update.

**The distinction from the imaging and graphics articles.** *Dual-Quaternion Skinning and Motion Blending in Computer Graphics* blends many bone transforms in real time and the blend is non-physical; *Dual-Quaternion Tool Path Planning for Five-Axis Machining* interpolates a physical path under machine constraints; this article closes a feedback loop on the dynamics with the Euler equation, and the question is stability, not interpolation.

## The Arithmetic

Per control step: the error quaternion $\tilde q_e=\tilde q^* \tilde q_d$ is one quaternion product ($16$ real multiplications in four coordinates); the law is three products and three subtractions; the Euler update is a cross product ($9$ multiplications naive) and three divisions; the attitude update is one exponential boost and one normalisation. **The control law costs one quaternion product plus the body dynamics, and the cross-product term of the Euler equation is the same non-commutativity the quaternion carries.** In the reduced-biquaternion three-channel carrier a step costs $6$ real multiplications (idempotent, Gauss) per product; the carrier is the three-axis vector and not the attitude.

## What the Algebra Buys and What It Does Not

**The claims.** The error quaternion gives a global, singularity-free error signal; the PD law $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ is Lyapunov with $\dot V=-k_d\lVert\omega\rVert^2$; the maneuver settles to $<0.1^\circ$ in $2.36$–$4.73\,\mathrm{s}$ with peak torque $1$–$4$ in the worked table; the reduced algebra cannot carry the attitude.

**The non-claims.** The quaternion does not make the body's inertia isotropic: the Euler cross term remains. It does not eliminate the torque limit: the peak torque is $k_p e_v(0)$. It does not make the reduced algebra a rotation group: the commutativity forbids it. And the law is not new: the quaternion PD law on $SO(3)$ is the standard result (Wen and Kreutz-Delgado 1991).

## Summary

The dynamics is $\mathsf I_{\mathrm{ine}}\dot\omega=\vec\digamma_{\mathrm{trq}}-\omega\times \mathsf I_{\mathrm{ine}}\omega$ with $\dot{\tilde q}=\frac12\tilde q\vec\omega$; the quaternion PD law $\vec\digamma_{\mathrm{trq}}=k_p e_v-k_d\omega$ with the error $\tilde q_e=\tilde q^{-1} \tilde q_d=(e_0,e_v)$ has $V=\frac12\omega^{\mathsf T}\mathsf I_{\mathrm{ine}}\omega+2k_p(1-e_0)$ and $\dot V=-k_d\lVert\omega\rVert^2$. For $\mathsf I_{\mathrm{ine}}=\operatorname{diag}(1,2,3)$ and a $60^\circ$ rotation about $z$, the gains $(2,2)$, $(4,2.5)$, $(6,3)$, $(8,4)$ give peak torques $1,2,3,4$, settling to $<0.1^\circ$ at $4.726$, $3.056$, $2.463$, $2.362\,\mathrm{s}$, and errors at $20\,\mathrm{s}$ of $0.0741^\circ$, $0.0105^\circ$, $0.0016^\circ$, $9.4\times10^{-5}{}^\circ$. The reduced algebra is commutative and cannot carry the attitude; it carries the three-axis vector only, with the zero divisors $A_{\mathfrak g}=0$, $A_{\mathrm R}=\pm A_{\mathrm B}$. One step is one quaternion product plus the body dynamics.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\tilde q$, $\tilde q_d$ | Attitude and desired attitude, body to inertial |
| $\tilde q_e=\tilde q^{-1} \tilde q_d=(e_0,e_v)$ | The error quaternion and its scalar and vector parts |
| $\mathsf I_{\mathrm{ine}}=\operatorname{diag}(I_1,I_2,I_3)$ | The body inertia |
| $\omega$, $\vec\digamma_{\mathrm{trq}}$ | Body rate and control torque |
| $k_p$, $k_d$ | Proportional and derivative gains |
| $V=\frac12\omega^{\mathsf T}\mathsf I_{\mathrm{ine}}\omega+2k_p(1-e_0)$ | The Lyapunov function |

## Further Reading

- J. T.-Y. Wen and K. Kreutz-Delgado, "The attitude control problem", *IEEE Transactions on Automatic Control* **36** (1991) 1148–1162: the quaternion PD law and its Lyapunov proof.
- F. Bullo and A. D. Lewis, *Geometric Control of Mechanical Systems*, Springer, 2005: the rigid body on $SO(3)$ and the Euler–Poincaré equations.
- J. L. Crassidis and J. L. Junkins, *Optimal Estimation of Dynamic Systems*, 2nd ed., CRC Press, 2012: the attitude feedback and the quaternion error conventions.
- R. M. Murray, Z. Li and S. S. Sastry, *A Mathematical Introduction to Robotic Manipulation*, CRC Press, 1994: the rigid-body kinematics and the exponential coordinates.
- *Biquaternion Rotations and Lorentz Transformations*, *Quaternion Attitude Estimation and Strapdown Inertial Navigation*, *Dual-Quaternion Skinning and Motion Blending in Computer Graphics*, *Dual-Quaternion Tool Path Planning for Five-Axis Machining* (this corpus).
