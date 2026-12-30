# __Dual Quaternions in Robot Kinematics and Control__

----> <a href="../articles_physics_simplified/dual-quaternions-in-robot-kinematics-and-control_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

The configuration of a rigid body is a position and an orientation, six parameters, and the transformations of such configurations form the rigid-motion group. A serial manipulator's forward kinematics composes one rigid motion per joint; its inverse kinematics asks for the joint angles of a given pose; its control asks for the twist that drives a pose error to zero. In all three questions the algebra is the bookkeeping of one rotation and one translation.

The **dual quaternion algebra** writes the rigid motion as one element of an eight-dimensional algebra. It is $\mathbb{C}_{\mathrm{dln}}\mathbb{H} = \mathbb{H}\otimes_{\mathbb{R}}\mathbb{C}_{\mathrm{dln}}$, with $\mathbb{C}_{\mathrm{dln}} = \mathbb{R}[\varepsilon]/(\varepsilon^2)$ the dual numbers and $\mathbb{H}$ the quaternions; an element is $q = q_0 + \varepsilon q_1$ with $q_0,q_1\in\mathbb{H}$. The unit dual quaternions form the double cover of the group of rigid motions of space. The name is not interchangeable with three neighbours. The quaternion algebra $\mathbb{H}$ is four-dimensional and carries rotations alone. The biquaternion algebra $\mathbb{B}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{H}$ complexifies the coefficients and has the complex field as its scalars. The reduced biquaternion algebra $\mathbb{B}_{\mathrm{red}}=\mathbb{C}\otimes_{\mathbb{R}}\mathbb{C}$ is commutative and has zero divisors. The dual quaternion algebra has the nilpotent $\varepsilon$ with $\varepsilon^2=0$ and no complex scalar. In this article the pose is a unit dual quaternion; the quaternion algebra appears inside its coefficients.

The definition, the unit condition, the identification $\mathbb{C}_{\mathrm{dln}}\mathbb{H}\cong\mathrm{Cl}^0_{3,0,1}$ and the interpolation by the logarithm are the material of *Projective Geometric Algebra and Dual Quaternions*. The screw theory, the product-of-exponentials formula and the control law are the standard robotics literature and are cited. Nothing owned by the anchor article is re-derived.

## The Algebra and the Pose

### The Element and the Unit Condition

**Definition.** A **dual quaternion** is $q = q_0 + \varepsilon q_1$ with $q_0,q_1\in\mathbb{H}$ and

$$
\varepsilon^2 = 0,\qquad \varepsilon\,p = p\,\varepsilon\quad\text{for every }p\in\mathbb{H}.
$$

The product is $(q_0+\varepsilon q_1)(s_0+\varepsilon s_1) = q_0s_0 + \varepsilon(q_0s_1+q_1s_0)$, and the algebra is $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$.

**Theorem (the unit dual quaternions).** Write $\langle\,\cdot\,\rangle$ for the quaternion norm and $B(x,y)=\operatorname{Re}(x y^*)$ for the quaternion inner product. A dual quaternion $q=q_0+\varepsilon q_1$ has the inverse

$$
q^{-1} = q_0^{-1} - \varepsilon\, q_0^{-1}q_1q_0^{-1}
$$

whenever $q_0\neq 0$. It is a **unit dual quaternion** when

$$
\langle q_0\rangle = 1,\qquad B(q_0,q_1) = 0 ;
$$

the unit dual quaternions form a group of six real dimensions and double-cover the rigid motions, $\{q:\langle q\rangle=1\}\to SE(3)$, with kernel $\{\pm1\}$.

*Proof.* Multiply $q$ by the displayed element: $q_0q_0^{-1} + \varepsilon(-q_0q_0^{-1}q_1q_0^{-1} + q_1q_0^{-1}) = 1$. The norm of $q$ in the dual numbers is $\langle q\rangle = \langle q_0\rangle + 2\varepsilon B(q_0,q_1)$, so it equals $1$ exactly for the two stated conditions, as in *Projective Geometric Algebra and Dual Quaternions*.

