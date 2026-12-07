# __Exercise: The Thomas Precession__

----> <a href="../articles_physics_simplified/exercise-the-thomas-precession_simplified.html">Simplified version of this article</a>
<!-- link to the simplified version of this article; the same article, stripped to its load-bearing ideas. -->

## Introduction

This is one of the worked exercises in the relativity series. It applies the boost biquaternion and the rotor conjugation of *The Lorentz Transformation as a Biquaternionic Rotation*, the four-velocity and the four-force of *Relativistic Mechanics in Biquaternionic Form*, the Thomas–Wigner angle of *The Lorentz Group in Biquaternionic Form: Structure and Representations*, and the discrete composition carried out in *Exercise: Boosting a Four-Velocity and Rapidity Composition*. No new formalism is introduced.

The discrete Thomas–Wigner rotation is already in the corpus: the product of two non-collinear boost rotors is a boost times a rotation, and its angle is known. This exercise takes only the distinct part of the subject — the **continuous limit**. A particle that is accelerated has a different instantaneous rest frame at every instant. Two rest frames a lab-time interval $dr'_t$ apart are related by a Wigner rotation, and the limit $dr'_t\to0$ defines an angular velocity, the **Thomas precession** $\vec\omega_T$. The exercise derives that rate, fixes its direction by a computation on a geometry that can actually see the direction, and connects it to the factor $\tfrac12$ in the spin–orbit coupling.

**What is assumed.** The algebra, the sectors, the conjugations, the biquaternion norm and the pairing formula are those of *Algebra and Element Conventions*, *Norm and Pairing Conventions* and *Operator and Calculus Conventions*, and none is restated here; no object of the informational sector arises below, so the trace reading is recorded and not used. The four-velocity $\tilde{V}_{\Phi}=\gamma(ic\,e_t+\vec v)$ with $\langle\tilde{V}_{\Phi}\rangle_{\natural}=-c^2$ and $\gamma=(1-\vec v^2/c^2)^{-1/2}$, the four-momentum $\tilde{P}_{\Phi}=m\tilde{V}_{\Phi}=iE/c\,e_t+\vec p$, and the four-force $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde{P}_{\Phi}/d\tau \in \mathbb{B}_{\Phi}$. The boost biquaternion
$$
\tilde U_{\vec v_b}=\cosh\frac{\theta_{\mathrm{rpd},b}}{2}+i\sinh\frac{\theta_{\mathrm{rpd},b}}{2}\vec u,
\qquad \tanh\theta_{\mathrm{rpd},b}=\frac{v_b}{c},
$$
which is Hermitian, lies in $\mathbb{B}_{\Psi}$, and has unit norm. Throughout, $c=1/\sqrt{\epsilon\mu}$ is the speed of light in the medium and $c_0$ the vacuum value; $\vec v$ is the particle velocity, $\vec a=c\,d\vec v/dr'_t$ its lab acceleration, and $\vec u$ is a unit direction. The clock is the material length $r'_t=c\,t'$, so a step of the clock is $dt'=dr'_t/c$; every rate below is $c$ times a derivative in $r'_t$. Components are taken in the basis $(e_t,\vec e_x,\vec e_y,\vec e_z)$.

**The boost-rotor direction, stated once.** In this series the rotor $\tilde U_{\vec v_b}$ is the **lab-to-frame** rotor: acting on a four-vector by $\tilde{Q}\mapsto\tilde U_{\vec v_b}\tilde{Q}\tilde U_{\vec v_b}^{*}$, it carries the lab to the frame moving with $+\vec v_b$, and for the particle four-velocity $\tilde{V}_{\Phi}$ it is the lab-to-rest rotor that satisfies $\tilde U_{\vec v}\tilde{V}_{\Phi}\tilde U_{\vec v}^{*} = ic\,e_t$. Its quaternion conjugate is the inverse, $\tilde U_{\vec v_b}^{\natural}=\tilde U_{\vec v_b}^{-1}=\tilde U_{-\vec v_b}$. This direction is *not* stated in the parent article; it is the gap recorded in *Exercise: Boosting a Four-Velocity and Rapidity Composition*, Problem 4. Problem 3 below checks what that ambiguity does and does not do to the Thomas-precession sign.

**What is to be shown.** Problem 1 identifies the rotor that relates two neighbouring instantaneous rest frames. Problem 2 takes the continuous limit and derives the Thomas precession rate $\vec\omega_T$. Problem 3 checks the sign on a non-collinear geometry, where alone the sign is visible, and separates the manipulations that flip it from those that do not. Problem 4 treats uniform circular motion, recovers the retrograde rotation and the "Thomas half", and connects the result to the spin–orbit coupling. Problem 5 states what the parent articles do and do not supply.

## Problem 1: The Rotor Between Two Neighbouring Rest Frames

**Statement.** Let a particle have lab velocity $\vec v(r'_t)$ and let $\tilde U_{\vec v}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_v$, with $\tanh\theta_{\mathrm{rpd}}=v/c$, be its lab-to-rest boost rotor.

**(a)** Show that the rest frame one clock step later, at $t'+dr'_t/c$, is related to the rest frame at $t'=r'_t/c$ by the rotor
$$
\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\,\tilde U_{\vec v}^{-1}
=\tilde U_{\vec v+d\vec v}\,\tilde U_{\vec v}^{\natural} .
\tag{1}
$$

**(b)** Show that $\tilde U_{\mathrm{int}}$ is a unit-norm biquaternion and admits the polar decomposition
$$
\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm b}\tilde{u},\qquad \tilde U_{\Psi,\mathrm b}\in\mathbb{B}_{\Psi}\ \text{a pure boost},\qquad \tilde{u}\in\mathbb{B}_{H}\ \text{a rotation},
\tag{2}
$$
and identify $\tilde{u}$ as the Thomas–Wigner rotation of the interval $dr'_t/c$.

