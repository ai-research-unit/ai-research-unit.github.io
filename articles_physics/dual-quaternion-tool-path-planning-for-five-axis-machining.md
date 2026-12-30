# __Dual-Quaternion Tool Path Planning for Five-Axis Machining__

----> <a href="../articles_physics_simplified/dual-quaternion-tool-path-planning-for-five-axis-machining_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

A five-axis machine tool holds a cutter at a position and an orientation: a pose in $SE(3)$. A tool path is a sequence of poses with the interpolation between them, and the pose is carried by a unit dual quaternion $q=q_0+\varepsilon q_1$ with $q_0$ the rotation and $q_1=\frac12\,\vec t q_0$ the translation. This article writes the pose, the two interpolations (dual-quaternion linear blending and the screw-linear ScLERP), the five-axis kinematic map, the interpolation error, and the machine constraints that no algebra removes.

The dual-quaternion algebra is *Projective Geometric Algebra and Dual Quaternions*, *Dual Numbers Harmonic Analysis* and *Dual Numbers: Zero Divisors*; the graphics companion is *Dual-Quaternion Skinning and Motion Blending in Computer Graphics*, the robotics companion *Dual Quaternions in Robot Kinematics and Control*, and the dynamics companion *Quaternion and Reduced-Biquaternion Models in Rigid-Body Control*. The standard literature is cited in the further reading (Bottema and Roth; Danilidis; the five-axis machining literature).

**The distinction stated once.** *Dual Quaternions in Robot Kinematics and Control* solves the forward and inverse kinematics of a serial chain and closes a control loop; *Dual-Quaternion Skinning and Motion Blending in Computer Graphics* blends many bone transforms in real time and the blend is not a physical pose; **here the path is physical, the interpolation is the machine's own motion, the constraints are the machine's joint limits and collisions, and the issue is the interpolation error against the machine's kinematic map.**

## The Pose and the Two Interpolations

**Definition.** For the rotation $q_0$ (unit quaternion) and the translation $\vec t\in\mathbb{R}^3$ the **unit dual quaternion** is $q=q_0+\varepsilon q_1$ with $q_1=\frac12\vec t q_0$; a point $p$ transforms by $p\mapsto q\,(1+\varepsilon p)\,q^*$ with $q^*=q_0^*-\varepsilon q_1^*$. The **screw decomposition**: a rigid motion is a rotation by $\theta$ about a line through $c$ with direction $\vec u_{\mathrm{ax}}$ together with a translation $\digamma_{\mathrm{ax}}$ along $\vec u_{\mathrm{ax}}$.

**The two interpolations** between the poses $A$ and $B$ with parameter $w\in[0,1]$:

$$
\text{DLB}(w)=\operatorname{normalize}\bigl((1-w)A+wB\bigr),\qquad
\text{ScLERP}(w)=A\bigl(A^*B\bigr)^{w},
$$

the second being the exact power of a unit dual quaternion: the screw with the same axis, angle $w\theta$ and translation $w\digamma_{\mathrm{ax}}$, i.e. **the constant-speed rigid motion**.

**Proposition (the DLB error).** For a screw motion with rotation $\theta$ about $z$ and translation $\digamma_{\mathrm{ax}}$ along $z$, DLB gives the rotation angle

$$
\theta_{\text{DLB}}(w)=2\arctan\frac{w\sin(\theta/2)}{1-w+w\cos(\theta/2)}
$$

and is not the constant-speed motion: its angular speed is $\propto 1/(1-w+w\cos(\theta/2))$, smallest at $w=0$ and largest at $w=1$, and its translation is not proportional to $w$ (the dual part is carried by the same normalisation factor as the rotation).

*Proof.* The normalisation of the sum $(1-w)+w(\cos\frac\theta2,\vec u_{\mathrm{ax}}\sin\frac\theta2)$ gives the scalar part $\frac{1-w+w\cos(\theta/2)}{\sqrt{(1-w+w\cos(\theta/2))^2+w^2\sin^2(\theta/2)}}$; the angle is twice its arccos, and $\arctan$ form follows. The dual part is the same combination, normalised by the same factor, so the translation is carried along by the same factor and is not linear in $w$.