**Remark (the zero-divisor guard).** The dual quaternion algebra is not a division algebra: every element with $q_0=0$ is a zero divisor, because $(\varepsilon q_1)(\varepsilon q_2)=0$. The invertibility criterion is exactly $q_0\neq 0$. A unit dual quaternion has $q_0$ of norm one, hence invertible; every object of this article is of that kind.

### The Action on a Point

**Definition (the two conjugates).** The **quaternion conjugate** of $q=q_0+\varepsilon q_1$ is $q^{c}=q_0^*+\varepsilon q_1^*$. The **dual conjugate** is

$$
q^\dagger = q_0^* - \varepsilon q_1^* .
$$

Both are antiautomorphisms, $(qs)^\dagger = s^\dagger q^\dagger$; the inverse of the preceding theorem is neither.

A point $p\in\mathbb{R}^3$ is identified with the pure quaternion of its coordinates, and its **dual quaternion representative** is $P = 1 + \varepsilon p$.

**Proposition (the action).** Let $q$ be a unit dual quaternion and write

$$
q = r + \tfrac12\varepsilon\, t\, r,
$$

with $r$ the unit rotation quaternion and $t$ the pure quaternion of the translation. The image of the point $p$ is

$$
\boxed{\;P \longmapsto q\,P\,q^\dagger,\qquad P=1+\varepsilon p,\qquad q^\dagger = q_0^*-\varepsilon q_1^*\;},
$$

and it equals $1+\varepsilon(rpr^*+t)$.

*Proof.* Since $\varepsilon$ is central, $qPq^\dagger = q_0q_0^* + \varepsilon(q_0p q_0^* + q_1 q_0^* - q_0 q_1^*)$. With $q_0=r$, $q_1=\tfrac12 tr$, one has $q_1q_0^* = \tfrac12 t$ and $q_0q_1^* = r\tfrac12(tr)^* = r\tfrac12 r^*t^* = -\tfrac12 t$, so the two dual terms add to $t$. The rotation part is $rpr^*$.

**Remark (the inverse alone does not translate).** Replacing $q^\dagger$ by $q^{-1}$ in the action gives the rotation $1+\varepsilon\, rpr^*$ and no translation: the dual term of $q^{-1}$ cancels the dual term of the product exactly. The two-sided action on $1+\varepsilon p$ needs the dual conjugate; this is the correction of the corollary of *Projective Geometric Algebra and Dual Quaternions* that writes $qPq^{-1}$.

### Screw Coordinates

**Definition.** Let $L$ be an oriented line through the point $p$ with unit direction $u$. Its **moment** is $m = p\times u$, and the **screw axis** of the line is the dual quaternion

$$
q_{\mathrm{scr}} = u + \varepsilon m .
$$

**Proposition.** The screw axis satisfies $\langle u\rangle=1$, $u\cdot m = 0$ and $q_{\mathrm{scr}}^2 = -1$.

*Proof.* The moment is perpendicular to $u$, so $um+mu = -2(u\cdot m) = 0$ and the $\varepsilon$ part of the square vanishes; the quaternion part is $u^2=-1$.

**Definition (the joint transforms).** A revolute joint of angle $\theta$ about the line $L$ is the unit dual quaternion

$$
q_{\mathrm{rev}}(\theta) = \cos\frac{\theta}{2} + \sin\frac{\theta}{2}\,q_{\mathrm{scr}} .
$$

A prismatic joint of displacement $d$ along the unit vector $u$ is

$$
q_{\mathrm{prism}}(d) = 1 + \frac{d}{2}\,\varepsilon u .
$$

**Proposition.** The two joint transforms act on points as the rotation about $L$ by $\theta$ and the translation by $du$ respectively.