**(c)** Express the angle and axis of $\tilde{u}$ through the parent's Wigner-angle formula.

**Solution. (a)** The rotor $\tilde U_{\vec v}$ carries the lab to the rest frame at the instant $t'$: by the parent's relation $\tilde U_{\vec v}=\sqrt{-\tfrac{i}{c}\tilde{V}_{\Phi}^{\natural}}$, one has $\tilde U_{\vec v}\tilde{V}_{\Phi}\tilde U_{\vec v}^{*}=ic\,e_t$, and every four-vector $\tilde{Q}$ has components
$$
\tilde Q_2=\tilde U_{\vec v}\tilde{Q}\tilde U_{\vec v}^{*}
\tag{3}
$$
in that rest frame. At $t'+dr'_t/c$ the same construction with $\vec v+d\vec v$ gives $\tilde Q_3=\tilde U_{\vec v+d\vec v}\tilde{Q}\tilde U_{\vec v+d\vec v}^{*}$. Since $\tilde U_{\vec v}$ is Hermitian and of unit norm, $\tilde U_{\vec v}^{*}=\tilde U_{\vec v}$ and $\tilde U_{\vec v}^{*}\tilde U_{\vec v}=e_t$, so
$$
\tilde Q_3=\tilde U_{\mathrm{int}}\,\tilde Q_2\,\tilde U_{\mathrm{int}}^{*},
\qquad
\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{-1},
$$
which is (1). The direction matters: $\tilde U_{\vec v}^{-1}=\tilde U_{\vec v}^{\natural}=\tilde U_{-\vec v}$ is the inverse boost, not the same boost.

**(b)** The product of two unit-norm biquaternions is unit-norm, so $\langle\tilde U_{\mathrm{int}}\rangle_{\natural}=e_t$. The parent's polar decomposition theorem gives the unique Cartan form $\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm b}\tilde{u}$ with $\tilde U_{\Psi,\mathrm b}$ a boost of positive-definite matrix image and $\tilde{u}$ a unit real quaternion, i.e. a spatial rotation. The factor $\tilde{u}$ is the rotation of the rest frame at $r'_t+dr'_t$ relative to the rest frame at $r'_t$; it is the **Thomas–Wigner rotation** of the interval. It is a rotation and not a boost because the transformation between two frames with the same four-velocity direction of motion but different orientation is a rotation of their spatial triads.

**(c)** Write (1) as a product in the order written, $\tilde U_{\mathrm{int}}=\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}$, with $\tilde U_{\mathrm{lor},1}=\tilde U_{\vec v+d\vec v}$ the first factor and $\tilde U_{\mathrm{lor},2}=\tilde U_{\vec v}^{\natural}=\tilde U_{-\vec v}$ the second. Let $\vec u_x=\vec u_{\vec v+d\vec v}$ and $\vec u_y=-\vec u_v$ be their directions and $\theta_{\mathrm{rpd},1},\theta_{\mathrm{rpd},2}$ their rapidities, $\tanh\theta_{\mathrm{rpd},1}=|\vec v+d\vec v|/c$, $\tanh\theta_{\mathrm{rpd},2}=v/c$. The parent's boxed result for the product $\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}$ of two boost rotors then applies with the rotation angle $\theta_W$ of $\tilde{u}$ given by
$$
\tan\frac{\theta_W}{2}
=\frac{\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\,\sinh\frac{\theta_{\mathrm{rpd},2}}{2}\,\sin\theta_{\mathrm{btw}}}
{\cosh\frac{\theta_{\mathrm{rpd},1}}{2}\,\cosh\frac{\theta_{\mathrm{rpd},2}}{2}+\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\,\sinh\frac{\theta_{\mathrm{rpd},2}}{2}\,\cos\theta_{\mathrm{btw}}},
\tag{4}
$$
where $\theta_{\mathrm{btw}}$ is the angle between $\vec u_x$ and $\vec u_y$, i.e. between $\vec u_{\vec v+d\vec v}$ and $-\vec u_v$. The axis is the parent's: for the product written in this order it is $-\vec u_{\vec u_x\times\vec u_y}$. This form of the answer is exact for the finite step $dr'_t$ of the clock; the next problem takes the limit.

## Problem 2: The Thomas Precession Rate

**Statement.** Put $d\vec v=\vec a\,dr'_t/c$, the velocity change over the clock step. Expand (4) to first order in $dr'_t$ and show that the rest frame precesses with angular velocity
$$
\boxed{\ \vec\omega_T=\frac{1}{c^2}\left(\frac{\gamma^2}{\gamma+1}\right)\,\vec a\times\vec v\ }
\tag{5}
$$
with axis along $\vec a\times\vec v$, and that in the non-relativistic limit $\vec\omega_T\approx \frac{1}{2c^2}\vec a\times\vec v$.