**The worked numbers.** $B$ is a rotation of $90^\circ$ about $z$ with translation $\digamma_{\mathrm{ax}}=0.5$ along $z$; $A$ is the identity.

| $w$ | DLB angle | ScLERP angle | DLB translation | ScLERP translation | angle error | translation error |
|---|---|---|---|---|---|---|
| $0.25$ | $21.598^\circ$ | $22.5^\circ$ | $0.10958$ | $0.125$ | $-0.902^\circ$ | $-0.01542$ |
| $0.50$ | $45.000^\circ$ | $45^\circ$ | $0.25000$ | $0.25$ | $0$ | $0$ |
| $0.75$ | $68.402^\circ$ | $67.5^\circ$ | $0.39042$ | $0.375$ | $+0.902^\circ$ | $+0.01542$ |

**The reading.** DLB agrees with the screw at the midpoint and lags before it and leads after it, by $0.90^\circ$ and $0.0154$ units ($3.1\%$ of the translation) at the quarter points; with $\digamma_{\mathrm{ax}}=1$ the translation error doubles to $0.03085$ while the angle error is unchanged (it depends on $\theta$ alone). **The error is the non-uniformity of DLB; ScLERP is the constant-speed path.**

## The Five-Axis Kinematic Map

**Definition.** The machine's joints are three linear axes $X=(x,y,z)$ and two rotary axes (a trunnion and a table, or a swivel head); the **kinematic map** $\Phi:\mathbb{R}^5\to SE(3)$ is the tool pose as a product of exponentials of the joint screws,

$$
\Phi(q_j)=\prod_{i=1}^{5}\exp(\xi_i\,q_{j,i})\in SE(3),
$$

and the **inverse kinematic map** $\Phi^{-1}$ has a closed form for the standard five-axis configurations (one rotary axis fixes the tool direction, the second rotates the tool about it, and the three linear axes set the tip position) with a two-fold branch (the two solutions of the swivel) and a **singularity** where the two rotary axes align.

**Proposition (the interpolation error in joint space).** The joint coordinates of an interpolated pose are $q_{j}(w)=\Phi^{-1}(q(w))$; the tool tip's deviation from the commanded straight line is measured in the tool coordinate system, and the path's speed in joint space is bounded by the gain of $d\Phi^{-1}$: near the singularity the rotary joint rate diverges. **The singularity is a property of the machine's kinematic map, not of the algebra that carries the pose.**

*Proof.* The inverse kinematic map is a composition of rotations and a translation for the standard five-axis configuration, and its derivative is the inverse of $d\Phi$; at a configuration where the two rotary axes are collinear, $d\Phi$ loses rank and its inverse is unbounded.

**The five-axis constraint set.** The machine imposes $q_{j,i}^{\min}\le q_{j,i}\le q_{j,i}^{\max}$ for each joint, the collision clearance (a distance constraint between the tool, the holder and the workpiece), the axis-rate limits and the singularity avoidance. **All of these are inequalities in joint space; the dual quaternion carrier satisfies none of them and cannot, because they are constraints of the machine and not of the pose.**

## The Zero-Divisor Guard

A dual quaternion $q=q_0+\varepsilon q_1$ is invertible exactly when $q_0\neq0$ (the norm $N(q)=q_0q_0^*$ must be nonzero; the dual algebra $\mathbb{H}[\varepsilon]/(\varepsilon^2)$ has the zero divisors $\varepsilon d$ with $d\neq0$, i.e. the pure dual elements). **The guard is $q_0\neq0$ before any division of dual quaternions**, and the normalisation of DLB is $\langle q\rangle=a+\varepsilon b$ with $a=\langle q_0\rangle>0$: the normalisation divides by the dual-number square root of $\langle q\rangle$, which exists when $a>0$ (the condition of *Dual-Quaternion Skinning and Motion Blending in Computer Graphics*). For a pure translation ($\theta=0$) the screw plane decomposition degenerates and the power $(\cdot)^w$ is defined by the translation part alone: $q^{w}=1+\varepsilon w\,q_1$, which the general formula does not reach by a rotation of angle $0$.

## The Arithmetic