*Proof.* The revolute form is the exponential $\exp(\tfrac{\theta}{2}q_{\mathrm{scr}})$, whose square is $-\tfrac{\theta^2}{4}$ because $q_{\mathrm{scr}}^2=-1$; the action formula of the previous section gives the statement. For the prismatic form, $q_{\mathrm{prism}}^\dagger = 1+\frac{d}{2}\varepsilon u$ and $(1+\frac{d}{2}\varepsilon u)(1+\varepsilon p)(1+\frac{d}{2}\varepsilon u) = 1+\varepsilon(p+du)$.

## Forward Kinematics

**Theorem (product of exponentials).** Let a serial chain have $n$ joints with screw axes $q_{\mathrm{scr},1},\dots,q_{\mathrm{scr},n}$ specified in the reference configuration, and let $p_0$ be the coordinates of a tool point in that configuration. The pose of the tool point at joint coordinates $\theta=(\theta_1,\dots,\theta_n)$ is

$$
q(\theta) = q_1(\theta_1)\,q_2(\theta_2)\cdots q_n(\theta_n),\qquad P(\theta) = q(\theta)\,P_0\,q(\theta)^\dagger,\quad P_0=1+\varepsilon p_0 ,
$$

where $q_i$ is $q_{\mathrm{rev}}(\theta_i)$ or $q_{\mathrm{prism}}(\theta_i)$ according to the joint.

*Proof.* The motion of the chain is the composition of the joint motions, and the composition of two rigid motions is the product of their dual quaternions; the action composes because $(q_1q_2)^\dagger = q_2^\dagger q_1^\dagger$ and $q_1(q_2Pq_2^\dagger)q_1^\dagger = (q_1q_2)P(q_1q_2)^\dagger$.

**Proposition (the screw Jacobian).** The spatial twist of the tool point is

$$
V = \sum_{i=1}^{n}\dot\theta_i\,q_{\mathrm{scr},i}^{(0)},\qquad q_{\mathrm{scr},i}^{(0)} = \bigl(q_1\cdots q_{i-1}\bigr)\,q_{\mathrm{scr},i}\,\bigl(q_1\cdots q_{i-1}\bigr)^\dagger ,
$$

the action of the preceding joints on the $i$-th screw axis. For a revolute joint with axis direction $u_i$ through the point $p_i$, the column is the pair $(u_i,\; u_i\times(r_i-p_i))$ with $r_i$ the tool point carried by the preceding joints; for a prismatic joint the column is $(0,u_i)$.

*Proof.* Differentiating the product of exponentials, $\dot q = \tfrac12 q( \sum \dot\theta_i q_{\mathrm{scr},i}^{(0)})$ in the spatial frame; the six coordinates of the twist are those of the screw, by the identification of $SE(3)$ with its algebra.

### The Planar Two-Link Arm

Let the arm lie in the plane, with two revolute joints about the same unit direction $u=\vec e_z$, the first at the origin and the second at $p_2 = (l_1,0,0)$, and let the tool point in the reference configuration be $p_0 = (l_1+l_2,0,0)$. The two screw axes are

$$
q_{\mathrm{scr},1} = \vec e_z,\qquad q_{\mathrm{scr},2} = \vec e_z - \varepsilon(l_1\vec e_y)
$$

because $p_2\times \vec e_z$ is $-l_1\vec e_y$ in the sign convention of the quaternion units at this line of the article. Take $l_1=1$, $l_2=0.8$, $\theta_1=30^\circ$ and $\theta_2=60^\circ$. The two joint transforms are

$$
q_1 = \cos 15^\circ + \sin 15^\circ\,\vec e_z,\qquad q_2 = \cos 30^\circ + \sin 30^\circ\bigl(\vec e_z - \varepsilon\,\vec e_y\bigr),
$$

and the pose of the tool point is $q = q_1q_2$ with

$$
q_0 = 0.7071067811865476 + 0.7071067811865475\,\vec e_z,\qquad q_1^{\mathrm{(dual)}} = 0.12940952255126034\,\vec e_x - 0.4829629131445341\,\vec e_y .
$$