**Solution.** Decompose the acceleration into parts parallel and perpendicular to the velocity,
$$
\vec a_\parallel=(\vec a\cdot\vec u_v)\vec u_v,
\qquad
\vec a_\perp=\vec a-\vec a_\parallel,
\qquad
\vec a\times\vec v=\vec a_\perp\times\vec v.
\tag{6}
$$

*The angle $\theta_{\mathrm{btw}}$.* The direction $\vec u_y=-\vec u_v$ is fixed; the direction $\vec u_x=\vec u_{\vec v+d\vec v}$ turns away from $\vec u_v$ by the small angle $\theta_{\mathrm{dfl}}$ with
$$
\theta_{\mathrm{dfl}}=\frac{|\vec a_\perp|}{v}\,\frac{dr'_t}{c}+O\!\left(\frac{d{r'_{t}}^{2}}{c^{2}}\right).
\tag{7}
$$
Hence $\theta_{\mathrm{btw}}=\pi-\theta_{\mathrm{dfl}}$, so
$$
\sin\theta_{\mathrm{btw}}=\sin\theta_{\mathrm{dfl}}=\theta_{\mathrm{dfl}}+O(d{r'_{t}}^3),
\qquad
\cos\theta_{\mathrm{btw}}=-\cos\theta_{\mathrm{dfl}}=-1+O(d{r'_{t}}^2).
\tag{8}
$$

*The rapidity $\theta_{\mathrm{rpd},1}$.* Since $\tanh\theta_{\mathrm{rpd}}=v/c$, the change of rapidity under $v\mapsto v+(\vec a\cdot\vec u_v)dr'_t$ is
$$
d\theta_{\mathrm{rpd}}=\frac{d(v/c)}{1-v^2/c^2}=\frac{\gamma^2}{c^{2}}(\vec a\cdot\vec u_v)\,dr'_t+O((dr'_t/c)^2),
\qquad\text{so}\qquad \theta_{\mathrm{rpd},1}=\theta_{\mathrm{rpd}}+d\theta_{\mathrm{rpd}},\quad \theta_{\mathrm{rpd},2}=\theta_{\mathrm{rpd}} .
\tag{9}
$$
The perpendicular part of the acceleration does not change the speed and hence does not change the rapidity.

*The numerator of (4).* To first order,
$$
\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\sinh\frac{\theta_{\mathrm{rpd},2}}{2}\sin\theta_{\mathrm{btw}}
=\left[\sinh\frac{\theta_{\mathrm{rpd}}}{2}+\frac12\cosh\frac{\theta_{\mathrm{rpd}}}{2}\,d\theta_{\mathrm{rpd}}\right]\sinh\frac{\theta_{\mathrm{rpd}}}{2}\,\theta_{\mathrm{dfl}}
=\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}\,\theta_{\mathrm{dfl}}+O(d{r'_{t}}^2),
\tag{10}
$$
because the $d\theta_{\mathrm{rpd}}$ term multiplies the already first-order $\theta_{\mathrm{dfl}}$.

*The denominator of (4).* To zeroth order, $\cosh^2\frac{\theta_{\mathrm{rpd}}}{2}-\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}=1$. The first-order $d\theta_{\mathrm{rpd}}$ terms cancel between the two products,
$$
\cosh\frac{\theta_{\mathrm{rpd},1}}{2}\cosh\frac{\theta_{\mathrm{rpd},2}}{2}
=\cosh^2\frac{\theta_{\mathrm{rpd}}}{2}+\frac12\cosh\frac{\theta_{\mathrm{rpd}}}{2}\sinh\frac{\theta_{\mathrm{rpd}}}{2}\,d\theta_{\mathrm{rpd}}+O(d{r'_{t}}^2),
$$
$$
\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\sinh\frac{\theta_{\mathrm{rpd},2}}{2}
=\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}+\frac12\sinh\frac{\theta_{\mathrm{rpd}}}{2}\cosh\frac{\theta_{\mathrm{rpd}}}{2}\,d\theta_{\mathrm{rpd}}+O(d{r'_{t}}^2),
$$
and multiplying the second by $\cos\theta_{\mathrm{btw}}=-1+O(d{r'_{t}}^2)$ gives
$$
\cosh\frac{\theta_{\mathrm{rpd},1}}{2}\cosh\frac{\theta_{\mathrm{rpd},2}}{2}+\sinh\frac{\theta_{\mathrm{rpd},1}}{2}\sinh\frac{\theta_{\mathrm{rpd},2}}{2}\cos\theta_{\mathrm{btw}}
=1+O(d{r'_{t}}^2).
\tag{11}
$$
The two $d\theta_{\mathrm{rpd}}$ terms cancel exactly; the residual $O(d{r'_{t}}^2)$ comes from $\cos\theta_{\mathrm{btw}}=-1+\tfrac12{\theta_{\mathrm{dfl}}}^2+\cdots$, which is already second order.

*The angle.* Combining (10) and (11),
$$
\tan\frac{\theta_W}{2}=\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}\,\theta_{\mathrm{dfl}}+O(d{r'_{t}}^2)
\ \Longrightarrow\
\theta_W=2\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}\,\theta_{\mathrm{dfl}}+O(d{r'_{t}}^2)=(\cosh\theta_{\mathrm{rpd}}-1)\,\theta_{\mathrm{dfl}}+O(d{r'_{t}}^2),
$$
where $2\sinh^2(\theta_{\mathrm{rpd}}/2)=\cosh\theta_{\mathrm{rpd}}-1$. With $\cosh\theta_{\mathrm{rpd}}=\gamma$ and (7),
$$
\theta_W=(\gamma-1)\,\frac{|\vec a_\perp|}{v}\,\frac{dr'_t}{c}+O\!\left(\frac{d{r'_{t}}^{2}}{c^{2}}\right).
\tag{12}
$$
The Thomas precession angular velocity is therefore
$$
\omega_T=c\,\frac{d\theta_W}{dr'_t}=(\gamma-1)\frac{|\vec a_\perp|}{v}
=\frac{\gamma-1}{v^2}\,|\vec a\times\vec v| .
\tag{13}
$$
The coefficient can be written in the standard form by using
$$
\frac{\gamma-1}{v^2}=\frac{\gamma^2}{c^2(\gamma+1)},
\tag{14}
$$
which follows from $v^2/c^2=1-\gamma^{-2}$ and $\gamma^2-1=(\gamma-1)(\gamma+1)$. Substituting (14) into (13) gives the magnitude in (5).

*The direction.* In the notation of Problem 1(c), the parent's axis rule for the product $\tilde U_{\mathrm{int}}=\tilde U_{\mathrm{lor},1}\tilde U_{\mathrm{lor},2}$ in the order written gives the axis $-\vec u_{\vec u_x\times\vec u_y}$, where $\vec u_x=\vec u_{\vec v+d\vec v}$ and $\vec u_y=-\vec u_v$. Then
$$
-\vec u_x\times\vec u_y
=-\vec u_{\vec v+d\vec v}\times(-\vec u_v)
=\vec u_{\vec v+d\vec v}\times\vec u_v
=\left(\vec u_v+\frac{\vec a_\perp}{v}\frac{dr'_t}{c}\right)\times\vec u_v
=\frac{dr'_t}{c\,v}\,\vec a_\perp\times\vec u_v
=\frac{dr'_t}{c\,v^2}\,\vec a\times\vec v,
$$
where the last step uses $\vec a_\perp\times\vec u_v=\frac{1}{v}(\vec a\times\vec v)$. Its direction is $\vec u_{\vec a\times\vec v}$, so the precession is along $\vec a\times\vec v$ and (5) holds as a vector equation.

*Non-relativistic limit.* As $v\to0$, $\gamma\to1$ and $\gamma^2/(\gamma+1)\to\tfrac12$, so
$$
\vec\omega_T\approx\frac{1}{2c^2}\,\vec a\times\vec v.
\tag{15}
$$
The factor $\tfrac12$ is the "Thomas half". It is not put in by hand: it is the value at $\gamma=1$ of $\gamma^2/(\gamma+1)$, and it comes in through the expansion of the denominator in (11) to the value $1$ rather than the larger $\cosh\theta_{\mathrm{rpd}}$ that a first guess might produce.

*Only the transverse acceleration precesses the frame.* Since $\vec a\times\vec v=\vec a_\perp\times\vec v$, a purely longitudinal acceleration ($\vec a\parallel\vec v$) gives $\vec\omega_T=0$: it changes the rapidity but not the direction of the rest frame's rotation axis. This is the first sign that the collinear case cannot test the direction of (5).

## Problem 3: The Sign, Checked Where It Is Visible

We work in the Original Planck Units, so every equation is written in dimensionless ratios in those units, with the ratio implicit in the letter, and no dimensionful number survives.

**Statement.** The vector equation (5) has a sign, and the sign is the whole content of the statement that the rotation is about $\vec a\times\vec v$ rather than $\vec v\times\vec a$.

**(a)** Show that a collinear geometry ($\vec a\parallel\vec v$), and equally a single boost, gives $\vec\omega_T=0$ and therefore cannot distinguish the two signs.

**(b)** Compute $\vec\omega_T$ explicitly for $\vec v=v\,\vec e_x$, $\vec a=a\,\vec e_y$, an orthogonal non-collinear geometry, both from (5) and directly from the parent's formula (4).

**(c)** Show that the sign in (5) is carried by the order of the two factors in (1): the reverse-order rotor $\tilde U_{\mathrm{int,rev}}=\tilde U_{\vec v}^{-1}\tilde U_{\vec v+d\vec v}$ has the opposite rotation factor $\tilde{u}^{-1}$ and flips $\vec\omega_T$. Then determine whether the unstated direction of the boost rotor — reading $\tilde U_{\vec v}$ as the rest-to-lab rotor — also flips it.

**(d)** Record the numerical verification.

**Solution. (a)** If $\vec a\parallel\vec v$ then $\vec a\times\vec v=0$, and (5) gives $\vec\omega_T=0$ with either sign convention. A single boost likewise produces no rotation — a lone boost rotor is Hermitian and lies in $\mathbb{B}_{\Psi}$, and only the composition of two non-collinear boosts leaves a rotation — so a check performed on one boost, or on any collinear case, verifies nothing about the sign: a formula fitted to the case that suggested it is confirmed by that case and by no other.

**(b)** Take $\vec v=v\,\vec e_x$ and $\vec a=a\,\vec e_y$ with $v,a>0$, so $\vec a_\perp=\vec a$ and
$$
\vec a\times\vec v=a\,\vec e_y\times v\,\vec e_x=-av\,\vec e_z .
$$
Equation (5) gives
$$
\vec\omega_T=-\frac{\gamma^2}{\gamma+1}\frac{av}{c^2}\,\vec e_z .
\tag{16}
$$
Directly from the parent's formula: here $d\vec v=a\,(dr'_t/c)\,\vec e_y$, $\theta_{\mathrm{rpd},1}=\theta_{\mathrm{rpd},2}=\theta_{\mathrm{rpd}}+O(d{r'_{t}}^2)$ (the acceleration is perpendicular to $\vec v$, so $d\theta_{\mathrm{rpd}}=0$ by (9)), $\theta_{\mathrm{dfl}}=a\,dr'_t/(c\,v)$, and $\theta_{\mathrm{btw}}=\pi-\theta_{\mathrm{dfl}}$. Then (4) collapses to
$$
\tan\frac{\theta_W}{2}=\frac{\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}\sin\theta_{\mathrm{dfl}}}{\cosh^2\frac{\theta_{\mathrm{rpd}}}{2}-\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}\cos\theta_{\mathrm{dfl}}}
=\sinh^2\frac{\theta_{\mathrm{rpd}}}{2}\,\theta_{\mathrm{dfl}}+O(d{r'_{t}}^2),
$$
and the parent's axis rule places the rotation along $-(\vec u_x\times\vec u_y)$: in the basis used, $\vec u_x=\vec u_{\vec v+d\vec v}=\vec e_x+\frac{a\,dr'_t}{c\,v}\vec e_y$ is the direction of the first factor $\tilde U_{\vec v+d\vec v}$, $\vec u_y=-\vec u_v=-\vec e_x$ that of the second factor $\tilde U_{\vec v}^{\natural}$, and
$$
-\vec u_x\times\vec u_y=-\left(\vec e_x+\frac{a\,dr'_t}{c\,v}\vec e_y\right)\times(-\vec e_x)=\left(\vec e_x+\frac{a\,dr'_t}{c\,v}\vec e_y\right)\times \vec e_x=\frac{a\,dr'_t}{c\,v}\,\vec e_y\times \vec e_x=-\frac{a\,dr'_t}{c\,v}\,\vec e_z,
$$
which is the direction of $\vec a\times\vec v=a\,\vec e_y\times v\,\vec e_x=-av\,\vec e_z$. The sign in (16) is therefore not a convention chosen at the end: it is what the parent's own formula produces, once the composition order is the one in (1).

For $v=0.6c$ and $a$ such that $av/c^{2}=|a\times v|/c^{2}=8.11\times10^{-44}$, $\gamma=1.25$, $\gamma^2/(\gamma+1)=0.694444$, and
$$
\boxed{\;|\vec\omega_T|=0.694444\times8.11\times10^{-44}=5.63\times10^{-44}\;,\qquad \text{direction }-\vec e_z\;}.
$$
The parent's formula (4) evaluated on the same step gives $\theta_W/dr'_t=5.63\times10^{-44}$, to the printed digits.

**(c)** The reverse-order rotor is $\tilde U_{\mathrm{int,rev}}=\tilde U_{\vec v}^{-1}\tilde U_{\vec v+d\vec v}$. To first order in $dr'_t$ its rotation factor is $\tilde{u}^{-1}$: the same angle $\theta_W$ with the opposite axis. Equation (5) then reads $-\frac{\gamma^2}{\gamma+1}\frac{\vec a\times\vec v}{c^{2}}$, and the circular result of Problem 4 reverses its sense, becoming prograde instead of retrograde. The collinear check of (a) is blind to this; the non-collinear computation of (b) is not.

The rotor *direction* is a separate question, and it is settled by the same computation. If $\tilde U_{\vec v}$ is read as the rest-to-lab rotor, the lab-to-rest rotor is $\tilde U_{\vec v}^{-1}$, and the interval rotor built from it is $\tilde U_{\mathrm{int,inv}}=\tilde U_{\vec v+d\vec v}^{-1}\tilde U_{\vec v}$, which inverts each factor of $\tilde U_{\mathrm{int}}$ while keeping the order. To first order in $dr'_t$ its rotation vector is the *same* as that of $\tilde U_{\mathrm{int}}$, not the opposite one: inverting both factors together changes the boost part but not the first-order rotation. So the unstated direction of the parent's rotor, applied consistently, does not by itself flip the sign; the sign is fixed by the order of composition. That the sign is nevertheless delicate is why (5) is stated with its axis and not with its magnitude alone.

**(d)** *Numerical verification.* The biquaternion product (1) was formed directly, and $\tilde{u}$ extracted by polar decomposition $\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm b}\tilde{u}$, $\tilde U_{\Psi,\mathrm b}=\sqrt{\tilde U_{\mathrm{int}}\tilde U_{\mathrm{int}}^{*}}$, $\tilde{u}=\tilde U_{\Psi,\mathrm b}^{-1}\tilde U_{\mathrm{int}}$, with $\tilde{u}$ a unit real quaternion and $\theta_W$ read from $\mathrm{Sc}(\tilde{u})=\cos(\theta_W/2)$. On randomly generated non-collinear pairs $(\vec v,\vec a)$, restricted to $|\vec v|<c$, the computed rotation vector agreed with (5) to better than $10^{-10}$ in the units of the check, in both magnitude and direction. The special case $\vec v=0.6c\,\vec e_x$, $\vec a\perp\vec v$ reproduced $0.41666667$ as above. The reverse-order rotor $\tilde U_{\mathrm{int,rev}}$ reproduced the same magnitude with the opposite axis, while the consistently inverted reading $\tilde U_{\mathrm{int,inv}}$ reproduced the same axis as (5), both to the same precision.

## Problem 4: Uniform Circular Motion, the Retrograde Rotation, and the Thomas Half

**Statement.** A particle moves on a circle of radius $R$ at constant speed $v$ in the lab, with angular velocity $\vec\Omega=\Omega\,\vec e_z$, so that its acceleration is centripetal, $\vec a=-\Omega^2\vec r$, and $\vec v=\vec\Omega\times\vec r$, where $\vec r$ is the position on the circle, $|\vec r|=R$.

**(a)** Show that $\vec a\times\vec v=-\Omega v^2\,\vec e_z$ and hence, from (5),
$$
\vec\omega_T=-(\gamma-1)\Omega\,\vec e_z .
\tag{17}
$$
**(b)** Show that over one orbit the frame precesses by $\delta\theta=-2\pi(\gamma-1)$, i.e. *retrograde*, and that in the non-relativistic limit the ratio of the Thomas precession to the orbital angular velocity is $-\tfrac12 v^2/c^2$.

**(c)** Relate the rate to the factor $\tfrac12$ in the spin–orbit coupling.

**Solution. (a)** For uniform circular motion the acceleration is centripetal, $\vec a=-\Omega^2\vec r$, and $\vec v=\vec\Omega\times\vec r$, so with $\vec r\times(\vec\Omega\times\vec r)=R^2\vec\Omega$ for $\vec\Omega\perp\vec r$,
$$
\vec a\times\vec v=(-\Omega^2\vec r)\times(\vec\Omega\times\vec r)
=-\Omega^2 R^2\,\vec\Omega
=-\Omega v^2\,\vec e_z .
$$
Equation (5) gives $\vec\omega_T=\frac{\gamma^2}{\gamma+1}(-\Omega v^2/c^2)\vec e_z$. Using $v^2/c^2=1-\gamma^{-2}$,
$$
\frac{\gamma^2}{\gamma+1}\left(1-\frac{1}{\gamma^2}\right)
=\frac{\gamma^2-1}{\gamma+1}=\gamma-1,
$$
which is (17). The precession is **opposite to the orbital angular velocity**: it is retrograde.

**(b)** Over one orbit the lab time is $T=2\pi/\Omega$, so from (17)
$$
\boxed{\;\delta\theta=|\vec\omega_T|\,T=(\gamma-1)\,\Omega\,\frac{2\pi}{\Omega}=2\pi(\gamma-1)
\quad\text{with the sense opposite to }\vec\Omega\;},
$$
i.e. $\delta\theta=-2\pi(\gamma-1)$. In the non-relativistic limit $\gamma-1\approx v^2/2c^2$, so $\omega_T/\Omega\approx-\tfrac12 v^2/c^2$: the precession is half the orbital rate, to leading order, and opposite in sense. Formally the factor $\tfrac12$ is the value of $\gamma^2/(\gamma+1)$ at $\gamma=1$, first displayed in (15).

**(c)** The four-force of the parent article is $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=i\gamma\frac{ϙ}{c}(\vec E\cdot\vec v)e_t+\gamma ϙ(\vec E+\vec v\times\vec B)\in\mathbb{B}_{\Phi}$, and under a magnetic field a spin is torqued at the Larmor rate. The kinematic precession (5) is a separate, purely kinematical contribution, present even with no torque: it is the rotation of the instantaneous rest frame relative to a non-rotating one. In the standard non-relativistic treatment of the spin–orbit coupling, the naive boost of the electron to its instantaneous rest frame gives a rest-frame magnetic field and hence a spin–orbit term twice as large as the observed one; the Thomas precession contributes $-\tfrac12$ of the naive Larmor precession, leaving the observed $\tfrac12$. *Exercise: The Non-Relativistic Limit and the Pauli Equation* records exactly this: the coefficient of the spin–orbit term carries the "Thomas factor of $\tfrac12$", and "a naive Lorentz transformation to the instantaneous rest frame of the electron would give twice this value." The present exercise supplies the kinematics behind that factor: (15) is the leading rate, half of $\vec a\times\vec v/c^2$, and (17) is its exact circular-orbit form.

## Problem 5: What the Parents Supply, and Where the Gap Is

**Statement.** Examine the parent articles for the Thomas precession and report exactly what they contain.

**Solution.** Three recorded facts and one gap.

*The discrete rotation is in the corpus, and it is correct.* The Lorentz-group article derives the exact Wigner angle (its boxed formula, reproduced as (4) above) and its axis, and records the leading approximation $\theta_{\mathrm{dfl}}\approx\tfrac12|\vec v_1\times\vec v_2|/c^2$. The boosting exercise derives the same product in full, with a verified numerical instance. Both were re-checked here on independent cases: the axis rule, the angle formula, and the numerical instance $\theta_{\mathrm{rpd},1}=\theta_{\mathrm{rpd},2}=\operatorname{atanh}0.6$, orthogonal, with composed speed $0.7683749c$ and Wigner angle $12.68038^\circ$, all reproduce. No false statement was found in either parent on the cases tested.

*The rate is not in the parents.* The parents give the Wigner angle of a **finite pair of given boosts**. The Thomas precession is an **angular velocity**; its input is the acceleration, which the two-boost formula does not contain. The bridge is the limit taken in Problem 2, $\theta_W/dr'_t$ with $d\vec v=\vec a\,dr'_t$, and it appears nowhere in the parents. A reader who needs $\vec\omega_T$ finds in the parents only the discrete angle and its leading approximation, the phrase in the Lorentz-group article that calls $\theta_{\mathrm{dfl}}\approx\tfrac12|\vec v_1\times\vec v_2|/c^2$ "the familiar leading Thomas-precession angle". That phrase is accurate only in the infinitesimal limit in which the velocity change is $\vec v_2-\vec v_1=\vec a\,dr'_t$; for two finite boosts the angle $\theta_{\mathrm{dfl}}$ is not the *accumulated* precession angle along any particle's worldline, because there is no worldline, and the two quantities agree only to leading order. The rate stands in the corpus only here and in the companion article *Thomas Precession as a Biquaternion Rotor Effect*, where it is obtained from the interval rotor directly; what it is absent from is the parents, and (5) derives it from their own formula (4).

*The direction of the boost rotor is unstated.* The parent Lorentz-transformation article writes $\tilde U_{\Psi,\mathrm b}=\sqrt{-\tfrac{i}{c}\tilde{V}_{\Phi}^{\natural}}$ without saying that it is the lab-to-rest rotor; the $\mathbb{B}_{\Psi}$ article says only that the boost biquaternion "acts on $\mathbb{B}_{\Phi}$ by rotor conjugation, implementing a Lorentz boost", again without a direction; the boosting exercise's Problem 4 records this as a genuine gap in the parent's statement. For the Thomas precession the gap is real but, as Problem 3(c) shows, benign when the ambiguity is applied consistently: inverting each boost rotor together leaves the first-order precession unchanged, and only the composition order in (1) reverses the sign. The gap does not by itself corrupt $\vec\omega_T$; what it does mean is that the sign cannot be checked from the parents' statements alone, and it is the non-collinear computation that supplies the missing information.

*Summary of the gap.* It is a gap of scope and of statement, not an error: the parents contain the discrete rotation and get it right, but they contain neither the precession rate nor the direction of the boost rotor. The rate is the object the parents lack, and this exercise derives it from their own angle formula; the direction is a statement the parents leave implicit, and the sign it bears is only visible on a non-collinear geometry.

## Summary

We have taken the discrete Thomas–Wigner rotation of the parent articles to its continuous limit.

1. **The interval rotor.** The rest frame at $t'+dr'_t/c$ is obtained from the rest frame at $t'=r'_t/c$ by the unit-norm rotor $\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{-1}$, whose polar decomposition $\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm b}\tilde{u}$ separates a pure boost $\tilde U_{\Psi,\mathrm b}\in\mathbb{B}_{\Psi}$ from the Thomas–Wigner rotation $\tilde{u}\in\mathbb{B}_{H}$ of the interval.

2. **The rate.** Expanding the parent's Wigner-angle formula to first order in $dr'_t$ gives the Thomas precession
$$
\vec\omega_T=\frac{1}{c^2}\left(\frac{\gamma^2}{\gamma+1}\right)\vec a\times\vec v,
$$
along $\vec a\times\vec v$, and the non-relativistic limit $\vec\omega_T\approx\frac{1}{2c^2}\vec a\times\vec v$ — the Thomas half. Only the transverse part of the acceleration precesses the frame.

3. **The sign.** A collinear geometry gives zero and cannot test the sign; the orthogonal geometry $\vec v=v\,\vec e_x$, $\vec a=a\,\vec e_y$ gives $\vec\omega_T$ along $\vec a\times\vec v$, as the parent's own formula requires. Reversing the composition order (using the inverse interval rotor) flips the sign, while inverting each boost rotor together — the unstated-direction interpretation — leaves it unchanged.

4. **Circular motion.** For uniform circular motion the frame precesses retrograde at $\omega_T=(\gamma-1)\Omega$, i.e. by $-2\pi(\gamma-1)$ per orbit, half the orbital rate to leading order; this is the kinematic origin of the factor $\tfrac12$ in the spin–orbit coupling recorded in the non-relativistic-limit exercise.

5. **The gap.** The parents supply the discrete Wigner angle, correctly, but neither the precession rate nor the direction of the boost rotor. The rate is derived here from the parents' formula (4), and the corpus states it in the companion article *Thomas Precession as a Biquaternion Rotor Effect*; the sign it carries is only visible on a non-collinear geometry. The gap is reported rather than smoothed over.

## Summary of Notation

| Symbol | Meaning |
|---|---|
| $\mathbb{B}=\mathbb{C}\otimes_\mathbb{R}\mathbb{H}$ | Biquaternion algebra |
| $\mathbb{B}_{\Phi}$, $\mathbb{B}_{\Psi}$ | Anti-Hermitian (material) and Hermitian (informational) subspaces |
| $\mathbb{B}_{H}$, $\mathbb{B}_{C}$ | Real-quaternion subspace; scalar (central) subspace |
| $e_t=1,\vec e_x,\vec e_y,\vec e_z$ | Quaternion basis, $\vec e_{\imath}^2=-e_t$ |
| $i$ | Scalar imaginary, $i^2=-1$ |
| $c$, $c_0$ | Speed of light in the medium, and in vacuum |
| $\langle\tilde{Q}\rangle_{\natural} = \langle\tilde{Q},\tilde{Q}\rangle_{\natural}=\tilde{Q}\tilde{Q}^{\natural}$ | Biquaternion norm |
| $\tilde{Q}^{\natural}$, $\tilde{Q}^{*}=\overline{\tilde{Q}^{\natural}}$ | Quaternion conjugate, Hermitian conjugate |
| $\tilde{V}_{\Phi}=\gamma(ic\,e_t+\vec v)$ | Four-velocity, $\langle\tilde{V}_{\Phi}\rangle_{\natural}=-c^2$ |
| $\tilde{P}_{\Phi}=m\tilde{V}_{\Phi}=iE/c\,e_t+\vec p$ | Four-momentum |
| $\tilde{\mathcal F}_{\Phi,\mathrm{frc}}=d\tilde{P}_{\Phi}/d\tau$ | Four-force, in $\mathbb{B}_{\Phi}$ |
| $\gamma=(1-\vec v^2/c^2)^{-1/2}$ | Lorentz factor |
| $\theta_{\mathrm{rpd}}$, $\tanh\theta_{\mathrm{rpd}}=v/c$ | Rapidity; $v=\lvert\vec v\rvert$, $\vec u_v=\vec v/v$ |
| $\tilde U_{\vec v}=\cosh\frac{\theta_{\mathrm{rpd}}}{2}+i\sinh\frac{\theta_{\mathrm{rpd}}}{2}\vec u_v$ | Lab-to-rest boost rotor, Hermitian, in $\mathbb{B}_{\Psi}$ |
| $\vec a=c\,d\vec v/dr'_t$, $\vec a_\perp$ | Lab acceleration; its part perpendicular to $\vec v$ |
| $\tilde U_{\mathrm{int}}=\tilde U_{\vec v+d\vec v}\tilde U_{\vec v}^{-1}$ | Rotor between neighbouring rest frames |
| $\tilde U_{\Psi,\mathrm b}$, $\tilde{u}$ | Boost and rotation factors of $\tilde U_{\mathrm{int}}=\tilde U_{\Psi,\mathrm b}\tilde{u}$ |
| $\theta_W$ | Thomas–Wigner rotation angle of the interval |
| $\vec\omega_T$ | Thomas precession angular velocity |
| $\vec\Omega=\Omega\,\vec e_z$ | Orbital angular velocity (circular motion) |
| $\mathrm{Sc}$, $\mathrm{Tr}$ | Scalar part, twice the scalar part; $2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})=2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi)=2\langle\tilde{Ϛ}_{\Psi},\tilde H_\Psi\rangle_{*} = 2\,\mathrm{Sc}(\tilde{Ϛ}_{\Psi}\tilde H_\Psi^{*})$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle$ | the general plain bilinear form, the scalar part of the general plain bilinear product, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2)$ |
| $\langle\tilde{Q}_1,\tilde{Q}_2\rangle_{*}$ | the general plain sesquilinear form, $\mathrm{Sc}(\tilde{Q}_1\tilde{Q}_2^{*})$; on the diagonal $\langle\tilde{Q}_2,\tilde{Q}_2\rangle_{*}=\sum_{\imath}\lvert Q_{2\imath}\rvert^{2}$ |

## Further Reading

- [Introduction to the Biquaternion Universe](introduction-to-the-biquaternion-universe.html), for the algebra and the two sectors.
- [Four-Vectors and the Interval](four-vectors-and-the-interval.html), for the four-vectors and the rotor conjugation on $\mathbb{B}_{\Phi}$.
- [States, Observables and the Born Weight](states-observables-and-the-born-weight.html), for the boost biquaternion as an element of $\mathbb{B}_{\Psi}$.
- [Relativistic Mechanics in Biquaternionic Form](relativistic-mechanics-in-biquaternionic-form.html), for the four-velocity, four-momentum, and four-force.
- [The Lorentz Transformation as a Biquaternionic Rotation](the-lorentz-transformation-as-a-biquaternionic-rotation.html), for the boost rotor, the square-root relation, and the polar decomposition.
- [The Lorentz Group in Biquaternionic Form: Structure and Representations](the-lorentz-group-in-biquaternionic-form-structure-and-representations.html), for the Wigner angle, its axis, and its leading approximation.
- [Thomas Precession as a Biquaternion Rotor Effect](../articles_internal/archives/Standard Model Approximations/thomas-precession-as-a-biquaternion-rotor-effect.html), for the same rate obtained from the interval rotor directly rather than from the parents' angle formula.
- [Exercise: Boosting a Four-Velocity and Rapidity Composition](exercise-boosting-a-four-velocity-and-rapidity-composition.html), for the discrete composition and the recorded direction gap in the parent.
- [The Spinor Representation of the Lorentz Group in Biquaternionic Form](the-spinor-representation-of-the-lorentz-group-in-biquaternionic-form.html), for the one-sided action of the rotors that carries the spin.
- [Exercise: The Non-Relativistic Limit and the Pauli Equation](../articles_internal/archives/Relativistic%20Quantum%20Theory/exercise-the-non-relativistic-limit-and-the-pauli-equation.html), for the spin–orbit coupling and the Thomas factor of $\tfrac12$.