Per pose composition: a dual-quaternion product is $q_1q_2$ plus $q_1d_2+d_1q_2$, i.e. three quaternion products $=48$ real multiplications in four coordinates (the ledger's quaternion row $16$ each), and $36$ additions; the affine $3\times4$ matrix composition is $3\times3$ block $27$ real multiplications plus $9$ for the translation $=36$ multiplications and $27$ additions. **For composition the matrix is cheaper ($36$ against $48$); for interpolation the dual quaternion is cheaper and exact** (ScLERP: one product, one screw decomposition and one power $=48$ multiplications plus the trigonometric evaluation, against a matrix polar decomposition or a re-orthogonalisation after each matrix blend). The inverse $q^{*}/(q_0q_0^*)$: $16$ multiplications plus the norm; the matrix inverse of an affine $3\times4$: $27$ multiplications plus the transpose.

## What the Algebra Buys and What It Does Not

**The claims.** An eight-number carrier holds the pose; composition is one product; ScLERP is the constant-speed rigid interpolation with a closed form; the DLB error is $0.90^\circ$ and $0.0154$ at the quarter points in the worked screw; the machine constraints are inequalities in joint space and no algebra removes them; the guard is $q_0\neq0$, with the dual-number normalisation requiring $a=\langle q_0\rangle>0$.

**The non-claims.** The dual quaternion does not enforce the joint limits: it has no joint coordinates. It does not remove the singularity: the singularity is $d\Phi$ losing rank. It is not cheaper than the affine matrix for composition ($48$ against $36$). It does not make DLB an exact motion: the quarter-point errors are the numbers above. And ScLERP is not the machine's own motion: the machine interpolates in joint space (a linear interpolation of joints or a spline), and the difference between the two paths is the kinematic map's.

## Summary

A pose is $q=q_0+\varepsilon q_1$ with $q_1=\frac12\vec t q_0$; the two interpolations are $\text{DLB}=\operatorname{norm}((1-w)A+wB)$ and $\text{ScLERP}=A(A^*B)^w$, the latter the constant-speed screw. For a $90^\circ$ rotation about $z$ with translation $0.5$ along $z$, DLB at $w=0.25,0.5,0.75$ gives $21.598^\circ,45^\circ,68.402^\circ$ against the screw's $22.5^\circ,45^\circ,67.5^\circ$ and $0.10958,0.25,0.39042$ against $0.125,0.25,0.375$: errors $0.902^\circ$ and $0.0154$ ($3.1\%$ of the translation) at the quarter points, zero at the midpoint. The kinematic map $\Phi$ is a product of five joint exponentials; its inverse has two branches and a singularity where the rotary axes align; joint limits, collisions and rate limits are inequalities in joint space that no algebra removes. The composition costs $48$ real multiplications against $36$ for the affine matrix, and the guard is $q_0\neq0$ with $a=\langle q_0\rangle>0$ for the dual-number normalisation.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $q=q_0+\varepsilon q_1$ | Unit dual quaternion, $q_0$ rotation, $q_1=\frac12\vec t q_0$ |
| $A,B$ | End poses of a path segment |
| $w\in[0,1]$ | Interpolation parameter |
| $\text{DLB}$, $\text{ScLERP}$ | Dual-quaternion linear blending and screw-linear interpolation |
| $\theta$, $\digamma_{\mathrm{ax}}$, $\vec u_{\mathrm{ax}}$ | Screw angle, axial translation and axis |
| $\Phi$, $q_j$ | The kinematic map and the joint coordinates |
| $\xi_i$ | The screw axes of the joints |

## Further Reading

- O. Bottema and B. Roth, *Theoretical Kinematics*, North-Holland, 1979: the screw decomposition and the dual-quaternion representation.
- K. Daniilidis, "Hand-eye calibration using dual quaternions", *International Journal of Robotics Research* **18** (1999) 286–298: the dual-quaternion composition.
- B. Kenwright, "Dual-quaternion surfaces and curves", and the ScLERP literature (M. F. Cohen and the graphics treatments): the interpolation of rigid motions.
- J. Segear, "Dual-quaternion interpolation", and the five-axis tool-path literature (Y. Lin, P. Shen and the CNC kinematics papers): the kinematic map and the singularity.
- *Projective Geometric Algebra and Dual Quaternions*, *Dual Numbers: Zero Divisors*, *Dual-Quaternion Skinning and Motion Blending in Computer Graphics*, *Dual Quaternions in Robot Kinematics and Control* (this corpus).