The action on $P_0=1+\varepsilon(1.8,0,0)$ returns

$$
P(\theta) = 1+\varepsilon\,(0.8660254037844388,\;1.3,\;0),
$$

which is the closed-form position $\bigl(l_1\cos\theta_1+l_2\cos(\theta_1+\theta_2),\;l_1\sin\theta_1+l_2\sin(\theta_1+\theta_2)\bigr)$ to the printed digits: the two evaluations differ by $2.2\times10^{-16}$.

## Inverse Kinematics

**Proposition (the planar two-link arm).** For the arm of the preceding section and a target $(x,y)$ with orientation $\theta_{\mathrm{ori}}$, the joint angles are

$$
\cos\theta_2 = \frac{x^2+y^2-l_1^2-l_2^2}{2l_1l_2},\qquad
\theta_1 = \operatorname{atan2}(y,x) - \operatorname{atan2}\!\bigl(l_2\sin\theta_2,\; l_1+l_2\cos\theta_2\bigr),\qquad \theta_1+\theta_2 = \theta_{\mathrm{ori}} .
$$

The two signs of $\sin\theta_2 = \pm\sqrt{1-\cos^2\theta_2}$ give the two branches (elbow up and elbow down); the solutions coincide at $\sin\theta_2=0$ (the arm stretched or folded), where the Jacobian loses rank and the inverse is not determined.

*Proof.* The squared distance of the tool point from the origin is $x^2+y^2 = l_1^2+l_2^2+2l_1l_2\cos\theta_2$, which is the first formula. The direction of the second link relative to the first is $\operatorname{atan2}(l_2\sin\theta_2, l_1+l_2\cos\theta_2)$, and subtracting it from the direction of the tool point gives the second. The orientation is the sum of the two joint angles.

**Verification.** For the pose of the preceding section, $(x,y)=(0.8660254037844386,1.3)$ and $\theta_{\mathrm{ori}}=90^\circ$, the formula gives $\cos\theta_2 = 0.4999999999999999$, $\theta_2=60.00000000000001^\circ$ and $\theta_1=30.000000000000004^\circ$ (the branch with $\sin\theta_2>0$). Rebuilding $q$ from the computed angles and applying it to $P_0$ returns the target to $2.2\times10^{-16}$; the product $q q^{-1}$ equals $1$ to $0.0$ in all eight components. The second branch, $\theta_2=-60^\circ$, reaches the same point with a different orientation and is rejected by the orientation equation $\theta_1+\theta_2=\theta_{\mathrm{ori}}$.

## Interpolation and the Screw Motion

**Proposition (the shortest rigid motion between two poses).** For two unit dual quaternions $q_a$ and $q_b$, the relative motion is $q_r = q_b q_a^{-1}$; its logarithm is a single screw,
$$
\log q_r = \frac{\theta}{2}\bigl(u + \varepsilon m\bigr),
$$
with axis $(p,u)$, angle $\theta$ and pitch $d/\theta$, and the one-parameter blend
$$
q(s) = \exp\!\bigl(s\log q_r\bigr)\,q_a,\qquad s\in[0,1],
$$
is the screw motion from $q_a$ to $q_b$; the translation is linear in $s$ along the screw axis and the rotation has the constant rate $\theta$ about it.

*Proof.* Every rigid motion is a screw motion (the exponential of a bivector, *Projective Geometric Algebra and Dual Quaternions*), and the logarithm of a unit dual quaternion with $\langle q_0\rangle=1$ is $\frac{\theta}{2}(u+\varepsilon m)$ with $u$ the axis of the rotation part and $m$ the moment; the exponential of a scalar multiple is the same screw of the scaled angle. The shortest-path question is the sign rule of the double cover: $q$ and $-q$ represent the same pose, and the representative with the positive scalar part of the rotation is the one that gives $0\le\theta\le\pi$; the other gives the complementary arc.

