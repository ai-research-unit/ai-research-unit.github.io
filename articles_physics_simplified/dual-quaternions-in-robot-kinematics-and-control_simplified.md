# __Dual Quaternions in Robot Kinematics and Control (simplified)__

----> <a href="../articles_physics/dual-quaternions-in-robot-kinematics-and-control.html">Full version of this article</a>
<!-- link back to the full physics article, of which this is the simplified version. -->

**Claim.** A rigid motion is one unit dual quaternion $q=r+\tfrac12\varepsilon tr$ in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}=\mathbb{H}[\varepsilon]/(\varepsilon^2)$, it acts on a point by $P\mapsto qPq^\dagger$ with $P=1+\varepsilon p$ and $q^\dagger=r^*-\varepsilon q_1^*$, a serial chain's pose is a product of exponentials of its screw axes, and the error dual quaternion gives the proportional control law.

**Symbols:** $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$ the dual quaternion algebra, $\mathbb{H}$ the quaternions, $\mathbb{C}_{\mathrm{dln}}=\mathbb{R}[\varepsilon]/(\varepsilon^2)$ the dual numbers with $\varepsilon^2=0$ and $\varepsilon$ central; $q=q_0+\varepsilon q_1$ a dual quaternion with $q_0$ the rotation part and $q_1$ the dual part; $\langle q_0\rangle$ the quaternion norm, $B(q_0,q_1)$ the quaternion inner product; $q^\dagger=q_0^*-\varepsilon q_1^*$ the dual conjugate; $q^{-1}=q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1}$ the inverse; $P=1+\varepsilon p$ a point; $u$ the unit direction of a joint axis, $p$ a point on it, $m=p\times u$ its moment; $q_{\mathrm{scr}}=u+\varepsilon m$ a screw axis; $q_{\mathrm{rev}}(\theta)$, $q_{\mathrm{prism}}(d)$ the joint transforms; $q_e=q^{-1}q_d$ the body-frame error against the desired pose $q_d$; $k_p>0$ the proportional gain; $V_{\mathrm{Ly}}=\tfrac12\langle\log q_e,\log q_e\rangle$ the Lyapunov function.

## The Load-Bearing Ideas

### 1. The algebra and the unit condition

An element is $q=q_0+\varepsilon q_1$ with $q_0,q_1\in\mathbb{H}$ and $\varepsilon^2=0$; the inverse is $q^{-1}=q_0^{-1}-\varepsilon q_0^{-1}q_1q_0^{-1}$ when $q_0\neq0$. The algebra is not a division algebra: every element with $q_0=0$ is a zero divisor, because $(\varepsilon q_1)(\varepsilon q_2)=0$. A **unit dual quaternion** satisfies $\langle q_0\rangle=1$ and $B(q_0,q_1)=0$; these unit elements form a six-dimensional group double-covering the rigid motions, with kernel $\{\pm1\}$. The dual quaternion algebra is not the quaternion algebra (which is four-dimensional), not the biquaternion algebra (which has complex scalars), and not the reduced biquaternion algebra (which is commutative with zero divisors): it has the nilpotent $\varepsilon$ and no complex scalar.

### 2. The point action needs the dual conjugate, not the inverse

For $q=r+\tfrac12\varepsilon tr$ and a point $P=1+\varepsilon p$, the image is $qPq^\dagger=1+\varepsilon(rpr^*+t)$ with $q^\dagger=q_0^*-\varepsilon q_1^*$. Replacing $q^\dagger$ by $q^{-1}$ gives $1+\varepsilon\,rpr^*$ and no translation: the dual term cancels because $\varepsilon$ is central. This is the correction of the corollary of *Projective Geometric Algebra and Dual Quaternions* that writes $qPq^{-1}$.

### 3. The screw axis and the joint transforms

For a line through $p$ with unit direction $u$ and moment $m=p\times u$, the screw axis $q_{\mathrm{scr}}=u+\varepsilon m$ satisfies $u\cdot m=0$ and $q_{\mathrm{scr}}^2=-1$. A revolute joint is $q_{\mathrm{rev}}(\theta)=\cos\frac{\theta}{2}+\sin\frac{\theta}{2}q_{\mathrm{scr}}$; a prismatic joint is $q_{\mathrm{prism}}(d)=1+\frac{d}{2}\varepsilon u$, acting as translation by $du$.

### 4. Forward kinematics is a product of exponentials

For a serial chain with screw axes $q_{\mathrm{scr},i}$ in the reference configuration and a tool point $p_0$, the pose is $q(\theta)=q_1(\theta_1)\cdots q_n(\theta_n)$ and $P(\theta)=q(\theta)(1+\varepsilon p_0)q(\theta)^\dagger$; the spatial twist is $V=\sum\dot\theta_iq_{\mathrm{scr},i}^{(0)}$ with $q_{\mathrm{scr},i}^{(0)}=(q_1\cdots q_{i-1})q_{\mathrm{scr},i}(q_1\cdots q_{i-1})^\dagger$. For the planar two-link arm with $l_1=1$, $l_2=0.8$, $\theta_1=30^\circ$, $\theta_2=60^\circ$, the pose is $(0.8660254037844388,\;1.3,\;0)$ against the closed form $(0.8660254037844387,\;1.3,\;0)$, a difference of $2.2\times10^{-16}$; the dual part of the pose is $0.12940952255126034\,\vec e_x-0.4829629131445341\,\vec e_y$ and $q q^\dagger=1+\varepsilon(0.8660254037844385,-0.5,0)$.