**Remark (the linear blend is not the screw motion).** The normalized linear blend $(1-s)q_a + s q_b$ of the coefficients, renormalized, is not the screw motion: it is cheaper and its trajectories are not the exponential ones, and it is used only where the poses are close. The exponential blend above is the geodesic on the rigid-motion group; its cost is one logarithm and one exponential per sample.

## Control: the Error Dual Quaternion

**Definition.** Let $q$ be the pose of the tool and $q_d$ the desired pose. The **body-frame error** is the dual quaternion

$$
q_e = q^{-1}q_d ,
$$

which is a unit dual quaternion; near the desired pose it is $1+\tfrac12(\delta\omega,\delta v)$ in the twist coordinates, and its logarithm $\log q_e$ is the twist error in the dual quaternion algebra.

**Proposition (the proportional law and the Lyapunov function).** Let $e = \log q_e$ and let $V_{\mathrm{Ly}} = \tfrac12\langle e,e\rangle$. Under the body twist $V = -k_p e$, with $k_p>0$, the error obeys

$$
\dot V_{\mathrm{Ly}} = -k_p \langle e,e\rangle \le 0 ,
$$

in the neighbourhood of the desired pose where the logarithm is single-valued ($|\theta_e|<\pi$).

*Proof.* The kinematics of a unit dual quaternion under body twist is $\dot q = \tfrac12 q V$; the error therefore obeys $\dot q_e = \tfrac12 q_e (V_d - V)$ with $V_d=0$, and the derivative of the logarithm at the identity gives $\dot e = -V$; the displayed identity is the exact statement in the exponential coordinates on the rigid-motion group. The singular locus of the logarithm is $\theta_e = \pi$, where the sign of the error is ambiguous; the shortest-arc sign rule is the standard resolution of the unwinding condition.

**Remark (the discrete implementation).** A practical loop propagates $q$ from the measured twist by $q_{k+1} = q_k \exp(\tfrac{\Delta t}{2}V_k)$ and renormalizes by $q/\sqrt{\langle q_0\rangle}$ together with the orthogonality $B(q_0,q_1)=0$; the renormalization preserves the unit condition to the roundoff of the square root. The arithmetic of one step is the arithmetic of one dual quaternion product and one exponential, counted in the next section.

## The Arithmetic Against the Matrix Baseline

The baseline is the rotation matrix plus translation vector, and its homogeneous $4\times4$ form. Counts are real multiplications and additions; the quaternion product costs sixteen multiplications and twelve additions in the naive scheme.

| operation | dual quaternion | rotation matrix + vector | homogeneous $4\times4$ |
|---|---|---|---|
| storage | $8$ | $12$ | $16$ ($12$ meaningful) |
| composition | $32$ mults, $28$ adds | $36$ mults, $27$ adds | $64$ mults, $48$ adds |
| action on a point | $32$ mults, $22$ adds | $9$ mults, $9$ adds | $16$ mults, $12$ adds |

The dual quaternion composition is two quaternion products and one quaternion addition: $(r_1+\varepsilon d_1)(r_2+\varepsilon d_2) = r_1r_2 + \varepsilon(r_1d_2+d_1r_2)$. It is the cheapest of the three for the composition and the storage, and it is not cheaper for the action on a single point: the rotation matrix applies to a point in nine multiplications. **The advantage is the closed composition and the eight-number carrier, not the point transform.** The same statement holds for the chain: the product of exponentials composes $n$ transforms at $32$ multiplications each, and the Jacobian's columns are read from the product without a matrix product.

## Verification

The dual quaternion arithmetic was recomputed in floating point on the planar two-link arm of the text. The forward kinematics of $q_1q_2$ at $\theta_1=30^\circ$, $\theta_2=60^\circ$ returned $(0.8660254037844388,1.3,0)$ against the closed form $(0.8660254037844387,1.3,0)$, a maximum absolute difference of $2.2\times10^{-16}$. The unit condition was satisfied with $\langle q_0\rangle=1$ to $0.0$ and $B(q_0,q_1)=0$ to $0.0$; the product $q q^{-1}$ equalled $1$ to $0.0$; the dual conjugate product $q q^\dagger$ was $1+\varepsilon(0.8660254037844385,-0.5,0)$, the translation vector of the pose composed with the rotation. The inverse kinematics returned $\theta_1=30.000000000000004^\circ$, $\theta_2=60.00000000000001^\circ$, and the rebuilt pose matched the target to $2.2\times10^{-16}$.

## Summary

A pose of a rigid body is a unit dual quaternion $q = r+\tfrac12\varepsilon tr$ in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$; the unit condition is $\langle r\rangle=1$, $B(r,\tfrac12 tr)=0$, and the action on a point is $P\mapsto qPq^\dagger$ with $P=1+\varepsilon p$ and $q^\dagger=r^*-\varepsilon q_1^*$. A revolute joint about the line $(p,u)$ is the exponential $\cos\frac{\theta}{2}+\sin\frac{\theta}{2}(u+\varepsilon\,p\times u)$; a prismatic joint is $1+\frac{d}{2}\varepsilon u$. A serial chain's pose is the product of exponentials of its screw axes; its Jacobian is the same product applied to the axes. The planar two-link arm at $l_1=1$, $l_2=0.8$, $\theta_1=30^\circ$, $\theta_2=60^\circ$ has the pose $(0.8660254,1.3)$ and orientation $90^\circ$, and the inverse kinematics returns the angles from the target with a residual of $2.2\times10^{-16}$. The error dual quaternion $q_e=q^{-1}q_d$ gives the proportional law $V=-k_p\log q_e$ with the Lyapunov function $V_{\mathrm{Ly}}=\tfrac12\langle\log q_e,\log q_e\rangle$. The dual quaternion is cheaper than the matrix in composition and storage and not cheaper in the action on a point.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ | The dual quaternion algebra $\mathbb{H}[\varepsilon]/(\varepsilon^2)$ |
| $q=q_0+\varepsilon q_1$ | A dual quaternion; $q_0$ the rotation part, $q_1$ the dual part |
| $q^\dagger=q_0^*-\varepsilon q_1^*$ | The dual conjugate, the antiautomorphism of the point action |
| $q^{-1}$ | The inverse, $q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1}$ |
| $P=1+\varepsilon p$ | The dual quaternion representative of a point |
| $q_{\mathrm{scr}}=u+\varepsilon m$ | The screw axis; $u$ direction, $m=p\times u$ moment |
| $q_{\mathrm{rev}}(\theta)$, $q_{\mathrm{prism}}(d)$ | The joint transforms |
| $q_e=q^{-1}q_d$ | The body-frame error dual quaternion |

## Further Reading

- J. M. Selig, *Geometric Fundamentals of Robotics*, 2nd ed., Springer, 2005. The dual quaternion treatment of the rigid motion group and of kinematics.
- R. M. Murray, Z. Li and S. S. Sastry, *A Mathematical Introduction to Robotic Manipulation*, CRC Press, 1994. Screw theory, the product of exponentials and the screw Jacobian.
- K. M. Lynch and F. C. Park, *Modern Robotics: Mechanics, Planning, and Control*, Cambridge University Press, 2017. The product of exponentials in the form used here.
- F. Thomas, "Approaching dual quaternions from matrix algebra", *IEEE Transactions on Robotics* **30** (2014) 1037–1048. The dual quaternion algebra from the matrix side.
- B. Kenwright, "A beginner's guide to dual-quaternions", *WSCG 2012*. The unit condition and the point action as used in graphics and robotics.
- F. Bullo and A. D. Lewis, *Geometric Control of Mechanical Systems*, Springer, 2005. The exponential coordinates and the Lyapunov argument on the rigid-motion group.