### 5. Inverse kinematics in closed form (planar two-link)

With $\cos\theta_2=(x^2+y^2-l_1^2-l_2^2)/(2l_1l_2)$ and $\theta_1=\operatorname{atan2}(y,x)-\operatorname{atan2}(l_2\sin\theta_2,\,l_1+l_2\cos\theta_2)$ and $\theta_1+\theta_2=\theta_{\mathrm{ori}}$, the two signs of $\sin\theta_2$ give elbow up and elbow down; the branches meet at $\sin\theta_2=0$, where the Jacobian loses rank. For $(x,y)=(0.8660254037844386,1.3)$ and $\theta_{\mathrm{ori}}=90^\circ$ the formula returns $\cos\theta_2=0.4999999999999999$, $\theta_2=60.00000000000001^\circ$ and $\theta_1=30.000000000000004^\circ$, and the rebuilt pose matches the target to $2.2\times10^{-16}$; $q q^{-1}$ equals $1$ to $0.0$.

### 6. Control and its cost

With $q_e=q^{-1}q_d$, $e=\log q_e$ and $V_{\mathrm{Ly}}=\tfrac12\langle e,e\rangle$, the body twist $V=-k_p e$ gives $\dot V_{\mathrm{Ly}}=-k_p\langle e,e\rangle\le0$ where the logarithm is single-valued ($|\theta_e|<\pi$; at $\theta_e=\pi$ the sign is ambiguous and the shortest arc is the resolution), and the loop propagates $q_{k+1}=q_k\exp(\tfrac{\Delta t}{2}V_k)$ and renormalizes. Counted in real multiplications and additions:

| operation | dual quaternion | rotation matrix + vector | homogeneous $4\times4$ |
| --- | --- | --- | --- |
| storage | $8$ | $12$ | $16$ ($12$ meaningful) |
| composition | $32$ mults, $28$ adds | $36$ mults, $27$ adds | $64$ mults, $48$ adds |
| action on a point | $32$ mults, $22$ adds | $9$ mults, $9$ adds | $16$ mults, $12$ adds |

The dual quaternion is cheapest in composition and storage and not in the action on a point: the advantage is the closed composition and the eight-number carrier.

### 7. Interpolation is the screw motion

For two poses the relative motion is $q_r=q_bq_a^{-1}$; its logarithm is a screw $\tfrac12\theta(u+\varepsilon m)$, and $q(s)=\exp(s\log q_r)q_a$ is the shortest screw motion between them with $0\le\theta\le\pi$ after the sign rule of the double cover ($q$ and $-q$ are the same pose). The normalized linear blend of the coefficients is cheaper but is not the exponential trajectory.



It does not claim the dual quaternion is faster for transforming a single point. It does not claim the logarithm is global: it is single-valued only for $|\theta_e|<\pi$. It does not claim the planar closed form extends to a general six-axis arm: it is the planar two-link case. It does not claim the dual quaternion and the homogeneous matrix give different poses: the two agree to the floating-point numbers above.

## Five-Sentence Summary

1. A rigid motion is a unit dual quaternion $q=r+\tfrac12\varepsilon tr$ in $\mathbb{C}_{\mathrm{dln}}\mathbb{H}$, with the unit condition $\langle r\rangle=1$, $B(r,\tfrac12 tr)=0$.
2. A point $P=1+\varepsilon p$ transforms as $P\mapsto qPq^\dagger$ with the dual conjugate $q^\dagger=r^*-\varepsilon q_1^*$; the inverse alone cancels the translation.
3. Each joint is a screw exponential, and a serial chain's pose is the product of exponentials of its axes.
4. The planar two-link arm at $l_1=1$, $l_2=0.8$, $\theta_1=30^\circ$, $\theta_2=60^\circ$ has the pose $(0.8660254,1.3)$ and orientation $90^\circ$, and the closed-form inverse returns the angles with residual $2.2\times10^{-16}$.
5. The error dual quaternion $q_e=q^{-1}q_d$ gives the law $V=-k_p\log q_e$ with Lyapunov derivative $-k_p\langle e,e\rangle\le0$; the dual quaternion wins in composition and storage, not in the point transform.

## One-Sentence Version

A pose is a unit dual quaternion, the chain is a product of exponentials of screw axes, the error gives the proportional law, and the algebraic bookkeeping costs $32$ multiplications per composition and eight numbers of storage.

## What This Simplification Omits

- The proofs of the unit condition, the action proposition, the screw square, the Jacobian, the inverse-kinematics proposition and the Lyapunov proposition; the notation table and the further reading; the correction paragraph in full.

Kept: the claim; the symbol list; the zero-divisor guard; the unit condition and the inverse; the action with $q^\dagger$ against the inverse; the screw axis and joint transforms; the product of exponentials and the planar example numbers; the inverse-kinematics closed forms and the residual $2.2\times10^{-16}$, $\cos\theta_2=0.4999999999999999$, $\theta_1=30.000000000000004^\circ$, $\theta_2=60.00000000000001^\circ$; the control law and its singular locus; the full cost table; the verification number $0.0$ for $q q^{-1}$.
